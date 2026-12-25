# Universal Functions (ufuncs) and the `out=` Argument

_Python for Data Analysis (McKinney, 3rd ed.) › Chapter 4 › §4.3 Universal Functions_

A **ufunc** applies a simple function to every element of an array at once: `np.sqrt(arr)`, `np.add(a, b)`. Most create a **new** array for the result. The optional **`out=`** argument tells the ufunc to write the result into an array **you already have** instead.

> [!abstract] Mental model
> `out` is an empty tray you hand to the machine: "put the results in here". Without it, the machine fetches a new tray every time.

---

## Unary, Binary and Multiple Outputs

| Kind | Input | Examples | Result for `x = [1., -4., 9.]`, `y = [2., -5., 3.]` |
|---|---|---|---|
| **Unary** | one array | `np.abs`, `np.sqrt` | `np.sqrt(np.abs(x))`: abs → `[1. 4. 9.]`, then sqrt → `[1. 2. 3.]` |
| **Binary** | two arrays | `np.add`, `np.maximum` | `np.maximum(x, y)` compares position by position → `[ 2. -4.  9.]` |
| **Two outputs** | one array | `np.modf` | `frac, whole = np.modf([2.75, -1.5])` → `[ 0.75 -0.5 ]` and `[ 2. -1.]` (signs kept) |

---

## How `out=` Works, Step by Step

```python
x = np.array([1.0, -4.0, 9.0])
out = np.zeros(3)          # the tray: [0. 0. 0.]
np.add(x, 1, out=out)      # compute x + 1 = [2, -3, 10] and write it INTO out
print(out)                 # [ 2. -3. 10.]
```

1. `np.zeros(3)` makes an array with 3 slots, all 0.
2. `np.add(x, 1, ...)` computes 1 + 1, −4 + 1, 9 + 1.
3. `out=out` says: don't create a new array, **overwrite the slots of `out`** with those results.
4. `x` itself is unchanged: `[ 1. -4.  9.]`.

`np.add` also **returns** that same array, so `r = np.add(x, 1, out=out)` makes `r is out` True.

| Without `out=` | With `out=` |
|---|---|
| `new = np.add(x, 1)` creates a **brand-new** array | `np.add(x, 1, out=out)` **reuses** `out`'s memory |
| same values `[2, -3, 10]` | same values, written into `out` |

> [!warning] `out` doesn't copy the input
> After `np.add(x, 1, out=out)`, `out` holds `x + 1`, **not** a copy of `x`. Its old contents (the zeros) are simply overwritten.

---

## When `out=` Actually Saves Something (Follow-up)

In the quiz code it **saves nothing**. `out = np.zeros(3)` already creates a new array, so `result = np.add(x, 1)` (or just `x + 1`) does the same work in one line. The quiz used `out=` only to show what it does. It pays off when the array you write into **already exists** and would otherwise be thrown away:

| Situation | Without `out=` | With `out=` |
|---|---|---|
| **Update an array in place** | `x = np.add(x, 1)` builds a new array and moves the name `x` onto it | `np.add(x, 1, out=x)` (same as `x += 1`) overwrites `x`'s own memory |
| **A loop that reuses a buffer** | a new array on every pass | `buf = np.empty_like(big)` once, then `np.multiply(big, 1.0001, out=buf)` each pass |
| **Fill part of a bigger array** | `big[0] = a + b` builds a temporary `a + b`, then copies it in | `np.add(a, b, out=big[0])` writes straight into row 0 |
| **Huge arrays** | each step needs a temporary as big as the data (8 GB for a billion floats) | no temporary, so it can fit in memory |

> [!example] Measured (NumPy 2.5, 1 million floats, 200 passes)
> New array every pass: **0.234 s**. Reusing one buffer with `out=`: **0.024 s**, about 10 times faster. Most of the time saved is the cost of asking the operating system for fresh memory.

> [!warning] `x = np.add(x, 1)` and `np.add(x, 1, out=x)` aren't the same when something else points at `x`
> ```python
> x = np.array([1., -4., 9.]); y = x      # y is another name for the same array
> x = np.add(x, 1)       # x → new array [ 2. -3. 10.];  y still [ 1. -4.  9.]
> x = np.array([1., -4., 9.]); y = x
> np.add(x, 1, out=x)    # same array changed:  x and y both [ 2. -3. 10.]
> ```
> Rebinding leaves every other name and view on the old values; `out=x` changes the one shared array.

(All outputs checked in NumPy 2.5.)

---

> [!tip] Key Takeaway
> Ufuncs work element by element; `out=` sends the result into an existing array instead of making a new one. The values are the same; only where they're stored changes, so it saves something only when that array already exists (in place, a reused loop buffer, a slice of a bigger array).

---

## Related Documents
- **[Random Generators and Seeds](<Random Generators and Seeds.md>)**: §4.2.
- **[ndim, shape and axes](<ndim, shape and axes.md>)**: §4.1 basics.
- **[Python for Data Analysis (Main)](<Python for Data Analysis (Main).md>)**: what each chapter covers.
