# Creating Arrays: `zeros`, `ones`, `full` and `empty`

_Python for Data Analysis (McKinney, 3rd ed.) › Chapter 4 › §4.1 Creating ndarrays_

All four functions create an array of a given **shape** (and dtype, float64 by default). They differ only in **what they put in the slots to begin with**, and `np.empty` puts nothing there at all.

> [!abstract] Mental model
> Booking a hotel room. `np.zeros` and `np.ones` give you a room that has been cleaned and set up a certain way. `np.empty` hands you the key to the room **as the last guest left it**. That's fine if you're going to redo everything anyway, and a problem if you assume it's clean.

---

## What Each One Does

| Function | Starting values | Use it when |
|---|---|---|
| `np.zeros(shape)` | all 0 | you want a clean start, or you'll add into it (counters, totals) |
| `np.ones(shape)` | all 1 | you'll multiply into it, or need a mask of 1s |
| `np.full(shape, 7)` | all 7 | you need a specific starting value |
| `np.empty(shape)` | **whatever bytes were already in that memory** | you will **overwrite every slot** before reading any |

`np.empty` only **reserves** the memory; it skips writing a starting value. What you see is leftover data, which usually looks like nonsense:

```python
np.empty((2, 3))
# [[6.23042070e-307 3.56043053e-307 1.60219306e-306]
#  [6.23059726e-307 1.06811422e-306 3.11525958e-307]]
```

---

## Why `np.empty` Exists

**1. NumPy arrays can't grow cheaply, so you make the full size first and fill it in.** A Python list can `append` cheaply; a NumPy array has a fixed size, and `np.append` copies the whole array every time. The fast pattern is to create the final-size array, then fill each slot:

```python
results = np.empty(20_000)        # the full size, up front
for i in range(20_000):
    results[i] = i * 2            # every slot gets written
```

Measured (Python 3.14, NumPy 2.5): filling a pre-made array took about **0.7 ms**; growing one with `np.append` 20,000 times took about **36 ms**, roughly 50× slower.

**2. It skips the work of writing starting values you'd throw away.** For 10 million numbers, `np.ones` took about 9.6 ms (it must write a 1 into every slot), while `np.empty` took about 0.01 ms.

> [!note] An honest caveat
> In the same test `np.zeros` was **just as fast** as `np.empty`, because the operating system hands out already-zeroed memory cheaply. So in everyday code the speed difference between `zeros` and `empty` is usually tiny. `np.empty` mostly says "I will fill all of this myself".

> [!important] What actually makes code fast (follow-up)
> `np.empty` is **not** the speed trick. Filling 200,000 numbers (Python 3.14, NumPy 2.5):
>
> | Method | Time |
> |---|---|
> | Python list, `append` in a loop | 6.8 ms |
> | `np.empty`, then fill in a Python loop | 7.7 ms |
> | `np.zeros`, then fill in a Python loop | 7.7 ms |
> | **vectorized**: `np.arange(n) * 2.0`, no Python loop | **0.47 ms** |
>
> - **Pre-allocating beats growing.** `np.append` copies the whole array every time (20,000 appends: 36.7 ms; a list does the same in 0.42 ms, because a list keeps spare room at the end). Making the array at full size once, with `np.empty` **or** `np.zeros`, avoids that.
> - **A Python loop is slow whatever it fills.** Each step runs Python code, so filling a NumPy array element by element is no faster than a list.
> - **Real speed comes from vectorization**: one NumPy operation on the whole array runs the loop in C (about 15× faster here).
> - Why `np.empty` itself is quick: it only asks the operating system for a block of memory and records the shape and dtype; it touches none of the slots. `np.ones` must write a 1 into every slot, and `np.zeros` gets memory the OS has already zeroed, so it's nearly as quick.

### Growing an array: why `np.append` is slow (follow-up)

A NumPy array has a **fixed size**; it can't grow in place. So `np.append(arr, x)` always **builds a brand-new, bigger array and copies everything over**. The original is left unchanged:

