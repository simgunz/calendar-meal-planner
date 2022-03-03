import click

from .calendar import Calendar


@click.command()
@click.option("--credentials", help="google service account credentials json file")
@click.option(
    "--menu-calendar-id",
    help="the ID of the google calendar where to save the weekly menu",
)
def main(credentials, menu_calendar_id):
    calendar_menu = Calendar(credentials, menu_calendar_id)
