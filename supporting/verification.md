# Final verification record

Verified 3 December 2026. The starting baseline was the requested `942c2064b462b7bfd1ff1c299469b4932147b117`, with a clean working tree. Current evidence uses the `completeness-*` filenames. Older `final-*`, before/after-fix and refinement logs describe earlier states and are retained as historical records.

## Execution results

Java 21.0.11 compiled each complete project using the supplied standalone JUnit JAR and the README's javac approach. Tests ran headlessly through ConsoleLauncher with class-path scanning. Every build directory was freshly created outside the repository; original resources were included and stale target classes removed.

| Build | Compile exit | Found / started | Passed | Failed | Skipped / aborted | Test exit |
| --- | ---: | --- | ---: | ---: | --- | ---: |
| Original starter with final test classes | 0 | 30 / 30 | 23 | 7 | 0 / 0 | 1 |
| Corrected working project | 0 | 30 / 30 | 30 | 0 | 0 / 0 | 0 |
| Original starter overwritten by final ZIP | 0 | 30 / 30 | 30 | 0 | 0 / 0 | 0 |

The original-code failures are expected evidence of defect detection. They comprise six geometry/inherited-geometry scenarios and the contradictory Sprite output. The additional small-overlap failure complements the previous suite; crossing and non-zero-origin movement pass on the original as expected.

- [Original execution log](test-results/completeness-original.txt)
- [Corrected execution log](test-results/completeness-corrected.txt)
- [Independent ZIP reconstruction log](test-results/completeness-zip.txt)
- [Machine-readable execution summary](test-results/completeness-summary.json)
- [Rebuild/ZIP verification script](test-results/verify-completeness.py)

No production source was changed in this pass. Rectangle.java and Sprite.java remain byte-identical to the required starting baseline. All eight original Java sources in the downloaded starter match the preserved original project. The six unmodified production sources and the supplied JAR remain byte-identical to that starter.

## Submission ZIP

The ZIP was regenerated after the three new tests were added. It contains exactly four root entries: Rectangle.java; Sprite.java; RectangleTest.java; SpriteTest.java. ZIP integrity succeeds and every entry equals its working src file byte for byte. No unchanged source or dependency is included. The clean reconstruction independently compiles all original classes plus those four entries and passes all 30 tests.

The current ZIP checksum and exact entry list are recorded in completeness-summary.json. Build outputs remain temporary and outside answers/.

## Final PDFs and visual checks

Both diagrams were regenerated through the editable PlantUML/vector renderer. Each PDF has one A3 landscape page with selectable text. Titles and metadata contain neutral academic wording. The original implementation is the source for both diagrams.

Final pages were rendered at 90 dpi for whole-page review and at 180 dpi for high-resolution rendering; overlapping enlarged strips were inspected at 144 dpi. PyMuPDF performed the rendering because Poppler was unavailable on this host. All diagram renderings remained temporary. Every included label was checked against the original source.

Q3.1 has five types, six declared fields and 13 operation/constructor rows. All four connectors were followed from subclass to superclass/interface, checking solid/dashed line and hollow arrowhead. The three constructor signatures preserve exact Java parameter names and access. Full signature text fits inside padded compartments; inherited members are not duplicated. Body type is about 15.3 points.

Q3.2 has ten solid call arrows and seven dashed replies. The [arrow audit](diagrams/sequence-review.md) records each receiver and execution boundary. The upper/lower checks and subsequent gravity update match the original; scoring remains independent of collision; the loop has no invented early exit. moveBird/movePipes/move end correctly before repaint. The callback remains active through both conditional stop calls. Frame borders are complete, conditions are unobscured and arrowheads remain visible. Minimum body type is about 11.3 points.

Actual lecture visuals were inspected, including Lecture 2 pages 14/20, Lecture 3 pages 15/17/25, Lecture 5 page 7 and Lecture 8 page 19. Lecture 7 page 15's Strategy figure/code and the relevant PowerPoint text/visual preview were also checked. Exact presentation decisions and limited supplementary notation are in [lecture-style.md](diagrams/lecture-style.md) and the [reading guide](diagram-reading-guide.md).

## Evidence and guide checks

The [artifact audit](test-results/audit-completeness.py) independently reopens the original archives and verifies all 739 retained source/text lines in 40 extracts, including their original numbers and complete source paths. The [manifest](lecture-evidence/manifest.json) also checksums each extract. Text is not invented for raster figures; their page/position is given instead.

The guide's 40-row reference table uses the requested nine columns and only the allowed source categories. Supplementary-only details are marked accordingly. The linked extracts preserve original wording. All relative Markdown links in the supporting documents resolve to real files. Fifty immediately linked line/range citations are checked automatically; further source ranges and visual citations were checked against the opened originals during the walkthrough. The guide explains each final displayed member and each of the 17 actual arrows.

The current [artifact summary](test-results/completeness-artifacts.json) records link/range counts, PDF sizes/fonts/metadata, word counts and source/ZIP equality checks. Its [audit script](test-results/audit-completeness.py) takes Archive.zip and the original starter ZIP as arguments. The [extractor](lecture-evidence/extract.py) reproduces the numbered evidence. No whole lecture document is copied into the supporting evidence directory.

## Written answers and final structure

| Answer | Whitespace words | Limit |
| --- | ---: | ---: |
| Q1.1 | 240 | 250 |
| Q2 | 311 | 350 |
| Q3.3 | 89 | 100 |

The written answers were read together for technical consistency and British English. No em dash or prohibited three-part comma list is present in their prose. Numeric tuples and method signatures retain technical commas. PDF text/metadata and ZIP source comments were checked for internal workflow/history references. Coursework-change comments remain as required by the brief.

answers/ contains exactly the required six files. Source stays in src/; all guide/evidence/verification materials stay in supporting/. git diff --check succeeds. Nothing was pushed, merged or submitted.

## Limits

The redacted brief does not expose all university policy/declaration conditions or an exact lab JDK version. The printed Gradescope requirements were checked, without using the live submission portal. Passing unit tests and source inspection do not establish commercial deployment readiness or measured frame-rate performance. Q2 remains a proposed design, with balance/scoring decisions explicitly presented as proposals.
