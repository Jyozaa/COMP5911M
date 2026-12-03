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

| Label, left to right | Runtime role and source |
| --- | --- |
| `bird: Sprite` | The bird object stored in field `bird` (line 23), created as a Sprite (line 44). Its `intersects` operation is inherited from Rectangle. |
| `pipe: Pipe` | The current element selected by `for(Pipe pipe : pipes)` at line 139. Repeated loop iterations can refer to different Pipe objects; the label is the iteration role, not an extra permanent singleton. |
| `game: FlappyBird` | The existing panel receiving the callback. `game` is a diagram role name, not a Java field or an additional object. Line 59 passes `this` as the listener; lines 157–164 implement that listener. |
| `placePipeTimer: Timer` | Separate pipe-placement timer, created at lines 49–55; shown here because the callback can stop it. Its own placement callback is outside this interaction. |
| `gameLoop: Timer` | Swing timer providing the main callback. FlappyBird fields 27–28 and constructor lines 57–60 in the [original FlappyBird extract](lecture-evidence/coursework-FlappyBird.txt). |

A label before a colon identifies an object role; the label after it gives the type. The familiar yellow headers come from Lecture 3 page 25. Lecture 8 page 19 additionally demonstrates typed participant headers, dashed lifelines and execution bars. Its underlined anonymous headers are not copied exactly: this diagram uses named roles to match the source variables.

Time runs down the page. A thin dashed vertical line is the participant's lifeline. A narrow yellow rectangle is an execution activation. The long game activation lasts from callback entry to callback completion. Offset activations show nested `move()` and then either `moveBird()` or `movePipes()`. The bird has separate activations for `shift` and `intersects`; the pipe has one for `shift` within each iteration.

A solid message arrow is a synchronous call. A bent arrow returning to the game lifeline is a self-call on the same FlappyBird object. Dashed arrows are replies, not extra Java method invocations. Unlabelled replies carry no value because their operations return void. Only the collision reply is labelled with a returned Boolean expression. Brief `repaint` and timer operations do not receive extra execution rectangles or individual return arrows; the diagram omits that library detail.

### Follow all 17 arrows

Numbers below identify arrows for this guide; they are not extra labels in the PDF. Source ranges refer to the original extracts. A completion arrow corresponds to reaching the method's end, even when Java has no explicit `return;`.

| Arrow | Starts → ends | Meaning, containing Java method and receiving method | What follows |
| --- | --- | --- | --- |
| 1 | gameLoop → game | `actionPerformed(e)`. Timer callback to `FlappyBird.actionPerformed(ActionEvent e)`. Listener registration: FlappyBird 59; callback body: 157–164. `e` is the event argument. | Starts the callback activation; calls move. |
| 2 | game → game | `move()`. Call inside `actionPerformed`, line 158; receives in FlappyBird.move, lines 113–116. | Starts the nested move activation. |
| 3 | game → game | `moveBird()`. Call inside move, line 114; receives in FlappyBird.moveBird, lines 121–133. | Starts a further nested activation; shifts the bird. |
| 4 | game → bird | `shift(0, birdVelocityY)`. Inside moveBird, line 123; receives in Sprite.shift, lines 33–36. Zero X displacement, current Y velocity. | Both coordinates are updated by the implementation; returns. |
| 5 | bird → game | Void reply from Sprite.shift, after line 36, to the suspended moveBird call. | Ends that bird activation; evaluates the two independent boundary options, then applies gravity. |
| 6 | game → game | Void completion of moveBird, FlappyBird line 133, to move's caller position after line 114. | Ends only the moveBird activation; move proceeds to movePipes. |
| 7 | game → game | `movePipes()`. Inside move, line 115; receives in FlappyBird.movePipes, lines 138–151. | Starts its activation and the per-pipe loop. |
| 8 | game → pipe | `shift(pipeVelocityX, 0)`. Inside movePipes, line 140; receives in inherited Sprite.shift, lines 33–36. | Moves this pipe left; returns. |
| 9 | pipe → game | Void reply from inherited shift to movePipes. | Ends pipe's shift activation; collision is queried next. |
| 10 | game → bird | `intersects(pipe)`. Inside movePipes, line 142; receives in inherited Rectangle.intersects, lines 65–74. The bird is `this`; this iteration's pipe is `lhs`. | Computes overlap, as summarised by the note. |
| 11 | bird → game | Reply `xOverlap && yOverlap`, Rectangle line 73, to movePipes' condition at FlappyBird line 142. | Ends the bird collision activation; the returned-true option conditionally sets gameOver. Scoring is checked independently afterwards. |
| 12 | game → game | Void completion of movePipes at FlappyBird line 151, after the final loop iteration. | Ends movePipes' activation; returns control to move. |
| 13 | game → game | Void completion of move at FlappyBird line 116. | Ends move's activation; actionPerformed continues with repaint. |
| 14 | game → game | `repaint()`. Call inside actionPerformed, line 159, to the panel's inherited Swing operation. | No invented paintComponent call is shown; callback next checks gameOver. |
| 15 | game → placePipeTimer | `stop()`. Inside actionPerformed, line 161; receives in the Timer object only if gameOver is true. | Stops the placement timer before stopping the main timer. |
| 16 | game → gameLoop | `stop()`. Inside actionPerformed, line 162; receives in the main Timer under the same condition. | Callback proceeds to its closing brace; stopping the timer does not remove this completion. |
| 17 | game → gameLoop | Callback completion, FlappyBird line 164. This dashed reply does not mean a second stop call. | Ends the callback activation, after the optional stop operations. |

