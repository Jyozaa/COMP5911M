# Final quality assurance verification, 3 December 2026

This is the current verification state. The complete question-by-question compliance matrix is `final-review.md`. Earlier records below are historical; their missing-document statements and older word counts do not describe the final deliverables.

## Assessment documents located and read

The assessment brief was found at `/Users/joe/Downloads/CW1/COMP5911_CW1_redacted.pdf`; the submission snapshot was found at `/Users/joe/Downloads/COMP5911 gradescope.pdf`. All four brief pages and all five snapshot pages were rendered and visually inspected. The brief's extracted text has a damaged encoding, so its actual rendered pages supplied the requirements. Marks and limits are now verified rather than inferred from the user's earlier description: 15/25/15/20/20/5 marks, with 250/350/100-word limits on Q1.1/Q2/Q3.3. The brief p.2 confirms opening-answer guidance, code-change comments, readable UML PDF and the written-English criteria. Gradescope p.3 requires added/modified Java classes in a ZIP; p.4 accepts PDF diagrams.

The brief is redacted. Its blacked-out contents were not recovered or guessed. No visible rule establishes AI-use permission or a required declaration; the student must verify these from the unredacted brief/Minerva. The previous claim that the assessment documents were unavailable is resolved for their visible portions. No page-size cap or exact deadline time is visible; only the 3 December deadline date was confirmed. The live Gradescope portal was not accessed or changed.

## Independent code and ZIP execution

A fresh extraction of `/Users/joe/Downloads/CW1/COMP5911_CourseWork_code_26.zip` supplied the clean original project. Its eight Java files were confirmed byte-identical to the preserved original sources; its JUnit JAR is also identical to the coursework library. Each run used a separate temporary copy. Compilation followed the README command from its src directory:

```sh
javac -cp junit-platform-console-standalone-1.9.3.jar *.java -d target
java -Djava.awt.headless=true -jar junit-platform-console-standalone-1.9.3.jar \
  --class-path target --scan-class-path --disable-ansi-colors --details=tree
```

| Actual run | Compile exit | Found | Executed | Passed | Failed | Skipped | Aborted | Test exit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Original production code plus submitted tests | 0 | 27 | 27 | 21 | 6 | 0 | 0 | 1 |
| Corrected working Java | 0 | 27 | 27 | 27 | 0 | 0 | 0 | 0 |
| Clean original project overwritten only by Q1.2.zip | 0 | 27 | 27 | 27 | 0 | 0 | 0 | 0 |

Runtime/compiler: Java 21.0.11. Full output is in `test-results/final-original.txt`, `final-corrected.txt` and `final-zip.txt`; counts and exits are in `final-summary.json`. The six failures against unchanged original production code are expected evidence that the tests expose the defects. They are not failures remaining in the final ZIP.

The original demonstrations were also executed. Rectangle reports pass; Sprite reports both pass and fail. An independent original-code probe again returns false/true for both the overlap and vertical-edge operand reversals. It retains 200 wholly off-screen pipes after controlled placement/movement calls. Its output is `final-original-probe.txt`. No frame-rate, heap-size or commercial-readiness benchmark is claimed.

Every Q1.2 test line and production correction was reviewed against the actual lecture examples. No meaningful missing case justified another test or production change. Working Java and Q1.2.zip remain byte-identical to the start of this final pass. ZIP integrity passes; exactly four root-level Java sources are present and all match src byte for byte. Required attribution and coursework-change comments remain.

## Final answer and diagram checks

| Answer | Final count / format | Final-pass action |
| --- | --- | --- |
| Q1.1 | 232 / 250 words | Connected coverage prose; retained specific source evidence and Four As |
| Q1.2 | Four-source ZIP | No changes; independently reconstructed and tested |
| Q2 | 305 / 350 words | Clarified one update per frame and non-support collisions; concrete Strategy changes apply on the next update |
| Q3.1 | One A4 landscape PDF | Unchanged after member/connector/lecture review |
| Q3.2 | One A3 landscape PDF | Shortened helper note; dashed lifelines; explicit nested returns and more precise frame scope |
| Q3.3 | 86 / 100 words | Connected justification; retained Adequate and original-code evidence |

