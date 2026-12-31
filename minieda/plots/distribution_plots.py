import matplotlib.pyplot as plt
import seaborn as sns

from minieda.utils import settings
from minieda.data import get_filtered_df, get_categorical_columns, get_numerical_columns
from ._helpers import setup_subplot, display_plot


def plot_bar_graph():
    """Plot frequency bar charts for each specified categorical column."""

    categorical_columns = get_categorical_columns()
    axes = setup_subplot(categorical_columns)

    if axes is None:
        return

    df = get_filtered_df()

    for i, column in enumerate(categorical_columns):

        frequency = df[column].value_counts()
        sns.barplot(x=frequency.index, y=frequency.values, ax=axes[i], color="skyblue")

        axes[i].set_title(f"Frequency of {column}")
        axes[i].tick_params(axis="x", rotation=30)
        axes[i].bar_label(axes[i].containers[0], padding=1)

    display_plot(categorical_columns)


def plot_histogram():
    """Plot histograms with mode and skewness annotations for each numerical column."""

    numerical_columns = get_numerical_columns()
    axes = setup_subplot(numerical_columns)

    if axes is None:
        return

    df = get_filtered_df()
    bars_width = settings.bars_width
    skew_threshold = settings.skew_threshold

    for i, column in enumerate(numerical_columns):

        start = int(df[column].min() // bars_width) * bars_width
        end = int(df[column].max() // bars_width + 1) * bars_width

        if df[column].max() % bars_width:
            bins = range(start, end + 1, bars_width)
        else:
            bins = range(start, end, bars_width)

        mode_values = ", ".join(map(str, df[column].mode()[:3]))
        skewness = df[column].skew()

        if skewness >= -skew_threshold:
            x_pos, x_align = 0.98, "right"
            if skewness > skew_threshold:
                skew_label = "Right"
            else:
                skew_label = "Symmetric"
        else:
            skew_label = "Left"
            x_pos, x_align = 0.02, "left"

        sns.histplot(data=df, x=column, bins=bins, ax=axes[i],color="skyblue", edgecolor="black")
        axes[i].set_title(f"Distribution of {column}")
        axes[i].set_xticks(bins)
        axes[i].tick_params(axis="x", rotation=30)

        axes[i].text(
            x_pos, 0.97,
            f"Mode = {mode_values}\nSkewness = {skewness:.2f} ({skew_label})",
            transform=axes[i].transAxes, ha=x_align, va="top",
            bbox=dict(boxstyle="round", facecolor="white", alpha=0.8)
        )

    display_plot(numerical_columns)


def plot_boxplot(columns, numeric_columns=None):
    """Plot single or grouped box-plots to show variable distributions and outliers."""

    axes = setup_subplot(columns)
    if axes is None:
        return

    df = get_filtered_df()
    tick_step = settings.tick_step

    for i, column in enumerate(columns):
        if numeric_columns:

            melted_data = df.melt(id_vars=column, value_vars=numeric_columns, var_name="var", value_name="Value")
            sns.boxplot(data=melted_data, x=column, y="Value", ax=axes[i], hue="var", palette="Set2")

            axes[i].tick_params(axis="x", rotation=30)
            axes[i].legend(title="Variable", frameon=False)

        else:

            if columns.name == "categorical_columns":
                print("Cannot display: There are no numerical_columns.")
                return

            sns.boxplot(data=df, y=column, ax=axes[i])
            axes[i].set_ylabel("Value")

        axes[i].set_title(f"Distribution of {column}")
        axes[i].yaxis.set_major_locator(plt.MultipleLocator(tick_step))

    display_plot(columns)
