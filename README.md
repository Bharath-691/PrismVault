# 🛡️ PrismVault: ContextShield AI-DLP Gateway

PrismVault is an intelligent, context-aware **Database Leakage Prevention (DLP) System** prototype designed to protect enterprise data storage layers from sophisticated insider risks, credential abuse, and semantic-level data scraping. 

Unlike traditional security mechanisms that rely purely on rigid text matching or static database firewall rules, PrismVault interceptively processes outbound SQL execution traffic using **Semantic NLP Analysis** and **User & Entity Behavior Analytics (UEBA)**.

---

## ✨ Core Features

* **🤖 Semantic NLP Redaction Layer:** Evaluates the contextual meaning and intent of incoming queries. Even if an insider tries to paraphrase parameters or utilize custom query structuring to bypass static filters, the system evaluates similarity mapping against forbidden IP data vectors to flag risks.
* **📊 UEBA Anomaly Detection:** Utilizes behavioral baselines (including metadata signatures like query timestamps and volumetric metrics like requested row limits) to instantly identify out-of-bounds credential utilization.
* **⚡ Inline Remediation Gateway:** Intercepts traffic at the proxy layer to either grant seamless standard execution, apply inline mask/redaction transformations, or raise hard network blocks (`403 Forbidden`).

---

## 📂 Project Architecture

```text
AI-DATABASE-DLP/
├── ai_core/               # Core Machine Learning & NLP intelligence
│   ├── nlp_engine.py      # Semantic similarity evaluation logic
│   └── ueba_engine.py     # Isolation Forest / Anomaly scoring logic
├── backend/               # Security Interception Proxy Layer
│   └── main.py            # FastAPI Security Gateway application
├── frontend/              # Dynamic Presentation Layer
│   └── app.py             # Streamlit Interactive Security Dashboard
├── database/              # Mock Data Store Environment
│   └── secure_vault.db    # SQLite simulation target
├── data_simulation/       # Behavioral Profile Generators
│   └── user_history.csv   # Historical baseline logs
├── requirements.txt       # Unified Project Dependencies
└── README.md              # Project Documentation
