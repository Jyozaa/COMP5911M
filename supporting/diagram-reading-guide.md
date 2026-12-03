# Reading the final coursework UML diagrams

This guide describes the final [Q3.1 class diagram](../answers/Q3.1.pdf) and [Q3.2 sequence diagram](../answers/Q3.2.pdf). Both model the **original supplied Java**, which is also the production code used by the final testing-only Q1.2 submission. Proposed Q2 classes do not appear in either diagram.

## Using the evidence

Archive paths below start at `Archive.zip`. PDF page numbers are one-based file pages. Lecture page numbers cited here agree with the visible slide numbers. The supplementary specification has different printed numbers: PDF pages 611/619/625/627 correspond to printed pages 569/577/583/585.

The linked `.txt` files contain short extracts. A prefix such as `007:` in a PDF extract is a **generated extracted-text line number**, not a printed lecture line number. PDF extraction uses `page.get_text('text', sort=False).splitlines()` with PyMuPDF. Java prefixes are the original physical source line numbers, including blank lines. PowerPoint prefixes index the extracted text; each entry also gives the actual text-box shape ID and its internal text line. The [extractor](lecture-evidence/extract.py) reproduces the evidence from the two original ZIPs. The [manifest](lecture-evidence/manifest.json) records source paths and retained ranges with checksums.

Rasterised diagrams often contribute no text to extraction. Their evidence is therefore a visible figure location, explicitly identified below. The text extracts are navigation aids for those pages, not invented transcriptions of graphical text. The original lecture PDFs remain inside Archive.zip; no link pretends that they have been copied into this repository.

## Lecturer clarification: separate assessment evidence

The [lecturer clarification record](lecturer-clarifications.md) preserves the user-supplied discussion-board quotations. Main methods are optional. Conditional and loop components may be used where needed. These statements have no supplied post URL/date/identifier and are not Archive.zip evidence. They support the assessment decisions; the lecture figures and limited supplementary references below establish the actual notation. Q1.2 retains all tests while restoring original production code; known failing tests are acceptable under the lecturer's explicit clarification.

## Part A: reading Q3.1

### Start with the boxes

Read the hierarchy from Rectangle at the upper left, through Sprite in the middle, to Pipe at the bottom. Drawable and Moveable sit above Sprite on the right. All five types are required by Q3.1.

Each green class rectangle has three compartments: its bold name; its declared attributes; its declared operations. The blue interfaces have a header containing `«interface»` and the name, followed by their operations. They have no attribute compartment. This follows the specific Drawable example on Lecture 3 page 15.

`name: Type` means an attribute with that name and type. An operation reads `name(parameterName: Type): ReturnType`. Parentheses contain parameters in their actual Java order; empty parentheses mean no parameters. A colon after the closing parenthesis introduces a returned value. Constructors use the class name and have no return type. The diagram leaves off `: void` for procedures, following the lecture figures. Java's `final` parameter modifier is also omitted at this design level.

`+` means public and `#` means protected. Both are followed by a space for readability. No `-` is needed because none of the displayed declared members is private. An unmarked package-access member remains unmarked: it has not been relabelled public. The unmarked interface operations are implicitly public, following the interface presentation in Lecture 3. Thus an absent marker alone does not establish Java access: consult the declaration and its context.

### Rectangle

Use the [original Rectangle extract](lecture-evidence/coursework-Rectangle.txt).

| Displayed element | How to read it | Original Java evidence |
| --- | --- | --- |
| `Rectangle` | Concrete geometry superclass; supplies bounds to Sprite | Class declaration, line 8 |
| `topLeftX: int` | Horizontal coordinate of the top-left corner | Field, line 10 |
| `topLeftY: int` | Vertical coordinate of the top-left corner | Field, line 13 |
| `width: int` | Horizontal extent | Field, line 16 |
| `height: int` | Vertical extent; the constructor and corner calculation establish its use | Field line 19; assignments 28–32; calculation 45–46 |
| `+ Rectangle(x: int, y: int, width: int, height: int)` | Public constructor accepting position followed by size | Lines 28–33 |
| `+ bottomRightX(): int` | Public query returning `topLeftX + width` | Lines 38–40 |
| `+ bottomRightY(): int` | Public query returning `topLeftY + height` | Lines 45–47 |
| `# valueInRange(value: int, min: int, max: int): boolean` | Protected helper testing inclusive range membership | Lines 56–58; exact expression `(value >= min) && (value <= max)` |
| `+ intersects(lhs: Rectangle): boolean` | Public overlap query taking the other rectangle as `lhs` | Lines 65–74 |
| `+ toString(): String` | Public textual representation of the four bounds | Lines 80–93 |

The four unmarked fields have package access. They have no explicit initialisers in their declarations, so the diagram does not invent defaults. Constructor assignments set the supplied values.

### Drawable

The [original Drawable extract](lecture-evidence/coursework-Drawable.txt), lines 9–10, declares a public interface with `public void draw(Graphics g)`. Read `draw(g: Graphics)` as a rendering contract accepting a Java graphics context. It promises no return value. The blue header identifies an interface rather than a concrete drawable instance. Sprite's dashed connector records its implementation of that contract.

