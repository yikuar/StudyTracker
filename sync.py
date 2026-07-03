import csv
from database import add_record

FILE_NAME = "offline_backup.csv"


def sync_offline():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                add_record(
                    row["Name"],
                    row["Studied"],
                    row["Hours"],
                    row["Topics"],
                    row["Project"]
                )

        print("✅ Offline data synced to Google Sheets")

    except Exception as e:
        print("❌ Sync failed:", e)