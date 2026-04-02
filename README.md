# 🔬 Data Pipeline Walkthrough
### Chapter 6.7 — End-to-End Data Pipeline (Mini Project)

| | |
|---|---|
| **Student** | Lukesh Oli |
| **Roll No.** | 20 |
| **Topic** | Chapter 6.7 — Data Pipeline |
| **Stack** | Python · Streamlit · Plotly · Pandas |

---

## 📁 Project Structure

```
data_pipeline_project/
│
├── app.py                  ← Streamlit entry point (run this)
│
├── pipeline/               ← Pipeline modules (one file per stage)
│   ├── __init__.py
│   ├── ingest.py           ← Stage 1: Load raw data
│   ├── clean.py            ← Stage 2: Fix nulls, remove bad rows
│   ├── transform.py        ← Stage 3: Aggregate summaries
│   └── analyze.py          ← Stage 4: Compute KPIs
│
├── data/
│   └── pipeline_report.json  ← Pre-computed output reference
│
├── .vscode/
│   ├── settings.json       ← Editor settings
│   └── launch.json         ← Run config (F5 to launch)
│
├── requirements.txt        ← Python dependencies
└── README.md               ← This file
```

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
streamlit run app.py
```

The app opens at **http://localhost:8501** in your browser.

### 3. Or press F5 in VS Code
The `.vscode/launch.json` is pre-configured — just open the project folder in VS Code and press **F5**.

---

## 🗂️ Pipeline Stages

| Stage | File | Description |
|-------|------|-------------|
| 1 — Ingestion     | `pipeline/ingest.py`    | Load 16 raw sales records into a DataFrame |
| 2 — Cleaning      | `pipeline/clean.py`     | Fix 1 null, remove 1 bad row → 15 clean rows |
| 3 — Transformation| `pipeline/transform.py` | Group by month / product / region |
| 4 — Analysis      | `pipeline/analyze.py`   | Compute 7 KPIs |
| 5 — Visualization | `app.py`                | 6 interactive Plotly charts |

---

## 📊 Key Results

| KPI | Value |
|-----|-------|
| Total Revenue | **$46,299.14** |
| Total Units Sold | **86** |
| Total Transactions | **15** |
| Avg Order Value | **$3,086.61** |
| Best Month | **Feb 2024** |
| Best Product | **Phone** |
| Best Region | **North** |
