from config import get_sheet


def get_sheet_instance():
    return get_sheet()


def get_all_records():
    sheet = get_sheet_instance()
    records = sheet.get_all_records()

    # Temporary debug
    print("\n===== GOOGLE SHEET RECORDS =====")
    for record in records:
        print(record)
    print("===============================\n")

    return records


def add_record(record):
    """
    record must be:
    [Date, Name, Time, Studied, Hours, Topics, Project built]
    """
    sheet = get_sheet_instance()
    sheet.append_row(record)


def get_today_records(today):
    records = get_all_records()
    return [row for row in records if row.get("Date") == today]


def student_signed_today(name, today):
    records = get_today_records(today)

    for row in records:
        if row.get("Name", "").strip().lower() == name.strip().lower():
            return True

    return False