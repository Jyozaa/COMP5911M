# Sequence PDF review after audit 2616fe9

Reviewed the final exported Q3.2.pdf at 144 dpi. Each sheet was also split into three overlapping high-resolution strips to follow every connector. The strips remain in the temporary lecture-working directory, outside the submission. Review covered each arrow's source and destination, its arrowhead and the execution bar it meets. All synchronous arrows are solid; all replies are dashed. The original method-call order is preserved.

## Sheet 1: 20 arrows

Each row records the call and its matching reply, so the ten rows cover all twenty arrows.

| Call source and destination | Call | Reply / activation check |
| --- | --- | --- |
| gameLoop to game | actionPerformed(e) | Final reply returns to the gameLoop execution; game activation encloses the callback |
| game to itself | move() | Nested execution ends after movePipes; reply reaches enclosing callback execution |
| game to itself | moveBird() | Further nested execution ends after gravity; reply reaches move execution |
| game to bird | shift(0, birdVelocityY) | Reply returns from bird execution to moveBird execution before boundary checks |
| game to itself | movePipes() | Execution surrounds the whole pipe loop; reply returns to move execution |
| game to pipe | shift(pipeVelocityX, 0) | Reply returns from pipe execution to movePipes execution |
| game to bird | intersects(pipe) | Reply labelled collision returns after the internal reference; bird execution encloses the reference |
| game to itself | repaint() | Nested Swing request returns to the callback before gameOver is tested |
| game to placePipeTimer | stop() | Reply returns from the placement timer execution to game |
| game to gameLoop | stop() | Reply returns from a nested timer execution to game; callback reply follows separately |

The method calls inside the pipe loop retain their original receivers. There is no early exit from the loop after a collision. Assignment notes remain notes, rather than fake setter calls.

## Sheet 2: 18 arrows

The reference is named `RectangleIntersects`. It covers only the bird and pipe on sheet 1. The corresponding `sd RectangleIntersects(lhs: Rectangle)` interaction on sheet 2 has exactly those lifelines. It describes only the internal execution, with `lhs` bound to pipe. No external call or external reply is duplicated on sheet 2. The result expression is recorded in a note and returned by the enclosing call on sheet 1.

Each row below covers a call plus its corresponding reply.

| Internal call | Receiver | Reply / execution check |
| --- | --- | --- |
| First bottomRightX() | pipe | pipe.topLeftX + pipe.width returns to bird |
| First X valueInRange(...) | bird | Nested self-execution returns xFirst |
| Second bottomRightX(), guarded by !xFirst | bird | Nested self-execution returns bird.topLeftX + bird.width |
| Second X valueInRange(...), same guard | bird | Nested self-execution returns xSecond |
| First bottomRightY() | pipe | pipe.topLeftY + pipe.height returns to bird |
| First Y valueInRange(...) | bird | Nested self-execution returns yFirst |
| Repeated pipe bottomRightY(), guarded by !yFirst | pipe | pipe.topLeftY + pipe.height returns to bird |
| Bird bottomRightY(), same guard | bird | Nested self-execution returns bird.topLeftY + bird.height |
| Second Y valueInRange(...), same guard | bird | Nested self-execution returns ySecond |

Both overlap initialisers execute. The second Y range call intentionally retains the original bottomRightY argument. The final result remains xOverlap && yOverlap. No application call, argument or receiver within this internal trace was changed.

## Guard and frame review

The opaque guard labels leave a small clear margin around the condition text. Vertical lifelines and activation edges are interrupted behind the labels rather than drawn through the characters. All six guards on sheet 1 were inspected; both guards on sheet 2 were inspected. This includes the short top-bound condition and the long scoring condition. Neither frame border crosses the text. The reference frame has an opaque background so its name is also clear of the covered lifelines.

The two sheets retain A3 portrait size. The minimum text sizes are approximately 10.3 pt on sheet 1 and 11.5 pt on sheet 2. No text falls outside a PDF page. Message signatures are readable at native size. Class-diagram review separately confirmed the unchanged relationships and members, with retained static underlines and hollow triangular arrowheads.

References rechecked: Archive.zip → WEEK 2/ASE_Lect03.pdf p.25; WEEK 2/UMLSpec2_5_1.pdf PDF pp.611, 619, 627, 633–634, 638 and 640. The interaction-reference convention follows §17.7.4 and Figure 17.19.
