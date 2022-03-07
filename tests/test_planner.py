from datetime import date

from mealplanner.planner import Planner


def test_planner_init():
    Planner()


def test_generate_events_between_two_dates():
    start_date = date(2022, 3, 13)
    end_date = date(2022, 3, 13)
    planner = Planner()

    events = planner.generate_plan(start_date, end_date)

    assert 1 == len(events)
    assert start_date == events[0].start.date()
    assert start_date == events[0].end.date()
