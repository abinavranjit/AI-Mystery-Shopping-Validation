"""Load and normalize vendor survey records (CSV/XLSX)."""
from pathlib import Path
import pandas as pd

REQUIRED = {"Survey ID_1", "Questions", "Rating"}

def load_surveys(path: str) -> pd.DataFrame:
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(path)
    if path.suffix.lower() == '.csv':
        df = pd.read_csv(path, dtype=str, keep_default_na=False)
    elif path.suffix.lower() in {'.xlsx', '.xls'}:
        df = pd.read_excel(path, dtype=str).fillna('')
    else:
        raise ValueError('Expected .csv, .xlsx or .xls')
    df.columns = df.columns.str.strip()
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f'Missing required columns: {sorted(missing)}')
    for col in ['Survey ID_1', 'Questions', 'Rating']:
        df[col] = df[col].astype(str).str.strip()
    if (df['Survey ID_1'] == '').any():
        raise ValueError('Blank survey IDs found')
    for col in ['Text', 'Shopper Name', 'Branch']:
        if col not in df:
            df[col] = ''
    return df
