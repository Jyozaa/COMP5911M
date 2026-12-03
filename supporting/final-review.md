# Final review and assessment compliance

## Current Q1.2 comment-only revision

Baseline: 928d6f9888effbb58c6e5912e1d84dc584ed313e. RectangleTest.java now has exactly 19 short // comments and SpriteTest.java exactly 11, one immediately above every @Test. All previous comments were removed. No class/fixture/helper/body comment, Javadoc, block comment or em dash remains. Java-aware comparison proves every non-comment character and all other blank lines unchanged, including assertions and formatting. Original production sources and the five other answers remain byte-identical.

The two-source ZIP was regenerated and independently extracted into the original starter. All compiled Java source bytes match the working project. Compilation succeeds; 30 tests execute with 23 passes and precisely the seven known original-code failures, with no skipped, aborted or unexpected tests. answers/Q1.2 and metadata were removed; answers/ contains exactly the six deliverables. Current source and ZIP hashes are in [comments-summary.json](test-results/comments-summary.json); [execution log](test-results/comments-tests.txt) and [verification details](verification.md) record the checks. Older raw source/ZIP hashes are historical snapshots; existing UML verification still applies to unchanged PDFs.


The testing-only clarification below was reviewed against baseline `259e8cd5de0583524c217079022867a2853cb791` (`temp`). HEAD matched that commit and the working tree was clean before this work. No push, merge or submission was performed.

## Current Q3.2 layout-only refinement

This layout pass used baseline 99e40b61 with a clean working tree. Only Q3.2 and its supporting layout/verification documents changed. All five other answers and every Java source are byte-identical to that baseline. Earlier Java execution results below are reused for those identical inputs; no Java build or submission ZIP was regenerated in this pass.

## Lecturer clarification and final decision

The [separate lecturer-Q&A record](lecturer-clarifications.md) quotes the user-supplied discussion-board statements. Original bugs may remain and tests may fail; no bonus is awarded for fixes. Main methods are optional. Conditional/loop components may be used where needed. No post URL/date/identifier was supplied or invented.

Following the user's preference, Rectangle.java and Sprite.java are restored exactly to the verified starter. All executable test text is unchanged; only per-test comments have been revised as recorded above. The submission contains only the two added test classes. Known failures expose original bugs and are permitted by the clarification; there are no unexpected failures. Previous corrected-code results are historical or explicitly temporary diagnostic evidence.

## Requirements and source hierarchy

The original four-page `/Users/joe/Downloads/CW1/COMP5911_CW1_redacted.pdf` was reopened, rendered and visually read. Its character mapping damages text extraction, so requirements were read from page images. The five-page `/Users/joe/Downloads/COMP5911 gradescope.pdf` was reopened; its question/upload requirements on pages 3–5 were checked.

The brief gives correctness, clarity/relevance and completeness as criteria (page 2). It requires an overall recommendation first, connected paragraphs, legible UML PDFs and code comments identifying changes. Pages 3–4 give the questions/limits below. Excess words are not marked. Gradescope confirms the mark allocations and asks for the source of all added/modified classes in Q1.2's ZIP. PDF is accepted for each diagram. No visible page-size/upload cap is specified.

The brief contains blacked-out sections. They were not recovered or guessed. Any academic-integrity permission or declaration rule hidden there remains unverified; the student should check the unredacted university instructions. This is a source limitation, not an inferred additional approval workflow. The live submission portal was not used.

The previous completeness review freshly extracted Archive.zip to a temporary directory. All 12 nested ZIPs were opened, exposing 107 Java files. Relevant original Java examples were read directly, including the JUnit 4 exercise-3 tests and the Money/lecture-05 fixtures. Relevant lecture pages were read as text and their actual diagrams inspected. The PowerPoint was inspected using its original text boxes and a macOS Quick Look visual preview, with slide 5/7 content checked against the source. Preview typography is not treated as authoritative UML evidence.

Weeks 1–6 provide the relevant modelling/testing/design material. Weeks 7–10 were surveyed for additional conventions. Architecture and dataflow examples were not mistaken for new class/sequence notation. Lecture 15 page 10 explicitly distinguishes its flow arrows from UML structure. Lecture 8 page 19 provides useful additional direct evidence for dashed lifelines and execution bars.

