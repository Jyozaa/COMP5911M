#!/usr/bin/env python3
"""Read-only checks for the Q3.2 layout refinement; never rebuilds Java or ZIP.
Run with the existing PyMuPDF environment: python audit-sequence-layout.py
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import re
import subprocess
import xml.etree.ElementTree as ET

import pymupdf

repo=Path(__file__).resolve().parents[2]
baseline='99e40b61c50191f78572e72e2d449f0145582212'
protected=[p for p in (repo/'answers').iterdir() if p.name!='Q3.2.pdf']+list((repo/'src').rglob('*.java'))
for p in protected:
    assert p.read_bytes()==subprocess.check_output(['git','show',baseline+':'+str(p.relative_to(repo))],cwd=repo),p
for p in (repo/'supporting/lecture-evidence').glob('*.txt'):
    assert p.read_bytes()==subprocess.check_output(['git','show',baseline+':'+str(p.relative_to(repo))],cwd=repo),p
spec=importlib.util.spec_from_file_location('sequence_layout',repo/'supporting/diagrams/sequence_layout.py')
layout=importlib.util.module_from_spec(spec);spec.loader.exec_module(layout)
assert [p[0] for p in layout.PARTICIPANTS]==['timer','game','bird','pipe','placement']
assert len(layout.MESSAGES)==11 and sum(m[-1] for m in layout.MESSAGES)==1
assert [m[3] for m in layout.MESSAGES]==[
    'actionPerformed(e)','move()','moveBird()','shift(0, birdVelocityY)',
    'movePipes()','shift(pipeVelocityX, 0)','intersects(pipe)',
    'xOverlap && yOverlap','repaint()','stop()','stop()']
assert [(m[1],m[2]) for m in layout.MESSAGES]==[
    ('timer','game'),('game','game'),('game','game'),('game','bird'),
    ('game','game'),('game','pipe'),('game','bird'),('bird','game'),
    ('game','game'),('game','placement'),('game','timer')]
assert len(layout.FRAMES)==6 and sum(f[1]=='opt' for f in layout.FRAMES)==5
frames={f[0]:f for f in layout.FRAMES}
scopes={}
for name,op,(x,y,w,h),guard in layout.FRAMES:
    scopes[name]=[p[0] for p in layout.PARTICIPANTS if x<p[2]<x+w]
assert scopes['upper']==scopes['lower']==scopes['collision']==['game']
assert scopes['pipes']==scopes['scoring']==['game','bird','pipe']
assert scopes['shutdown']==['timer','game','bird','pipe','placement']
assert [re.sub(r'\s+',' ',' '.join(f[-1]).removeprefix('[').removesuffix(']').strip()) for f in layout.FRAMES]==[
    'bird.topLeftY < 0','bird.topLeftY > props.frameHeight - props.birdHeight',
    'for (Pipe pipe : pipes)','intersects(pipe) returned true',
    '!pipe.passed && (bird.topLeftX > pipe.topLeftX + pipe.width)','gameOver']

def intersects(a,b):
    ax,ay,aw,ah=a; bx,by,bw,bh=b
    return min(ax+aw,bx+bw)>max(ax,bx) and min(ay+ah,by+bh)>max(ay,by)
for name,bounds,lines in layout.NOTES:
    for execution,bar in layout.EXECUTIONS.items():
        assert not intersects(bounds,bar),(name,execution)
# Arrow endpoints lie on the appropriate active execution edge or timer lifeline.
for name,sender,receiver,label,(x1,y1,x2,y2),pos,reply in layout.MESSAGES:
    if sender=='game':
        active=[b for k,b in layout.EXECUTIONS.items() if k in ['callback','move','moveBird','movePipes'] and b[1]<=y1<b[1]+b[3]]
        bar=max(active,key=lambda b:b[0])
        assert x1==(bar[0] if x2<bar[0] else bar[0]+bar[2]),name
    if receiver=='game':
        active=[b for k,b in layout.EXECUTIONS.items() if k in ['callback','move','moveBird','movePipes'] and b[1]<=y2<b[1]+b[3]]
        bar=max(active,key=lambda b:b[0])
        assert x2==(bar[0] if sender!='game' and x1<bar[0] else bar[0]+bar[2]),name
    elif receiver in ['bird','pipe']:
        bar=layout.EXECUTIONS[{'birdShift':'birdShift','pipeShift':'pipeShift','intersects':'intersection'}[name]]
        assert x2==bar[0] and y2==bar[1],name
    elif receiver in ['timer','placement']:
        assert x2==next(p[2] for p in layout.PARTICIPANTS if p[0]==receiver),name
end=lambda key: layout.EXECUTIONS[key][1]+layout.EXECUTIONS[key][3]
assert end('birdShift')<frames['upper'][2][1]
assert end('pipeShift')<layout.EXECUTIONS['intersection'][1]
assert end('moveBird')<layout.EXECUTIONS['movePipes'][1]<end('movePipes')<end('move')<1140
assert end('callback')>frames['shutdown'][2][1]+frames['shutdown'][2][3]
assert next(n[1][1]+n[1][3] for n in layout.NOTES if n[0]=='gravity')<end('moveBird')
semantic=(repo/'supporting/diagrams/Q3.2.puml').read_text()
arrows=re.findall(r'^\s*(\w+) (->|-->) (\w+)(?:: (.*))?$',semantic,re.M)
assert len(arrows)==11 and sum(a[1]=='-->' for a in arrows)==1
assert semantic.count('\nopt ')+semantic.count('\n    opt ')==5

pdf=repo/'answers/Q3.2.pdf';document=pymupdf.open(pdf);assert len(document)==1
page=document[0];spans=[s for b in page.get_text('dict')['blocks'] if b['type']==0 for line in b['lines'] for s in line['spans']]
assert all(page.rect.contains(pymupdf.Rect(s['bbox'])) for s in spans)
# The vector is fitted in a 24-point page inset, retaining its aspect ratio.
k=min((page.rect.width-48)/layout.WIDTH,(page.rect.height-48)/layout.HEIGHT)
dx=(page.rect.width-k*layout.WIDTH)/2;dy=(page.rect.height-k*layout.HEIGHT)/2
for span in spans:
    box=pymupdf.Rect(span['bbox'])
    for name,label,x,width in layout.PARTICIPANTS:
        line_x=dx+k*x
        if box.y1>dy+k*92 and box.y0<dy+k*1335:
            assert not box.x0<line_x<box.x1,('Text crosses lifeline',span['text'],name)
for i,span in enumerate(spans):
    a=pymupdf.Rect(span['bbox'])
    for other in spans[i+1:]:
        b=pymupdf.Rect(other['bbox']);overlap=a&b
        assert overlap.is_empty or overlap.width<.2 or overlap.height<.2,('Overlapping text',span['text'],other['text'])
assert min(s['size'] for s in spans)>15
assert not re.search(r'\b(Git|GitHub|Codex|commit|baseline|review|history)\b',page.get_text()+str(document.metadata),re.I)

links=0;ranges=0
report=repo/'supporting/test-results/sequence-layout-artifacts.json'
for md in (repo/'supporting').rglob('*.md'):
    for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',md.read_text()):
        if target.startswith(('http:','https:','#')):continue
        linked=(md.parent/target.split('#')[0]).resolve()
        assert linked.is_file() or linked==report,(md,target)
        links+=1
    for match in re.finditer(r'\[[^\]]*\]\(([^)]+\.txt)\)\s+(\d+)(?:[–-](\d+))?',md.read_text()):
        indexes={int(n) for n in re.findall(r'^(\d{3}):',(md.parent/match[1]).read_text(),re.M)}
        if indexes:
            assert set(range(int(match[2]),int(match[3] or match[2])+1))<=indexes,(md,match[0])
            ranges+=1
guide=(repo/'supporting/diagram-reading-guide.md').read_text()
a=guide.index('| Diagram | Element or notation |');b=guide.index('### Additional teaching-code',a)
rows=[r for r in guide[a:b].splitlines() if r.startswith('|')][2:]
allowed={'Directly taught in lecture','Demonstrated in lecture example','Demonstrated in worksheet',
         'Demonstrated in worked solution','Supported by lecture code','Coursework-specific application',
         'Supplementary reference only'}
for row in rows:
    columns=[c.strip() for c in row.split('|')[1:-1]]
    assert len(columns)==9 and columns[-1] in allowed,row
assert 'Follow all 11 arrows' in guide
assert {p.name for p in (repo/'answers').iterdir()}=={'Q1.1.md','Q1.2.zip','Q2.md','Q3.1.pdf','Q3.2.pdf','Q3.3.md'}
result={'baseline':baseline,'protected_files_byte_identical':[str(p.relative_to(repo)) for p in protected],
        'participant_order':[p[1] for p in layout.PARTICIPANTS], 'calls':10,'explicit_replies':1,
        'implicit_void_completions':6,'conditional_frames':5,'loops':1,'frame_scopes':scopes,
        'annotation_execution_overlaps':0,'text_lifeline_crossings':0,'text_overlaps':0,
        'page_points':[page.rect.width,page.rect.height], 'font_sizes':sorted({round(s['size'],2) for s in spans}),
        'supporting_links_checked':links,'linked_ranges_checked':ranges,'guide_reference_rows':len(rows),
        'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
        'java_tests':'Not rerun: all Java sources and Q1.2 ZIP are byte-identical to the verified baseline.'}
report.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
