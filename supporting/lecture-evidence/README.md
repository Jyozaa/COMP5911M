# Numbered evidence extracts

These are short, relevant extracts from the supplied sources, not complete lecture copies. The [diagram guide](../diagram-reading-guide.md) maps each UML convention to its exact archive path and page/visual position. The [reference index](../lecture-references.md) also covers written answers and test style.

PDF prefixes such as `007:` are **generated extracted-text indexes**, starting at 1 for each individual PDF page. They are not printed slide line numbers. The wording and blank-line sequence are preserved from PyMuPDF `page.get_text('text', sort=False).splitlines()`. Raster figures are located visually in the guide; their text is not invented in these extracts.

Java prefixes are actual original physical source line numbers. Omitted stretches are indicated; retained ranges preserve the original numbers. `coursework-*` files come from the unchanged downloaded starter, and now match the restored production sources used by the testing-only Q1.2 submission. Other Java extracts specify the complete nested lecture ZIP path.

The PowerPoint extract uses slide 5's actual text-box shape IDs, with generated extract indexes and per-box text-line numbers. It does not invent printed lines.

Reproduce all 40 extracts with:

```sh
python extract.py /path/to/Archive.zip /path/to/COMP5911_CourseWork_code_26.zip
```

Use an environment containing PyMuPDF and python-pptx. [manifest.json](manifest.json) records exact source paths, retained index ranges and SHA-256 checksums. Diagram source snippets in the guide can therefore be checked against original Java rather than inferred from the PDFs.
