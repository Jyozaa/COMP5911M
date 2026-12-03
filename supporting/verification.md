# Final lecturer-clarification verification

Verified 3 December 2026 against baseline `259e8cd5de0583524c217079022867a2853cb791` (`temp`). HEAD matched and the working tree was clean before this targeted pass. The [lecturer Q&A](lecturer-clarifications.md) permits failing tests that expose original supplied bugs; production correction is optional and earns no bonus. Main methods are optional, and conditional/loop components may be used where useful.

## Final production-code and packaging decision

Rectangle.java and Sprite.java were restored directly from `/Users/joe/Downloads/CW1/COMP5911_CourseWork_code_26.zip`. Before restoration, those original bytes were compared with the preserved original repository source. All eight working production Java files now equal the starter byte-for-byte; the supplied JUnit JAR also matches. No new validation contract or production redesign was introduced.

RectangleTest.java and SpriteTest.java remain byte-identical to the reviewed baseline, containing 19 and 11 tests respectively. Assertions and expectations were not weakened, suppressed or ignored. crossIntersection, smallIntersection and shiftFromPosition remain intact. Existing JUnit 4/Hamcrest conventions and fixture organisation are preserved.

The regenerated answers/Q1.2.zip contains exactly two root entries:

- RectangleTest.java
- SpriteTest.java

ZIP integrity succeeds. Both entries are byte-identical to the working test files. There is no original production source, corrected temporary copy, dependency or compiled file in the ZIP. The six-file answers directory contains no supporting document or temporary rendering.

## Actual complete-project execution

Java 21.0.11 compiled every production class plus both test classes using the starter's bundled JUnit standalone JAR and README compilation approach. Each fresh build removed old target classes while retaining starter resources. ConsoleLauncher executed every test headlessly and produced ordinary JUnit failure reports. XML reports were parsed to compare actual failing method names with the expected set.

| Build | Compile exit | Found / started | Passed | Known original-code failures | Unexpected failures | Skipped / aborted | Test exit |
| --- | ---: | --- | ---: | ---: | ---: | --- | ---: |
| Original starter + final test classes | 0 | 30 / 30 | 23 | 7 | 0 | 0 / 0 | 1 |
| Working testing-only project | 0 | 30 / 30 | 23 | 7 | 0 | 0 / 0 | 1 |
| Clean original starter + final ZIP | 0 | 30 / 30 | 23 | 7 | 0 | 0 / 0 | 1 |
| Temporarily corrected diagnostic copy | 0 | 30 / 30 | 30 | 0 | 0 | 0 / 0 | 0 |

The expected nonzero test exit is reported honestly. It does not indicate an unexpected test defect or an invalid submission under the lecturer's clarification.

## Reason for every expected failure

| Expected failing test | Correct expectation versus actual result | Verified original-code cause |
| --- | --- | --- |
| RectangleTest.partialVerticalOverlap | True expected, false returned for `(0,0,10,10)` against `(0,5,10,10)` | Y ranges overlap at 5–10, but neither this.topLeftY=0 nor lhs.bottomRightY()=15 passes the original selected range check. The second term should test the other top edge to detect this overlap. |
| RectangleTest.smallIntersection | True expected, false returned for `(0,0,10,10)` against `(9,9,10,10)` | The overlap is 1×1 at 9–10 on both axes. The original second Y term tests 19 against 0–10 and misses it. |
| RectangleTest.verticalEdge | True expected, false returned for the first contact case `(0,10,10,10)` against the fixture | Contact at Y=10 is inclusive under valueInRange. The original second term checks the other bottom 20 rather than its top 10, so Y overlap is false. |
| RectangleTest.corner | True expected, false returned for the first case `(10,10,10,10)` against the fixture | X contact at 10 is recognised; Y contact at 10 is missed by the same erroneous bottom-edge comparison. |
| RectangleTest.negativeCoordinates | True expected, false returned for `(-10,-10,8,8)` against `(-5,-5,8,8)` | Both axes overlap from -5 to -2. The original Y terms check this top -10 against -5–3 and the other's bottom 3 against -10–-2; both are false. |
| SpriteTest.shiftedIntersection | True expected, false returned after shifting the bird to `(0,10,10,10)` against `(0,15,10,10)` | Inherited Rectangle.intersects misses the Y overlap 15–20 because it checks the other bottom 25 against 10–20. Sprite.shift itself performs the correct movement. |
| SpriteTest.demonstrationOutput | Expected title plus success; actual output additionally contains `Sprite test fail` | Sprite.main has a bare block instead of else after its X-only success check. A correct shift therefore prints both outcomes. The missing Y check is an additional weakness in the original demonstration, not a failure of Sprite.shift. |

The geometric expectations follow direct range overlap and inclusive contact, independently of the implementation's faulty second Y term. Original source references are [Rectangle](lecture-evidence/coursework-Rectangle.txt) 56–74 and [Sprite](lecture-evidence/coursework-Sprite.txt) 33–48. The seven method names and their assertion messages were confirmed by actual execution in all three original-code builds. No additional failure occurred.

The optional diagnostic build restores only the previously verified corrections in a disposable copy: the second Y comparison uses lhs.topLeftY; Sprite's demonstration checks both coordinates and reports a single outcome with else. All 30 unchanged tests pass there. The copy is removed when the script completes. No corrected source is left in src or packaged in answers.

Current execution evidence:

