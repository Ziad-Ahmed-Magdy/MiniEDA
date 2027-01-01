from dataclasses import dataclass

from questionary import Style


@dataclass
class MenuTheme:
    """Store questionary styling, prompt symbols, and exit messages for CLI menus."""
    pointer: str = ""
    instruction: str = " "
    kbi_msg: str = ""
    style: Style = Style([
    ("qmark", "fg:forestgreen bold"),
    ("question", "bold"),
    ("pointer", "fg:limegreen bold"),
    ("highlighted", "fg:limegreen bold"),
    ("answer", "fg:forestgreen bold"),
    ])

theme = MenuTheme()