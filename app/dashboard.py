import sqlite3
from datetime import date
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE_PATH = (
    PROJECT_ROOT
    / "database"
    / "analytics_fabric.db"
)

st.set_page_config(
    page_title="R&D Portfolio Health",
    page_icon="🧬",
    layout="wide",
)

st.title("R&D Portfolio Health Dashboard")

# Connect to the SQLite database.
connection = sqlite3.connect(DATABASE_PATH)

# Load the program-level health data.
program_query = """
SELECT
    program_id,
    program_name,
    therapeutic_area,
    development_stage,
    program_owner,
    strategic_priority,
    total_milestones,
    completed_milestones,
    avg_delay_days,
    risk_level
FROM program_health
ORDER BY avg_delay_days DESC
"""

program_df = pd.read_sql_query(
    program_query,
    connection,
)

# ---------------------------------------------------------
# Portfolio KPI cards
# ---------------------------------------------------------

high_risk_count = len(
    program_df[
        program_df["risk_level"] == "High Risk"
    ]
)

medium_risk_count = len(
    program_df[
        program_df["risk_level"] == "Medium Risk"
    ]
)

average_delay = round(
    program_df["avg_delay_days"].fillna(0).mean(),
    1,
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "High-risk programs",
        high_risk_count,
    )

with col2:
    st.metric(
        "Medium-risk programs",
        medium_risk_count,
    )

with col3:
    st.metric(
        "Average delay",
        f"{average_delay} days",
    )

st.divider()

# ---------------------------------------------------------
# Portfolio risk filter
# ---------------------------------------------------------

st.subheader("Portfolio overview")

selected_risk = st.selectbox(
    "Filter programs by risk",
    [
        "All",
        "High Risk",
        "Medium Risk",
        "Low Risk",
    ],
)

if selected_risk == "All":
    filtered_program_df = program_df.copy()
else:
    filtered_program_df = program_df[
        program_df["risk_level"]
        == selected_risk
    ].copy()

display_columns = [
    "program_name",
    "therapeutic_area",
    "development_stage",
    "program_owner",
    "strategic_priority",
    "completed_milestones",
    "total_milestones",
    "avg_delay_days",
    "risk_level",
]

st.dataframe(
    filtered_program_df[display_columns],
    use_container_width=True,
    hide_index=True,
)

st.divider()

# ---------------------------------------------------------
# Program drill-down
# ---------------------------------------------------------

st.subheader("Program drill-down")

selected_program_name = st.selectbox(
    "Select a program",
    program_df["program_name"].tolist(),
)

selected_program = program_df[
    program_df["program_name"]
    == selected_program_name
].iloc[0]

selected_program_id = selected_program[
    "program_id"
]

# Load milestone-level data for the selected program.
milestone_query = """
SELECT
    milestone_id,
    milestone_name,
    baseline_date,
    forecast_date,
    actual_date,
    milestone_status,
    milestone_type,
    CAST(
        JULIANDAY(forecast_date)
        - JULIANDAY(baseline_date)
        AS INTEGER
    ) AS forecast_delay_days
FROM milestones
WHERE program_id = ?
ORDER BY baseline_date
"""

milestone_df = pd.read_sql_query(
    milestone_query,
    connection,
    params=(selected_program_id,),
)

# Convert date fields into pandas date values.
date_columns = [
    "baseline_date",
    "forecast_date",
    "actual_date",
]

for column in date_columns:
    milestone_df[column] = pd.to_datetime(
        milestone_df[column],
        errors="coerce",
    )

# ---------------------------------------------------------
# Selected program summary
# ---------------------------------------------------------

summary_col1, summary_col2, summary_col3 = (
    st.columns(3)
)

with summary_col1:
    st.markdown("**Program owner**")
    st.write(
        selected_program["program_owner"]
    )

    st.markdown("**Therapeutic area**")
    st.write(
        selected_program["therapeutic_area"]
    )

with summary_col2:
    st.markdown("**Development stage**")
    st.write(
        selected_program["development_stage"]
    )

    st.markdown("**Strategic priority**")
    st.write(
        selected_program["strategic_priority"]
    )

with summary_col3:
    st.markdown("**Risk level**")
    st.write(
        selected_program["risk_level"]
    )

    st.markdown("**Average forecast delay**")
    st.write(
        f"{selected_program['avg_delay_days']} days"
    )

# ---------------------------------------------------------
# Milestone timeline
# ---------------------------------------------------------

st.markdown("### Milestone timeline")

timeline_df = milestone_df.copy()

# Plotly timelines need start and end dates.
timeline_df["timeline_start"] = (
    timeline_df["baseline_date"]
)

timeline_df["timeline_end"] = (
    timeline_df["forecast_date"]
)

# If a forecast is earlier than its baseline, reverse the
# dates so Plotly can still display the milestone correctly.
timeline_df["timeline_start"] = timeline_df[
    [
        "baseline_date",
        "forecast_date",
    ]
].min(axis=1)

timeline_df["timeline_end"] = timeline_df[
    [
        "baseline_date",
        "forecast_date",
    ]
].max(axis=1)

timeline_chart = px.timeline(
    timeline_df,
    x_start="timeline_start",
    x_end="timeline_end",
    y="milestone_name",
    color="milestone_status",
    hover_data={
        "baseline_date": True,
        "forecast_date": True,
        "forecast_delay_days": True,
        "milestone_type": True,
    },
    title=(
        f"Milestone schedule: "
        f"{selected_program_name}"
    ),
)

