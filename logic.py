from datetime import datetime
from collections import Counter, defaultdict
import re

from database import (
    add_record,
    student_signed_today,
    get_today_records,
    get_all_records,
)
from offline_storage import save_offline


# ===================================================
# SIGN ATTENDANCE
# ===================================================

def sign_attendance(name, studied, hours, topics, project):

    today = datetime.now().strftime("%Y-%m-%d")
    now = datetime.now().strftime("%H:%M:%S")

    try:

        if student_signed_today(name, today):
            return False

        add_record([
            today,
            name.strip(),
            now,
            studied,
            hours,
            topics,
            project
        ])

        return True

    except Exception:

        save_offline(
            name,
            studied,
            hours,
            topics,
            project
        )

        return True


# ===================================================
# TODAY REPORT
# ===================================================

def get_today_report():

    return get_today_records(
        datetime.now().strftime("%Y-%m-%d")
    )


# ===================================================
# MY PROGRESS
# ===================================================

def get_my_progress(name):

    records = get_all_records()

    user = [

        r for r in records

        if r.get("Name", "").strip().lower()
        == name.strip().lower()

    ]

    total = 0

    topics = set()

    projects = set()

    for r in user:

        try:

            total += float(r.get("Hours", 0))

        except:

            pass

        for t in str(
            r.get("Topics", "")
        ).split(","):

            t = t.strip()

            if t:
                topics.add(t)

        pf = r.get(
            "Project built",
            r.get("Project", "")
        )

        for p in str(pf).split(","):

            p = p.strip()

            if p:
                projects.add(p)

    return {

        "name": name,

        "days": len(user),

        "hours": total,

        "topics": sorted(topics),

        "projects": sorted(projects),

        "streak": len(user)

    }


# ===================================================
# DASHBOARD STATS
# ===================================================

def get_dashboard_stats():

    records = get_all_records()

    learners = set()

    total_hours = 0

    total_projects = 0

    counter = Counter()

    for r in records:

        name = r.get("Name", "").strip()

        if name:

            learners.add(name)

            counter[name] += 1

        hours_text = str(r.get("Hours", "0"))

        match = re.search(r"\d+(\.\d+)?", hours_text)

        if match:

            total_hours += float(match.group())

        if str(

            r.get(
                "Project built",
                r.get("Project", "")
            )

        ).strip():

            total_projects += 1

    return {

        "students": len(learners),

        "hours": int(total_hours),

        "projects": total_projects,

        "streak": max(counter.values(), default=0)

    }


# ===================================================
# LEADERBOARD
# ===================================================

def get_leaderboard(limit=5):

    totals = {}

    for r in get_all_records():

        name = r.get("Name", "").strip()

        if not name:

            continue

        hours_text = str(r.get("Hours", "0"))

        match = re.search(r"\d+(\.\d+)?", hours_text)

        hours = float(match.group()) if match else 0

        totals[name] = totals.get(name, 0) + hours

    return sorted(

        totals.items(),

        key=lambda x: x[1],

        reverse=True

    )[:limit]


# ===================================================
# WEEKLY CHART DATA
# ===================================================

def get_weekly_chart_data():

    records = get_all_records()

    week = defaultdict(float)

    order = [

        "Mon",

        "Tue",

        "Wed",

        "Thu",

        "Fri",

        "Sat",

        "Sun"

    ]

    for row in records:

        try:

            date = datetime.strptime(

                row["Date"],

                "%Y-%m-%d"

            )

            day = date.strftime("%a")

            hours_text = str(row["Hours"])

            match = re.search(

                r"\d+(\.\d+)?",

                hours_text

            )

            if match:

                week[day] += float(

                    match.group()

                )

        except Exception as e:

            print("Chart Error:", e)

    labels = order

    values = [

        week[d]

        for d in order

    ]

    print("Labels:", labels)

    print("Hours :", values)

    return labels, values

def get_recent_activity(limit=5):

    records = get_all_records()

    activities = []

    for row in reversed(records):

        activities.append({
            "name": row.get("Name", "Unknown"),
            "hours": row.get("Hours", "0"),
            "project": row.get("Project built", ""),
            "topics": row.get("Topics", ""),
            "time": row.get("Time", "")
        })

    return activities[:limit]