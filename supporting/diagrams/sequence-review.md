# Final sequence layout and arrow review

This record describes the actual exported Q3.2 PDF after the layout refinement against baseline 99e40b61. Java and the five other answers are unchanged. The complete explanatory walkthrough is [guide Part B](../diagram-reading-guide.md).

## Teaching comparison and presentation

The three requested sources were reopened directly from Archive.zip and visually inspected: WEEK 2/ASE_Lect03.pdf page 25; WEEK 4/ASE_Lect08.pdf page 19; WEEK 2/Exercise 1.pdf page 1. Lecture 3's emphasis is objects exchanging clear messages in sequence. Lecture 8 demonstrates clean typed headers, dashed lifelines and execution rectangles, with no explicit replies drawn for every call. Its explanatory callout is beside the execution rather than laid over it.

The final participant order is gameLoop, game, bird, pipe, placePipeTimer. Pale yellow headers have bold names. Most gameplay calls travel to the right. Orange frames retain five independent options and one pipe loop. No new formal notation, variable or call was introduced.

Notes sit beside bars. The three visible game execution levels are separated by ten-point offsets in the SVG. Long lower-boundary and scoring guards wrap across two lines. No white text knockout or opaque annotation crosses a game activation. Explicit vector placement in [sequence_layout.py](sequence_layout.py) reserves lanes for labels and annotations; [Q3.2.puml](Q3.2.puml) records the same semantic trace. [render.py](render.py) retains the vector export. It does not regenerate another answer when Q3.2 is selected.

The page is 1580 × 1360 points. Exported note/guard text is about 15.4 points and call labels about 16.4 points; names/title about 17.4 points. These sizes exceed the baseline export rather than shrinking content to fit. The whole page and enlarged regions of the actual PDF were inspected.

## Every visible arrow

| Order | Sender → receiver | Label | Activation and execution check |
| --- | --- | --- | --- |
| 1 | gameLoop → game | actionPerformed(e) | Filled head reaches the left edge of the callback bar; main timer is leftmost. |
| 2 | game → game | move() | Self-call reaches the middle bar, which encloses both movement phases. |
| 3 | game → game | moveBird() | Self-call reaches the first inner bar. |
| 4 | game → bird | shift(0, birdVelocityY) | Filled head reaches bird's short execution; its bottom shows void completion before boundary checks. |
| 5 | game → game | movePipes() | Starts a separate inner execution after moveBird has ended below gravity. |
| 6 | game → pipe | shift(pipeVelocityX, 0) | Filled head reaches pipe's short execution; bar ends before intersects. Label stays in the game/bird gap while shaft crosses the bird lifeline. |
| 7 | game → bird | intersects(pipe) | Calls inherited Rectangle logic on the bird; its short note is beside this bar. |
| 8 | bird → game | xOverlap && yOverlap | Sole dashed return, with open head at the calling game execution. Bird's query bar ends here. |
| 9 | game → game | repaint() | Both movement-method bars have ended; only callback remains. Brief Swing internals stay unexpanded. |
| 10 | game → placePipeTimer | stop() | First call inside the shutdown option; filled head reaches the rightmost placement timer. |
| 11 | game → gameLoop | stop() | Second call targets the initiating timer at left. Callback bar ends below this optional frame. |

Six unlabelled replies were removed: bird shift; pipe shift; moveBird; movePipes; move; callback. Their executions still end at the correct positions. Omission of a return arrow does not add an asynchronous call. The Boolean reply remains explicit because it controls collision response.

## Every frame and direct update

| Frame or update | Original code and final check |
| --- | --- |
| Upper opt | [bird.topLeftY < 0] contains bird.topLeftY = 0. Game-only frame; note beside bars. |
| Lower opt | [bird.topLeftY > props.frameHeight - props.birdHeight] contains gameOver = true. Independent of upper test; wrapped without changing strict comparison. |
| Gravity | birdVelocityY += props.gravity is outside both boundary frames, before moveBird ends. |
| Pipe loop | for(Pipe pipe : pipes) contains the shift, query and independent response/scoring. Covers only game/bird/pipe; excludes both timers. No early exit is added. |
| Collision opt | [intersects(pipe) returned true] describes the reply already received. Contains gameOver = true, not a setter or a new variable. |
| Scoring opt | [!pipe.passed && (bird.topLeftX > pipe.topLeftX + pipe.width)] contains score += 0.5 then pipe.passed = true. It is a sibling of the collision option, not an else branch. Relevant game/bird/pipe fields justify its width. |
| Shutdown opt | [gameOver] contains placement stop before main-loop stop. It spans both end timers; the bird/pipe lifelines between them have no shutdown event. Callback continues below the frame. |

The simplified “Test rectangle overlap.” note communicates the interaction. Detailed original range checks remain in the reading guide, including the second Y term's lhs.bottomRightY(). The diagram still calls the original method and returns its original expression.

All frame outlines and tabs are complete. Guards are between lifelines and clear of activation edges. Note rectangles do not intersect any execution rectangle. The thin orange outlines cross bars without masking their vertical edges or their gray completion boundaries. No arrowhead or important message is under an annotation.

The [layout audit](../test-results/audit-sequence-layout.py) checks actual PDF text positions, message endpoints and baseline byte identity. [Results](../test-results/sequence-layout-artifacts.json) record zero text/lifeline crossings, zero overlapping text spans and zero note/execution overlaps. Visual inspection supplements these geometric checks.
