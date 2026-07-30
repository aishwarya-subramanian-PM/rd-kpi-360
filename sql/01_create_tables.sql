DROP TABLE IF EXISTS programs;

CREATE TABLE programs (
    program_id TEXT PRIMARY KEY,
    program_name TEXT NOT NULL,
    therapeutic_area TEXT NOT NULL,
    development_stage TEXT NOT NULL,
    program_owner TEXT NOT NULL,
    strategic_priority TEXT NOT NULL,
    start_date TEXT NOT NULL,
    target_completion_date TEXT NOT NULL
);
DROP TABLE IF EXISTS milestones;

CREATE TABLE milestones (
    milestone_id TEXT PRIMARY KEY,
    program_id TEXT NOT NULL,
    milestone_name TEXT NOT NULL,
    baseline_date TEXT NOT NULL,
    forecast_date TEXT NOT NULL,
    actual_date TEXT,
    milestone_status TEXT NOT NULL,
    milestone_type TEXT NOT NULL,
    FOREIGN KEY (program_id)
        REFERENCES programs(program_id)
);
DROP TABLE IF EXISTS decisions;

CREATE TABLE decisions (
    decision_id INTEGER PRIMARY KEY AUTOINCREMENT,
    program_id TEXT NOT NULL,
    decision_status TEXT NOT NULL,
    decision_rationale TEXT NOT NULL,
    decision_owner TEXT NOT NULL,
    follow_up_date TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (program_id)
        REFERENCES programs(program_id)
);