### Moveable

The [original Moveable extract](lecture-evidence/coursework-Moveable.txt), lines 5–11, declares the interface and its `shift` contract. Read `shift(delX: int, delY: int)` as a displacement on X followed by a displacement on Y. Preserve the source spelling **Moveable**. The interface does not prescribe an implementation; Sprite supplies one.

### Sprite

Use the [original Sprite extract](lecture-evidence/coursework-Sprite.txt).

| Displayed element | How to read it | Original Java evidence |
| --- | --- | --- |
| `Sprite` | Concrete Rectangle subclass implementing both interfaces | Line 10 |
| `# img: Image` | Protected image reference | Line 11 |
| `+ Sprite(img: Image, x: int, y: int, width: int, height: int)` | Public constructor; image first, then position and size | Lines 16–19; calls `super(x, y, width, height)` before storing `img` |
| `+ draw(g: Graphics)` | Public implementation of Drawable | Lines 24–26; draws using the inherited bounds |
| `+ shift(delX: int, delY: int)` | Public implementation of Moveable | Lines 33–36; increments both inherited coordinates |

Inherited Rectangle attributes and queries are available without being repeated in Sprite's box. This keeps the hierarchy readable. The protected image is distinct from the package-access bounds.

### Pipe

Use the [original Pipe extract](lecture-evidence/coursework-Pipe.txt).

| Displayed element | How to read it | Original Java evidence |
| --- | --- | --- |
| `Pipe` | Concrete Sprite subclass with package access | Line 6 |
| `passed: boolean = false` | Package-access flag with the explicit initial value false | Line 8 |
| `Pipe(img: Image, x: int, y: int, width: int, height: int)` | Package-access constructor; forwards the five arguments to Sprite | Lines 10–12 |
| `+ toString(): String` | Public override that incorporates Sprite's inherited textual bounds and the passed flag | Lines 14–25 |

The constructor deliberately has no `+`. Neither its Java declaration nor the Pipe class declaration is public. The `= false` suffix is an initial value, not an equality test during execution.

### Follow each connector separately

| Connector | Start and destination | Reading and code |
| --- | --- | --- |
| Solid Sprite → Rectangle | From Sprite's upper-left edge to Rectangle's lower-right edge; hollow triangle at Rectangle | Sprite **extends Rectangle**. The more general type is the triangle's destination. Original Sprite line 10. |
| Dashed Sprite → Drawable | From Sprite's top to Drawable's bottom; hollow triangle at Drawable | Sprite **implements Drawable**. The dashed line identifies interface realisation. Original Sprite line 10; `draw` implementation lines 24–26. |
| Dashed Sprite → Moveable | From Sprite's upper-right area to Moveable's bottom; hollow triangle at Moveable | Sprite **implements Moveable**. Original Sprite line 10; `shift` implementation lines 33–36. |
| Solid Pipe → Sprite | From Pipe's top to Sprite's bottom; hollow triangle at Sprite | Pipe **extends Sprite**. Original Pipe line 6. Pipe therefore also inherits Rectangle geometry and the implemented contracts. |

These are four separate relationships. No line crosses an unrelated box. None is an association or ownership diamond: Java `extends` and `implements` are the actual reasons for the connectors.

### Why this member selection and presentation?

Constructors now make the creation API explicit for this broad class-diagram question. Lecture 2 page 14 demonstrates constructors using the same operation-signature form. The original names `width` and `height` are retained, despite shorter names in the lecture's different Rectangle example.

Rectangle's static `rectTest()` and `main(String[] args)` are omitted, as is Sprite's static `main(String[] args)`. They are console demonstrations discussed in Q1, with no additional inheritance relationship or game-facing operation. Their exact declarations remain visible at Rectangle lines 98–112 and Sprite lines 38–48. The lecturer explicitly confirms that main methods are optional, so the reviewed omission remains appropriate. rectTest is omitted because it is a console demonstration rather than an instance-design operation. There are no static operations accidentally presented as instance operations or requiring underlining.

Exercise 1 permits selecting relevant members for its rental-statement problem; Lecture 5's worked diagram illustrates that selection. Its constructor exemption is not a requirement to omit constructors from this different question. Here all declared instance operations and all declared fields are shown, plus the three constructors. Inherited members are not duplicated.

Package visibility `~` is not used. Lecture 3 page 17 discusses package visibility but its figure uses public/private class-export symbols, not a demonstrated `~` member example. Leaving package access unmarked avoids importing a new symbol while preserving accurate access explanations here.

The green/blue distinction and bold headings follow the lecture examples. Exact colour values, Arial, spacing and the class diagram's A3 landscape page are local presentation decisions. Colour carries no additional Java semantics. Larger paper accommodates complete signatures and internal padding without reducing them to tiny type.

## Part B: reading Q3.2

### Identify the five participants

