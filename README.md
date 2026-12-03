# 💧 Smart Water Operations

### An Intelligent Multi-Agent System for Smart Water Management

<p align="center">
  <strong>Making water management smarter through AI, machine learning, and multi-agent collaboration.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-Smart%20Water%20Operations-0077B6?style=for-the-badge" alt="Project">
  <img src="https://img.shields.io/badge/Python-Backend-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-APIs-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge" alt="Development Status">
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#features">Features</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#screenshots">Screenshots</a> •
  <a href="#technology-stack">Technology Stack</a> •
  <a href="#installation">Installation</a> •
  <a href="#team-contributions">Team</a>
</p>

---

## 🌊 Overview

**Smart Water Operations** is an AI-powered multi-agent platform that supports water management operations. It combines data analysis, machine learning, information retrieval and specialised agents to turn water-related data into useful insights.

Instead of one monolithic application, the platform is a set of six cooperating FastAPI services. Each handles one task, and a central **Router Agent** coordinates communication between them. An interactive dashboard gives users access to forecasts, anomaly alerts, summaries and policy search.

> **Note:** The policy documents used by the retrieval module are short illustrative samples, not real utility policies.

### 🎯 Our Mission

To support intelligent water management through data-driven insights, automated monitoring, and coordinated multi-agent technologies.

---

## ✨ Features

<table>
<tr>
<td width="50%" valign="top">

### 📊 Water Data Analysis

- Historical water consumption analysis
- Exploratory data analysis (EDA) notebook
- Identification of consumption patterns across five zones
- Data cleaning and time-series feature engineering

</td>
<td width="50%" valign="top">

### 🤖 Machine Learning & Forecasting

- Water consumption forecasting with a Random Forest regressor
- Lag, rolling, calendar, rainfall and reservoir features
- Time-based train/test split
- Evaluation against baselines with time-series cross-validation

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🚨 Anomaly Detection & Alerts

- Per-zone standardised scoring of consumption readings
- Anomaly flagging for unusual usage
- Alert generation and communication through the router

</td>
<td width="50%" valign="top">

### 🔎 Information Retrieval

- BM25 retrieval over a policy document corpus
- TF-IDF text representation and domain synonym expansion
- Rule-based named-entity extraction
- Held-out retrieval evaluation (P@3, R@3, MRR, nDCG, MAP)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📝 Intelligent Summarisation

- Concise summaries of system outputs
- Optional local LLM summaries through Ollama
- Rule-based fallback when Ollama is not installed

</td>
<td width="50%" valign="top">

### 🖥️ Interactive Dashboard

- Single web interface served by the router
- Access to forecasts, alerts, summaries and policy search
- Simulated live readings from the collector agent

</td>
</tr>
</table>

---

## 🏗️ Architecture

The platform follows a modular multi-agent architecture. Each agent has a specialised responsibility, and the Router Agent coordinates communication between them over REST/JSON.

```mermaid
flowchart TD
    U([User]) --> F[Frontend Dashboard]
    F --> R[Router Agent]

    R --> C[Collector Agent]
    R --> A[Analysis Agent]
    R --> AL[Alert Agent]
    R --> S[Summarizer Agent]
    R --> IR[Information Retrieval Module]

    C --> D[(Water Data)]
    A --> M[Machine Learning Models]
    M --> A

    C --> R
    A --> R
    AL --> R
    S --> R
    IR --> R

    R --> F

    style U fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    style F fill:#d1fae5,stroke:#059669,color:#064e3b
    style R fill:#fef3c7,stroke:#d97706,color:#78350f
```

### 🧩 Core System Components

| Component | Responsibility |
| --- | --- |
| 🧭 **Router Agent** | Central coordination, request routing and dashboard hosting |
| 📥 **Collector Agent** | Replays and stores simulated water readings |
| 📊 **Analysis Agent** | Forecasting and anomaly-related processing |
| 🚨 **Alert Agent** | Alert generation and handling |
| 📝 **Summarizer Agent** | Concise summaries of relevant information |
| 🔎 **Information Retrieval Module** | Policy search and entity extraction |
| 🖥️ **Frontend Dashboard** | User interface and visualisation |

The modular design lets each component be developed, tested and run independently. The inter-agent protocol is described in [`router-agent/AGENT_COMMUNICATION_PROTOCOL.md`](router-agent/AGENT_COMMUNICATION_PROTOCOL.md).

---

## 🖥️ Screenshots

### Main Dashboard

<p align="center">
  <img src="docs/screenshots/main-dashboard.png" alt="Smart Water Operations Main Dashboard" width="95%">
</p>

### Water Consumption Analysis

<p align="center">
  <img src="docs/screenshots/water-analysis.png" alt="Water Consumption Analysis" width="95%">
</p>

### Forecasting & Predictions

<p align="center">
  <img src="docs/screenshots/forecasting.png" alt="Water Consumption Forecasting" width="95%">
</p>

### Alerts & Notifications

<p align="center">
  <img src="docs/screenshots/alerts.png" alt="Alerts and Notifications" width="95%">
</p>

### Information Retrieval

<p align="center">
  <img src="docs/screenshots/information-retrieval.png" alt="Information Retrieval Interface" width="95%">
</p>

---

## 🛠️ Technology Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,fastapi,html,css,js,git,github,vscode" alt="Technologies and Development Tools">
</p>

