"""Functions for loading CSV and Excel data.

We will implement this module in a later lesson.
"""

import pandas as pd
from pathlib import Path


def load_csv(file_path):
    """
    Read a CSV file and return its data as a DataFrame.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    data = pd.read_csv(file_path)

    return data