Read from left to right: **gameLoop, game, bird, pipe, placePipeTimer**. The initiating timer is on the left and gameplay calls mainly travel rightwards. The wide game-to-bird gap reserves a separate lane for self-calls and field annotations.

| Label, left to right | Runtime role and original source |
| --- | --- |
| `gameLoop: Timer` | Main Swing timer, registered with this panel as listener. FlappyBird fields 27–28 and constructor 57–60 in the [original extract](lecture-evidence/coursework-FlappyBird.txt). |
| `game: FlappyBird` | Existing panel receiving the callback. game is an explanatory role, not a new Java variable/object. Registration passes this at line 59; callback body is 157–164. |
| `bird: Sprite` | Field bird at line 23, constructed at 44. Its overlap method is inherited from Rectangle. |
| `pipe: Pipe` | Current element of for(Pipe pipe : pipes), line 139. Each iteration can refer to another Pipe, not a permanent singleton. |
| `placePipeTimer: Timer` | Placement timer created at 49–55. Its placement callback is outside this interaction; its stop operation is included. |

Before a colon is an object role; after it is the type. Yellow bold participant headers follow Lecture 3 page 25. Lecture 8 page 19 directly demonstrates typed participants with dashed lifelines and execution rectangles. Anonymous underlined labels in that example are adapted here to named roles matching the source references.

Time runs downwards. Dashed vertical lines are lifelines. Narrow yellow rectangles are executions. The callback is the long leftmost game bar. move is offset to its right; moveBird and movePipes occupy the next offset at different times. Each offset exposes a visible strip, so nesting and each closing bottom edge remain distinguishable. Annotations sit to the right of all game bars, rather than covering them. The small intersection note is beside the bird's activation.

Solid arrows with filled heads are synchronous calls. Bent self-messages return to the same FlappyBird object. The only dashed reply is the Boolean returned by intersects. Unlabelled void replies have been omitted: the relevant bar ends at completion. Lecture 8 page 19 similarly shows execution rectangles without drawing every reply. Brief inherited repaint and Timer.stop internals remain unexpanded.

### Follow all 11 arrows

These guide numbers do not appear in the PDF. Source line numbers refer to the original supplied Java. The ten calls retain their exact receivers and order; the Boolean return is the sole explicit reply.

| Arrow | Starts → ends | Meaning and corresponding original Java | What follows |
| --- | --- | --- | --- |
| 1 | gameLoop → game | actionPerformed(e), with the event e. Timer registration is FlappyBird 59; callback is 157–164. | Starts the callback execution. |
| 2 | game → game | move(), called at 158; receives in move, 113–116. | Starts the middle game bar. |
| 3 | game → game | moveBird(), called at 114; receives in moveBird, 121–133. | Starts the inner bird-update bar. |
| 4 | game → bird | shift(0, birdVelocityY), called at 123; receives in Sprite.shift, 33–36. | Bird's short execution ends, then independent boundary options and gravity run. |
| 5 | game → game | movePipes(), called at 115; receives in movePipes, 138–151. | Starts a new inner bar after moveBird has finished. |
| 6 | game → pipe | shift(pipeVelocityX, 0), called at 140; receives in inherited Sprite.shift, 33–36. | Pipe execution ends before the collision query. |
| 7 | game → bird | intersects(pipe), called at 142; receives in inherited Rectangle.intersects, 65–74. Bird is this and the current pipe is lhs. | Bird executes the overlap query; a short note identifies its purpose. |
| 8 | bird → game | Reply xOverlap && yOverlap, Rectangle 73. | Ends the bird execution. A true reply conditionally sets gameOver; independent scoring follows. |
| 9 | game → game | repaint(), called at 159, after move has returned; receives in the panel's inherited Swing operation. | Callback remains active; checks gameOver next. No paintComponent call is invented. |
| 10 | game → placePipeTimer | stop(), called at 161 under gameOver; receives in the placement Timer. | First timer stop. |
| 11 | game → gameLoop | stop(), called at 162 under the same condition; receives in the main Timer. | Second stop. Callback's bar ends below the optional frame, corresponding to line 164. |

### Read completion from the execution bars

| Completion with no separate void-return arrow | Where to look | Original source |
| --- | --- | --- |
| Bird shift | Bottom of the short bird bar, above the upper-boundary option | Sprite 36; FlappyBird 123 |
| Pipe shift | Bottom of the short pipe bar, before intersects | Sprite 36; FlappyBird 140 |
| moveBird | Bottom of the first inner game bar, below gravity and above movePipes | FlappyBird 133 |
| movePipes | Bottom of the second inner game bar, below the entire pipe loop | FlappyBird 151 |
| move | Bottom of the middle game bar, before repaint | FlappyBird 116 |
| actionPerformed | Bottom of the callback bar, below both optional timer stops | FlappyBird 164 |

The two inner bars are separate executions, not one continuous inner method. move's bar encloses both; the callback encloses move and the later callback operations. Removing six unlabelled replies removes no operation or execution boundary. The source's void completions remain implicit.

### Read the conditions and annotations

After arrow 4 and completion of the short bird execution:

