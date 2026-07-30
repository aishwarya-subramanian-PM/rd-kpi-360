# 🧬 R&D Portfolio Health Dashboard

## Overview

The R&D Portfolio Health Dashboard is a prototype decision-support system designed to help R&D leaders monitor portfolio performance, identify at-risk programs, and capture operational decisions.

The application demonstrates how operational analytics can transform raw program and milestone data into actionable insights through transparent risk scoring, interactive visualizations, and human-in-the-loop decision making.

This project was built as a proof of concept for an R&D analytics fabric, showing how portfolio teams can move from data collection to evidence-based decisions.

---

# Why I Built This

Modern R&D organizations generate enormous volumes of operational data across programs, milestones, teams, and therapeutic areas. However, data alone does not improve outcomes—leaders need timely, explainable insights that help them prioritize investments, identify risks, and make informed decisions.

I built this prototype to explore how an operational analytics fabric could transform raw portfolio data into actionable recommendations while preserving human oversight and accountability.

The project was designed around three core principles:

## 1. Transparency

Every recommendation is traceable back to underlying program metrics, milestone delays, and predefined business rules. Users can inspect the evidence behind each risk assessment rather than relying on opaque outputs.

## 2. Human-in-the-Loop Decision Making

The dashboard does not make decisions autonomously. Instead, it supports portfolio leaders by surfacing relevant insights, capturing decision rationales, and maintaining a historical record of operational choices.

## 3. Product Thinking Applied to R&D

Beyond the technical implementation, this prototype focuses on the product challenges involved in enterprise decision support:

- Translating operational questions into measurable KPIs
- Designing intuitive workflows for portfolio leaders
- Balancing automation with governance and trust
- Creating feedback loops between recommendations and outcomes
- Enabling evidence-based decision making at scale

Ultimately, this project demonstrates how analytics, visualization, and structured decision capture can work together to support R&D organizations in moving from data collection to better decisions.

---

# Key Features

## Portfolio Health Dashboard

- Portfolio-level KPI cards
- Portfolio-wide risk filtering
- Average delay metrics
- Interactive program exploration

## Program Drill-Down

- Program owner and metadata
- Therapeutic area and development stage
- Strategic priority classification
- Milestone timeline visualization
- Forecast delays and milestone status

## Risk Assessment

- Rule-based risk scoring
- Transparent recommendations
- Operational prioritization logic
- Program-level insights

## Decision Capture

- Accept, modify, or reject recommendations
- Record decision rationale
- Assign decision owners
- Track follow-up dates
- Maintain decision history

---

# Dashboard Walkthrough

## 1. Portfolio Overview

Portfolio-level KPIs provide a high-level summary of operational health across all R&D programs.

![Portfolio Overview](images/portfolio-overview.png)

---

## 2. Risk Filter

Users can filter programs by risk level to quickly identify high-priority initiatives.

![Risk Filter](images/risk-filter.png)

---

## 3. Program Drill-Down

Selecting a program reveals its owner, therapeutic area, development stage, strategic priority, and overall health.

![Program Drill-Down](images/program-drilldown.png)

---

## 4. Milestone Timeline

The milestone timeline visualizes baseline dates, forecast dates, and milestone status across the program lifecycle.

![Milestone Timeline](images/milestone-timeline.png)

---

## 5. Milestone Forecast

Forecast views help portfolio teams understand expected delays and their downstream impact.

![Milestone Forecast](images/milestone-forecast.png)

---

## 6. Recommended Actions

Rule-based recommendations surface operational interventions based on milestone delays and risk thresholds.

![Recommended Actions](images/recommended-actions.png)

---

## 7. Decision Capture

Leaders can accept, modify, or reject recommendations while recording rationale, ownership, and follow-up actions.

![Decision Capture](images/decision-capture.png)

# System Architecture

```text
Synthetic data
        ↓
CSV files
        ↓
SQLite database
        ↓
SQL analytics views
        ↓
Risk scoring engine
        ↓
Streamlit dashboard
        ↓
Recommendations
        ↓
Decision capture
        ↓
Decision history
```

---

# Technology Stack

- Python
- SQLite
- SQL
- Streamlit
- Plotly
- Pandas
- Faker
- GitHub

---

# Project Structure

```text
rd-kpi-360/

├── app/
│   └── dashboard.py
│
├── data/
│   ├── programs.csv
│   └── milestones.csv
│
├── database/
│   └── analytics_fabric.db
│
├── docs/
│
├── scripts/
│   ├── generate_data.py
│   └── initialize_database.py
│
├── sql/
│   ├── 01_create_tables.sql
│   └── 02_kpi_views.sql
│
├── tests/
│
├── requirements.txt
│
└── README.md
```

---

# Data Model

## Programs Table

Stores high-level metadata for each R&D program.

### Fields

- Program ID
- Program name
- Therapeutic area
- Development stage
- Program owner
- Strategic priority
- Start date
- Target completion date

---

## Milestones Table

Stores milestone-level operational information.

### Fields

- Milestone ID
- Program ID
- Milestone name
- Baseline date
- Forecast date
- Actual date
- Milestone status
- Milestone type

---

## Decisions Table

Stores leadership decisions and follow-up actions.

### Fields

- Decision ID
- Program ID
- Decision status
- Decision rationale
- Decision owner
- Follow-up date
- Created timestamp

---

# Analytics Layer

The dashboard uses SQL views to compute operational metrics.

## milestone_health

Calculates:

- Total milestones
- Completed milestones
- Average forecast delay

## program_health

Calculates:

- Program-level metrics
- Portfolio risk classification
- Operational health indicators

---

# Risk Thresholds

| Risk Level | Average Delay |
| ---------- | ------------- |
| Low Risk   | Less than 14 days |
| Medium Risk | 14–29 days |
| High Risk | 30+ days |

---

# Setup

## Clone the repository

```bash
git clone https://github.com/<your-username>/rd-kpi-360.git

cd rd-kpi-360
```

## Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Generate Synthetic Data

```bash
python scripts/generate_data.py
```

This creates:

- `data/programs.csv`
- `data/milestones.csv`

---

# Initialize the Database

```bash
python scripts/initialize_database.py
```

This creates:

- SQLite tables
- SQL views
- `analytics_fabric.db`

---

# Run the Dashboard

```bash
streamlit run app/dashboard.py
```

Open:

```text
http://localhost:8501
```

---

# User Workflow

```text
Portfolio overview
        ↓
Filter by risk
        ↓
Select a program
        ↓
Review milestone timeline
        ↓
Inspect recommendations
        ↓
Capture decision
        ↓
Track decision history
```

---

# Example Questions the Dashboard Helps Answer

- Which programs are at highest risk?
- Which milestones are driving delays?
- Which programs require leadership attention?
- What decisions have already been made?
- Who owns each follow-up action?
- How can teams prioritize operational interventions?

---

# Future Enhancements

Potential future enhancements include:

- Resource allocation modeling
- Scenario simulations
- Budget forecasting
- Portfolio optimization
- Dependency mapping
- Multi-user authentication
- Audit logging
- AI-assisted recommendations

---

# Disclaimer

This project is a prototype intended to demonstrate product thinking, operational analytics, and decision-support workflows in an R&D environment.

All data used in this application is synthetic and does not represent any real organization, portfolio, or research program.
