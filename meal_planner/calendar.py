from google.oauth2 import service_account


class Calendar:
    def __init__(self, credentials_file) -> None:
        service_account.Credentials.from_service_account_file(
            credentials_file, scopes=["https://www.googleapis.com/auth/calendar"]
        )
