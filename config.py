import gspread
from google.oauth2.service_account import Credentials

# ---------------------------------
# GOOGLE SHEETS CONFIGURATION
# ---------------------------------

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

SPREADSHEET_NAME = "StudyTracker"

# ---------------------------------
# CACHE (Keep one connection alive)
# ---------------------------------

_client = None
_sheet = None


def get_sheet():
    """
    Returns a cached Google Sheet instance.
    The connection is created only once.
    """

    global _client
    global _sheet

    if _sheet is not None:
        return _sheet

    try:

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