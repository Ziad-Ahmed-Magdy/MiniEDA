from minieda.utils import settings, is_possible
from minieda.data import get_filtered_df, get_categorical_columns, get_numerical_columns


def display_stats(stat_func, stat_label):
    """Display overall and category-grouped statistics for numerical columns."""

    overall, category_dfs = _compute_stats(stat_func, stat_label)

    if overall is None:
        print(f"Cannot display {stat_label}: No numerical columns available.")
        return

    if category_dfs:
        for cdf in category_dfs.values():
            print(cdf, "\n\n")

    print(overall, "\n\n")


def calc_range(num):
    return num.max() - num.min()


def calc_iqr(num):
    return num.quantile(0.75) - num.quantile(0.25)


def _compute_stats(stat_func, stat_label):
    """Compute overall and category-grouped statistics for numerical columns."""

    numerical_columns = get_numerical_columns()
    if not is_possible(numerical_columns):
        return None, None

    df = get_filtered_df()
    categorical_columns = get_categorical_columns()
    round_num = settings.round_num
    overall = df[numerical_columns].agg(stat_func).round(round_num).to_frame(name=f"Overall {stat_label}")

    if not is_possible(categorical_columns):
        return overall, None

    category_dfs = {}
    for column in categorical_columns:
        cdf = df.groupby(column, observed=True, dropna=False)[numerical_columns].agg(stat_func).round(round_num)
        category_dfs[column] = cdf

    return overall, category_dfs
