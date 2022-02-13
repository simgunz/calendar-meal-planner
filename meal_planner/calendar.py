from google.oauth2 import service_account
from googleapiclient.discovery import build


class Calendar:
    def __init__(self, credentials_file, calendar_id) -> None:
        credentials = service_account.Credentials.from_service_account_file(
            credentials_file, scopes=["https://www.googleapis.com/auth/calendar"]
        )
        self.service = build("calendar", "v3", credentials=credentials)
        self._id = calendar_id
