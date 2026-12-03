# Lecturer assessment clarifications

These statements were supplied by the user as quotations from the course discussion board in the “Final Lecturer Clarification Pass” request. They are authoritative assessment clarifications for this work. They are **separate from Archive.zip**. No discussion-board URL, posting date or post identifier was supplied, so none is asserted here.

## Task 1.2: testing and original bugs

> Task 1.2 asks for improved testing to be implemented. If the tests find bugs in my code you are not required to fix them, so you can have failing tests. There are no extra or bonus mark for fixing bugs.

Application: retain every improved assertion and all 30 tests. Restore Rectangle.java and Sprite.java exactly from the verified starter. The submission ZIP contains only the two added test classes. Known original-code failures are expected evidence of the tests exposing defects; they are distinguished from unexpected failures. Optional correction is permitted, but is unnecessary for this testing-only submission. A corrected temporary copy is used only as additional diagnostic evidence.

## UML main methods

> In the UML diagrams you do not have to include main methods, but you will not lose marks if main methods are included.

Application: retain the reviewed Q3.1 PDF unchanged. Rectangle.main and Sprite.main remain omitted. The constructors remain because Lecture 2 page 14 directly demonstrates their signatures and they clarify object creation. rectTest remains omitted as an unrelated console demonstration; the quotation explicitly addresses main, not every other method.

## Task 3.2: conditions and iteration

> Yes, the 'if' and 'loop' diagram components can be included if you think they are needed.

Application: retain the pipe loop, independent scoring and final timer condition. Add separate optional fragments for the upper-boundary clamp and the lower-boundary check, plus a collision-response fragment. Gravity remains outside both boundary options. Collision does not bypass scoring or terminate iteration.

This is explicit permission to use the components where useful. It does not supply their precise UML spelling or graphical grammar. Lecture 3 page 25 demonstrates a loop; Lecture 8 page 19 directly demonstrates lifelines/activations/call arrows. The supplied UML specification defines the opt/guard syntax. The [diagram guide](diagram-reading-guide.md) keeps these evidence roles distinct.
