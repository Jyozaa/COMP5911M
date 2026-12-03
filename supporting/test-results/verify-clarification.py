#!/usr/bin/env python3
"""Verify the testing-only submission and its expected original-code failures.
Usage: python verify-clarification.py /path/to/COMP5911_CourseWork_code_26.zip
Uses the starter JAR; builds and optional corrected sources are temporary.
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

repo = Path(__file__).resolve().parents[2]
logs = Path(__file__).resolve().parent
starter = Path(sys.argv[1]).resolve()
added = ['RectangleTest.java', 'SpriteTest.java']
expected = {'RectangleTest.corner', 'RectangleTest.verticalEdge',
            'RectangleTest.partialVerticalOverlap', 'RectangleTest.negativeCoordinates',
            'RectangleTest.smallIntersection', 'SpriteTest.shiftedIntersection',
            'SpriteTest.demonstrationOutput'}
original = zipfile.ZipFile(starter)
for member in [n for n in original.namelist() if n.startswith('src/') and n.endswith('.java')]:
    assert original.read(member) == (repo/member).read_bytes(), member
for name in added:
    assert (repo/'src'/name).read_bytes() == subprocess.check_output(
        ['git','show','259e8cd5de0583524c217079022867a2853cb791:src/'+name],cwd=repo)
submission = repo/'answers/Q1.2.zip'
with zipfile.ZipFile(submission,'w',zipfile.ZIP_DEFLATED) as z:
    for name in added:
        z.write(repo/'src'/name,name)
with zipfile.ZipFile(submission) as z:
    assert z.testzip() is None and z.namelist() == added
    for name in added:
        assert z.read(name) == (repo/'src'/name).read_bytes()
results = {'java': subprocess.check_output(['java','-version'],stderr=subprocess.STDOUT,text=True),
           'production_sources_byte_identical_to_starter': True,
           'tests_byte_identical_to_baseline': True,
           'zip_entries': added, 'zip_sources_byte_identical': True,
           'zip_sha256': hashlib.sha256(submission.read_bytes()).hexdigest(),
           'expected_failure_names': sorted(expected), 'builds': {}}
with tempfile.TemporaryDirectory(prefix='cw1-clarification-check-') as tmp:
    for mode in ['original','working','zip','temporary-corrected']:
        work = Path(tmp)/mode
        original.extractall(work)
        source = work/'src'
        shutil.rmtree(source/'target',ignore_errors=True)
        if mode == 'zip':
            with zipfile.ZipFile(submission) as z:
                z.extractall(source)
        else:
            for name in added:
                shutil.copyfile(repo/'src'/name,source/name)
        if mode == 'working':
            for item in (repo/'src').glob('*.java'):
                shutil.copyfile(item,source/item.name)
        if mode == 'temporary-corrected':
            for name in ['Rectangle.java','Sprite.java']:
                (source/name).write_bytes(subprocess.check_output(
                    ['git','show','259e8cd5de0583524c217079022867a2853cb791:src/'+name],cwd=repo))
        jar = 'junit-platform-console-standalone-1.9.3.jar'
        compile_args = ['javac','-cp',jar,*sorted(p.name for p in source.glob('*.java')),'-d','target']
        compiled = subprocess.run(compile_args,cwd=source,capture_output=True,text=True)
        assert compiled.returncode == 0, compiled.stderr
        test_args = ['java','-Djava.awt.headless=true','-jar',jar,'--class-path','target',
                     '--scan-class-path','--disable-ansi-colors','--reports-dir','reports']
        tested = subprocess.run(test_args,cwd=source,capture_output=True,text=True)
        output = tested.stdout+tested.stderr
        counts = {key:int(re.search(r'(\d+) tests? '+key,output).group(1))
                  for key in ['found','skipped','started','aborted','successful','failed']}
        failures={}
        for report in (source/'reports').glob('*.xml'):
            for case in ET.parse(report).iter('testcase'):
                failure=case.find('failure')
                if failure is not None:
                    key=case.attrib['classname']+'.'+case.attrib['name'].removesuffix('()')
                    failures[key]=failure.attrib.get('message','')
        if mode == 'temporary-corrected':
            assert tested.returncode == 0 and counts['successful'] == 30 and not failures
        else:
            assert tested.returncode == 1 and counts['successful'] == 23 and set(failures) == expected, failures
        assert counts['found'] == counts['started'] == 30 and counts['skipped'] == counts['aborted'] == 0
        results['builds'][mode]={'compile_exit':compiled.returncode,'test_exit':tested.returncode,
                                **counts,'known_failures':failures,'unexpected_failures':[]}
        (logs/('clarification-'+mode+'.txt')).write_text(
            'Compile: '+' '.join(compile_args)+'\nCompile exit: '+str(compiled.returncode)+'\n'+compiled.stdout+compiled.stderr+
            'Test: '+' '.join(test_args)+'\nTest exit: '+str(tested.returncode)+'\n'+output)
(logs/'clarification-summary.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
