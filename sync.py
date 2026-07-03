import csv
import os
from database import add_record

FILE_NAME = "offline_backup.csv"


def sync_offline():
    """
    Syncs offline attendance records to Google Sheets.
    """

    if not os.path.exists(FILE_NAME):
        print("ℹ️ No offline backup found.")
        return

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                record = [
                    row["Time"].split()[0],      # Date
                    row["Name"],                 # Name
                    row["Time"].split()[1],      # Time
                    row["Studied"],              # Studied
                    row["Hours"],                # Hours
                    row["Topics"],               # Topics
                    row["Project"]               # Project
                ]

                add_record(record)

        print("✅ Offline data synced successfully.")

    except Exception as e:
        print(f"❌ Sync failed: {e}")