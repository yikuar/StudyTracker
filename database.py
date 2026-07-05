from config import get_sheet


def get_sheet_instance():
    """
    Returns the active Google Sheet instance.
    """
    return get_sheet()


def get_all_records():
    """
    Returns all records from Google Sheets.
    """
    sheet = get_sheet_instance()
    return sheet.get_all_records()


def add_record(record):
    """
    Adds one attendance record.

    Format:
    [Date, Name, Time, Studied, Hours, Topics, Project]
    """
    sheet = get_sheet_instance()
    sheet.append_row(record)


def get_today_records(today):
    """
    Returns attendance records for the given date.
    """
    records = get_all_records()

    return [
        row
        for row in records
        if row.get("Date") == today
    ]


def student_signed_today(name, today):
    """
    Returns True if the student already signed today.
    """

    name = name.strip().lower()

    for row in get_today_records(today):

        if row.get("Name", "").strip().lower() == name:
            return True

    return False


def get_student_records(name):
    """
    Returns all records for one student.
    """

    name = name.strip().lower()

    return [
        row
        for row in get_all_records()
        if row.get("Name", "").strip().lower() == name
    ]