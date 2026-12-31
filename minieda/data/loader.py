from pathlib import Path
from urllib.parse import urlparse
from zipfile import BadZipFile

import pandas as pd


_LOAD_ERRORS = (OSError, ValueError, UnicodeDecodeError, BadZipFile)
_df: pd.DataFrame


def get_df():
    return _df


def set_df(source):

    global _df
    new_df = _read_file(source)

    if new_df is None:
        return False

    _df = new_df
    print("Dataset is loaded successfully.")
    return True


def _read_file(source):

    cleaned_source = str(source).strip().strip('"').strip("'") if source else ""
    if not cleaned_source:
        print("Cannot load dataset: No source is provided.")
        return None

    parsed = urlparse(cleaned_source)
    scheme = parsed.scheme.lower()
    if scheme in ("http", "https"):
        return _load_url(parsed, cleaned_source)
    else:
        return _load_path(cleaned_source)


def _load_url(parsed, cleaned_url):
    extension = Path(parsed.path).suffix.lower()
    if extension:
        return _load_df(extension, cleaned_url)

    try:
        return pd.read_csv(cleaned_url)
    except _LOAD_ERRORS:
        try:
            return pd.read_excel(cleaned_url)
        except _LOAD_ERRORS :
            print("Invalid URL or unsupported file format: Make sure the link points to a valid CSV or Excel file.")
            return None


def _load_path(uncleaned_path):
    clean_path = Path(uncleaned_path)
    extension = clean_path.suffix.lower()
    return _load_df(extension, clean_path)


def _load_df(extension, cleaned_source):

    try:
        match extension:
            case ".csv":
                return pd.read_csv(cleaned_source)
            case ".xlsx" | ".xls":
                return pd.read_excel(cleaned_source)
            case _:
                raise ValueError("Invalid file extension: Make sure the file extension is (.csv, .xlsx, .xls)")

    except Exception as e:
        print(e)
        return None
