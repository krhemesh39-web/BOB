"""Safe WAV metadata inspection using Python's standard library."""
import wave
from pathlib import Path


def inspect_wav(path: str) -> dict:
    """Return basic technical metadata; does not upload or alter the file."""
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f"Audio file not found: {file_path}")
    with wave.open(str(file_path), "rb") as audio_file:
        channels = audio_file.getnchannels()
        sample_rate = audio_file.getframerate()
        frames = audio_file.getnframes()
        return {
            "filename": file_path.name,
            "channels": channels,
            "sample_rate_hz": sample_rate,
            "duration_seconds": round(frames / sample_rate, 2) if sample_rate else 0,
            "sample_width_bytes": audio_file.getsampwidth(),
        }