Both final PDFs were rendered at 180 dpi and visually inspected against the original lecture figures. The sequence was examined in three overlapping enlarged strips. Its ten synchronous calls retain their exact label/receiver order; seven explicit replies now include closure of moveBird, movePipes and move before repaint. The callback continues through the timer stop option. The pipe loop excludes both timer lifelines, while the final option excludes bird and pipe. All seventeen arrows were traced individually. The class PDF's four relationships were traced individually and all displayed members checked. See `diagrams/sequence-review.md` for the current audit.

The final Q3.2 summary acknowledges the original Y-overlap defect without expanding helper calculations. The return remains xOverlap && yOverlap. No setter is invented for field updates. Colours and single-page layout remain lecture-inspired; necessary supplementary notation is supported by the supplied UML specification. No clipped label, broken frame border or unreadable guard was found. Text-bound checks pass. Q3.1's preferred PDF is byte-identical to the version at the beginning of this review.

The three complete written answers were reread. Counts include all answer text and leave margins below their limits. Prose uses British English and preserves the user's no-em-dash/no-three-part-comma-list preference. Q1.1's proposals map to the actual Q1.2 tests. Q2 is a design discussion only; its proposed Bird/Platform are absent from the original-code class diagram. Q3.3 explicitly evaluates the original code and makes no measured performance claim.

A standalone-content scan covered answer text, both PDFs' text and metadata, plus all four archived Java files. No unnecessary Git/GitHub, commit/branch/history, agent, review-pass or internal-workflow reference was found. PDF titles and subjects are neutral. Machine-readable final file sizes/hashes and metadata are in `test-results/final-artifacts.json`.

The answers directory contains exactly the six required deliverables. No duplicate directory, temporary export or operating-system metadata is included. No new dependency, framework or platform implementation was introduced. Changes remain local and uncommitted; nothing was pushed, merged or submitted.

# Historical records from earlier work

# Earlier lecture-style UML verification

The user's latest request supersedes the earlier comprehensive/formal UML presentation. This section describes the current deliverables. The older sections below are retained as a history of the first two passes; their page counts and presentation choices do not describe the current PDFs.

## Scope and preserved work

Only Q3.1 and Q3.2 were revised, together with their editable sources and diagram documentation. `answers/Q1.1.md`, `answers/Q1.2.zip`, `answers/Q2.md` and `answers/Q3.3.md` are byte-identical to commit `03d59ad`. Every working Java source is also byte-identical to that commit. The lecture archive is unchanged. The previous PDF/source versions can still be inspected in Git `03d59ad`; no history was rewritten. No push or submission was made.

No Java compilation or test rerun was needed for this diagram-only revision. The prior executed result of 27 passing tests remains recorded below; it is not presented as a new test run.

## Lecture review and modelling decisions

Before editing, the actual diagrams were freshly rendered from Archive.zip and visually inspected: Lecture 2 pp.6, 14, 17, 19–20; Lecture 3 pp.7, 9–12, 15, 25; Exercise 1 p.1. Lecture 3's agile/selective-detail advice now governs the amount of notation. The specification is consulted only for necessary syntax that the small sequence example does not explain.

Q3.1 uses bold class names in green boxes and bold interface headers in blue boxes. Compartments are rectangular, with left-aligned members. Visibility symbols have a following space. Package visibility is unspecified. Interface signatures omit visibility and void suffixes; the other void-returning operations also omit those suffixes. Value-returning operations retain their return types. Exact shown identifiers and parameter types were checked against original Git `1ca044d`.

All original fields are shown. Constructors are omitted under Exercise 1 p.1's explicit selective-detail guidance. The legacy main/rectTest demonstrations are not design operations and are omitted too. No static operation remains, so there is no incorrectly modelled instance version of a static method. The four correct generalisation/realisation relationships remain unchanged, including their solid/dashed line distinction and hollow triangular arrowheads. The lengthy legend and Git references have been removed.

