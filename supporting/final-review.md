# Final review and assessment compliance matrix

Review date: 3 December 2026. This is an evidence-based assessment of the six local deliverables. It does not predict marks or certify academic-integrity permission.

## Authoritative documents and limits of verification

Both previously unavailable documents were located outside the repository:

- `/Users/joe/Downloads/CW1/COMP5911_CW1_redacted.pdf`: four pages, all rendered and visually read. Its text extraction has a damaged character mapping, so the readable page images were used for requirements.
- `/Users/joe/Downloads/COMP5911 gradescope.pdf`: five-page submission snapshot dated 2 December 2026. All pages were rendered and inspected; requirements appear on pages 3–5.

The brief confirms the deadline date of 3 December 2026 and the three marking criteria: correctness, clarity/relevance and completeness. Page 2 requires an overall answer in the opening sentence, connected paragraphs, readable UML in PDF and comments identifying code changes. Excess words are not marked. It also states minimum written-English criteria. Pages 3–4 confirm the questions and limits below. The Gradescope snapshot confirms the individual marks, text fields and source-ZIP requirement. Its diagram fields accept PDF, alongside image formats; PDF also satisfies the brief.

The copy of the brief has substantial blacked-out sections. Their contents were not recovered or inferred. No visible text establishes the permitted scope of AI assistance or an exact declaration requirement. The student must check the unredacted brief and Minerva for these requirements before submission. Lecture 1 p.10's integrity/ownership expectation remains relevant. No existing attribution or declaration was removed.

No maximum diagram page size or upload-size cap is visible in either document. Both diagrams are single-page PDFs with selectable text. The printed Gradescope snapshot was reviewed; the live portal was not operated. Nothing has been submitted.

## Overall outcome

| Question | Marks | Format / limit | Final finding |
| --- | ---: | --- | --- |
| Q1.1 | 15 | Written discussion, 250 words | Technically supported; coverage paragraph made more connected; 232 words |
| Q1.2 | 25 | ZIP of added/modified Java classes | Unchanged implementation passes all 27 tests; clean ZIP reconstruction passes too |
| Q2 | 15 | Written design discussion, 350 words | Covers platform changes and concrete Strategy roles; update ordering clarified; 305 words |
| Q3.1 | 20 | UML diagram, PDF | Five required types and all four correct relationships; retained unchanged |
| Q3.2 | 20 | UML sequence diagram, PDF | Single-page lecture style retained; helper note shortened and execution boundaries clarified |
| Q3.3 | 5 | Original-code recommendation, 100 words | Adequate remains defensible; justification connected and specific; 86 words |

The mark allocations sum to 100. These are published question weights, not an invented detailed rubric. Technical acceptance checks are complete. Final student review and verification of redacted university requirements remain necessary.

## Q1.1: existing tests and improvements

**Actual question:** “Sprite and Rectangle contain test methods, discuss these and describe how it should be improved.” Brief p.3; Gradescope p.3. **15 marks; maximum 250 words.** Deliverable: `answers/Q1.1.md`.

| Requirement | Where addressed | Evidence / judgement |
| --- | --- | --- |
| Discuss Rectangle's existing test | Paragraph 2 | rectTest prints one intersecting/containment case; no assertions or reversed operands |
| Explain the actual overlap defect | Paragraph 2's concrete rectangle pair | Original execution returns false/true in opposite directions; the second Y comparison uses the wrong endpoint |
| Explain why the original case misses it | Containment example discussion | Original rectTest still prints pass; the original test does not reverse the operands |
| Discuss Sprite's test specifically | Paragraph 3 | main shifts by (5, -5), checks only X and has a bare block instead of else |
| Explain manual-test weaknesses | Opening and paragraphs 2–3 | Printed output does not provide assertion-based failure; Sprite can print contradictory outcomes while exiting normally |
| Use taught testing methodology | Paragraph 4 | Four As explicitly named; fixtures separate arrangement from execution/assertion |
| Meaningful normal/negative/boundary coverage | Paragraph 4 | Each proposed family maps to executed tests below |
| Repeatable regression testing and separation | Opening and final paragraph | Separate JUnit classes; retained demonstration entry points are not the automated suite |

