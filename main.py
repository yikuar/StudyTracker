from fastapi import FastAPI
from pydantic import BaseModel

from logic import sign_attendance, get_today_report, get_my_progress
from offline_storage import save_offline

app = FastAPI(title="14-Day Python Challenge API")


# -------------------------
# DATA MODEL
# -------------------------
class Attendance(BaseModel):
    name: str
    studied: str
    hours: str
    topics: str
    project: str


# -------------------------
# SIGN ATTENDANCE (CORE ENDPOINT)
# -------------------------
@app.post("/attendance/sign")
def sign(att: Attendance):
    try:
        success = sign_attendance(
            att.name,
            att.studied,
            att.hours,
            att.topics,
            att.project
        )

        # Already signed case
        if not success:
            return {
                "status": "failed",
                "data": None,
                "message": "Already signed today"
            }

        # Success case (Google Sheets worked)
        return {
            "status": "success",
            "data": {
                "name": att.name,
                "studied": att.studied,
                "hours": att.hours,
                "topics": att.topics,
                "project": att.project
            },
            "message": "Attendance recorded successfully"
        }

    except Exception:
        # OFFLINE BACKUP (FAIL SAFE)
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
            "message": "Google Sheets failed, saved offline successfully"
        }


# -------------------------
# TODAY REPORT
# -------------------------
@app.get("/attendance/today")
def today_report():
    try:
        return {
            "status": "success",
            "data": get_today_report(),
            "message": "Today's attendance fetched successfully"
        }
    except Exception as e:
        return {
            "status": "error",
            "data": None,
            "message": str(e)
        }


# -------------------------
# PROGRESS TRACKING
# -------------------------
@app.get("/progress/{name}")
def progress(name: str):
    try:
        return {
            "status": "success",
            "data": get_my_progress(name),
            "message": "Progress fetched successfully"
        }
    except Exception as e:
        return {
            "status": "error",
            "data": None,
            "message": str(e)
        }