Q3.2 is now one diagram on one sheet. It uses the yellow participant rectangles and orange loop appearance of Lecture 3 p.25. Timelines are continuous, following that lecture figure. The two opt fragments are necessary for scoring and timer-stop conditions; they follow the supplied UML specification §17.6.3.8 and §17.6.4.2. Necessary self-execution bars and call/reply semantics use §17.2.4.4 and §17.4.4 respectively. Synchronous calls remain synchronous. Several void returns are implicit. Compact rectangular annotations display direct field operations without inventing setter calls. There are no interaction-reference frames or separate helper diagrams.

The original Rectangle.intersects helper logic is summarised. Its inclusive range comparisons and intra-axis short-circuit evaluation remain explicit. Both axis initialisers execute in the original order. Crucially, the displayed second Y term remains `valueInRange(lhs.bottomRightY(), this.topLeftY, this.bottomRightY())`, preserving the original defect. The reply remains xOverlap && yOverlap. Helper-call expansion was removed as unnecessary implementation detail, rather than silently corrected.

Specific page-to-feature decisions are documented in `diagrams/lecture-style.md`. `diagrams/sequence-review.md` records the current fourteen-arrow audit. The prior two-sheet diagrams and their audit are retained in Git history.

## Exported-PDF verification

The current PDFs were generated using the existing PlantUML/CairoSVG/PyMuPDF workflow. No new dependency was added. `diagrams/render.py` now exports one page for each source. Its small text-formatting adjustments restore visibility spaces and match the lecture's upright bold interface header. Guard backgrounds stay inside their enclosing frame borders. The script also uses the lecture's continuous timeline style without changing any message arrowhead.

Both final PDFs were rendered at 180 dpi and visually inspected in full after the final layout change. The sequence was additionally inspected in three overlapping enlarged strips. Each of its ten synchronous calls and four explicit replies was traced from source to destination; all labels were checked against the original method receivers. The class diagram's four arrowheads and each compartment were checked against the lecture figures. The orange frames and their tab outlines are complete. Guard text is clear of timelines. No overlap, unreadable condition or clipped label was found.

| Final PDF | Pages | Page size | Text size |
| --- | ---: | --- | --- |
| Q3.1 | 1 | A4 landscape | Body approximately 14.7 pt; title approximately 12.8 pt |
| Q3.2 | 1 | A3 landscape | Message labels approximately 13.2 pt; title approximately 11.6 pt |

Automated checks confirmed that both PDFs reopen, all text falls within the page and no Git legend or em dash remains in the answer PDFs. Q3.1's exact four relationship statements were checked. Comparing the current sequence source with `03d59ad` confirms the same ten synchronous call labels and receiver pairs in the same order. All required boundary/gravity/scoring expressions are present in the final PDF. The answers directory still contains exactly the six requested deliverables.

The missing assessment PDFs remain unavailable, so any unspecified page-size or submission rule cannot be independently checked. The latest instruction explicitly permits selective detail; the omitted constructors/demonstrations and summarised collision helpers are deliberate choices under that instruction. Current changes remain uncommitted for review.

# Historical verification records from the first two passes


## Baseline, inspected before production edits

Repository: `/Users/joe/Desktop/Adv_CW1`. Original source commit: `1ca044d` (`ref code`), with preceding commit `3cc61f9`. All eight original Java files match that commit. Original versions remain independently accessible using, for example, `git show 1ca044d:src/Rectangle.java`. No commits were rewritten, no changes were pushed, and no submission was made. The user's pre-existing modified `.DS_Store` is left alone.

Read all original Java sources, `src/README.md`, `src/GameSetUp.txt`, the tracked resource inventory and PNG dimensions. The target directory initially contains configuration and image copies. Runtime configuration is 360 × 640, bird 34 × 24, gravity 1, pipe interval 1.5 s, frame rate 60, user boost 9. The original `src/pixmaps` files are available. No coursework-specific `AGENTS.md` was found in the workspace or ancestor directories.

