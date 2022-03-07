from datetime import datetime, timedelta

from .calendar import Event


class Planner:
    def generate_plan(self, start_date: datetime, end_date: datetime) -> list[Event]:
        start_time = datetime.min.time()
        event_start = datetime.combine(start_date, start_time)
        event_end = datetime.combine(start_date, start_time) + timedelta(hours=1)

        return [
            Event(
                event_start,
                event_end,
                timeZone="Europe/Rome",
                summary="Summary",
                description="Description",
            )
        ]
