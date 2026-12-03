# Final review and assessment compliance

Reviewed 3 December 2026 against the required baseline `942c2064b462b7bfd1ff1c299469b4932147b117` (`improvement pass`). HEAD matched that commit and the working tree was clean before this work. No push, merge or submission was performed.

## Requirements and source hierarchy

The original four-page `/Users/joe/Downloads/CW1/COMP5911_CW1_redacted.pdf` was reopened, rendered and visually read. Its character mapping damages text extraction, so requirements were read from page images. The five-page `/Users/joe/Downloads/COMP5911 gradescope.pdf` was reopened; its question/upload requirements on pages 3–5 were checked.

The brief gives correctness, clarity/relevance and completeness as criteria (page 2). It requires an overall recommendation first, connected paragraphs, legible UML PDFs and code comments identifying changes. Pages 3–4 give the questions/limits below. Excess words are not marked. Gradescope confirms the mark allocations and asks for the source of all added/modified classes in Q1.2's ZIP. PDF is accepted for each diagram. No visible page-size/upload cap is specified.

The brief contains blacked-out sections. They were not recovered or guessed. Any academic-integrity permission or declaration rule hidden there remains unverified; the student should check the unredacted university instructions. This is a source limitation, not an inferred additional approval workflow. The live submission portal was not used.

Archive.zip was freshly extracted to a temporary directory. All 12 nested ZIPs were opened, exposing 107 Java files. Relevant original Java examples were read directly, including the JUnit 4 exercise-3 tests and the Money/lecture-05 fixtures. Relevant lecture pages were read as text and their actual diagrams inspected. The PowerPoint was inspected using its original text boxes and a macOS Quick Look visual preview, with slide 5/7 content checked against the source. Preview typography is not treated as authoritative UML evidence.

Weeks 1–6 provide the relevant modelling/testing/design material. Weeks 7–10 were surveyed for additional conventions. Architecture and dataflow examples were not mistaken for new class/sequence notation. Lecture 15 page 10 explicitly distinguishes its flow arrows from UML structure. Lecture 8 page 19 provides useful additional direct evidence for dashed lifelines and execution bars.

The mandatory [diagram reading guide](diagram-reading-guide.md) contains the detailed final-diagram walkthrough and exact reference mapping. [Evidence extracts](lecture-evidence/README.md) preserve original wording and distinguish generated PDF text indexes from original Java source lines. Supplementary UML is used only where the short lecture examples do not establish the precise reply/nested-execution/optional-fragment conventions.

## Final deliverables

| Question | Marks | Required format / limit | Final result |
| --- | ---: | --- | --- |
| Q1.1 | 15 | Text, maximum 250 words | 240 words; specific original defects, executable expectations and safe-refactoring distinction |
| Q1.2 | 25 | Added/modified Java source ZIP | 30 tests pass; clean ZIP reconstruction also passes |
| Q2 | 15 | Text, maximum 350 words | 311 words; concrete platform generation/scoring and coherent Strategy transitions |
| Q3.1 | 20 | UML PDF | Five types; four correct relationships; all declared fields/instance operations plus constructors |
| Q3.2 | 20 | UML PDF | Single-page original callback trace; ten calls plus seven explicit replies |
| Q3.3 | 5 | Text recommendation, maximum 100 words | 89 words; Adequate, grounded in original-code weaknesses and reusable abstractions |

Counts use whitespace-separated words including the opening recommendation. Counts include the opening recommendation; technical punctuation is retained. No predicted marks or invented detailed rubric is given.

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

**Improvement and reason:** Replaced part of the detailed case inventory with the explicit executable-expectation/regression/refactoring link; naturally included the meaningful new cases. Preserved all original defect analysis. Correctness claims are source-supported, prose is connected and every proposed testing family is implemented. **Uncertainty:** no unresolved technical issue; institution-specific hidden requirements remain outside available evidence.

## Q1.2: implemented testing

**Actual question:** “Extend the provided codebase so it implements the improved testing functionality you described in 1.1.” Brief page 3; Gradescope page 3. **25 marks; ZIP containing every added/modified class source.** [Source ZIP](../answers/Q1.2.zip).

