#!/usr/bin/env python3
"""HISTORICAL: corrected-production verification from the completeness pass.
Use verify-clarification.py / audit-clarification.py for the current submission.

Rebuild final sources, the unchanged starter and a clean ZIP reconstruction.
Usage: python verify-completeness.py /path/to/COMP5911_CourseWork_code_26.zip
Builds live in a temporary directory. Uses the starter's bundled JUnit JAR.
"""
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

repo = Path(__file__).resolve().parents[2]

if (repo / 'src/Rectangle.java').read_bytes() != subprocess.check_output(
        ['git', 'show', '259e8cd5de0583524c217079022867a2853cb791:src/Rectangle.java'], cwd=repo):
    raise SystemExit('Historical corrected-production check; use the clarification scripts for the current testing-only submission.')

starter = Path(sys.argv[1]).resolve()
logs = Path(__file__).resolve().parent
changed = ['Rectangle.java', 'Sprite.java', 'RectangleTest.java', 'SpriteTest.java']
submission = repo / 'answers/Q1.2.zip'
with zipfile.ZipFile(submission, 'w', zipfile.ZIP_DEFLATED) as archive:
    for name in changed:
        archive.write(repo / 'src' / name, name)
with zipfile.ZipFile(submission) as archive:
    assert archive.testzip() is None
    assert archive.namelist() == changed
    for name in changed:
        assert archive.read(name) == (repo / 'src' / name).read_bytes()

results = {'java': subprocess.check_output(['java', '-version'], stderr=subprocess.STDOUT, text=True),
           'zip_entries': changed, 'zip_sha256': hashlib.sha256(submission.read_bytes()).hexdigest(),
           'zip_sources_byte_identical': True, 'builds': {}}
with tempfile.TemporaryDirectory(prefix='cw1-completeness-check-') as temporary:
    for mode in ['original', 'corrected', 'zip']:
        work = Path(temporary) / mode
        with zipfile.ZipFile(starter) as archive:
            archive.extractall(work)
        source = work / 'src'
        shutil.rmtree(source / 'target', ignore_errors=True)
        if mode == 'original':
            for name in ['RectangleTest.java', 'SpriteTest.java']:
                shutil.copyfile(repo / 'src' / name, source / name)
        elif mode == 'corrected':
            for item in (repo / 'src').glob('*.java'):
                shutil.copyfile(item, source / item.name)
        else:
            with zipfile.ZipFile(submission) as archive:
                archive.extractall(source)
        jar = 'junit-platform-console-standalone-1.9.3.jar'
        compile_args = ['javac', '-cp', jar, *sorted(p.name for p in source.glob('*.java')), '-d', 'target']
        compiled = subprocess.run(compile_args, cwd=source, capture_output=True, text=True)
        assert compiled.returncode == 0, compiled.stderr
        test_args = ['java', '-Djava.awt.headless=true', '-jar', jar, '--class-path', 'target', '--scan-class-path', '--disable-ansi-colors']
        tested = subprocess.run(test_args, cwd=source, capture_output=True, text=True)
        output = tested.stdout + tested.stderr
        counts = {key: int(re.search(r'(\d+) tests? ' + key, output).group(1))
                  for key in ['found', 'skipped', 'started', 'aborted', 'successful', 'failed']}
        results['builds'][mode] = {'compile_exit': compiled.returncode, 'test_exit': tested.returncode, **counts}
        (logs / ('completeness-' + mode + '.txt')).write_text(
            'Compile: ' + ' '.join(compile_args) + '\nCompile exit: ' + str(compiled.returncode) + '\n' + compiled.stdout + compiled.stderr +
            'Test: ' + ' '.join(test_args) + '\nTest exit: ' + str(tested.returncode) + '\n' + output)
        if mode != 'original':
            assert tested.returncode == 0 and counts['successful'] == 30
        else:
            assert tested.returncode == 1 and counts['failed'] > 0
(logs / 'completeness-summary.json').write_text(json.dumps(results, indent=2) + '\n')
print(json.dumps(results, indent=2))
