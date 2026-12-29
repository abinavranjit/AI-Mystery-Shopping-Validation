"""Conservative vendor comparison: never equate keyword presence with proof."""
import pandas as pd
from .classification import classify

def normalize_rating(value):
    try:
        v = float(str(value).strip())
        return v if pd.notna(v) else None
    except (ValueError, TypeError):
        return None

def validate_row(row, transcript: str) -> dict:
    analysis = classify(str(row['Questions']), transcript)
    vendor = normalize_rating(row.get('Rating'))
    proposed = analysis['proposed_rating']
    if analysis['category'] == 'unmapped': status = 'UNMAPPED_QUESTION'
    elif not transcript.strip(): status = 'MISSING_TRANSCRIPT'
    elif not analysis['evidence']: status = 'INSUFFICIENT_EVIDENCE'
    elif vendor is None: status = 'INVALID_VENDOR_RATING'
    elif proposed is None: status = 'MANUAL_REVIEW'
    elif vendor != proposed: status = 'POTENTIAL_DISCREPANCY'
    else: status = 'PROVISIONAL_MATCH'
    return {
      'Category': analysis['category'], 'Generated Rating': proposed,
      'Evidence': analysis['evidence'], 'Indicators': ', '.join(analysis['indicators']),
      'Validation Status': status,
      'Review Required': status != 'PROVISIONAL_MATCH',
      'Review Notes': 'Keyword evidence is not speaker-attributed; confirm against audio before contacting vendor.'
    }
