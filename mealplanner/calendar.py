from datetime import datetime

import google_auth_httplib2
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import build_http


class Calendar:
    def __init__(self, credentials_file, calendar_id) -> None:
        credentials = service_account.Credentials.from_service_account_file(
            credentials_file, scopes=["https://www.googleapis.com/auth/calendar"]
        )
        http = google_auth_httplib2.AuthorizedHttp(credentials, http=build_http())
        self.service = build("calendar", "v3", http=http)
        self._id = calendar_id

    def last_event(self):
        events_result = (
            self.service.events()
            .list(calendarId=self._id, singleEvents=True, orderBy="startTime")
            .execute()
        )
        datetime_last_event = events_result.get("items", [])[-1]["start"]["dateTime"]
        return datetime.fromisoformat(datetime_last_event).date()


class Event:
    def __init__(self, start, end, timeZone, summary, description):
        self._start = start
        self._end = end
        self._timeZone = timeZone
        self._summary = summary
        self._description = description

    def to_dict(self):
        return {
            "summary": self._summary,
            "description": self._description,
            "start": {"dateTime": self._start.isoformat(), "timeZone": self._timeZone},
            "end": {"dateTime": self._end.isoformat(), "timeZone": self._timeZone},
        }
