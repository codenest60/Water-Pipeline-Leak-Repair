"""
Interactive Streamlit Web Application
Project 17: Municipal Water Pipeline Leak Detection & Repair
Course: ADS 0613-214 Artificial Intelligence Lab | Fall 2026
Student: Shommo Khastagir (Roll: 251035026)
Instructor: Md. Maruful Islam Maruf
Department of Artificial Intelligence and Data Science, Green University of Bangladesh
"""

import os
import time
import math
import heapq
from collections import deque

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION & STYLING
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Water Pipeline Leak Detection AI | Shommo Khastagir (251035026)",
    page_icon="🚰",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

st.markdown(
    """
<style>
    .hero-banner {
        background: linear-gradient(135deg, #0b3056 0%, #007a3d 100%);
        color: #ffffff;
        padding: 22px 28px;
        border-radius: 12px;
        margin-bottom: 22px;
        box-shadow: 0 4px 12px rgba(11, 48, 86, 0.18);
    }
    .hero-banner h1 {
        margin: 0;
        font-size: 26px;
        font-weight: 700;
        color: #ffffff;
    }
    .hero-banner p {
        margin: 6px 0 0 0;
        font-size: 14px;
        color: #e2e8f0;
    }
    .info-pill {
        background-color: #f1f5f9;
        border-left: 4px solid #0284c7;
        padding: 12px 16px;
        border-radius: 6px;
        margin-bottom: 12px;
    }
</style>
""",
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# DATA LOADING & NETWORK TOPOLOGY
# -----------------------------------------------------------------------------
@st.cache_data
def load_datasets():
    telemetry_path = os.path.join(DATA_DIR, "water_pipeline_data.csv")
    sensors_path = os.path.join(DATA_DIR, "pipeline_sensor_nodes.csv")
    arff_path = os.path.join(DATA_DIR, "water_pipeline.arff")
    weka_path = os.path.join(DATA_DIR, "weka_results_summary.txt")

    df_telemetry = pd.read_csv(telemetry_path)
    df_sensors = pd.read_csv(sensors_path)

    arff_text = ""
    if os.path.exists(arff_path):
        with open(arff_path, "r", encoding="utf-8") as f:
            arff_text = f.read()

    weka_text = ""
    if os.path.exists(weka_path):
        with open(weka_path, "r", encoding="utf-8") as f:
            weka_text = f.read()

    return df_telemetry, df_sensors, arff_text, weka_text


NODES_COORDS = {
    "J01": (50, 100),
    "J02": (200, 120),
    "J03": (180, 320),
    "J04": (350, 150),
    "J05": (340, 380),
    "J06": (120, 520),
    "J07": (280, 620),
    "J08": (500, 220),
    "J09": (480, 480),
    "J10": (420, 750),
    "J11": (680, 280),
    "J12": (660, 560),
    "J13": (620, 820),
    "J14": (820, 420),
    "J15": (850, 680),
    "J16": (920, 850),
}

PIPE_EDGES = {
    "J01": [("J02", 152), ("J03", 255)],
    "J02": [("J01", 152), ("J04", 153), ("J03", 201)],
    "J03": [("J01", 255), ("J02", 201), ("J05", 171), ("J06", 209)],
    "J04": [("J02", 153), ("J05", 230), ("J08", 165)],
    "J05": [("J03", 171), ("J04", 230), ("J07", 247), ("J09", 172)],
    "J06": [("J03", 209), ("J07", 188)],
    "J07": [("J05", 247), ("J06", 188), ("J10", 191)],
    "J08": [("J04", 165), ("J09", 261), ("J11", 190)],
    "J09": [("J05", 172), ("J08", 261), ("J10", 276), ("J12", 197)],
    "J10": [("J07", 191), ("J09", 276), ("J13", 212)],
    "J11": [("J08", 190), ("J12", 281), ("J14", 198)],
    "J12": [("J09", 197), ("J11", 281), ("J13", 263), ("J15", 225)],
    "J13": [("J10", 212), ("J12", 263), ("J15", 272), ("J16", 301)],
    "J14": [("J11", 198), ("J15", 262)],
    "J15": [("J12", 225), ("J13", 272), ("J14", 262), ("J16", 184)],
    "J16": [("J13", 301), ("J15", 184)],
}


# -----------------------------------------------------------------------------
# STAGE 1: GRAPH SEARCH ALGORITHMS
# -----------------------------------------------------------------------------
def euclidean_heuristic(n1, n2):
    x1, y1 = NODES_COORDS[n1]
    x2, y2 = NODES_COORDS[n2]
    return math.hypot(x1 - x2, y1 - y2)


def path_cost(path):
    if not path or len(path) < 2:
        return 0
    return sum(dict(PIPE_EDGES[path[i]])[path[i + 1]] for i in range(len(path) - 1))


def run_bfs(start, goal):
    t0 = time.perf_counter()
    queue = deque([[start]])
    visited = {start}
    expanded = 0
    while queue:
        path = queue.popleft()
        node = path[-1]
        expanded += 1
        if node == goal:
            return path, path_cost(path), expanded, (time.perf_counter() - t0) * 1e6
        for neighbor, _ in sorted(PIPE_EDGES[node], key=lambda x: x[0]):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])
    return None, 0, expanded, (time.perf_counter() - t0) * 1e6


