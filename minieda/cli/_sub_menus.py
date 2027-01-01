"""Provide statistical category sub-menus for the CLI."""

from questionary import Choice, Separator

from minieda.stats import display_stats, calc_range, calc_iqr, display_regression_info
from minieda.plots import plot_bar_graph, plot_histogram, plot_scatter, plot_heatmap, plot_linear_regression
from ._prompts import ask_select


def tendency_menu():
    while True:

        choice = ask_select(
            "Central Tendency",
            [
                Separator(" "),
                Choice(title="1) Mean", value="1"),
                Choice(title="2) Median", value="2"),
                Separator(""),
                Choice(title="3) Bar graph", value="3"),
                Choice(title="4) Histogram", value="4"),
                Separator(""),
                Choice(title="←) Back", value="0"),
            ]
        )

        match choice:
            case "0":
                return
            case "1":
                display_stats("mean", "Mean")
            case "2":
                display_stats("median", "Median")
            case "3":
                plot_bar_graph()
            case "4":
                plot_histogram()


def dispersion_menu():
    while True:

        choice = ask_select(
            "Measure of Dispersion",
            [
                Separator(" "),
                Choice(title="1) Range", value="1"),
                Choice(title="2) IQR", value="2"),
                Choice(title="3) Box plots", value="3"),
                Separator(""),
                Choice(title="4) Variance", value="4"),
                Choice(title="5) Standard deviation", value="5"),
                Separator(""),
                Choice(title="←) Back", value="0"),
            ]
        )

        match choice:
            case "0":
                return
            case "1":
                display_stats(calc_range, "Range")
            case "2":
                display_stats(calc_iqr, "IQR")
            case "3":
                pass
            case "4":
                display_stats("var", "Variance")
            case "5":
                display_stats("std", "Standard Deviation")


def correlation_menu():
    while True:

        choice = ask_select(
            "Correlation",
            [
                Separator(" "),
                Choice(title="1) Scatter plot", value="1"),
                Choice(title="2) Matrix heatmap", value="2"),
                Separator(""),
                Choice(title="←) Back", value="0"),
            ]
        )

        match choice:
            case "0":
                return
            case "1":
                plot_scatter()
            case "2":
                plot_heatmap()


def regression_menu():
    while True:

        choice = ask_select(
            "Linear Regression",
            [
                Separator(" "),
                Choice(title="1) info", value="1"),
                Choice(title="2) line", value="2"),
                Separator(""),
                Choice(title="←) Back", value="0"),
            ]
        )

        match choice:
            case "0":
                return
            case "1":
                display_regression_info()
            case "2":
                plot_linear_regression()
