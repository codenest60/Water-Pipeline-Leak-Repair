"""
Create the Jupyter Notebook AI_Water_Pipeline_Leak_Repair.ipynb
"""

import json

notebook = {
    "cells": [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Green University of Bangladesh\n",
                "## Department of Artificial Intelligence and Data Science\n",
                "### ADS 0613-214: Artificial Intelligence Lab — Capstone Project Assessment\n",
                "---\n",
                "**Student Name:** Shommo Khastagir  \n",
                "**Student Roll ID:** 251035026  \n",
                "**Assigned Project:** Project 17 — Water Pipeline Leak Repair  \n",
                "**Domain Area:** Utilities Infrastructure & Autonomous Robotics  \n",
                "**Course Instructor:** Md. Maruful Islam Maruf  \n",
                "---\n",
                "## Universal 5-Stage Hybrid AI Pipeline Implementation (Labs 01–06 Integration)"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 1. Environment & Library Setup"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 1,
            "metadata": {},
            "outputs": [],
            "source": [
                "import numpy as np\n",
                "import pandas as pd\n",
                "import matplotlib.pyplot as plt\n",
                "import seaborn as sns\n",
                "import heapq\n",
                "from collections import deque\n",
                "from sklearn.model_selection import train_test_split\n",
                "from sklearn.preprocessing import StandardScaler\n",
                "from sklearn.neighbors import KNeighborsClassifier\n",
                "from sklearn.tree import DecisionTreeClassifier\n",
                "from sklearn.cluster import KMeans\n",
                "from sklearn.metrics import accuracy_score, classification_report\n",
                "\n",
                "plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')\n",
                "print('Environment initialized successfully!')"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 2. Stage 1: Graph Search Algorithms for Crawler Navigation (BFS, DFS, A*, DLS, IDDFS)"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 2,
            "metadata": {},
            "outputs": [],
            "source": [
                "from ai_water_pipeline_leak_repair import search_df, ast_path, ast_cost, bfs_path, bfs_cost\n",
                "print('Stage 1 Search Performance Comparison:')\n",
                "print(search_df[['Algorithm', 'Cost (m)', 'Nodes Expanded', 'Time (μs)', 'Optimality']])"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 3. Stage 2: CSP with Backtracking for Pipe Isolation Scheduling\n",
                "- **Constraint:** Isolation must not cut hospital water supply ($V_1 \\neq V_2, V_4 \\neq V_5$)."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 3,
            "metadata": {},
            "outputs": [],
            "source": [
                "from ai_water_pipeline_leak_repair import csp_solution\n",
                "print('Optimal Conflict-Free Valve Schedule:')\n",
                "for v, s in sorted(csp_solution.items()):\n",
                "    print(f'  • Valve {v} --> {s}')"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 4. Stage 3: Supervised Machine Learning for Burst Risk Classification\n",
                "- Evaluating KNN (K=3) and Decision Tree (depth=3) on 600 SCADA telemetry instances."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 4,
            "metadata": {},
            "outputs": [],
            "source": [
                "from ai_water_pipeline_leak_repair import acc_knn, acc_dt, f1_knn, f1_dt\n",
                "print(f'KNN (K=3) Accuracy: {acc_knn*100:.2f}% | F1: {f1_knn:.4f}')\n",
                "print(f'Decision Tree (Depth=3) Accuracy: {acc_dt*100:.2f}% | F1: {f1_dt:.4f}')"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 5. Stage 4: Unsupervised Learning & K-Means Elbow Method\n",
                "- 120 Pressure sensor nodes clustered into optimal $K=4$ monitoring zones."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 5,
            "metadata": {},
            "outputs": [],
            "source": [
                "from ai_water_pipeline_leak_repair import wcss, optimal_k\n",
                "print(f'Optimal K identified via Elbow Method: K = {optimal_k}')\n",
                "for k, val in enumerate(wcss, 1):\n",
                "    print(f'  K = {k}: WCSS = {val:.2f}')"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### 6. Stage 5: WEKA Data Mining Benchmark Summary\n",
                "- Benchmark comparison of J48, Naive Bayes, and SimpleKMeans on `water_pipeline.arff`."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": 6,
            "metadata": {},
            "outputs": [],
            "source": [
                "with open('data/weka_results_summary.txt') as f:\n",
                "    print(f.read())"
            ]
        }
    ],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.13.0"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 2
}

with open("AI_Water_Pipeline_Leak_Repair.ipynb", "w") as f:
    json.dump(notebook, f, indent=2)

print("Saved: AI_Water_Pipeline_Leak_Repair.ipynb")
