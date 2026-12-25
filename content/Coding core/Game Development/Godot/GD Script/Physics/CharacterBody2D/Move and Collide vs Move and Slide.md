# `move_and_collide` vs `move_and_slide` — How a CharacterBody2D Moves When It Hits Something

My Breakout ball and my paddle are both CharacterBody2D, but they need different movement functions. Both change the body's position; the difference is what happens when the move runs into something. Every number below was printed by Godot 4.7.2 on a copy of my project: my ball (radius 8) against my top wall.

Godot official link  [Physics introduction — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/physics/physics_introduction.html#doc-physics-introduction)
[Using CharacterBody2D/3D — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/physics/using_character_body_2d.html#bouncing-reflecting)

> [!info] The Mental Model
> **`move_and_collide`** moves the distance I give it and **stops at the first touch**, then hands me a report; what happens next is my code's job. **`move_and_slide`** moves by the body's own `velocity` and, when it touches something, **slides the rest of the move along the surface** and changes `velocity` for me.

![move_and_collide vs move_and_slide on my ball and top wall](<Move and Collide vs Move and Slide.png>)

---

## Side by Side

|                | `move_and_collide(motion)`                                                           | `move_and_slide()`                                                                                          |
| -------------- | ------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| What I pass    | a distance in pixels for **this tick**, so I multiply by `delta` myself              | nothing: it reads the body's `velocity` (pixels per **second**) and multiplies by `delta` itself            |
| On a hit       | **stops** touching the surface; the rest of the move is not used                     | **slides** the rest of the move along the surface (up to 4 times per call)                                  |
| `velocity`     | never read, never changed                                                            | changed: the part pointing into the surface is removed                                                      |
| Gives back     | a `KinematicCollision2D` report, or `null` if nothing was hit                        | `true` / `false` (hit anything?)                                                                            |
| Hit details    | in the report: `get_normal()`, `get_collider()`, `get_remainder()` (the unused part) | `get_slide_collision(i)`, `get_slide_collision_count()`, `is_on_floor()`, `is_on_wall()`, `is_on_ceiling()` |
| In my projects | the Breakout **ball** (with a bounce)                                                | the Breakout **paddle**, my platformer player                                                               |

---

## One Call That Crosses the Wall

From (100, 20), a step of (30, −40) would end inside the wall:

|                                                                               | Ends at                           | The rest of the move                 | `velocity` after          |
| ----------------------------------------------------------------------------- | --------------------------------- | ------------------------------------ | ------------------------- |
| `move_and_collide(Vector2(30, -40))`                                          | (108.9, 8.1): stopped, touching   | (21.1, −28.1), in the report, unused | unchanged                 |
| `move_and_slide()` with `velocity` (1800, −2400), which is (30, −40) per tick | (130.0, 8.8): slid along the wall | used: the sideways part carried on   | (1800, −2400) → (1800, 0) |

---

## One Second of Movement

From (100, 100) with `velocity` (300, −400) px/s, 60 ticks:

|                                                                           | Where it ends up                                                               | Speed                                  |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | -------------------------------------- |
| `move_and_collide` alone                                                  | stuck at (169, 8) from 0.33 s on: every tick it hits the wall again right away | `velocity` still points into the wall  |
| `move_and_slide`                                                          | runs along the top wall to (400, 9)                                            | 500 → 300: the upward part was removed |
| `move_and_collide` + `velocity = velocity.bounce(collision.get_normal())` | bounces back down to (399, 315)                                                | stays 500                              |

That last row is a Breakout ball: it keeps its speed and reflects off whatever it hits.

---

## What Breaks It

> [!warning] Forgetting `delta` with `move_and_collide`
> It takes pixels for this tick, not a speed. Passing `velocity` straight in moves the body a whole second's worth every tick, 60 times too fast.

> [!warning] Ignoring the report
> With `move_and_collide` and nothing done on a hit, the body just stops at the wall and stays there (stuck at (169, 8) above). The bounce, or any other reaction, is my code's job.

> [!warning] Using `move_and_slide` for a bouncing ball
> It slides along walls and quietly shrinks `velocity`, so the ball loses speed and skims along the edges instead of bouncing.

---

> [!tip] Key Takeaway
> `move_and_collide`: I pass this tick's distance; it stops at the first touch and gives me a report, and I decide what happens. `move_and_slide`: it uses `velocity` and `delta` itself, slides along what it hits, and changes `velocity`. Ball → `move_and_collide` + bounce; paddle and platformer characters → `move_and_slide`.

---

## Related Documents
- **[Linear Velocity vs Velocity](<Linear Velocity vs Velocity.md>)** — the three kinds of bodies and what moves each; `velocity` belongs to CharacterBody2D.
- **[Collision Layers and Masks](<Collision Layers and Masks.md>)** — decides what these functions can hit: only the moving body's mask counts.
- **[Process vs Physics Process and Jump Height](<Process vs Physics Process and Jump Height.md>)** — the physics tick both functions run in, and where `delta` comes from.