1. opt [bird.topLeftY < 0] encloses bird.topLeftY = 0 (FlappyBird 124–125).
2. A separate opt [bird.topLeftY > props.frameHeight - props.birdHeight] encloses gameOver = true (128–129). The strict greater-than test is unchanged; equality does not satisfy it. The condition wraps after > without changing its identifiers or meaning.
3. The gravity note birdVelocityY += props.gravity (132) is outside both frames. Only afterwards does the moveBird bar end. The unused separate gravity field is not substituted for props.gravity.

These are direct assignments beside the game execution, not invented setter calls. Setting gameOver here does not bypass movePipes; the original has no early return.

The orange loop after arrow 5 encloses game, bird and pipe. Both timers remain outside it. Its label [for (Pipe pipe : pipes)] is the original for-each wording, used as an iteration description rather than a Boolean Java expression. The body is skipped for an empty list. Within each iteration the pipe moves first, then the bird receives the collision query.

The short note beside the bird says “Test rectangle overlap.” Its purpose is to identify the query, not repeat defect analysis. The original calculation remains important for interpreting the result:

Rectangle's [original overlap code](lecture-evidence/coursework-Rectangle.txt), lines 67–73, uses inclusive valueInRange checks on both axes. Unqualified helper calls have the bird as receiver. The first X term tests the bird's left edge within the pipe's horizontal range; the second tests the pipe's left edge within the bird's range. The first Y term tests the bird's top within the pipe's vertical range. The second Y term tests lhs.bottomRightY(), rather than the other top edge. Each || short-circuits; both local overlap variables are computed before the final xOverlap && yOverlap. No corrected calculation is substituted in this diagram.

After arrow 8, opt [intersects(pipe) returned true] encloses gameOver = true (FlappyBird 142–143). It describes the reply already received, not another invocation or a new Java variable. It does not end iteration.

The independent scoring opt has guard [!pipe.passed && (bird.topLeftX > pipe.topLeftX + pipe.width)] (146). It wraps after && for readability. If true, score += 0.5 precedes pipe.passed = true (147–148); otherwise both are skipped. Collision and scoring can both apply in one iteration. The scoring frame spans game/bird/pipe because those objects supply the relevant fields. The pipe loop proceeds normally, with no invented break. After all iterations, movePipes ends, then move ends, then arrow 9 calls repaint.

The final opt [gameOver] encloses arrows 10 and 11 (160–163). Placement stops first; the main timer stops second. If the guard is false, neither call occurs. Callback completion is the bottom of the game bar below this frame. This frame must span both timers at opposite sides of the participant row; bird/pipe are intervening idle lifelines and receive no shutdown message.

All five independent conditional fragments and the pipe loop are retained. Orange tabs label their operators. Square brackets contain guards or the iteration description. Upper/lower/collision frames share aligned edges and stop before the bird lifeline. Text is positioned between lifelines, without opaque label masks. Notes have padding and lie beside active bars. Thin frame outlines may cross execution rectangles; no white annotation or header obscures an activation or its ending.

The final page is 1580 × 1360 points. Exported annotations/guards are about 15.4 points and calls about 16.4 points, larger than the baseline export. Exact vector placement is controlled by [sequence_layout.py](diagrams/sequence_layout.py); [Q3.2.puml](diagrams/Q3.2.puml) retains the same semantic trace. This changes placement and selected explicit replies, not Java behaviour or the UML subset.

## Part C: exact reference mapping

The table distinguishes a taught notation from its application to particular coursework identifiers. Visual positions refer to the actual lecture page, not a line number invented for a picture. Extract links identify the generated indexes explained above. “Not applicable” is used for Java source rather than fabricating a page number.

