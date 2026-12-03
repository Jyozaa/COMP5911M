# Current sequence PDF review: lecture-style revision

This checklist describes the single-sheet Q3.2.pdf produced on 3 December 2026. The earlier two-sheet review is preserved in Git commit `03d59ad`.

## Visual comparison with the teaching material

The actual figure on `Archive.zip` → `WEEK 2/ASE_Lect03.pdf`, p.25, was rendered again and visually examined before editing. The new PDF follows its pale yellow participant rectangles and bold names. Simple continuous timelines follow the slide. The loop has an orange outline with the operator in its upper-left tab. Labels appear above their horizontal message arrows. Arial provides the same plain sans-serif appearance; the chosen flat colours approximate the palette visible in the slides.

The lecture's small example does not provide enough detail for self-invocation or conditional scoring. The necessary additional syntax is supported by the supplied UML specification: execution bars in §17.2.4.4, synchronous calls and replies in §17.4.4, guarded optional fragments in §17.6.3.8 and §17.6.4.2. The exported synchronous arrowheads stay filled. Replies stay dashed. Matching the lecture's appearance does not change message semantics.

There is no interaction-reference frame or separate helper interaction. Direct field updates are written in compact rectangular annotations. Those annotations are explanatory text, not calls to invented methods. The two opt fragments retain conditional scoring and conditional timer stops. Boundary conditions are explicit in the moveBird annotation; collision-triggered gameOver is explicit immediately after the intersection result.

## Every exported arrow

The one-page PDF was rendered at 180 dpi and examined in full. Three overlapping strips were also rendered at 144 dpi to follow the individual connectors. Each row below was checked for its source and destination. Arrowheads were followed to the corresponding lifeline or execution bar. The void self-returns are implicit; they do not need separate arrows.

| Order | Source → destination | Label / result | Check |
| --- | --- | --- | --- |
| 1 | gameLoop → game | actionPerformed(e) | Filled head meets callback execution |
| 2 | game → itself | move() | Self-call starts nested execution |
| 3 | game → itself | moveBird() | Further nested execution before bird movement |
| 4 | game → bird | shift(0, birdVelocityY) | Filled head meets bird execution |
| 5 | bird → game | Void reply | Dashed reply returns to moveBird execution |
| 6 | game → itself | movePipes() | Starts after boundary checks and gravity |
| 7 | game → pipe | shift(pipeVelocityX, 0) | Inside pipe loop; head meets pipe execution |
| 8 | pipe → game | Void reply | Dashed reply reaches movePipes execution |
| 9 | game → bird | intersects(pipe) | Calls inherited Rectangle behaviour on bird |
| 10 | bird → game | xOverlap && yOverlap | Dashed result reply reaches movePipes execution |
| 11 | game → itself | repaint() | After the complete pipe loop and move() return |
| 12 | game → placePipeTimer | stop() | Inside gameOver option; correct timer |
| 13 | game → gameLoop | stop() | Follows placement timer stop |
| 14 | game → gameLoop | Callback reply | Dashed reply after the conditional stop block |

The five participant names are bold. The three frame borders are continuous and their tab shapes are intact. The guard text has a white background confined to the interior of each frame, so no timeline runs through a condition and the rendering adjustment does not erase an orange border. Text and arrows are unclipped. The smallest text is approximately 11.6 pt on the native A3 landscape page; message labels are approximately 13.2 pt.

## Original execution preserved

Compared with the original Java at Git `1ca044d`, the actual call sequence and receiver choices are unchanged. Bird shifting precedes the top clamp. The lower test remains strict `>` and uses props.birdHeight. Gravity follows those checks. Each pipe shifts before its collision test; scoring follows that test even if gameOver was just set. No break is introduced. Repaint precedes the gameOver option. The timers stop in their original order.

Rectangle helpers are intentionally summarised under Lecture 3 p.7 and Exercise 1 p.1's selective-detail guidance. The summary records inclusive valueInRange comparisons and short-circuit `||` evaluation within each axis. Both overlap initialisers still execute, with X before Y. It explicitly displays the original second vertical term:

```java
valueInRange(lhs.bottomRightY(), this.topLeftY, this.bottomRightY())
```

This is the original defective expression. It has not been replaced by the Q1.2 correction. The final returned value remains xOverlap && yOverlap. The original helper calls were re-read to verify this summary; their individual calls no longer need a separate diagram.