**Correctness:** Every claim was compared with original Rectangle/Sprite and reproduced where applicable. The answer does not mislabel the production fixes as behaviour-preserving refactoring. **Clarity/relevance:** The opening gives the recommendation; the former succession of short coverage statements is now connected prose. **Completeness:** Both classes are discussed with specific defects and proposed improvements. Final count is 232 words, leaving an 18-word margin.

Lectures consulted directly: Lecture 4 pp.5, 9, 12, 14, 18; Lecture 5 p.13; Lecture 6 pp.4, 7. Actual nested-archive examples were reopened: MoneyTest, the JUnit 4 CarTest/CustomerTest/RentalTest and lecture_05_demo's fixture-based CarTest.

**Changes:** prose consolidation and reduced repetition only. **Further action:** none technically; the student's academic-integrity review applies.

## Q1.2: implementation and submission ZIP

**Actual question:** “Extend the provided codebase so it implements the improved testing functionality you described in 1.1.” Brief p.3; Gradescope p.3. **25 marks; source code of every class added or modified, in a ZIP.** Deliverable: `answers/Q1.2.zip`.

Every line of the two new test classes was read. Every changed production line was compared with the original. The original downloaded starter at `/Users/joe/Downloads/CW1/COMP5911_CourseWork_code_26.zip` was independently extracted; all eight Java sources and the supplied JUnit JAR are byte-identical to the preserved original repository versions.

| Requirement / promised improvement | Implementation and evidence |
| --- | --- |
| Correct vertical overlap and preserve inclusive contact | Rectangle's second Y term now uses lhs.topLeftY; valueInRange and X logic remain unchanged |
| Correct Sprite demonstration | main checks X and Y; else removes the unconditional failure output |
| Cover creation and geometry helpers | RectangleTest.creation, bottomRightCorner, rangeInside, rangeBounds, rangeOutside, stringConversion |
| Cover positive intersection cases | intersection, partialVerticalOverlap, partialHorizontalOverlap, containment, identicalRectangles |
| Cover negative results and one-unit gaps | separateHorizontally, separateVertically, negativeCoordinates |
| Cover contact boundaries | horizontalEdge, verticalEdge, corner |
| Check symmetry | checkIntersection asserts both orders for every intersection scenario |
| Cover Sprite movement | shift, oppositeShift, horizontalShift, verticalShift, zeroShift, repeatedShift |
| Check both coordinates and preserved dimensions | checkPosition asserts X/Y and width/height after movement; repeatedShift also checks derived corners |
| Cover inheritance and drawing | shiftedIntersection checks before/after collision and both orders; drawing checks actual pixels at shifted/scaled bounds |
| Catch contradictory console output | demonstrationOutput captures the full expected output |
| Independent, repeatable fixtures | @Before creates a fresh object; no test relies on another's state or ordering |
| Release or restore resources | Graphics disposed in finally; System.out restored and captured PrintStream closed in finally |
| Highlight coursework changes | Production corrections have local comments; each added class is identified as a Q1.2 addition |

**Style comparison:** The actual JUnit 4 exercise-3 classes use public TypeTest classes and public void @Test methods. Their concise names include creation and changePriceCode. They use static Hamcrest imports, including is and sameInstance. The coursework follows this form. MoneyTest and lecture_05_demo use Jupiter fixtures; the coursework correctly adapts that fixture idea to JUnit 4 @Before under the supplied README. Four-space indentation and declaration-line braces retain starter consistency despite two-space indentation in some lecture files. Identifiers such as box0 and topLeftX are preserved. No new framework or advanced language feature is introduced.

**Independent results, Java 21.0.11:**

| Build under test | Compile exit | Discovered | Executed | Passed | Failed | Skipped | Aborted | Test exit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Unchanged downloaded starter plus new tests | 0 | 27 | 27 | 21 | 6 | 0 | 0 | 1 |
| Corrected working sources | 0 | 27 | 27 | 27 | 0 | 0 | 0 | 0 |
| Clean starter overwritten only by final ZIP | 0 | 27 | 27 | 27 | 0 | 0 | 0 | 0 |