| Individual requirement | Implementation / evidence |
| --- | --- |
| Preserve correct production fixes | Rectangle second Y term remains `lhs.topLeftY`; Sprite checks both coordinates and uses else. Neither production source was changed during this pass. |
| Preserve inclusive contact | valueInRange remains inclusive; horizontal/vertical edges and corner tests pass. |
| Use separate repeatable tests | RectangleTest has 19 tests; SpriteTest has 11. Both have fresh @Before fixtures and independent expected values. |
| Symmetry | checkIntersection(Rectangle, boolean) checks both operand orders in all Rectangle intersection scenarios. |
| Meaningful crossing case | crossIntersection uses horizontal `(0,4,10,2)` and vertical `(4,0,2,10)` strips. Neither contains a corner of the other; guards against a corner-only algorithm. |
| Small positive overlap | smallIntersection uses `(9,9,10,10)` against the `(0,0,10,10)` fixture. The 1×1 overlap complements exact-contact and one-unit-gap cases. |
| Non-zero starting position | shiftFromPosition moves image-bearing `(-3,5,7,9)` by `(5,-9)` to `(2,-4)`, checking both coordinates plus size and identity. |
| Appropriate helper reuse | Crossing and small overlap reuse the actual symmetry helper. The position helper assumes 10×10, so the 7×9 case uses direct assertions rather than misusing it. |
| Preserved earlier coverage | Creation/derived corners/range/string; contact/separation; opposite/zero/repeated shifts; inherited collision; actual drawing pixels; exact demonstration output. |
| Lecturer's test style | Public TypeTest/public void @Test methods; concise camelCase behaviour names; Hamcrest is/sameInstance; static assertion imports first. JUnit 4 @Before follows Lecture 4 page 9 and adapts the Jupiter fixture examples. |
| Existing compilation environment | Supplied JAR and README javac/ConsoleLauncher approach; no build framework or new dependency. Four-space declaration-line braces retain the starter's style. |
| Change comments | Existing production comments identify corrections; test-class Javadocs identify Q1.2 additions and valid-domain assumptions. |
| Resource handling | Drawing releases Graphics; output test restores System.out and closes the captured stream in finally. |
| Independent ZIP verification | Only four root Java entries; byte-identical to src; clean starter overwritten with the ZIP compiles and passes all tests. |

**Proposals assessed:** separateDiagonally was not added. Existing one-axis-separated cases already test the false branch of each independent overlap requirement. A both-axes-separated case adds less information than the three selected scenarios. No arbitrary invalid-input exception or integer-overflow contract was introduced. No production redesign was made.

**Actual execution, Java 21.0.11:**

| Project under test | Compile exit | Found / started | Passed | Failed | Skipped / aborted | Test exit |
| --- | ---: | --- | ---: | ---: | --- | ---: |
| Unchanged original starter + final tests | 0 | 30 / 30 | 23 | 7 | 0 / 0 | 1 |
| Corrected working sources | 0 | 30 / 30 | 30 | 0 | 0 / 0 | 0 |
| Clean starter + final submission ZIP | 0 | 30 / 30 | 30 | 0 | 0 / 0 | 0 |

The seven original-code failures are partialVerticalOverlap, smallIntersection, verticalEdge, corner, negativeCoordinates, shiftedIntersection and demonstrationOutput. They demonstrate detection of actual original behaviour rather than unresolved submission failures. Tests do not establish full-game deployment readiness.

Current logs: [original](test-results/completeness-original.txt), [corrected](test-results/completeness-corrected.txt), [ZIP reconstruction](test-results/completeness-zip.txt), [summary](test-results/completeness-summary.json). The [verification script](test-results/verify-completeness.py) builds in temporary directories and regenerates/checks the ZIP. Older 27-test logs remain historical evidence only.

**ZIP entries:** Rectangle.java; Sprite.java; RectangleTest.java; SpriteTest.java. No unchanged class, compiled file or library is archived. Original untouched sources and the supplied JAR were compared with the downloaded starter; the final build needs that starter as intended by the upload requirement. **Uncertainty:** no unresolved test failure; the unredacted brief's exact external lab JDK version is not visible. No unsupported environment guarantee is made.

## Q2: proposed platform game

**Actual question:** “It is suggested that the code could be extended to make a platform game, in which in place of pipes there would be horizontal platforms moving right to left. If the bird lands on a platform it will move with it until the bird flies off again. Discuss the changes you would make to achieve this. Can a means of allowing the Bird to have multiple behaviours be implemented, name any design patterns you would use to achieve this.” Brief page 3; Gradescope page 3. **15 marks; maximum 350 words; discussion, not implementation.** [Answer](../answers/Q2.md).

