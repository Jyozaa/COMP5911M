#!/usr/bin/env python3
"""Verify the comment-only Q1.2 revision and rebuild its two-source ZIP.
Usage: python verify-test-comments.py /path/to/COMP5911_CourseWork_code_26.zip
All compilation and test outputs are temporary except the recorded log/summary.
"""
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

repo=Path(__file__).resolve().parents[2]
logs=Path(__file__).resolve().parent
baseline='928d6f9888effbb58c6e5912e1d84dc584ed313e'
tests={'RectangleTest.java':19,'SpriteTest.java':11}
starter=zipfile.ZipFile(sys.argv[1])
sha=lambda data: hashlib.sha256(data).hexdigest()

def comments_and_code(text):
    """Scan Java comments without treating quoted text as a comment."""
    out=[];comments=[];i=0
    while i<len(text):
        if text[i] in '\"\'':
            quote=text[i];out.append(text[i]);i+=1
            while i<len(text):
                c=text[i];out.append(c);i+=1
                if c=='\\' and i<len(text):out.append(text[i]);i+=1
                elif c==quote:break
        elif text.startswith('//',i) or text.startswith('/*',i):
            start=i;kind=text[i:i+2]
            if kind=='//':
                end=text.find('\n',i)
                if end<0:end=len(text)
            else:
                end=text.index('*/',i)+2
            comments.append((start,end,kind,text[start:end]))
            out.extend('\n' if c=='\n' else ' ' for c in text[start:end]);i=end
        else:out.append(text[i]);i+=1
    stripped=''.join(out)
    comment_lines=set()
    for start,end,kind,body in comments:
        comment_lines.update(range(text.count('\n',0,start),text.count('\n',0,end)+1))
    lines=stripped.splitlines(keepends=True)
    # Remove only comment-only lines, retaining every other character and blank line.
    code=''.join(line for n,line in enumerate(lines) if n not in comment_lines or line.strip())
    return comments,code

results={'baseline':baseline,'files':{},'protected_files':{},'production_matches_starter':True}
for name,count in tests.items():
    path=repo/'src'/name
    before=subprocess.check_output(['git','show',baseline+':src/'+name],cwd=repo)
    after=path.read_bytes()
    old_comments,old_code=comments_and_code(before.decode())
    comments,code=comments_and_code(after.decode())
    assert old_code==code,name+' changed non-comment characters or blank lines'
    assert len(comments)==count and all(c[2]=='//' for c in comments),name
    text=after.decode();lines=text.splitlines();test_lines=[i for i,line in enumerate(lines) if line=='    @Test']
    comment_lines=[text.count('\n',0,c[0]) for c in comments]
    assert len(test_lines)==count and comment_lines==[i-1 for i in test_lines],name
    for i,(start,end,kind,comment) in zip(comment_lines,comments):
        sentence=comment[2:].strip()
        assert lines[i].startswith('    // ') and sentence.endswith('.') and sentence.count('.')==1
        assert '\n' not in sentence and '—' not in sentence
        assert not re.search(r'coursework|Q1|Git|GitHub|Codex|history',sentence,re.I)
    results['files'][name]={'comments':count,'tests':count,'only_comments_changed':True,
                           'non_comment_text_byte_identical':True,'before_sha256':sha(before),
                           'after_sha256':sha(after),'code_sha256':sha(code.encode())}

for p in [p for p in (repo/'answers').glob('Q*.*') if p.is_file() and p.name!='Q1.2.zip']+[
        p for p in (repo/'src').glob('*.java') if p.name not in tests]:
    original=subprocess.check_output(['git','show',baseline+':'+str(p.relative_to(repo))],cwd=repo)
    assert p.read_bytes()==original,p
    results['protected_files'][str(p.relative_to(repo))]=sha(original)
for member in [n for n in starter.namelist() if n.startswith('src/') and n.endswith('.java')]:
    assert starter.read(member)==(repo/member).read_bytes(),member
