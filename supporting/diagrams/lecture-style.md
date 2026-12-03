# Diagram conventions and selected detail

This revision follows the user's 3 December instruction to prioritise the actual teaching examples. It supersedes the earlier preference for comprehensive formal UML. Previous PDFs and sources remain available at Git `03d59ad`; the first pass is also retained at `2616fe9`.

All listed pages were freshly rendered from the Archive.zip extraction and visually examined before the sources were edited.

## Q3.1

| Actual lecture reference | Visible convention adopted |
| --- | --- |
| Lecture 2 p.6 | Named class with separate field and operation compartments; members left-aligned |
| Lecture 2 p.14 | Bold class names; light green concrete-class boxes; parameter types in operation signatures |
| Lecture 2 p.17 | Distinction between abstract and concrete methods; none of the three concrete classes here is marked abstract |
| Lecture 2 pp.19–20 | Interface as a polymorphic contract; dashed realisation ending in a hollow triangle |
| Lecture 3 pp.9–10 | Rectangular compartments; type/default notation; spaces after visibility signs; omission of void return types |
| Lecture 3 pp.11–12 | Solid generalisation with hollow triangle pointing towards the superclass |
| Lecture 3 p.15 | Blue interface box with bold stereotype and name; operation compartment only; no visibility/void annotations on its method |
| Lecture 3 p.7; Exercise 1 p.1 | Select only the detail useful to the model; constructors are explicitly optional in the exercise |

The three concrete classes are green (`#ADEDDD`), with green borders. The two interfaces are blue (`#ADE5F7`), with blue borders. These colours are selected from the appearance of the lecture palette; they are not claimed to be exact theme colour values. Arial is used for its plain sans-serif appearance. There are no icons or gradients.

All original declared fields remain shown. Package access is unspecified, as requested, rather than represented by `~`. Public operations retain `+`; protected members retain `#`. No private member exists among the displayed declarations. No inherited member is unnecessarily repeated.

The useful geometry operations remain, including valueInRange because it underpins collision checks. The draw/shift contracts remain. Pipe's toString override remains visible. All shown operation identifiers and parameter types match the original Java. Constructors are omitted: this diagram communicates the shape/movement hierarchy rather than object initialisation. The legacy main/rectTest demonstrations are also omitted because they do not define that design. Consequently no static operation remains in the diagram, so none is incorrectly presented as an instance method. Return types remain for value-returning operations; void suffixes are omitted.

All four original relationships are preserved: Sprite generalises to Rectangle; Pipe generalises to Sprite; Sprite realises each of Drawable and Moveable. No ownership diamond is added. No lengthy notation legend or Git reference appears in the answer PDF.

PlantUML generates the geometry. The supplied render.py restores the spaces PlantUML strips after visibility symbols. It also makes the interface's two header lines upright and bold, matching Lecture 3 p.15 rather than PlantUML's default italic styling. This is a formatting adjustment only.

Q3.1 is one A4 landscape page. Its body text is approximately 14.7 pt; the title is approximately 12.8 pt. Both interface compartments were checked at native size, as were all arrowheads and field/method labels.

## Q3.2: final QA state

Lecture 3 p.25 remains the source for the pale yellow participant rectangles and bold labels. Its orange frame appearance is retained for the pipe loop and necessary options. The final PDF is one A3 landscape sheet. It contains the same five callback-path participants, with the timers placed together to the left so they remain outside the pipe loop.

Final QA uses thin dashed lifelines, following the supplied UML specification's table on PDF p.638, to distinguish object existence from the yellow execution bars. Explicit dashed self-replies close moveBird after the field updates, then close movePipes and move before repaint. The callback bar continues through both timer stops. The void returns from repaint and stop remain implicit.

The two optional fragments are necessary for independent scoring and timer stopping. Their guards follow §17.6.4.2 (PDF p.627); optional semantics appear in §17.6.3.8 (PDF p.625). Nested bars use §17.2.4.4 (PDF p.611), while call/reply arrowheads follow §17.4.4 (PDF p.619). These are targeted supplements to the short lecture figure.

Direct field updates stay in compact rectangular annotations. The intersection summary now says that each axis is checked with valueInRange and explicitly retains the original Y-overlap defect. Its result is xOverlap && yOverlap. Omitting every helper call applies Lecture 3 p.7 and Exercise 1 p.1's selective-detail guidance; it does not replace the original implementation with its correction.

The original long helper annotation and implicit nested boundaries were presentation weaknesses, rather than new Java defects. See sequence-review.md for the final seventeen-arrow audit. Q3.1 remains byte-identical to the preferred lecture-style version.
