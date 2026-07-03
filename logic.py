from datetime import datetime

from database import (
    add_record,
    student_signed_today,
    get_today_records,
    get_all_records,
)

from offline_storage import save_offline


# ---------------------------------
# SIGN ATTENDANCE
# ---------------------------------
def sign_attendance(name, studied, hours, topics, project):
    """
    Records today's attendance.

    Returns:
        True  -> Attendance recorded successfully.
        False -> Student has already signed today.
    """

    today = datetime.now().strftime("%Y-%m-%d")
    time_now = datetime.now().strftime("%H:%M:%S")

    if student_signed_today(name, today):
        return False

    record = [
        today,
        name,
        time_now,
        studied,
        hours,
        topics,
        project,
    ]

    try:
        add_record(record)
        return True

    except Exception:
        print("⚠️ Google Sheets unavailable. Saving locally...")

        save_offline(
            name,
            studied,
            hours,
            topics,
            project,
        )

        return True


# ---------------------------------
# TODAY REPORT
# ---------------------------------
def get_today_report():
    """
    Returns today's attendance records.
    """
    today = datetime.now().strftime("%Y-%m-%d")
    return get_today_records(today)


# ---------------------------------
# USER PROGRESS
# ---------------------------------
def get_my_progress(name):
    """
    Returns a user's learning statistics.
    """

    records = get_all_records()

    user_records = [
        record
        for record in records
        if record.get("Name", "").strip().lower() == name.strip().lower()
    ]

    total_hours = 0
    topics = set()
    projects = set()

    for record in user_records:

        try:
            total_hours += int(record.get("Hours", 0))
        except (ValueError, TypeError):
            pass

        for topic in str(record.get("Topics", "")).split(","):
            topic = topic.strip()

            if topic:
                topics.add(topic)

        # Supports both old and new column names
        project_field = (
            record.get("Project built")
            or record.get("Project")
            or ""
        )

        for project in str(project_field).split(","):
            project = project.strip()

            if project:
                projects.add(project)

    return {
        "name": name,
        "days": len(user_records),
        "hours": total_hours,
        "topics": sorted(topics),
        "projects": sorted(projects),
        "streak": len(user_records),
    }