def run_dfs(start, goal):
    t0 = time.perf_counter()
    stack = [[start]]
    visited = set()
    expanded = 0
    while stack:
        path = stack.pop()
        node = path[-1]
        if node not in visited:
            visited.add(node)
            expanded += 1
            if node == goal:
                return path, path_cost(path), expanded, (time.perf_counter() - t0) * 1e6
            for neighbor, _ in sorted(PIPE_EDGES[node], key=lambda x: x[0], reverse=True):
                if neighbor not in visited:
                    stack.append(path + [neighbor])
    return None, 0, expanded, (time.perf_counter() - t0) * 1e6


def run_astar(start, goal):
    t0 = time.perf_counter()
    frontier = [(euclidean_heuristic(start, goal), 0, [start])]
    best_g = {start: 0}
    expanded = 0
    while frontier:
        _, g, path = heapq.heappop(frontier)
        node = path[-1]
        expanded += 1
        if node == goal:
            return path, g, expanded, (time.perf_counter() - t0) * 1e6
        for neighbor, weight in PIPE_EDGES[node]:
            new_g = g + weight
            if neighbor not in best_g or new_g < best_g[neighbor]:
                best_g[neighbor] = new_g
                new_f = new_g + euclidean_heuristic(neighbor, goal)
                heapq.heappush(frontier, (new_f, new_g, path + [neighbor]))
    return None, 0, expanded, (time.perf_counter() - t0) * 1e6


def run_dls(start, goal, limit):
    t0 = time.perf_counter()
    expanded = [0]

    def recursive_dls(node, path, depth):
        expanded[0] += 1
        if node == goal:
            return path
        if depth <= 0:
            return None
        for neighbor, _ in sorted(PIPE_EDGES[node], key=lambda x: x[0]):
            if neighbor not in path:
                res = recursive_dls(neighbor, path + [neighbor], depth - 1)
                if res is not None:
                    return res
        return None

    res_path = recursive_dls(start, [start], limit)
    return res_path, path_cost(res_path), expanded[0], (time.perf_counter() - t0) * 1e6


def run_iddfs(start, goal, max_depth=8):
    t0 = time.perf_counter()
    total_expanded = 0
    for depth in range(max_depth + 1):
        path, cost, exp, _ = run_dls(start, goal, depth)
        total_expanded += exp
        if path is not None:
            return path, cost, total_expanded, depth, (time.perf_counter() - t0) * 1e6
    return None, 0, total_expanded, max_depth, (time.perf_counter() - t0) * 1e6


# -----------------------------------------------------------------------------
# STAGE 2: BACKTRACKING CSP SOLVER
# -----------------------------------------------------------------------------
VALVES = ["V1", "V2", "V3", "V4", "V5", "V6"]
VALVE_ROLES = {
    "V1": "Feeder Trunk 1 (Central Hospital Primary Feed)",
    "V2": "Feeder Trunk 2 (Central Hospital Redundant Bypass)",
    "V3": "Commercial DMA Line 3 Isolation",
    "V4": "Medical District Primary Feed 4",
    "V5": "Medical District Emergency Feed 5",
    "V6": "Washout & Depressurization Line 6",
}
TIME_SLOTS = ["Slot_1 (08-11h)", "Slot_2 (11-14h)", "Slot_3 (14-17h)", "Slot_4 (17-20h)"]
SLOT_INDICES = {s: i for i, s in enumerate(TIME_SLOTS)}


def solve_valve_csp(max_valves_per_slot=2, enforce_hospital=True, enforce_interlock=True, enforce_drainage=True):
    backtracks = [0]
    trace_log = []

    def is_valid(assignment):
        if enforce_hospital:
            if "V1" in assignment and "V2" in assignment and assignment["V1"] == assignment["V2"]:
                return False, "Hospital 1 Supply Cut (V1 == V2)"
            if "V4" in assignment and "V5" in assignment and assignment["V4"] == assignment["V5"]:
                return False, "Trauma Hospital Supply Cut (V4 == V5)"
        if enforce_interlock:
            if "V2" in assignment and "V3" in assignment and assignment["V2"] == assignment["V3"]:
                return False, "Pump Dead-Head Surge (V2 == V3)"
        if enforce_drainage:
            if "V1" in assignment and "V6" in assignment:
                if SLOT_INDICES[assignment["V6"]] < SLOT_INDICES[assignment["V1"]]:
                    return False, "Drainage Violation (V6 before V1)"

        counts = {}
        for _, slot in assignment.items():
            counts[slot] = counts.get(slot, 0) + 1
            if counts[slot] > max_valves_per_slot:
                return False, f"Crew Capacity Exceeded in {slot}"
        return True, "PASS"

    def backtrack(assignment):
        if len(assignment) == len(VALVES):
            return dict(assignment)
        var = [v for v in VALVES if v not in assignment][0]
        for slot in TIME_SLOTS:
            assignment[var] = slot
            valid, msg = is_valid(assignment)
            trace_log.append(
                {
                    "Step": len(trace_log) + 1,
                    "Valve": var,
                    "Assigned Shift": slot,
                    "Depth": len(assignment),
                    "Validation": msg,
                }
            )
            if valid:
                res = backtrack(assignment)
                if res is not None:
                    return res
            else:
                backtracks[0] += 1
            del assignment[var]
        return None

    solution = backtrack({})
    return solution, backtracks[0], pd.DataFrame(trace_log)


