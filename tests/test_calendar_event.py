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
