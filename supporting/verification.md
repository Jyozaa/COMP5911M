# Final verification

## Current Q1.2 comment-only verification

The comment revision uses baseline 928d6f9888effbb58c6e5912e1d84dc584ed313e with a clean starting working tree. Only comments in the two test classes were changed. There are exactly 19 single-line comments in RectangleTest.java and 11 in SpriteTest.java, each a short sentence immediately above its @Test annotation. No block/Javadoc, class-level, fixture, helper or method-body comments remain; no em dash is present.

The Java-aware comparison preserves quoted strings and removes only comment-only lines. The remaining text, including every other blank line and all indentation, is byte-identical to the baseline. Imports, annotations, fixtures, methods, assertions, expected values and method order are unchanged. All eight production sources still exactly match the starter. The other five answers, including both PDFs, are byte-identical to the latest baseline.

The final ZIP contains exactly RectangleTest.java and SpriteTest.java at its root. Integrity and byte identity with src succeed. A clean starter overlaid with this ZIP has all ten Java source files byte-identical to the working project. That complete project compiled successfully using the supplied JUnit JAR under Java 21.0.11. All 30 tests ran: 23 passed, the same seven known original-code tests failed, and none were skipped or aborted. There are no unexpected failures. Test exit 1 is the expected original-code outcome.

The redundant answers/Q1.2 directory was removed after verification; .DS_Store metadata was also removed so answers/ contains exactly the six required files. No production source, assertion or other answer was changed. Older source-byte/ZIP hash claims below describe their earlier snapshots; this record supersedes them for the current comments and archive only. Existing diagram geometry remains unchanged.

| Current file | SHA-256 |
| --- | --- |
| src/RectangleTest.java | `b678618c60aec2a15f401ba8db155840b2a56e1d2de87c87389ecf2070e1da9b` |
| src/SpriteTest.java | `e13172ad2d2d7eb582745a3627a53e516c3221475460facb99e4c90be68bab4f` |
| answers/Q1.2.zip | `095ea1535c79ff04b88b4dd890f29cce72fd67a1f1670b3fd40277a57196f972` |

Current evidence: [execution log](test-results/comments-tests.txt), [source/ZIP hash and comparison summary](test-results/comments-summary.json), [verification script](test-results/verify-test-comments.py). The seven failing method names were parsed from actual JUnit XML reports and match the recorded expected set exactly. Earlier clarification logs retain their prior line numbers and ZIP hashes as historical evidence.


The testing-only clarification was verified against baseline `259e8cd5de0583524c217079022867a2853cb791` (`temp`). HEAD matched and the working tree was clean before this targeted pass. The [lecturer Q&A](lecturer-clarifications.md) permits failing tests that expose original supplied bugs; production correction is optional and earns no bonus. Main methods are optional, and conditional/loop components may be used where useful.

## Current layout-only verification

The Q3.2 layout refinement starts from baseline 99e40b61c50191f78572e72e2d449f0145582212 with a clean working tree. Q1.1, Q1.2, Q2, Q3.1 and Q3.3 are byte-identical to that baseline, as are all ten Java source files. No Java build or submission ZIP was regenerated. The earlier Java execution results below are reused for those identical inputs. Current diagram evidence is [sequence-layout-artifacts.json](test-results/sequence-layout-artifacts.json), produced by [audit-sequence-layout.py](test-results/audit-sequence-layout.py).

## Final production-code and packaging decision

Rectangle.java and Sprite.java were restored directly from `/Users/joe/Downloads/CW1/COMP5911_CourseWork_code_26.zip`. Before restoration, those original bytes were compared with the preserved original repository source. All eight working production Java files now equal the starter byte-for-byte; the supplied JUnit JAR also matches. No new validation contract or production redesign was introduced.

The executable text of RectangleTest.java and SpriteTest.java is unchanged, containing 19 and 11 tests respectively; their comments now follow the current per-test rule above. Assertions and expectations were not weakened, suppressed or ignored. crossIntersection, smallIntersection and shiftFromPosition remain intact. Existing JUnit 4/Hamcrest conventions and fixture organisation are preserved.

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

Earlier completeness-*, final-*, before/after-fix and refinement logs are historical evidence of prior states. They are not current submission results. The older completeness scripts are explicitly labelled historical and refuse the current testing-only state before changing the ZIP. Use verify-test-comments.py for the current comment/source/ZIP verification; the clarification scripts retain their earlier byte-identity assumptions.

## UML and lecture alignment

Only Q3.2 was exported in this pass. All other answer bytes remain unchanged. The three requested teaching examples were reopened directly from Archive.zip and visually inspected: WEEK 2/ASE_Lect03.pdf page 25; WEEK 4/ASE_Lect08.pdf page 19; WEEK 2/Exercise 1.pdf page 1. Clear messages between objects and clean execution rectangles take priority. Lecture 8 directly demonstrates typed participant headers, dashed lifelines, filled calls and implicit completion at execution-bar endings.

