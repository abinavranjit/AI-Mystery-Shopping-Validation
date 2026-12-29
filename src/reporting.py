"""Create review workbook; does not send emails or disclose shopper data."""
from pathlib import Path
import pandas as pd

def save_report(rows: list[dict], destination: str) -> Path:
    out = Path(destination)
    out.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows)
    if df.empty:
        raise ValueError('No matching survey/transcript records; no report created')
    review = df[df['Review Required'] == True].copy()
    summary = df.groupby('Validation Status', dropna=False).size().reset_index(name='Count')
    with pd.ExcelWriter(out, engine='openpyxl') as writer:
        summary.to_excel(writer, sheet_name='Audit Summary', index=False)
        df.to_excel(writer, sheet_name='Detailed Validation', index=False)
        review.to_excel(writer, sheet_name='Review Queue', index=False)
    return out
