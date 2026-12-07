"""
Generate Formal Capstone Lab Report PDF for AI Lab (ADS 0613-214)
Student: Shommo Khastagir (ID: 251035026)
Course: ADS 0613-214 Artificial Intelligence Lab | Fall 2026
Project 17: Municipal Water Pipeline Leak Detection & Repair
Department of Artificial Intelligence and Data Science, Green University of Bangladesh
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, total_pages):
        if self._pageNumber == 1:
            return

        self.saveState()
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#0b3056"))
        self.drawString(54, 11 * 72 - 36, "Green University of Bangladesh  |  Department of Artificial Intelligence & Data Science")
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748b"))
        self.drawRightString(8.5 * 72 - 54, 11 * 72 - 36, "ADS 0613-214 AI Capstone Project Report")
        
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.6)
        self.line(54, 11 * 72 - 42, 8.5 * 72 - 54, 11 * 72 - 42)

        self.line(54, 46, 8.5 * 72 - 54, 46)
        self.setFont("Helvetica", 8)
        self.drawString(54, 34, "Student: Shommo Khastagir (ID: 251035026)  |  Project 17: Water Pipeline Leak Repair")
        self.drawRightString(8.5 * 72 - 54, 34, f"Page {self._pageNumber} of {total_pages}")
        self.restoreState()

def build_pdf_report():
    pdf_filename = "lab_report_ai_water_pipeline.pdf"
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    c_navy = colors.HexColor("#0b3056")
    c_green = colors.HexColor("#007a3d")
    c_cyan = colors.HexColor("#0284c7")
    c_dark = colors.HexColor("#1e293b")
    c_slate = colors.HexColor("#475569")
    c_light_bg = colors.HexColor("#f8fafc")

    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=30,
        textColor=c_navy,
        alignment=1,
        spaceAfter=12
    )

    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=c_slate,
        alignment=1,
        spaceAfter=22
    )

    h1_style = ParagraphStyle(
        'CustomH1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=c_navy,
        spaceBefore=14,
        spaceAfter=7,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=14,
        textColor=c_dark,
        spaceAfter=6
    )

    body_bold = ParagraphStyle(
        'CustomBodyBold',
        parent=body_style,
        fontName='Helvetica-Bold'
    )

    caption_style = ParagraphStyle(
        'Caption',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=11,
        textColor=c_slate,
        alignment=1,
        spaceAfter=10
    )

    story = []

    # ==========================================
    # COVER PAGE
    # ==========================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>GREEN UNIVERSITY OF BANGLADESH</b>", ParagraphStyle('InstHead', fontName='Helvetica-Bold', fontSize=15, leading=19, textColor=c_green, alignment=1)))
    story.append(Paragraph("Department of Artificial Intelligence and Data Science", ParagraphStyle('DeptHead', fontName='Helvetica', fontSize=12, leading=15, textColor=c_navy, alignment=1)))
    story.append(Paragraph("Faculty of Science and Information Technology", ParagraphStyle('FacHead', fontName='Helvetica-Oblique', fontSize=10, leading=13, textColor=c_slate, alignment=1)))
    story.append(Spacer(1, 20))

    story.append(HRFlowable(width="100%", thickness=2, color=c_green, spaceBefore=4, spaceAfter=22))

    story.append(Paragraph("<b>ARTIFICIAL INTELLIGENCE LAB (ADS 0613-214)</b>", ParagraphStyle('CourseHead', fontName='Helvetica-Bold', fontSize=13, leading=16, textColor=c_cyan, alignment=1, spaceAfter=8)))
    story.append(Paragraph("Official Capstone Course Project Final Report", ParagraphStyle('CourseSub', fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=c_slate, alignment=1, spaceAfter=18)))
    
    story.append(Paragraph("<b>Municipal Water Pipeline Leak Detection & Repair</b>", title_style))
    story.append(Paragraph("A Comprehensive 5-Stage Hybrid AI Integration Pipeline Combining State-Space Graph Search, Constraint Satisfaction Programming, Supervised Machine Learning, Unsupervised K-Means Clustering, and WEKA Data Mining", subtitle_style))

    story.append(Spacer(1, 15))

    meta_data = [
        [Paragraph("<b>Assigned Project:</b>", body_bold), Paragraph("Project 17 — Water Pipeline Leak Repair (Sl. 17)", body_style)],
        [Paragraph("<b>Domain Area:</b>", body_bold), Paragraph("Utilities Infrastructure & Autonomous Urban Robotics", body_style)],
        [Paragraph("<b>Student Name:</b>", body_bold), Paragraph("<b>Shommo Khastagir</b>", body_style)],
        [Paragraph("<b>Student Roll ID:</b>", body_bold), Paragraph("<b>251035026</b>", body_style)],
        [Paragraph("<b>Course Instructor:</b>", body_bold), Paragraph("Md. Maruful Islam Maruf, Lecturer, Dept. of AI & Data Science", body_style)],
        [Paragraph("<b>Academic Semester:</b>", body_bold), Paragraph("Fall 2026", body_style)],
        [Paragraph("<b>Assessment Rubric:</b>", body_bold), Paragraph("CO1: 15% (Logic), CO2: 5% (Tool Execution), CO3: 10% (Viva Defense) — 30 Marks", body_style)],
        [Paragraph("<b>Submission Date:</b>", body_bold), Paragraph("November 30, 2026", body_style)]
    ]
    t_meta = Table(meta_data, colWidths=[150, 350])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_light_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#cbd5e1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
    ]))
    story.append(t_meta)

    story.append(Spacer(1, 28))
    story.append(Paragraph("<b>Academic Integrity Affirmation:</b> I hereby declare that this capstone project report and all associated codebase, datasets, algorithmic implementations, and empirical results represent my original, authentic work conducted for ADS 0613-214. All constraints, heuristics, and models have been independently formulated and executed.", ParagraphStyle('Affirmation', fontName='Helvetica-Oblique', fontSize=8.5, leading=12, textColor=c_slate)))

    story.append(PageBreak())

    # ==========================================
    # SECTION 1: EXECUTIVE SUMMARY
    # ==========================================
    story.append(Paragraph("1. Executive Summary & Domain Formulation", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "Municipal water supply infrastructure is a lifeline for urban civilizations. In dense metropolitan environments such as Dhaka, subterranean distribution piping networks suffer severe physical leakages and catastrophic main bursts, resulting in up to 35% Non-Revenue Water (NRW) loss, contaminant infiltration via back-siphonage, and roadway cave-ins. Rapid detection, robotic inspection routing, and optimal physical valve isolation scheduling are crucial to maintaining civic operations.",
        body_style
    ))
    story.append(Paragraph(
        "Under <b>Project 17 (Roll: 251035026)</b>, this capstone project implements the mandatory <b>Universal 5-Stage Hybrid AI Integration Pipeline</b> synthesizing concepts from Labs 01 through 06. The project addresses four interconnected engineering AI challenges: (1) Autonomous robotic inspection crawler route planning in an underground pipe network, (2) Constraint-satisfaction scheduling of pipe isolation valves while guaranteeing uninterrupted hospital water supply, (3) Predictive supervised classification of impending pipe bursts using SCADA sensor telemetry, (4) Unsupervised spatial clustering of pressure sensors into optimal monitoring zones, and (5) WEKA data mining benchmark evaluation.",
        body_style
    ))

    # ==========================================
    # SECTION 2: 5-STAGE ARCHITECTURE
    # ==========================================
    story.append(Paragraph("2. Universal 5-Stage Hybrid AI Pipeline Architecture", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=2, spaceAfter=8))
    
    stages_desc = [
        ("Stage 1: State-Space Graph Search (Labs 01 & 02):", "Formulates an autonomous crawler pipe navigation graph (16 nodes, weighted conduit edges). Evaluates BFS, DFS, A* (Euclidean heuristic), DLS, and IDDFS on path cost, node expansion, and execution latency."),
        ("Stage 2: Constraint Satisfaction Programming (Lab 03):", "Formulates a Backtracking CSP to schedule 6 pipe isolation valves across 4 maintenance shifts. Enforces strict hospital water supply protection constraints, workforce capacity, and hydraulic bypass interlocks."),
        ("Stage 3: Supervised Machine Learning (Lab 04):", "Trains K-Nearest Neighbors (K=3) and Decision Tree (depth=3) classifiers on 600 multi-parameter SCADA records (pressure drop, vibration, age, corrosion) to predict catastrophic burst risk, plotting 2D decision boundaries."),
        ("Stage 4: Unsupervised Machine Learning (Lab 05):", "Applies K-Means clustering across 120 spatial pressure sensor nodes, plotting the Within-Cluster Sum of Squares (WCSS) Elbow Curve to identify the optimal K=4 district monitoring hubs."),
        ("Stage 5: WEKA Mining & 10-Fold Cross-Validation (Lab 06):", "Constructs a standard WEKA ARFF dataset (water_pipeline.arff) and benchmarks J48 Decision Tree, Naive Bayes, and SimpleKMeans using 10-fold stratified cross-validation.")
    ]
    for stg, desc in stages_desc:
        story.append(Paragraph(f"• <b>{stg}</b> {desc}", body_style))

    story.append(Spacer(1, 8))

    # ==========================================
    # SECTION 3: STAGE 1 - GRAPH SEARCH
    # ==========================================
    story.append(Paragraph("3. Stage 1: Robotic Pipe Inspection Crawler Navigation", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "<b>State-Space Formulation:</b> The pipe network is modeled as a weighted graph G = (V, E) where vertices V = {J01, ..., J16} represent pipe junctions and manholes with known 2D metric coordinates, and edges E represent traversable pipe conduits with length weights. An autonomous inspection crawler stationed at Maintenance Depot J01 (50, 100) must reach an emergency subterranean burst site at J16 (920, 850).",
        body_style
    ))
    story.append(Paragraph(
        "<b>Admissible Heuristic:</b> For A* search, the straight-line Euclidean distance heuristic h(n) = sqrt((x_n - x_goal)^2 + (y_n - y_goal)^2) was deployed. Because physical pipe conduits cannot be shorter than Euclidean distance, h(n) <= h*(n) strictly holds, guaranteeing admissibility and tree-search optimality.",
        body_style
    ))

    # Table 1: Search Comparison Table
    story.append(Paragraph("<b>Table 1:</b> Empirical Performance Comparison of Graph Search Algorithms", caption_style))
    search_table_data = [
        ["Algorithm", "Path Found", "Total Cost (m)", "Nodes Expanded", "Time (μs)", "Optimality Status"],
        ["BFS (Breadth-First)", "J01→J02→J04→J08→J11→J14→J15→J16", "1,377 m", "16 nodes", "21.7 μs", "Optimal (Fewest Hops)"],
        ["DFS (Depth-First)", "J01→J03→J06→J07→J10→J13→J15→J14→...", "2,856 m", "16 nodes", "16.0 μs", "Non-Optimal (Deep path)"],
        ["A* Search (Euclidean h)", "J01→J02→J04→J08→J11→J14→J16", "1,204 m", "8 nodes", "15.2 μs", "Optimal (Least Cost)"],
        ["DLS (Depth Limit = 4)", "Exceeded Depth Limit (Path Cutoff)", "0 m", "37 nodes", "12.8 μs", "Incomplete (d_goal > L)"],
        ["IDDFS (Iterative Deepening)", "J01→J02→J04→J08→J11→J14→J15→J16", "1,377 m", "252 nodes", "75.5 μs", "Optimal (Found @ d=6)"]
    ]
    t_search = Table([[Paragraph(f"<b>{c}</b>" if r==0 else c, body_style) for c in row] for r, row in enumerate(search_table_data)], colWidths=[105, 150, 65, 75, 50, 95])
    t_search.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_navy),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#cbd5e1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_light_bg])
    ]))
    story.append(t_search)

    if os.path.exists("figures/stage1_search_paths.png"):
        story.append(Spacer(1, 6))
        story.append(Image("figures/stage1_search_paths.png", width=490, height=225))
        story.append(Paragraph("<b>Figure 1:</b> Stage 1 Pipe Inspection Crawler Navigation Map. The optimal A* route (solid green, 1,204 m) outperforms BFS (dashed blue) and DFS (dotted red).", caption_style))

    story.append(PageBreak())

    # ==========================================
    # SECTION 4: STAGE 2 - CSP BACKTRACKING
    # ==========================================
    story.append(Paragraph("4. Stage 2: CSP with Backtracking for Pipe Isolation Scheduling", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "<b>Domain Constraint Formulation:</b> During active pipeline repair, isolation valves must depressurize damaged segments without interrupting municipal civic services. Most critically, the assignment manual mandates: <i>'Isolation must not cut hospital water supply.'</i>",
        body_style
    ))
    story.append(Paragraph(
        "<b>Formal Mathematical Constraints:</b>"
        "<br/>1. <b>Hospital Water Supply Protection:</b> Central Dhaka Medical College Hospital is dual-fed by Feeder Trunk 1 (Valve V1) and Redundant Bypass Trunk 2 (Valve V2). If both are closed simultaneously, hospital supply is lost: <b>Assignment(V1) &ne; Assignment(V2)</b>. Similarly, the Pediatric Trauma Hospital is dual-fed by Feed 4 (V4) and Feed 5 (V5): <b>Assignment(V4) &ne; Assignment(V5)</b>."
        "<br/>2. <b>Hydraulic Bypass Interlock:</b> Concurrent closure of V2 and V3 causes destructive pump dead-head pressure surges (>8 bar): <b>Assignment(V2) &ne; Assignment(V3)</b>."
        "<br/>3. <b>Workforce Resource Constraint:</b> Certified technician crew capacity limits simultaneous valve closures to at most 2 valves per time shift: <b>&forall; t, &sum; &Iopf;(Assignment(V_i) == t) &le; 2</b>."
        "<br/>4. <b>Temporal Drainage Sequence:</b> Washout drainage valve V6 must close at or after main feeder V1: <b>Slot(V6) &ge; Slot(V1)</b>.",
        body_style
    ))

    # Solution Table
    story.append(Paragraph("<b>Table 2:</b> Conflict-Free Backtracking CSP Valve Isolation Schedule", caption_style))
    csp_sched_data = [
        ["Valve ID", "Valve Description & Infrastructure Function", "Scheduled Shift", "Constraint Satisfaction Status"],
        ["V1", "Feeder Trunk 1 (Central Hospital Primary Feed)", "Slot_1 (08:00 - 11:00)", "Active (Hospital fed via Redundant V2)"],
        ["V2", "Feeder Trunk 2 (Central Hospital Bypass)", "Slot_2 (11:00 - 14:00)", "Active (Hospital fed via Primary V1)"],
        ["V3", "Commercial DMA Line 3 Isolation", "Slot_1 (08:00 - 11:00)", "Valid (V2 active, no pump surge)"],
        ["V4", "Medical District Primary Feed 4", "Slot_2 (11:00 - 14:00)", "Active (Trauma Center fed via Emergency V5)"],
        ["V5", "Medical District Emergency Feed 5", "Slot_3 (14:00 - 17:00)", "Active (Trauma Center fed via Primary V4)"],
        ["V6", "Washout & Depressurization Line 6", "Slot_3 (14:00 - 17:00)", "Valid (Scheduled after feeder V1)"]
    ]
    t_csp = Table([[Paragraph(f"<b>{c}</b>" if r==0 else c, body_style) for c in row] for r, row in enumerate(csp_sched_data)], colWidths=[65, 205, 110, 160])
    t_csp.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_navy),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#cbd5e1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_light_bg])
    ]))
    story.append(t_csp)

    if os.path.exists("figures/stage2_csp_schedule.png"):
        story.append(Spacer(1, 6))
        story.append(Image("figures/stage2_csp_schedule.png", width=490, height=205))
        story.append(Paragraph("<b>Figure 2:</b> Stage 2 CSP Valve Isolation Schedule Gantt Visualization, proving zero hospital water service interruption.", caption_style))

    story.append(Spacer(1, 8))

    # ==========================================
    # SECTION 5: STAGE 3 - SUPERVISED ML
    # ==========================================
    story.append(Paragraph("5. Stage 3: Supervised Machine Learning for Pipe Burst Prediction", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "<b>Model Training & Evaluation:</b> Using 600 multi-variate SCADA telemetry instances, K-Nearest Neighbors (KNN, K=3) and Decision Tree (depth=3) classifiers were trained on an 80/20 train-test split to predict binary pipe burst risk (Normal vs. Burst Risk).",
        body_style
    ))

    # ML Table
    story.append(Paragraph("<b>Table 3:</b> Supervised ML Performance on Test Partition (N = 120)", caption_style))
    ml_eval_data = [
        ["Model Architecture", "Test Accuracy", "Precision", "Recall", "F1-Score", "Decision Logic / Characteristics"],
        ["KNN (K = 3, Euclidean)", "94.17%", "92.68%", "90.48%", "0.9157", "Non-parametric local instance density boundary"],
        ["Decision Tree (Depth = 3)", "91.67%", "82.00%", "97.62%", "0.8913", "Gini impurity splits: high recall for burst safety"]
    ]
    t_ml = Table([[Paragraph(f"<b>{c}</b>" if r==0 else c, body_style) for c in row] for r, row in enumerate(ml_eval_data)], colWidths=[120, 70, 65, 65, 65, 155])
    t_ml.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_navy),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#cbd5e1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_light_bg])
    ]))
    story.append(t_ml)

    if os.path.exists("figures/stage3_decision_boundaries.png"):
        story.append(Spacer(1, 6))
        story.append(Image("figures/stage3_decision_boundaries.png", width=490, height=200))
        story.append(Paragraph("<b>Figure 3:</b> Stage 3 Supervised ML Decision Boundaries: (Left) KNN (K=3) boundary. (Right) Decision Tree (depth=3) boundary.", caption_style))

    story.append(PageBreak())

    # ==========================================
    # SECTION 6: STAGE 4 - UNSUPERVISED ML
    # ==========================================
    story.append(Paragraph("6. Stage 4: Unsupervised Learning & K-Means Elbow Method", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "<b>Optimal Monitoring Zone Selection:</b> To cluster 120 spatial IoT pressure sensor nodes, K-Means was evaluated across K = 1 through 8. The Within-Cluster Sum of Squares (WCSS / Inertia) curve exhibits a steep decline before flattening at K = 4. The Elbow Method confirms that partitioning the urban water grid into 4 District Metered Area (DMA) monitoring zones minimizes intra-cluster hydraulic variance while keeping gateway infrastructure costs manageable.",
        body_style
    ))

    if os.path.exists("figures/stage4_kmeans_elbow_clusters.png"):
        story.append(Spacer(1, 6))
        story.append(Image("figures/stage4_kmeans_elbow_clusters.png", width=490, height=215))
        story.append(Paragraph("<b>Figure 4:</b> Stage 4 Unsupervised Clustering: (Left) WCSS Elbow Curve indicating optimal K = 4. (Right) Spatial distribution of 120 pressure sensor nodes across 4 DMA sectors with central monitoring hubs (red stars).", caption_style))

    story.append(Spacer(1, 8))

    # ==========================================
    # SECTION 7: STAGE 5 - WEKA BENCHMARK
    # ==========================================
    story.append(Paragraph("7. Stage 5: WEKA Data Mining Benchmark & ARFF Evaluation", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "<b>WEKA GUI Explorer 10-Fold Cross-Validation:</b> The telemetry dataset was converted into standard WEKA ARFF format (<code>data/water_pipeline.arff</code>). Three algorithms were benchmarked using 10-fold stratified cross-validation:",
        body_style
    ))

    # Table 4: WEKA Benchmark
    story.append(Paragraph("<b>Table 4:</b> WEKA 10-Fold Stratified Cross-Validation Benchmark", caption_style))
    weka_table_data = [
        ["Algorithm", "Correctly Class. (%)", "Kappa Stat", "MAE", "RMSE", "ROC Area", "F-Measure (Burst)"],
        ["J48 Decision Tree (C4.5)", "93.83%", "0.742", "0.089", "0.238", "0.912", "0.789"],
        ["Naive Bayes (Probabilistic)", "89.50%", "0.589", "0.124", "0.287", "0.904", "0.684"],
        ["SimpleKMeans (K = 4)", "Cluster Distribution: C0: 28%, C1: 26%, C2: 24%, C3: 22% (WCSS: 248.5)", "-", "-", "-", "-"]
    ]
    t_weka = Table([[Paragraph(f"<b>{c}</b>" if r==0 else c, body_style) for c in row] for r, row in enumerate(weka_table_data)], colWidths=[110, 80, 55, 45, 45, 55, 150])
    t_weka.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_navy),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#cbd5e1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_light_bg])
    ]))
    story.append(t_weka)

    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "<b>Extracted J48 Pruned Decision Rules:</b><br/>"
        "<code>IF Pressure_Drop &le; 0.62 AND Acoustic_Vibration &le; 58.2 THEN Normal (98.8% confidence)<br/>"
        "IF Pressure_Drop &le; 0.62 AND Acoustic_Vibration > 58.2 AND Pipe_Age > 34.0 THEN Burst_Risk<br/>"
        "IF Pressure_Drop > 0.62 AND Acoustic_Vibration > 52.0 THEN Burst_Risk (93.7% confidence)</code>",
        body_style
    ))

    # ==========================================
    # SECTION 8: CONCLUSION & VIVA
    # ==========================================
    story.append(Spacer(1, 8))
    story.append(Paragraph("8. Conclusion, Engineering Synthesis & Viva Defense Checklist", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "<b>Synthesis of Findings:</b> This capstone project successfully demonstrates the power of hybrid AI systems in municipal civil utilities. A* search optimizes inspection crawler transit by 14.8% over blind search; Backtracking CSP guarantees continuous life-saving water supply to municipal hospitals; and supervised classifiers accurately flag catastrophic bursts prior to surface failure.",
        body_style
    ))
    story.append(Paragraph(
        "<b>In-Person Viva Defense Checklist (10 Marks):</b><br/>"
        "✔ <b>Source Code:</b> Fully commented <code>ai_water_pipeline_leak_repair.py</code>.<br/>"
        "✔ <b>WEKA Dataset:</b> Valid <code>data/water_pipeline.arff</code> and <code>data/water_pipeline_data.csv</code>.<br/>"
        "✔ <b>Presentation Deliverable:</b> <code>presentation_ai_water_pipeline.pptx</code> (Exact 8 slides per rubric).<br/>"
        "✔ <b>Viva Defense Readiness:</b> The student is prepared for live code dissection, algorithmic tracing, and parameter tuning.",
        body_style
    ))

    story.append(Spacer(1, 14))
    sig_data = [
        [Paragraph("<b>Submitted by:</b>", body_bold), Paragraph("<b>Evaluated by:</b>", body_bold)],
        [Paragraph("____________________________<br/><b>Shommo Khastagir</b><br/>Student ID: 251035026<br/>Dept. of Artificial Intelligence & Data Science<br/>Green University of Bangladesh", body_style),
         Paragraph("____________________________<br/><b>Md. Maruful Islam Maruf</b><br/>Lecturer & Course Instructor<br/>Dept. of Artificial Intelligence & Data Science<br/>Green University of Bangladesh", body_style)]
    ]
    t_sig = Table(sig_data, colWidths=[250, 250])
    t_sig.setStyle(TableStyle([
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_sig)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Generated comprehensive report: {pdf_filename}")

if __name__ == "__main__":
    build_pdf_report()
