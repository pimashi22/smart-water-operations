# 💧 Smart Water Operations

### An Intelligent Multi-Agent System for Smart Water Management

\<p align="center">   \<strong>Making water management smarter through AI, machine learning, and multi-agent collaboration.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Project-Smart%20Water%20Operations-0077B6?style=for-the-badge](https://img.shields.io/badge/Project-Smart%20Water%20Operations-0077B6?style=for-the-badge)" alt="Project">   \<img src="[https://img.shields.io/badge/Python-Backend-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-Backend-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python">   \<img src="[https://img.shields.io/badge/FastAPI-APIs-009688?style=for-the-badge&logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-APIs-009688?style=for-the-badge\&logo=fastapi\&logoColor=white)" alt="FastAPI">   \<img src="[https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge](https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge)" alt="Development Status"> \</p>

\<p align="center">   \<a href="#-overview">Overview\</a> •   \<a href="#-features">Features\</a> •   \<a href="#-architecture">Architecture\</a> •   \<a href="#-screenshots">Screenshots\</a> •   \<a href="#-technology-stack">Technology Stack\</a> •   \<a href="#-installation">Installation\</a> \</p>

---

## 🌊 Overview

**Smart Water Operations** is an intelligent, AI-powered multi-agent platform designed to support smarter and more efficient water management operations.

The system combines data analysis, machine learning, information retrieval, and specialised agents to transform water-related data into meaningful insights.

Instead of relying on a single application component, the platform consists of multiple specialised agents, each responsible for a particular task. A central Router Agent coordinates communication between these components, enabling them to work together as an integrated system.

Through an interactive frontend dashboard, users can access system functionalities and explore relevant information and operational insights.

### 🎯 Our Mission

To support intelligent water management through data-driven insights, automated monitoring, and coordinated multi-agent technologies.

---

## ✨ Features

\<table>
\<tr>
\<td width="50%" valign="top">

### 📊 Water Data Analysis

- Historical water consumption analysis
- Exploratory data analysis (EDA)
- Identification of consumption patterns
- Data-driven operational insights

\</td>
\<td width="50%" valign="top">

### 🤖 Machine Learning & Forecasting

- Water consumption forecasting
- Random Forest-based modelling
- Predictions using historical data
- Model evaluation and improvement

\</td>
\</tr>
\<tr>
\<td width="50%" valign="top">

### 🚨 Anomaly Detection & Alerts

- Identification of unusual consumption behaviour
- Alert-related processing
- Support for monitoring water usage
- Communication of important events

\</td>
\<td width="50%" valign="top">

### 🔎 Information Retrieval

- Document and knowledge searching
- BM25-based retrieval
- TF-IDF text representation
- Retrieval of relevant information

\</td>
\</tr>
\<tr>
\<td width="50%" valign="top">

### 📝 Intelligent Summarisation

- Summarisation of relevant information
- Concise presentation of system outputs
- Easier understanding of operational information

\</td>
\<td width="50%" valign="top">

### 🖥️ Interactive Dashboard

- Centralised user interface
- Access to system functionalities
- Visual presentation of relevant information
- Interaction with the multi-agent platform

\</td>
\</tr>
\</table>

---

## 🏗️ Architecture

The platform follows a modular multi-agent architecture. Each agent performs a specialised responsibility, while the Router Agent coordinates communication between the components.

### High-Level System Architecture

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

| Component                           | Responsibility                                                      |
| ----------------------------------- | ------------------------------------------------------------------- |
| 🧭 **Router Agent**                 | Central coordination and request routing between system components  |
| 📥 **Collector Agent**              | Handles data collection-related operations                          |
| 📊 **Analysis Agent**               | Performs data analysis, forecasting, and anomaly-related processing |
| 🚨 **Alert Agent**                  | Handles alert-related operations                                    |
| 📝 **Summarizer Agent**             | Generates concise summaries of relevant information                 |
| 🔎 **Information Retrieval Module** | Searches and retrieves relevant knowledge                           |
| 🖥️ **Frontend Dashboard**          | Provides the interface for user interaction and visualisation       |

The modular architecture allows individual components to be developed, tested, and maintained independently.

---

## 🖥️ Screenshots

Explore the frontend interface of the Smart Water Operations platform.

The following gallery is prepared for screenshots of the actual application. Add your screenshots to the `docs/screenshots/` folder using the filenames shown below.

### 🏠 Main Dashboard

\<p align="center">
&#x20; \<img src="docs/screenshots/main-dashboard.png" alt="Smart Water Operations Main Dashboard" width="95%">
\</p>

\<p align="center">
&#x20; \<em>Main dashboard of the Smart Water Operations platform.\</em>
\</p>

### 📊 Water Consumption Analysis

\<p align="center">
&#x20; \<img src="docs/screenshots/water-analysis.png" alt="Water Consumption Analysis" width="95%">
\</p>

\<p align="center">
&#x20; \<em>Water consumption analysis and operational insights.\</em>
\</p>

### 🔮 Forecasting & Predictions

\<p align="center">
&#x20; \<img src="docs/screenshots/forecasting.png" alt="Water Consumption Forecasting" width="95%">
\</p>

\<p align="center">
&#x20; \<em>Machine learning-based water consumption forecasting.\</em>
\</p>

### 🚨 Alerts & Notifications

\<p align="center">
&#x20; \<img src="docs/screenshots/alerts.png" alt="Alerts and Notifications" width="95%">
\</p>

\<p align="center">
&#x20; \<em>Alert-related information and notifications.\</em>
\</p>

### 🔎 Information Retrieval

\<p align="center">
&#x20; \<img src="docs/screenshots/information-retrieval.png" alt="Information Retrieval Interface" width="95%">
\</p>

\<p align="center">
&#x20; \<em>Information retrieval interface for accessing relevant knowledge.\</em>
\</p>

---

## 🛠️ Technology Stack

The project brings together technologies for backend development, machine learning, data processing, information retrieval, and frontend development.

\<p align="center">
&#x20; \<img src="[https://skillicons.dev/icons?i=python,fastapi,html,css,js,git,github,vscode](https://skillicons.dev/icons?i=python,fastapi,html,css,js,git,github,vscode)" alt="Technologies and Development Tools">
\</p>

### Technologies and Their Applications

| Technology        | Purpose                                 |
| ----------------- | --------------------------------------- |
| **Python**        | Backend development and data processing |
| **FastAPI**       | REST API development                    |
| **Pandas**        | Data manipulation and analysis          |
| **Scikit-learn**  | Machine learning                        |
| **Random Forest** | Water consumption forecasting           |
| **BM25**          | Information retrieval                   |
| **TF-IDF**        | Text representation and retrieval       |
| **HTML**          | Frontend structure                      |
| **CSS**           | Frontend styling                        |
| **JavaScript**    | Frontend functionality                  |
| **Git & GitHub**  | Version control and collaboration       |

---

## 📁 Project Structure

The project is organised into specialised modules and agent directories.

```text
smart-water-operations/
│
├── iwra/                       # Analysis Agent
│   ├── data/                   # Datasets
│   ├── model/                  # Trained models and artifacts
│   └── ...                     # Analysis and forecasting code
│
├── collector-agent/            # Collector Agent
│
├── alert-agent/                # Alert Agent
│
├── summarizer-agent/           # Summarizer Agent
│
├── router-agent/               # Router Agent and dashboard
│
├── ir-module/                  # Information Retrieval Module
│
├── tools/                      # Supporting tools
│
├── docs/                       # Project documentation
│   └── screenshots/            # Frontend screenshots
│
├── requirements-all.txt        # Combined dependencies
├── start_all.ps1               # Startup script
│
├── ALL_AGENTS_RUN_GUIDE.md     # Agent execution guide
├── Project_Run_Instructions.docx
│
└── README.md                   # Project documentation
```

---

## ⚙️ Installation

Follow the steps below to set up the project locally.

### Prerequisites

Make sure you have installed:

- Python 3.10 or a compatible version required by the project dependencies
- Git
- pip
- Visual Studio Code or another suitable code editor

### 1. Clone the Repository

```bash
git clone https://github.com/pimashi22/smart-water-operations.git
```

### 2. Navigate to the Project Directory

```bash
cd smart-water-operations
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements-all.txt
```

### 5. Configure Environment Variables

Each relevant agent may require its own environment configuration.

1. Locate the `.env.example` files.
2. Create the corresponding `.env` files.
3. Configure the required service credentials and settings.
4. Use strong credentials for protected services.
5. Never commit actual `.env` files or secret credentials to GitHub.

Refer to the individual module documentation for configuration details.

---

## ▶️ Running the System

After completing the installation and environment configuration, start the system using the provided PowerShell script:

```powershell
.\start_all.ps1
```

For instructions on running individual agents, refer to:

📖 [**ALL_AGENTS_RUN_GUIDE.md**](ALL_AGENTS_RUN_GUIDE.md)

Ensure that the required services have started successfully before accessing the frontend.

---

## 🧪 Testing

Testing is performed to verify the functionality and reliability of individual system components.

The project includes tests for different modules, including:

- Router Agent authentication and API functionality
- Collector Agent operations
- Information Retrieval API functionality
- Individual module behaviour and integration

To run tests from a relevant module directory:

```bash
pytest
```

Refer to the individual module documentation for additional testing requirements.

---

## 🔐 Security

Security is an important consideration in the development of the Smart Water Operations platform.

Security measures include:

- Authentication for protected service endpoints
- Separate dashboard authentication credentials
- Server-side handling of internal service API keys
- Environment-based configuration of sensitive credentials
- Removal of hardcoded demonstration credentials
- Exclusion of sensitive environment files from version control

> **Security reminder:** Never publish API keys, passwords, private credentials, or sensitive configuration files in the repository.

---

## 👥 Team Contributions

This project is developed collaboratively, with team members contributing to different areas of the multi-agent system.

The main development areas include:

- Data collection and processing
- Data analysis and machine learning
- Forecasting and anomaly detection
- Alert generation and summarisation
- Information retrieval
- Backend development and agent coordination
- Frontend development and visualisation
- System integration, testing, and documentation

Individual contributions can be documented as the project progresses.

---

## 🚀 Future Improvements

Potential future enhancements include:

- Integration of real-time water consumption data
- Improving forecasting and anomaly detection accuracy
- Enhancing monitoring and reporting capabilities
- Introducing more advanced dashboard visualisations
- Expanding the information retrieval knowledge base
- Improving communication and coordination between agents
- Evaluating the platform using real-world water management scenarios

---

## 📚 Documentation

For additional information about the project, refer to the following resources:

| Resource                                   | Description                            |
| ------------------------------------------ | -------------------------------------- |
| [Agent Run Guide](ALL_AGENTS_RUN_GUIDE.md) | Instructions for running the agents    |
| Project Run Instructions                   | Additional project execution guidance  |
| Individual Agent Documentation             | Module-specific implementation details |

---

## 📌 Project Status

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Development-In%20Progress-orange?style=for-the-badge](https://img.shields.io/badge/Development-In%20Progress-orange?style=for-the-badge)" alt="Development Status">
\</p>

The Smart Water Operations platform is currently under development. Individual agents and system functionalities are being developed, tested, and integrated progressively.

---

\<p align="center">
&#x20; \<strong>💧 Smart Water Operations\</strong>
&#x20; \<br>
&#x20; \<em>Intelligent Insights. Coordinated Agents. Smarter Water Management.\</em>
&#x20; \<br>\<br>
&#x20; \<a href="[https://github.com/pimashi22/smart-water-operations](https://github.com/pimashi22/smart-water-operations)">
&#x20;   \<img src="[https://img.shields.io/badge/Explore%20Project-GitHub-181717?style=for-the-badge&logo=github](https://img.shields.io/badge/Explore%20Project-GitHub-181717?style=for-the-badge\&logo=github)" alt="Explore on GitHub">
&#x20; \</a>
\</p>
