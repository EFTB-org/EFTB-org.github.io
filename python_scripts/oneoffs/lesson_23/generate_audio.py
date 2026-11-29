#!/usr/bin/env python3
"""Generate missing Lesson 23 speech using Chatterbox (English) and VieNeu (Vietnamese).
Bo conversation uses Lesson 20 Bo reference; other English uses Kore lesson reference.
"""
import json
import subprocess
import tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
DEST=ROOT/"frontend/static/audio/lesson-23"
DATA=json.loads((DEST/"jobs.json").read_text())
def valid(p):
    if not p.exists() or p.stat().st_size<1000:return False
    check=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)],capture_output=True,text=True)
    try:return check.returncode==0 and float(check.stdout.strip())>0.25
    except ValueError:return False

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["english", "bo", "vietnamese"], nargs="?", default="english")
    parser.add_argument("--only", help="Generate only this relative MP3 path")
    parser.add_argument("--force", action="store_true", help="Replace existing selected clips after validation")
    args = parser.parse_args()
    stage = args.stage
    if stage == "vietnamese":
        command = [str(ROOT/"python_scripts/.venv-vieneu/bin/python"), str(Path(__file__).with_name("generate_vieneu.py"))]
        if not args.force: command.append("--missing-only")
        if args.only: command.extend(["--only", args.only])
        subprocess.run(command, check=True)
        return
    import torch,torchaudio
    from chatterbox.tts import ChatterboxTTS
    jobs=DATA["english"]
    if stage=="bo":jobs=[j for j in jobs if j[1].startswith("conversation/Bo")]
    elif stage=="english":jobs=[j for j in jobs if not j[1].startswith("conversation/Bo")]
    else:raise ValueError(stage)
    if args.only:
        jobs=[j for j in jobs if j[1]==args.only]
        if not jobs: parser.error("Unknown audio path for this stage")
    if not any(args.force or not valid(DEST/r) for t,r in jobs):return
    device="cuda" if torch.cuda.is_available() else "cpu"
    print("Loading Chatterbox on",device,flush=True)
    model=ChatterboxTTS.from_pretrained(device=device)
    if stage=="bo":
        source=ROOT/"frontend/static/audio/lesson-20/conversation"
        with tempfile.TemporaryDirectory() as tmp:
            reference=Path(tmp)/"bo.wav"
            cmd=["ffmpeg","-loglevel","error","-y"]
            for i in (2,3,5):cmd+=["-i",str(source/f"bo{i}.mp3")]
            cmd+=["-filter_complex","[0:a][1:a][2:a]concat=n=3:v=0:a=1[out]","-map","[out]","-ac","1","-ar","24000",str(reference)]
            subprocess.run(cmd,check=True)
            model.prepare_conditionals(str(reference))
    else:
        model.prepare_conditionals(str(ROOT/"python_scripts/kore_audio_prompt.wav"))
    for n,(text,rel) in enumerate(jobs,1):
        dest=DEST/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        if not args.force and valid(dest):continue
        print(f"{stage} {n}/{len(jobs)}: {rel}",flush=True)
        with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
            wav=Path(tmp)/"clip.wav";mp3=Path(tmp)/"clip.mp3"
            parts=[];acc=""
            for word in text.split():
                if len(acc)+len(word)>108 and acc:parts.append(acc);acc=""
                acc=(acc+" "+word).strip()
            if acc:parts.append(acc)
            waves=[]
            for part in parts:
                waves.append(model.generate(part).cpu())
                if device=="cuda":torch.cuda.empty_cache()
            merged=[]
            for w in waves:
                if merged:merged.append(torch.zeros(w.shape[0],int(model.sr*0.14)))
                merged.append(w)
            torchaudio.save(str(wav),torch.cat(merged,dim=1),model.sr)
            subprocess.run(["ffmpeg","-loglevel","error","-y","-i",str(wav),"-codec:a","libmp3lame","-q:a","3",str(mp3)],check=True)
            if not valid(mp3):raise RuntimeError(rel)
            mp3.replace(dest)
if __name__=="__main__":main()
