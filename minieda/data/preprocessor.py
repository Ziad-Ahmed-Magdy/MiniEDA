import pandas as pd

from minieda.utils import settings
from .loader import get_df


_filtered_df: pd.DataFrame
_id_columns = []
_categorical_columns = []
_numerical_columns = []
_timestamp_columns = []


def get_filtered_df():
    return _filtered_df


def get_categorical_columns():
    return _categorical_columns


def get_numerical_columns():
    return _numerical_columns


def classify_columns():
    """Clean the DataFrame and cast columns to their inferred data types."""

    global _filtered_df

    _filtered_df = get_df().copy()
    category_limit = settings.category_limit
    _filtered_df = _filtered_df.drop_duplicates()
    _filtered_df = _filtered_df.dropna(axis=1, how="all")

    for column in _filtered_df.columns:

        if str(_filtered_df[column].dtype).startswith("datetime64"):
            continue

        try:
            if "date" in column.lower() or "time" in column.lower():
                _filtered_df[column] = pd.to_datetime(_filtered_df[column])
                continue
        except (ValueError, TypeError):
            pass

        if _filtered_df[column].nunique() + _filtered_df[column].isnull().sum() == len(_filtered_df):
            if not pd.api.types.is_float_dtype(_filtered_df[column]):
                _filtered_df[column] = _filtered_df[column].astype("string")

        elif _filtered_df[column].nunique() <= category_limit:
            _filtered_df[column] = _filtered_df[column].astype("category")


def handle_nulls(way="keep"):
    """Drop or keep null values in the DataFrame then automatically assign column groups."""

    global _filtered_df

    if way == "drop":
        _filtered_df = _filtered_df.dropna()
        print("Null values have been dropped.")

    if way == "keep":
        print("Null values have been kept.")

    _assign_columns(_filtered_df)
    return


def _assign_columns(df):
    """Group DataFrame column names by data type into indexes."""

    global  _id_columns, _categorical_columns, _numerical_columns, _timestamp_columns

    _id_columns = df.select_dtypes(include=['string']).columns.rename("id_columns")
    _timestamp_columns = df.select_dtypes(include=['datetime64', 'datetimetz']).columns.rename("timestamp_columns")
    _categorical_columns = df.select_dtypes(include=['category']).columns.rename("categorical_columns")
    _numerical_columns = df.select_dtypes(include=['number']).columns.rename("numerical_columns")