- [Original starter log](test-results/clarification-original.txt)
- [Working project log](test-results/clarification-working.txt)
- [Independent ZIP reconstruction log](test-results/clarification-zip.txt)
- [Temporary corrected-copy log](test-results/clarification-temporary-corrected.txt)
- [Machine-readable execution summary](test-results/clarification-summary.json)
- [Reproduction script](test-results/verify-clarification.py)

Earlier completeness-*, final-*, before/after-fix and refinement logs are historical evidence of prior states. They are not current submission results. The older completeness scripts are explicitly labelled historical and refuse the current testing-only state before changing the ZIP. Use the clarification scripts for the current deliverables.

## UML and lecture alignment

Q3.1 PDF and editable source are byte-identical to the baseline. All five types, six fields, 13 operation/constructor rows and four relationships remain. Each connector was followed in the freshly rendered final page: Sprite→Rectangle and Pipe→Sprite are solid; Sprite→Drawable/Moveable are dashed; every hollow triangle points to the superclass/interface. No unrelated class is crossed. The lecturer explicitly permits main omission. Constructor notation remains supported by WEEK 1/ASE_Lect02.pdf page 14.

For Q3.2, WEEK 2/ASE_Lect03.pdf page 25 and WEEK 4/ASE_Lect08.pdf page 19 were reopened directly from Archive.zip and visually inspected. WEEK 2/Exercise 1.pdf page 1 was also reread and visually checked. Lecture 8 directly demonstrates typed participants, dashed lifelines, activation rectangles and filled call heads. These conventions are not misclassified as supplementary-only.

The lecturer separately permits conditions/loops. Precise opt/guard syntax is still supported by supplementary specification PDF pages 625/627; replies and overlapping executions use pages 619/611. Assessment permission is distinct from syntax evidence. The [separate Q&A record](lecturer-clarifications.md) invents no discussion-board URL, post date or identifier.

The final sequence has five opt frames: upper clamp; independent lower check; collision response; independent scoring; timer shutdown. Gravity remains outside both boundary options. Guard [intersects(pipe) returned true] describes the previous Boolean reply, not another call or a Java local. No result variable was introduced. The original helper note and returned xOverlap && yOverlap remain, including the original lhs.bottomRightY() comparison. No early exit, mutually exclusive scoring, setter call or ref/sd interaction was invented.

There remain ten synchronous calls and seven explicit replies. moveBird completes after the gravity note, movePipes after all pipe iterations, and move before repaint. Callback activation remains through placePipeTimer.stop then gameLoop.stop under gameOver. The [arrow audit](diagrams/sequence-review.md) records each actual arrow and each conditional fragment.

The reordered participants put bird/pipe left, game centrally and timers right. One 1050 × 1100 point page preserves approximately 13.2-point guard/note text and 15.1-point call labels. Q3.1 retains A3 landscape. Every final PDF page was rendered and inspected; Q3.2 was additionally rendered at 180 dpi with three overlapping enlarged detail regions. PyMuPDF was used because Poppler is unavailable on this host. Labels are readable, frame borders complete and arrowheads visible. Small white backgrounds prevent intervening lifelines from crossing message text as well as guard text. Where a frame crosses an idle lifeline to accommodate a long guard, it introduces no event on that participant. No helper expansion or extra page was required.

## Reading guide and evidence audit

The [reading guide](diagram-reading-guide.md) describes the actual final PDFs, including all five options and the revised participant order. Every arrow is explained individually with its source method and original line numbers. It records the optional-main clarification and explains the constructors/rectTest decision. Lecturer evidence is separate from Archive.zip references.

All 40 numbered extracts retain their original wording and numbering. Source headers now correctly identify original production as shared by the testing-only submission. The [extractor](lecture-evidence/extract.py) reproduces them; the [manifest](lecture-evidence/manifest.json) checksums their retained text. No printed lecture line numbers are fabricated. Java excerpts still use original physical line numbers.

The [current artifact audit](test-results/audit-clarification.py) compares all retained numbered lines against the actual archives, checks relative Markdown links and linked line ranges, validates the nine-column reference table/source categories, checks word limits and PDF text bounds, and checks the final ZIP. It also proves the five protected baseline files are unchanged and checks the 17-message/five-option sequence. Actual counts and metadata are in [clarification-artifacts.json](test-results/clarification-artifacts.json). Earlier completeness-artifacts.json describes the older corrected submission only.

## Written answers and final acceptance

| Answer | Whitespace words, including opening recommendation | Limit |
| --- | ---: | ---: |
| Q1.1 | 246 | 250 |
| Q2 | 316 | 350 |
| Q3.3 | 89 | 100 |

Q1.1 now describes tests exposing original defects and guiding future correction/refactoring; it does not claim implemented production fixes. Q2 makes correction of the original asymmetric intersects calculation a proposed prerequisite. Its other design remains unchanged. Q3.3 is byte-identical to the baseline and still evaluates original code.

All six deliverables were rechecked against the visible brief and lecturer clarification. The written answers contain no em dash or prohibited three-part comma list; technical coordinates/signatures retain necessary commas. Submitted source comments and PDF text/metadata contain no internal development-history references. answers/ contains exactly the required six files. git -c core.whitespace=cr-at-eol diff --check succeeds. This recognises the restored starter files' original CRLF endings without normalising their bytes. No push, merge or submission was performed.

## Limits

The seven known original-code failures remain intentionally; there are no unexpected failures. Unit tests do not establish commercial deployment readiness. Hidden requirements in the redacted brief and an exact external lab JDK version remain outside available evidence. Q2 is a proposed design, not an implementation. No discussion-board post metadata was supplied or inferred.