# -----------------------------------------------------------------------------
# APP HEADER & DATA LOAD
# -----------------------------------------------------------------------------
try:
    df_telemetry, df_sensors, arff_text, weka_text = load_datasets()
except Exception as e:
    st.error(f"Failed to load project datasets from `{DATA_DIR}`: {e}")
    st.stop()

st.markdown(
    """
<div class="hero-banner">
    <h1>🚰 Municipal Water Pipeline Leak Detection & Repair — Hybrid AI Suite</h1>
    <p>
        <b>Course:</b> ADS 0613-214 Artificial Intelligence Lab (Fall 2026) &nbsp;|&nbsp;
        <b>Student:</b> Shommo Khastagir (Roll: 251035026) &nbsp;|&nbsp;
        <b>Project 17:</b> Utilities Infrastructure &amp; Robotics<br>
        <b>Instructor:</b> Md. Maruful Islam Maruf &nbsp;|&nbsp;
        <b>Institution:</b> Department of AI &amp; Data Science, Green University of Bangladesh
    </p>
</div>
""",
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# SIDEBAR CONTROLS
# -----------------------------------------------------------------------------
st.sidebar.header("⚙️ Hybrid AI Control Panel")
st.sidebar.caption("Adjust live parameters across all 5 AI pipeline stages for viva demonstration.")

with st.sidebar.expander("🔍 Stage 1: Graph Search Controls", expanded=True):
    node_list = sorted(NODES_COORDS.keys())
    start_node = st.selectbox("Crawler Start Depot:", node_list, index=0)
    goal_node = st.selectbox("Leak Rupture Site (Goal):", node_list, index=len(node_list) - 1)
    dls_limit = st.slider("DLS Depth Limit (L):", min_value=1, max_value=10, value=4)
    iddfs_max = st.slider("IDDFS Max Depth:", min_value=3, max_value=10, value=7)

with st.sidebar.expander("🛡️ Stage 2: CSP Valve Constraints", expanded=True):
    max_crew = st.slider("Max Valves per Shift (Crew Limit):", 1, 3, 2)
    enforce_hosp = st.checkbox("Enforce Hospital Protection (V1≠V2, V4≠V5)", value=True)
    enforce_interlock = st.checkbox("Enforce Pump Surge Interlock (V2≠V3)", value=True)
    enforce_drain = st.checkbox("Enforce Drainage Sequence (V6≥V1)", value=True)

with st.sidebar.expander("🤖 Stage 3: Supervised ML Tuning", expanded=False):
    knn_k = st.slider("KNN Neighbors (K):", 1, 15, 3, step=2)
    dt_depth = st.slider("Decision Tree Max Depth:", 1, 8, 3)

with st.sidebar.expander("📍 Stage 4: K-Means Clustering", expanded=False):
    kmeans_k = st.slider("Number of Monitoring Clusters (K):", 2, 8, 4)


# -----------------------------------------------------------------------------
# TOP KPI STRIP
# -----------------------------------------------------------------------------
bfs_p, bfs_c, bfs_e, bfs_t = run_bfs(start_node, goal_node)
dfs_p, dfs_c, dfs_e, dfs_t = run_dfs(start_node, goal_node)
ast_p, ast_c, ast_e, ast_t = run_astar(start_node, goal_node)
dls_p, dls_c, dls_e, dls_t = run_dls(start_node, goal_node, dls_limit)
idd_p, idd_c, idd_e, idd_d, idd_t = run_iddfs(start_node, goal_node, iddfs_max)

csp_sol, csp_bt, csp_trace = solve_valve_csp(max_crew, enforce_hosp, enforce_interlock, enforce_drain)

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Pipe Graph Nodes", f"{len(NODES_COORDS)} Junctions")
k2.metric("A* Optimal Route", f"{ast_c} m" if ast_p else "N/A", delta=f"{ast_e} expanded")
k3.metric("CSP Schedule", "VALID" if csp_sol else "UNSAT", delta=f"{csp_bt} backtracks")
k4.metric("SCADA Telemetry", f"{len(df_telemetry)} Samples", delta="6 Features")
k5.metric("Sensor Nodes", f"{len(df_sensors)} IoT Units", delta=f"K={kmeans_k} Clusters")

# -----------------------------------------------------------------------------
# 5-STAGE NAVIGATION TABS
# -----------------------------------------------------------------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "🔍 Stage 1: Graph Search",
        "🛡️ Stage 2: CSP Backtracking",
        "🤖 Stage 3: Supervised ML",
        "📍 Stage 4: K-Means & Elbow",
        "📊 Stage 5: WEKA & Dataset",
    ]
)


