# `ndim`, `shape` and Axes

_Python for Data Analysis (McKinney, 3rd ed.) › Chapter 4 › §4.1 The NumPy ndarray_

Every NumPy array has a `shape` and an `ndim`. **`ndim` is the number of axes (dimensions)**: how many indexes you need to reach one single number. It never counts rows or elements; those are in `shape`.

> [!abstract] Mental model
> `ndim` answers "**how many directions** can I move in?", and `shape` answers "**how far** can I go in each direction?". A line (1 direction), a table (rows and columns: 2), a stack of tables (sheet, row, column: 3). `ndim` is always `len(arr.shape)`.

---

## Examples

| Array | Looks like | `shape` | `ndim` | Reach one number with |
|---|---|---|---|---|
| `np.array(7)` | a single number | `()` | **0** | no index needed |
| `np.array([1, 2, 3])` | a row of numbers | `(3,)` | **1** | `a[i]` |
| `np.array([[1, 2], [3, 4.5], [5, 6]])` | a table: 3 rows, 2 columns | `(3, 2)` | **2** | `a[i, j]`, e.g. `a[1, 0]` → `3.0` |
| `np.zeros((2, 3, 4))` | 2 sheets, each a 3×4 table | `(2, 3, 4)` | **3** | `a[k, i, j]`, e.g. `a[1, 2, 3]` |
| `np.array([[1, 2, 3]])` | a table with just one row | `(1, 3)` | **2** | `a[0, j]` |

(All checked in NumPy 2.5.)

> [!warning] `ndim` is not the number of rows
> The `(3, 2)` table has **3 rows**, but `ndim` is **2**: it's 2-D because it has two axes (rows and columns). The 3 lives in `shape`. Likewise, `meshgrid`'s 1,000 × 1,000 grid holds a million numbers, and its `ndim` is still 2.

> [!tip] Two quick ways to read `ndim`
> - Count the **opening brackets** at the start of the printed array: `array([[...` has two, so it's 2-D. That's also why `[[1, 2, 3]]` is 2-D even with one row.
> - Count the numbers in `shape`: `(2, 3, 4)` has three, so `ndim` is 3.

---

## Reading `shape` From Nested Brackets (Follow-up)

Read the brackets **from the outside in**. Each level of brackets is one axis, and that axis's size is **how many items sit directly inside that level**:

```python
b = np.array([[[1, 2, 3]]])
#            ↑↑↑
#            ││└─ innermost list: 3 numbers      → last axis = 3
#            │└── middle list: holds 1 list      → middle axis = 1
#            └─── outer list: holds 1 list       → first axis = 1
b.shape   # (1, 1, 3)
```

Think of a **box holding 1 folder holding 1 sheet with 3 numbers on it**. Each layer you open has exactly one thing inside until the last, which has 3. Indexing peels off one layer at a time:

| Expression | Result | Shape |
|---|---|---|
| `b` | `[[[1 2 3]]]` | `(1, 1, 3)` |
| `b[0]` (open the box) | `[[1 2 3]]` | `(1, 3)` |
| `b[0][0]` (open the folder) | `[1 2 3]` | `(3,)` |
| `b[0, 0, 2]` (read the 3rd number) | `3` | (a single number) |

Adding brackets or items changes exactly one number in the shape:

| Input | `shape` |
|---|---|
| `[1, 2, 3]` | `(3,)` |
| `[[1, 2, 3]]` | `(1, 3)` |
| `[[[1, 2, 3]]]` | `(1, 1, 3)` |
| `[[[1, 2, 3], [4, 5, 6]]]` | `(1, 2, 3)`: the middle level now holds 2 lists |
| `[[[1, 2, 3]], [[4, 5, 6]]]` | `(2, 1, 3)`: the outer level now holds 2 items |

(All checked in NumPy 2.5.) A size of **1** means that level is just a wrapper with a single thing in it: it still counts as an axis, so it adds to `ndim`, but it doesn't add any data.

---

## A Real-World Picture

| Data | Axes | `ndim` |
|---|---|---|
| one stock's closing price for 250 days | days | 1, shape `(250,)` |
| 50 stocks × 250 days | stocks, days | 2, shape `(50, 250)` |
| 50 stocks × 250 days × open/high/low/close | stocks, days, price type | 3, shape `(50, 250, 4)` |

Adding a new *kind* of direction adds an axis (`ndim` + 1); adding more of the same (more days, more stocks) only changes a number in `shape`.

---

> [!tip] Key Takeaway
> `ndim` = how many axes = how many indexes to reach one number = `len(shape)`. The sizes along those axes (like "3 rows") are in `shape`, not `ndim`.

---

## Related Documents
- **[What meshgrid does](<2026-10-22 - What meshgrid does.md>)**: meshgrid's outputs are 2-D (`ndim` 2) tables.
- **[Python for Data Analysis (Main)](<Python for Data Analysis (Main).md>)**: what each chapter covers.