| Diagram | Element or notation | Location in final diagram | Meaning | Exact archive path | PDF page or slide | Exact supporting lines or visual location | Supporting evidence | Source category |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q3.1 | Rectangles with three compartments | Rectangle, Sprite and Pipe | Name above attributes above operations | `WEEK 2/ASE_Lect03.pdf` | PDF 9, “Class Diagrams: Basic Features” | [Extract](lecture-evidence/ASE_Lect03-p09.txt) 2–6 | “Rectangle with three stacked compartments”; attributes in middle, operations at bottom | Directly taught in lecture |
| Q3.1 | `name: Type`, parameters and returned types | All member compartments | Typed implementation detail | `WEEK 2/ASE_Lect03.pdf` | PDF 10, “Adding Detail” | [Extract](lecture-evidence/ASE_Lect03-p10.txt) 2–6 | Fields can have types/defaults; methods can have typed parameter lists and return types | Directly taught in lecture |
| Q3.1 | Colons, parentheses and comma-separated parameters | All operation signatures | Operation name, argument names/types and optional returned type | `WEEK 1/ASE_Lect02.pdf` | PDF 14, heading/callout “Shape has a draw method, which is overridden in subclasses” | [Page locator](lecture-evidence/ASE_Lect02-p14.txt); Shape upper-left and Rectangle lower-right | Visible `+ Shape(x: int, y: int, fill: Color)` and `+ getWidth(): int` | Demonstrated in lecture example |
| Q3.1 | `+` and `#` | Public operations; img/valueInRange | Public and protected visibility | `WEEK 2/ASE_Lect03.pdf` | PDF 10, “Adding Detail” | [Extract](lecture-evidence/ASE_Lect03-p10.txt) 7 | Bullet specifies + public, - private, # protected | Directly taught in lecture |
| Q3.1 | Spaces after symbols; bold names; aligned members | All boxes | Readable member/header separation | `WEEK 1/ASE_Lect02.pdf` | PDF 14 | [Page locator](lecture-evidence/ASE_Lect02-p14.txt); lower green Circle and Rectangle boxes | Names are bold/centred; member text is left aligned; spaces follow + and - | Demonstrated in lecture example |
| Q3.1 | Green class fills and blue interface fills | Three classes versus two interfaces | Lecture-inspired type distinction | `WEEK 2/ASE_Lect03.pdf` | PDF 15, “Special Syntax” | [Extract](lecture-evidence/ASE_Lect03-p15.txt); green Shape at left, blue Drawable at right | Coloured rectangular boxes with matching borders; colour itself is not a Java semantic | Demonstrated in lecture example |
| Q3.1 | `«interface»`; two compartments | Drawable and Moveable | Interface contract with methods and no attribute compartment | `WEEK 2/ASE_Lect03.pdf` | PDF 15, “Special Syntax” | [Extract](lecture-evidence/ASE_Lect03-p15.txt) 4–8; right-hand blue Drawable | “Use a stereotype to indicate an interface”; “no middle section” | Directly taught in lecture |
| Q3.1 | Bold upright interface heading; no +/void on interface operation | Drawable and Moveable | Selected lecture shorthand for implicit public contract methods | `WEEK 2/ASE_Lect03.pdf` | PDF 15, “Special Syntax” | Right-hand Drawable figure; [page locator](lecture-evidence/ASE_Lect03-p15.txt) | Header displays bold `«interface»`/Drawable; operation reads `draw(context: Graphics2D)` | Demonstrated in lecture example |
| Q3.1 | Omitted `: void` on procedures | draw and shift | No returned value | `WEEK 1/ASE_Lect02.pdf` | PDF 14 | Lower class operations; [page locator](lecture-evidence/ASE_Lect02-p14.txt) | `+ draw(context: Graphics2D)` has no void suffix | Demonstrated in lecture example |
| Q3.1 | Constructor signature with no returned type | Each class operation compartment | Creation parameters | `WEEK 1/ASE_Lect02.pdf` | PDF 14 | Lower-right Rectangle constructor; [page locator](lecture-evidence/ASE_Lect02-p14.txt) | Constructor shares the class name and uses typed parameters | Demonstrated in lecture example |
| Q3.1 | Java constructor mapping | The three constructor rows | UML signatures abstract actual Java declarations | `WEEK 1/Lect02_sample.zip → Lect02_sample/pic2/Rectangle.java` | Not applicable (Java) | [Original source extract](lecture-evidence/lecture-Rectangle.txt) 11–24, 36–40 | `extends Shape implements Drawable`; explicit Rectangle constructors and `super(...)` | Supported by lecture code |
| Q3.1 | Solid line with hollow triangle | Sprite→Rectangle; Pipe→Sprite | Generalisation, triangle towards superclass | `WEEK 2/ASE_Lect03.pdf` | PDF 11, “Relationships” | [Extract](lecture-evidence/ASE_Lect03-p11.txt) 10–13 | “Solid line with unfilled triangular arrowhead, pointing at the more general class” | Directly taught in lecture |
| Q3.1 | Dashed line with hollow triangle | Sprite→Drawable; Sprite→Moveable | Interface implementation | `WEEK 1/ASE_Lect02.pdf` | PDF 20, “The Solution: Interfaces” | [Extract](lecture-evidence/ASE_Lect02-p20.txt) 2–5; centre figure | Dashed lines from Image/Circle/Rectangle join below a hollow triangle pointing at Drawable | Demonstrated in lecture example |
| Q3.1 | Selective operations; omitted demonstrations and inherited duplicates | All member lists | Relevant design detail without an exhaustive implementation listing | `WEEK 2/ASE_Lect03.pdf` | PDF 7, “Agile Perspective” | [Extract](lecture-evidence/ASE_Lect03-p07.txt) 2–7 | Small subset; use only as much detail as needed | Directly taught in lecture |
| Q3.1 | Selective member detail | Three constructor additions; omitted static methods | Select detail for this question's purpose | `WEEK 2/Exercise 1.pdf` | PDF 1, “Exercise 1: Creating Diagrams” | [Extract](lecture-evidence/Exercise-1-p01.txt) 15–22 | Worksheet restricts its diagram to rental-statement-relevant members; its constructor omission is context-specific | Demonstrated in worksheet |
| Q3.1 | Selective worked class diagram | Justification for excluding console demos | Concrete example of a reduced API view | `WEEK 3/ASE_Lect05.pdf` | PDF 7, “Class Diagram” | [Page locator](lecture-evidence/ASE_Lect05-p07.txt); Customer upper-left, Rental upper-right, Car lower-right | Customer lists addRental/statement; Rental and Car show selected fields; constructors absent | Demonstrated in worked solution |
| Q3.1 | Relationship to omitted source members in that example | Member-selection reasoning | Worked diagram deliberately does not list all source operations | `WEEK 2/exercise1.zip → exercise1/Customer.java` | Not applicable (Java) | [Original source extract](lecture-evidence/lecture-Customer.txt) 9–22 | Customer has constructor/getName/addRental/statement; Lecture 5's figure selects only the latter two | Supported by lecture code |
| Q3.1 | Unmarked package members; no `~` | Rectangle fields; Pipe flag/constructor | Preserve package access without unsupported extra notation | `WEEK 2/ASE_Lect03.pdf` | PDF 17, “Package Examples” | [Extract](lecture-evidence/ASE_Lect03-p17.txt) 2–3; upper-right Membership package | Figure demonstrates + and - exported class names; no ~ member symbol is shown there | Coursework-specific application |
| Q3.1 | Actual Rectangle names and visibility | Upper-left class | Original fields and all instance operations, plus constructor | `COMP5911_CourseWork_code_26.zip → src/Rectangle.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-Rectangle.txt) 8–93; static declarations 98–112 | Exact names/types/parameters; range returns boolean; public constructor at 28 | Coursework-specific application |
| Q3.1 | Actual interface declarations | Blue boxes | Exact public contracts | `COMP5911_CourseWork_code_26.zip → src/Drawable.java`; `COMP5911_CourseWork_code_26.zip → src/Moveable.java` | Not applicable (Java) | [Drawable](lecture-evidence/coursework-Drawable.txt) 9–10; [Moveable](lecture-evidence/coursework-Moveable.txt) 5–11 | `draw(Graphics g)`; `shift(final int delX, final int delY)` | Coursework-specific application |
| Q3.1 | Actual Sprite members and three outgoing connectors | Middle class and its upper connectors | Image-bearing movable/drawable Rectangle | `COMP5911_CourseWork_code_26.zip → src/Sprite.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-Sprite.txt) 10–36 | `extends Rectangle implements Drawable, Moveable`; protected img; public constructor/draw/shift | Coursework-specific application |
| Q3.1 | `passed: boolean = false`; package constructor; override | Bottom class and its connector | Exact Pipe initialisation and extension | `COMP5911_CourseWork_code_26.zip → src/Pipe.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-Pipe.txt) 6–25 | `class Pipe extends Sprite`; flag initialiser at 8; constructor at 10; toString at 15 | Coursework-specific application |
| Q3.2 | Top-to-bottom message sequence | Entire interaction | Messages exchanged by objects in time order | `WEEK 2/ASE_Lect03.pdf` | PDF 25, “Useful Behavioural Diagrams” | [Extract](lecture-evidence/ASE_Lect03-p25.txt) 2–5; upper-right figure | Text defines a sequence diagram; figure stacks messages vertically | Directly taught in lecture |
| Q3.2 | Method-focused scope | move with callback context | Explain what happens when a method is invoked | `WEEK 2/Exercise 1.pdf` | PDF 1, “Exercise 1: Creating Diagrams” | [Extract](lecture-evidence/Exercise-1-p01.txt) 21–22 | Sequence diagram for invocation of Customer.statement | Demonstrated in worksheet |
| Q3.2 | Yellow rectangular headers and bold participant names | Five headers | Participants in the interaction | `WEEK 2/ASE_Lect03.pdf` | PDF 25, “Useful Behavioural Diagrams” | Upper-right sender/receiver headers; [page locator](lecture-evidence/ASE_Lect03-p25.txt) | Pale yellow headers with bold text | Demonstrated in lecture example |
| Q3.2 | Horizontal method labels and orange loop outline | Calls; large pipe loop | Calls across participants and repeated region | `WEEK 2/ASE_Lect03.pdf` | PDF 25, “Useful Behavioural Diagrams” | Upper-right figure: Call/AckCall(params), orange loop enclosing Data/AckData | Labels above horizontal messages; orange loop rectangle | Demonstrated in lecture example |
| Q3.2 | Typed participants, dashed lifelines and activation bars | Headers and vertical tracks | Object type, existence through time and execution | `WEEK 4/ASE_Lect08.pdf` | PDF 19, “Example: Java I/O” | [Extract](lecture-evidence/ASE_Lect08-p19.txt); three headers and vertical tracks | `:DataInputStream`, `:ZipInputStream`, `:FileInputStream`; dashed lines; narrow green execution rectangles | Demonstrated in lecture example |
| Q3.2 | Filled synchronous arrowheads | Ten solid call arrows | Calls wait for the receiving operation | `WEEK 4/ASE_Lect08.pdf` | PDF 19, “Example: Java I/O” | Three `read` arrows across the top half | Black filled triangles; nested delegation executions | Demonstrated in lecture example |
| Q3.2 | Dashed Boolean reply | Boolean reply from intersects | Value returned to caller | `WEEK 2/UMLSpec2_5_1.pdf` | PDF 619, printed 577, message notation | [Extract](lecture-evidence/UMLSpec-p619.txt) 4–6 | Synchronous message has filled head; reply has dashed line with open or filled head | Supplementary reference only |
| Q3.2 | Implicit void completion at bar endings | Short bird/pipe bars; nested game bars and final callback ending | Completion without separate unlabelled reply messages | `WEEK 4/ASE_Lect08.pdf` | PDF 19, “Example: Java I/O” | [Page locator](lecture-evidence/ASE_Lect08-p19.txt); three vertical execution rectangles below the read calls | Bars end at different heights; no explicit return arrows are drawn in that example | Demonstrated in lecture example |
| Q3.2 | Offset overlapping activations for self-calls | game during move/moveBird/movePipes | Nested executions on the same object | `WEEK 2/UMLSpec2_5_1.pdf` | PDF 611, printed 569, §17.2.4.4 | [Extract](lecture-evidence/UMLSpec-p611.txt) 7, 14–16; Figure 17.2 | Thin execution rectangles; overlapping executions drawn as overlapping rectangles | Supplementary reference only |
| Q3.2 | `opt` and tabbed frame headers | Two boundary frames, collision response, scoring and final timer frame | Execute enclosed work or nothing | `WEEK 2/UMLSpec2_5_1.pdf` | PDF 625, printed 583, §17.6.3.8 | [Extract](lecture-evidence/UMLSpec-p625.txt) 19–23 | Option has one operand or no behaviour | Supplementary reference only |
| Q3.2 | Square-bracket guards and solid tabbed rectangle | All five opt headers | Conditions on the enclosed work | `WEEK 2/UMLSpec2_5_1.pdf` | PDF 627, printed 585, §§17.6.4.2–3 | [Extract](lecture-evidence/UMLSpec-p627.txt) 15–22 | Constraint in square brackets; solid outline with operator in upper-left pentagon | Supplementary reference only |
| Q3.2 | Named object/type labels and bent self-calls | game header; move/moveBird/movePipes/repaint | Existing object roles and calls to the same receiver | `COMP5911_CourseWork_code_26.zip → src/FlappyBird.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-FlappyBird.txt) 23–28, 44, 59, 113–115, 157–159 | Fields establish objects; timer registers this; move and callback call own methods | Coursework-specific application |
| Q3.2 | Bird shift, boundary options and gravity note | Upper third | Exact movement order and direct field writes | `COMP5911_CourseWork_code_26.zip → src/FlappyBird.java`; `COMP5911_CourseWork_code_26.zip → src/Sprite.java` | Not applicable (Java) | [FlappyBird](lecture-evidence/coursework-FlappyBird.txt) 121–133; [Sprite](lecture-evidence/coursework-Sprite.txt) 33–36 | shift first; `< 0` clamp; strict `>` lower check; `+= props.gravity` last | Coursework-specific application |
| Q3.2 | Iteration label and pipe shift | Outer orange loop | Per-pipe work with no early exit | `COMP5911_CourseWork_code_26.zip → src/FlappyBird.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-FlappyBird.txt) 138–151 | `for(Pipe pipe : pipes)` then `pipe.shift(pipeVelocityX, 0)` | Coursework-specific application |
| Q3.2 | Collision note and returned Boolean | Beside bird activation, inside pipe loop | Public overlap query and its original returned expression | `COMP5911_CourseWork_code_26.zip → src/Rectangle.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-Rectangle.txt) 56–58, 65–74 | Original second Y term uses lhs.bottomRightY(); return xOverlap && yOverlap | Coursework-specific application |
| Q3.2 | Collision assignment; scoring guard and assignments | Collision opt and independent scoring opt | Independent collision and score conditions | `COMP5911_CourseWork_code_26.zip → src/FlappyBird.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-FlappyBird.txt) 142–149 | Collision sets gameOver; separate if increments score by 0.5 and sets passed true | Coursework-specific application |
| Q3.2 | repaint then conditional stops then callback bar ending | Bottom third | Completion order of the timer callback | `COMP5911_CourseWork_code_26.zip → src/FlappyBird.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-FlappyBird.txt) 157–164 | move; repaint; if gameOver stop placement before gameLoop; closing brace | Coursework-specific application |
| Q3.2 | White explanatory rectangles | Notes beside game and bird executions | Readable commentary, not extra calls | `WEEK 4/ASE_Lect08.pdf` | PDF 19, “Example: Java I/O” | [Page locator](lecture-evidence/ASE_Lect08-p19.txt); central blue callout | Lecture uses an explanatory callout for delegation; final plain rectangles are a local adaptation, not a claim of formal Note syntax | Coursework-specific application |
| Both | Titles, exact palette, Arial, line weights, padding and canvas sizes | Entire pages | Legible presentation without additional model semantics | `WEEK 2/ASE_Lect03.pdf` | PDF 7, “Agile Perspective” | [Extract](lecture-evidence/ASE_Lect03-p07.txt) 4–9 | Teaching values useful detail over fancy tools; exact rendering settings and explicit placement are local readability decisions | Coursework-specific application |