The mandatory [diagram reading guide](diagram-reading-guide.md) contains the detailed final-diagram walkthrough and exact reference mapping. [Evidence extracts](lecture-evidence/README.md) preserve original wording and distinguish generated PDF text indexes from original Java source lines. Supplementary UML is used only where the short lecture examples do not establish the precise reply/nested-execution/optional-fragment conventions.

The targeted pass reopened Lecture 3 page 25, Lecture 8 page 19 and Exercise 1 page 1 directly from Archive.zip and visually inspected them. Brief pages 2–4 and Gradescope pages 3–5 were rechecked. The retained numbered evidence and original Java references remain applicable.

## Final deliverables

| Question | Marks | Required format / limit | Final result |
| --- | ---: | --- | --- |
| Q1.1 | 15 | Text, maximum 250 words | 246 words; specific original defects, executable expectations and safe-refactoring distinction |
| Q1.2 | 25 | Added/modified Java source ZIP | 30 tests execute: 23 pass, 7 known original-code failures; clean ZIP agrees |
| Q2 | 15 | Text, maximum 350 words | 316 words; concrete platform generation/scoring and coherent Strategy transitions |
| Q3.1 | 20 | UML PDF | Five types; four correct relationships; all declared fields/instance operations plus constructors |
| Q3.2 | 20 | UML PDF | Single-page original callback trace; ten calls plus one Boolean reply; implicit void completion at bar ends |
| Q3.3 | 5 | Text recommendation, maximum 100 words | 89 words; Adequate, grounded in original-code weaknesses and reusable abstractions |

Counts use whitespace-separated words including the opening recommendation; technical punctuation is retained. No predicted marks or invented detailed rubric is given.

## Q1.1: existing tests and improvements

**Actual question:** “Sprite and Rectangle contain test methods, discuss these and describe how it should be improved.” Brief page 3; Gradescope page 3. **15 marks; maximum 250 words.** [Answer](../answers/Q1.1.md).

| Individual requirement | How addressed / correctness evidence |
| --- | --- |
| Examine Rectangle.rectTest specifically | One printed containment example, no assertions, no separated example and no reversed operands. Original Rectangle 98–107. |
| Explain missed asymmetric defect | Concrete pair `(0,0,10,10)` / `(0,5,10,10)` differs under operand exchange; original second Y term uses the other's bottom. Original Rectangle 65–74; original-code suite exposes this. |
| Examine Sprite.main specifically | Shifts `(5,-5)` but tests only X; bare block prints failure even after success. Original Sprite 38–48; demonstrationOutput fails on original. |
| Explain assertions and regression value | Opening describes executable expectations protecting later refactoring; separate classes isolate automated test responsibilities. |
| Four As with valid assumptions | Assume valid inputs; Arrange fresh fixtures; Act; Assert. No explicit JUnit Assume call or skipped test is promised. |
| Normal, negative and boundary cases | Crossing/containment and small overlaps; separation on either axis; edge/corner contact and one-unit gaps; both operand orders. |
| Geometry/supporting behaviour | Construction, derived corners, range boundaries and string conversion map to named Rectangle tests. |
| Sprite movement and preservation | Both axes, opposite directions, zero/single-axis/repeated shifts, non-zero origin, preserved dimensions and image reference; inherited intersection and in-memory drawing. |
| Distinguish fixes/refactoring | Final paragraph states defect corrections change behaviour while subsequent refactoring preserves the tested behaviour. |

**Teaching evidence:** `WEEK 2/ASE_Lect04.pdf`, pages 5 (refactoring), 9 (JUnit 4), 12 (Four As), 14 (Hamcrest); `WEEK 3/ASE_Lect06.pdf`, pages 4/7 (definition/two hats). Exact short extracts are in lecture-evidence. Tests were compared with the actual nested examples, not inferred from slide headings.

**Improvement and reason:** Retained the technical analysis and all testing proposals. Clarified isolation of automated test logic while original demonstrations remain. The final paragraph now says tests expose original defects and guide future corrections; it no longer claims Q1.2 fixes them. Behaviour-changing correction remains distinct from subsequent behaviour-preserving refactoring. Every testing family is implemented. **Uncertainty:** no unresolved technical issue; institution-specific hidden requirements remain outside available evidence.

## Q1.2: implemented testing

**Actual question:** “Extend the provided codebase so it implements the improved testing functionality you described in 1.1.” Brief page 3; Gradescope page 3. **25 marks; ZIP containing every added/modified class source.** [Source ZIP](../answers/Q1.2.zip).