The six original-code failures are RectangleTest.corner, verticalEdge, partialVerticalOverlap, negativeCoordinates, plus SpriteTest.shiftedIntersection and demonstrationOutput. They are expected counterfactual failures, not unresolved failures in the final submission. Logs are `test-results/final-original.txt`, `final-corrected.txt`, `final-zip.txt`; counts and exits are also in `final-summary.json`.

Compilation follows the README's `javac -cp junit-platform-console-standalone-1.9.3.jar *.java -d target` approach in each temporary src directory. Tests use the supplied ConsoleLauncher with `--class-path target --scan-class-path`. These clean projects include the original resources; no existing compiled class can mask a missing source.

**ZIP:** Integrity succeeds. Exactly Rectangle.java, Sprite.java, RectangleTest.java and SpriteTest.java occur at its root. Each archived source is byte-identical to src. No dependency, unchanged source or compiled file is included. The ZIP and all working Java files remain unchanged during this final review.

**Correctness:** Supported by both independent execution and source inspection. **Clarity/relevance:** Straightforward per-class JUnit tests align with the lecture examples. **Completeness:** All improvements promised by final Q1.1 are implemented. Zero-sized/invalid rectangles, null inputs and integer overflow have no specified coursework contract; adding validation or unrelated tests would expand scope. No new test is justified by this review. Unit tests do not establish whole-game or commercial readiness.

**Changes / further action:** None to Java or ZIP; no further technical action required.

## Q2: platform game and multiple bird behaviours

**Actual question:** “It is suggested that the code could be extended to make a platform game, in which in place of pipes there would be horizontal platforms moving right to left. If the bird lands on a platform it will move with it until the bird flies off again. Discuss the changes you would make to achieve this. Can a means of allowing the Bird to have multiple behaviours be implemented, name any design patterns you would use to achieve this.” Brief p.3; Gradescope p.3. **15 marks; 350 words; discussion only.** Deliverable: `answers/Q2.md`.

| Requirement | Where addressed / technical check |
| --- | --- |
| Replace pipes with horizontal platforms | Paragraph 2's proposed Platform subclass; platform-specific creation/movement names are mapped to existing identifiers |
| Reuse existing abstractions | Rectangle/Sprite functionality and Drawable/Moveable contracts are retained |
| Encapsulate bird state | Proposed Bird owns birdVelocityY and its supporting-platform reference |
| Coherent update order | Save bounds; move platforms; update Bird once through its current strategy; then resolve contacts |
| Landing versus other contacts | Downward relative movement plus horizontal overlap and a bottom/top crossing from above |
| Account for original collision defect | Only unresolved non-support contacts use the corrected intersects from Q1.2 |
| Carry the bird without duplicate motion | Actual platform displacement applied once; no independent gravity displacement while riding |
| Change mode after landing | Riding strategy selected for the next update, avoiding a second movement within the landing frame |
| Take-off and loss of support | Clear support/apply negative userBoost; select FlyingBehaviour on take-off or support loss |
| Horizontal and vertical bounds | Left-boundary game-over rule; flight keeps current X; original upper/lower vertical checks remain. Rightward drift is not introduced by either behaviour |
| Resource/scoring adjustments | Remove fully off-screen platforms after contacts; replace paired-pipe passed/half-point policy with platform scoring |
| Concrete Strategy roles | Bird context; BirdBehaviour interface; FlyingBehaviour/RidingBehaviour implementations |
| Concrete selection/delegation | setBehaviour(...) follows setWeapon(...); behaviour.move(this) follows weapon.use() |
| Practical SOLID relevance | Abstraction dependency, adding movement implementations and separating Swing from bird-rule changes are linked to DIP/OCP/SRP |

Lecture 7 pp.15–18 were reopened, including GameCharacter's setWeapon and the delegated weapon.use call. Lecture 9 pp.9, 14, 18 supplies SRP and DIP. Lecture 10's OCP explanation was rechecked; no unnecessary pattern was introduced.

**Correctness:** The update runs the current strategy once, followed by contact resolution; switching strategy affects the next update. Landing/support contacts are not then processed as fatal collisions. **Clarity/relevance:** Proposed identifiers are explicitly distinguished from existing ones. **Completeness:** Both parts of the question are developed, including boundaries and support loss. No platform implementation was added. Final count: 305 words, a 45-word margin.

