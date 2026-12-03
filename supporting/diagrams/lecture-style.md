# Final diagram presentation decisions

The authoritative detailed explanation is the [diagram reading guide](../diagram-reading-guide.md). It includes exact archive paths, one-based pages and source ranges. Both final diagrams were compared with actual lecture figures, including Lecture 5's class diagram and Lecture 8's Java I/O sequence.

## Q3.1

Green concrete class boxes and blue interface boxes follow Lecture 2 page 14 and Lecture 3 page 15. Names are bold. Classes have three compartments; interfaces have a stereotype/name header and an operation compartment. Public/protected symbols use spaces. Package members remain unmarked. Return types are shown where values are returned; void suffixes are omitted, matching the selected lecture figures.

The final class diagram includes every declared field and instance operation, plus all three constructors. Constructor parameter names are the actual Java names width/height, with public markers only on Rectangle and Sprite. Pipe's constructor is package access. Constructors improve completeness for the broad coursework question; Lecture 2 page 14 demonstrates their notation.

The lecturer explicitly permits main-method omission. Static main/rectTest demonstrations remain omitted because they do not clarify the instance design; the rectTest choice is a relevance judgement. Exercise 1 page 1 and Lecture 5 page 7 support selecting relevant detail. No static member is mislabelled as an instance operation. Lecture 3 page 17 was checked for package visibility; it does not demonstrate a ~ member symbol, so none was introduced. Inherited members are not duplicated.

All four exact source relationships remain. Solid generalisation points from Sprite to Rectangle and from Pipe to Sprite. Dashed realisation points from Sprite to each interface. Every arrowhead is a hollow triangle at the superclass/interface. No ownership diamond is present.

The class diagram now uses one A3 landscape page, with more padding to accommodate constructor signatures. Exported body text is about 15.3 points and headings about 17.2 points. Exact colour values/Arial/paper size are local presentation choices, not lecture mandates. No class box is crossed by an unrelated connector.

## Q3.2

Lecture 3 page 25 supplies the yellow headers and orange loop appearance. Lecture 8 page 19 directly demonstrates typed participant headers, dashed lifelines, narrow activations and filled call heads. Exercise 1 page 1 supports a clear method-focused sequence. All three were reopened and visually compared with the final PDF in this layout pass.

The participant order is gameLoop/game/bird/pipe/placePipeTimer. The initiating timer is leftmost. Game-to-bird space contains aligned labels, self-calls and padded notes beside the executions. Notes never cover a bar. Overlapping game activations have clearly exposed offsets and separate completion bottoms.

Five options retain upper clamp, independent lower check, collision response, independent scoring and shutdown. Gravity stays outside both boundary options. Long lower/scoring guards wrap without changing their identifiers or Java meaning. The game-only frames end before bird; the pipe loop and scoring cover only relevant game/bird/pipe roles. Only shutdown must span both timers at opposite ends of the row.

Ten calls and one explicit Boolean reply remain. Six unlabelled void replies are replaced by clear bar endings, as explained in [sequence-review.md](sequence-review.md). The brief repaint/Timer.stop internals remain unexpanded. Calls retain filled heads; the dashed Boolean reply has an open head, permitted by supplementary PDF page 619. No extra advanced notation is added. Lecturer permission for conditions/loops remains separate from supplementary definition of precise opt syntax.

The intersection note is simply “Test rectangle overlap.” Detailed original helper logic belongs in the guide. The returned xOverlap && yOverlap is unchanged, so the original bug is not silently corrected.

The final one-page canvas is 1580 × 1360 points. Guard/note text is about 15.4 points; calls about 16.4 points. Explicit SVG coordinates in sequence_layout.py replace the previous automatic placement/masking for this diagram. Q3.2.puml remains a matching semantic trace; render.py exports vector PDF. No opaque label masks are required because text lies between lifelines. The class export path is retained and Q3.1 was not regenerated.
