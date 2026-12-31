from itertools import combinations

import matplotlib.pyplot as plt
import seaborn as sns

from minieda.utils import settings, is_possible
from minieda.stats import get_model
from minieda.data import get_filtered_df, get_numerical_columns
from ._helpers import setup_subplot, display_plot


def plot_scatter():
    """Plot scatter plots for every unique pair of numerical columns."""

    numerical_columns = get_numerical_columns()
    pairs = list(combinations(numerical_columns, 2))
    axes = setup_subplot(pairs)

    if axes is None:
        return

    df = get_filtered_df()

    for i, (x_column, y_column) in enumerate(pairs):
        sns.scatterplot(data=df, x=x_column, y=y_column, ax=axes[i])

        axes[i].set_title(f"{x_column} vs. {y_column}")
        axes[i].set_xlabel(x_column)
        axes[i].set_ylabel(y_column)

    display_plot(pairs)


def plot_heatmap():
    """Plot a correlation matrix heatmap for the specified numerical columns."""

    numerical_columns = get_numerical_columns()
    if not is_possible(numerical_columns, 2):
        print(f"Cannot display: At least 2 numerical columns are required.")
        return

    df = get_filtered_df()
    round_num = settings.round_num
    raw_width = settings.raw_width
    raw_height = settings.raw_height
    matrix = df[numerical_columns].corr()

    plt.subplots(figsize=(raw_width,raw_height))
    sns.heatmap(data=matrix, annot=True, fmt=f".{round_num}f", cmap="coolwarm", vmin=-1, vmax=1, linewidths=1)
    plt.title("Correlation Matrix Heatmap")
    display_plot(numerical_columns)


def plot_linear_regression():
    """Plot test data and a fitted regression line for a correlated column pair."""

    numerical_columns = get_numerical_columns()
    if not is_possible(numerical_columns, 2):
        print(f"Cannot display: At least 2 numerical columns are required.")
        return

    model, x_data, y_data, y_prediction = get_model(numerical_columns)
    if model is None:
        print("Cannot display: No valid correlation found.")
        return

    raw_width = settings.raw_width
    raw_height = settings.raw_height

    plt.subplots(figsize=(raw_width,raw_height))
    sns.scatterplot(x=x_data, y=y_data, label="Test Data")
    sns.lineplot(x=x_data, y=y_prediction, color="red", label="Regression Line")

    plt.title(f'Linear Regression: {x_data.name} vs {y_data.name}')
    plt.legend(frameon=False, loc="upper left")

    display_plot(numerical_columns)
