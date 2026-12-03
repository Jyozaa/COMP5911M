# Current source availability

Final QA located `/Users/joe/Downloads/CW1/COMP5911_CW1_redacted.pdf` and `/Users/joe/Downloads/COMP5911 gradescope.pdf`. Both were rendered and visually inspected. Visible requirements are now verified; the brief's blacked-out sections remain unavailable. Earlier statements below that the PDFs were missing describe earlier searches, not the final review. The current compliance matrix is `final-review.md`.

# Verified lecture provenance

All paths below are paths **inside `Archive.zip`**, with a following path inside a nested ZIP where applicable. Page numbers are one-based PDF pages (the cited lecture pages also show matching slide numbers). PowerPoint numbers refer to slide order. Extraction and visual-review files were kept outside the repository in a temporary directory.

## Scope and integrity

The archive contains Weeks 1–10, Lectures 1–19, the Lecture 15 correction, Exercise 1, the UML specification, exercises 1–7 and lecture demonstration ZIPs. All twelve nested ZIPs were extracted, including both JUnit versions of exercise 3. Inventory and slide-title/text inspection established relevance; Lectures 1–12 were prioritised. Later architectural-style lectures were not used as a justification for redesigning this small game. `WEEK 10/ASE_Exam.pdf` is an examination document, not either missing coursework/Gradescope PDF.

`WEEK 1/ASE_Lect01.pdf`, p.5, says the coursework covers Lectures 1–12; p.10 expects integrity and says “own your work”. No coursework-specific AI permissions, declaration wording or assessment rules can be inferred from this. Both requested assessment PDFs are absent from the repository and archive. These outputs are AI-assisted drafts for the student's review, understanding and revision; permitted use and any required declaration need checking against the actual brief/Minerva policy.

## Q1: testing and small corrections

| Source | Verified content | Influence |
| --- | --- | --- |
| `WEEK 2/ASE_Lect04.pdf`, pp.3–4 | Unit isolation; tests increase confidence, not proof | Focus on Rectangle/Sprite; do not claim commercial readiness from unit tests |
| Same, pp.5–6 | Refactoring preserves observable behaviour; requires tests | Label the overlap and console corrections as bug fixes, not behaviour-preserving refactoring |
| Same, pp.7–10 | Per-class tests; JUnit 4 `@Before`, `@Test`, `@After`; assertions | Separate RectangleTest/SpriteTest; public methods and fixtures |
| Same, p.12 | Assume, Arrange, Act, Assert | Valid-domain assumptions, fixtures, calls, assertions |
| Same, pp.14–15, 18–19 | Hamcrest, fixtures, ConsoleLauncher | Bundled `assertThat/is/sameInstance`; fresh JUnit 4 fixtures; command-line execution |
| `WEEK 3/exercise2.zip` → `exercise2/src/MoneyTest.java` and `Money.java` | JUnit 5 fixture, short names, normal and invalid-cent tests; domain validation | Adopt concise scenario names and boundaries, while retaining JUnit 4 compatibility; no invented rectangle validation |
| `WEEK 3/exercise3(1).zip` → `exercise3/exercise3_junit4/src/CarTest.java` | Public JUnit 4 tests `creation`, `changePriceCode`, Hamcrest | Primary new-test format and naming |
| Same ZIP → `.../CustomerTest.java`, `RentalTest.java` | Multiple scenario tests, local arrangements, `sameInstance` | Separate cases; reference identity in Sprite creation |
| `WEEK 3/lecture_05_demo.zip` → `lecture_05_demo/step1/src/CarTest.java`, `step3/src/CarTest.java` | JUnit 5 `setUp` fixture retained across refactorings | JUnit 4 adaptation of fresh fixtures, no mixed imports |
| Same ZIP → `step3/src/Car.java`, `Rental.java`, `Customer.java` | Constructor initialisation, `final` references, extracted/delegated `getCharge()` | Small comprehensible changes; no framework |
| `WEEK 3/ASE_Lect05.pdf`, pp.8, 11–16, 21, 25 | Concentrated behaviour, Extract/Move Method, tests before/after; profile performance; polymorphism | Distinguish defects from design concerns; describe pipe accumulation without fabricated timings |
| `WEEK 3/ASE_Lect06.pdf`, pp.4, 7–8, 15–18 | Behaviour-preserving refactoring, Two Hats, code smells | Explicit scope distinction; avoid unrelated cleanup |