| Technology | Purpose |
| --- | --- |
| **Python** | Backend development and data processing |
| **FastAPI / Uvicorn** | REST API services |
| **Pandas / NumPy** | Data manipulation and analysis |
| **Scikit-learn** | Random Forest forecasting model |
| **SQLite** | Collector reading history |
| **NLTK, BM25, TF-IDF** | Information retrieval |
| **Ollama (optional)** | Local LLM summarisation (`llama3.2:3b`) |
| **Jupyter, Matplotlib, Seaborn** | Exploratory data analysis |
| **HTML / CSS / JavaScript** | Dashboard frontend |
| **pytest** | Automated testing |
| **Git & GitHub** | Version control and collaboration |

---

## 📁 Project Structure

```text
smart-water-operations/
│
├── iwra/                       # Forecasting and Analysis Agent
│   ├── eda/                    # EDA notebook
│   ├── data/                   # Raw and processed datasets
│   ├── model/                  # Training script and trained model
│   └── analysis-agent/         # Forecast and anomaly API
│
├── collector-agent/            # Collector Agent
├── alert-agent/                # Alert Agent
├── summarizer-agent/           # Summarizer Agent
├── router-agent/               # Router Agent and dashboard
├── ir-module/                  # Information Retrieval Module
├── tools/                      # Supporting tools
├── docs/screenshots/           # Dashboard screenshots
│
├── requirements-all.txt        # Combined dependencies
├── start_all.ps1               # Startup script (Windows)
├── ALL_AGENTS_RUN_GUIDE.md     # Agent execution guide
└── README.md
```

---

## ⚙️ Installation

### Prerequisites

- Python 3.10 or newer
- Git and pip
- Windows PowerShell (for the provided startup script)
- Optional: [Ollama](https://ollama.com) with the `llama3.2:3b` model for LLM summaries

### 1. Clone the repository

```bash
git clone https://github.com/pimashi22/smart-water-operations.git
cd smart-water-operations
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1
```

```bash
# Linux / macOS
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements-all.txt
```

### 4. Configure environment variables

Several services need their own `.env` file.

1. Find each `.env.example` file (for example in `router-agent/`, `ir-module/` and `collector-agent/`).
2. Copy it to `.env` in the same folder.
3. Replace the placeholder values with strong, unique credentials.
4. Never commit real `.env` files to GitHub.

---

## ▶️ Running the System

```powershell
.\start_all.ps1
```

This starts all six services. When they are up, open the dashboard at **http://localhost:8000/**.

To run agents individually, see [**ALL_AGENTS_RUN_GUIDE.md**](ALL_AGENTS_RUN_GUIDE.md).

---

## 📈 Evaluation

The information retrieval module is evaluated on a small held-out query set (14 queries) with its shipped BM25 configuration (passages and query expansion):

| Metric | Result |
| --- | --- |
| Precision@3 | 0.39 |
| Recall@3 | 0.88 |
| MRR | 0.96 |
| nDCG@3 | 0.88 |
| MAP@3 | 0.85 |

Because the corpus and queries are small assignment samples, treat these figures as a demonstration of the evaluation method, not a production benchmark. Full results are in [`ir-module/evaluation_results.md`](ir-module/evaluation_results.md).

---

## 🧪 Testing

Run the tests from a service directory:

```bash
cd ir-module
pytest
```

Test suites cover router authentication and API behaviour, collector operations and the retrieval API.

---

## 🔐 Security

- Authentication on protected service endpoints
- Internal API keys handled server-side
- Credentials configured through environment variables
- No hard-coded demonstration credentials
- `.env` files excluded from version control

> **Reminder:** Never publish API keys, passwords or private configuration files in this repository.

---

## 👥 Team Contributions

This was developed as a university group project (IR3041). Contributions by component:

| Component | Contributor |
| --- | --- |
| Analysis Agent, EDA, preprocessing and forecasting model (`iwra/`) | [Pimashi](https://github.com/pimashi22) |
| Collector Agent | TEAMMATE NAME |
| Information Retrieval Module | TEAMMATE NAME |
| Alert Agent | TEAMMATE NAME |
| Summarizer Agent | TEAMMATE NAME |
| Router Agent and dashboard | TEAMMATE NAME |

---

## 🚀 Future Improvements

- Integration of real-time water consumption data
- Improved forecasting and anomaly detection accuracy
- Richer dashboard visualisations
- A larger, real-world policy knowledge base
- Evaluation on real water management scenarios

---

## 📚 Documentation

| Resource | Description |
| --- | --- |
| [Agent Run Guide](ALL_AGENTS_RUN_GUIDE.md) | Instructions for running the agents |
| [Communication Protocol](router-agent/AGENT_COMMUNICATION_PROTOCOL.md) | How the agents talk to each other |
| [IR Evaluation](ir-module/evaluation_results.md) | Retrieval evaluation results |

---

## 📌 Project Status

<p align="center">
  <img src="https://img.shields.io/badge/Development-In%20Progress-orange?style=for-the-badge" alt="Development Status">
</p>

Individual agents are being developed, tested and integrated progressively.

---

<p align="center">
  <strong>💧 Smart Water Operations</strong>
  <br>
  <em>Intelligent Insights. Coordinated Agents. Smarter Water Management.</em>
</p>
