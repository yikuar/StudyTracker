import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

SPREADSHEET_NAME = "Python 14 days challenge"


def get_sheet():
    try:
        creds = Credentials.from_service_account_file(
            "credentials.json",
            scopes=SCOPES
        )

        client = gspread.authorize(creds)

        sheet = client.open(SPREADSHEET_NAME).sheet1

        print("✅ Google Sheets connected successfully")
        return sheet

    except Exception as e:
        print("❌ Google Sheets connection failed:")
        print(e)
        raise e