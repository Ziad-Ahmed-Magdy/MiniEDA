import sys

import questionary

from ._menu_theme import theme


def ask_select(message, choices):
    """Ask the user to select one of the choices."""
    choice = questionary.select(
        message,
        choices=choices,
        style=theme.style,
        pointer=theme.pointer,
        instruction=theme.instruction,
    ).ask(kbi_msg=theme.kbi_msg)

    check_exit(choice)
    return choice


def check_exit(choice=None):
    """Exit the program gracefully if the user inputs Ctrl+C."""
    if choice is None:
        print("\nExiting program. Goodbye!")
        sys.exit()