Both `COMP5911_CW1_redacted.pdf` and `COMP5911 gradescope.pdf` are **missing**, including from the lecture archive. Marks, word limits, required comments, file formats and submission rules below therefore come from the user's pasted requirements, not independent verification against either PDF. The marks supplied are 15 + 25 + 15 + 20 + 20 + 5 = 100; limits are 250, 350 and 100 for Q1.1, Q2 and Q3.3 respectively. Lecture 1 p.10 requests integrity/ownership; assessment-specific AI-use rules and any redacted requirements remain unverified.

Environment: Temurin OpenJDK/Javac 21.0.11. The supplied `junit-platform-console-standalone-1.9.3.jar` includes JUnit 4, the Vintage engine, `CoreMatchers` and `MatcherAssert`. No Maven or Gradle was added. Temporary lecture extraction, dependency virtual environment, baseline builds and probes are outside the repository; their root is recorded for this session in `/tmp/adv-cw1-workpath`.

Original compilation, from repository root (with `TASK_TMP` set to that temporary root):

```sh
javac -cp src/junit-platform-console-standalone-1.9.3.jar src/*.java -d "$TASK_TMP/baseline/classes"
java -cp "$TASK_TMP/baseline/classes" Rectangle
java -cp "$TASK_TMP/baseline/classes" Sprite
```

Compilation succeeded, exit 0. Rectangle printed `Rectangle tests` / `test intersection pass`. Sprite printed `Test sprite` / `Sprite test pass` / `Sprite test fail`, exit 0. These are demonstrations, not assertion-based tests and not evidence of comprehensive correctness.

### Verified defects

1. **Vertical overlap is asymmetric.** For `box0 = new Rectangle(0, 0, 10, 10)` and `box1 = new Rectangle(0, 5, 10, 10)`, the original returns `false` for `box0.intersects(box1)` and `true` for the reverse. For `box1 = new Rectangle(0, 10, 10, 10)`, vertical edge contact also gives false/true. The second vertical range comparison uses `lhs.bottomRightY()` where the symmetric counterpart of the horizontal test is `lhs.topLeftY`. The original built-in containment test passes and does not reveal this.
2. **Sprite demonstration control flow.** A bare block after the successful `if` prints failure unconditionally. The demonstration also checks X only despite a `(5, -5)` shift; a broken Y update could pass.
3. **Off-screen pipe retention in original gameplay logic.** Source inspection shows `placePipes()` adds two pipes, `movePipes()` never removes them, `draw()` visits every retained pipe and only restart calls `pipes.clear()`. A temporary headless `BaselineProbe` constructed the original FlappyBird on Swing's event-dispatch thread using `App.parse()`, stopped both timers before callbacks, repeated 100 batches of `placePipes()` followed by 120 `movePipes()` calls per batch, then counted the list: **200 retained; 200 wholly off-screen (`bottomRightX() < 0`)**. This is controlled execution of the original methods, not an interactive endurance/frame-rate benchmark. Memory use and per-frame traversal grow with the number retained; actual latency/heap growth has not been profiled. This issue is documented for Q3.3, not changed for Q1.2.

### Testing weaknesses and design concerns

The original demonstrations supply one rectangle pair/one shift, no automated assertions, no negative collision case, no edge/gap checks or symmetry checks, and no Y assertion. Both are embedded in production classes. These are verified testing limitations, distinct from collision/control-flow defects.

FlappyBird combines Swing painting/events, physics, pipe creation, collisions, scoring and mutable game state. Direct access to package-visible rectangle coordinates and the concrete Sprite/Pipe types couples those concerns. This is a maintainability concern, not proof that an entire rewrite is required. Existing Drawable/Moveable interfaces and reusable Rectangle/Sprite hierarchy are useful. No quantitative SOLID/complexity score is claimed.

## Intended Q1.2 scope

Add separate JUnit 4 tests with fresh fixtures. Correct only the asymmetric vertical term and Sprite demonstration (both coordinates and an `else`). Preserve all public identifiers, original main/rectTest entry points, game logic, inclusive edge convention and source line endings. The automated suite is separate from production; retained demonstrations are explicitly not the regression suite. Both production edits change erroneous behaviour and are **bug fixes**, not behaviour-preserving refactorings. No unrelated refactoring is planned.

