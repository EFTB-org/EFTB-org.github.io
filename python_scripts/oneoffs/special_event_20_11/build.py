#!/usr/bin/env python3
import re, html, json
from pathlib import Path
R=Path(__file__).resolve().parents[3]
src=(R/'python_scripts/raw_lessons/special-event-20-11/SPECIAL EVENT 20_11.docx.md').read_text()
out=R/'frontend/static/audio/special_events/teacher_day_20_11'; out.mkdir(parents=True,exist_ok=True)
page=R/'frontend/content/docs/special_events/teacher_day_20_11.md'
jobs=[]
def clean(s): return re.sub(r'\\([.!+\-])',r'\1',s).replace('**','').strip()
def audio(s,lang):
 s=clean(s); n=len(jobs)+1; name=f'{n:03d}.mp3'; jobs.append([lang,s,name]); return '{{< audio-text text="'+html.escape(s,quote=True)+'" src="audio/special_events/teacher_day_20_11/'+name+'" >}}'
def heading(s,level=2):
 s=clean(s); n=len(jobs)+1; name=f'{n:03d}.mp3'; jobs.append(['en',s,name]); anchor = re.match(r'Part ([1-4])', s); ident = (' id="part-'+anchor.group(1)+'"') if anchor else ''; return '\n{{< header-audio text="'+html.escape(s,quote=True)+'" src="audio/special_events/teacher_day_20_11/'+name+'" level="'+str(level)+'"'+ident+' >}}\n'
def table(rows):
 return '<table>\n'+''.join('<tr>'+''.join('<'+('th scope="col"' if i==0 else 'td')+'>'+x+'</'+('th' if i==0 else 'td')+'>' for x in row)+'</tr>\n' for i,row in enumerate(rows))+'</table>\n'
lines=src.splitlines(); tables=[]; cur=[]
for l in lines+['']:
 if l.startswith('|'):
  cells=[clean(x) for x in l.strip().strip('|').split('|')]
  if not all(re.fullmatch(r'[-: ]+',x) for x in cells):cur.append(cells)
 elif cur: tables.append(cur);cur=[]
p=['---\ntitle: "Special Event 20/11: A Day as a Teacher"\ndescription: "A role-play activity for Vietnamese Teachers’ Day."\nlead: "English for The Blind - Special Event"\ndraft: false\nslug: "teacher-day-20-11"\nweight: 605\nhide_title: true\n---\n',heading('Special Event 20/11: A Day as a Teacher',1), '<table>\n<tr><td><strong>SỐ LƯỢNG HỌC SINH</strong><br>8 bạn</td><td><strong>THỜI LƯỢNG</strong><br>40–45 phút</td></tr>\n<tr><td><strong>HÌNH THỨC</strong><br>Role-play &amp; Interaction</td><td><strong>NGÔN NGỮ</strong><br>Tiếng Việt + English</td></tr>\n<tr><td colspan="2">',heading('Learning objectives',2)]
objectives='Trải nghiệm vai trò và trách nhiệm của người giáo viên. Rèn luyện kỹ năng giao tiếp, lắng nghe và xử lý tình huống. Thực hành một số câu tiếng Anh đơn giản trong lớp học. Hiểu và trân trọng hơn những người thầy, người cô.'
p.append(audio(objectives,'vi')+'</td></tr>\n</table>'); p.append('\n\n**Di chuyển trong bài:** [Part 1](#part-1) · [Part 2](#part-2) · [Part 3](#part-3) · [Part 4](#part-4)\n\nChọn nội dung có âm thanh để nghe hoặc tạm dừng. Dùng phím Tab để di chuyển, Enter hoặc Space để phát.'); p.append(heading('Part 1 - Warm-up – If I Were a Teacher')); p.append(heading("Part 2. Teacher's Toolkit")); p.append(heading("TEACHER'S TOOLKIT – Useful Classroom Expressions",3))
rows=[]
previous=None
for row in tables[1]:
 if len(rows)>0 and not row[0]: row[0]=group
 elif len(rows)>0: group=row[0]
 rows.append([audio(x,'vi' if i==2 or (len(rows)==0 and i==0) else 'en') if x and (i!=0 or len(rows)==0 or row[0]!=previous) else html.escape(x) for i,x in enumerate(row)])
 if len(rows)>1: previous=row[0]
# Match the Word table's vertically merged category cells.
toolkit='<table>\n<thead><tr>'+''.join('<th scope="col">'+x+'</th>' for x in rows[0])+'</tr></thead>\n'
i=1
while i < len(rows):
 end=i+1
 while end < len(rows) and tables[1][end][0] == tables[1][i][0]: end+=1
 toolkit+='<tbody>\n'
 for j in range(i,end):
  toolkit+='<tr>'
  if j==i: toolkit+='<th scope="rowgroup" rowspan="'+str(end-i)+'">'+rows[j][0]+'</th>'
  toolkit+=''.join('<td>'+x+'</td>' for x in rows[j][1:])+'</tr>\n'
 toolkit+='</tbody>\n'; i=end
toolkit+='</table>\n'
p.append(toolkit); p.append(heading('Part 3. Teaching Is Fun – The Unexpected Classroom')); p.append('**'+audio('Objective','en')+':** '+audio('Trải nghiệm vai trò giáo viên, rèn luyện kỹ năng giao tiếp, lắng nghe và xử lý tình huống trong lớp học.','vi')); p.append(heading('1. How to Play',3))
rows=[]
for row in tables[2]: rows.append([audio(row[0],'en'),html.escape(row[1])])
p.append('<table>\n'+''.join('<tr><td>'+a+'</td><td>'+b+'</td></tr>\n' for a,b in rows)+'</table>'); p.append(heading('2. Classroom Challenges',3))
rows=[]
for i,row in enumerate(tables[3]):
 rows.append([audio(x,'vi') if i==0 else (audio(x,'en') if j==1 else html.escape(x)) for j,x in enumerate(row)])
p.append(table(rows)); p.append(heading('Part 4. Reflection & Appreciation')); p.append(heading('1. Reflection',3))
for t in ['Khi trở thành giáo viên, em cảm thấy như thế nào?','Theo em, điều gì là khó khăn nhất khi làm giáo viên?','Em học được điều gì từ hoạt động ngày hôm nay?']:p.append('\n- '+audio(t,'vi'))
p.append(heading('2. Appreciation',3)); p.append(audio('Nhân ngày Nhà giáo Việt Nam 20/11, hãy dành một lời cảm ơn hoặc lời chúc đến những người thầy, người cô đã luôn đồng hành và giúp đỡ chúng ta.','vi')); p.append('\n\n**'+audio('Gợi ý:','vi')+'**')
for t in ['Thank you for teaching me!','Thank you for always helping me!','I wish you good health and happiness!','I wish you all the best!']:p.append('\n- '+audio(t,'en'))
for job in jobs:
 if job[1] == "TEACHER'S TOOLKIT – Useful Classroom Expressions": job[1] = "Teacher's toolkit. Useful classroom expressions."
 if job[1] == 'STT': job[1] = 'Số thứ tự'
 if job[1].startswith('Nhân ngày Nhà giáo Việt Nam 20/11,'): job[1] = job[1].replace('20/11', 'hai mươi tháng mười một')
page.write_text('\n'.join(p)+'\n'); (out/'jobs.json').write_text(json.dumps(jobs,ensure_ascii=False,indent=2)+'\n'); print('Jobs:',len(jobs), 'English:',sum(j[0]=='en' for j in jobs))