## Q3: modelling

| Source | Verified content | Influence |
| --- | --- | --- |
| `WEEK 2/ASE_Lect03.pdf`, pp.7, 9–12 | Select useful detail; class compartments, types, visibility, generalisation | Five requested types, declared members, correctly directed hollow triangles |
| Same, pp.14–15 | Ownership and interface/abstract notation | No unjustified diamonds; interface stereotype with operations only |
| Same, p.25 | Small sequence example includes loop and return arrows | Time-ordered messages, iteration and replies |
| `WEEK 1/ASE_Lect02.pdf`, pp.6–10, 14–21; especially p.20 | Fields/operations, association, specialisation and realisation drawing | Preserve exact source relationships; dashed interface realisation |
| `WEEK 2/Exercise 1.pdf`, pp.1–4 | Examine Java before modelling; diagram tools and exports | Source-traced editable diagrams; p.4 shows text-based yUML. PlantUML is our local tool choice, permitted by the user, not a tool prescribed by this exercise |
| `WEEK 2/exercise1.zip` → `exercise1/Car.java`, `Rental.java`, `Customer.java` | Actual types, constructors, access and references behind diagrams | Derive notation from Java, rather than invent relationships |
| `WEEK 2/UMLSpec2_5_1.pdf`, PDF pp.610–611 (printed 568–569), §§17.2.4.1–4 | Interaction frames and execution specification | Typed lifelines and activation bars |
| Same, PDF pp.619–620 (printed 577–578), §17.4.4 | Filled synchronous arrows, open replies, message arguments | Calls versus replies; no assignment-as-message fiction |
| Same, PDF pp.624–628 (printed 582–586), §17.6; pp.638–641 (printed 596–599), §17.8 | Guards/fragments, lifeline symbols, sequence paths/example | `opt`, `loop`, self-messages, field-update notes |

The lecture diagrams listed above were rendered and visually examined. PowerPoint Lecture 10 slides 5, 18 and 20 were separately rendered with macOS Quick Look from temporary one-slide copies and visually examined. UML specification notation tables and sample sequence diagram were also rendered; no external UML teaching source was substituted.

## Q2 and Q3.3: design reasoning

- `WEEK 4/ASE_Lect07.pdf`, pp.14–18: separate variation from stability; `GameCharacter` owns a `Weapon` reference; `Sword`, `Axe`, `Crossbow` provide alternative behaviour. Page 17 defines Strategy as algorithm interface, concrete strategies, context reference and selection by the context's user. Pages 15 and 18 were visually examined. Q2 uses the same roles for Bird/ BirdBehaviour/ flying and riding implementations.
- `WEEK 4/Lect07Examples.zip` → `Lect07Examples/Layouts.java`: sets `FlowLayout`, `GridLayout`, `BorderLayout` on panels; real example of interchangeable algorithms. `ButtonDemo.java`: registered `ActionListener` callbacks, useful context for the timer's observer-style callback in Q3.2.
- `WEEK 4/ASE_Lect08.pdf`, pp.6–12, 14, 20, 22: OCP, factories, Decorator, Façade, Composite. Reviewed to avoid introducing patterns that the small platform proposal does not need.
- `WEEK 5/exercise5.zip` → `exercise5/final/app/src/main/java/org/rental/{Car,Price,StandardPrice}.java`: Car delegates charging to a replaceable Price object; concrete implementation of encapsulating varying behaviour. It uses an abstract class rather than an interface; Q2 follows Lecture 7's interface variant explicitly.
- `WEEK 5/ASE_Lect09.pdf`, pp.7–9, 14–19: SOLID, SRP as responsibility to one actor/unified source of change, DIP as dependencies on abstractions. Applied to proposed bird behaviour and the original FlappyBird's coupling of Swing presentation and game rules; no claim that method count alone proves SRP violation.
- `WEEK 5/ASE_Lect10.pptx`, slides 5, 7–8, 15–20: OCP, how SRP/DIP support it, substitution, focused interfaces. Q2 adds behaviours via implementations and retains Drawable/Moveable roles.
- `WEEK 6/ASE_Lect11.pdf`, pp.4–8: coupling and cohesion definitions and component principles. Q3.3 applies the concepts to direct field access and mixed responsibilities without inventing numeric metrics.
- `WEEK 6/ASE_Lect12.pdf`, pp.3–16: metrics, stability/volatility and complexity. Reviewed for scope; no unmeasured complexity or performance numbers are claimed.