Further execution, packaging and diagram checks follow.

## Q1.2: regression evidence and final implementation

The two new classes were compiled with **unchanged original production sources** before applying fixes. The run discovered 27 JUnit 4 tests: 21 successful, 6 failed, 0 skipped, 0 aborted. Failures were `RectangleTest.corner`, `verticalEdge`, `partialVerticalOverlap`, `negativeCoordinates`, and `SpriteTest.shiftedIntersection`, `demonstrationOutput`. The unedited ConsoleLauncher output is retained in `test-results/before-fixes.txt`.

Production edits, each marked with a concise `Coursework Q1.2` comment:

- `Rectangle.intersects`: replace just the second Y comparison's `lhs.bottomRightY()` argument with `lhs.topLeftY`. Preserve `valueInRange`, inclusive bounds, X logic and all method signatures. This corrects asymmetric overlap/contact results.
- `Sprite.main`: check `topLeftY == -5` as well as X; replace the unconditional bare block with `else`. This corrects the demonstration's observable result. `shift` and `draw` are unchanged.
- Add `RectangleTest` (17 tests) and `SpriteTest` (10 tests), with class comments marking the entire additions. No JUnit dependency is introduced into production classes.

From `src/`, the actual final compilation and test commands were:

```sh
javac -cp junit-platform-console-standalone-1.9.3.jar *.java -d target
java -Djava.awt.headless=true -jar junit-platform-console-standalone-1.9.3.jar \
  --class-path target --scan-class-path --disable-ansi-colors --details=tree
java -cp target Rectangle
java -cp target Sprite
```

Compilation succeeded, exit 0. Tests were also run with explicit `--select-class RectangleTest --select-class SpriteTest` against the baseline; final class-path scanning discovers exactly the two new classes. Final results (actual output in `test-results/after-fixes.txt`):

| Measure | Before fixes | After fixes |
| --- | ---: | ---: |
| Tests found/started | 27 | 27 |
| Successful | 21 | 27 |
| Failed | 6 | 0 |
| Skipped | 0 | 0 |
| Aborted | 0 | 0 |

All tests run under JUnit Vintage. ConsoleLauncher also displays empty Jupiter/Platform containers because the supplied standalone JAR bundles them; no Jupiter tests or imports were added. The final test command exited 0. Original Rectangle demonstration still prints pass. Sprite now prints `Test sprite` and `Sprite test pass`, without the failure line.

### Q1.1 to Q1.2 coverage

| Written improvement | Executed test coverage |
| --- | --- |
| Separate automatic assertions and fresh fixtures | Both public test classes; JUnit 4 `@Before` and `@Test`, Hamcrest assertions |
| Overlap, containment, identical rectangles | `intersection`, `partialVerticalOverlap`, `partialHorizontalOverlap`, `containment`, `identicalRectangles` |
| Negative outcomes, one-unit gaps and screen coordinates | `separateHorizontally`, `separateVertically`, `negativeCoordinates` |
| Inclusive edges, corners, both operand orders | `horizontalEdge`, `verticalEdge`, `corner`; `checkIntersection` checks both directions for every collision scenario |
| Creation, bottom-right positions, inclusive range and string conversion | `creation`, `bottomRightCorner`, `rangeInside`, `rangeBounds`, `rangeOutside`, `stringConversion` |
| Both shift coordinates, either sign, zero, each axis and repeated calls | `shift`, `oppositeShift`, `zeroShift`, `horizontalShift`, `verticalShift`, `repeatedShift`; common helper also checks dimensions |
| Inherited collision after movement | `shiftedIntersection` checks separated/overlapping positions and both operand orders |
| Drawing correctness without external images/window | `drawing` asserts scaled red image pixels at shifted bounds and transparent pixels just outside each edge |
| Incorrect console failure message | `demonstrationOutput`, capturing output with restoration in `finally` |

Tests assume ordinary, non-overflowing integer geometry and non-negative sizes. Negative *positions* and movement are valid cases. The starter specifies no validation policy for negative sizes, null rectangles or arithmetic overflow; Q1.2 does not invent one. These tests are not a proof for every input or a full game integration/usability test.

