import csv
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DATABASE_DIR = PROJECT_ROOT / "database"
DATABASE_PATH = DATABASE_DIR / "analytics_fabric.db"
SQL_DIR = PROJECT_ROOT / "sql"


def execute_sql_file(connection, filename):
    sql_path = SQL_DIR / filename
    sql = sql_path.read_text(encoding="utf-8")
    connection.executescript(sql)
    print(f"Executed {filename}")


def load_csv_into_table(
    connection,
    table_name,
    csv_filename,
):
    csv_path = DATA_DIR / csv_filename

    with csv_path.open(
        newline="",
        encoding="utf-8",
    ) as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    if not rows:
        raise ValueError(
            f"No rows found in {csv_filename}"
        )

    columns = list(rows[0].keys())

    column_names = ", ".join(columns)
    placeholders = ", ".join(
        "?" for _ in columns
    )

    insert_sql = (
        f"INSERT INTO {table_name} "
        f"({column_names}) "
        f"VALUES ({placeholders})"
    )

    values = []

    for row in rows:
        values.append(
            tuple(
                None if row[column] == ""
                else row[column]
                for column in columns
            )
        )

    connection.executemany(
        insert_sql,
        values,
    )

    print(
        f"Loaded {len(values)} rows "
        f"into {table_name}"
    )


def main():
    DATABASE_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    if DATABASE_PATH.exists():
        DATABASE_PATH.unlink()
        print("Removed previous database")

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    try:
        execute_sql_file(
            connection,
            "01_create_tables.sql",
        )

        load_csv_into_table(
            connection,
            "programs",
            "programs.csv",
        )

        load_csv_into_table(
            connection,
            "milestones",
            "milestones.csv",
        )

        execute_sql_file(
            connection,
            "02_kpi_views.sql",
        )

        connection.commit()

        program_count = connection.execute(
            "SELECT COUNT(*) FROM programs"
        ).fetchone()[0]

        milestone_count = connection.execute(
            "SELECT COUNT(*) FROM milestones"
        ).fetchone()[0]

        highest_delay_program = connection.execute(
            """
            SELECT
                program_id,
                program_name,
                therapeutic_area,
                development_stage,
                avg_delay_days,
                risk_level
            FROM program_health
            ORDER BY avg_delay_days DESC
            LIMIT 1
            """
        ).fetchone()

        print(
            f"Database created with "
            f"{program_count} programs"
        )

        print(
            f"Database created with "
            f"{milestone_count} milestones"
        )

        print(
            f"Database location: "
            f"{DATABASE_PATH}"
        )

        print(
            "Highest-risk program: "
            f"{highest_delay_program[0]} - "
            f"{highest_delay_program[1]}"
        )

        print(
            "Program context: "
            f"{highest_delay_program[2]}, "
            f"{highest_delay_program[3]}"
        )

        print(
            "Schedule health: "
            f"{highest_delay_program[4]} days average delay, "
            f"{highest_delay_program[5]}"
        )

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    main()
    