import math

import matplotlib.pyplot as plt

from minieda.utils import settings, is_possible


def display_plot(columns):
    """Adjust layout and display the plots if valid columns exist."""

    if is_possible(columns):
        plt.tight_layout()
        plt.show()


def setup_subplot(columns):
    """Initialize a subplot and hide unused axes."""

    if not is_possible(columns):
        name = getattr(columns, "name", "pairs")
        print(f"Cannot display: There are no {name}.")
        return None

    num_cols = settings.num_cols
    raw_width = settings.raw_width
    raw_height = settings.raw_height

    num_rows = math.ceil(len(columns) / num_cols)
    total_width = num_cols * raw_width
    total_height = num_rows * raw_height

    _, axes = plt.subplots(num_rows, num_cols, figsize=(total_width, total_height), squeeze=False)
    axes = axes.flatten()

    for i in range(len(columns), len(axes)):
        axes[i].set_visible(False)

    return axes
