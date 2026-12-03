# Final sequence PDF review

Reviewed on 3 December 2026 against the original supplied Java. This record describes the final single-page Q3.2.pdf. Earlier layouts remain available in history.

## Teaching references and retained appearance

The actual Lecture 3 p.25 figure was reopened and visually inspected. The final PDF retains its pale yellow participant rectangles with bold labels. Activation bars remain yellow and the loop/option frames remain orange. Method names sit above horizontal synchronous call arrows. The layout is one 1050 × 1100 point page with a minimum font size about 13.2 points. The game is central; bird/pipe are left and the timers right.

Thin dashed lifelines distinguish object existence from active execution. WEEK 4/ASE_Lect08.pdf page 19 directly demonstrates typed participants, dashed lifelines, activation bars and filled call arrowheads. Necessary nested bars follow §17.2.4.4 (PDF p.611). Filled call heads are directly demonstrated on Lecture 8 page 19; precise dashed-reply notation follows §17.4.4 (PDF p.619). Options and guard placement are supported by §17.6 (especially PDF pp.625–627). The lecturer separately permits conditional/loop components. That permission does not replace the specification defining exact opt/guard syntax. See [clarifications](../lecturer-clarifications.md).

## Every arrow in the final exported PDF

The final PDF was rendered at 180 dpi and inspected in full at normal viewing size and in enlarged strips. Every source/destination pair below was followed visually to its arrowhead and execution/lifeline. Ten synchronous call labels and receiver pairs are unchanged from the original trace. Seven replies are explicit.

| Order | Source → destination | Label / result | Exported execution check |
| --- | --- | --- | --- |
| 1 | gameLoop → game | actionPerformed(e) | Filled head reaches the callback bar; crossing the unrelated placement-timer lifeline does not attach to it |
| 2 | game → itself | move() | Starts the first nested bar |
| 3 | game → itself | moveBird() | Starts the next nested bar |
| 4 | game → bird | shift(0, birdVelocityY) | Filled head reaches bird's yellow bar |
| 5 | bird → game | Void reply | Dashed line returns to moveBird execution |
| 6 | game → itself | Void reply from moveBird | Below both boundary options and the unconditional gravity note; closes only that nested bar |
| 7 | game → itself | movePipes() | Starts after moveBird returns |
| 8 | game → pipe | shift(pipeVelocityX, 0) | Filled head reaches pipe's bar inside the loop |
| 9 | pipe → game | Void reply | Dashed line returns to movePipes |
| 10 | game → bird | intersects(pipe) | Calls inherited Rectangle logic on the existing bird object |
| 11 | bird → game | xOverlap && yOverlap | Returns the actual boolean expression; the next opt guard describes whether this reply was true |
| 12 | game → itself | Void reply from movePipes | Below the complete loop; closes its nested bar |
| 13 | game → itself | Void reply from move | Closes the move bar before repaint |
| 14 | game → itself | repaint() | Occurs with only the callback bar active; inherited Swing request is not expanded into painting |
| 15 | game → placePipeTimer | stop() | First stop inside the gameOver option; filled head ends on the correct timer |
| 16 | game → gameLoop | stop() | Second stop targets the original callback timer |
| 17 | game → gameLoop | Callback reply | Dashed reply after the conditional block; callback bar then ends |

The timer stop calls and repaint have implicit void returns. Their omission does not leave move() active. No unrelated application startup or pipe-creation interaction is introduced.

## Fields, conditions and frame scope

The two moveBird opt frames preserve the independent original tests: [bird.topLeftY < 0] encloses bird.topLeftY = 0; [bird.topLeftY > props.frameHeight - props.birdHeight] encloses gameOver = true. The strict lower comparison is unchanged. birdVelocityY += props.gravity is a separate unconditional note after both frames, before moveBird returns.

After the original intersects reply, opt [intersects(pipe) returned true] encloses gameOver = true. This is a description of the previous Boolean reply, not a second call or a new source variable. There is no invented setter. Scoring follows in its independent opt whether or not collision set gameOver.

The loop contains work on the panel, bird and iterated pipe. Its width accommodates the long scoring guard and crosses the idle placement-timer lifeline, without introducing a timer event. The main timer stays outside it. The scoring option follows collision response rather than nesting inside it. It retains !pipe.passed and the strict X comparison; score increases by 0.5 and pipe.passed becomes true. Collision does not bypass scoring or break the loop.

The final gameOver option covers the panel and its two timers. It excludes the bird and pipe. All orange borders are continuous, with intact tabs. Guard text has a white background confined within its frame; no timeline or activation edge crosses a condition. All labels are readable and within the page. White message-text backgrounds prevent an intervening lifeline from crossing the long shift label or Boolean reply, without covering the arrow shaft/head.

## Helper summary and original defect

Lecture 3 p.7 and Exercise 1 p.1 support selecting only useful detail. The original helper expansion is therefore summarised as checking horizontal/vertical overlap using valueInRange, with the direct statement “The second Y comparison uses lhs.bottomRightY().” The boolean reply is unchanged. The actual original helper was reread, including its erroneous second Y term and both || expressions. No corrected helper implementation is substituted by this abstraction.

## Class PDF review

Q3.1.pdf is byte-identical to the reviewed baseline. Its existing three constructor signatures and A3 landscape canvas are retained. Main omission is now explicitly supported by the lecturer; no structural change was necessary. Rectangle/Sprite constructors are public; Pipe constructor has package access. All parameter names use the original width/height spelling. Its four exported connectors were traced individually: Sprite to Rectangle and Pipe to Sprite are solid; Sprite to Drawable and Sprite to Moveable are dashed. Each hollow triangle points to the relevant superclass/interface. Every included field and operation matches the original declaration, under the selected lecture visibility/void conventions. The five boxes have the expected compartments and no clipped label was found.

The detailed final [reading guide](../diagram-reading-guide.md) maps every arrow and class member to original source line numbers and every notation to exact lecture evidence.
