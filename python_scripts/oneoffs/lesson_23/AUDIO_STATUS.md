# Lesson 23 — production notes (2026-11-29)

- Source: `python_scripts/raw_lessons/LESSON-23/LESSON 23 DO YOU EVER BUY BOOKS.docx.md`.
- Page: `frontend/content/docs/topic_6/lesson-23.md` (Topic 6: Shopping).
- Content: 20 vocabulary entries, 5 patterns / 6 examples, 3 practice prompts, 10 dialogue turns, 5 comprehension questions, 6 pronunciation examples, and shopping-habits application.
- 10 supplied Vietnamese recordings: Bo1–Bo5 and Na1_2–Na5_2. Converted to MP3, preserving per-character line numbers. The five Bo ALAC inputs each have an invalid 8-byte final packet (85 ms); FFmpeg decodes the preceding packets, yielding a clip 85 ms shorter than the container duration. All five Na inputs convert at matching duration. Listen to Bo's clips before approving.
- English jobs: 82, local Chatterbox CUDA; Bo's five Section 2 clips use the same Lesson 20 Bo reference as Lesson 22, and all other English clips use Kore.
- Vietnamese jobs: 29, regenerated with VieNeu v3 Turbo / Mai Anh (vieneu 3.8.4, .venv-vieneu), matching Teachers Day commit 0570679. All ten human recordings remain byte-identical. Group headings have separate English and Vietnamese audio. Human Think and Speak dialogue is not synthesized.
- English vocabulary clip someday.mp3 regenerated using the Kore voice and TTS input "Someday." (website text unchanged); listening review pending.
- Grammar notation remains visible verbatim; slash alternatives are spoken with "or". The pronunciation note's six examples require a human listening review to confirm rising/falling intonation.
- Expected lesson-specific assets: 121 MP3 files, two conversation JSON files, and jobs.json. Common heading audio is reused.
- The original Hugo frontend is the only target. No V2 changes.

## Regeneration from repository root

```bash
python3 python_scripts/oneoffs/lesson_23/build_lesson23.py --recordings
HF_HUB_OFFLINE=1 python_scripts/.venv/bin/python python_scripts/oneoffs/lesson_23/generate_audio.py english
HF_HUB_OFFLINE=1 python_scripts/.venv/bin/python python_scripts/oneoffs/lesson_23/generate_audio.py bo
python_scripts/.venv-vieneu/bin/python python_scripts/oneoffs/lesson_23/generate_vieneu.py --missing-only
python3 python_scripts/oneoffs/lesson_23/validate_lesson23.py
cd frontend && pnpm build
```

The English generator skips valid existing MP3s unless --force is given; use --only vocabs/eng/someday.mp3 --force to regenerate the single clip. The VieNeu generator replaces all selected clips only after successful validation; --missing-only retains existing valid clips. Human listening and accessibility checks remain separate from file validation.