| Individual requirement | Final implementation / evidence |
| --- | --- |
| Testing-only approach | Rectangle.java and Sprite.java restored byte-for-byte from the starter, verified against preserved original source. All eight working production classes now equal the starter. |
| Preserve improved tests | RectangleTest has 19 tests; SpriteTest has 11. Every non-comment character matches the comment-revision baseline. No assertion weakened, ignored or suppressed. |
| Normal/negative/boundary coverage | Existing containment and separation; exact contact; crossing rectangles without contained corners; 1×1 overlap; negative coordinates; all helper tests retained. |
| Symmetry | checkIntersection(Rectangle, boolean) retains assertions in both operand orders. Assertions fail normally when an original defect is exposed. |
| Sprite movement/invariants | Both axes; opposite/zero/single-axis/repeated movement; non-zero start with 7×9 size and image identity; inherited collision and actual drawing pixels. |
| Demonstration regression | Exact expected output deliberately rejects the original contradictory success/failure output. |
| Lecturer's coding style | JUnit 4 @Before/@Test, public void test methods, concise camelCase names and static Hamcrest is/sameInstance imports. Existing four-space starter conventions preserved. |
| Valid contract and fixtures | Fresh fixtures; ordinary coordinates and sizes without overflow; no new invalid-input or exception contract. |
| Resource handling | Graphics disposed and System.out restored with finally. |
| Change comments | Exactly one short // sentence immediately above each @Test: 19 Rectangle comments and 11 Sprite comments. No other test-file comments. Original production comments remain unchanged. |
| Packaging | Exactly RectangleTest.java and SpriteTest.java at ZIP root, each byte-identical to src. No original class, corrected copy, library or compiled file. |
| Reproducibility | Complete fresh-project compilation and execution for the original, working, ZIP-reconstructed and temporarily corrected projects. |

The previously considered separateDiagonally test remains omitted because independent one-axis separation cases already cover the necessary false branches. No new test or redesign was introduced in this pass. crossIntersection, smallIntersection and shiftFromPosition remain unchanged.

**Actual execution, Java 21.0.11:**

| Project under test | Compile exit | Found / started | Passed | Known failures | Unexpected failures | Skipped / aborted | Test exit |
| --- | ---: | --- | ---: | ---: | ---: | --- | ---: |
| Original starter + final tests | 0 | 30 / 30 | 23 | 7 | 0 | 0 / 0 | 1 |
| Working testing-only project | 0 | 30 / 30 | 23 | 7 | 0 | 0 / 0 | 1 |
| Clean starter + final ZIP | 0 | 30 / 30 | 23 | 7 | 0 | 0 / 0 | 1 |
| Temporarily corrected copy, excluded from submission | 0 | 30 / 30 | 30 | 0 | 0 | 0 / 0 | 0 |

**Each expected failure was confirmed by actual execution:**

| Expected failing test | Correct expectation versus actual result | Verified original-code cause |
| --- | --- | --- |
| RectangleTest.partialVerticalOverlap | True expected, false returned for `(0,0,10,10)` against `(0,5,10,10)` | Y ranges overlap at 5–10, but neither this.topLeftY=0 nor lhs.bottomRightY()=15 passes the original selected range check. The second term should test the other top edge to detect this overlap. |
| RectangleTest.smallIntersection | True expected, false returned for `(0,0,10,10)` against `(9,9,10,10)` | The overlap is 1×1 at 9–10 on both axes. The original second Y term tests 19 against 0–10 and misses it. |
| RectangleTest.verticalEdge | True expected, false returned for the first contact case `(0,10,10,10)` against the fixture | Contact at Y=10 is inclusive under valueInRange. The original second term checks the other bottom 20 rather than its top 10, so Y overlap is false. |
| RectangleTest.corner | True expected, false returned for the first case `(10,10,10,10)` against the fixture | X contact at 10 is recognised; Y contact at 10 is missed by the same erroneous bottom-edge comparison. |
| RectangleTest.negativeCoordinates | True expected, false returned for `(-10,-10,8,8)` against `(-5,-5,8,8)` | Both axes overlap from -5 to -2. The original Y terms check this top -10 against -5–3 and the other's bottom 3 against -10–-2; both are false. |
| SpriteTest.shiftedIntersection | True expected, false returned after shifting the bird to `(0,10,10,10)` against `(0,15,10,10)` | Inherited Rectangle.intersects misses the Y overlap 15–20 because it checks the other bottom 25 against 10–20. Sprite.shift itself performs the correct movement. |
| SpriteTest.demonstrationOutput | Expected title plus success; actual output additionally contains `Sprite test fail` | Sprite.main has a bare block instead of else after its X-only success check. A correct shift therefore prints both outcomes. The missing Y check is an additional weakness in the original demonstration, not a failure of Sprite.shift. |

