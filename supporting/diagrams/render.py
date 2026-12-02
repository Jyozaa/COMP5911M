#!/usr/bin/env python3
"""Render the editable PlantUML diagrams to the two coursework PDFs.

Requires Java, a local PlantUML JAR, CairoSVG and PyMuPDF (generation tools only).
Usage: python render.py /path/to/plantuml.jar
Intermediate SVGs are created in a temporary directory, outside answers/.
"""
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

import cairosvg
import pymupdf


source = Path(__file__).resolve().parent
repo = source.parent.parent
jar = Path(sys.argv[1]).resolve()

with tempfile.TemporaryDirectory(prefix="cw1-diagrams-") as temporary:
    generated = Path(temporary)
    subprocess.run([
        "java", "-Djava.awt.headless=true", "-jar", str(jar), "-tsvg",
        "-o", str(generated), str(source / "Q3.1.puml"),
        str(source / "Q3.2.puml"),
    ], check=True)
    jobs = [
        ("Q3.1.pdf", ["Q3_1.svg"], (1190.55, 841.89)),
        ("Q3.2.pdf", ["Q3_2_overview.svg", "Q3_2_collision.svg"],
         (841.89, 1190.55)),
    ]
    for filename, diagrams, size in jobs:
        output = pymupdf.open()
        for diagram in diagrams:
            # CairoSVG omits SVG text-decoration: emit explicit static underlines.
            svg = ET.parse(generated / diagram)
            namespace = "{http://www.w3.org/2000/svg}"
            for parent in list(svg.iter()):
                for child in list(parent):
                    if child.tag == namespace + "text" and \
                            child.get("text-decoration") == "underline":
                        x = float(child.get("x"))
                        y = float(child.get("y")) + 1.6
                        width = float(child.get("textLength"))
                        line = ET.Element(namespace + "line", {
                            "x1": str(x), "y1": str(y),
                            "x2": str(x + width), "y2": str(y),
                            "stroke": child.get("fill", "black"),
                            "stroke-width": "0.8",
                        })
                        parent.insert(list(parent).index(child) + 1, line)
            # Keep guard labels opaque above lifelines and activation bars.
            # PlantUML's transparent header text otherwise crosses those lines.
            guards = []
            for parent in list(svg.iter()):
                for child in list(parent):
                    text = "".join(child.itertext())
                    if child.tag == namespace + "text" and \
                            text.startswith("[") and text.endswith("]"):
                        parent.remove(child)
                        guards.append(child)
            if guards:
                layer = ET.SubElement(svg.getroot(), namespace + "g")
                for text in guards:
                    x = float(text.get("x"))
                    y = float(text.get("y"))
                    font_size = float(text.get("font-size"))
                    width = float(text.get("textLength"))
                    ET.SubElement(layer, namespace + "rect", {
                        "x": str(x - 4), "y": str(y - font_size * 1.1),
                        "width": str(width + 8),
                        "height": str(font_size * 1.35),
                        "fill": "white", "stroke": "none",
                    })
                    layer.append(text)
            rendered = pymupdf.open("pdf", cairosvg.svg2pdf(
                bytestring=ET.tostring(svg.getroot())))
            page = output.new_page(width=size[0], height=size[1])
            page.show_pdf_page(page.rect + (24, 24, -24, -24), rendered, 0)
        output.set_metadata({"title": filename[:-4] + " - Original coursework code",
                             "subject": "COMP5911M draft; original Git 1ca044d"})
        destination = repo / "answers" / filename
        output.save(destination, garbage=4, deflate=True)
        output.close()
        print(destination)
