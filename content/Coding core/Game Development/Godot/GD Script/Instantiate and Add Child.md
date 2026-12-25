# `instantiate()` and `add_child()` — Spawning Scenes While the Game Runs

In my Dodge the Creeps game, Main spawns a new mob every time `MobTimer` fires. That takes three pieces: a **PackedScene** (the blueprint), **`instantiate()`** (build one mob from it) and **`add_child()`** (put that mob into the game). Every result below was printed by Godot 4.7.2 on a copy of my project.

> [!info] The Mental Model
> The PackedScene is the **instructions** for a toy. `instantiate()` **builds the toy on the workbench**: it's real, and you can set it up there, but it isn't on stage. `add_child()` **puts it on the stage**. Only what's on the stage, the scene tree, is drawn, moved and able to touch anything.

---

## The Blueprint: `@export var mob_scene: PackedScene`

```gdscript
@export var mob_scene: PackedScene
```

- **`@export`** shows the variable as a box in the Inspector, and Godot saves whatever goes in the box into `main.tscn`.
- **`: PackedScene`** means only a saved scene file fits: the scene stored as a recipe ("an Enemy RigidBody2D with these three children"), **not** a live node.

Dragging `mob.tscn` into Main's **Mob Scene** box wrote these lines into `main.tscn`:

```
[ext_resource type="PackedScene" path="res://scenes/mob.tscn" id="4_tbgi4"]
mob_scene = ExtResource("4_tbgi4")
```

So Main can use the mob scene without any mob being in the tree. Tested: `mob_scene` is a **PackedScene** pointing at `res://scenes/mob.tscn`, and *is it a node?* gives **false**.

> [!warning] The box starts empty
> The code never fills an `@export` box; you do, in the Inspector. Left empty, `mob_scene` is `null`, and the first spawn crashes with *"Cannot call method 'instantiate' on a null value."* Fix: select **Main** → Inspector → **Mob Scene** → drag `mob.tscn` in.

`var mob_scene = preload("res://scenes/mob.tscn")` works the same way from code. `@export` lets you swap in a different scene from the Inspector without editing the script.

---

## `instantiate()`: Build One

`mob_scene.instantiate()` builds a **new, separate** node tree from the blueprint and hands it back. It exists in memory, but it is **not in the game yet**.

| Moment                      | What Godot showed                                                                                                                                                           |
| --------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Right after `instantiate()` | a new **Enemy** RigidBody2D with AnimatedSprite2D, CollisionShape2D and VisibleOnScreenNotifier2D · position (0, 0) · its `_ready` has **not** run · in the tree? **false** |
| A second `instantiate()`    | a **different** node with its own position: one blueprint can make endless mobs                                                                                             |

---

## `add_child()`: Put It in the Game

The scene tree is the list of everything in the game right now. Each frame, Godot **only** does these for nodes inside it:

- draw them on screen
- move them with physics (velocity, gravity)
- check collisions
- run `_ready`, `_process` and `_physics_process`

`add_child(node)` hangs a node under the node you call it on. In `main.gd` a bare `add_child(mob)` means **Main's** `add_child` (the script is on Main), so the mob becomes Main's child, next to Player and Timers.

> [!example] A mob placed right on top of the player, tested
> Timers off, so only this mob could touch the player:
>
> | | Not added yet | After `main.add_child(mob)` |
> |---|---|---|
> | Parent | none | **Main** (path `/root/Main/Enemy`) |
> | Drawn on screen? | no | yes |
> | 1 second later | still at (240, 450): didn't move | moved to (240, 544) |
> | Touching the player | `hit` fired **0** times | `hit` fired **1** time, player hidden |

> [!tip] See it live
> Run the game, then click **Remote** at the top of the Scene panel. Each time `MobTimer` fires, a new mob node appears under Main, and it disappears when the mob leaves the screen and `queue_free()` removes it.

---

## Why Two Steps? The Spawner Line by Line

The gap between `instantiate()` and `add_child()` is there on purpose: you **set the mob up on the workbench**, so it enters the game already in place.

```gdscript
func _on_mob_timer_timeout():
	var mob = mob_scene.instantiate()            # build it (not in the game yet)

	mob_spawn_location.progress_ratio = randf()  # random point on the screen edge
	mob.position = mob_spawn_location.position   # put the mob there
	var direction = mob_spawn_location.rotation + PI / 2
	direction += randf_range(-PI / 4, PI / 4)
	mob.rotation = direction                     # turn it
	var velocity = Vector2(randf_range(150.0, 250.0), 0.0)
	mob.linear_velocity = velocity.rotated(direction)  # give it a speed

	add_child(mob)                               # now it appears, already set up
```

Tested: after `instantiate()` the mob sat at (0, 0). After setting position (480, 200) and velocity (−200, 0) it was still outside the tree. After `add_child()` its `_ready` ran (it picked the "swim" animation), and half a second later it was at (386, 200).

> [!warning] Common mistakes
> - **`add_child(mob_scene)`**: the blueprint isn't a node, so it can't go in the tree. Godot refuses it; forced, it fails with *"Required object "rp_child" is null."* Always `instantiate()` first.
> - **Forgetting `add_child()`**: the mob is built but never appears, moves or collides, and it stays in memory until something calls `free()` on it.
> - **Leaving the `@export` box empty**: see the warning above.

---

> [!tip] Key Takeaway
> PackedScene = the blueprint. `instantiate()` = build a new copy, still outside the game, where you set it up. `add_child()` = put it in the scene tree, the only place Godot draws, moves and collides things.

---

## Related Documents
- **[Clamp Method](<Clamp Method.md>)** — the player script from the same Dodge the Creeps project, keeping the player on the screen.
