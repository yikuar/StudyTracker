from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
)

from logic import (
    sign_attendance,
    get_today_report,
    get_dashboard_stats,
    get_leaderboard,
    get_weekly_chart_data,
    get_recent_activity,
)

app = Flask(__name__)

# Required for flash messages
app.secret_key = "studytracker_secret_key_v1"


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        studied = request.form.get("studied", "Yes")
        hours = request.form.get("hours", "0")
        topics = request.form.get("topics", "")
        project = request.form.get("project", "")

        if not name:

            flash("Please enter your name.", "warning")

            return redirect(url_for("home"))

        success = sign_attendance(
            name,
            studied,
            hours,
            topics,
            project
        )

        if success:

            flash(
                "Attendance recorded successfully!",
                "success"
            )

        else:

            flash(
                "You have already signed in today.",
                "warning"
            )

        return redirect(url_for("home"))

    stats = get_dashboard_stats()

    today_records = get_today_report()

    leaderboard = get_leaderboard()

    recent_activity = get_recent_activity()

    chart_labels, chart_hours = get_weekly_chart_data()

    return render_template(
        "index.html",
        stats=stats,
        today_records=today_records,
        leaderboard=leaderboard,
        recent_activity=recent_activity,
        chart_labels=chart_labels,
        chart_hours=chart_hours,
    )


if __name__ == "__main__":
    app.run(debug=True)