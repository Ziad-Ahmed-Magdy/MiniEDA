import pandas as pd
from scipy import stats

from minieda.utils import settings, is_possible
from minieda.data import get_filtered_df, get_numerical_columns


def display_regression_info():
    """Print the formatted linear regression equation, test R² percentage and RMSE."""

    status, result = _compute_regression_info()

    if status == "no numeric columns":
        print("Cannot display regression info: At least 2 numerical columns are required.")
        return

    if status == "no correlations":
        print("Cannot display regression info: There are no correlations between variables.")
        return

    equation, r_squared_pct, rmse, round_num = result
    print(f"Linear regression equation: {equation}")
    print(f"Percentage of coefficient of determination (r²): {round(r_squared_pct, round_num)}%")
    print(f"Test RMSE: {round(rmse, round_num)}\n\n")


def display_intervals(level=95):
    """Print a formatted MultiIndex DataFrame of confidence intervals."""

    rows = _compute_intervals(level)

    if rows is None:
        print("Cannot display confidence interval: No numerical columns available.")
        return

    round_num = settings.round_num
    ldf = pd.DataFrame.from_dict(rows, orient="index").round(round_num)
    ldf.columns = pd.MultiIndex.from_tuples(ldf.columns)
    print(ldf)


def get_model(numerical_columns):
    """Fit a simple linear regression model on an 80/20 split and return test predictions."""

    df = get_filtered_df()
    matrix = df[numerical_columns].corr()

    for column in numerical_columns:
        matrix.loc[column, column] = 0

    x_column, y_column = matrix.abs().stack().idxmax()

    if x_column == y_column:
        return None, None, None, None

    train_data = df[[x_column, y_column]].dropna().sample(frac=0.8, random_state=42)
    test_data = df[[x_column, y_column]].drop(train_data.index)

    model = stats.linregress(train_data[x_column], train_data[y_column])
    y_prediction = model.intercept + (model.slope * test_data[x_column])

    return model, test_data[x_column], test_data[y_column], y_prediction


def _compute_regression_info():
    """Fit a simple linear regression model on a numeric pair and compute test metrics (default: strongest pair)."""

    numerical_columns = get_numerical_columns()
    if not is_possible(numerical_columns, 2):
        return "no numeric columns", None

    round_num = settings.round_num
    model, x_data, y_data, y_prediction = get_model(numerical_columns)

    # Diagonal is picked only if all correlations are 0
    if model is None:
        return "no correlations", None

    r = stats.linregress(y_data, y_prediction).rvalue
    r_squared_pct = (r ** 2) * 100
    rmse = ((y_data - y_prediction) ** 2).mean() ** 0.5

    sign = "-" if model.slope < 0 else "+"
    equation = (f"{y_data.name} = {round(model.intercept, round_num)} {sign} "
                f"{round(abs(model.slope), round_num)} {x_data.name}")

    return "Valid", (equation, r_squared_pct, rmse, round_num)


def _compute_intervals(level):
    """Compute confidence interval bounds for each numerical column at a given confidence level."""

    numerical_columns = get_numerical_columns()
    if not is_possible(numerical_columns):
        return None

    df = get_filtered_df()
    sample_test = stats.ttest_1samp(df[numerical_columns], popmean=0, nan_policy="omit")
    interval = sample_test.confidence_interval(confidence_level=(level / 100))

    rows = {}
    row = {}

    for column, low, high in zip(numerical_columns, interval.low, interval.high):
        row[(column, "Low")] = low
        row[(column, "High")] = high

    rows[f"{level}%"] = row
    return rows