Original source basis: [Rectangle](lecture-evidence/coursework-Rectangle.txt) 56–74 and [Sprite](lecture-evidence/coursework-Sprite.txt) 33–48. The expected overlap follows the coordinates and inclusive valueInRange boundaries, independently of the erroneous expression. Applying only the previously verified production corrections in a disposable copy makes all 30 tests pass, supporting the diagnosis. That temporary copy is deleted by the verification script and never placed in src or answers.

Current comment/source/ZIP evidence: [execution](test-results/comments-tests.txt), [hash/comparison summary](test-results/comments-summary.json), [verification script](test-results/verify-test-comments.py). Earlier clarification logs and the temporary diagnostic copy are retained as historical evidence for the same executable tests. Logs prefixed completeness- or final- and earlier before/after/refinement results are historical, not current submission outcomes.

**Correctness and completeness:** The seven failures are genuine original-code defects exposed by correct assertions, not a defective submission under the lecturer's clarification. No unexpected failures remain. Correcting supplied bugs is optional, so passing every test is not imposed as an assessment requirement. **Limits:** tests are not commercial acceptance testing; the exact external lab JDK version remains unverified where hidden in the brief.

## Q2: proposed platform game

**Actual question:** “It is suggested that the code could be extended to make a platform game, in which in place of pipes there would be horizontal platforms moving right to left. If the bird lands on a platform it will move with it until the bird flies off again. Discuss the changes you would make to achieve this. Can a means of allowing the Bird to have multiple behaviours be implemented, name any design patterns you would use to achieve this.” Brief page 3; Gradescope page 3. **15 marks; maximum 350 words; discussion, not implementation.** [Answer](../answers/Q2.md).

| Individual requirement | Final design and rationale |
| --- | --- |
| Horizontal platform creation | Proposed Platform extends Sprite; broad/shallow dimensions; heights and intervals reachable under boost/gravity. placePlatforms replaces placePipes. |
| Leftward movement | movePlatforms replaces movePipes; shift(platformVelocityX,0) with a negative velocity. |
| Coherent update order | Save bounds, move platforms, update Bird once through its strategy, then resolve contacts. Landing selects RidingBehaviour for the next update. |
| Detect landing from above | Downward relative movement and horizontal overlap; previous/proposed bottom crosses platform top. Side/underside contact is distinguished. |
| Handle other collision | Correcting the original asymmetric intersects calculation is a proposed prerequisite; remaining non-support contacts are then fatal. It is not claimed as a Q1.2 implementation. Landing support is not treated as fatal overlap. |
| Record support and carry | Bird stores the support reference; aligns on landing and resets Y velocity. Riding applies actual support displacement once, preserving offset, with no independent gravity displacement. |
| Take-off/support loss | Space clears reference and sets negative userBoost; lost overlap/removal also clears reference. FlyingBehaviour resumes on those transitions. |
| Boundaries and cleanup | Riding across left boundary ends game; flight preserves X; original vertical upper/lower checks remain. Fully off-screen platforms removed after contacts. |
| Concrete scoring policy | Proposed one point for first successful landing, with a flag inspired by Pipe.passed; replaces paired-pipe half-point scoring. Explicitly a proposal. |
| Multiple behaviours | Bird is context; BirdBehaviour is strategy; FlyingBehaviour/RidingBehaviour implement movement. Controller chooses strategies; update delegates behaviour.move(this). |
| Direct lecture comparison | GameCharacter/Weapon, concrete weapons, setWeapon and weapon.use correspond to Bird/BirdBehaviour, concrete movement behaviours, setBehaviour and delegated move. |
| Practical principle benefits | Abstraction dependence supports DIP; new behaviours support OCP; separate Swing/bird-rule responsibilities support SRP. |

**Teaching evidence:** Lecture 7 page 15, “Our Final Solution”, contains the GameCharacter/Weapon diagram and `weapon.use()` code callout; page 16 contains setWeapon code; page 17 defines Strategy. Original visual/code were checked. Lecture 9 pages 9/18 supply SRP/DIP; Lecture 10 slide 5 supplies OCP. [Exact reference index](lecture-references.md).

