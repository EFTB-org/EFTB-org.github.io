#!/usr/bin/env python3
"""Replace Vietnamese lesson clips with VieNeu v3 Turbo after validation."""
import json, subprocess, tempfile
from pathlib import Path
from vieneu import Vieneu
R=Path(__file__).resolve().parents[3]
dest=R/'frontend/static/audio/special_events/teacher_day_20_11'
jobs=[(text,name) for lang,text,name in json.loads((dest/'jobs.json').read_text()) if lang=='vi']
tts=Vieneu()
with tempfile.TemporaryDirectory(dir=dest) as tmpdir:
 tmp=Path(tmpdir)
 for i,(text,name) in enumerate(jobs,1):
  print(f'{i}/{len(jobs)} {name}',flush=True)
  wav=tmp/(name+'.wav'); mp3=tmp/name
  tts.save(tts.infer(text,voice='Mai Anh'),str(wav))
  subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(wav),'-codec:a','libmp3lame','-q:a','3',str(mp3)],check=True)
  result=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(mp3)],capture_output=True,text=True,check=True)
  if float(result.stdout.strip()) <= .2: raise RuntimeError(f'Invalid clip: {name}')
 # Only replace the existing set once all clips have been generated and checked.
 for _,name in jobs: (tmp/name).replace(dest/name)
print('Replaced',len(jobs),'Vietnamese clips with VieNeu v3 Turbo / Mai Anh')
