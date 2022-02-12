import pytest

from meal_planner.calendar import Calendar


@pytest.fixture
def calendar_discovery_build(mocker):
    mock = mocker.patch("meal_planner.calendar.build")
    mock.return_value = mocker.sentinel.service
    return mock


def test_calendar_init(mocker, calendar_discovery_build):
    calendar = Calendar(credentials_file="credential.json", calendar_id="id")

    calendar_discovery_build.assert_called_with(
        "calendar", "v3", mocker.sentinel.credentials
    )
    assert "id" == calendar._id