### Additional teaching-code checks for the associated answers

These support the Q1 testing style and help distinguish teaching conventions from new coursework scenarios. They are not claimed as UML symbols.

| Exact nested path within Archive.zip | Verified original source lines | What was used |
| --- | --- | --- |
| `WEEK 3/exercise3(1).zip → exercise3/exercise3_junit4/src/CarTest.java` | [Extract](lecture-evidence/CarTest.txt) 5–29 | Static Hamcrest imports; public test class; public void @Test methods named creation/changePriceCode |
| `WEEK 3/exercise3(1).zip → exercise3/exercise3_junit4/src/RentalTest.java` | [Extract](lecture-evidence/RentalTest.txt) 5–17 | sameInstance checks retained object identity |
| `WEEK 3/exercise3(1).zip → exercise3/exercise3_junit4/src/CustomerTest.java` | [Extract](lecture-evidence/CustomerTest.txt) 5–34 | Separate test class and concise behaviour names, with direct expected-value assertions |
| `WEEK 3/exercise2.zip → exercise2/src/MoneyTest.java` | [Extract](lecture-evidence/MoneyTest.txt) 12–27, 35–41 | Fixture setup and creation/stringConversion tests; this example uses Jupiter rather than the coursework's JUnit 4 |
| `WEEK 3/lecture_05_demo.zip → lecture_05_demo/step3/src/CarTest.java` | [Extract](lecture-evidence/demo-CarTest.txt) 8–28 | BeforeEach fixture, then concise test methods; adapted to Before for JUnit 4 |

