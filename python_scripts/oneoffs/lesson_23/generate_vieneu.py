#!/usr/bin/env python3
"""Generate Vietnamese TTS using the Teachers' Day VieNeu / Mai Anh setup."""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path

from vieneu import Vieneu

ROOT = Path(__file__).resolve().parents[3]
DEST = ROOT / "frontend/static/audio/lesson-23"

def valid(path):
    if not path.is_file() or path.stat().st_size < 1000:
        return False
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True)
    try:
        return result.returncode == 0 and float(result.stdout.strip()) > .25
    except ValueError:
        return False

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--missing-only", action="store_true")
    parser.add_argument("--only")
    args = parser.parse_args()
    jobs = json.loads((DEST / "jobs.json").read_text())["vietnamese"]
    if args.only:
        jobs = [job for job in jobs if job[1] == args.only]
        if not jobs:
            parser.error("Unknown Vietnamese audio path")
    if args.missing_only:
        jobs = [(text, name) for text, name in jobs if not valid(DEST / name)]
    if not jobs:
        return
    tts = Vieneu()
    with tempfile.TemporaryDirectory(dir=DEST) as directory:
        tmp = Path(directory)
        for i, (text, name) in enumerate(jobs, 1):
            print(f"{i}/{len(jobs)} {name}", flush=True)
            mp3 = tmp / name
            mp3.parent.mkdir(parents=True, exist_ok=True)
            wav = mp3.with_suffix(".wav")
            tts.save(tts.infer(text, voice="Mai Anh"), str(wav))
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav),
                            "-codec:a", "libmp3lame", "-q:a", "3", str(mp3)], check=True)
            if not valid(mp3):
                raise RuntimeError(f"Invalid clip: {name}")
            subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(mp3), "-f", "null", "-"], check=True)
        # Replace only after every selected clip is successfully generated and validated.
        for _, name in jobs:
            (DEST / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp / name).replace(DEST / name)
    print(f"Generated {len(jobs)} Vietnamese clips with VieNeu / Mai Anh", flush=True)

if __name__ == "__main__":
    main()
