from flask import Flask, render_template, request, redirect, url_for

from logic import (
    sign_attendance,
    get_today_report,
    get_dashboard_stats,
    get_leaderboard,
    get_weekly_chart_data,
    get_recent_activity,
)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    # ==========================
    # Handle Attendance Form
    # ==========================

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        studied = request.form.get("studied", "Yes")
        hours = request.form.get("hours", "0")
        topics = request.form.get("topics", "")
        project = request.form.get("project", "")

        if name:

            sign_attendance(
                name,
                studied,
                hours,
                topics,
                project
            )

        return redirect(url_for("home"))

    # ==========================
    # Dashboard Data
    # ==========================

    stats = get_dashboard_stats()

    today_records = get_today_report()

    leaderboard = get_leaderboard()

    recent_activity = get_recent_activity()

    chart_labels, chart_hours = get_weekly_chart_data()

    # ==========================
    # Render Dashboard
    # ==========================

    return render_template(
        "index.html",
        stats=stats,
        today_records=today_records,
        leaderboard=leaderboard,
        recent_activity=recent_activity,
        chart_labels=chart_labels,
        chart_hours=chart_hours
    )


if __name__ == "__main__":
    app.run(debug=True)