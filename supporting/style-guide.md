# Conventions used in this draft

The original coursework source at Git commit `1ca044d` takes precedence for compatibility. The assessment PDFs were found in Downloads during final QA. Their visible format requirements are verified in final-review.md; redacted AI-use/declaration requirements remain unverified. This guide records observed teaching examples rather than claiming a single uniform house style.

## Java

- Use UpperCamelCase types, including interfaces (`Car`, `Rental`, `Drawable`), and lowerCamelCase methods, fields and parameters (`getPriceCode`, `daysRented`). Keep coursework identifiers such as `topLeftX`, `box0`, `box1`, `birdVelocityY`, `pipeVelocityX` and `props`.
- `WEEK 2/exercise1.zip` (`exercise1/Car.java`, `Rental.java`, `Customer.java`) and `WEEK 3/lecture_05_demo.zip` (`lecture_05_demo/step3/src/`) use conventional classes, explicit constructors, private fields and delegation. `Car` and `Rental` use `final` for references that are not reassigned. Preserve the starter's existing access and `final` modifiers; avoid unrelated encapsulation changes.
- Most car-rental examples use two-space indentation and an opening brace on the declaration line. The starter uses four spaces, usually with no space before a declaration's brace, and has one separate-line brace in `intersects`. New test files use four spaces and the starter's declaration-brace style; existing source formatting and CRLF endings are preserved. No whole-file reformatting.
- Lecture imports normally list static assertions before library imports, separated by a blank line. Use explicit imports in new tests. Leave existing imports alone.
- Use plain Java and ordinary loops; introduce no build framework, game architecture or language feature beyond the supplied examples. Retain the default package and README's `javac`/ConsoleLauncher workflow.
- Comments and Javadoc explain intent in the examples. Mark each new test class as a coursework addition and comment each production correction. Do not reproduce typos or obsolete copyright/authorship claims from teaching files.
- The `Money` example validates its monetary domain with `IllegalArgumentException`; this is not evidence that the coursework rectangle must reject negative dimensions or null arguments. Do not invent an exception contract. Preserve surrounding behaviour and use `try/finally` to release graphics and restore captured output in tests.

## Tests

- Primary compatibility example: `WEEK 3/exercise3(1).zip`, `exercise3/exercise3_junit4/src/{CarTest,CustomerTest,RentalTest}.java`: separate public `TypeTest` classes, public void `@Test` methods, concise names such as `creation`, `changePriceCode` and `addRental`, Hamcrest `assertThat(..., is(...))`, plus `sameInstance` for references.
- `WEEK 3/exercise2.zip`, `exercise2/src/MoneyTest.java` uses JUnit 5, a private fixture, `setUp`, `creation`, `centsTooLow` and `stringConversion`. The lecture-05 demonstration also uses JUnit 5 fixtures. Adopt the fixture idea using JUnit 4 `@Before`, as shown explicitly in Lecture 4, page 9; do not import Jupiter or `assertAll`.
- The supplied standalone 1.9.3 JAR contains `org.junit.Test`, `org.junit.Before`, `org.hamcrest.CoreMatchers` and `org.hamcrest.MatcherAssert`. Use only these bundled JUnit 4/Hamcrest features, executed by the Vintage engine.
- Lecture 4, page 12 gives the Four As: **Assume, Arrange, Act, Assert** (not a fourth A meaning clean-up). State the valid-domain precondition in each class comment; arrange a fresh fixture; execute one coherent behaviour; assert observable results. No environment-dependent assumption or skipped test is needed. Use clean-up only where resources/global output require it.
- Tests include positive and negative outcomes, boundaries and both operand orders. Assertion expected values are independent of the production overlap expression. Small helpers remove repeated symmetry assertions without hiding scenario names.

## UML: current lecture-led presentation

The 3 December diagram instruction supersedes the earlier monochrome/comprehensive presentation. See `diagrams/lecture-style.md` for the source-page mapping and selected omissions.

- Visually inspect the actual lecture figures before changing notation. Lecture 2 pp.6, 14, 17, 19–20 and Lecture 3 pp.7, 9–12, 15, 25 are primary. Exercise 1 p.1 explicitly supports selective detail.
- Use bold names and rectangular class compartments. Concrete classes use light green boxes; interfaces use blue. Follow Lecture 3 p.15's bold interface stereotype/name and its operation-only bottom compartment. Use plain sans-serif lettering.
- Leave package visibility unspecified. Keep spaces after public/protected symbols. Retain types for returned values; omit `: void`. Constructors and test/demo methods can be omitted when they do not clarify the design. If a future diagram retains a static operation, it must still be identified correctly.
- Keep the exact four source relationships. Generalisation uses a solid line with a hollow triangle. Interface realisation uses a dashed line with a hollow triangle. No ownership diamond is justified by these declarations.
- Sequence participants follow Lecture 3 p.25's yellow rectangles and bold names. Final-QA lifelines are thin and dashed to distinguish existence from the yellow execution bars, as supported by the supplied UML specification. The loop frame is orange. Synchronous arrow semantics remain accurate even where the small slide illustration is visually ambiguous.
- Use only the necessary self-calls and execution bars. The two optional fragments use the supplied specification to express actual conditions. Direct assignments belong in compact annotations rather than invented method calls. Helper internals may be summarised accurately; the original collision defect must remain explicit.
- Retain editable PlantUML source and the PDF rendering script. Check the exported PDFs visually for every connector. A successful generation command alone is not proof of the diagram's accuracy.

## Submission prose preference from the focused review

Avoid three-part comma lists in answer prose. Use connected sentences or a simple pair instead. Do not use em dashes. Preserve numeric coordinate syntax and UML/Java parameter syntax. This preference affects the prose and diagram legends; it does not authorise changes to the independently verified Java implementation.

## Final QA clarifications

Keep Q3.1 unchanged once the displayed declarations and all four relationships pass inspection. Q3.2 uses explicit void self-replies to close moveBird, movePipes and move before repaint. Its loop excludes the timers; the final option covers only the panel and timers. The helper annotation summarises overlap while acknowledging the original defect. The actual JUnit 4 examples were re-read and independently compiled tests confirm that no further Java edit is needed.