## Diagram generation and review

Source of modelled application behaviour: **original Git `1ca044d`**, whose eight Java files were read before editing. Only Rectangle/Sprite production files differ afterwards, and their declared members remain unchanged. No hypothetical Platform/Bird/strategy classes appear in the class diagram.

- `diagrams/Q3.1.puml` contains exactly Rectangle, Drawable, Moveable, Sprite and Pipe. Every declared field, constructor and method has been checked against the original. Package-visible fields and Pipe constructor use `~`; `img` and `valueInRange` use `#`. Static test/main operations are underlined. Inherited members are not duplicated. Public classifier visibility and Pipe's package visibility are explained in the legend. Interface stereotyping and empty-attribute-compartment suppression match the lecture example.
- `diagrams/Q3.2.puml` produces two linked sheets within **one Q3.2 PDF**: the timer callback/move overview and the original collision call expansion. The overview follows `actionPerformed -> move -> moveBird -> movePipes -> repaint -> conditional timer stops`. It shows shift, top clamp, strict lower-bound check, gravity after shifting, per-pipe shift, collision and half-point scoring, with no early break. Direct field access/arithmetic are notes. Pipe creation and paint delivery remain outside this interaction.
- The expansion shows inherited Rectangle methods executing on the bird/pipe lifelines. It retains both `||` short-circuits, the original defective second Y term, repeated `bottomRightY()` calls and argument-evaluation order. The Y initialiser still executes when X overlap is false. `valueInRange` is summarised with its actual expression; it makes no additional method calls. Diagram result labels are explained as labels, not invented Java locals.

No system PlantUML, Graphviz, Poppler or Python PDF packages were initially available. A pinned PlantUML 1.2024.8 JAR was downloaded to the temporary directory, and Python generation packages installed only in its virtual environment. PlantUML's built-in **Smetana** class layout avoids Graphviz. SVGs are converted by CairoSVG 2.9.1 using installed Homebrew Cairo, placed as vectors on A3 pages using PyMuPDF, then rendered to PNG for inspection. These are generation dependencies, not Java/game dependencies. No Maven/Gradle or generation binaries were added to the repository.

An initial PyMuPDF SVG conversion lost dash patterns/text decoration; initial guard labels also exposed PlantUML bracket/link interpretation. Those exports were rejected. The final path uses CairoSVG, correct PlantUML guard syntax and explicit vector underlines generated from SVG `text-decoration`. The first-pass exports were rendered and visually inspected, but that review missed the guard/activation crossings later identified by the independent audit of `2616fe9`. That earlier inspection was insufficient. The focused revision below corrects those crossings and verifies the final PDF. Automated text-bound checks find no text outside any page. Final minimum font sizes are approximately 15 pt for Q3.1, 10.3 pt for Q3.2 sheet 1 and 11.5 pt for Q3.2 sheet 2, on their native A3 pages. View/print Q3.2 at its native size or zoom; no single-page or page-size rule can be checked without the assessment documents.

Rebuild the PDFs, from the repository root, with the actual session environment:

```sh
TASK_TMP=$(cat /tmp/adv-cw1-workpath)
DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib \
  "$TASK_TMP/venv/bin/python" supporting/diagrams/render.py "$TASK_TMP/plantuml.jar"
```

For a later session, install `cairosvg` and `pymupdf` into an isolated Python environment, obtain the same PlantUML JAR, and run `python supporting/diagrams/render.py /path/to/plantuml.jar`. The script creates its SVG intermediates outside `answers/`.

## Written answers and requirement status

Whitespace-delimited word counts on the complete files, with no separate headings or reference lists in those answers:

| Deliverable | Marks supplied | Maximum words supplied | Actual words |
| --- | ---: | ---: | ---: |
| Q1.1.md | 15 | 250 | 246 |
| Q1.2.zip | 25 | — | — |
| Q2.md | 15 | 350 | 322 |
| Q3.1.pdf | 20 | — | — |
| Q3.2.pdf | 20 | — | — |
| Q3.3.md | 5 | 100 | 96 |

