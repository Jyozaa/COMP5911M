# Verified teaching reference index

The detailed final UML mapping is in [diagram-reading-guide.md](diagram-reading-guide.md), Part C. All lecture paths below are exact paths inside Archive.zip. Pages/slides are one-based. Linked extract numbers are generated text indexes; Java numbers are original physical lines. Visual figures have positions rather than fabricated text citations.

| Answer | Exact source and location | Evidence used |
| --- | --- | --- |
| Q1.1/Q1.2/Q3.3 | `WEEK 2/ASE_Lect04.pdf`, PDF 5, “Refactoring” | [Extract](lecture-evidence/ASE_Lect04-p05.txt) 3–9: internal restructuring without changing observable behaviour |
| Q1.1/Q1.2 | Same PDF, page 9, “JUnit4 Example” | [Extract](lecture-evidence/ASE_Lect04-p09.txt) 3–16: Before/Test/public void assertion example |
| Q1.1/Q1.2 | Same PDF, page 12, “Writing Tests: The ‘Four As’” | [Extract](lecture-evidence/ASE_Lect04-p12.txt) 2–8: Assume, Arrange, Act, Assert |
| Q1.2 | Same PDF, page 14, “Hamcrest” | [Extract](lecture-evidence/ASE_Lect04-p14.txt) 2–5: assertThat and is/sameInstance |
| Q1.2 | `WEEK 3/exercise3(1).zip → exercise3/exercise3_junit4/src/CarTest.java` | [Extract](lecture-evidence/CarTest.txt) 5–29: imports, public @Test methods and concise names |
| Q1.2 | Same nested ZIP directory, `RentalTest.java` | [Extract](lecture-evidence/RentalTest.txt) 5–17: sameInstance |
| Q1.2 | Same nested ZIP directory, `CustomerTest.java` | [Extract](lecture-evidence/CustomerTest.txt) 5–34: separate class and behaviour-oriented names |
| Q1.2 | `WEEK 3/exercise2.zip → exercise2/src/MoneyTest.java` | [Extract](lecture-evidence/MoneyTest.txt) 12–27: fixtures/creation; 35–41: stringConversion; Jupiter adapted to JUnit 4 |
| Q1.2 | `WEEK 3/lecture_05_demo.zip → lecture_05_demo/step3/src/CarTest.java` | [Extract](lecture-evidence/demo-CarTest.txt) 8–28: fixture-based tests |
| Q2 | `WEEK 4/ASE_Lect07.pdf`, PDF 15, “Our Final Solution” | [Page locator](lecture-evidence/ASE_Lect07-p15.txt); upper-left fight callout invokes weapon.use(); middle GameCharacter/Weapon; concrete weapons at right |
| Q2 | Same PDF, page 16, “As Code” | [Extract](lecture-evidence/ASE_Lect07-p16.txt) 2–14: private Weapon and setWeapon |
| Q2 | Same PDF, page 17, “The Strategy Pattern” | [Extract](lecture-evidence/ASE_Lect07-p17.txt) 3–12: varying algorithms, interface, concrete implementations and context reference |
| Q2/Q3.3 | `WEEK 5/ASE_Lect09.pdf`, PDF 9, “Single Responsibility Principle” | [Extract](lecture-evidence/ASE_Lect09-p09.txt) 2–6: one unified source of changes; one actor |
| Q2 | Same PDF, page 18, “Dependency Inversion Principle” | [Extract](lecture-evidence/ASE_Lect09-p18.txt) 3–9: depend on abstractions, especially for volatile behaviour |
| Q2 | `WEEK 5/ASE_Lect10.pptx`, slide 5, “Open-Closed Principle (OCP)” | [Extract](lecture-evidence/ASE_Lect10-slide05.txt) 5–7; original shape_id 75: extension without modification |
| Q2/Q3.3 | Same PowerPoint, slides 7/15, “How Do We Achieve This?” / “Satisfying OCP” | Slide 7 lower bullet area separates actor-related changes (SRP) and dependencies (DIP); slide 15 first bullet separates functionality by how/why/when it changes. Reopened text and Quick Look visual preview. |
| Q3.3 | `WEEK 6/ASE_Lect11.pdf`, PDF 4, “Objectives” | [Extract](lecture-evidence/ASE_Lect11-p04.txt) 7–13: coupling as interdependence; cohesion around a single purpose |

## UML source hierarchy

The coursework brief/Gradescope define what to answer. Lectures 2–3 establish class notation. Lecture 3 page 25 and Exercise 1 page 1 establish method-sequence scope and visual style. Lecture 5 page 7 is the worked selective class diagram. Lecture 8 page 19 supplies a further sequence example with typed objects and executions. These take precedence over the supplementary specification.

The guide identifies exact evidence for every convention and every source-specific field/message. Supplementary-only rows are marked explicitly. Java declarations and original control flow are authoritative for the actual game. The final testing-only Q1.2 submission also uses that original production code; a temporary corrected copy is diagnostic evidence only.

## Later-week survey

Weeks 7–10 were reviewed for additional relevant modelling material. Lecture 13 page 10 describes architectural shape. Lecture 15 page 10, “Example Closed Layers”, explicitly labels its arrows data/control flow rather than UML structure. Lecture 17 page 10 discusses dataflow scheduling. Lecture 18 page 11 and Lecture 19 page 3 concern wider deployment architecture. None justifies adding architectural patterns or unrelated arrows to the coursework diagrams.

The survey is a relevance check, not a claim that every slide is a UML lesson. No external tutorial was used. Actual nested Java examples were inspected rather than assuming that an illustrative name existed in an archive: GameCharacter/Weapon's pertinent code is on Lecture 7 pages 15–16; Lect07Examples.zip contains different UI examples.

## Separate lecturer clarification

The [user-supplied discussion-board quotations](lecturer-clarifications.md) permit original-code test failures, optional main methods and conditional/loop components where useful. They are assessment evidence outside Archive.zip. No post URL/date/identifier was provided. Permission for conditions is distinct from the supplementary specification defining precise opt syntax.
