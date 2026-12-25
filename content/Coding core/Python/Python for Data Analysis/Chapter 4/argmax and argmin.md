# `argmax` and `argmin` — Where the Biggest and Smallest Values Are

_Python for Data Analysis (McKinney, 3rd ed.) › Chapter 4 › §4.4 Mathematical and Statistical Methods_

`max` tells you **what** the biggest value is; `argmax` tells you **where** it is, as an index. `argmin` does the same for the smallest value. The name comes from math: $\arg\max_i x_i$ means "the $i$ that makes $x_i$ largest".

> [!abstract] Mental model
> `max` answers "what was the highest closing price?"; `argmax` answers "on which day?". Feed the index back into the array and you get the value: `arr[arr.argmax()] == arr.max()`.

---

## On a 1-D Array

```python
prices = np.array([101.2, 99.8, 104.5, 103.1, 104.5, 98.7])   # day 0 … day 5
prices.argmax()             # 2      the highest price is on day 2
prices.argmin()             # 5      the lowest is on day 5
prices[prices.argmax()]     # 104.5  the same as prices.max()
```

| Call | Returns | Here |
|---|---|---|
| `prices.max()` | the largest **value** | `104.5` |
| `prices.argmax()` | the **index** of the largest value | `2` |
| `prices.min()` | the smallest **value** | `98.7` |
| `prices.argmin()` | the **index** of the smallest value | `5` |

- **Ties:** 104.5 appears on day 2 and day 4; `argmax` returns the **first** one, 2.
- **Two spellings:** `prices.argmax()` and `np.argmax(prices)` do the same thing.

---

## On a 2-D Array: Choose an `axis`

```python
m = np.array([[3, 9, 2],
              [7, 1, 8]])
```

| Call | Result | What it means |
|---|---|---|
| `m.argmax()` | `1` | no axis: the position in the **flattened** array `[3, 9, 2, 7, 1, 8]` |
| `np.unravel_index(m.argmax(), m.shape)` | `(0, 1)` | turns that flat position back into (row, column) |
| `m.argmax(axis=0)` | `[1 0 1]` | for **each column**, the row holding its max (7 in row 1, 9 in row 0, 8 in row 1) |
| `m.argmax(axis=1)` | `[1 2]` | for **each row**, the column holding its max (9 in column 1, 8 in column 2) |
| `m.argmin(axis=1)` | `[2 1]` | for each row, the column holding its min (2, then 1) |

`axis=0` works down the columns and `axis=1` across the rows, the same as `sum` or `mean` ([ndim, shape and axes](<ndim, shape and axes.md>)).

---

## The First Index Where a Condition Is True

On a Boolean array, `True` counts as 1 and `False` as 0, so the maximum is `True`, and `argmax` returns the **first** position where the condition holds:

```python
walk = np.array([0, 2, 5, 11, 4, 12])
(walk >= 10).argmax()       # 3   the walk first reaches 10 at step 3
```

The book uses exactly this to find when a random walk first crosses ±10 ([The NumPy Module](<The NumPy Module.md>), random-walk branch).

> [!warning] "Never true" also returns 0
> `(walk >= 100).argmax()` is `0`, which looks like "true at step 0". Check first with `(walk >= 100).any()`, which is `False` here.

---

## Watch Out

> [!warning] NaN, empty arrays, and values vs indexes
> - **NaN:** `np.array([1.0, np.nan, 5.0]).argmax()` is `1`, the position of the NaN. Use `np.nanargmax` to skip NaNs; it gives `2`.
> - **Empty array:** `np.array([]).argmax()` raises `ValueError: attempt to get argmax of an empty sequence`.
> - **Index, not value:** the result is a position. To get the value, index with it or use `max`/`min`.

(All outputs checked in NumPy 2.5.)

---

## Where You'll Use It

- **Finance:** the day of the peak price; in a table of returns (one row per day, one column per stock), `returns.argmax(axis=1)` gives each day's best stock.
- **Machine learning:** a classifier outputs one score per class, and `scores.argmax(axis=1)` picks each sample's predicted class.

---

> [!tip] Key Takeaway
> `argmax`/`argmin` return **where** the extreme is, not what it is. With `axis` you get one index per row or column, and on a Boolean array `argmax` finds the first `True`.

---

## Related Documents
- **[The NumPy Module](<The NumPy Module.md>)**: the statistics-methods table and the random-walk example that uses Boolean `argmax`.
- **[ndim, shape and axes](<ndim, shape and axes.md>)**: what `axis=0` and `axis=1` mean.
- **[Universal Functions and out](<Universal Functions and out.md>)**: the other §4.3–4.4 element-wise tools.
- **[Python for Data Analysis (Main)](<Python for Data Analysis (Main).md>)**: what each chapter covers.
