# Final sequence PDF review

Reviewed on 3 December 2026 against the original supplied Java. This record describes the final single-page Q3.2.pdf. Earlier layouts remain available in history.

## Teaching references and retained appearance

The actual Lecture 3 p.25 figure was reopened and visually inspected. The final PDF retains its pale yellow participant rectangles with bold labels. Activation bars remain yellow and the loop/option frames remain orange. Method names sit above horizontal synchronous call arrows. The layout is one A3 landscape page.

Thin dashed lifelines distinguish object existence from active execution. WEEK 4/ASE_Lect08.pdf page 19 directly demonstrates typed participants, dashed lifelines and activation bars. Necessary nested bars follow §17.2.4.4 (PDF p.611). Filled synchronous heads and dashed replies follow §17.4.4 (PDF p.619). Options and guard placement are supported by §17.6 (especially PDF pp.625–627). These supplementary details make the execution unambiguous; they do not change its semantics.

## Every arrow in the final exported PDF

The final PDF was rendered at 180 dpi and inspected in full at normal viewing size and in enlarged strips. Every source/destination pair below was followed visually to its arrowhead and execution/lifeline. Ten synchronous call labels and receiver pairs are unchanged from the original trace. Seven replies are explicit.

| Order | Source → destination | Label / result | Exported execution check |
| --- | --- | --- | --- |
| 1 | gameLoop → game | actionPerformed(e) | Filled head reaches the callback bar; crossing the unrelated placement-timer lifeline does not attach to it |
| 2 | game → itself | move() | Starts the first nested bar |
| 3 | game → itself | moveBird() | Starts the next nested bar |
| 4 | game → bird | shift(0, birdVelocityY) | Filled head reaches bird's yellow bar |
| 5 | bird → game | Void reply | Dashed line returns to moveBird execution |
| 6 | game → itself | Void reply from moveBird | Below the boundary/gravity annotation; closes only that nested bar |
| 7 | game → itself | movePipes() | Starts after moveBird returns |
| 8 | game → pipe | shift(pipeVelocityX, 0) | Filled head reaches pipe's bar inside the loop |
| 9 | pipe → game | Void reply | Dashed line returns to movePipes |
| 10 | game → bird | intersects(pipe) | Calls inherited Rectangle logic on the existing bird object |
| 11 | bird → game | xOverlap && yOverlap | Returns the actual boolean expression |
| 12 | game → itself | Void reply from movePipes | Below the complete loop; closes its nested bar |
| 13 | game → itself | Void reply from move | Closes the move bar before repaint |
| 14 | game → itself | repaint() | Occurs with only the callback bar active; inherited Swing request is not expanded into painting |
| 15 | game → placePipeTimer | stop() | First stop inside the gameOver option; filled head ends on the correct timer |
| 16 | game → gameLoop | stop() | Second stop targets the original callback timer |
| 17 | game → gameLoop | Callback reply | Dashed reply after the conditional block; callback bar then ends |

The timer stop calls and repaint have implicit void returns. Their omission does not leave move() active. No unrelated application startup or pipe-creation interaction is introduced.

## Fields, conditions and frame scope

The moveBird annotation preserves the exact field tests: clamp when topLeftY < 0; gameOver when topLeftY > props.frameHeight - props.birdHeight; then birdVelocityY += props.gravity. The collision consequence is a field assignment, not a setter message.

The loop contains only the panel, bird and iterated pipe. It excludes both timers. The nested scoring option covers the participants whose fields are used in its guard and updates. It retains !pipe.passed and the strict X comparison; score increases by 0.5 and pipe.passed becomes true. Collision does not bypass scoring or break the loop.

The final gameOver option covers the panel and its two timers. It excludes the bird and pipe. All orange borders are continuous, with intact tabs. Guard text has a white background confined within its frame; no timeline or activation edge crosses a condition. All labels are readable and within the page.

## Helper summary and original defect

Lecture 3 p.7 and Exercise 1 p.1 support selecting only useful detail. The original helper expansion is therefore summarised as checking horizontal/vertical overlap using valueInRange, with the direct statement “The second Y comparison uses lhs.bottomRightY().” The boolean reply is unchanged. The actual original helper was reread, including its erroneous second Y term and both || expressions. No corrected helper implementation is substituted by this abstraction.

## Class PDF review

Q3.1.pdf now includes the three constructor signatures and uses A3 landscape with more internal padding. Rectangle/Sprite constructors are public; Pipe constructor has package access. All parameter names use the original width/height spelling. Its four exported connectors were traced individually: Sprite to Rectangle and Pipe to Sprite are solid; Sprite to Drawable and Sprite to Moveable are dashed. Each hollow triangle points to the relevant superclass/interface. Every included field and operation matches the original declaration, under the selected lecture visibility/void conventions. The five boxes have the expected compartments and no clipped label was found.

The detailed final [reading guide](../diagram-reading-guide.md) maps every arrow and class member to original source line numbers and every notation to exact lecture evidence.
