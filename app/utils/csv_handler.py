
import csv
from pathlib import Path

from app.utils.logger import logger


BASE_DIR = Path(__file__).resolve().parents[2]

OUTPUT_DIR = BASE_DIR / "output"

CSV_FILE = OUTPUT_DIR / "employees.csv"


def save_to_csv(employees):

    logger.info("Starting CSV file generation")

    try:

        OUTPUT_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        fieldnames = [
            "employee_id",
            "first_name",
            "last_name",
            "job_title",
            "employment_status",
            "sub_unit",
            "supervisor"
        ]

        with open(
            CSV_FILE,
            mode="w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            writer.writerows(employees)

        logger.info(
            "Employee data saved to CSV successfully"
        )

        logger.info(
            "Total employees saved: %s",
            len(employees)
        )

        logger.info(
            "CSV file location: %s",
            CSV_FILE
        )

        return str(CSV_FILE)

    except Exception:

        logger.exception(
            "CSV file generation failed"
        )

        raise