**Improvement and reason:** Retained the reviewed platform generation/scoring and coherent single-update ordering with its Strategy analogy. Changed only the collision sentence to make correction a future prerequisite rather than a completed Q1.2 change. The prose distinguishes proposed identifiers from existing code. No extra pattern or implementation was introduced. **Uncertainty:** dimensions/spacing and scoring are design decisions requiring later play-testing, not assessed existing behaviour or measured balance. No implementation is claimed.

## Q3.1: class diagram

**Actual question:** “Produce a UML class diagram of the Rectangle, Drawable, Moveable, Sprite, Pipe.” Brief page 3; Gradescope page 4. **20 marks; PDF.** [Diagram](../answers/Q3.1.pdf).

| Individual requirement | Verified final representation |
| --- | --- |
| Five exact types | Rectangle, Drawable, Moveable, Sprite and Pipe; no proposed Q2 type. |
| Attributes/types/defaults | Four package int bounds; protected img:Image; package passed:boolean=false. No invented field default. |
| Instance operations/signatures | All original declared instance operations shown; parameter names/types/order and returned types checked. No repeated inherited members. |
| Constructors | Retained all three exact signatures; Rectangle/Sprite public; Pipe package access with no +. Java final parameter modifiers omitted at modelling level. |
| Relevant visibility | + public, # protected; no false public label on package members. Interfaces use Lecture 3's implicit public convention. |
| Exact relationships | Sprite→Rectangle and Pipe→Sprite solid hollow triangles; Sprite→Drawable/Moveable dashed hollow triangles. Triangle points to general/interface type. |
| Completeness decision | Static rectTest/main demonstrations omitted because they do not clarify instance design; no static operation misrepresented. Worksheet selection rule treated as context-specific. |
| Lecture presentation | Green classes/blue interfaces; bold headings; 3 class compartments versus 2 interface compartments; left-aligned members; spaces after visibility symbols; void suffix omitted. |
| Readability | One A3 landscape page; 15.3-point body and 17.2-point headings after export; padding increased; full signatures fit; all four connectors clear of unrelated boxes. |

**Decision:** Q3.1 PDF and source are byte-identical to the baseline. The lecturer explicitly permits main omission, so no additional methods were added. Constructors retain creation/API detail using Lecture 2 page 14 notation. Existing padding and the green/blue palette remain. rectTest and ~ remain omitted for the documented relevance/notation reasons. Lecture 3 page 17 was visually checked; it does not establish a ~ member example.

**Evidence:** Every member checked against original Java and every connector followed in the actual rendered PDF. [Guide Part A/C](diagram-reading-guide.md) supplies exact source ranges, lecture pages and visual locations. **Uncertainty:** selection remains a reasoned modelling judgement; main-method omission is explicitly permitted, while rectTest omission remains a relevance judgement.

## Q3.2: sequence diagram

**Actual question:** “Produce a UML sequence diagram showing what happens when the main game loop object calls the move method of FlappyBird.” Brief page 3; Gradescope page 4. **20 marks; PDF.** [Diagram](../answers/Q3.2.pdf).

| Individual requirement | Final representation and verification |
| --- | --- |
| Natural object arrangement | gameLoop/game/bird/pipe/placePipeTimer from left to right; initiating timer at left; most gameplay calls rightward. |
| Movement and boundaries | move calls moveBird, then movePipes. Bird shift precedes independent upper/lower options; gravity is outside both. |
| Clear nested completion | Exposed game-bar offsets show callback, enclosing move and separate moveBird/movePipes. Their gray bottom edges retain actual completion before the caller continues. |
| Iteration | Every pipe shifts before bird.intersects(pipe); no early exit after gameOver. Pipe loop excludes both timers. |
| Original collision query | Simplified overlap note beside the bird. Original xOverlap && yOverlap remains explicit; detailed original Y expression is in the guide. |
| Independent collision and scoring | Returned-true collision opt and scoring opt remain siblings; no invented result variable or mutually exclusive branch. |
| Callback completion | move bar ends before repaint. Under gameOver, stop placement then main timer. Callback ends below the shutdown frame. |
| Five conditions retained | Upper/lower/collision frames span game only; scoring includes relevant game/bird/pipe fields. Long guards wrap with exact identifiers/meaning preserved. |
| Readability | Notes beside activations; no opaque mask over an execution. Headers and guards clear of lifelines; consistent padding; complete frame borders and visible heads. |
| Appropriate detail | Ten calls and one Boolean reply. Six unlabelled void replies omitted because bar endings are unambiguous; no ref/sd or helper expansion. |

