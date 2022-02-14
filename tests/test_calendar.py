import datetime
from pathlib import Path
import pytest

from googleapiclient.http import HttpMock

from meal_planner.calendar import Calendar


@pytest.fixture
def data_dir():
    return Path(__file__).parent / "data"


@pytest.fixture
def calendar_discovery_build(mocker):
    mock = mocker.patch("meal_planner.calendar.build")
    mock.return_value = mocker.sentinel.service
    return mock


def test_calendar_init(mocker, calendar_discovery_build):
    calendar = Calendar(credentials_file="credential.json", calendar_id="id")

    calendar_discovery_build.assert_called_with("calendar", "v3", http=mocker.ANY)
    assert "id" == calendar._id


def test_last_event(mocker, data_dir):
    events_list_json = data_dir / "calendar-events-list.json"
    http = HttpMock(events_list_json, {"status": "200"})
    mock = mocker.patch("meal_planner.calendar.google_auth_httplib2.AuthorizedHttp")
    mock.return_value = http

    calendar = Calendar(credentials_file="credential.json", calendar_id="id")
    last_event_date = calendar.last_event()

    assert datetime.date(2022, 2, 21) == last_event_date
