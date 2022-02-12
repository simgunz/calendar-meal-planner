from unittest import mock

import pytest
from google.oauth2 import service_account

from meal_planner.calendar import Calendar


@pytest.fixture(scope="session", autouse=True)
def credentials_file():
    with mock.patch.object(
        service_account.Credentials, "from_service_account_file"
    ) as _fixture:
        _fixture.return_value = mock.sentinel.credentials
        yield _fixture


def test_calendar_init():
    Calendar(credentials_file="credential.json")
