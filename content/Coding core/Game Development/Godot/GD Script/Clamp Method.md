# `clamp` — Keeping Values Inside Limits

`clamp` pushes a value back inside a range: anything below the minimum becomes the minimum, anything above the maximum becomes the maximum, and anything in between is left alone. In my Dodge the Creeps player it keeps the player on the screen. Every result below was printed by Godot 4.7.2.

> [!info] The Mental Model
> Think of a fence from `min` to `max`. `clamp` never moves a value that is already inside the fence; it only pulls a value that went past the fence back to the nearest edge.

---

## `clamp` on a Number

`clamp(value, min, max)` is a global function, so all three values go in the brackets.

| Call | Result | Why |
|---|---|---|
| `clamp(-20, -1, 5)` | `-1` | below the minimum, so pushed up to `-1` |
| `clamp(3, -1, 5)` | `3` | already inside, so unchanged |
| `clamp(9, -1, 5)` | `5` | above the maximum, so pushed down to `5` |

`clampf` and `clampi` do the same for a float or an int only.

---

## `Vector2.clamp`: x and y Separately

```gdscript
func _ready():
	screen_size = get_viewport_rect().size   # (480, 720) in my project

func _physics_process(delta):
	# ... velocity worked out from the arrow keys ...
	position += velocity * delta
	position = position.clamp(Vector2.ZERO, screen_size)
```

- `Vector2.ZERO` is (0, 0), the top-left corner of the screen: the minimum.
- `screen_size` is (480, 720), the bottom-right corner: the maximum.
- So x stays between 0 and 480, and y between 0 and 720, **each on its own**.

| `position` before | after `.clamp(Vector2.ZERO, screen_size)` |
|---|---|
| (1022, 341) | (480, 341): too far right, so only x is pulled back |
| (-50, 800) | (0, 720): too far left and too low, so both are pulled back |
| (200, 300) | (200, 300): already on screen |

> [!example] My player, tested on a copy of the project
> Without the clamp line, holding right for 2 s took the player from x = 229 to x = 1022, off a 480-wide screen. With it:
> held right 2 s → (480, 341) · then left + up 3 s → (0, 0) · then down 3 s → (0, 720).

---

## Three Values, Two in the Brackets

`position.clamp(...)` is a **method**: a function that belongs to a value. The value before the dot is the one being clamped, so the brackets hold only the other two.

| Call | Value clamped | min | max |
|---|---|---|---|
| `clamp(-20, -1, 5)` | `-20` | `-1` | `5` |
| `position.clamp(Vector2.ZERO, screen_size)` | `position` (before the dot) | `Vector2.ZERO` | `screen_size` |

It's the same pattern as other `Vector2` methods: `Vector2.UP.rotated(rotation)` turns `Vector2.UP`, and `velocity.normalized()` and `velocity.length()` work on `velocity` with nothing in the brackets.

---

## Why Not `clamp(position, Vector2.ZERO, screen_size)`?

The global `clamp` doesn't treat x and y separately. It compares whole vectors **x first, and looks at y only when the x values are equal**, the way you sort words by their first letter. Then it returns one whole vector: the value unchanged, the whole `min`, or the whole `max`.

| `position`  | `clamp(position, min, max)`               | `position.clamp(min, max)` |
| ----------- | ----------------------------------------- | -------------------------- |
| (1022, 341) | (480, 720) ✗ also jumps to the bottom     | (480, 341)                 |
| (-50, 800)  | (0, 0) ✗ jumps to the top-left corner     | (0, 720)                   |
| (200, 900)  | (200, 900) ✗ left 180 px below the screen | (200, 720)                 |
| (480, 900)  | (480, 720): x ties, so y decides          | (480, 720)                 |
| (0, -10)    | (0, 0): x ties, so y decides              | (0, 0)                     |

> [!warning] Common mistake
> Writing `clamp(position, ...)` for a vector. It looks right, but it judges by x and drags y along with it. For vectors, always use the method: `vector.clamp(min, max)`.

---

## Using It in the Player Script

- **Move first, clamp second.** Clamping after `position += velocity * delta` means every physics step ends on the screen.
- **Part of the sprite can still stick out.** `position` is the sprite's centre, so the centre stops at the edge and the rest hangs past it. My player sprite is 108 × 135 px with no scale, so up to 54 px can stick out at the sides and 67.5 px at the top or bottom.
- **Measure the screen once, in `_ready()`.** `get_viewport_rect()` only works once the node is in the scene tree.

---

> [!tip] Key Takeaway
> A number: `clamp(value, min, max)`. A vector: `vector.clamp(min, max)`, which keeps x and y inside their limits separately. The value before the dot is the third value.

---

## Related Documents
- **[Process vs Physics Process and Jump Height](<Process vs Physics Process and Jump Height.md>)** — the `position += velocity * delta` step that comes before the clamp, and why it belongs in `_physics_process`.
