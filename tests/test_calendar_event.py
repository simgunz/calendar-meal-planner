from datetime import datetime

from mealplanner.calendar import Event


def test_event():
    start = datetime(2022, 2, 1, 13, 0)
    end = datetime(2022, 2, 1, 14, 0)
    summary = "Almond chicken"
    description = "Put the chicken and almond in the pan."
    timeZone = "Europe/Rome"
    event = Event(start, end, timeZone, summary, description)
    assert start == event._start
    assert end == event._end
    assert timeZone == event._timeZone
    assert summary == event._summary
    assert description == event._description


def test_event_to_dict():
    start = datetime(2022, 2, 1, 13, 0)
    end = datetime(2022, 2, 1, 14, 0)
    summary = "Almond chicken"
    description = "Put the chicken and almond in the pan."
    timeZone = "Europe/Rome"
    event = Event(start, end, timeZone, summary, description)
    assert {
        "summary": summary,
        "description": description,
        "start": {"dateTime": "2022-02-01T13:00:00", "timeZone": "Europe/Rome"},
        "end": {"dateTime": "2022-02-01T14:00:00", "timeZone": "Europe/Rome"},
    } == event.to_dict()
