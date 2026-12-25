# Paddle Steering in Breakout — How My Paddle Aims the Ball

In my Breakout game the paddle chooses the ball's angle from where the ball lands on it, plus a small push from the paddle's movement. Walls and bricks still just mirror the ball. Every number below was measured in Godot 4.7.2 on a copy of my project: paddle 88 px long, ball radius 8, `SPEED` 350.

> [!info] The Mental Model
> The paddle is a scale from **−1** (left end) through **0** (middle) to **+1** (right end). Where the ball lands on that scale picks the angle: the middle sends it straight up, the ends send it 60° to that side. A moving paddle nudges the reading 0.3 toward the way it is moving. Then I turn an "up" arrow by that angle and stretch it to `SPEED`, so the ball always leaves at 350.

> [!example] Watch it run
> [Paddle steering explained](<Paddle Steering Explained.html>) replays one paddle hit step by step beside this code, lighting up each line with its live numbers. A slider sets where the ball lands and buttons set how the paddle moves. From any computer or phone: [web version](https://dwan2333.github.io/Obsedian-knowledge-core/Coding-core/Game-Development/Godot/GD-Script/Physics/Paddle-Steering-Explained.html).

---

## The Code

`scripts/ball.gd`:

```gdscript
extends CharacterBody2D

const SPEED = 350
const MAX_BOUNCE_ANGLE = PI / 3      # 60°: the most the paddle can tilt the ball sideways
const PADDLE_HALF_LENGTH = 44.0      # the paddle's capsule is 88 px long
const PADDLE_PUSH = 0.3              # how much a moving paddle tilts the ball its way
@onready var platform: CharacterBody2D = $"../Platform"

# making sure the ball first go down at game start
func _ready():
	velocity = Vector2.DOWN * SPEED

func _physics_process(delta: float):
	var movement = move_and_collide(velocity * delta)
	if movement:
		# did the ball hit the paddle?
		if movement.get_collider().is_in_group("paddle"):
			# where on the paddle did it land? -1 = left end, 0 = middle, +1 = right end
			var offset = (position.x - platform.position.x) / PADDLE_HALF_LENGTH
			# a moving paddle pushes the ball a little in its direction
			offset += sign(platform.velocity.x) * PADDLE_PUSH
			offset = clamp(offset, -1.0, 1.0)
			# send it up, tilted by offset (up to 60°), always at the same speed
			velocity = Vector2.UP.rotated(offset * MAX_BOUNCE_ANGLE) * SPEED
		else:
			# walls and bricks: mirror off the surface
			velocity = velocity.bounce(movement.get_normal())
```

---

## Why Not Just `bounce()` Off the Paddle?

A ball falling straight down onto the flat top of the paddle meets the normal (0, −1), so `bounce()` sends it straight back up at (0, −350), **wherever it lands**. Only the rounded ends would tilt it. The player could never aim, so the paddle gets its own rule and everything else keeps the mirror.

---

## Line by Line

| Line | What it does | Why it's written that way |
|---|---|---|
| `var offset = (position.x - platform.position.x) / PADDLE_HALF_LENGTH` | How far right (+) or left (−) of the paddle's middle the ball landed, as a fraction of half the paddle | Both positions are the nodes' centres. My capsule is 88 px long, so each end is 44 px out; dividing by 44 makes the ends −1 and +1 |
| `offset += sign(platform.velocity.x) * PADDLE_PUSH` | Adds −0.3, nothing, or +0.3 | My paddle's `velocity.x` is only ever −450, 0 or +450 (`move_toward` with a step of `SPEED` stops it in one tick), so only its direction is worth using. `sign()` gives −1, 0 or +1 |
| `offset = clamp(offset, -1.0, 1.0)` | Keeps the reading inside −1 … +1 | The ball can touch the rounded ends up to 52 px out (44 plus its 8 px radius) and the push adds 0.3 more, so `offset` can reach about 1.5. Clamped, the angle never passes 60° |
| `velocity = Vector2.UP.rotated(offset * MAX_BOUNCE_ANGLE) * SPEED` | Builds the new velocity | `Vector2.UP` is (0, −1), one unit long. `rotated()` turns it; a positive angle turns right because y points down in Godot. Turning never changes the length, so `* SPEED` always gives exactly 350 |
| `velocity = velocity.bounce(movement.get_normal())` | Walls and bricks mirror the ball | Angle out equals angle in. Only the paddle is aimed: it's the one thing the player controls |

| Constant | Value | Why |
|---|---|---|
| `MAX_BOUNCE_ANGLE` | `PI / 3` = 60° | `rotated()` takes radians. A flatter ball crawls upward and ping-pongs between the walls for ages |
| `PADDLE_HALF_LENGTH` | `44.0` | Half of the 88 px capsule; the `.0` makes it a float |
| `PADDLE_PUSH` | `0.3` | 0.3 × 60° = 18° from the paddle's movement: small, so the landing spot still decides most of the angle |

---

## Measured in My Game

| Where the ball landed | Paddle | Ball left at |
|---|---|---|
| Middle | still | straight up, (0, −350) |
| 30 px right of the middle | still | 41° right, (229, −265) |
| 30 px left of the middle | still | 41° left, (−229, −265) |
| Right end (+44 px) | still | 60° right, (303, −175) |
| Middle (+2 px) | moving right | 20° right, (120, −329) |
| Middle (−2 px) | moving left | 20° left, (−120, −329) |

The speed was 350 in every run.

---

## How Other Breakout Games Aim the Ball

Every tutorial and forum answer I found starts from the same number, the ball's offset from the paddle's middle. They differ in what they do with it:

| Approach | How it works | The catch | Seen in |
|---|---|---|---|
| **Landing spot → angle, same speed** (mine) | Offset scaled to −1 … +1, turned into an angle, speed rebuilt at a fixed length | none: this is the usual one | Coddy's Unity brick-breaker course, Godot forum answers |
| Landing spot → sideways speed only | `velocity.x` set from the offset, `velocity.y` left alone | Tilted shots travel faster than straight ones | MDN's Phaser Breakout tutorial |
| Fixed zones on the paddle | The paddle is cut into segments, each with its own angle | Chunky: a small move doesn't change the shot | Pong (eight segments) |
| Mirror + the paddle's movement | `bounce()`, then add part of the paddle's velocity | Needs a paddle that speeds up smoothly; mine jumps between 0 and 450, so alone it gives only three shots | My first idea; here it is just the 0.3 push |

> [!tip] What the 1976 arcade original added on top
> Atari's Breakout sped the ball up after 4 hits, after 12 hits, and when it first reached the orange and red rows. Once the ball broke through to the top wall, the paddle shrank to half its size. Both would sit easily on top of this code.

---

## What Breaks It

> [!warning] Building the direction without normalizing
> `Vector2(offset, -1) * SPEED` looks simpler, but at the ends that arrow is √2 ≈ 1.41 times longer, so edge shots fly 41% faster. Use `rotated()` on a unit vector, or call `.normalized()` before `* SPEED`.

> [!warning] The group on the wrong node
> `get_collider()` returns the **body** that was hit (Platform), never its CollisionShape2D child. The `paddle` group has to be on Platform itself, or `is_in_group("paddle")` is always false and every paddle hit falls through to `bounce()`.

> [!warning] The dead-centre loop
> A hit exactly in the middle goes straight up. In a column with no bricks left, the ball can bounce up and down forever unless I move. Some games force a small minimum angle, for example by treating an offset of 0 as 0.1.

---

> [!tip] Key Takeaway
> On a paddle hit: offset = (ball x − paddle x) ÷ 44, plus 0.3 toward the paddle's movement, clamped to −1 … +1; then `velocity = Vector2.UP.rotated(offset * 60°) * SPEED`. Turning a unit arrow keeps the speed at 350. Everything else mirrors with `bounce()`.

---

## Related Documents
- **[Move and Collide vs Move and Slide](<Move and Collide vs Move and Slide.md>)** — why the ball uses `move_and_collide` and gets its report, the paddle `move_and_slide`.
- **[Clamp Method](<Clamp Method.md>)** — the `clamp()` that keeps the offset in range.
- **[Path2D and PathFollow2D](<Path2D and PathFollow2D.md>)** — angles in radians and why a positive angle turns clockwise on screen (y points down).
- **[Collision Layers and Masks](<Collision Layers and Masks.md>)** — what the ball can hit in the first place.

## Sources
- [Coddy: Aim with the paddle (Unity brick breaker course)](https://coddy.tech/learn/courses/unity_game_brick_breaker/aim_with_the_paddle)
- [MDN: Randomizing gameplay (2D Breakout game with Phaser)](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser/Randomizing_gameplay)
- [Godot Forum: Change ball direction in Breakout game](https://forum.godotengine.org/t/change-ball-direction-in-breakout-game/67055)
- [Wikipedia: Breakout (video game)](https://en.wikipedia.org/wiki/Breakout_(video_game))
- [Wikipedia: Pong](https://en.wikipedia.org/wiki/Pong)
- [GameSalad forums: an elegant coding solution to ball angles?](https://forums.gamesalad.com/discussion/comment/539744/)