## Focused review after audit of 2616fe9

Rechecked Lecture 3 p.25 and the supplied UML 2.5.1 specification, especially PDF pp.633–634 (printed pp.591–592), §17.7.4 and Figure 17.19. The named interaction reference now covers the same bird/pipe lifelines as its expansion. Guard presentation follows §17.6.4.2 (PDF p.627). Lecture 7 pp.15–18 directly support the explicit setBehaviour/delegated move proposal through the setWeapon/use example. Lecture 11 p.4 supports the revised distinction between coupling and cohesion. Lecture 4 p.12 remains the source for the named Four As in Q1.1.

## Current lecture-led UML revision, 3 December

The new instruction supersedes the earlier choice of comprehensive monochrome diagrams. Freshly rendered and visually inspected: `WEEK 1/ASE_Lect02.pdf` pp.6, 14, 17, 19–20; `WEEK 2/ASE_Lect03.pdf` pp.7, 9–12, 15, 25; `WEEK 2/Exercise 1.pdf` p.1. The current figures use their colour palette and selective level of detail. The class source now omits constructors and legacy demonstrations under the exercise's explicit guidance. Interface headers follow Lecture 3 p.15's upright bold appearance. Package-access markers and void suffixes are omitted at the user's request.

Lecture 3 p.25 is now the primary sequence visual reference. The supplied UML specification is used only for the necessary supplementary syntax: nested execution bars (§17.2.4.4, PDF p.611), synchronous/reply semantics (§17.4.4, PDF p.619), optional fragments (§17.6.3.8, PDF p.625) and guard placement (§17.6.4.2, PDF p.627). Interaction references and their previous separate expansion are no longer used.

The full page-to-feature mapping is in `diagrams/lecture-style.md`. The final sequence audit is in `diagrams/sequence-review.md`. The earlier lecture-reference entries remain a provenance record for previous versions, which are preserved in Git.

## Final QA sources reopened directly

Lecture 1 p.10 was rechecked for the integrity/ownership expectation. Lecture 4 pp.5, 9, 12, 14, 18 and the actual nested MoneyTest/CarTest/CustomerTest/RentalTest examples were reopened for the testing review. Lecture 5 pp.13, 15, 21 and Lecture 6 pp.4, 7 were reread for controlled changes and evidence-based performance claims.

Lecture 7 pp.15–18 was revisited for setWeapon/use and Strategy. Lecture 9 pp.9, 14, 18 and Lecture 10 slides 5, 7, 15, 20 were reopened for SRP, DIP and OCP. Lecture 11 p.4 and Lecture 12 pp.3, 12 informed the deployment-review terminology without inventing metrics.

Lecture 2 pp.14, 20 and Lecture 3 pp.7, 9–12, 15, 25 were reopened; their relevant drawings were rendered and visually compared with the final PDFs. Exercise 1 p.1 still supports selective detail. The UML specification's PDF pp.611, 619, 627, 638 were read directly and the lifeline/activation notation table was rendered. Final Q3.2 uses its dashed lifelines and explicit nested replies while retaining the lecture colour palette.
