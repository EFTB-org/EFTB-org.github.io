# Lesson 24 — production notes (2026-12-13)

- Source: `python_scripts/raw_lessons/LESSON-24/LESSON 24.docx.md` and the accompanying ZIP.
- Page: `frontend/content/docs/topic_6/lesson-24.md` (Topic 6: Shopping).
- Content: 20 vocabulary entries, 3 patterns / 7 examples, 2 practice exchanges, 13 dialogue turns, 5 comprehension questions, listening and speaking instructions, and phone-features pair work.
- Human Vietnamese recordings: Bo1–Bo7 and Na1–Na6, matched by speaker and line number (including the spaced source filenames Bo 1 and Bo 2). Seven Bo ALAC recordings report an invalid frame; each converted MP3 is approximately 85 ms shorter than the source. Na1–Na5 match the container durations; Na6 decodes without errors but is approximately 96 ms shorter. Review the ends of these clips by ear.
- English jobs: 76, using the Lesson 23 Chatterbox workflow (Kore reference for narration and Na; Lesson 20 Bo reference for Bo's 7 English conversation clips).
- Vietnamese jobs: 29, using VieNeu / Mai Anh in the existing .venv-vieneu, matching Lesson 23. Human dialogue is not synthesized.
- Slash notation stays in the displayed text; TTS input uses "or" and spells out "plus".
- Expected assets: 118 lesson-specific MP3 files, 2 conversation JSON files, and jobs.json. Common headers are reused. Only the original Hugo frontend is targeted.

## Regeneration from repository root

```bash
python3 python_scripts/oneoffs/lesson_24/build_lesson24.py --recordings
HF_HUB_OFFLINE=1 python_scripts/.venv/bin/python python_scripts/oneoffs/lesson_24/generate_audio.py english
HF_HUB_OFFLINE=1 python_scripts/.venv/bin/python python_scripts/oneoffs/lesson_24/generate_audio.py bo
python_scripts/.venv-vieneu/bin/python python_scripts/oneoffs/lesson_24/generate_vieneu.py --missing-only
python3 python_scripts/oneoffs/lesson_24/validate_lesson24.py
cd frontend && pnpm build
```

English generation skips valid existing MP3s unless --force is supplied. Use --only with the relative audio path to regenerate individual clips. Vietnamese generation supports --missing-only and --only. File validation does not replace human listening or screen-reader testing.

## Validation results

- All 130 referenced files exist; all 118 lesson MP3s passed duration and full decoding checks.
- Dialogue alignment passed; the Hugo production build succeeded (82 pages).
- The rendered lesson has no unavailable audio-text controls. Human listening and assistive-technology testing remain pending.

## Audio corrections (2026-12-13)

- Regenerated English vocabulary: slow, thin, camera; and Na6 (Sure, Bo!), using the existing Chatterbox Kore reference.
- Revalidation passed: 130 references, 118 MP3s, zero missing or invalid files, and correct dialogue alignment. Manual listening remains pending.