The newly added crossing/small-overlap cases are applications of the taught boundary-testing method. They are not claimed to be prescribed worksheet tests. The image-reference assertion uses the same matcher demonstrated by RentalTest.

## Part D: lecture-alignment assessment

The class compartments and typed signatures directly match Lecture 3. Green concrete classes and blue interfaces follow the actual figures, with both interface header lines bold and upright. Generalisation and implementation arrows match Lectures 2–3. Constructors follow Lecture 2's signatures. The member-selection reasoning follows the worksheet and Lecture 5's worked example, adapted to the broader coursework question.

The sequence diagram takes its yellow headers and orange loop from Lecture 3 page 25. Lecture 8 page 19 supplies stronger direct evidence for dashed lifelines and activations than the small Lecture 3 illustration alone. The final diagram adapts that example's green activations to the yellow palette. It uses named object roles rather than anonymous underlined type labels. Colours and underlining in that different example are not treated as requirements for this diagram.

The lecturer explicitly permits conditional and loop components when useful. The precise dashed-reply convention, overlapping executions and opt/guard syntax still use supplementary clarification. The Boolean reply communicates the overlap result; offset bars and their endings communicate nested execution and completion before repaint. Five separate opt frames represent independent upper/lower checks, collision response, scoring and timer shutdown. Their bodies contain direct field updates or the existing timer messages. Gravity stays outside the boundary options. This permission is recorded separately from the specification that defines precise syntax.

