from datetime import datetime
from database import add_record, student_signed_today, get_today_records
from offline_storage import save_offline


# --------------------------
# SIGN ATTENDANCE
# --------------------------
def sign_attendance(name, studied, hours, topics, project):
    try:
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
            project
        ]

        add_record(record)

        return True

    except Exception as e:
        print("⚠️ Google Sheets failed, switching to offline backup...")
        print(e)

        save_offline(name, studied, hours, topics, project)

        return True


# --------------------------
# TODAY REPORT
# --------------------------
def get_today_report():
    today = datetime.now().strftime("%Y-%m-%d")
    return get_today_records(today)


# --------------------------
# MY PROGRESS (FIXED LOGIC)
# --------------------------
from database import get_all_records

def get_my_progress(name):
    records = get_all_records()

    user_records = [
        r for r in records
        if r.get("Name", "").strip().lower() == name.strip().lower()
    ]

    total_hours = 0
    topics = set()
    projects = set()

    for r in user_records:
        try:
            total_hours += int(r.get("Hours", 0))
        except (ValueError, TypeError):
            pass

        for topic in str(r.get("Topics", "")).split(","):
            topic = topic.strip()
            if topic:
                topics.add(topic)

        for project in str(r.get("Project built", "")).split(","):
            project = project.strip()
            if project:
                projects.add(project)

    return {
        "name": name,
        "days": len(user_records),
        "hours": total_hours,
        "topics": sorted(topics),
        "projects": sorted(projects),
        "streak": len(user_records)
    }