#!/usr/bin/env python3
"""Reproduce compact evidence directly from the supplied archives.
Usage: python extract.py /path/to/Archive.zip /path/to/COMP5911_CourseWork_code_26.zip
Requires PyMuPDF and python-pptx. Does not extract whole archives into the repo.
PDF line numbers index page.get_text('text', sort=False).splitlines() (one-based).
Java numbers are original physical source lines; omitted ranges stay omitted.
"""
from pathlib import Path
import hashlib
import io
import json
import sys
import zipfile

import pymupdf
from pptx import Presentation

out = Path(__file__).resolve().parent
lectures = zipfile.ZipFile(sys.argv[1])
starter = zipfile.ZipFile(sys.argv[2])
manifest = {'method': 'PDF: PyMuPDF get_text(text, sort=False).splitlines(); Java: decoded UTF-8 splitlines(); PPTX: shape order, then text.splitlines()',
            'pymupdf': pymupdf.VersionBind, 'files': {}}

def save(name, source, location, lines, ranges=None):
    ranges = ranges or [(1, len(lines))]
    content = ['Source: ' + source, 'Location: ' + location,
               'Numbers below are generated page-text indexes or original Java source indexes, as specified above.', '']
    for a,b in ranges:
        assert 1 <= a <= b <= len(lines), (name,a,b,len(lines))
        if a != ranges[0][0]:
            content.append('[intervening lines omitted]')
        content.extend(f'{i:03}: {lines[i-1]}' for i in range(a,b+1))
    data = '\n'.join(content) + '\n'
    (out/name).write_text(data)
    manifest['files'][name] = {'source': source, 'location': location, 'ranges': ranges,
                             'sha256': hashlib.sha256(data.encode()).hexdigest()}

pdfs = {
    'WEEK 1/ASE_Lect02.pdf': [14,20],
    'WEEK 2/ASE_Lect03.pdf': [7,9,10,11,15,17,25],
    'WEEK 2/Exercise 1.pdf': [1],
    'WEEK 2/ASE_Lect04.pdf': [5,9,12,14],
    'WEEK 3/ASE_Lect05.pdf': [7],
    'WEEK 4/ASE_Lect07.pdf': [15,16,17],
    'WEEK 4/ASE_Lect08.pdf': [19],
    'WEEK 5/ASE_Lect09.pdf': [9,18],
    'WEEK 6/ASE_Lect11.pdf': [4],
}
for path,pages in pdfs.items():
    document = pymupdf.open(stream=lectures.read(path), filetype='pdf')
    for page in pages:
        name = Path(path).stem.replace(' ', '-') + f'-p{page:02}.txt'
        save(name, 'Archive.zip → ' + path, f'PDF page {page} (one-based); lines are extracted indexes, NOT printed slide lines',
             document[page-1].get_text('text', sort=False).splitlines())
for page,ranges in {611:[(5,16)],619:[(1,6)],625:[(19,23)],627:[(5,22)]}.items():
    path='WEEK 2/UMLSpec2_5_1.pdf'
    document=pymupdf.open(stream=lectures.read(path), filetype='pdf')
    save(f'UMLSpec-p{page}.txt', 'Archive.zip → '+path, f'PDF page {page} (one-based); supplementary, NOT a lecture',
         document[page-1].get_text('text', sort=False).splitlines(),ranges)

path='WEEK 5/ASE_Lect10.pptx'
slide=Presentation(io.BytesIO(lectures.read(path))).slides[4]
lines=[]
for shape in slide.shapes:
    if shape.has_text_frame:
        for i,line in enumerate(shape.text.splitlines(),1):
            lines.append(f'text box shape_id={shape.shape_id}, text line {i}: {line}')
save('ASE_Lect10-slide05.txt','Archive.zip → '+path,'PowerPoint slide 5; generated text index with actual shape IDs',lines)

for name,ranges in {
    'Rectangle':[(8,93),(98,112)], 'Sprite':[(4,49)], 'Pipe':[(4,27)],
    'Drawable':[(4,11)], 'Moveable':[(5,12)],
    'FlappyBird':[(10,30),(44,60),(113,164),(171,183)]
}.items():
    member='src/'+name+'.java'
    save('coursework-'+name+'.txt', 'COMP5911_CourseWork_code_26.zip → '+member,
         'ORIGINAL supplied Java; numbers are original physical source line numbers; used by the testing-only submission',
         starter.read(member).decode('utf-8').splitlines(),ranges)

nested = [
 ('WEEK 1/Lect02_sample.zip','Lect02_sample/pic2/Rectangle.java','lecture-Rectangle.txt',[(11,24),(36,40)]),
 ('WEEK 2/exercise1.zip','exercise1/Customer.java','lecture-Customer.txt',None),
 ('WEEK 3/exercise2.zip','exercise2/src/MoneyTest.java','MoneyTest.txt',[(5,28),(35,42)]),
 ('WEEK 3/exercise3(1).zip','exercise3/exercise3_junit4/src/CarTest.java','CarTest.txt',[(5,30)]),
 ('WEEK 3/exercise3(1).zip','exercise3/exercise3_junit4/src/RentalTest.java','RentalTest.txt',[(5,18)]),
 ('WEEK 3/exercise3(1).zip','exercise3/exercise3_junit4/src/CustomerTest.java','CustomerTest.txt',[(5,34)]),
 ('WEEK 3/lecture_05_demo.zip','lecture_05_demo/step3/src/CarTest.java','demo-CarTest.txt',[(5,30)]),
]
for path,member,name,ranges in nested:
    archive=zipfile.ZipFile(io.BytesIO(lectures.read(path)))
    lines=archive.read(member).decode('utf-8').splitlines()
    if name=='lecture-Customer.txt':
        ranges=[(next(i for i,l in enumerate(lines,1) if 'class Customer' in l), min(len(lines),32))]
    save(name,'Archive.zip → '+path+' → '+member,'Original Java physical source line numbers',lines,ranges)
(out/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
print(f'Wrote {len(manifest["files"])} numbered extracts')