# =============================================================================
# TAB 1: GRAPH SEARCH
# =============================================================================
with tab1:
    st.subheader("Stage 1: Robotic Pipe Inspection Crawler Navigation (Labs 01 & 02)")
    st.markdown(
        f"Routing autonomous inspection crawler from **{start_node}** to emergency burst site **{goal_node}** across weighted urban water conduits."
    )

    if start_node == goal_node:
        st.warning("Start Depot and Goal Site are identical. Select distinct junctions in the sidebar to trace traversal paths.")

    search_rows = [
        {
            "Algorithm": "BFS (Breadth-First)",
            "Path": " → ".join(bfs_p) if bfs_p else "No Path",
            "Cost (m)": bfs_c,
            "Nodes Expanded": bfs_e,
            "Time (μs)": round(bfs_t, 1),
            "Optimality": "Optimal (Fewest Hops)",
        },
        {
            "Algorithm": "DFS (Depth-First)",
            "Path": " → ".join(dfs_p) if dfs_p else "No Path",
            "Cost (m)": dfs_c,
            "Nodes Expanded": dfs_e,
            "Time (μs)": round(dfs_t, 1),
            "Optimality": "Non-Optimal",
        },
        {
            "Algorithm": "A* Search (Euclidean h)",
            "Path": " → ".join(ast_p) if ast_p else "No Path",
            "Cost (m)": ast_c,
            "Nodes Expanded": ast_e,
            "Time (μs)": round(ast_t, 1),
            "Optimality": "Optimal (Least Cost)",
        },
        {
            "Algorithm": f"DLS (Limit = {dls_limit})",
            "Path": " → ".join(dls_p) if dls_p else "Exceeded Depth Limit",
            "Cost (m)": dls_c,
            "Nodes Expanded": dls_e,
            "Time (μs)": round(dls_t, 1),
            "Optimality": "Found" if dls_p else f"Incomplete (Depth > {dls_limit})",
        },
        {
            "Algorithm": "IDDFS (Iterative Deepening)",
            "Path": " → ".join(idd_p) if idd_p else f"Not found within d={iddfs_max}",
            "Cost (m)": idd_c,
            "Nodes Expanded": idd_e,
            "Time (μs)": round(idd_t, 1),
            "Optimality": f"Optimal @ d={idd_d}" if idd_p else "Depth Limit Exceeded",
        },
    ]
    st.dataframe(pd.DataFrame(search_rows), width="stretch", hide_index=True)

    col_g1, col_g2 = st.columns([3, 1])
    with col_g1:
        selected_overlay = st.multiselect(
            "Highlight Crawler Paths on Network Topology:",
            ["A* Optimal Path", "BFS Path", "DFS Path"],
            default=["A* Optimal Path", "BFS Path"],
        )

        fig_graph = go.Figure()

        # Base conduit network edges
        edge_x, edge_y = [], []
        mid_x, mid_y, mid_txt = [], [], []
        for u in PIPE_EDGES:
            ux, uy = NODES_COORDS[u]
            for v, w in PIPE_EDGES[u]:
                if u < v:
                    vx, vy = NODES_COORDS[v]
                    edge_x.extend([ux, vx, None])
                    edge_y.extend([uy, vy, None])
                    mid_x.append((ux + vx) / 2)
                    mid_y.append((uy + vy) / 2)
                    mid_txt.append(f"{w}m")

        fig_graph.add_trace(
            go.Scatter(
                x=edge_x,
                y=edge_y,
                mode="lines",
                line=dict(width=2, color="#cbd5e1"),
                name="Pipe Conduits",
                hoverinfo="none",
            )
        )
        fig_graph.add_trace(
            go.Scatter(
                x=mid_x,
                y=mid_y,
                mode="text",
                text=mid_txt,
                textfont=dict(size=10, color="#64748b"),
                showlegend=False,
                hoverinfo="none",
            )
        )

        # Overlay selected paths
        path_styles = {
            "DFS Path": (dfs_p, "#e63946", "dot", 3),
            "BFS Path": (bfs_p, "#0284c7", "dash", 4),
            "A* Optimal Path": (ast_p, "#007a3d", "solid", 5),
        }
        for label in selected_overlay:
            p, col, dash, width = path_styles[label]
            if p and len(p) > 1:
                px_coords = [NODES_COORDS[n][0] for n in p]
                py_coords = [NODES_COORDS[n][1] for n in p]
                fig_graph.add_trace(
                    go.Scatter(
                        x=px_coords,
                        y=py_coords,
                        mode="lines",
                        line=dict(color=col, width=width, dash=dash),
                        name=f"{label} ({path_cost(p)}m)",
                    )
                )

        # Network junction nodes
        node_x, node_y, node_colors, node_sizes, node_labels, node_hover = [], [], [], [], [], []
        for n, (x, y) in NODES_COORDS.items():
            node_x.append(x)
            node_y.append(y)
            node_labels.append(n)
            if n == start_node:
                node_colors.append("#0b3056")
                node_sizes.append(22)
                node_hover.append(f"{n} (Start Depot) — ({x}, {y})")
            elif n == goal_node:
                node_colors.append("#d90429")
                node_sizes.append(24)
                node_hover.append(f"{n} (Leak Rupture Site) — ({x}, {y})")
            else:
                node_colors.append("#f8fafc")
                node_sizes.append(15)
                node_hover.append(f"{n} Junction — ({x}, {y})")

        fig_graph.add_trace(
            go.Scatter(
                x=node_x,
                y=node_y,
                mode="markers+text",
                text=node_labels,
                textposition="top center",
                hovertext=node_hover,
                hoverinfo="text",
                marker=dict(size=node_sizes, color=node_colors, line=dict(width=2, color="#1e293b")),
                name="Junction Nodes",
            )
        )

        fig_graph.update_layout(
            title="Urban Water Pipe Network Graph & Crawler Traversal",
            xaxis_title="East-West Grid Distance (m)",
            yaxis_title="North-South Grid Distance (m)",
            template="plotly_white",
            height=500,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        )
        st.plotly_chart(fig_graph, width="stretch")

    with col_g2:
        st.markdown("#### Heuristic & Complexity Notes")
        st.info(
            "**Admissible Heuristic:**\n"
            "$h(n) = \\sqrt{(x_n - x_g)^2 + (y_n - y_g)^2}$\n\n"
            "Because Euclidean distance never overestimates actual conduit length, "
            "$A^*$ is guaranteed to find the minimum-cost route while expanding fewer junctions than BFS."
        )
        if ast_p:
            st.success(f"**A\\* Optimal Route:**\n`{' → '.join(ast_p)}`\n\n**Cost:** `{ast_c} m`\n**Expanded:** `{ast_e} nodes`")


