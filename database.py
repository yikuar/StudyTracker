from config import get_sheet


def get_sheet_instance():
    """
    Returns the Google Sheet instance.
    """
    return get_sheet()


def get_all_records():
    """
    Returns all records from the Google Sheet.
    """
    sheet = get_sheet_instance()
    return sheet.get_all_records()


def add_record(record):
    """
    Adds a new attendance record.

    Expected format:
    [Date, Name, Time, Studied, Hours, Topics, Project built]
    """
    sheet = get_sheet_instance()
    sheet.append_row(record)


def get_today_records(today):
    """
    Returns all attendance records for the specified date.
    """
    records = get_all_records()
    return [row for row in records if row.get("Date") == today]


def student_signed_today(name, today):
    """
    Checks whether a student has already signed attendance today.

    Returns:
        True  -> Student has already signed in.
        False -> Student has not signed in.
    """
    records = get_today_records(today)

    for row in records:
        if row.get("Name", "").strip().lower() == name.strip().lower():
            return True

    return False