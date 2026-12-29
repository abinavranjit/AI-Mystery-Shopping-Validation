# AI-Powered Mystery Shopping Validation (Prototype)

Python pipeline for comparing vendor-submitted mystery-shopping ratings with evidence extracted from audio transcripts. Based on a previously tested Whisper transcription and rule-based scoring workflow, reorganized into five modules.

**Status:** Demonstration prototype. Not deployed to vendor systems. All included records are synthetic. No automated vendor emails are sent.

## Five modules
1. `src/ingestion.py`: import CSV/XLSX vendor records and validate schema.
2. `src/transcription.py`: optional local OpenAI Whisper audio-to-text.
3. `src/classification.py`: extract question-specific keyword evidence.
4. `src/validation.py`: compare provisional contact-detail ratings; route other questions for manual review.
5. `src/reporting.py`: generate Excel summary, detailed validation, review queue.

`main.py` connects these modules. Missing transcript, unmapped question, no evidence and invalid vendor rating are distinct statuses.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py --vendor sample_data/surveys.csv --transcripts sample_data/transcripts --output audit_output.xlsx
python -m unittest discover -s tests
```

For transcription install `openai-whisper` and `ffmpeg`, then call `src.transcription.transcribe_file(...)` in Python. Model weights may download on first use. Transcription is optional when `.txt` files already exist.

## Required vendor columns
`Survey ID_1`, `Questions`, `Rating`; optional `Text`, `Shopper Name`, `Branch`. Transcript filenames must be `<survey-id>.txt` or end in `_<digits>].txt`.

## Critical limitations
- Keyword matches do **not** establish which speaker said something, whether an offer was made, or whether a statement was negated.
- The only provisional numeric score is for contact-detail keyword indicators. All other mapped questions are manual review, not scored as zero.
- No hardcoded accuracy/confidence percentages; no claim of ML accuracy.
- Vendor contact, SQL/ETL direct connection, semantic classification and approval workflows are future extensions, not implemented.
- Never upload actual recordings, names, credentials, customer data or proprietary vendor questionnaires without authorization. Synthetic examples only.