# =============================================================================
# TAB 2: BACKTRACKING CSP
# =============================================================================
with tab2:
    st.subheader("Stage 2: Backtracking CSP for Pipe Isolation Valve Scheduling (Lab 03)")
    st.markdown(
        "**Mandatory Domain Constraint:** *\"Isolation must not cut hospital water supply.\"* "
        "Schedules 6 isolation valves across 4 maintenance shifts using recursive Backtracking Search."
    )

    if csp_sol is None:
        st.error(
            f"❌ **UNSATISFIABLE CSP!** No valid schedule exists with `Max Valves per Shift = {max_crew}` "
            "under the active constraints. Increase the technician crew capacity in the sidebar."
        )
    else:
        st.success(
            f"✅ **CONFLICT-FREE SCHEDULE FOUND!** Solved in **{csp_bt} backtracks** across "
            f"**{len(csp_trace)}** constraint validation checks."
        )

        # Verify Hospital Status explicitly
        v1_s, v2_s, v4_s, v5_s = csp_sol["V1"], csp_sol["V2"], csp_sol["V4"], csp_sol["V5"]
        if v1_s != v2_s and v4_s != v5_s:
            st.info(
                f"🏥 **Hospital Water Continuity Guaranteed:** Central Hospital feeds `{v1_s}` vs `{v2_s}`; "
                f"Trauma Center feeds `{v4_s}` vs `{v5_s}` — Zero simultaneous outages!"
            )
        else:
            st.warning("⚠️ Hospital protection constraint is disabled in sidebar — concurrent feeder outages detected!")

        sched_rows = []
        for v in VALVES:
            sched_rows.append(
                {
                    "Valve ID": v,
                    "Infrastructure Role": VALVE_ROLES[v],
                    "Assigned Maintenance Shift": csp_sol[v],
                    "Shift Window": csp_sol[v].split(" ")[1],
                }
            )
        col_c1, col_c2 = st.columns([1, 1.2])
        with col_c1:
            st.markdown("#### Valid Valve Isolation Schedule")
            st.dataframe(pd.DataFrame(sched_rows), width="stretch", hide_index=True)

        with col_c2:
            st.markdown("#### Maintenance Shift Gantt Visualization")
            gantt_df = pd.DataFrame(sched_rows)
            shift_hours = {
                "Slot_1 (08-11h)": (8, 11),
                "Slot_2 (11-14h)": (11, 14),
                "Slot_3 (14-17h)": (14, 17),
                "Slot_4 (17-20h)": (17, 20),
            }
            gantt_df["Start_Hour"] = gantt_df["Assigned Maintenance Shift"].map(lambda s: shift_hours[s][0])
            gantt_df["End_Hour"] = gantt_df["Assigned Maintenance Shift"].map(lambda s: shift_hours[s][1])
            gantt_df["Duration"] = 3

            fig_gantt = go.Figure()
            palette = ["#0b3056", "#0284c7", "#f59e0b", "#8b5cf6", "#ec4899", "#10b981"]
            for idx, row in gantt_df.iterrows():
                fig_gantt.add_trace(
                    go.Bar(
                        y=[row["Valve ID"]],
                        x=[row["Duration"]],
                        base=[row["Start_Hour"]],
                        orientation="h",
                        marker=dict(color=palette[idx % len(palette)]),
                        text=f"{row['Assigned Maintenance Shift']}",
                        textposition="inside",
                        name=row["Valve ID"],
                        hovertext=f"{row['Valve ID']}: {row['Infrastructure Role']} ({row['Assigned Maintenance Shift']})",
                        hoverinfo="text",
                    )
                )
            fig_gantt.update_layout(
                title="Valve Isolation Timeline (08:00 - 20:00)",
                xaxis=dict(title="Hour of Day", range=[7.5, 20.5], dtick=1),
                yaxis=dict(title="Isolation Valve", autorange="reversed"),
                barmode="stack",
                showlegend=False,
                template="plotly_white",
                height=360,
            )
            st.plotly_chart(fig_gantt, width="stretch")

    with st.expander("🔎 Inspect Recursive Backtracking Search Trace"):
        st.dataframe(csp_trace, width="stretch", hide_index=True)


