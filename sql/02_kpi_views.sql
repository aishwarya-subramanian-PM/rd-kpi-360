DROP VIEW IF EXISTS milestone_health;

CREATE VIEW milestone_health AS
SELECT
    program_id,

    COUNT(*) AS total_milestones,

    SUM(
        CASE
            WHEN milestone_status = 'Completed'
            THEN 1
            ELSE 0
        END
    ) AS completed_milestones,

    ROUND(
        AVG(
            CASE
                WHEN milestone_status != 'Completed'
                THEN
                    JULIANDAY(forecast_date)
                    - JULIANDAY(baseline_date)
            END
        ),
        1
    ) AS avg_delay_days

FROM milestones

GROUP BY program_id;
DROP VIEW IF EXISTS program_health;

CREATE VIEW program_health AS
SELECT
    p.program_id,
    p.program_name,
    p.therapeutic_area,
    p.development_stage,
    p.program_owner,
    p.strategic_priority,
    mh.total_milestones,
    mh.completed_milestones,
    mh.avg_delay_days,

    CASE
        WHEN mh.avg_delay_days >= 30
        THEN 'High Risk'

        WHEN mh.avg_delay_days >= 14
        THEN 'Medium Risk'

        ELSE 'Low Risk'
    END AS risk_level

FROM programs AS p

LEFT JOIN milestone_health AS mh
    ON p.program_id = mh.program_id;
    