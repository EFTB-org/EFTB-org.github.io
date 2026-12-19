#!/usr/bin/env python3
"""Generate only the event headings, English keywords and Round 3 prompt."""
import argparse
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEST = ROOT / "frontend/static/audio/special_events/christmas_2026"
JOBS = {
    "event-title": "Christmas Event 2026. Santa's Christmas Challenge.",
    "team-adventure": "The Christmas Team Adventure.",
    "round-1": "Round one. English Challenge.",
    "christmas-word-challenge": "Christmas Word Challenge.",
    "christmas": "Christmas.",
    "food-and-drinks": "Food and Drinks.",
    "animals": "Animals.",
    "family-and-friends": "Family and Friends.",
    "round-2": "Round two. Jingle Bells Challenge.",
    "music-and-creativity": "Music and Creativity.",
    "jingle": "Jingle.",
    "bell": "Bell.",
    "santa": "Santa.",
    "snow": "Snow.",
    "round-3": "Round three. Teamwork Challenge.",
    "build-a-christmas-story": "Build a Christmas Story.",
    "one-christmas-night": "One Christmas night...",
    "christmas-message": "Christmas Message.",
}


def valid(path):
    if not path.is_file():
        return False
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)], capture_output=True, text=True
    )
    try:
        return result.returncode == 0 and float(result.stdout) > 0.25
    except ValueError:
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=JOBS)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    pending = [(name, speech) for name, speech in JOBS.items()
               if (not args.only or name == args.only)
               and (args.force or not valid(DEST / f"{name}.mp3"))]
    if not pending:
        return
    import torch
    import torchaudio
    from chatterbox.tts import ChatterboxTTS

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = ChatterboxTTS.from_pretrained(device=device)
    model.prepare_conditionals(str(ROOT / "python_scripts/kore_audio_prompt.wav"))
    DEST.mkdir(parents=True, exist_ok=True)
    for idx, (name, speech) in enumerate(pending, 1):
        print(f"{idx}/{len(pending)} {name}: {speech}", flush=True)
        with tempfile.TemporaryDirectory(dir=DEST) as tmp:
            wav = Path(tmp) / "clip.wav"
            mp3 = Path(tmp) / "clip.mp3"
            torchaudio.save(str(wav), model.generate(speech).cpu(), model.sr)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav),
                            "-codec:a", "libmp3lame", "-q:a", "3", str(mp3)], check=True)
            if not valid(mp3):
                raise RuntimeError(f"Invalid MP3: {name}")
            mp3.replace(DEST / f"{name}.mp3")
        if device == "cuda":
            torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