All six questions have draft deliverables. Q1.1's promised improvements map to the executed tests above. Q2 is solely a written proposal: Strategy roles and landing/riding/flight transitions are described using the original identifiers; no platform game code was added. Q3.3 evaluates the original code and selects the supplied **Adequate** classification using verified defects and qualified maintainability/resource concerns. Lecture provenance is separate from the standalone written answers. Wording uses British English; all counts are below the supplied limits.

## Packaging and repository checks

`answers/Q1.2.zip` was created with Python's ZIP_DEFLATED mode and checked with `ZipFile.testzip()`. It contains exactly these four source files at the archive root:

```text
Rectangle.java
Sprite.java
RectangleTest.java
SpriteTest.java
```

Every archived file is byte-identical to its working `src/` counterpart. Comparing the original commit with working Java files confirms exactly two modified production sources and two additions; the other six original Java files are unchanged. The ZIP contains no unchanged sources, binaries, libraries, resources or lectures. A clean temporary extraction of the ZIP was combined with the six unchanged production files recovered directly from Git `1ca044d`. It compiled successfully (exit 0) with the supplied JUnit library; executing the extracted submission tests discovered 27 tests, all 27 passed, with 0 failed/skipped/aborted. This separately verifies the packaged source, rather than relying on existing compiled classes.

`answers/` contains exactly the six required filenames and no directories or intermediates. Q3.1.pdf is one landscape A3 page; Q3.2.pdf is two portrait A3 pages. Both reopen as PDFs with selectable text. Editable sources and the reproducible rendering script remain under `supporting/diagrams/`; actual before/after test output remains under `supporting/test-results/`.

The original production files retain CRLF endings. Plain `git diff --check` treats those CR characters as trailing whitespace on changed lines; `git -c core.whitespace=cr-at-eol diff --check -- src/Rectangle.java src/Sprite.java` passes. New text files were also checked for actual trailing spaces. Review of the source diff shows only the two commented bug corrections; no game-loop, naming, resource, configuration or platform implementation changes. Generated `.class` files are build outputs and were removed after verification, leaving the original target resources intact.

`Archive.zip` is byte-identical to its tracked original (SHA-256 `d6bd6e35bedc2c725000dbf9cefc1c96692426a47b9a4dbeb0065b5e4642adc1`). No original lecture or assessment document was modified or deleted. The first pass left Finder metadata alone. The subsequent audit explicitly requested its removal: all four `.DS_Store` entries have now been removed from Git’s index, with their deletion changes staged for review. Disk copies were deleted too; any copies Finder recreates are covered by the new root `.gitignore` rule. The user also authorised removal of the redundant expanded `answers/Q1.2/` directory; each copy was confirmed byte-identical to the ZIP and working source before removal.

## Review required / limitations

1. Review and understand these AI-assisted drafts before using them; verify the actual assessment/Gradescope documents, AI-use/declaration rules, marks/word limits and any redacted requirements. Their absence is the only reason assessment compliance cannot be independently certified.
2. Confirm that the two-sheet Q3.2 PDF and A3 page sizes meet any otherwise unavailable submission rules.
3. Inclusive edge contact is retained from the original range/X conventions. A different gameplay collision contract would require a separate justified change.
4. The off-screen pipe issue is deliberately left in game code: Q1.2 is restricted to the specified testing/correctness work. Q3.3 reports its effect without claiming measured slowdown. No interactive game endurance, cross-platform packaging or commercial deployment test was performed.
5. Original source history is intact. The first pass is committed as `2616fe9`; the focused refinement remains uncommitted for review. Nothing has been pushed, merged or submitted to Gradescope.


## Focused refinement after independent audit of 2616fe9

This revision follows the supplied audit without redoing the Java work. All Java sources are byte-identical to `2616fe9`; Q1.2.zip is also byte-identical. The revised prose avoids three-part comma lists and contains no em dashes. Numeric coordinates and Java parameter lists retain their required commas because these are technical syntax, not prose lists. The class-diagram legend was rephrased to follow the same preference; its five classifiers and all four relationships are unchanged.

