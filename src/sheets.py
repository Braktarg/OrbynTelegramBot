from datetime import datetime, timezone
from pathlib import Path

import gspread
from google.oauth2.service_account import Credentials

from src.config import GOOGLE_SERVICE_ACCOUNT_JSON, GOOGLE_SHEET_ID, SHEET_HEADERS

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def _get_worksheet() -> gspread.Worksheet:
    creds_path = Path(GOOGLE_SERVICE_ACCOUNT_JSON)
    credentials = Credentials.from_service_account_file(str(creds_path), scopes=SCOPES)
    client = gspread.authorize(credentials)
    spreadsheet = client.open_by_key(GOOGLE_SHEET_ID)
    worksheet = spreadsheet.sheet1

    existing = worksheet.row_values(1)
    if not existing:
        worksheet.append_row(SHEET_HEADERS, value_input_option="USER_ENTERED")
    elif [h.lower() for h in existing] != SHEET_HEADERS:
        worksheet.update("A1:D1", [SHEET_HEADERS])

    return worksheet


def log_lead(lead_text: str, decision: str, reason: str) -> None:
    worksheet = _get_worksheet()
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    worksheet.append_row(
        [timestamp, lead_text, decision, reason],
        value_input_option="USER_ENTERED",
    )