### Read the intervening conditions and notes

After arrow 5, two separate orange opt frames reproduce the independent conditions in `moveBird()`:

1. Guard `[bird.topLeftY < 0]` encloses the direct assignment `bird.topLeftY = 0` (FlappyBird 124–125). If false, only this assignment is skipped.
2. Guard `[bird.topLeftY > props.frameHeight - props.birdHeight]` encloses `gameOver = true` (128–129). It is evaluated independently of the upper check. The strict `>` is intentional: equality does not satisfy this test.
3. Outside both options, the note `birdVelocityY += props.gravity` (132) applies gravity after the shift and both checks. The separate `gravity` field is not substituted for `props.gravity`. This unconditional update precedes arrow 6, so moveBird remains active until afterwards.

These are assignments and conditions, not calls to invented setter methods. Even if the lower-boundary test sets gameOver, moveBird completes and move still calls movePipes. The source has no early return there.

The orange **loop** frame starts below arrow 7 and encloses the pipe work. Its label `[for (Pipe pipe : pipes)]` uses the exact Java iteration wording as an explanatory iteration label. It is not a Boolean Java expression; it means repeat the contained steps for every element, in list order. With no pipes the body is skipped. The loop encloses the bird/pipe/game work. Its width accommodates the scoring guard and can cross the otherwise idle placement-timer lifeline; that crossing introduces no timer event. No timer receives a per-pipe call. The main game-loop timer remains to the right of the frame.

Within each iteration, movement precedes collision. Rectangle's [original overlap code](lecture-evidence/coursework-Rectangle.txt), lines 67–73, uses inclusive `valueInRange` checks on both axes. Unqualified helper calls have the bird as receiver. The first X term tests the bird's left edge within the pipe's horizontal range; the second tests the pipe's left edge within the bird's range. The first Y term tests the bird's top within the pipe's vertical range. The **second Y term tests `lhs.bottomRightY()`**, as the note states. It does not substitute `lhs.topLeftY` from a corrected implementation. Each `||` short-circuits. Both local overlap variables are computed before the final return `xOverlap && yOverlap`.

The helper note summarises those internals rather than drawing every range and corner call. The question concerns the moving game loop; the important observable result is the returned Boolean. A full helper expansion would require careful expression-evaluation detail and materially increase the diagram's size. There is no separate `ref` interaction or second page.

The next opt guard, `[intersects(pipe) returned true]`, maps to FlappyBird 142–143. It describes the Boolean reply just received at arrow 11; it neither calls intersects again nor declares a Java variable. No new result variable or label is introduced. The enclosed note `gameOver = true` is a direct assignment performed only for a true reply. This option ends before scoring begins and does not terminate the pipe loop.

