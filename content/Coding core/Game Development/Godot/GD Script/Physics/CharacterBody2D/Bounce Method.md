# `Vector2.bounce()` — How the Normal Picks the Ball's New Direction

My Breakout ball bounces off walls and bricks with one line: `velocity = velocity.bounce(movement.get_normal())`. This page is what that line actually does with the normal. Every number below was printed by Godot 4.7.2 on a copy of my project, comparing `bounce()` with the same math done by hand.

> [!info] The Mental Model
> The normal says which way is **out** of the surface. `bounce()` splits the velocity into two parts: the part going **into** the surface (along the normal) and the part running **along** the surface. It keeps the along part and flips the into part by subtracting it **twice**. Subtract it once and the ball would slide; twice and it bounces.

> [!example] Watch it run
> [How bounce() works](<How Bounce Works.html>) animates one hit step by step (touch, measure, split, slide, bounce) on a paddle, wall, brick or the paddle's round end, beside the code below with live numbers. From any computer or phone: [web version](https://dwan2333.github.io/Obsedian-knowledge-core/Coding-core/Game-Development/Godot/GD-Script/Physics/How-Bounce-Works.html).

---

## The Normal

`movement.get_normal()` is an arrow **exactly 1 unit long**, pointing straight out of whatever the ball touched, at the touch point. It knows nothing about the ball, only the surface.

| What the ball hit | Normal |
|---|---|
| Top of the paddle | (0, −1), up |
| Bottom of a brick | (0, 1), down |
| Left wall | (1, 0), right |
| Right wall | (−1, 0), left |
| The paddle's rounded end | tilted, e.g. (−0.6, −0.8) |

---

## The Math, Step by Step

The ball flies into the right wall with velocity (229, −265); the normal is (−1, 0):

```text
1. How much of the velocity points along the normal?
   velocity.dot(n) = 229 × (−1) + (−265) × 0 = −229
   (negative = going INTO the wall, 229 px/s of it)

2. Turn that number back into an arrow:
   into  = −229 × (−1, 0)        = (229, 0)     ← the part going into the wall
   along = (229, −265) − (229, 0) = (0, −265)   ← the part running along it

3. Subtract the into part twice:
   (229, −265) − 2 × (229, 0) = (−229, −265)
```

The same thing written out in GDScript, using my variable names (my `ball.gd` keeps the one-line `bounce()`):

```gdscript
var n = movement.get_normal()   # (-1, 0)
var amount = velocity.dot(n)    # -229
var into = amount * n           # (229, 0)
velocity -= into                # (0, -265): once, a slide
velocity -= into                # (-229, -265): twice, a bounce
```

So the whole method is:

$$
\vec v_{\text{out}} = \vec v - 2\,(\vec v \cdot \hat n)\,\hat n
$$

---

## Subtract Once vs Twice

| | Velocity after | What the ball does |
|---|---|---|
| Subtract the into part **once** | (0, −265) | **Slides** along the wall: the into part is gone. This is what `move_and_slide` does to `velocity` |
| Subtract it **twice** | (−229, −265) | **Bounces**: the into part now points out |

The along part never changes, and the out part is exactly as big as the into part was. That's why the **speed stays the same** and the **angle out equals the angle in**: the outgoing path is a mirror image of the incoming one across the normal.

---

## Measured in My Game

`velocity.bounce(n)` and the formula by hand gave the same result every time:

| Case | Velocity in | Normal | Velocity out | Speed |
|---|---|---|---|---|
| Straight down onto the paddle top | (0, 350) | (0, −1) | (0, −350) | 350 → 350 |
| 45° onto the paddle top | (247, 247) | (0, −1) | (247, −247) | kept |
| Into the right wall | (229, −265) | (−1, 0) | (−229, −265) | 350 → 350 |
| Up into a brick's bottom | (120, −329) | (0, 1) | (120, 329) | 350 → 350 |
| Straight down onto the paddle's round end | (0, 350) | (−0.6, −0.8) | (−336, −98) | 350 → 350 |

> [!tip] Why the paddle needs its own rule
> On the flat top of the paddle the normal is always (0, −1), so a falling ball goes straight back up wherever it lands. Only the rounded ends tilt the normal and throw the ball sideways. That's why the paddle aims the ball itself instead of using `bounce()`: see [Paddle Steering in Breakout](<Paddle Steering in Breakout.md>).

---

## What Breaks It

> [!warning] A normal that isn't 1 unit long
> `dot()` only measures "how much points along n" when n is 1 long. I once passed `Vector2.UP * SPEED`, which is (0, −350): the dot product came out at −122,500 instead of −350, and the formula would give (0, −85,749,650). Godot refuses instead: `ERROR: The normal Vector2 (0.0, -350.0)must be normalized.` (81 times in one run). `get_normal()` is always 1 long, so pass it straight in.

> [!warning] Passing the velocity as the normal
> `velocity.bounce(velocity)` uses the ball's own direction as if it were the surface. It isn't 1 unit long, so Godot errors; and even normalized it would just send the ball straight back the way it came, whatever it hit. The normal has to come from what was hit: `movement.get_normal()`.

> [!warning] Not storing the result
> `bounce()` returns a **new** vector and leaves `velocity` unchanged. Without `velocity = ...` in front, nothing happens.

---

> [!tip] Key Takeaway
> `velocity.bounce(n)` = velocity − 2 × `velocity.dot(n)` × n. The dot product measures how much goes into the surface; subtracting that part once gives a slide, twice gives a bounce. Speed is kept and angle in = angle out, as long as n is 1 unit long.

---

## Related Documents
- **[Move and Collide vs Move and Slide](<Move and Collide vs Move and Slide.md>)** — where `movement` and its normal come from, and why `move_and_slide` slides instead of bouncing.
- **[Paddle Steering in Breakout](<Paddle Steering in Breakout.md>)** — the one surface in my game that doesn't use `bounce()`.
- **[Collision Layers and Masks](<Collision Layers and Masks.md>)** — decides what the ball can hit in the first place.

## Sources
- [Godot docs: Vector2 (bounce, dot, normalized)](https://docs.godotengine.org/en/stable/classes/class_vector2.html)
