# Final diagram presentation decisions

The authoritative detailed explanation is the [diagram reading guide](../diagram-reading-guide.md). It includes exact archive paths, one-based pages and source ranges. Both final diagrams were compared with actual lecture figures, including Lecture 5's class diagram and Lecture 8's Java I/O sequence.

## Q3.1

Green concrete class boxes and blue interface boxes follow Lecture 2 page 14 and Lecture 3 page 15. Names are bold. Classes have three compartments; interfaces have a stereotype/name header and an operation compartment. Public/protected symbols use spaces. Package members remain unmarked. Return types are shown where values are returned; void suffixes are omitted, matching the selected lecture figures.

The final class diagram includes every declared field and instance operation, plus all three constructors. Constructor parameter names are the actual Java names width/height, with public markers only on Rectangle and Sprite. Pipe's constructor is package access. Constructors improve completeness for the broad coursework question; Lecture 2 page 14 demonstrates their notation.

Static main/rectTest demonstrations remain omitted because they do not clarify the instance design. Exercise 1 page 1 and Lecture 5 page 7 support selecting relevant detail. No static member is mislabelled as an instance operation. Lecture 3 page 17 was checked for package visibility; it does not demonstrate a ~ member symbol, so none was introduced. Inherited members are not duplicated.

All four exact source relationships remain. Solid generalisation points from Sprite to Rectangle and from Pipe to Sprite. Dashed realisation points from Sprite to each interface. Every arrowhead is a hollow triangle at the superclass/interface. No ownership diamond is present.

The class diagram now uses one A3 landscape page, with more padding to accommodate constructor signatures. Exported body text is about 15.3 points and headings about 17.2 points. Exact colour values/Arial/paper size are local presentation choices, not lecture mandates. No class box is crossed by an unrelated connector.

## Q3.2

Lecture 3 page 25 supplies the yellow headers and orange loop appearance. Lecture 8 page 19 directly demonstrates typed participant headers, dashed lifelines and narrow activations. The final diagram uses named roles and yellow activations to maintain its selected palette. The primary examples do not establish every detailed fragment/reply convention.

Supplementary clarification is limited to overlapping executions (spec PDF 611), dashed replies (619), opt semantics (625) and precise guard/tabbed-frame form (627). Two options communicate independent scoring and timer stopping. Further frames for simple field updates were unnecessary.

The helper annotation describes the actual source: its second Y comparison uses lhs.bottomRightY(). It does not contain implementation-history commentary and does not substitute corrected Q1.2 logic. Every geometry helper call remains summarised at the public intersects boundary. No ref/sd frame or second page is added.

The final sequence is one A3 landscape page, with ten calls and seven explicit replies. moveBird, movePipes and move end before their callers continue. Callback activation remains through both timer stops. Every arrow is audited in [sequence-review.md](sequence-review.md).

The renderer preserves vector output and selectable text. It restores spaces stripped by PlantUML and centres the bold interface headers. Guard backgrounds remain inside orange borders so long conditions stay legible without erasing the frames. Re-render after source changes and inspect the exported PDF, rather than relying on successful generation alone.