jar='junit-platform-console-standalone-1.9.3.jar'
assert starter.read('src/'+jar)==(repo/'src'/jar).read_bytes()

submission=repo/'answers/Q1.2.zip'
with zipfile.ZipFile(submission,'w',zipfile.ZIP_DEFLATED) as archive:
    for name in tests:archive.write(repo/'src'/name,name)
with zipfile.ZipFile(submission) as archive:
    assert archive.namelist()==list(tests) and archive.testzip() is None and not archive.comment
    for name in tests:assert archive.read(name)==(repo/'src'/name).read_bytes()
results['zip']={'entries':list(tests),'sources_byte_identical':True,'integrity_ok':True,
                'sha256':sha(submission.read_bytes())}
expected={'RectangleTest.corner','RectangleTest.verticalEdge','RectangleTest.partialVerticalOverlap',
          'RectangleTest.negativeCoordinates','RectangleTest.smallIntersection',
          'SpriteTest.shiftedIntersection','SpriteTest.demonstrationOutput'}
with tempfile.TemporaryDirectory(prefix='cw1-comments-check-') as tmp:
    work=Path(tmp);starter.extractall(work);source=work/'src'
    shutil.rmtree(source/'target',ignore_errors=True)
    with zipfile.ZipFile(submission) as archive:archive.extractall(source)
    for p in (repo/'src').glob('*.java'):assert p.read_bytes()==(source/p.name).read_bytes()
    compile_args=['javac','-cp',jar,*sorted(p.name for p in source.glob('*.java')),'-d','target']
    compiled=subprocess.run(compile_args,cwd=source,capture_output=True,text=True)
    assert compiled.returncode==0,compiled.stderr
    run_args=['java','-Djava.awt.headless=true','-jar',jar,'--class-path','target',
              '--scan-class-path','--disable-ansi-colors','--reports-dir','reports']
    executed=subprocess.run(run_args,cwd=source,capture_output=True,text=True)
    output=executed.stdout+executed.stderr
    counts={k:int(re.search(r'(\d+) tests? '+k,output).group(1))
            for k in ['found','started','successful','failed','skipped','aborted']}
    failures={}
    for report in (source/'reports').glob('*.xml'):
        for case in ET.parse(report).iter('testcase'):
            failure=case.find('failure')
            if failure is not None:
                name=case.attrib['classname']+'.'+case.attrib['name'].removesuffix('()')
                failures[name]=failure.attrib.get('message','')
    assert counts=={'found':30,'started':30,'successful':23,'failed':7,'skipped':0,'aborted':0},counts
    assert executed.returncode==1 and set(failures)==expected,failures
    (logs/'comments-tests.txt').write_text('Build: clean starter plus final ZIP; sources byte-identical to working files\n'
        +'Compile: '+' '.join(compile_args)+'\nCompile exit: '+str(compiled.returncode)+'\n'
        +compiled.stdout+compiled.stderr+'Run: '+' '.join(run_args)+'\nTest exit: '+str(executed.returncode)+'\n'+output)
    results['execution']={'java':subprocess.check_output(['java','-version'],stderr=subprocess.STDOUT,text=True),
                          'compile_exit':compiled.returncode,'test_exit':executed.returncode,
                          **counts,'known_failures':failures,'unexpected_failures':[]}
redundant=repo/'answers/Q1.2'
if redundant.exists():
    assert redundant.is_dir() and not redundant.is_symlink()
    assert {p.name for p in redundant.iterdir()}<=set(tests)|{'.DS_Store'}
    shutil.rmtree(redundant)
metadata=repo/'answers/.DS_Store'
if metadata.exists():metadata.unlink()
assert not redundant.exists()
assert {p.name for p in (repo/'answers').iterdir()}=={'Q1.1.md','Q1.2.zip','Q2.md','Q3.1.pdf','Q3.2.pdf','Q3.3.md'}
results['redundant_directory_removed']=True
results['answers_directory_exactly_six_files']=True
(logs/'comments-summary.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
