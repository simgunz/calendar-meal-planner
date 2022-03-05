import json

import click


@click.group(
    help="Remove possibly sensitive information from the google API responses."
)
def cli():
    pass


@cli.command()
@click.argument("response_file", type=click.File("r"))
def calendar_events_list(response_file):
    response = json.load(response_file)
    response["etag"] = '"CALENDAR_ETAG"'
    for item in response["items"]:
        item["etag"] = '"EVENT_ETAG"'
        item["id"] = "EVENT_ID"
        item["htmlLink"] = "https://www.google.com/calendar/event?eid=HTML_LINK_EID"
        item["organizer"]["email"] = "ID@group.calendar.google.com"
        item["creator"]["email"] = "user@gmail.com"
        item["iCalUID"] = "ICAL_UID"
    print(json.dumps(response))


if __name__ == "__main__":
    cli()
