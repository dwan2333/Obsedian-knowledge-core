# `linear_velocity` vs `velocity` — Moving a RigidBody2D

In my Dodge the Creeps spawner, one line sends each mob flying: `mob.linear_velocity = velocity.rotated(direction)`. The word "velocity" appears twice, and they're two different things. This page explains both, and why `mob.velocity` doesn't work. Every number below was printed by Godot 4.7.2 on a copy of my project.

> [!info] The Mental Model
> Each kind of body has its own speed setting, and only one thing reads it. A **RigidBody2D** is moved by the **physics engine**, which reads `linear_velocity` on every physics step. A **CharacterBody2D** is moved by **my code**, when I call `move_and_slide()`, which reads `velocity`. A variable I name `velocity` myself is just a holder that nothing reads unless I use it.

---

## Two Things Called Velocity

```gdscript
var velocity = Vector2(randf_range(150.0, 250.0), 0.0)
mob.linear_velocity = velocity.rotated(direction)
```

| In the line                   | What it is                                                                    | Who reads it                                        |
| ----------------------------- | ----------------------------------------------------------------------------- | --------------------------------------------------- |
| `velocity` (right side)       | my own local variable in `main.gd`: a `Vector2` I made                        | nobody but this line; I could rename it `speed_vec` |
| `linear_velocity` (left side) | a built-in property of the mob, because `enemy.gd` says `extends RigidBody2D` | the physics engine, every physics step              |

`Main` is a plain `Node`, which has no built-in velocity, so the local variable clashes with nothing.

---

## Building the Arrow: `velocity.rotated(direction)`

A `Vector2` used as a velocity holds **two things at once**: the way the arrow points is the **direction**, and its length is the **speed**.

1. **Speed:** `Vector2(randf_range(150.0, 250.0), 0.0)` picks a random speed and points it right (angle 0), since only x has a value.
2. **Direction:** `.rotated(direction)` turns the arrow to the travel angle. The length doesn't change, so the speed stays what was picked.

The angle itself was chosen a few lines earlier, from the spawn point's rotation, `+ PI / 2` and a random ±45° (see [Path2D and PathFollow2D](<Path2D and PathFollow2D.md>)).

| `direction` | `Vector2(200, 0).rotated(direction)` | Length |
|---|---|---|
| 0 | (200, 0): right | 200 |
| PI / 2 | (0, 200): down | 200 |
| PI | (−200, 0): left | 200 |
| −PI / 2 | (0, −200): up | 200 |
| PI / 4 | (141.42, 141.42): down-right | 200 |

For example, a speed of 180 and a direction of PI/2 + 0.3 give (−53.2, 172.0): mostly down and a little left, still 180 long.

---

## What the Engine Does With `linear_velocity`

I set it **once**, before `add_child`, and `enemy.gd` has no movement code at all. The engine does the rest:

- **Every physics step, not every drawn frame.** Each step moves the body `linear_velocity × 1/60` s: at 200 px/s, exactly **3.33 px per step** (details in the next section, Physics Ticks, Not Drawn Frames).
- **`rotation` only turns the picture.** `mob.rotation = direction` makes the mob face where it's going; it doesn't steer. Tested with `rotation = PI / 2` (facing down) and `linear_velocity = (200, 0)`: the mob slid **right**, from x 100 to x 290 in one second, still facing down. That's why my spawner sets both from the same angle.
- **It moves the whole body.** The engine moves the RigidBody2D node; the sprite, collision shape and screen notifier are its children, so they ride along.
- **The engine changes it afterwards**:
  - **Damping:** the project default of 0.1 slows it a little.
  - **Gravity:** pulls it down unless Gravity Scale is 0.
  - **Collisions:** another body can knock it off course.

| Time | Position (set once to (0, 200) at y 100) | `linear_velocity` |
|---|---|---|
| 0.25 s | (240, 146) | (0, 195.4) |
| 0.50 s | (240, 197) | (0, 190.2) |
| 0.75 s | (240, 247) | (0, 185.2) |
| 1.00 s | (240, 296) | (0, 180.3) |

---

## Physics Ticks, Not Drawn Frames

A RigidBody2D moves **by itself**: not through my `_process(delta)` or `_physics_process(delta)`, and it doesn't even need a script. On every **physics tick** the engine moves it by

`linear_velocity × 1 / (Physics Ticks per Second)`

then updates `linear_velocity` for the next tick (gravity, damping, bounces). Physics Ticks per Second is a project setting (Project Settings → Physics → Common), **60 by default**, so each tick is 1/60 s.

