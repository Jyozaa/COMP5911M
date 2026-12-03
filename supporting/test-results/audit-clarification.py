#!/usr/bin/env python3
"""HISTORICAL diagram assertions from the lecturer-clarification layout.
Use audit-sequence-layout.py for the current Q3.2 message count and geometry.
Original source/ZIP evidence in the associated execution logs remains valid.

Check links, original-source extracts and that earlier submission state.
Usage: python audit-clarification.py Archive.zip /path/to/starter.zip
Requires PyMuPDF and python-pptx, as used by the evidence extractor.
"""
from pathlib import Path
import hashlib
import io
import json
import re
import subprocess
import sys
import zipfile

import pymupdf
from pptx import Presentation

repo=Path(__file__).resolve().parents[2]
evidence=repo/'supporting/lecture-evidence'
lectures=zipfile.ZipFile(sys.argv[1]); starter=zipfile.ZipFile(sys.argv[2])
manifest=json.loads((evidence/'manifest.json').read_text())
checked_lines=0
for filename,record in manifest['files'].items():
    data=(evidence/filename).read_bytes()
    assert hashlib.sha256(data).hexdigest()==record['sha256'],filename
    path=record['source'].split(' → ')
    if path[0]=='Archive.zip':
        source=lectures.read(path[1])
        if len(path)==3:
            original=zipfile.ZipFile(io.BytesIO(source)).read(path[2]).decode().splitlines()
        elif path[1].endswith('.pdf'):
            page=int(re.search(r'PDF page (\d+)',record['location']).group(1))
            original=pymupdf.open(stream=source,filetype='pdf')[page-1].get_text('text',sort=False).splitlines()
        else:
            slide=Presentation(io.BytesIO(source)).slides[4]
            original=[f'text box shape_id={sh.shape_id}, text line {i}: {line}'
                      for sh in slide.shapes if sh.has_text_frame
                      for i,line in enumerate(sh.text.splitlines(),1)]
    else:
        original=starter.read(path[1]).decode().splitlines()
    actual={int(n):line for n,line in re.findall(r'^(\d{3}): (.*)$',data.decode(),re.M)}
    expected={i:original[i-1] for a,b in record['ranges'] for i in range(a,b+1)}
    assert actual==expected,filename
    checked_lines+=len(actual)

links=0
deferred_links=[]
range_checks=0
for md in (repo/'supporting').rglob('*.md'):
    for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',md.read_text()):
        if target.startswith(('http:','https:','#')):
            continue
        target=target.split('#')[0]
        linked=(md.parent/target).resolve()
        if linked == repo/'supporting/test-results/clarification-artifacts.json':
            deferred_links.append(linked)
        else:
            assert linked.is_file(),(md,target)
        links+=1
    for match in re.finditer(r'\[[^\]]*\]\(([^)]+\.txt)\)\s+(\d+)(?:[–-](\d+))?',md.read_text()):
        path=md.parent/match[1]
        indexes={int(n) for n in re.findall(r'^(\d{3}):',path.read_text(),re.M)}
        if indexes:
            a=int(match[2]); b=int(match[3] or a)
            assert set(range(a,b+1))<=indexes,(md,path,a,b)
            range_checks+=1

guide=(repo/'supporting/diagram-reading-guide.md').read_text()
start=guide.index('| Diagram | Element or notation |')
end=guide.index('### Additional teaching-code',start)
rows=[r for r in guide[start:end].splitlines() if r.startswith('|')][2:]
allowed={'Directly taught in lecture','Demonstrated in lecture example','Demonstrated in worksheet',
         'Demonstrated in worked solution','Supported by lecture code','Coursework-specific application',
         'Supplementary reference only'}
for row in rows:
    cols=[c.strip() for c in row.split('|')[1:-1]]
    assert len(cols)==9,(len(cols),row)
    assert cols[-1] in allowed,cols[-1]

expected={'Q1.1.md','Q1.2.zip','Q2.md','Q3.1.pdf','Q3.2.pdf','Q3.3.md'}
assert {p.name for p in (repo/'answers').iterdir()}==expected
words={}
for name,limit in [('Q1.1',250),('Q2',350),('Q3.3',100)]:
    content=(repo/'answers'/f'{name}.md').read_text()
    words[name]=len(content.split())
    assert words[name]<=limit and '—' not in content
    # Technical tuples are removed before manually reviewing prose for forbidden list patterns.
    prose=re.sub(r'`[^`]*`','',content)
    assert not re.search(r'\b(?:GitHub|Git|Codex|commit|baseline|review pass|revision)\b',prose,re.I)