# =============================================================================
# TAB 3: SUPERVISED MACHINE LEARNING
# =============================================================================
with tab3:
    st.subheader("Stage 3: Supervised ML — Pipe Burst Risk Prediction (Lab 04)")

    feature_cols = [
        "Inlet_Pressure",
        "Pressure_Drop",
        "Flow_Velocity",
        "Pipe_Age",
        "Acoustic_Vibration",
        "Soil_Corrosion",
    ]
    X = df_telemetry[feature_cols]
    y = (df_telemetry["Burst_Risk"] == "Burst_Risk").astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=251035026, stratify=y
    )
    scaler = StandardScaler()
    X_train_sc = scaler.fit_transform(X_train)
    X_test_sc = scaler.transform(X_test)

    knn_model = KNeighborsClassifier(n_neighbors=knn_k, metric="euclidean").fit(X_train_sc, y_train)
    dt_model = DecisionTreeClassifier(max_depth=dt_depth, criterion="gini", random_state=251035026).fit(
        X_train, y_train
    )

    y_pred_knn = knn_model.predict(X_test_sc)
    y_pred_dt = dt_model.predict(X_test)

    metrics_df = pd.DataFrame(
        [
            {
                "Classifier": f"KNN (K = {knn_k})",
                "Accuracy": f"{accuracy_score(y_test, y_pred_knn)*100:.2f}%",
                "Precision": f"{precision_score(y_test, y_pred_knn, zero_division=0)*100:.2f}%",
                "Recall": f"{recall_score(y_test, y_pred_knn, zero_division=0)*100:.2f}%",
                "F1-Score": f"{f1_score(y_test, y_pred_knn, zero_division=0):.4f}",
            },
            {
                "Classifier": f"Decision Tree (Depth = {dt_depth})",
                "Accuracy": f"{accuracy_score(y_test, y_pred_dt)*100:.2f}%",
                "Precision": f"{precision_score(y_test, y_pred_dt, zero_division=0)*100:.2f}%",
                "Recall": f"{recall_score(y_test, y_pred_dt, zero_division=0)*100:.2f}%",
                "F1-Score": f"{f1_score(y_test, y_pred_dt, zero_division=0):.4f}",
            },
        ]
    )
    st.dataframe(metrics_df, width="stretch", hide_index=True)

    # 2D Decision Boundary Plots
    X_2d = df_telemetry[["Pressure_Drop", "Acoustic_Vibration"]].values
    scaler_2d = StandardScaler()
    X_2d_sc = scaler_2d.fit_transform(X_2d)

    knn_2d = KNeighborsClassifier(n_neighbors=knn_k).fit(X_2d_sc, y)
    dt_2d = DecisionTreeClassifier(max_depth=dt_depth, random_state=42).fit(X_2d_sc, y)

    x_grid = np.linspace(X_2d_sc[:, 0].min() - 0.4, X_2d_sc[:, 0].max() + 0.4, 80)
    y_grid = np.linspace(X_2d_sc[:, 1].min() - 0.4, X_2d_sc[:, 1].max() + 0.4, 80)
    xx, yy = np.meshgrid(x_grid, y_grid)
    grid_pts = np.c_[xx.ravel(), yy.ravel()]

    z_knn = knn_2d.predict(grid_pts).reshape(xx.shape)
    z_dt = dt_2d.predict(grid_pts).reshape(xx.shape)

    col_m1, col_m2 = st.columns(2)
    with col_m1:
        fig_b1 = go.Figure()
        fig_b1.add_trace(
            go.Contour(
                x=x_grid,
                y=y_grid,
                z=z_knn,
                colorscale=[[0, "#dbeafe"], [1, "#fee2e2"]],
                showscale=False,
                opacity=0.65,
                hoverinfo="skip",
            )
        )
        fig_b1.add_trace(
            go.Scatter(
                x=X_2d_sc[y == 0, 0],
                y=X_2d_sc[y == 0, 1],
                mode="markers",
                marker=dict(color="#1d4ed8", size=6, line=dict(width=0.5, color="white")),
                name="Normal",
            )
        )
        fig_b1.add_trace(
            go.Scatter(
                x=X_2d_sc[y == 1, 0],
                y=X_2d_sc[y == 1, 1],
                mode="markers",
                marker=dict(color="#dc2626", size=6, line=dict(width=0.5, color="white")),
                name="Burst Risk",
            )
        )
        fig_b1.update_layout(
            title=f"KNN Decision Boundary (K={knn_k})",
            xaxis_title="Normalized Pressure Drop",
            yaxis_title="Normalized Acoustic Vibration",
            template="plotly_white",
            height=400,
        )
        st.plotly_chart(fig_b1, width="stretch")

    with col_m2:
        fig_b2 = go.Figure()
        fig_b2.add_trace(
            go.Contour(
                x=x_grid,
                y=y_grid,
                z=z_dt,
                colorscale=[[0, "#dcfce7"], [1, "#fee2e2"]],
                showscale=False,
                opacity=0.65,
                hoverinfo="skip",
            )
        )
        fig_b2.add_trace(
            go.Scatter(
                x=X_2d_sc[y == 0, 0],
                y=X_2d_sc[y == 0, 1],
                mode="markers",
                marker=dict(color="#15803d", size=6, line=dict(width=0.5, color="white")),
                name="Normal",
            )
        )
        fig_b2.add_trace(
            go.Scatter(
                x=X_2d_sc[y == 1, 0],
                y=X_2d_sc[y == 1, 1],
                mode="markers",
                marker=dict(color="#dc2626", size=6, line=dict(width=0.5, color="white")),
                name="Burst Risk",
            )
        )
        fig_b2.update_layout(
            title=f"Decision Tree Boundary (Depth={dt_depth})",
            xaxis_title="Normalized Pressure Drop",
            yaxis_title="Normalized Acoustic Vibration",
            template="plotly_white",
            height=400,
        )
        st.plotly_chart(fig_b2, width="stretch")

    # Live Interactive Burst Risk Predictor
    st.markdown("---")
    st.markdown("### 🚨 Interactive Pipe Burst Risk Simulator (Live Inference)")
    p_cols = st.columns(6)
    in_press = p_cols[0].number_input("Inlet Pressure (bar)", 2.0, 8.0, 4.8, 0.1)
    p_drop = p_cols[1].number_input("Pressure Drop (bar)", 0.05, 3.0, 0.85, 0.05)
    f_vel = p_cols[2].number_input("Flow Velocity (m/s)", 0.2, 5.0, 1.9, 0.1)
    p_age = p_cols[3].number_input("Pipe Age (years)", 1.0, 60.0, 32.0, 1.0)
    ac_vib = p_cols[4].number_input("Acoustic Vib (dB)", 15.0, 100.0, 62.0, 1.0)
    soil_c = p_cols[5].number_input("Soil Corrosion (1-10)", 1.0, 10.0, 6.5, 0.5)

    sample_df = pd.DataFrame(
        [[in_press, p_drop, f_vel, p_age, ac_vib, soil_c]],
        columns=feature_cols,
    )
    sample_sc = scaler.transform(sample_df)
    knn_pred = knn_model.predict(sample_sc)[0]
    knn_prob = knn_model.predict_proba(sample_sc)[0][1]
    dt_pred = dt_model.predict(sample_df)[0]
    dt_prob = dt_model.predict_proba(sample_df)[0][1]

    res_c1, res_c2 = st.columns(2)
    with res_c1:
        if knn_pred == 1:
            st.error(f"**KNN (K={knn_k}) Prediction:** ⚠️ BURST RISK (Confidence: {knn_prob*100:.1f}%)")
        else:
            st.success(f"**KNN (K={knn_k}) Prediction:** ✅ NORMAL (Burst Prob: {knn_prob*100:.1f}%)")
    with res_c2:
        if dt_pred == 1:
            st.error(f"**Decision Tree (Depth={dt_depth}) Prediction:** ⚠️ BURST RISK (Confidence: {dt_prob*100:.1f}%)")
        else:
            st.success(f"**Decision Tree (Depth={dt_depth}) Prediction:** ✅ NORMAL (Burst Prob: {dt_prob*100:.1f}%)")

    with st.expander("🌳 View Extracted Decision Tree Rules & Confusion Matrices"):
        st.text(export_text(dt_model, feature_names=feature_cols))
        cm_c1, cm_c2 = st.columns(2)
        cm_knn = confusion_matrix(y_test, y_pred_knn)
        cm_dt = confusion_matrix(y_test, y_pred_dt)
        cm_c1.plotly_chart(
            px.imshow(
                cm_knn,
                text_auto=True,
                x=["Pred Normal", "Pred Burst"],
                y=["Actual Normal", "Actual Burst"],
                title="KNN Confusion Matrix",
                color_continuous_scale="Blues",
            ),
            width="stretch",
        )
        cm_c2.plotly_chart(
            px.imshow(
                cm_dt,
                text_auto=True,
                x=["Pred Normal", "Pred Burst"],
                y=["Actual Normal", "Actual Burst"],
                title="Decision Tree Confusion Matrix",
                color_continuous_scale="Greens",
            ),
            width="stretch",
        )


