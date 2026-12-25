# `Path2D` and `PathFollow2D` — Spawning Mobs Along a Line

In my Dodge the Creeps game, every mob starts at a random spot on the edge of the screen and flies inward. Two nodes do that: a **Path2D** holds the line around the screen, and a **PathFollow2D** is a point that rides along it. Every number below was printed by Godot 4.7.2 on a copy of my project.

> [!example] Interactive visualizer
> **[Open the Path2D mob spawner](<Path2D Mob Spawner.html>)**: drag `progress_ratio` or `progress` to move the spawn point, read its position and rotation, spawn mobs (or turn the MobTimer on), and switch the path to counter-clockwise or `rotates` off to see what breaks. From any computer or phone: [web version](https://dwan2333.github.io/Obsedian-knowledge-core/Coding-core/Game-Development/Godot/GD-Script/Path2D-Mob-Spawner.html).

> [!info] The Mental Model
> The Path2D is a **track**, drawn in a direction. The PathFollow2D is a **runner** on that track: tell it how far along to stand, and it moves there and faces the way the track runs. Turn 90° to the runner's right and, on a clockwise track around the screen, you're always facing into the screen.

---

## Path2D: The Line

A **Path2D** stores the line I draw in the editor as a `Curve2D`: a list of points, which can also be curved. It doesn't move and isn't drawn in the game. It's only a shape for other nodes to use.

My `MobPath` is a rectangle around the screen, drawn **clockwise**:

```
(0, 0) → (480, 0) → (480, 720) → (0, 720) → back to (0, 0)
total length: 480 + 720 + 480 + 720 = 2400 px
```

---

## PathFollow2D: A Point That Rides the Line

A **PathFollow2D** must be a **child** of a Path2D (mine is `MobPath/MobSpawnLocation`). It always sits somewhere on its parent's line:

| Property                  | What it means                                                                        |
| ------------------------- | ------------------------------------------------------------------------------------ |
| `progress`                | how far along the line, in **pixels** from the start                                 |
| `progress_ratio`          | how far along as a **fraction** of the whole line: 0 = start, 0.5 = halfway, 1 = end |
| `rotates` (on by default) | the point turns to face the way the line runs at that spot                           |
| `loop` (on by default)    | going past the end wraps back to the start                                           |

Setting `progress` or `progress_ratio` moves the point there. They're two ways to say the same thing: `progress = 600` gave the same point as `progress_ratio = 0.25`.

| `progress_ratio` | `progress` | `position` | `rotation` |
|---|---|---|---|
| 0.00 | 0 px | (0, 0) | 0 (top edge, heading right) |
| 0.10 | 240 px | (240, 0) | 0 |
| 0.25 | 600 px | (480, 120) | +1.5708 (right edge, heading down) |
| 0.60 | 1440 px | (240, 720) | 3.1416 (bottom edge, heading left) |
| 0.75 | 1800 px | (0, 600) | −1.5708 (left edge, heading up) |

---

## Rotation: The Direction the Line Runs

`rotation` is the direction of travel at that spot, in the order the points were drawn, like electricity flowing along the wire with a direction.

- **90° steps only because my line is four straight edges.** The direction stays the same along an edge and jumps at each corner. On a curved line it changes gradually: a quarter circle gave 0°, 23°, 45°, 67°, 90° along it.
- **Down is positive.** In Godot 2D, y grows downward, so a positive angle turns **clockwise** on screen. `Vector2.DOWN.angle()` is **+1.5708** and `Vector2.UP.angle()` is **−1.5708**, the opposite of maths class, where y grows upward.
- **Godot keeps angles between −π and π.** The left edge is −π/2 (−1.5708), not 3π/2. Both point straight up at (0, −1); Godot uses the shorter name. Back at the start it's still −π/2, never 2π.

| Angle | Points | My edge |
|---|---|---|
| 0 | right (+x) | top |
| +π/2 ≈ +1.5708 | down (+y) | right |
| π ≈ 3.1416 | left (−x) | bottom |
| −π/2 ≈ −1.5708 | up (−y) | left |

---

## The Spawner, Line by Line

```gdscript
func _on_mob_timer_timeout():
	var mob = mob_scene.instantiate()

	mob_spawn_location.progress_ratio = randf()              # 1. random spot on the border
	mob.position = mob_spawn_location.position               # 2. put the mob there

	var direction = mob_spawn_location.rotation + PI / 2     # 3. turn 90° from the line: into the screen
	direction += randf_range(-PI / 4, PI / 4)                # 4. random spread of ±45°
	mob.rotation = direction

	var velocity = Vector2(randf_range(150.0, 250.0), 0.0)
	mob.linear_velocity = velocity.rotated(direction)        # 5. fly that way

	add_child(mob)
```

1. **`randf()` returns a number from 0 to 1**, and `progress_ratio` turns it into a spot on the line, whatever shape I drew. No working out which edge or which coordinates. Spots are spread evenly **by length**: in 100,000 random picks the two long sides got 59.9% and the top and bottom 40.1%, the same as 1440 and 960 px out of 2400.
2. My Path2D sits at (0, 0), so the follower's `position` is also its spot on screen.
3. `rotation` faces along the line; `+ PI / 2` turns that 90° clockwise, to the line's right-hand side. On a clockwise track, that's into the screen on every edge: down from the top edge, left from the right edge, up from the bottom edge (π + π/2 = 4.7124, the same direction as −π/2), right from the left edge.
4. The random ±45° makes each mob fly somewhere inside a 90° cone instead of straight across.

---

## What Breaks It

> [!warning] Drawing the path counter-clockwise
> The same rectangle drawn the other way puts the line's right-hand side **outside** the screen. Tested: at ratio 0.10 the spawn point was (0, 240) and `rotation + PI / 2` pointed at (−1, 0), off the screen. Every mob flies straight out and is freed by its `VisibleOnScreenNotifier2D`.

> [!warning] Turning `rotates` off
> The spawn point stops turning: its `rotation` stayed 0 at every ratio I tested, so `rotation + PI / 2` always points down. Mobs from the bottom edge leave at once.

> [!tip] Moving the Path2D
> `position` is measured from the parent. With `MobPath` moved to (100, 0), the follower's `position` stayed (240, 0) while its real spot on screen, `global_position`, was (340, 0). If the Path2D ever moves, use `mob.position = mob_spawn_location.global_position`.

---

> [!tip] Key Takeaway
> Path2D = the line, drawn in a direction. PathFollow2D = a point on it: `progress_ratio = randf()` picks a random spot, and its `rotation` is the way the line runs there (+π/2 is down in Godot). On a clockwise path, `rotation + PI / 2` always points into the screen.

---

## Related Documents
- **[Instantiate and Add Child](<Instantiate and Add Child.md>)** — the first and last lines of the spawner: building each mob from the PackedScene and putting it into the game.
- **[Clamp Method](<Clamp Method.md>)** — the player from the same Dodge the Creeps project, kept on the screen.