```python
a = np.array([1, 2, 3])
b = np.append(a, 4)     # a = [1 2 3] (unchanged), b = [1 2 3 4], b is a → False
```

Combining **once** is cheap: `np.concatenate([old, new_block])` with 30,000 numbers took about 0.003 ms. The problem is combining **once per value**: the 1st append copies 1 number, the 2nd copies 2, …, the 20,000th copies 20,000, for **200,010,000** copies in total.

| Building 20,000 values | Time |
|---|---|
| `np.append` one value at a time | 35 ms |
| `np.zeros(20_000)` once, then `r[i] = …` | 0.74 ms |
| Python list `append`, then `np.array(lst)` once at the end | 0.75 ms |

- **Pre-allocating isn't "make a chunk, then append it".** The full-size array **is** the final result: you write each value into its slot (`r[i] = value`) and never append anything.
- **Don't know the final size?** Collect the values in a Python **list** (lists keep spare room, so `append` is cheap), then convert **once**: `np.array(lst)`.
- **Already have an array and a block of new values?** Combine them **once** with `np.concatenate`.

### When to reach for `np.empty` (follow-up)

`np.empty` is the **blank container** for when **each position gets its own computed value** and no single starting value is useful. `np.full` or `np.zeros` would write a value you're about to overwrite anyway.

```python
m = np.empty((3, 3))
for i in range(3):
    for j in range(3):
        m[i, j] = i * 10 + j        # any logic you like, per position
# [[ 0.  1.  2.]
#  [10. 11. 12.]
#  [20. 21. 22.]]
```

The typical case is when each value depends on the **previous** one, so it can't be one array expression:

```python
balance = np.empty(6)
balance[0] = 1000
for t in range(1, 6):
    balance[t] = balance[t - 1] * 1.01 - 50   # 1% growth, 50 withdrawn each month
# [1000.  960.  919.6  878.8  837.58  795.96]
```

- **Try a vectorized formula first.** The grid above is just `np.arange(3)[:, None] * 10 + np.arange(3)`, with no loop.
- **Different values, same type.** Each slot can hold its own value, but an array has **one dtype**: mixing `1.5` and `"AAPL"` turns everything into strings (`<U32`). Mixed kinds of data belong in pandas (Chapter 5).
- **A safer "empty":** `np.full(n, np.nan)` marks unfilled slots as `nan` instead of garbage, so a forgotten slot is easy to spot.
- **No append afterwards:** the filled array is the result. Appending would just add extra elements.

### `np.array` vs `np.asarray` (follow-up)

| | `y = np.array(x)` | `y = np.asarray(x)` |
|---|---|---|
| `x` is already an ndarray | **copy**: `y is x` → False; changing `y` leaves `x` alone | **same array**: `y is x` → True; `y[0] = 99` changes `x` too |
| `x` is a list | converts it to a new array | converts it to a new array (no difference) |
| a different `dtype` is asked for | copy | copy (it has to convert) |

Use `np.asarray` when a function should **accept** either a list or an array and you don't need your own copy (it avoids a pointless copy of big arrays). Use `np.array` (or `.copy()`) when you'll change the result and must not touch the original.

> [!warning] Forget one slot and you get garbage, silently
> ```python
> e = np.empty(6)
> e[:3] = 1.0
> print(e)   # [1. 1. 1. 6.23e-307 1.07e-306 3.12e-307]: the last three are junk
> ```
> No error tells you. **When in doubt, use `np.zeros`**, which is safe and nearly always just as fast.

---

> [!tip] Key Takeaway
> `np.empty(shape)` = "reserve the space, I'll fill every slot myself". It exists because NumPy arrays are made at full size and then filled; it skips writing starting values. Use it only when every element will be overwritten; otherwise use `np.zeros`.

---

## Related Documents
- **[ndim, shape and axes](<ndim, shape and axes.md>)**: what the `shape` you pass means.
- **[What meshgrid does](<2026-10-22 - What meshgrid does.md>)**: its loop example fills an `np.empty` grid slot by slot.
- **[Python for Data Analysis (Main)](<Python for Data Analysis (Main).md>)**: what each chapter covers.