The nested orange **opt** has guard `[!pipe.passed && (bird.topLeftX > pipe.topLeftX + pipe.width)]` (FlappyBird 146). If true, the note inside records `score += 0.5` followed by `pipe.passed = true` (147–148). Otherwise both assignments are skipped. It is independent of collision handling: a collision can set gameOver and the scoring condition can still be evaluated in the same iteration. The loop then continues with the next pipe. Only after all iterations do arrows 12 and 13 complete the nested executions.

After repaint, the last **opt** guard `[gameOver]` controls both timer stops (FlappyBird 160–163). The placement timer is stopped first. If false, neither stop message occurs. Arrow 17 completes the callback in either case. The callback activation therefore extends below the entire optional frame.

White rectangular annotations provide source-level explanations; they do not introduce participants or call messages. The frames have orange outlines and tabbed operator headers. Square brackets distinguish guard/iteration labels from method arguments. The five opt guards are actual conditional tests or, for collision, a description of the previously returned Boolean. The for-each label identifies iteration rather than a Boolean expression.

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
| Q3.2 | Dashed reply arrows, empty void replies and Boolean reply | Seven replies | Completion/value returned to caller | `WEEK 2/UMLSpec2_5_1.pdf` | PDF 619, printed 577, message notation | [Extract](lecture-evidence/UMLSpec-p619.txt) 4–6 | Synchronous message has filled head; reply has dashed line with open or filled head | Supplementary reference only |
| Q3.2 | Offset overlapping activations for self-calls | game during move/moveBird/movePipes | Nested executions on the same object | `WEEK 2/UMLSpec2_5_1.pdf` | PDF 611, printed 569, §17.2.4.4 | [Extract](lecture-evidence/UMLSpec-p611.txt) 7, 14–16; Figure 17.2 | Thin execution rectangles; overlapping executions drawn as overlapping rectangles | Supplementary reference only |
| Q3.2 | `opt` and tabbed frame headers | Two boundary frames, collision response, scoring and final timer frame | Execute enclosed work or nothing | `WEEK 2/UMLSpec2_5_1.pdf` | PDF 625, printed 583, §17.6.3.8 | [Extract](lecture-evidence/UMLSpec-p625.txt) 19–23 | Option has one operand or no behaviour | Supplementary reference only |
| Q3.2 | Square-bracket guards and solid tabbed rectangle | All five opt headers | Conditions on the enclosed work | `WEEK 2/UMLSpec2_5_1.pdf` | PDF 627, printed 585, §§17.6.4.2–3 | [Extract](lecture-evidence/UMLSpec-p627.txt) 15–22 | Constraint in square brackets; solid outline with operator in upper-left pentagon | Supplementary reference only |
| Q3.2 | Named object/type labels and bent self-calls | game header; move/moveBird/movePipes/repaint | Existing object roles and calls to the same receiver | `COMP5911_CourseWork_code_26.zip → src/FlappyBird.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-FlappyBird.txt) 23–28, 44, 59, 113–115, 157–159 | Fields establish objects; timer registers this; move and callback call own methods | Coursework-specific application |
| Q3.2 | Bird shift, boundary options and gravity note | Upper third | Exact movement order and direct field writes | `COMP5911_CourseWork_code_26.zip → src/FlappyBird.java`; `COMP5911_CourseWork_code_26.zip → src/Sprite.java` | Not applicable (Java) | [FlappyBird](lecture-evidence/coursework-FlappyBird.txt) 121–133; [Sprite](lecture-evidence/coursework-Sprite.txt) 33–36 | shift first; `< 0` clamp; strict `>` lower check; `+= props.gravity` last | Coursework-specific application |
| Q3.2 | Iteration label and pipe shift | Outer orange loop | Per-pipe work with no early exit | `COMP5911_CourseWork_code_26.zip → src/FlappyBird.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-FlappyBird.txt) 138–151 | `for(Pipe pipe : pipes)` then `pipe.shift(pipeVelocityX, 0)` | Coursework-specific application |
| Q3.2 | Collision note and returned Boolean | Centre-left inside the pipe loop | Summary of original inherited overlap calculation | `COMP5911_CourseWork_code_26.zip → src/Rectangle.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-Rectangle.txt) 56–58, 65–74 | Original second Y term uses lhs.bottomRightY(); return xOverlap && yOverlap | Coursework-specific application |
| Q3.2 | Collision assignment; scoring guard and assignments | Collision opt and independent scoring opt | Independent collision and score conditions | `COMP5911_CourseWork_code_26.zip → src/FlappyBird.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-FlappyBird.txt) 142–149 | Collision sets gameOver; separate if increments score by 0.5 and sets passed true | Coursework-specific application |
| Q3.2 | repaint then conditional stops then callback reply | Bottom third | Completion order of the timer callback | `COMP5911_CourseWork_code_26.zip → src/FlappyBird.java` | Not applicable (Java) | [Original source extract](lecture-evidence/coursework-FlappyBird.txt) 157–164 | move; repaint; if gameOver stop placement before gameLoop; closing brace | Coursework-specific application |
| Q3.2 | White explanatory rectangles | Sequence field/helper annotations | Readable commentary, not extra calls | `WEEK 4/ASE_Lect08.pdf` | PDF 19, “Example: Java I/O” | [Page locator](lecture-evidence/ASE_Lect08-p19.txt); central blue callout | Lecture uses an explanatory callout for delegation; final plain rectangles are a local adaptation, not a claim of formal Note syntax | Coursework-specific application |
| Both | Titles, exact palette, Arial, line weights, padding, canvas sizes and label backgrounds | Entire pages | Legible presentation without additional model semantics | `WEEK 2/ASE_Lect03.pdf` | PDF 7, “Agile Perspective” | [Extract](lecture-evidence/ASE_Lect03-p07.txt) 4–9 | Teaching values useful detail over fancy tools; exact rendering settings and white label knockouts are local readability decisions | Coursework-specific application |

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

