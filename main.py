from fastapi import FastAPI
from pydantic import BaseModel

from logic import (
    sign_attendance,
    get_today_report,
    get_my_progress
)

from offline_storage import save_offline

# --------------------------------------------------
# FASTAPI APPLICATION
# --------------------------------------------------
app = FastAPI(
    title="StudyTracker API",
    version="1.0.0",
    description="Backend API for the StudyTracker application."
)


# --------------------------------------------------
# DATA MODEL
# --------------------------------------------------
class Attendance(BaseModel):
    name: str
    studied: str
    hours: str
    topics: str
    project: str


# --------------------------------------------------
# SIGN ATTENDANCE
# --------------------------------------------------
@app.post("/attendance/sign")
def sign(att: Attendance):
    """
    Records attendance for a student.
    """

    try:
        success = sign_attendance(
            att.name,
            att.studied,
            att.hours,
            att.topics,
            att.project
        )

        if not success:
            return {
                "status": "failed",
                "data": None,
                "message": "You have already signed in today."
            }

        return {
            "status": "success",
            "data": {
                "name": att.name,
                "studied": att.studied,
                "hours": att.hours,
                "topics": att.topics,
                "project": att.project
            },
            "message": "Attendance recorded successfully."
        }

    except Exception:
        # Offline backup if Google Sheets is unavailable
        save_offline(
            att.name,
            att.studied,
            att.hours,
            att.topics,
            att.project
        )

        return {
            "status": "offline_saved",
            "data": {
                "name": att.name,
                "studied": att.studied,
                "hours": att.hours,
                "topics": att.topics,
                "project": att.project
            },
            "message": "Google Sheets unavailable. Attendance saved locally."
        }


# --------------------------------------------------
# TODAY'S ATTENDANCE
# --------------------------------------------------
@app.get("/attendance/today")
def today_report():
    """
    Returns today's attendance records.
    """

    try:
        return {
            "status": "success",
            "data": get_today_report(),
            "message": "Today's attendance retrieved successfully."
        }

    except Exception as e:
        return {
            "status": "error",
            "data": None,
            "message": str(e)
        }


# --------------------------------------------------
# USER PROGRESS
# --------------------------------------------------
@app.get("/progress/{name}")
def progress(name: str):
    """
    Returns a user's study progress.
    """

    try:
        return {
            "status": "success",
            "data": get_my_progress(name),
            "message": "Progress retrieved successfully."
        }

    except Exception as e:
        return {
            "status": "error",
            "data": None,
            "message": str(e)
        }