Q1.1 opens with an explicit recommendation for separate JUnit 4 regression tests. It retains the concrete asymmetric-overlap example. The Four As remain explicitly named, with evidence of implemented coverage. Its final count is 246 words against the supplied 250-word limit.

Q2 opens with the overall platform/Strategy recommendation. The proposed names placePlatforms(), movePlatforms() and platformVelocityX are related directly to the original identifiers. Bird.setBehaviour(...) follows GameCharacter.setWeapon(...); behaviour.move(this) follows weapon.use(). Explicit calls choose the riding or flying implementation. Riding changes X by the platform displacement. Flight keeps the resulting X. Carrying the bird beyond the left boundary ends the proposed game. Landing still requires downward relative movement with a crossing from above. Take-off clears support before applying the user boost; loss of support restores flight. The proposed game is not implemented. The final answer is 322 words against 350.

Q3.3 retains Adequate and evaluates the original code. Coupling is explained through dependence on sprite representation; cohesion is explained through mixed purposes within FlappyBird. The final answer is 96 words against 100.

Lecture material was rechecked from the original temporary Archive.zip extraction: Lecture 3 p.25 and the UML standard's execution/message/guard sections, including PDF pp.633–634 on interaction references; Lecture 4 p.12 for the Four As; Lecture 7 pp.15–18 for setWeapon/use and Strategy; Lecture 11 p.4 for coupling and cohesion. These were compared with the changed answers and editable UML. Lecture figures and relevant UML notation pages were rendered again for visual review. No new dependency or framework was added.

### Final sequence-diagram corrections

The page-1 reference now names RectangleIntersects(lhs = pipe). Sheet 2 is an sd RectangleIntersects(lhs: Rectangle) frame with only bird and pipe. The duplicated incoming intersects call and external reply were removed from that sheet. The caller and final return remain on sheet 1. The internal result is shown as a note on sheet 2. This resolves the scope mismatch without inventing a method or losing the result expression.

Guard labels are rendered in an opaque final SVG layer with clear margins, leaving no lifeline or activation edge through the condition text. The reference frame itself is opaque. Shorter side notes reduce the excessive horizontal space, improving the fitted text size. Original method receivers and execution order are unchanged. Comparing ordered message statements with `2616fe9` confirms all 20 overview arrows are identical, while all 18 internal bird/pipe arrows are identical. Only the external duplication on sheet 2 is removed.

Both final PDFs were rendered at 144 dpi. Every Q3.2 connector was inspected in large overlapping page strips, following source to arrowhead and matching execution bar. All guard labels were checked separately. The checklist is retained in `diagrams/sequence-review.md`. Q3.1 still contains the same declared members and relationships; static underlines remain visible. No clipping or unreadable guard was found in the final exported PDFs.

### Repeated compilation and test execution

From the repository root, with TASK_TMP pointing to the existing temporary workspace:

```sh
javac -cp src/junit-platform-console-standalone-1.9.3.jar src/*.java \
  -d "$TASK_TMP/refinement/classes"
java -Djava.awt.headless=true \
  -jar src/junit-platform-console-standalone-1.9.3.jar \
  --class-path "$TASK_TMP/refinement/classes" --scan-class-path \
  --disable-ansi-colors --details=tree
```

Compilation exited 0. The test run exited 0 and discovered 27 tests. All 27 passed; none failed, skipped or aborted. Output is retained in `test-results/refinement.txt`. Temporary compilation leaves the repository's target resources untouched. The prior red/green evidence is retained; there was no reason to rerun or alter the original baseline tests in this revision.

The final ZIP integrity check succeeds. It still contains exactly Rectangle.java, Sprite.java, RectangleTest.java and SpriteTest.java, each byte-identical to src. The answers directory has exactly the six requested deliverables. Git ignore matching was checked for all four paths. Finder recreated two metadata files during review, so the four tracked entries were explicitly removed using `git rm --cached`; the recreated disk copies were also deleted. Future copies are ignored. Nothing was pushed, merged or submitted. Missing assessment PDFs and unverified AI-use rules remain the review limitations; the A3/two-sheet format still needs checking against those documents.