The lecturer explicitly permits conditional and loop components when useful. The precise dashed-reply convention, overlapping executions and opt/guard syntax still use supplementary clarification. Replies make completion before repaint visible; overlapping bars distinguish nested calls. Five separate opt frames represent independent upper/lower checks, collision response, scoring and timer shutdown. Their bodies contain direct field updates or the existing timer messages. Gravity stays outside the boundary options. This permission is recorded separately from the specification that defines precise syntax.

The loop's Java `for` label is a readable application of a demonstrated loop, rather than a formal Boolean guard. The collision guard describes the previous reply in words and does not invent a local variable. Direct field updates are compact annotations. Their actual expressions come from the original source, including its asymmetric Y comparison. The geometry helper is intentionally summarised at the public-operation boundary. Every message receiver and argument remains identifiable.

No ref/sd interaction frame, ownership diamond, speculative multiplicity or new architectural pattern was added. There are no static operations requiring underlining, and no package-access `~` was introduced. The source does not justify abstract classes or duplicate inherited members in Q3.1. These omissions keep the diagrams close to the taught subset while retaining the declarations and execution needed by the questions.

Weeks 7–10 were surveyed for additional relevant modelling conventions. Their architecture/dataflow material did not justify expanding these diagrams. In particular, `WEEK 8/ASE_Lect15.pdf`, PDF page 10, “Example Closed Layers”, explicitly says its arrows represent data/control flow, “not UML structure”. Those arrows were not reused as class relationships. Lecture 13 page 10 concerns architectural shape; Lecture 17 page 10 concerns dataflow scheduling. Lecture 18 page 11 and Lecture 19 page 3 concern broader deployment architecture. These are not evidence for adding more notation to this small game model.

The PDFs were inspected as exported pages, then enlarged for text and connector checks. Q3.1 is retained byte-for-byte. Q3.2 reorders participants so game activity is central with timers to the right, and uses a 1050 × 1100 point canvas to retain readable 13.2–15.1 point type around the additional options. Q3.1 contains all five requested types with four connectors and 13 declared operation/constructor rows across the five boxes. Q3.2 contains ten call arrows and seven explicit replies. Its callback remains active through the conditional stops; the three nested game methods finish at their correct positions. White backgrounds behind guards and message text keep intervening lifelines from obscuring labels; they add no model semantics. The guide refers to those final pages and original source extracts, not an earlier collision expansion.