> [!example] Tested: a RigidBody2D with no script
> `linear_velocity` (300, 0), gravity and damping off. To make the steps visible I slowed physics to **10 ticks a second** and let the screen draw **144 frames a second**:
> - x went 100 → 130 → 160: a jump of **30 px** (300 × 0.1 s) once per tick;
> - between two ticks, **14–15 drawn frames** showed the same x;
> - `_process` delta was 0.0069 s, the physics delta 0.1 s.
>
> At the default 60 ticks, each jump is 300 × 1/60 = 5 px.

> [!tip] Two settings that are easy to mix up
> **Physics Ticks per Second** decides how often bodies move; this is the one in the formula. The **frame rate** (FPS) is how often the screen redraws; it depends on my monitor and PC, and it doesn't change how a RigidBody2D moves. Both are often 60, which is why they get confused.

---

## Three Ways a Body Moves

| Node                | Its speed property                                                    | What moves it                                                                                   | Which clock                                        | In my projects                       |
| ------------------- | --------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | -------------------------------------------------- | ------------------------------------ |
| **Area2D**          | none (I make my own `velocity` variable)                              | my code: `position += velocity * delta`                                                         | `_process`: drawn frames, delta changes each frame | the Dodge the Creeps player          |
| **CharacterBody2D** | `velocity`                                                            | my code calls `move_and_slide()` (stops at walls and slides) or `move_and_collide()`            | `_physics_process`: physics ticks, fixed delta     | my platformer player, Breakout ball and paddle |
| **RigidBody2D**     | `linear_velocity` (straight-line speed) and `angular_velocity` (spin) | the physics engine by itself, no code needed                                                    | physics ticks, fixed delta                         | the mobs                             |

"Linear" means moving along a line, as opposed to **angular**, spinning. A rigid body has both.

---

## What Breaks It

> [!warning] Writing `mob.velocity = ...`
> A RigidBody2D has no `velocity`. When MobTimer fires, Godot stops with:
> `Invalid assignment of property or key 'velocity' with value of type 'Vector2' on a base object of type 'RigidBody2D (enemy.gd)'.`
> The function stops at that line, so `add_child` never runs and no mob appears. The editor doesn't underline it in advance; it only fails when the line runs.

> [!warning] Declaring my own `var velocity` in `enemy.gd`
> The error goes away, but the mob doesn't move at all: the engine never reads a variable I made up. Same in reverse: a CharacterBody2D with `velocity` set but no `move_and_slide()` didn't move either.

> [!warning] Gravity Scale left at 1
> The mob falls instead of flying straight: tested, a mob's velocity went from (−88, 1037) to (−84, 1478) in half a second. The tutorial sets Gravity Scale to 0 on the mob's RigidBody2D.

> [!warning] Setting `position` or `linear_velocity` every frame
> Setting `linear_velocity` once, as my spawner does, is fine. Godot's docs warn against changing a RigidBody2D's `position` or `linear_velocity` every frame: it fights the engine, which is moving the body itself. To push it during play, use `apply_central_impulse()` (a one-off kick) or `apply_central_force()` (a steady push); for full control, `_integrate_forces()`.

---

> [!tip] Key Takeaway
> `velocity` in my spawner is just my own arrow: random speed, turned to the travel angle with `.rotated(direction)`. `linear_velocity` is the RigidBody2D's built-in speed, which the physics engine reads every physics tick (Physics Ticks per Second, 60 by default, not the screen's frame rate) to move the whole body by `linear_velocity × 1/60`, with no code of mine. `velocity` belongs to CharacterBody2D and only does something when `move_and_slide()` runs.

---

## Related Documents
- **[Path2D and PathFollow2D](<Path2D and PathFollow2D.md>)** — where `direction` comes from: the spawn point's rotation, `+ PI / 2` and the random spread.
- **[Instantiate and Add Child](<Instantiate and Add Child.md>)** — why the speed is set before `add_child`: the mob enters the game already moving.
- **[Process vs Physics Process and Jump Height](<Process vs Physics Process and Jump Height.md>)** — the physics clock that decides how often the engine moves the body.
- **[Clamp Method](<Clamp Method.md>)** — the Area2D player from the same game, which moves itself with `position += velocity * delta`.
- **[Move and Collide vs Move and Slide](<Move and Collide vs Move and Slide.md>)** — the two ways my code moves a CharacterBody2D, for comparison with a RigidBody2D that moves itself.
