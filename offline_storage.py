import csv
import os
from datetime import datetime

FILE_NAME = "offline_backup.csv"

HEADERS = [
    "Name",
    "Time",
    "Studied",
    "Hours",
    "Topics",
    "Project"
]


def save_offline(name, studied, hours, topics, project):
    """
    Saves attendance locally when Google Sheets
    is unavailable.
    """

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Write headers only once
        if not file_exists:
            writer.writerow(HEADERS)

        writer.writerow([
            name,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            studied,
            hours,
            topics,
            project
        ])