timeline_chart.update_yaxes(
    autorange="reversed"
)

st.plotly_chart(
    timeline_chart,
    use_container_width=True,
)

# ---------------------------------------------------------
# Milestone forecast details
# ---------------------------------------------------------

st.markdown("### Milestone forecast details")

milestone_display_df = milestone_df[
    [
        "milestone_name",
        "milestone_type",
        "milestone_status",
        "baseline_date",
        "forecast_date",
        "actual_date",
        "forecast_delay_days",
    ]
].copy()

milestone_display_df = (
    milestone_display_df.rename(
        columns={
            "milestone_name": "Milestone",
            "milestone_type": "Type",
            "milestone_status": "Status",
            "baseline_date": "Baseline date",
            "forecast_date": "Forecast date",
            "actual_date": "Actual date",
            "forecast_delay_days": (
                "Forecast delay (days)"
            ),
        }
    )
)

st.dataframe(
    milestone_display_df,
    use_container_width=True,
    hide_index=True,
)

# ---------------------------------------------------------
# Decision-support recommendations
# ---------------------------------------------------------

st.markdown("### Recommended actions")

average_program_delay = (
    selected_program["avg_delay_days"]
)

delayed_milestones = milestone_df[
    milestone_df["forecast_delay_days"] > 0
]

major_delayed_milestones = milestone_df[
    (
        milestone_df["forecast_delay_days"] > 0
    )
    & (
        milestone_df["milestone_type"] == "Major"
    )
]

not_started_delayed = milestone_df[
    (
        milestone_df["forecast_delay_days"] > 0
    )
    & (
        milestone_df["milestone_status"]
        == "Not Started"
    )
]

recommendations = []

if average_program_delay >= 30:
    recommendations.append(
        "Escalate this program for portfolio "
        "leadership review because its average "
        "forecast delay is at least 30 days."
    )

elif average_program_delay >= 14:
    recommendations.append(
        "Review the program in the next operational "
        "planning meeting because its average delay "
        "exceeds 14 days."
    )

else:
    recommendations.append(
        "Continue routine monitoring. The program "
        "does not currently meet the medium- or "
        "high-risk delay threshold."
    )

if not major_delayed_milestones.empty:
    milestone_names = ", ".join(
        major_delayed_milestones[
            "milestone_name"
        ].tolist()
    )

    recommendations.append(
        "Prioritize dependency and resource reviews "
        f"for delayed major milestones: "
        f"{milestone_names}."
    )

if not not_started_delayed.empty:
    milestone_names = ", ".join(
        not_started_delayed[
            "milestone_name"
        ].tolist()
    )

    recommendations.append(
        "Confirm owners, dependencies, and start "
        "plans for delayed milestones that have not "
        f"started: {milestone_names}."
    )

if len(delayed_milestones) >= 3:
    recommendations.append(
        "Run a cross-functional schedule review "
        "because delays span at least three "
        "milestones and may indicate a systemic "
        "program issue."
    )

if (
    selected_program["strategic_priority"]
    == "Core"
    and average_program_delay >= 14
):
    recommendations.append(
        "Assess whether additional resources should "
        "be reassigned because this is a Core "
        "strategic program with material delay."
    )

for recommendation in recommendations:
    st.warning(recommendation)

# ---------------------------------------------------------
# Decision capture
# ---------------------------------------------------------

st.divider()
st.markdown("### Capture leadership decision")

with st.form(
    key=f"decision_form_{selected_program_id}"
):
    decision_status = st.selectbox(
        "Decision",
        [
            "Accept recommendation",
            "Modify recommendation",
            "Reject recommendation",
        ],
    )

    decision_rationale = st.text_area(
        "Decision rationale",
        placeholder=(
            "Explain why this decision was made, "
            "including relevant evidence, risks, "
            "or trade-offs."
        ),
    )

    decision_owner = st.text_input(
        "Decision owner",
        value=selected_program["program_owner"],
    )

    follow_up_date = st.date_input(
        "Follow-up date",
        value=date.today(),
    )

    submit_decision = st.form_submit_button(
        "Save decision"
    )

if submit_decision:
    if not decision_rationale.strip():
        st.error(
            "Please enter a decision rationale."
        )

    elif not decision_owner.strip():
        st.error(
            "Please enter a decision owner."
        )

    else:
        connection.execute(
            """
            INSERT INTO decisions (
                program_id,
                decision_status,
                decision_rationale,
                decision_owner,
                follow_up_date
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                selected_program_id,
                decision_status,
                decision_rationale.strip(),
                decision_owner.strip(),
                follow_up_date.isoformat(),
            ),
        )

        connection.commit()

        st.success(
            "Decision saved successfully."
        )

    st.markdown("### Decision history")

decision_history_query = """
SELECT
    decision_status,
    decision_rationale,
    decision_owner,
    follow_up_date,
    created_at
FROM decisions
WHERE program_id = ?
ORDER BY created_at DESC
"""

decision_history_df = pd.read_sql_query(
    decision_history_query,
    connection,
    params=(selected_program_id,),
)

if decision_history_df.empty:
    st.info(
        "No decisions have been recorded "
        "for this program."
    )

else:
    decision_history_df = (
        decision_history_df.rename(
            columns={
                "decision_status": "Decision",
                "decision_rationale": "Rationale",
                "decision_owner": "Owner",
                "follow_up_date": "Follow-up date",
                "created_at": "Created",
            }
        )
    )

    st.dataframe(
        decision_history_df,
        use_container_width=True,
        hide_index=True,
    )

connection.close()


