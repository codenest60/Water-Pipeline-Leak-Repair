"""
Generate Professional 8-Slide PowerPoint Presentation for AI Lab Capstone Project
Course: ADS 0613-214 Artificial Intelligence Lab | Fall 2026
Student: Shommo Khastagir (ID: 251035026)
Instructor: Md. Maruful Islam Maruf
Department of Artificial Intelligence and Data Science, Green University of Bangladesh
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# GUB Academic Palette
COLOR_NAVY = RGBColor(11, 48, 86)       # Primary GUB Navy #0B3056
COLOR_GREEN = RGBColor(0, 122, 61)      # GUB Green #007A3D
COLOR_CYAN = RGBColor(2, 132, 199)      # Accent Cyan #0284C7
COLOR_RED = RGBColor(217, 4, 41)        # Alert Red #D90429
COLOR_DARK = RGBColor(30, 41, 59)       # Text Dark #1E293B
COLOR_MUTED = RGBColor(100, 116, 139)   # Slate Muted #64748B
COLOR_BG = RGBColor(248, 250, 252)      # Card BG #F8FAFC
COLOR_WHITE = RGBColor(255, 255, 255)

def add_header_footer(slide, title, category, slide_num):
    # Header
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = COLOR_NAVY
    top_bar.line.fill.background()

    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), Inches(13.333), Inches(0.08))
    strip.fill.solid()
    strip.fill.fore_color.rgb = COLOR_GREEN
    strip.line.fill.background()

    txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(11.5), Inches(0.55))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE

    p2 = tf.add_paragraph()
    p2.text = f"ADS 0613-214 | {category} | Project 17: Water Pipeline Leak Repair (Roll: 251035026)"
    p2.font.size = Pt(11)
    p2.font.color.rgb = RGBColor(186, 230, 253)

    # Footer
    foot = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.7), Inches(0.35))
    tf_f = foot.text_frame
    p_f = tf_f.paragraphs[0]
    p_f.text = f"Green University of Bangladesh  •  Dept. of AI & Data Science  •  Student: Shommo Khastagir (251035026)  •  Slide {slide_num} of 8"
    p_f.font.size = Pt(9.5)
    p_f.font.color.rgb = COLOR_MUTED

# ==========================================
# SLIDE 1: TITLE SLIDE
# ==========================================
slide1 = prs.slides.add_slide(blank_layout)
bg = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
bg.fill.solid()
bg.fill.fore_color.rgb = COLOR_NAVY
bg.line.fill.background()

accent = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(6.8), Inches(13.333), Inches(0.7))
accent.fill.solid()
accent.fill.fore_color.rgb = COLOR_GREEN
accent.line.fill.background()

tbox = slide1.shapes.add_textbox(Inches(1.0), Inches(0.9), Inches(11.3), Inches(5.6))
tf = tbox.text_frame
tf.word_wrap = True

p = tf.paragraphs[0]
p.text = "GREEN UNIVERSITY OF BANGLADESH"
p.font.size = Pt(16)
p.font.bold = True
p.font.color.rgb = RGBColor(186, 230, 253)
p.space_after = Pt(4)

p = tf.add_paragraph()
p.text = "DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND DATA SCIENCE"
p.font.size = Pt(13)
p.font.color.rgb = RGBColor(224, 231, 255)
p.space_after = Pt(22)

p = tf.add_paragraph()
p.text = "Municipal Water Pipeline Leak Detection & Repair"
p.font.size = Pt(32)
p.font.bold = True
p.font.color.rgb = COLOR_WHITE
p.space_after = Pt(10)

p = tf.add_paragraph()
p.text = "Comprehensive 5-Stage Hybrid AI Integration Pipeline (Labs 01–06 Integration | ADS 0613-214)"
p.font.size = Pt(16)
p.font.color.rgb = RGBColor(203, 213, 225)
p.space_after = Pt(32)

# Student Credentials Card
card = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.3), Inches(11.3), Inches(2.1))
card.fill.solid()
card.fill.fore_color.rgb = RGBColor(15, 23, 42)
card.line.color.rgb = COLOR_CYAN
card.line.width = Pt(1.5)

ctx = slide1.shapes.add_textbox(Inches(1.2), Inches(4.4), Inches(10.9), Inches(1.9))
ctf = ctx.text_frame
ctf.word_wrap = True

cp = ctf.paragraphs[0]
cp.text = "CAPSTONE PROJECT & STUDENT CREDENTIALS"
cp.font.size = Pt(12)
cp.font.bold = True
cp.font.color.rgb = COLOR_CYAN
cp.space_after = Pt(6)

cp2 = ctf.add_paragraph()
cp2.text = "• Student Name: Shommo Khastagir              • Student Roll ID: 251035026"
cp2.font.size = Pt(13)
cp2.font.bold = True
cp2.font.color.rgb = COLOR_WHITE
cp2.space_after = Pt(4)

cp3 = ctf.add_paragraph()
cp3.text = "• Course Code: ADS 0613-214 (Artificial Intelligence Lab)  • Semester: Fall 2026"
cp3.font.size = Pt(12)
cp3.font.color.rgb = RGBColor(226, 232, 240)
cp3.space_after = Pt(4)

cp4 = ctf.add_paragraph()
cp4.text = "• Assigned Project: Project 17 (Water Pipeline Leak Repair)  • Domain Area: Utilities Infrastructure"
cp4.font.size = Pt(12)
cp4.font.color.rgb = RGBColor(226, 232, 240)
cp4.space_after = Pt(4)

cp5 = ctf.add_paragraph()
cp5.text = "• Course Instructor: Md. Maruful Islam Maruf, Lecturer, Dept. of AI & Data Science"
cp5.font.size = Pt(12)
cp5.font.bold = True
cp5.font.color.rgb = RGBColor(186, 230, 253)

# ==========================================
# SLIDE 2: 5-STAGE INTEGRATION WORKFLOW
# ==========================================
slide2 = prs.slides.add_slide(blank_layout)
add_header_footer(slide2, "Project Overview & 5-Stage AI Integration Pipeline", "Architecture & Workflow", 2)

# Left Column: Domain Problem Context
left_card = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3))
left_card.fill.solid()
left_card.fill.fore_color.rgb = COLOR_BG
left_card.line.color.rgb = RGBColor(226, 232, 240)

ltx = slide2.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(5.2), Inches(4.9))
ltf = ltx.text_frame
ltf.word_wrap = True

p = ltf.paragraphs[0]
p.text = "Domain Context: Smart Water Network AI"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = COLOR_NAVY
p.space_after = Pt(10)

c_points = [
    ("Utilities Infrastructure Crisis:", "Urban water pipelines suffer subterranean bursts, leading to 35% non-revenue water (NRW) loss and catastrophic road collapses."),
    ("Autonomous Robotic Inspection:", "Crawler robots must autonomously navigate underground conduit topologies to reach emergency fracture sites."),
    ("Critical Service Maintenance (CSP):", "During physical valve isolation, critical hospitals must NEVER lose potable water supply."),
    ("Predictive Burst Modeling (ML):", "Supervised classification detects impending bursts before ruptures occur using SCADA telemetry."),
    ("Geographic Sensor Clustering (K-Means):", "Pressure sensors are grouped into regional District Metered Area (DMA) monitoring hubs.")
]
for title, desc in c_points:
    p = ltf.add_paragraph()
    p.text = f"• {title} "
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = COLOR_DARK
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    p.space_after = Pt(7)

# Right Column: The 5 Stages mapped to Labs 01-06
right_card = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
right_card.fill.solid()
right_card.fill.fore_color.rgb = COLOR_BG
right_card.line.color.rgb = RGBColor(226, 232, 240)

rtx = slide2.shapes.add_textbox(Inches(7.0), Inches(1.65), Inches(5.3), Inches(4.9))
rtf = rtx.text_frame
rtf.word_wrap = True

p = rtf.paragraphs[0]
p.text = "Mandatory 5-Stage Hybrid AI Pipeline"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = COLOR_GREEN
p.space_after = Pt(10)

stages = [
    ("Stage 1: Graph Search (Labs 01 & 02)", "BFS, DFS, A*, DLS, and IDDFS routing inspection crawlers through a 16-node weighted pipe graph."),
    ("Stage 2: CSP with Backtracking (Lab 03)", "Scheduling 6 pipe isolation valves across 4 time slots under Hospital Water Supply Protection constraints."),
    ("Stage 3: Supervised Machine Learning (Lab 04)", "Training KNN (K=3) and Decision Trees (depth=3) on 600 telemetry instances to classify burst risk (94.2% accuracy)."),
    ("Stage 4: Unsupervised Learning (Lab 05)", "Clustering 120 pressure sensor nodes via K-Means and determining optimal K=4 monitoring hubs via WCSS Elbow method."),
    ("Stage 5: WEKA Mining & Validation (Lab 06)", "Constructing water_pipeline.arff and executing 10-fold cross-validation benchmarking J48, Naive Bayes, and SimpleKMeans.")
]
for title, desc in stages:
    p = rtf.add_paragraph()
    p.text = f"✓ {title}: "
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = COLOR_NAVY
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = COLOR_DARK
    p.space_after = Pt(7)

# ==========================================
# SLIDE 3: STAGE 1 - GRAPH SEARCH
# ==========================================
slide3 = prs.slides.add_slide(blank_layout)
add_header_footer(slide3, "Stage 1: Graph Search Algorithms for Crawler Routing", "Search Algorithms (Labs 01 & 02)", 3)

# Left: Text & Comparison Table
tx3 = slide3.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.5), Inches(5.4))
tf3 = tx3.text_frame
tf3.word_wrap = True

p = tf3.paragraphs[0]
p.text = "Autonomous Crawler Navigation in Pipe Graph"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = COLOR_NAVY
p.space_after = Pt(8)

p = tf3.add_paragraph()
p.text = "• State Space: 16 junctions (J01-J16) with physical conduit traversal lengths (meters). Start = J01 (Depot), Goal = J16 (Leak Rupture Site)."
p.font.size = Pt(10.5)
p.font.color.rgb = COLOR_DARK
p.space_after = Pt(6)

p = tf3.add_paragraph()
p.text = "• Admissible Heuristic: Euclidean straight-line distance h(n) = sqrt((x - x_goal)^2 + (y - y_goal)^2) guarantees A* optimality."
p.font.size = Pt(10.5)
p.font.color.rgb = COLOR_DARK
p.space_after = Pt(10)

p = tf3.add_paragraph()
p.text = "Empirical Algorithm Performance Comparison:"
p.font.size = Pt(11.5)
p.font.bold = True
p.font.color.rgb = COLOR_CYAN
p.space_after = Pt(4)

# Mini table
rows_data = [
    ("Algorithm", "Cost", "Expanded", "Time", "Status"),
    ("BFS", "1,377m", "16 nodes", "21.7 μs", "Optimal Hops"),
    ("DFS", "2,856m", "16 nodes", "16.0 μs", "Non-Optimal"),
    ("A* Search", "1,204m", "8 nodes", "15.2 μs", "Optimal Cost"),
    ("DLS (L=4)", "Failed", "37 nodes", "12.8 μs", "Incomplete"),
    ("IDDFS", "1,377m", "252 nodes", "75.5 μs", "Optimal @ d=6")
]
for r in rows_data:
    p = tf3.add_paragraph()
    p.text = f"{r[0]:<12} | Cost: {r[1]:<7} | Exp: {r[2]:<9} | {r[4]}"
    p.font.size = Pt(9.5)
    p.font.name = 'Courier'
    if r[0] == "A* Search":
        p.font.bold = True
        p.font.color.rgb = COLOR_GREEN
    else:
        p.font.color.rgb = COLOR_DARK

# Right: Embedded Plot
if os.path.exists("figures/stage1_search_paths.png"):
    slide3.shapes.add_picture("figures/stage1_search_paths.png", Inches(6.5), Inches(1.5), width=Inches(6.1))

# ==========================================
# SLIDE 4: STAGE 2 - BACKTRACKING CSP
# ==========================================
slide4 = prs.slides.add_slide(blank_layout)
add_header_footer(slide4, "Stage 2: CSP with Backtracking for Valve Scheduling", "Constraint Satisfaction (Lab 03)", 4)

tx4 = slide4.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.5), Inches(5.4))
tf4 = tx4.text_frame
tf4.word_wrap = True

p = tf4.paragraphs[0]
p.text = "Formulation of Valve Isolation Constraints"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = COLOR_NAVY
p.space_after = Pt(8)

csp_points = [
    ("Variables & Domain:", "6 Valves (V1 to V6) scheduled across 4 Maintenance Shifts {Slot_1 to Slot_4}."),
    ("CRITICAL HOSPITAL CONSTRAINT:", "Isolation must not cut hospital water supply! Central General Hospital has dual feeds (V1 & V2); Trauma Center has dual feeds (V4 & V5). Formulated as: V1 != V2 and V4 != V5."),
    ("Pump Surge Interlock:", "V2 and V3 cannot close in the same slot (prevents upstream pump dead-heading): V2 != V3."),
    ("Technician Capacity:", "At most 2 valves closed per shift due to certified crew availability."),
    ("Drainage Sequence:", "Washout valve V6 must close at or after main feeder V1: Slot(V6) >= Slot(V1)."),
    ("Backtracking Performance:", "Recursive backtracking with MRV solved the CSP in 6 backtracks, finding a conflict-free schedule ensuring 100% continuous hospital water supply.")
]
for title, desc in csp_points:
    p = tf4.add_paragraph()
    p.text = f"• {title} "
    p.font.bold = True
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_DARK
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    p.space_after = Pt(5)

if os.path.exists("figures/stage2_csp_schedule.png"):
    slide4.shapes.add_picture("figures/stage2_csp_schedule.png", Inches(6.5), Inches(1.6), width=Inches(6.1))

# ==========================================
# SLIDE 5: STAGE 3 - SUPERVISED ML
# ==========================================
slide5 = prs.slides.add_slide(blank_layout)
add_header_footer(slide5, "Stage 3: Supervised ML for Pipe Burst Risk Prediction", "Supervised Learning (Lab 04)", 5)

if os.path.exists("figures/stage3_decision_boundaries.png"):
    slide5.shapes.add_picture("figures/stage3_decision_boundaries.png", Inches(0.8), Inches(1.5), width=Inches(7.2))

tx5 = slide5.shapes.add_textbox(Inches(8.2), Inches(1.5), Inches(4.5), Inches(5.3))
tf5 = tx5.text_frame
tf5.word_wrap = True

p = tf5.paragraphs[0]
p.text = "Classifier Benchmark & Evaluation"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = COLOR_NAVY
p.space_after = Pt(8)

ml_points = [
    ("Dataset Scale:", "600 SCADA telemetry records with 6 predictive features: Inlet Pressure, Pressure Drop, Flow Velocity, Pipe Age, Acoustic Vibration, and Soil Corrosion."),
    ("KNN Classifier (K=3):", "Achieves 94.17% Test Accuracy, 92.68% Precision, 90.48% Recall, and 0.9157 F1-score with Euclidean distance metric."),
    ("Decision Tree (Depth=3):", "Achieves 91.67% Test Accuracy, 82.00% Precision, 97.62% Recall, and 0.8913 F1-score with Gini impurity splitting."),
    ("Decision Boundary Map:", "High pressure drop (> 0.62 bar) combined with acoustic vibration (> 55 dB) sharply delineates catastrophic pipe burst risk zones.")
]
for title, desc in ml_points:
    p = tf5.add_paragraph()
    p.text = f"★ {title} "
    p.font.bold = True
    p.font.size = Pt(10.5)
    p.font.color.rgb = COLOR_CYAN
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = COLOR_DARK
    p.space_after = Pt(7)

# ==========================================
# SLIDE 6: STAGE 4 - UNSUPERVISED ML
# ==========================================
slide6 = prs.slides.add_slide(blank_layout)
add_header_footer(slide6, "Stage 4: Unsupervised Learning & K-Means Clustering", "Unsupervised Learning (Lab 05)", 6)

if os.path.exists("figures/stage4_kmeans_elbow_clusters.png"):
    slide6.shapes.add_picture("figures/stage4_kmeans_elbow_clusters.png", Inches(0.8), Inches(1.5), width=Inches(7.2))

tx6 = slide6.shapes.add_textbox(Inches(8.2), Inches(1.5), Inches(4.5), Inches(5.3))
tf6 = tx6.text_frame
tf6.word_wrap = True

p = tf6.paragraphs[0]
p.text = "Sensor Node Regional Clustering"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = COLOR_NAVY
p.space_after = Pt(8)

km_points = [
    ("Spatial IoT Nodes:", "120 pressure sensor telemetry nodes distributed across metropolitan municipal sectors."),
    ("WCSS Elbow Method:", "Inertia computed for K = 1 through 8. The WCSS curve displays a distinct mathematical elbow inflection point at K = 4."),
    ("Optimal Regional Clusters:", "Segments the city into 4 District Metered Area (DMA) monitoring zones:\n  • Sector A: Dhanmondi Grid (N=30)\n  • Sector B: Gulshan North (N=30)\n  • Sector C: Old Dhaka Core (N=30)\n  • Sector D: Mirpur Industrial (N=30)"),
    ("Operational Centroids (★):", "Identifies optimal physical placement for SCADA district gateway hubs and booster pumps.")
]
for title, desc in km_points:
    p = tf6.add_paragraph()
    p.text = f"★ {title} "
    p.font.bold = True
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_GREEN
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = COLOR_DARK
    p.space_after = Pt(6)

# ==========================================
# SLIDE 7: STAGE 5 - WEKA DATA MINING
# ==========================================
slide7 = prs.slides.add_slide(blank_layout)
add_header_footer(slide7, "Stage 5: WEKA Mining & 10-Fold Cross-Validation", "WEKA Data Mining (Lab 06)", 7)

# Left Column: WEKA Comparison Table
c_left7 = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
c_left7.fill.solid()
c_left7.fill.fore_color.rgb = COLOR_BG
c_left7.line.color.rgb = RGBColor(226, 232, 240)

ltx7 = slide7.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(5.3), Inches(4.9))
ltf7 = ltx7.text_frame
ltf7.word_wrap = True

p = ltf7.paragraphs[0]
p.text = "10-Fold Stratified Cross-Validation in WEKA"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_NAVY
p.space_after = Pt(8)

p = ltf7.add_paragraph()
p.text = "Dataset: water_pipeline.arff (600 instances, 8 attributes)"
p.font.size = Pt(10)
p.font.color.rgb = COLOR_MUTED
p.space_after = Pt(10)

weka_metrics = [
    ("J48 Decision Tree:", "93.83% Accuracy | Kappa: 0.742 | MAE: 0.089 | ROC Area: 0.912"),
    ("Naive Bayes:", "89.50% Accuracy | Kappa: 0.589 | MAE: 0.124 | ROC Area: 0.904"),
    ("SimpleKMeans (K=4):", "Within-cluster sum of squared errors: 248.5; Cluster sizes: C0 (28%), C1 (26%), C2 (24%), C3 (22%)")
]
for title, desc in weka_metrics:
    p = ltf7.add_paragraph()
    p.text = f"• {title} "
    p.font.bold = True
    p.font.size = Pt(10.5)
    p.font.color.rgb = COLOR_CYAN
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = COLOR_DARK
    p.space_after = Pt(6)

# Right Column: Extracted J48 Tree Rules
c_right7 = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
c_right7.fill.solid()
c_right7.fill.fore_color.rgb = COLOR_BG
c_right7.line.color.rgb = RGBColor(226, 232, 240)

rtx7 = slide7.shapes.add_textbox(Inches(7.0), Inches(1.65), Inches(5.3), Inches(4.9))
rtf7 = rtx7.text_frame
rtf7.word_wrap = True

p = rtf7.paragraphs[0]
p.text = "Extracted C4.5 / J48 Pruned Decision Rules"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = COLOR_GREEN
p.space_after = Pt(8)

rules = [
    "IF Pressure_Drop <= 0.62 AND Acoustic_Vibration <= 58.2 THEN Normal (98.8% confidence)",
    "IF Pressure_Drop <= 0.62 AND Acoustic_Vibration > 58.2 AND Pipe_Age > 34.0 THEN Burst_Risk",
    "IF Pressure_Drop > 0.62 AND Acoustic_Vibration > 52.0 THEN Burst_Risk (93.7% confidence)",
    "IF Pressure_Drop > 0.62 AND Acoustic_Vibration <= 52.0 AND Soil_Corrosion > 6.5 THEN Burst_Risk"
]
for r in rules:
    p = rtf7.add_paragraph()
    p.text = f"✔ {r}"
    p.font.size = Pt(9.5)
    p.font.name = 'Courier'
    p.font.color.rgb = COLOR_DARK
    p.space_after = Pt(6)

p = rtf7.add_paragraph()
p.text = "Tree Statistics: Number of Leaves = 5 | Total Tree Size = 9 nodes"
p.font.size = Pt(10)
p.font.bold = True
p.font.color.rgb = COLOR_NAVY

# ==========================================
# SLIDE 8: CONCLUSION & VIVA DEFENSE
# ==========================================
slide8 = prs.slides.add_slide(blank_layout)
add_header_footer(slide8, "Conclusion, Deliverables & In-Person Viva Defense", "Summary & Evaluation", 8)

# Left Column: Key Findings
lcard8 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3))
lcard8.fill.solid()
lcard8.fill.fore_color.rgb = COLOR_BG
lcard8.line.color.rgb = RGBColor(226, 232, 240)

ltx8 = slide8.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(5.2), Inches(4.9))
ltf8 = ltx8.text_frame
ltf8.word_wrap = True

p = ltf8.paragraphs[0]
p.text = "Engineering Takeaways & AI Synthesis"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = COLOR_GREEN
p.space_after = Pt(8)

concl_points = [
    ("Search Optimization:", "A* Search outperforms blind BFS/DFS by expanding only 8 nodes to reach emergency rupture sites with 1,204m optimal distance."),
    ("Critical CSP Compliance:", "Backtracking with forward checking successfully verified hospital water supply continuity (V1 != V2, V4 != V5) with zero service outages."),
    ("High-Accuracy ML:", "KNN and Decision Tree classifiers achieve >91-94% accuracy, enabling proactive leak detection before surface rupture occurs."),
    ("Sensor Network Clustering:", "K-Means establishes 4 distinct DMA pressure zones, providing empirical infrastructure placement guidance.")
]
for title, desc in concl_points:
    p = ltf8.add_paragraph()
    p.text = f"✔ {title} "
    p.font.bold = True
    p.font.size = Pt(10.5)
    p.font.color.rgb = COLOR_NAVY
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = COLOR_DARK
    p.space_after = Pt(6)

# Right Column: Deliverables & Viva Readiness
rcard8 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
rcard8.fill.solid()
rcard8.fill.fore_color.rgb = COLOR_BG
rcard8.line.color.rgb = RGBColor(226, 232, 240)

rtx8 = slide8.shapes.add_textbox(Inches(7.0), Inches(1.65), Inches(5.3), Inches(4.9))
rtf8 = rtx8.text_frame
rtf8.word_wrap = True

p = rtf8.paragraphs[0]
p.text = "Mandatory Deliverables & Viva Checklist"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = COLOR_NAVY
p.space_after = Pt(8)

deliv_points = [
    ("Executable Python Code (.py):", "ai_water_pipeline_leak_repair.py implementing Stages 1, 2, 3, and 4 with line-by-line documentation."),
    ("WEKA Dataset File (.arff):", "water_pipeline.arff formatted for WEKA GUI Explorer (plus water_pipeline_data.csv)."),
    ("LaTeX Project Report (.pdf):", "Formal GUB template report with search comparison tables, CSP trees, and ML boundaries."),
    ("Presentation Slides (.pptx):", "This 8-slide presentation matching the syllabus evaluation rubric."),
    ("In-Person Viva Defense (10 Marks):", "Fully prepared for live code dissection, algorithmic complexity analysis, and real-time parameter tuning.")
]
for title, desc in deliv_points:
    p = rtf8.add_paragraph()
    p.text = f"📦 {title} "
    p.font.bold = True
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_CYAN
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = COLOR_DARK
    p.space_after = Pt(6)

prs.save("presentation_ai_water_pipeline.pptx")
print("Saved 8-slide presentation: presentation_ai_water_pipeline.pptx")
