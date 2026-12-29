"""Optional offline Whisper transcription. Requires ffmpeg and openai-whisper."""
from pathlib import Path

def transcribe_file(audio_path: str, output_dir: str, model_name: str = 'medium') -> Path:
    try:
        import whisper
    except ImportError as exc:
        raise RuntimeError('Install optional dependency: pip install openai-whisper') from exc
    audio = Path(audio_path)
    if not audio.is_file():
        raise FileNotFoundError(audio)
    dest = Path(output_dir)
    dest.mkdir(parents=True, exist_ok=True)
    model = whisper.load_model(model_name)
    result = model.transcribe(str(audio))
    output = dest / (audio.stem + '.txt')
    output.write_text(result['text'].strip(), encoding='utf-8')
    return output