**Changes:** Clarified single-update ordering and corrected collision reuse; made next-update strategy selection explicit; connected the separation argument to SRP. These resolve design ambiguity rather than repair Java behaviour. The chosen left-boundary game-over policy is a proposed design decision, not an existing rule or an assessment mandate. A detailed numerical scoring scheme is intentionally outside this short design discussion. **Further action:** no required technical change.

## Q3.1: class diagram

**Actual question:** “Produce a UML class diagram of the Rectangle, Drawable, Moveable, Sprite, Pipe.” Brief p.3; Gradescope p.4. **20 marks; UML PDF.** Deliverable: `answers/Q3.1.pdf`.

The green/blue PDF is unchanged, byte for byte. All included members were checked against the original source:

| Type | Included declarations / check |
| --- | --- |
| Rectangle | Four package-access int fields left without a visibility marker; public bottomRightX/Y return int; protected valueInRange(value, min, max) takes three ints and returns boolean; public intersects(lhs: Rectangle) returns boolean; public toString returns String |
| Drawable | Interface stereotype and draw(g: Graphics); public/abstract/void are implicit in the selected lecture notation |
| Moveable | Interface stereotype and shift(delX: int, delY: int), matching the exact source spelling |
| Sprite | Protected img: Image; public draw and shift with exact parameters; inherited geometry not repeated |
| Pipe | Package-access passed: boolean = false without a visibility marker; public toString override returning String |

Each connector was followed individually in the high-resolution exported PDF: Sprite to Rectangle is solid; Pipe to Sprite is solid; Sprite to Drawable is dashed; Sprite to Moveable is dashed. Every hollow triangle points to the relevant superclass/interface. No connector touches an unrelated box; no ownership relationship is introduced.

Lecture 2's relationship/interface examples were consulted alongside Lecture 3 pp.7, 9–12, 15. Exercise 1 p.1 expressly allows selective design detail, including omission of constructors. Constructors and demonstration methods do not explain this hierarchy and can remain omitted. All fields and useful operations are still represented; no hypothetical Bird/Platform appears. No static method remains to be misrepresented as an instance method. Visibility spacing and absence of void suffixes follow the selected lecture examples.

**Correctness:** All displayed declarations and relationships match the source. **Clarity/relevance:** Bold names and plain compartments match the actual lecture figures. **Completeness:** The required design is sufficiently represented under the teaching's selective-detail guidance. No official requirement demands an exhaustive API inventory. **Changes / further action:** none. The omission is a reasoned modelling choice, not a guarantee about an individual marker's preference.

## Q3.2: sequence diagram

**Actual question:** “Produce a UML sequence diagram showing what happens when the main game loop object calls the move method of FlappyBird.” Brief p.3; Gradescope p.4. **20 marks; UML PDF.** Deliverable: `answers/Q3.2.pdf`.

| Required execution | Final representation |
| --- | --- |
| Timer callback and move | gameLoop sends actionPerformed(e) to the existing FlappyBird panel, which self-calls move |
| Bird before pipes | moveBird self-call precedes movePipes |
| Bird movement and boundaries | shift(0, birdVelocityY), then explicit top clamp and strict lower test in the field annotation |
| Gravity | birdVelocityY += props.gravity follows movement/boundary checks |
| Pipe iteration | Orange loop over Pipe pipe : pipes |
| Per-pipe movement/collision | shift(pipeVelocityX, 0) targets pipe; intersects(pipe) targets bird |
| Original helper behaviour | Short note retains the original Y-overlap defect; return is xOverlap && yOverlap |
| Collision consequence | If true was returned, gameOver = true, shown as a field update rather than a setter |
| Independent scoring | opt uses the exact !pipe.passed and bird/pipe bound condition; score += 0.5 and pipe.passed = true |
| No invented early exit | Scoring and subsequent iterations remain possible after gameOver is set |
| Completion before repaint | Explicit dashed self-replies end movePipes and move, with bars ending before repaint |
| Callback completion | Callback execution remains active through placePipeTimer.stop then gameLoop.stop under gameOver |