| Individual requirement | Final design and rationale |
| --- | --- |
| Horizontal platform creation | Proposed Platform extends Sprite; broad/shallow dimensions; heights and intervals reachable under boost/gravity. placePlatforms replaces placePipes. |
| Leftward movement | movePlatforms replaces movePipes; shift(platformVelocityX,0) with a negative velocity. |
| Coherent update order | Save bounds, move platforms, update Bird once through its strategy, then resolve contacts. Landing selects RidingBehaviour for the next update. |
| Detect landing from above | Downward relative movement and horizontal overlap; previous/proposed bottom crosses platform top. Side/underside contact is distinguished. |
| Handle other collision | Only remaining non-support contacts use corrected intersects as fatal collisions. Landing support is not subsequently treated as a fatal overlap. |
| Record support and carry | Bird stores the support reference; aligns on landing and resets Y velocity. Riding applies actual support displacement once, preserving offset, with no independent gravity displacement. |
| Take-off/support loss | Space clears reference and sets negative userBoost; lost overlap/removal also clears reference. FlyingBehaviour resumes on those transitions. |
| Boundaries and cleanup | Riding across left boundary ends game; flight preserves X; original vertical upper/lower checks remain. Fully off-screen platforms removed after contacts. |
| Concrete scoring policy | Proposed one point for first successful landing, with a flag inspired by Pipe.passed; replaces paired-pipe half-point scoring. Explicitly a proposal. |
| Multiple behaviours | Bird is context; BirdBehaviour is strategy; FlyingBehaviour/RidingBehaviour implement movement. Controller chooses strategies; update delegates behaviour.move(this). |
| Direct lecture comparison | GameCharacter/Weapon, concrete weapons, setWeapon and weapon.use correspond to Bird/BirdBehaviour, concrete movement behaviours, setBehaviour and delegated move. |
| Practical principle benefits | Abstraction dependence supports DIP; new behaviours support OCP; separate Swing/bird-rule responsibilities support SRP. |

**Teaching evidence:** Lecture 7 page 15, “Our Final Solution”, contains the GameCharacter/Weapon diagram and `weapon.use()` code callout; page 16 contains setWeapon code; page 17 defines Strategy. Original visual/code were checked. Lecture 9 pages 9/18 supply SRP/DIP; Lecture 10 slide 5 supplies OCP. [Exact reference index](lecture-references.md).

**Improvement and reason:** Added reachable platform generation and concrete first-landing scoring while making support clearing explicit. Retained the single-update ordering and pattern analogy. The prose distinguishes proposed identifiers from existing code. No extra pattern or implementation was introduced. **Uncertainty:** dimensions/spacing and scoring are design decisions requiring later play-testing, not assessed existing behaviour or measured balance. No implementation is claimed.

## Q3.1: class diagram

**Actual question:** “Produce a UML class diagram of the Rectangle, Drawable, Moveable, Sprite, Pipe.” Brief page 3; Gradescope page 4. **20 marks; PDF.** [Diagram](../answers/Q3.1.pdf).

| Individual requirement | Verified final representation |
| --- | --- |
| Five exact types | Rectangle, Drawable, Moveable, Sprite and Pipe; no proposed Q2 type. |
| Attributes/types/defaults | Four package int bounds; protected img:Image; package passed:boolean=false. No invented field default. |
| Instance operations/signatures | All original declared instance operations shown; parameter names/types/order and returned types checked. No repeated inherited members. |
| Constructors | Added all three exact signatures; Rectangle/Sprite public; Pipe package access with no +. Java final parameter modifiers omitted at modelling level. |
| Relevant visibility | + public, # protected; no false public label on package members. Interfaces use Lecture 3's implicit public convention. |
| Exact relationships | Sprite→Rectangle and Pipe→Sprite solid hollow triangles; Sprite→Drawable/Moveable dashed hollow triangles. Triangle points to general/interface type. |
| Completeness decision | Static rectTest/main demonstrations omitted because they do not clarify instance design; no static operation misrepresented. Worksheet selection rule treated as context-specific. |
| Lecture presentation | Green classes/blue interfaces; bold headings; 3 class compartments versus 2 interface compartments; left-aligned members; spaces after visibility symbols; void suffix omitted. |
| Readability | One A3 landscape page; 15.3-point body and 17.2-point headings after export; padding increased; full signatures fit; all four connectors clear of unrelated boxes. |

**Improvement and reason:** Constructors materially strengthen creation/API completeness in the broad question. Added internal padding and enlarged the canvas instead of shrinking long signatures. The original visual palette is retained. Static demonstrations and ~ remain omitted, with reasons in the guide. Lecture 3 page 17 was visually checked; it does not establish a ~ member example.