pdfs={}
for name in ['Q3.1','Q3.2']:
    d=pymupdf.open(repo/'answers'/f'{name}.pdf')
    assert len(d)==1
    page=d[0]
    text=page.get_text()
    assert '—' not in text
    assert not re.search(r'Git|Codex|commit|defect retained|review correction',text+str(d.metadata),re.I)
    spans=[s for b in page.get_text('dict')['blocks'] if b['type']==0 for l in b['lines'] for s in l['spans']]
    assert all(page.rect.contains(pymupdf.Rect(s['bbox'])) for s in spans)
    pdfs[name]={'pages':1,'size_points':list(page.rect)[2:],'font_sizes':sorted({round(s['size'],1) for s in spans}),
                'metadata':d.metadata,'sha256':hashlib.sha256((repo/'answers'/f'{name}.pdf').read_bytes()).hexdigest()}

with zipfile.ZipFile(repo/'answers/Q1.2.zip') as z:
    assert z.testzip() is None and not z.comment
    assert set(z.namelist())=={'RectangleTest.java','SpriteTest.java'}
    for name in z.namelist():
        assert z.read(name)==(repo/'src'/name).read_bytes()
        assert not re.search(r'GitHub|Codex|commit hash|review pass|baseline',z.read(name).decode(),re.I)
for member in [n for n in starter.namelist() if n.startswith('src/') and n.endswith('.java')]:
    original=starter.read(member)
    preserved=subprocess.check_output(['git','show','1ca044d:'+member],cwd=repo)
    assert original==preserved,member
    assert original==(repo/member).read_bytes(),member
jar='src/junit-platform-console-standalone-1.9.3.jar'
assert starter.read(jar)==(repo/jar).read_bytes()

# Preserve the reviewed tests, class diagram and readiness answer exactly.
protected = ['src/RectangleTest.java','src/SpriteTest.java','answers/Q3.1.pdf',
             'supporting/diagrams/Q3.1.puml','answers/Q3.3.md']
for name in protected:
    assert (repo/name).read_bytes() == subprocess.check_output(
        ['git','show','259e8cd5de0583524c217079022867a2853cb791:'+name],cwd=repo), name
sequence = (repo/'supporting/diagrams/Q3.2.puml').read_text()
assert re.findall(r'^opt (.*)$',sequence,re.M) == [
    'bird.topLeftY < 0','bird.topLeftY > props.frameHeight - props.birdHeight','gameOver']
assert re.findall(r'^    opt (.*)$',sequence,re.M) == [
    'intersects(pipe) returned true','!pipe.passed && (bird.topLeftX > pipe.topLeftX + pipe.width)']
arrows = re.findall(r'^\s*(\w+) (->|-->) (\w+)(?:: (.*))?$',sequence,re.M)
assert len(arrows)==17 and sum(a[1]=='->' for a in arrows)==10
assert [(a[0],a[2],a[3]) for a in arrows if a[1]=='->'] == [
    ('timer','game','actionPerformed(e)'),('game','game','move()'),
    ('game','game','moveBird()'),('game','bird','shift(0, birdVelocityY)'),
    ('game','game','movePipes()'),('game','pipe','shift(pipeVelocityX, 0)'),
    ('game','bird','intersects(pipe)'),('game','game','repaint()'),
    ('game','placement','stop()'),('game','timer','stop()')]
assert sequence.count('loop for (Pipe pipe : pipes)')==1
assert sum((repo/'src'/n).read_text().count('@Test') for n in ['RectangleTest.java','SpriteTest.java'])==30
assert not any('@Ignore' in (repo/'src'/n).read_text() for n in ['RectangleTest.java','SpriteTest.java'])
summary={'numbered_extracts':len(manifest['files']),'original_lines_checked':checked_lines,
         'supporting_links_checked':links,'linked_initial_ranges_checked':range_checks,
         'guide_reference_table_rows':len(rows),'word_counts':words,'pdfs':pdfs,
         'six_submission_files_only':True,'production_sources_byte_identical_to_starter':True,
         'starter_matches_preserved_original':True,'jar_matches_starter':True,
         'zip_sources_byte_identical':True,'protected_files_unchanged':protected,
         'sequence_calls':10,'sequence_replies':7,'sequence_options':5,'all_30_tests_preserved':True}
(repo/'supporting/test-results/clarification-artifacts.json').write_text(json.dumps(summary,indent=2)+'\n')
assert all(p.is_file() for p in deferred_links)
print(json.dumps({k:v for k,v in summary.items() if k!='pdfs'},indent=2))
