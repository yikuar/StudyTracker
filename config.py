import gspread
from google.oauth2.service_account import Credentials

# ---------------------------------
# GOOGLE SHEETS CONFIGURATION
# ---------------------------------

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

# Change this if your spreadsheet name changes.
SPREADSHEET_NAME = "Python 14 days challenge"

# Service Account Credentials File
CREDENTIALS_FILE = "credentials.json"


def get_sheet():
    """
    Connects to Google Sheets and returns
    the first worksheet.
    """

    try:
        creds = Credentials.from_service_account_file(
            CREDENTIALS_FILE,
            scopes=SCOPES
        )

        client = gspread.authorize(creds)

        sheet = client.open(SPREADSHEET_NAME).sheet1

        print("✅ Google Sheets connected successfully.")

        return sheet

    except Exception as e:
        print("❌ Google Sheets connection failed.")
        print(e)
        raises