The loop's Java `for` label is a readable application of a demonstrated loop, rather than a formal Boolean guard. The collision guard describes the previous reply in words and does not invent a local variable. Direct field updates are compact annotations. Their expressions come from the original source. Detailed asymmetric Y logic remains in this guide; the PDF shows only the public query and its original returned expression. The geometry helper is intentionally summarised at the public-operation boundary. Every message receiver and argument remains identifiable.

No ref/sd interaction frame, ownership diamond, speculative multiplicity or new architectural pattern was added. There are no static operations requiring underlining, and no package-access `~` was introduced. The source does not justify abstract classes or duplicate inherited members in Q3.1. These omissions keep the diagrams close to the taught subset while retaining the declarations and execution needed by the questions.

Weeks 7–10 were surveyed for additional relevant modelling conventions. Their architecture/dataflow material did not justify expanding these diagrams. In particular, `WEEK 8/ASE_Lect15.pdf`, PDF page 10, “Example Closed Layers”, explicitly says its arrows represent data/control flow, “not UML structure”. Those arrows were not reused as class relationships. Lecture 13 page 10 concerns architectural shape; Lecture 17 page 10 concerns dataflow scheduling. Lecture 18 page 11 and Lecture 19 page 3 concern broader deployment architecture. These are not evidence for adding more notation to this small game model.

The final Q3.2 PDF was compared with the reopened teaching examples, then inspected as a whole page and at enlarged resolution. Its participant row starts with the initiating timer and gameplay calls travel mainly rightwards. Annotations are beside executions, matching the teaching emphasis on clear exchanges between objects. Long guards wrap into two lines, and notes no longer mask the nested bars. There are ten call arrows and one Boolean reply; all six removed void replies are represented by bar endings. Q3.1 and every other answer remain unchanged.
