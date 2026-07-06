import os
import json
import gspread

from google.oauth2.service_account import Credentials
from dotenv import load_dotenv

# ---------------------------------
# LOAD ENVIRONMENT VARIABLES
# ---------------------------------

load_dotenv()

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

SPREADSHEET_NAME = "StudyTracker"

_client = None
_sheet = None


def get_sheet():

    global _client
    global _sheet

    if _sheet is not None:
        return _sheet

    try:

        google_credentials = os.getenv("GOOGLE_CREDENTIALS")

        if google_credentials:

            creds_info = json.loads(google_credentials)

            creds = Credentials.from_service_account_info(
                creds_info,
                scopes=SCOPES
            )

        else:

            creds = Credentials.from_service_account_file(
                "credentials.json",
                scopes=SCOPES
            )

        _client = gspread.authorize(creds)

        _sheet = _client.open(
            SPREADSHEET_NAME
        ).sheet1

        print("✅ Connected to Google Sheets")

        return _sheet

    except Exception as e:

        print("\n❌ Failed to connect to Google Sheets")
        print(e)
        raise