**Evidence:** Every member checked against original Java and every connector followed in the actual rendered PDF. [Guide Part A/C](diagram-reading-guide.md) supplies exact source ranges, lecture pages and visual locations. **Uncertainty:** selection remains a reasoned modelling judgement; no invented exhaustive-member marking rule is assumed.

## Q3.2: sequence diagram

**Actual question:** “Produce a UML sequence diagram showing what happens when the main game loop object calls the move method of FlappyBird.” Brief page 3; Gradescope page 4. **20 marks; PDF.** [Diagram](../answers/Q3.2.pdf).

| Individual requirement | Verified final execution |
| --- | --- |
| Timer callback and method entry | gameLoop→actionPerformed(e), then move and moveBird self-calls. |
| Bird movement and boundaries | shift(0,birdVelocityY); clamp <0; strict lower > check; gravity +=props.gravity afterwards. |
| Method completion | moveBird reply closes its bar before movePipes; movePipes closes after loop; move closes before repaint. |
| Iterate all pipes | Loop label uses exact for-each form. Each pipe shifts before bird.intersects(pipe). No early exit after gameOver. |
| Original intersection implementation | Note explicitly describes second Y comparison using lhs.bottomRightY(); returned xOverlap&&yOverlap. Q1.2 correction is not substituted. |
| Collision consequence | Conditional gameOver=true is a direct field annotation, not an invented setter call. |
| Independent scoring | Exact !passed and strict X condition; score+=0.5 then passed=true. Remains independent of collision. |
| Callback completion | repaint after move; under gameOver stop placePipeTimer first, then gameLoop; callback reply afterwards. |
| Participants and activations | Five actual runtime roles; game is an explanatory label for this. Callback stays active through timer stops; nested methods visibly end correctly. |
| Frames and spacing | Pipe loop excludes timers; final opt excludes bird/pipe; complete orange borders and unobscured guard labels; notes do not cover call arrowheads. |
| Detail choice | Summarise range/corner internals instead of adding numerous short-circuit branches or a second page. No ref/sd frame added. |

**Improvement and reason:** Replaced implementation-history wording with the actual original Y comparison. Retained the existing ten-call/seven-reply trace and layout. Lecture 8 page 19 now directly supports dashed lifelines/activations as well as the Lecture 3 page 25 yellow/orange appearance. The guide explains each arrow individually with source/receiver/order/next step.

**Supplementary notation:** Dashed replies (spec PDF 619); overlapping activations (611); two optional fragments (625); exact guard/tabbed-frame form (627). Their use clarifies completion and conditional behaviour. Extra frames for every assignment were rejected because concise annotations already communicate those conditions.

**Evidence:** Original FlappyBird 113–164 and Rectangle 56–74 traced line by line. Actual PDF inspected at normal size and in enlarged regions; [arrow audit](diagrams/sequence-review.md) and [guide Part B/C](diagram-reading-guide.md) agree with final diagram. One A3 landscape page, minimum body about 11.3 points. **Uncertainty:** the diagram intentionally abstracts Java expression-helper calls and later Swing drawing; neither abstraction changes the shown original control flow.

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

**Teaching evidence:** Lecture 4 testing/refactoring; Lecture 9 page 9 SRP; Lecture 10 slides 7/15 separation; Lecture 11 page 4 defines coupling/cohesion. **Improvement and reason:** Explicitly connects gameplay/Swing separation to isolated testing while linking obsolete-pipe removal to resources. Retains the supported Adequate classification. **Uncertainty:** no commercial acceptance, performance benchmark or full-game testing is claimed.

## Presentation, evidence and acceptance

Written answers contain no em dash or three-part comma list of the user's prohibited form. Technical coordinates and signatures preserve necessary commas. Answer prose and PDF text/metadata were scanned for internal workflow/history references. Submission comments identify coursework changes without Git/Codex wording. The six answers stand alone.

The reading guide was checked against the final diagrams, its relative links and numbered ranges. Extracts were regenerated from the actual archives; Java ranges refer to the original downloaded starter. Visual-only evidence is identified by position, without invented text lines. A reproducible audit records the final checks in [verification.md](verification.md).

`answers/` contains exactly Q1.1.md, Q1.2.zip, Q2.md, Q3.1.pdf, Q3.2.pdf and Q3.3.md. All support and execution evidence is outside it. No temporary lecture extraction or rendered image is in the submission directory. No required technical work remains; only the unavailable redacted institutional rules and external submission conditions remain outside this local review.
