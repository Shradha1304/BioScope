# BioScope AI

An intelligent molecular research and therapeutic target investigation platform—designed as an AI and Machine Learning Engineering product applied to computational biology.

- **Initial domain:** Breast cancer (BRCA)
- **Target product:** Backend AI platform + REST API + Python SDK
- **Status:** Phase 0 (Project foundation) — planning & environment setup complete; core services and models are not yet implemented.

> Full architecture & roadmap: [BioScope_AI_Complete_Project_Plan.pdf](BioScope_AI_Complete_Project_Plan.pdf)

---

## Core Principle

BioScope brings together biological databases, predictive ML models, molecular knowledge graphs, and AI agent orchestration behind a single investigation workflow.

> **The LLM is the coordinator and interpreter, not the scientific calculator.** Deterministic code handles identifier matching, graph construction, ML inference, statistics, and schema validation. AI agents coordinate tools and synthesize grounded research dossiers.

*Scientific limitation: BioScope is designed to prioritize candidate targets for further research—it does not establish clinical efficacy.*

---

## Planned Architecture

1. **Biological Data Services** — DepMap, TCGA-BRCA, STRING, Reactome, and ChEMBL with release/provenance tracking.
2. **Predictive ML Engine** — Regression models for cancer-cell gene dependency (leakage-safe splits by cell-line identity), tracked with MLflow.
3. **Molecular Knowledge Graph** — NetworkX graph connecting genes, proteins, pathways, cell lines, compounds, and assays, with later Graph ML experiments.
4. **AI Orchestration Layer** — Specialized Coordinator, Evidence, Network, Prediction, and Validation & Reporting agents using structured tool calling (Gemini initially, provider-independent services).
5. **Backend & SDK** — FastAPI REST API and Python SDK returning validated, evidence-backed JSON and PDF research dossiers.

### Intended Future SDK Example *(not yet implemented)*

```python
from bioscope import BioScope

bio = BioScope()
result = bio.investigate_target(
    target="EGFR",
    disease="breast_cancer",
)
result.save("egfr_investigation.json")
```

---

## Planned Repository Structure

```text
bioscope/
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── manifests/
├── configs/
│   ├── data.yaml
│   ├── model.yaml
│   └── agents.yaml
├── notebooks/
│   ├── 01_depmap_audit.ipynb
│   ├── 02_tcga_audit.ipynb
│   ├── 03_ml_experiments.ipynb
│   └── 04_graph_experiments.ipynb
├── src/
│   └── bioscope/
│       ├── api/
│       ├── connectors/
│       ├── identifiers/
│       ├── graph/
│       ├── features/
│       ├── models/
│       ├── agents/
│       ├── evidence/
│       ├── reports/
│       └── sdk/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── api/
│   └── evaluation/
├── scripts/
│   ├── download_data.py
│   ├── audit_data.py
│   ├── train_model.py
│   └── evaluate_model.py
├── reports/
├── requirements.txt
├── pyproject.toml
├── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

*Exploration lives in `notebooks/`; reusable production code lives in `src/bioscope/`. Raw datasets and trained model binaries are kept out of Git.*

---

## Local Setup (Windows PowerShell)

**Prerequisites:** Python 3.11+ and Git.

1. **Create and activate a virtual environment:**
   ```powershell
   python -m venv .venv
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser  # one-time if blocked
   .venv\Scripts\Activate.ps1
   ```

2. **Install dependencies:**
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **Run tests (once added):**
   ```powershell
   pytest
   ```

---

## Implementation Roadmap (10–12 Weeks)

| Phase | Timeline | Goal |
| :--- | :--- | :--- |
| **0. Foundation** | Week 1 | Repository, environment, schemas, logging, tests |
| **1. Data Audit** | Weeks 1–2 | DepMap release audit, breast cancer coverage, TCGA-BRCA audit, ID mapping |
| **2. ML Models** | Weeks 2–4 | Feature pipeline, leakage-safe splits, baselines & gradient boosting models |
| **3. Knowledge Graph** | Weeks 4–5 | STRING & Reactome integration, target-centred graphs, graph features |
| **4. Graph ML** | Weeks 5–6 | Embeddings, link prediction, optional GNN benchmark |
| **5. Prod ML Infra** | Weeks 6–7 | MLflow tracking, versioned artifacts, inference service |
| **6. AI Agents** | Weeks 7–9 | Gemini tool calling, workflow state, validation & reporting |
| **7. Backend & SDK** | Weeks 9–10 | FastAPI endpoints, Python SDK, integration/API tests |
| **8. Eval & Release** | Weeks 10–12 | 30–50 task AI benchmark, error analysis, Docker, CI, sample dossiers |

---

## Next Step

Begin **Phase 1: DepMap Data Audit** — select and document one DepMap release, inspect gene-effect scores and breast cancer cell-line coverage, verify matched molecular features, and produce a data-audit report before locking the ML model architecture.
