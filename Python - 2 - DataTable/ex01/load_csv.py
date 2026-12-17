import pandas as pd


def load(path: str) -> pd.DataFrame:
    """Load the CSV file at path, print its dimensions and return it
    as a pandas DataFrame.

    Prints the error and returns None if the file cannot be loaded.
    """
    try:
        if type(path) is not str:
            raise AssertionError("path must be a string")
        if not path.endswith(".csv"):
            raise AssertionError("file must be a .csv file")
        df = pd.read_csv(path)
    except Exception as e:
        print(f"{type(e).__name__}: {e}")
        return None
    print(f"Loading dataset of dimensions {df.shape}")
    return df
