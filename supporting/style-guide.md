# Conventions used in this draft

The original coursework source at Git commit `1ca044d` takes precedence for compatibility. The assessment PDFs are absent; their formatting and AI-use rules cannot be verified. This guide records observed teaching examples rather than claiming a single uniform house style.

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

## UML

- Visually checked Lecture 3 pages 9, 10, 12, 14, 15 and 25, Lecture 2 page 20, Exercise 1 pages 3–4 and the UML 2.5.1 sequence notation. Use rectangular class compartments, `name: Type` attributes, `operation(parameter: Type): ReturnType`, visibility symbols `+`, `-`, `#`, and UML `~` for Java package access. Constructors have no return type; static operations are underlined.
- Interfaces use `«interface»`, a name and an operation compartment, without an empty attribute compartment (Lecture 3 p.15). Solid lines with hollow triangles show generalisation; dashed lines with hollow triangles show realisation (Lecture 2 p.20). Do not add ownership diamonds where the original code only provides inheritance/implementation.
- Sequence diagrams use typed lifelines, dashed vertical lines, filled arrowheads for synchronous calls, dashed open arrows for replies, activation bars, self-calls, and guarded `opt`/`loop` frames. Lecture 3 p.25 shows a loop; the supplied UML standard supplements its brief coverage of messages, execution specifications and fragments.
- Direct field reads/assignments are notes, not invented getter/setter calls. Library/internal arithmetic detail can be summarised explicitly; original application calls and their order must remain visible.
- The slides sometimes use colour; monochrome output is a deliberate permitted simplification. Use PlantUML with editable `.puml` sources and vector PDF export, then render and inspect the PDFs. Model the original code, including its demonstration methods and original overlap expression, rather than Q1.2 or Q2's proposed design.

## Submission prose preference from the focused review

Avoid three-part comma lists in answer prose. Use connected sentences or a simple pair instead. Do not use em dashes. Preserve numeric coordinate syntax and UML/Java parameter syntax. This preference affects the prose and diagram legends; it does not authorise changes to the independently verified Java implementation.
