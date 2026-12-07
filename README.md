# 🚰 Municipal Water Pipeline Leak Detection & Repair
### Comprehensive 5-Stage Hybrid AI Integration Pipeline (Labs 01–06 Integration)
**Department of Artificial Intelligence and Data Science | Green University of Bangladesh**

---

## 📌 Project & Academic Metadata
* **Course Code & Title:** ADS 0613-214: Artificial Intelligence Lab (Fall 2026)
* **Assigned Project:** Project 17 — Water Pipeline Leak Repair (Sl. 17)
* **Domain Area:** Utilities Infrastructure & Autonomous Urban Robotics
* **Student Name:** **Shommo Khastagir**
* **Student Roll ID:** **251035026**
* **Course Instructor:** **Md. Maruful Islam Maruf**, Lecturer, Dept. of AI & Data Science
* **Institution:** Green University of Bangladesh (GUB)

---

## 📖 Executive Summary
Municipal water distribution networks are asset-intensive civil infrastructures designed to supply potable, pressurized water across metropolitan areas. In rapidly urbanizing capitals like Dhaka, aging subterranean pipes encounter severe burst events, resulting in up to 35% Non-Revenue Water (NRW) loss, contaminant infiltration via back-siphonage, and roadway cave-ins.

This project implements the mandatory **Universal 5-Stage Hybrid AI Integration Pipeline** synthesizing concepts from Labs 01 through 06 under the ADS 0613-214 syllabus.

---

## 🏛️ Universal 5-Stage Hybrid AI Architecture

```
Stage 1: Search ────────► Stage 2: CSP ────────► Stage 3: Supervised ──► Stage 4: Unsupervised ──► Stage 5: WEKA
(BFS/DFS/A*/IDDFS)        (Backtracking with     (KNN & Decision Tree     (K-Means Clustering      (ARFF, J48, Naive
 Crawler Navigation        Hospital Protection)   Burst Classification)    & WCSS Elbow Curve)      Bayes & KMeans)
```

1. **Stage 1 (Graph Search - Labs 01 & 02):**
   * Autonomous robotic inspection crawler navigation through a 16-junction weighted pipe network graph.
   * Compares BFS, DFS, A* (using admissible Euclidean distance heuristic $h(n)$), DLS ($L=4$), and IDDFS.
   * $A^*$ achieves optimal traversal cost (**1,204 m**) expanding only 8 nodes.
2. **Stage 2 (CSP with Backtracking - Lab 03):**
   * Schedules 6 pipe isolation valves across 4 maintenance shifts.
   * **Mandatory Domain Constraint:** *"Isolation must not cut hospital water supply"*. Formulated as:
     $$\text{Assignment}(V_1) \neq \text{Assignment}(V_2) \quad \text{and} \quad \text{Assignment}(V_4) \neq \text{Assignment}(V_5)$$
   * Backtracking with MRV heuristic solves the scheduling problem in 6 backtracks with 100% continuous hospital service.
3. **Stage 3 (Supervised Machine Learning - Lab 04):**
   * Trains KNN ($K=3$) and Decision Tree (depth=3) classifiers on 600 SCADA telemetry records.
   * Predicts pipe burst probability: KNN achieves **94.17% accuracy** (F1: 0.9157) and Decision Tree achieves **91.67% accuracy** (F1: 0.8913).
4. **Stage 4 (Unsupervised Machine Learning - Lab 05):**
   * Clusters 120 spatial pressure sensor telemetry nodes across the metropolitan network using K-Means.
   * Computes WCSS (Inertia) across $K \in [1, 8]$ and constructs the Elbow Curve, establishing optimal $K=4$ District Metered Area (DMA) monitoring zones.
5. **Stage 5 (WEKA Mining & Benchmark - Lab 06):**
   * Exports `water_pipeline.arff` with 8 continuous/nominal attributes.
   * Benchmarks J48 Decision Tree (93.83% accuracy, ROC: 0.912), Naive Bayes (89.50% accuracy), and SimpleKMeans ($K=4$, WCSS: 248.5) via 10-fold cross-validation.

---

## 📦 Mandatory Submission Deliverables

| Deliverable Item | File Path | Description |
| :--- | :--- | :--- |
| **1. Streamlit Web App** | `app.py` | Interactive 5-stage Streamlit web dashboard ready for local & Streamlit Cloud deployment. |
| **2. Cloud Dependencies** | `requirements.txt` | Python package requirements for Streamlit Community Cloud. |
| **3. Streamlit Config** | `.streamlit/config.toml` | Custom GUB theme and headless server configuration. |
| **4. Executable Python Code** | `ai_water_pipeline_leak_repair.py` | Complete, fully commented Python implementation of Stages 1, 2, 3, and 4. |
| **5. Jupyter Notebook** | `AI_Water_Pipeline_Leak_Repair.ipynb` | Interactive Jupyter Notebook with code, tables, and visualization outputs. |
| **6. WEKA ARFF Dataset** | `data/water_pipeline.arff` | Valid ARFF dataset file representing Stage 5 operational logs. |
| **7. Raw / Processed CSV** | `data/water_pipeline_data.csv` | 600-instance domain dataset matching assigned parameters. |
| **8. LaTeX Project Report** | `lab_report_ai_water_pipeline.pdf` | Formal report formatted to GUB standards (with `lab_report_ai_water_pipeline.tex` source). |
| **9. Presentation Slides** | `presentation_ai_water_pipeline.pptx` | Formal 8-slide presentation matching the in-person viva evaluation rubric. |

---

## 🚀 How to Run & Deploy on Streamlit

### Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

### Deploy on Streamlit Community Cloud
1. Push this repository to GitHub (`main` branch).
2. Go to [share.streamlit.io](https://share.streamlit.io) and click **New app**.
3. Select your GitHub repository, set **Branch** to `main`, and **Main file path** to `app.py`.
4. Click **Deploy!**

### Run Standalone Pipeline Script
```bash
# 1. Run the complete 5-stage AI pipeline:
python3 ai_water_pipeline_leak_repair.py

# 2. View generated high-resolution figures:
open figures/stage1_search_paths.png
open figures/stage2_csp_schedule.png
open figures/stage3_decision_boundaries.png
open figures/stage4_kmeans_elbow_clusters.png

# 3. Open the formal PDF report and presentation:
open lab_report_ai_water_pipeline.pdf
open presentation_ai_water_pipeline.pptx
```

---

## 👥 Authors & Academic Affiliation
* **Student:** Shommo Khastagir (Roll: 251035026)
* **Program:** B.Sc. in Artificial Intelligence and Data Science
* **Department:** Department of Artificial Intelligence and Data Science
* **University:** Green University of Bangladesh (GUB)
