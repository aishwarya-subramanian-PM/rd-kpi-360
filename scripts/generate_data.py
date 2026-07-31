import csv
import random
from datetime import date, timedelta
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"

random.seed(42)

THERAPEUTIC_AREAS = [
    "Oncology",
    "Immunology",
    "Neurology",
    "Rare Disease",
    "Vaccines",
]

DEVELOPMENT_STAGES = [
    "Discovery",
    "Preclinical",
    "Phase I",
    "Phase II",
    "Phase III",
]

STRATEGIC_PRIORITIES = [
    "Core",
    "Growth",
    "Exploratory",
]

MILESTONE_NAMES = [
    "Candidate Selection",
    "IND-Enabling Package",
    "First Patient In",
    "Interim Analysis",
    "Database Lock",
]


def generate_programs(program_count=20):
    programs = []
    base_date = date(2026, 1, 1)

    for index in range(1, program_count + 1):
        start_date = base_date - timedelta(
            days=random.randint(30, 900)
        )

        target_completion_date = start_date + timedelta(
            days=random.randint(500, 1600)
        )

        programs.append(
            {
                "program_id": f"P{index:03d}",
                "program_name": f"Program Horizon {index:02d}",
                "therapeutic_area": random.choice(
                    THERAPEUTIC_AREAS
                ),
                "development_stage": random.choice(
                    DEVELOPMENT_STAGES
                ),
                "program_owner": f"Program Lead {index:02d}",
                "strategic_priority": random.choice(
                    STRATEGIC_PRIORITIES
                ),
                "start_date": start_date.isoformat(),
                "target_completion_date": (
                    target_completion_date.isoformat()
                ),
            }
        )

    return programs


def generate_milestones(programs):
    milestones = []
    milestone_number = 1

    for program in programs:
        program_start = date.fromisoformat(
            program["start_date"]
        )

        # Select how far the program has progressed.
        #
        # -1:
        #   No milestone has started.
        #
        # 0:
        #   Candidate Selection is in progress.
        #
        # 1:
        #   Candidate Selection is complete and
        #   IND-Enabling Package is in progress.
        #
        # len(MILESTONE_NAMES):
        #   All milestones are complete.
        progress_position = random.randint(
            -1,
            len(MILESTONE_NAMES),
        )

        for position, milestone_name in enumerate(
            MILESTONE_NAMES
        ):
            baseline_date = program_start + timedelta(
                days=180 * (position + 1)
            )

            forecast_delay = random.choice(
                [-7, 0, 7, 14, 21, 35, 50]
            )

            forecast_date = baseline_date + timedelta(
                days=forecast_delay
            )

            # Enforce a logical milestone sequence.
            if progress_position == len(MILESTONE_NAMES):
                milestone_status = "Completed"

            elif position < progress_position:
                milestone_status = "Completed"

            elif position == progress_position:
                milestone_status = "In Progress"

            else:
                milestone_status = "Not Started"

            actual_date = ""

            if milestone_status == "Completed":
                actual_delay = random.randint(
                    -10,
                    20,
                )

                actual_date = (
                    baseline_date
                    + timedelta(days=actual_delay)
                ).isoformat()

            milestone_type = (
                "Major"
                if milestone_name
                in [
                    "Candidate Selection",
                    "First Patient In",
                    "Database Lock",
                ]
                else "Supporting"
            )

            milestones.append(
                {
                    "milestone_id": (
                        f"M{milestone_number:04d}"
                    ),
                    "program_id": program["program_id"],
                    "milestone_name": milestone_name,
                    "baseline_date": (
                        baseline_date.isoformat()
                    ),
                    "forecast_date": (
                        forecast_date.isoformat()
                    ),
                    "actual_date": actual_date,
                    "milestone_status": milestone_status,
                    "milestone_type": milestone_type,
                }
            )

            milestone_number += 1

    return milestones


def save_programs(programs):
    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_file = DATA_DIR / "programs.csv"

    with output_file.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=programs[0].keys(),
        )

        writer.writeheader()
        writer.writerows(programs)

    print(f"Created {output_file}")
    print(f"Generated {len(programs)} programs")


def save_milestones(milestones):
    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_file = DATA_DIR / "milestones.csv"

    with output_file.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=milestones[0].keys(),
        )

        writer.writeheader()
        writer.writerows(milestones)

    print(f"Created {output_file}")
    print(f"Generated {len(milestones)} milestones")


def main():
    programs = generate_programs()
    milestones = generate_milestones(programs)

    save_programs(programs)
    save_milestones(milestones)


if __name__ == "__main__":
    main()
    