**Refinements:** The five-line helper annotation was excessive for the question; it is now two short lines. Thin dashed lifelines distinguish object existence from the yellow execution bars. Explicit self-replies clarify moveBird and the enclosing executions. The same participants were reordered so the pipe-loop frame excludes the timers, while the final opt covers only the panel and its two timers. No actual call, receiver, parameter or field condition was changed.

All 17 arrows were traced individually in the exported PDF: ten synchronous calls and seven explicit replies. Their audit is in `diagrams/sequence-review.md`. Both PDFs were rendered at 180 dpi. Q3.2 was additionally examined in three overlapping enlarged strips. Activation boundaries, labels and complete orange borders are visible; no condition is crossed by a timeline. Its layout remains one readable A3 landscape page. The game participant is a diagram role for the existing FlappyBird callback receiver, not an invented runtime object or Java variable.

Lecture 3 p.25 remains the visual reference. Lecture 3 p.7 and Exercise 1 p.1 justify summarising helper internals. The supplied UML specification supports dashed lifelines (PDF p.638), nested execution bars (p.611), synchronous/reply semantics (p.619) and guard notation (p.627). Additional syntax is limited to what this callback path needs. The collision defect is acknowledged rather than silently corrected; no helper expansion or separate interaction is needed.

**Correctness:** Source-traced callback semantics are preserved. **Clarity/relevance:** The intersection summary is shorter and execution boundaries are unambiguous. **Completeness:** The full move path and necessary callback context are covered. **Further action:** no technical action required.

## Q3.3: original-code deployment readiness

**Actual question:** “A software company is considering commercializing the game and requests a recommendation from you of the software’s readiness for deployment, the available options are:” Excellent, could be deployed immediately; Good, can be deployed after some work on the code; Adequate, will need substantial improvements before it can be deployed; Poor, the code is a prototype and will have to be rewritten. “Your answer should relate to the provided code and not to the code you have changed. Explain your answer.” Brief pp.3–4; Gradescope p.5. **5 marks; maximum 100 words.** Deliverable: `answers/Q3.3.md`.

| Requirement | Evidence in the answer / verification |
| --- | --- |
| Choose and justify a supplied category | Adequate is the opening sentence; reusable geometry/sprites explain why a rewrite is not asserted |
| Original-code correctness/testing | Asymmetric collisions and misleading console checks verified against the original starter |
| Resource use | Original placePipes adds objects; movePipes/draw retain and revisit them; only restart clears the collection |
| Coupling versus cohesion | Direct field dependence is distinguished from combining presentation and gameplay purposes |
| Consequence and improvement | Tests for fixes, improved resource management and separation are tied to maintainability |

The original methods were independently exercised with timers stopped on Swing's EDT. After 100 controlled placement/movement batches, 200 pipes remained and all 200 were wholly off-screen. This establishes retention in that exercise; it is not a measured frame-rate/heap benchmark. Lecture 5 p.21 cautions against unmeasured performance conclusions. Lecture 11 p.4 gives the coupling/cohesion definitions; Lectures 9–12 provide the design context.

**Correctness:** Refers to original defects even though Q1.2 now fixes some of them. **Clarity/relevance:** Related findings are joined into an argument for further work. **Completeness:** Covers correctness and maintainability without asserting an entire rewrite. **Changes:** Connected the prose and removed repetitive fragments; retained Adequate and its evidence. Final count: 86 words, a 14-word margin. **Further action:** no required technical change; the classification is a justified recommendation, not a measured commercial certification.

## Final presentation and delivery checks

All three complete written answers were reread after edits. Word counts are whitespace-delimited and include all answer text; no separate heading/reference list consumes the limits. British spelling is retained. No em dash or three-part comma-list phrasing was introduced in the prose; commas required by coordinates and method signatures are technical syntax.

The submission text, PDF labels and PDF metadata were checked for Git/GitHub references, commit identifiers, review-pass language, agent names and links to internal supporting records. All four archived Java files were scanned too. No unnecessary development-workflow reference was found. Required original attribution and coursework-change comments remain.

The final answers directory contains exactly Q1.1.md, Q1.2.zip, Q2.md, Q3.1.pdf, Q3.2.pdf and Q3.3.md. Editable sources and evidence remain under supporting. No duplicate expanded archive or temporary image is included. The live submission is left to the student after confirming the unredacted policy requirements.
