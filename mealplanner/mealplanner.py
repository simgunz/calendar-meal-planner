from pathlib import PurePath

import appdirs
import click
import click_config_file

from .calendar import Calendar


@click.command()
@click.option("--credentials", help="google service account credentials json file")
@click.option(
    "--menu-calendar-id",
    help="the ID of the google calendar where to save the weekly menu",
)
@click_config_file.configuration_option(
    config_file_name=str(PurePath(appdirs.user_config_dir()) / "mealplannerrc")
)
def main(credentials: str, menu_calendar_id: str) -> None:
    calendar_menu = Calendar(credentials, menu_calendar_id)
    print("Last event on calendar menu was: " + calendar_menu.last_event().isoformat())
