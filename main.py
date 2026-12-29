"""Run: python main.py --vendor sample_data/surveys.csv --transcripts sample_data/transcripts --output audit.xlsx"""
import argparse
import re
from pathlib import Path
from src.ingestion import load_surveys
from src.validation import validate_row
from src.reporting import save_report

def extract_id(stem):
    # Supports old recording suffix _123] and simple SurveyID.txt names.
    match = re.search(r'_(\d+)\]$', stem)
    return match.group(1) if match else stem.strip()

def run(vendor, transcripts, output):
    df = load_surveys(vendor)
    folder = Path(transcripts)
    if not folder.is_dir(): raise NotADirectoryError(folder)
    by_id = {}
    for file in sorted(folder.glob('*.txt')):
        key = extract_id(file.stem)
        if key in by_id: raise ValueError(f'Duplicate transcript survey ID: {key}')
        by_id[key] = (file.name, file.read_text(encoding='utf-8'))
    rows = []
    for _, row in df.iterrows():
        record = row.to_dict()
        filename, transcript = by_id.get(record['Survey ID_1'], ('', ''))
        record.update(validate_row(record, transcript))
        record['Transcript File'] = filename
        rows.append(record)
    return save_report(rows, output)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--vendor', required=True)
    parser.add_argument('--transcripts', required=True)
    parser.add_argument('--output', default='audit_output.xlsx')
    args = parser.parse_args()
    print('Saved:', run(args.vendor, args.transcripts, args.output))