# =============================================================================
# TAB 4: UNSUPERVISED K-MEANS & ELBOW METHOD
# =============================================================================
with tab4:
    st.subheader("Stage 4: Unsupervised Learning — K-Means Sensor Clustering & Elbow Method (Lab 05)")

    X_sens = df_sensors[["latitude", "longitude", "mean_pressure_bar"]].values
    scaler_sens = StandardScaler()
    X_sens_sc = scaler_sens.fit_transform(X_sens)

    wcss = []
    k_range = list(range(1, 9))
    for k in k_range:
        km = KMeans(n_clusters=k, init="k-means++", random_state=251035026, n_init=10)
        km.fit(X_sens_sc)
        wcss.append(km.inertia_)

    km_sel = KMeans(n_clusters=kmeans_k, init="k-means++", random_state=251035026, n_init=10)
    df_clustered = df_sensors.copy()
    df_clustered["Cluster"] = [f"Zone {c+1}" for c in km_sel.fit_predict(X_sens_sc)]
    centroids_unscaled = scaler_sens.inverse_transform(km_sel.cluster_centers_)

    col_k1, col_k2 = st.columns(2)
    with col_k1:
        fig_elbow = go.Figure()
        fig_elbow.add_trace(
            go.Scatter(
                x=k_range,
                y=wcss,
                mode="lines+markers",
                line=dict(color="#0b3056", width=3),
                marker=dict(size=9),
                name="WCSS (Inertia)",
            )
        )
        fig_elbow.add_trace(
            go.Scatter(
                x=[kmeans_k],
                y=[wcss[kmeans_k - 1]],
                mode="markers",
                marker=dict(color="#d90429", size=16, line=dict(width=2, color="black")),
                name=f"Selected K = {kmeans_k}",
            )
        )
        fig_elbow.update_layout(
            title="WCSS Elbow Curve (K = 1 to 8)",
            xaxis_title="Number of Clusters (K)",
            yaxis_title="Within-Cluster Sum of Squares (Inertia)",
            template="plotly_white",
            height=450,
        )
        st.plotly_chart(fig_elbow, width="stretch")

    with col_k2:
        fig_clust = px.scatter(
            df_clustered,
            x="longitude",
            y="latitude",
            color="Cluster",
            size="pressure_variance",
            hover_data=["sensor_id", "mean_pressure_bar", "nominal_sector"],
            title=f"Spatial Pipeline Pressure Sensor Clusters (K = {kmeans_k})",
            labels={"longitude": "Longitude (°E)", "latitude": "Latitude (°N)"},
            template="plotly_white",
            height=450,
        )
        fig_clust.add_trace(
            go.Scatter(
                x=centroids_unscaled[:, 1],
                y=centroids_unscaled[:, 0],
                mode="markers",
                marker=dict(symbol="star", size=18, color="#d90429", line=dict(width=1.5, color="black")),
                name="Monitoring Hub Centroids",
            )
        )
        st.plotly_chart(fig_clust, width="stretch")


