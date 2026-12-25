# Collision Layers and Masks — Who Notices Whom

In my Breakout game the ball flew straight through the paddle, even though both had collision shapes. The cause was their collision **layers** and **masks**. This page explains how the two work together. Every number below was printed by Godot 4.7.2 on a copy of my project.

> [!info] The Mental Model
> Think of radio. My **layer** is the channel I broadcast on; my **mask** is the channels I listen to. **A notices B only if A's mask includes B's layer.** Each object checks only its own mask, so noticing can go one way without the other.

![Collision layers and masks, with my Breakout ball and paddle](<Collision Layers and Masks.png>)

---

## Where They Live

Every physics object (StaticBody2D, CharacterBody2D, RigidBody2D, Area2D) has both, in the Inspector under **CollisionObject2D → Collision**:

| Setting | Question it answers | In my game |
|---|---|---|
| **Layer** | Which group(s) am I in? | ball: 2 · paddle: 1 · walls and bricks: 1 |
| **Mask** | Which groups do I look for? | ball: 1 · paddle: 1 · bottom zone: 1 |

- An object can tick **several boxes** in either row: it can be in more than one group, or look for more than one group.
- The boxes can be given names under Project Settings → Layer Names → 2D Physics (for example "world", "ball"), so the Inspector shows names instead of numbers.

---

## One-Way: Each Object Decides for Itself

"Noticing" means different things for different nodes:

- **CharacterBody2D** (ball, paddle): it notices things **while it moves itself**. For `move_and_collide` and `move_and_slide`, **only the moving body's mask counts**: what it notices stops it, and `move_and_collide` hands back a collision report. Nothing ever pushes it.
- **Area2D** (my bottom zone): it **reports** bodies whose layer is in **its** mask. It never blocks anything.

Tested with my ball and paddle: the ball moved 200 px down onto the paddle, then the paddle moved 80 px up into a ball that was standing still.

| Setup | Ball moves into paddle | Paddle moves into ball |
|---|---|---|
| Both on layer 2, mask 1 (my first version) | passes through (y 500 → 700) | passes through |
| **Ball layer 2, paddle layer 1, both mask 1 (my game now)** | **stops at y 583.6, can bounce** | **passes through** |
| Both on layer 1, mask 1 | stops at y 583.6 | the paddle stops at y 576.3: the ball blocks it |

The middle row is the one Breakout wants: the ball reacts to the paddle, and the paddle keeps moving under my keys no matter where the ball is.

---

## What Breaks It

> [!warning] Same layer and same mask on the ball and the paddle
> Both notice each other, and each reacts for itself. The ball still bounces, but now the paddle is **stopped** whenever it runs into the ball (tested: it got only 23.7 px of its 80 px move). Keep the paddle's mask off the ball's layer.

> [!warning] A zone that can't see the ball
> My bottom zone is an Area2D with mask 1, and the ball is on layer 2, so the ball overlapping it was **not reported**. With the zone's mask on 2, it was. A zone's mask must include the layer of whatever it should detect.

> [!warning] The instance can override the scene
> `bottom_border.tscn` itself has mask 2, but its copy in `main.tscn` was changed to mask 1, and the copy is what runs. Check the node in the scene where it's actually used. The Inspector shows a ↺ (revert) arrow next to values an instance has changed.

---

> [!tip] Key Takeaway
> Layer = what I am; mask = what I look for. A notices B only if A's mask includes B's layer, and each object checks only its own mask. For moving bodies only the mover's mask counts; an Area2D reports what's in its mask and blocks nothing.

---

## Related Documents
- **[Linear Velocity vs Velocity](<Linear Velocity vs Velocity.md>)** — the three kinds of bodies and what moves each one (my code with `move_and_slide`, or the physics engine).
- **[Process vs Physics Process and Jump Height](<Process vs Physics Process and Jump Height.md>)** — the physics step in which `move_and_collide` and `move_and_slide` run.
- **[Instantiate and Add Child](<Instantiate and Add Child.md>)** — scenes and their instances, which is where an instance can override a scene's settings.
