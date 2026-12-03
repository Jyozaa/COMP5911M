#!/usr/bin/env python3
"""Export the lecture-style PlantUML sources as vector PDFs.

Requires Java, a local PlantUML JAR, CairoSVG and PyMuPDF.
Usage: python render.py /path/to/plantuml.jar [Q3.1 Q3.2]
Class SVG adjustments reproduce the lecture text conventions. The sequence
uses explicit vector coordinates to keep labels and notes beside executions.
"""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

import cairosvg
import pymupdf


SVG = "{http://www.w3.org/2000/svg}"
source = Path(__file__).resolve().parent
repo = source.parent.parent
jar = Path(sys.argv[1]).resolve()
selected = set(sys.argv[2:]) or {"Q3.1", "Q3.2"}
if not selected <= {"Q3.1", "Q3.2"}:
    raise SystemExit("Select Q3.1 or Q3.2")


def lecture_class_style(svg):
    for element in svg.iter(SVG + "text"):
        text = "".join(element.itertext())
        if re.match(r"^[+#-]\S", text):
            # PlantUML removes the source's space after a visibility symbol.
            element.text = text[0] + " " + text[1:]
    for group in svg.iter(SVG + "g"):
        if group.get("id") not in {"elem_Drawable", "elem_Moveable"}:
            continue
        box = group.find(SVG + "rect")
        centre = float(box.get("x")) + float(box.get("width")) / 2
        for element in group:
            if element.tag in {SVG + "rect", SVG + "line"}:
                element.set("style", re.sub(r"stroke:#[0-9A-Fa-f]+;",
                                           "stroke:#4195AF;",
                                           element.get("style", "")))
            if element.tag == SVG + "text" and \
                    "".join(element.itertext()) in {
                        "«interface»", "Drawable", "Moveable"}:
                # Lecture 3 p.15 uses upright bold type for both header lines.
                element.set("font-style", "normal")
                element.set("font-weight", "bold")
                element.set("text-anchor", "middle")
                element.set("x", str(centre))


# The sequence uses explicit vector coordinates so notes/guards occupy clear
# lanes beside the execution rectangles instead of masking their edges.
from sequence_layout import build_sequence_svg, WIDTH, HEIGHT


with tempfile.TemporaryDirectory(prefix="cw1-diagrams-") as temporary:
    generated = Path(temporary)
    class_jobs = selected - {"Q3.2"}
    if class_jobs:
        subprocess.run([
            "java", "-Djava.awt.headless=true", "-jar", str(jar), "-tsvg",
            "-o", str(generated),
            *[str(source / (name + ".puml")) for name in sorted(class_jobs)],
        ], check=True)
    jobs = [
        ("Q3.1.pdf", "Q3_1.svg", (1190.55, 841.89), lecture_class_style),
        # Taller canvas preserves legible type around the independent options.
        ("Q3.2.pdf", "Q3_2.svg", (WIDTH, HEIGHT), None),
    ]
    for filename, diagram, size, adjust in jobs:
        if filename[:-4] not in selected:
            continue
        if filename == "Q3.2.pdf":
            svg = ET.ElementTree(build_sequence_svg())
        else:
            svg = ET.parse(generated / diagram)
            adjust(svg)
        vector = pymupdf.open("pdf", cairosvg.svg2pdf(
            bytestring=ET.tostring(svg.getroot())))
        output = pymupdf.open()
        page = output.new_page(width=size[0], height=size[1])
        page.show_pdf_page(page.rect + (24, 24, -24, -24), vector, 0)
        output.set_metadata({"title": filename[:-4] + " - Lecture-style UML",
                             "subject": "Original supplied Java code"})
        destination = repo / "answers" / filename
        output.save(destination, garbage=4, deflate=True)
        output.close()
        print(destination)