# =============================================================================
# TAB 5: WEKA BENCHMARK & DATASET EXPLORER
# =============================================================================
with tab5:
    st.subheader("Stage 5: WEKA Data Mining Benchmark & Dataset Explorer (Lab 06)")

    weka_bench = pd.DataFrame(
        [
            {
                "Algorithm": "J48 Decision Tree (C4.5)",
                "Correctly Classified (%)": "93.83%",
                "Kappa Stat": 0.742,
                "MAE": 0.089,
                "RMSE": 0.238,
                "ROC Area": 0.912,
                "F-Measure (Burst)": 0.789,
            },
            {
                "Algorithm": "Naive Bayes (Probabilistic)",
                "Correctly Classified (%)": "89.50%",
                "Kappa Stat": 0.589,
                "MAE": 0.124,
                "RMSE": 0.287,
                "ROC Area": 0.904,
                "F-Measure (Burst)": 0.684,
            },
        ]
    )
    st.dataframe(weka_bench, width="stretch", hide_index=True)

    col_w1, col_w2 = st.columns([1.2, 1])
    with col_w1:
        st.markdown("#### SCADA Telemetry Dataset (`water_pipeline_data.csv`)")
        st.dataframe(df_telemetry.head(50), width="stretch", height=320)
        st.download_button(
            "⬇️ Download CSV Dataset",
            data=df_telemetry.to_csv(index=False).encode("utf-8"),
            file_name="water_pipeline_data.csv",
            mime="text/csv",
        )

    with col_w2:
        st.markdown("#### WEKA ARFF File & Extracted J48 Rules")
        if weka_text:
            st.code(weka_text, language="text")
        if arff_text:
            st.download_button(
                "⬇️ Download WEKA ARFF File",
                data=arff_text.encode("utf-8"),
                file_name="water_pipeline.arff",
                mime="text/plain",
            )

st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #64748b; font-size: 13px;'>"
    "Green University of Bangladesh | Department of Artificial Intelligence &amp; Data Science | "
    "ADS 0613-214 Capstone Project (Shommo Khastagir — 251035026)</p>",
    unsafe_allow_html=True,
)
