#!/usr/bin/env python3
import json, subprocess, tempfile, sys
from pathlib import Path
R=Path(__file__).resolve().parents[3]; dest=R/'frontend/static/audio/special_events/teacher_day_20_11'
jobs=json.loads((dest/'jobs.json').read_text()); lang=sys.argv[1]
def valid(p):
 if not p.exists() or p.stat().st_size<1000:return False
 r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)],capture_output=True,text=True)
 try:return r.returncode==0 and float(r.stdout.strip())>0.2
 except ValueError:return False
pending=[(t,n) for l,t,n in jobs if l==lang and not valid(dest/n)]
if lang=='en' and pending:
 import torch, torchaudio
 from chatterbox.tts import ChatterboxTTS
 device='cuda' if torch.cuda.is_available() else 'cpu'; print('Chatterbox:',device,flush=True)
 model=ChatterboxTTS.from_pretrained(device=device); model.prepare_conditionals(str(R/'python_scripts/kore_audio_prompt.wav'))
for i,(text,name) in enumerate(pending,1):
 print(lang,i,'/',len(pending),name,flush=True)
 with tempfile.TemporaryDirectory(dir=dest) as td:
  tmp=Path(td); mp3=tmp/'out.mp3'
  if lang=='vi':
   from gtts import gTTS
   gTTS(text,lang='vi').save(str(mp3))
  else:
   wav=tmp/'out.wav'; parts=[]; acc=''
   for word in text.split():
    if len(acc)+len(word)>108 and acc: parts.append(acc); acc=''
    acc=(acc+' '+word).strip()
   if acc:parts.append(acc)
   waves=[]
   for part in parts:
    if waves:waves.append(torch.zeros(1,int(model.sr*.14)))
    waves.append(model.generate(part).cpu())
    if device=='cuda':torch.cuda.empty_cache()
   torchaudio.save(str(wav),torch.cat(waves,dim=1),model.sr)
   subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(wav),'-codec:a','libmp3lame','-q:a','3',str(mp3)],check=True)
  if not valid(mp3):raise RuntimeError(name)
  mp3.replace(dest/name)
