# Conventions used in this draft

The original coursework source at Git commit `1ca044d` takes precedence for compatibility. The assessment PDFs were found in Downloads during final QA. Their visible format requirements are verified in final-review.md; redacted AI-use/declaration requirements remain unverified. This guide records observed teaching examples rather than claiming a single uniform house style.

## Java

- Use UpperCamelCase types, including interfaces (`Car`, `Rental`, `Drawable`), and lowerCamelCase methods, fields and parameters (`getPriceCode`, `daysRented`). Keep coursework identifiers such as `topLeftX`, `box0`, `box1`, `birdVelocityY`, `pipeVelocityX` and `props`.
- `WEEK 2/exercise1.zip` (`exercise1/Car.java`, `Rental.java`, `Customer.java`) and `WEEK 3/lecture_05_demo.zip` (`lecture_05_demo/step3/src/`) use conventional classes, explicit constructors, private fields and delegation. `Car` and `Rental` use `final` for references that are not reassigned. Preserve the starter's existing access and `final` modifiers; avoid unrelated encapsulation changes.
- Most car-rental examples use two-space indentation and an opening brace on the declaration line. The starter uses four spaces, usually with no space before a declaration's brace, and has one separate-line brace in `intersects`. New test files use four spaces and the starter's declaration-brace style; existing source formatting and CRLF endings are preserved. No whole-file reformatting.
- Lecture imports normally list static assertions before library imports, separated by a blank line. Use explicit imports in new tests. Leave existing imports alone.
- Use plain Java and ordinary loops; introduce no build framework, game architecture or language feature beyond the supplied examples. Retain the default package and README's `javac`/ConsoleLauncher workflow.
- The final test files use exactly one short // sentence immediately above each @Test and no other comments. Do not use class-level comments or Javadoc in those two files. Keep restored production files byte-identical to the starter; there are no submitted production corrections to annotate. Do not reproduce typos or obsolete copyright/authorship claims from teaching files.
- The `Money` example validates its monetary domain with `IllegalArgumentException`; this is not evidence that the coursework rectangle must reject negative dimensions or null arguments. Do not invent an exception contract. Preserve surrounding behaviour and use `try/finally` to release graphics and restore captured output in tests.

## Tests

- Primary compatibility example: `WEEK 3/exercise3(1).zip`, `exercise3/exercise3_junit4/src/{CarTest,CustomerTest,RentalTest}.java`: separate public `TypeTest` classes, public void `@Test` methods, concise names such as `creation`, `changePriceCode` and `addRental`, Hamcrest `assertThat(..., is(...))`, plus `sameInstance` for references.
- `WEEK 3/exercise2.zip`, `exercise2/src/MoneyTest.java` uses JUnit 5, a private fixture, `setUp`, `creation`, `centsTooLow` and `stringConversion`. The lecture-05 demonstration also uses JUnit 5 fixtures. Adopt the fixture idea using JUnit 4 `@Before`, as shown explicitly in Lecture 4, page 9; do not import Jupiter or `assertAll`.
- The supplied standalone 1.9.3 JAR contains `org.junit.Test`, `org.junit.Before`, `org.hamcrest.CoreMatchers` and `org.hamcrest.MatcherAssert`. Use only these bundled JUnit 4/Hamcrest features, executed by the Vintage engine.
- Lecture 4, page 12 gives the Four As: **Assume, Arrange, Act, Assert** (not a fourth A meaning clean-up). Use valid fixture inputs; arrange a fresh fixture; execute one coherent behaviour; assert observable results. No environment-dependent assumption or skipped test is needed. Use clean-up only where resources/global output require it.
- Tests include positive and negative outcomes, boundaries and both operand orders. Assertion expected values are independent of the production overlap expression. Small helpers remove repeated symmetry assertions without hiding scenario names.

## UML: final lecture-led presentation

The [reading guide](diagram-reading-guide.md) gives the exact final notation/source mapping. Use actual lecture examples before supplementary UML. Retain the green class/blue interface palette and yellow sequence participants with orange frames.

- Class names are bold and centred; members are left aligned. Classes have three compartments, interfaces two with a bold upright stereotype/name header. Public/protected symbols have spaces. Package access stays unmarked; void suffixes are omitted consistently with the selected lecture figures.
- Include the three accurate constructors and all declared fields/instance operations. Pipe constructor is package access, unlike public Rectangle/Sprite. Preserve original parameter names width/height. Omit static console demonstrations and repeated inherited members; do not misrepresent a static method as an instance operation.
- Solid generalisation and dashed interface realisation each use a hollow triangle pointing to the superclass/interface. No ownership diamond is justified.
- Sequence dashed lifelines and execution bars are directly demonstrated in Lecture 8 page 19. Lecture 3 page 25 supplies the yellow/orange appearance. Exact nested-execution/reply/opt conventions use limited supplementary clarification identified in the guide.
- Keep direct assignments as compact annotations. The helper note reads Test rectangle overlap.; the detailed original second Y comparison remains in the guide. Avoid implementation-history wording inside the submission.
- Keep the five participants and ten-call/one-reply sequence. The collision opt guard describes the previous reply without declaring a result variable. End moveBird, movePipes and move at the right points, before repaint. Keep callback activation through placement stop then gameLoop stop. Do not add helper expansions or ref/sd frames without a clear need.
- Q3.1 retains A3 landscape. Q3.2 uses a 1580 × 1360 point canvas with participants gameLoop/game/bird/pipe/placePipeTimer. Guard/note text is about 15.4 points and calls about 16.4 points. Five separate opt fragments remain; void completions are shown by bar endings. Check actual exported text and every connector at normal and enlarged resolution. A successful rendering command alone is insufficient.

## Submission prose preference

Do not use em dashes or three-part comma lists in answer prose. Use connected sentences or pairs. Technical coordinates and Java/UML signatures retain their required commas. Preserve original lecture wording in evidence extracts even where the quoted source has different punctuation.

Use British English and source identifiers. Clearly distinguish proposed Q2 names from original classes. Keep internal review/Git/Codex wording outside all six submission deliverables, including PDF annotations/metadata and source comments. Test comments describe the individual tests without question numbers or development history.

## Lecturer clarification and testing-only submission

Follow the [recorded lecturer Q&A](lecturer-clarifications.md). All 30 test methods stay unchanged, including correct assertions exposing original defects. Known failures are reported normally with no ignored or weakened tests. Rectangle/Sprite and all other production classes equal the original starter. The ZIP contains only RectangleTest.java and SpriteTest.java.

Main-method omission is explicitly permitted. Q3.1 stays unchanged. Conditional/loop components are explicitly permitted when useful; Q3.2 has independent upper/lower options and a collision-response option as well as scoring and shutdown. Gravity stays outside both boundary options. The previous reply is described by [intersects(pipe) returned true], not a new Java variable or repeated call.

## Q3.2 layout refinement

Keep notes beside activation bars and position labels between lifelines. Wrap long guards instead of masking execution edges with opaque backgrounds. Preserve all five independent options and the pipe loop. The only explicit reply is the Boolean result; six void completions remain visible at bar bottoms. The semantic PlantUML trace and explicit vector layout must agree. Use the current sequence layout audit; the earlier clarification audit contains historical diagram assertions.
