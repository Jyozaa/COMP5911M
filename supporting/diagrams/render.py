#!/usr/bin/env python3
"""Export the lecture-style PlantUML sources as vector PDFs.

Requires Java, a local PlantUML JAR, CairoSVG and PyMuPDF.
Usage: python render.py /path/to/plantuml.jar [Q3.1 Q3.2]
The small SVG adjustments reproduce the lecture's text conventions and keep
message/condition labels clear of timelines without erasing their enclosing borders.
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


def lecture_sequence_style(svg):
    # Keep PlantUML's thin dashed lifelines distinct from yellow executions.
    frames = [element for element in svg.iter(SVG + "rect")
              if element.get("fill") == "none"]
    guards = []
    messages = []
    message_labels = {
        "actionPerformed(e)", "move()", "moveBird()",
        "shift(0, birdVelocityY)", "movePipes()",
        "shift(pipeVelocityX, 0)", "intersects(pipe)",
        "xOverlap && yOverlap", "repaint()", "stop()",
    }
    for parent in list(svg.iter()):
        for child in list(parent):
            text = "".join(child.itertext())
            if child.tag == SVG + "text" and \
                    text.startswith("[") and text.endswith("]"):
                parent.remove(child)
                guards.append(child)
            elif child.tag == SVG + "text" and text in message_labels:
                parent.remove(child)
                messages.append(child)
    layer = ET.SubElement(svg.getroot(), SVG + "g")
    for text in guards:
        x = float(text.get("x"))
        y = float(text.get("y"))
        size = float(text.get("font-size"))
        top = y - size * 1.1
        containing = [frame for frame in frames
                      if float(frame.get("x")) < x <
                      float(frame.get("x")) + float(frame.get("width"))
                      and 0 < y - float(frame.get("y")) < size * 2]
        left = x - 4
        right = x + float(text.get("textLength")) + 4
        if containing:
            # Keep the knockout inside every edge of its enclosing frame.
            frame = max(containing, key=lambda item: float(item.get("y")))
            top = max(top, float(frame.get("y")) + 2)
            left = max(left, float(frame.get("x")) + 2)
            right = min(right, float(frame.get("x")) +
                        float(frame.get("width")) - 2)
        ET.SubElement(layer, SVG + "rect", {
            "x": str(left), "y": str(top),
            "width": str(right - left),
            "height": str(y + size * 0.25 - top),
            "fill": "white", "stroke": "none",
        })
        layer.append(text)
    for text in messages:
        # A call may cross an idle participant. Keep its label clear of that
        # lifeline, with a small knockout that stays above the message shaft.
        x = float(text.get("x"))
        y = float(text.get("y"))
        size = float(text.get("font-size"))
        ET.SubElement(layer, SVG + "rect", {
            "x": str(x - 1), "y": str(y - size),
            "width": str(float(text.get("textLength")) + 2),
            "height": str(size * 1.15), "fill": "white", "stroke": "none",
        })
        layer.append(text)


with tempfile.TemporaryDirectory(prefix="cw1-diagrams-") as temporary:
    generated = Path(temporary)
    subprocess.run([
        "java", "-Djava.awt.headless=true", "-jar", str(jar), "-tsvg",
        "-o", str(generated),
        *[str(source / (name + ".puml")) for name in sorted(selected)],
    ], check=True)
    jobs = [
        ("Q3.1.pdf", "Q3_1.svg", (1190.55, 841.89), lecture_class_style),
        # Taller canvas preserves legible type around the independent options.
        ("Q3.2.pdf", "Q3_2.svg", (1050, 1100), lecture_sequence_style),
    ]
    for filename, diagram, size, adjust in jobs:
        if filename[:-4] not in selected:
            continue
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