The final 1580 × 1360 point vector page has about 15.4-point annotations/guards and 16.4-point calls. Fonts were not reduced. Explicit coordinates in [sequence_layout.py](diagrams/sequence_layout.py) provide reliable clear lanes; [semantic trace](diagrams/Q3.2.puml) records the same calls and conditions. The final PDF was inspected as a whole page and in enlarged regions.

**Teaching comparison:** Lecture 3 page 25, Lecture 8 page 19 and Exercise 1 page 1 were reopened from Archive.zip and visually inspected. Clear exchanged messages are primary. The clean typed headers, execution bars and implicit reply convention are directly demonstrated in Lecture 8's figure. The lecturer's condition/loop permission remains applicable. Supplementary PDF pages 611/619/625/627 clarify overlapping executions, the explicit Boolean reply and precise opt/guard syntax; no additional UML construct was introduced.

**Verification:** [Arrow audit](diagrams/sequence-review.md) covers all 11 arrows and six implicit void completions. [Layout proof](test-results/sequence-layout-artifacts.json) records correct endpoints, zero text/lifeline crossings, zero overlapping text and zero annotation/execution overlaps. [Reading guide](diagram-reading-guide.md) matches the final participant order/counts and preserves detailed original helper analysis. The source behaviour is unchanged; no invented operation or variable is present. The other five answers and all Java files remain byte-identical.

## Q3.3: readiness recommendation

**Actual question:** “A software company is considering commercializing the game and request a recommendation from you of the software’s readiness for deployment, the available options are:”

- “Excellent, could be deployed immediately,”
- “Good, can be deployed after some work on the code.”
- “Adequate, will need substantial improvements before it can be deployed.”
- “Poor, the code is a prototype and will have to be rewritten.”

“Your answer should relate to the provided code and not to the code you have changed. Explain your answer.” Brief pages 3–4; Gradescope page 5. **5 marks; maximum 100 words.** [Answer](../answers/Q3.3.md).

| Individual requirement | Final answer / evidence |
| --- | --- |
| Clear choice | Adequate: will need substantial improvements before it can be deployed, matching the available choice. |
| Incorrect collisions | Original asymmetric Y logic; original-code tests fail as expected. |
| Testing weakness | Print-based assertions absent; Sprite reports failure after success. |
| Pipe accumulation | placePipes adds entries and movePipes never removes them. Existing controlled original-code probe recorded all 200 generated off-screen pipes retained. No frame-rate benchmark is claimed. |
| Coupling and cohesion | Direct bounds access ties logic to representation; mixed Swing/gameplay responsibilities weaken cohesion. |
| Practical recommendations | Automated tests for fixes; separated gameplay for isolated tests; remove obsolete pipes for resource management. |
| Balanced recommendation | Existing geometry and sprite abstractions remain reusable, making wholesale rewrite an unsupported necessity. |

**Teaching evidence:** Lecture 4 testing/refactoring; Lecture 9 page 9 SRP; Lecture 10 slides 7/15 separation; Lecture 11 page 4 defines coupling/cohesion. **Decision:** Q3.3 is byte-identical to the baseline; the lecturer clarification introduces no technical reason to change its original-code evaluation or Adequate recommendation. **Uncertainty:** no commercial acceptance, performance benchmark or full-game testing is claimed.

## Presentation, evidence and acceptance

Written answers contain no em dash or three-part comma list of the user's prohibited form. Technical coordinates and signatures preserve necessary commas. Answer prose and PDF text/metadata were scanned for internal workflow/history references. Submission comments describe individual tests without question numbers or internal development wording. The six answers stand alone.

The reading guide was checked against the final diagrams, its relative links and numbered ranges. Extracts were regenerated from the actual archives; Java ranges refer to the original downloaded starter. Visual-only evidence is identified by position, without invented text lines. A reproducible audit records the final checks in [verification.md](verification.md).

`answers/` contains exactly Q1.1.md, Q1.2.zip, Q2.md, Q3.1.pdf, Q3.2.pdf and Q3.3.md. All support and execution evidence is outside it. No temporary lecture extraction or rendered image is in the submission directory. No required technical work remains; only the unavailable redacted institutional rules and external submission conditions remain outside this local review.
