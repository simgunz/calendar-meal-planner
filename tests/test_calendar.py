from unittest import mock

import pytest
from google.oauth2 import service_account

import meal_planner
from meal_planner.calendar import Calendar


@pytest.fixture(scope="session", autouse=True)
def credentials_file():
    with mock.patch.object(
        service_account.Credentials, "from_service_account_file"
    ) as _fixture:
        _fixture.return_value = mock.sentinel.credentials
        yield _fixture


@pytest.fixture(scope="session", autouse=True)
def calendar_discovery_build():
    with mock.patch.object(meal_planner.calendar, "build") as _fixture:
        _fixture.return_value = mock.sentinel.service
        yield _fixture


def test_calendar_init(calendar_discovery_build):
    Calendar(credentials_file="credential.json")

    calendar_discovery_build.assert_called_with(
        "calendar", "v3", mock.sentinel.credentials
    )