The final participant order is gameLoop/game/bird/pipe/placePipeTimer. The initiating timer is leftmost, with most gameplay calls travelling rightward. Game activations have visible ten-point nested offsets in the SVG. Direct assignments and explanatory notes sit beside the bars. No annotation covers an execution; no opaque label background masks a bar.

The five independent options and pipe loop remain. The upper/lower/collision frames cover only game. Long lower-boundary and scoring guards wrap without changing their Java meaning or identifiers. The pipe loop and scoring cover only game/bird/pipe. The shutdown option must span both timers at opposite ends of the row; intervening bird/pipe lifelines have no shutdown event. No additional UML construct or variable was added.

There are ten calls and one explicit dashed Boolean reply. Six unlabelled void replies are omitted, with completion retained at the bottoms of the bird shift, pipe shift, moveBird, movePipes, move and callback bars. The middle move bar ends before repaint. The callback remains active through placement stop then main-loop stop. The [arrow audit](diagrams/sequence-review.md) checks each arrow and each implicit completion separately.

The intersection note is now only “Test rectangle overlap.” The original returned xOverlap && yOverlap remains explicit. Detailed original valueInRange logic, including lhs.bottomRightY(), stays in [the reading guide](diagram-reading-guide.md); it is not silently corrected. Collision response and scoring remain independent, with no early loop exit. Boundary checks precede unconditional gravity, then moveBird ends.

The single vector page is 1580 × 1360 points. Guard/note text is about 15.4 points, calls about 16.4 points and headers about 17.4 points. Fonts were increased relative to the baseline export. Explicit vector coordinates in [sequence_layout.py](diagrams/sequence_layout.py) reserve clear lanes beside executions; [Q3.2.puml](diagrams/Q3.2.puml) retains the same semantic trace. render.py exports only Q3.2 when selected, preserving the class-diagram export path without regenerating Q3.1.

The actual PDF was rendered at normal size and at 180 dpi; three overlapping enlarged regions were also inspected. PyMuPDF was used because Poppler is unavailable. Every arrow origin, receiver, head and activation was followed visually. Frames have complete borders, annotations have internal padding and no important message is obscured. The [layout audit](test-results/audit-sequence-layout.py) additionally checks actual PDF text bounds and verifies zero text/lifeline crossings, zero text overlap and zero note/execution overlap. It checks endpoints against active bar edges, all five guards and frame scopes. All other answers and Java sources match baseline bytes.

The lecturer's permission for conditional/loop components remains separate from precise opt/guard syntax in supplementary specification PDF pages 625/627. The single Boolean reply and overlapping executions use pages 619/611 as needed. Existing notation is simplified, not expanded. Lecture 8's figure directly supports implicit void completion; it is not misclassified as supplementary-only.

## Reading guide and evidence audit

The guide now contains an eleven-arrow walkthrough and a separate six-row completion table. Its participant order, simplified note, wrapped conditions and bar boundaries match the final PDF. Detailed original collision analysis remains in the guide rather than the diagram. Its reference table now has a dedicated row for implicit completion in Lecture 8's figure. The existing source paths and extracted line numbering are retained.

All 40 numbered text extracts are byte-identical to baseline; no lecture citation was regenerated or renumbered. The new layout audit verifies relative Markdown links and linked text ranges, the final six-file answers directory and protected baseline bytes. Source evidence from the previous clarification remains applicable. The earlier audit-clarification.py and clarification-artifacts.json contain historical diagram-count/geometry assertions; use the layout audit for the final diagram. The clarification execution logs remain valid evidence for unchanged Java and ZIP inputs.

## Written answers and final acceptance

| Answer | Whitespace words, including opening recommendation | Limit |
| --- | ---: | ---: |
| Q1.1 | 246 | 250 |
| Q2 | 316 | 350 |
| Q3.3 | 89 | 100 |

Q1.1 now describes tests exposing original defects and guiding future correction/refactoring; it does not claim implemented production fixes. Q2 makes correction of the original asymmetric intersects calculation a proposed prerequisite. Its other design remains unchanged. Q3.3 is byte-identical to the baseline and still evaluates original code.

The earlier full-content review remains applicable to unchanged answers. This pass rechecked only the changed diagram and its supporting explanation, while proving the other deliverables unchanged. The written answers contain no em dash or prohibited three-part comma list; technical coordinates/signatures retain necessary commas. Submitted source comments and PDF text/metadata contain no internal development-history references. answers/ contains exactly the required six files. git -c core.whitespace=cr-at-eol diff --check succeeds. This recognises the restored starter files' original CRLF endings without normalising their bytes. No push, merge or submission was performed.

## Limits

The seven known original-code failures remain intentionally; there are no unexpected failures. Unit tests do not establish commercial deployment readiness. Hidden requirements in the redacted brief and an exact external lab JDK version remain outside available evidence. Q2 is a proposed design, not an implementation. No discussion-board post metadata was supplied or inferred.
