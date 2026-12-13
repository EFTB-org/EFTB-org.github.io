#!/usr/bin/env python3
"""Validate Lesson 24 audio links, dialogue alignment, and MP3 decoding."""
import json
import re
import subprocess
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[3]
STATIC = ROOT / "frontend/static"
AUDIO = STATIC / "audio/lesson-24"
PAGE = ROOT / "frontend/content/docs/topic_6/lesson-24.md"
RAW = next((ROOT / "python_scripts/raw_lessons/LESSON-24").glob("*.md"))

def main():
    page = PAGE.read_text()
    refs = {STATIC / s.lstrip("/") for s in re.findall(r'\b(?:src|json)="([^"]+)"', page)}
    dialogues = [json.loads((AUDIO / folder / "conversation.json").read_text())
                 for folder in ("think-and-speak", "conversation")]
    assert len(dialogues[0]) == len(dialogues[1]) == 13
    assert Counter(row["speaker"] for row in dialogues[0]) == {"Bo": 7, "Na": 6}
    for vi, en in zip(*dialogues):
        assert vi["speaker"] == en["speaker"] and vi["en"] == en["text"] and vi["audio"] == en["audio"]
        for folder, row in zip(("think-and-speak", "conversation"), (vi, en)):
            refs.add(AUDIO / folder / row["audio"])
    jobs = json.loads((AUDIO / "jobs.json").read_text())
    expected = {AUDIO / name for lang in ("english", "vietnamese") for _, name in jobs[lang]}
    expected.update(AUDIO / "think-and-speak" / row["audio"] for row in dialogues[0])
    assert len(expected) == len(jobs["english"]) + len(jobs["vietnamese"]) + 13, len(expected)
    assert expected <= refs, expected - refs
    missing = sorted(str(p.relative_to(ROOT)) for p in refs if not p.is_file())
    print(f"References: {len(refs)}; expected lesson MP3s: {len(expected)}; missing: {len(missing)}")
    for name in missing:
        print("MISSING", name)
    if missing:
        raise SystemExit(1)
    invalid = []
    for path in sorted(expected):
        result = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", str(path)], capture_output=True, text=True)
        try:
            assert result.returncode == 0 and float(result.stdout) > 0.25
        except (ValueError, AssertionError):
            invalid.append(str(path))
            continue
        decoded = subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(path),
                                  "-f", "null", "-"], capture_output=True, text=True)
        if decoded.returncode:
            invalid.append(str(path))
    print(f"Invalid or undecodable lesson MP3s: {len(invalid)}")
    for name in invalid:
        print("INVALID", name)
    if invalid:
        raise SystemExit(1)
    print("Validation passed: dialogue alignment, all references, and audio decoding.")

if __name__ == "__main__":
    main()
