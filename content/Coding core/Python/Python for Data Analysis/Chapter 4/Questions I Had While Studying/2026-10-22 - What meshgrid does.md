# `np.meshgrid` — Turning Two Lists of Coordinates Into a Grid

_Question I had while studying · Python for Data Analysis (McKinney, 3rd ed.), §4.4 Array-Oriented Programming with Arrays · asked 2026-10-22_

What does `np.meshgrid(points, points)` actually produce, and how does it let one line, `np.sqrt(xs ** 2 + ys ** 2)`, compute a value for a whole grid? Follow-up: why are the outputs **filled** 2-D tables instead of just the two axes?

> [!info] Question Essence
> `np.meshgrid(x, y)` takes two 1-D lists of coordinates and returns two 2-D arrays of the same shape: `xs`, the **x-coordinate** of every point on the grid, and `ys`, the **y-coordinate** of every point. In `xs` the values change along each row (left to right); in `ys` they change down the columns (top to bottom). Because the two arrays line up cell by cell, any formula written with `xs` and `ys` is evaluated at **every (x, y) pair at once**, with no loops. In the book, `z = np.sqrt(xs**2 + ys**2)` is each grid point's distance from the origin (0, 0), which is about 7.07 at the corners and 0 in the middle. The tables are **filled** because NumPy pairs values by position: to get one answer per intersection, you need one x and one y **per intersection**, in the same cell. The two bare axes either can't be combined at all (shapes 3 and 2) or pair up only along a diagonal. Repeating them builds every pairing, like the row and column headers of a times table. Broadcasting (`x + y[:, None]`, or `meshgrid(..., sparse=True)`) gives the same table without storing the repeats.

---

## The Question

![Python for Data Analysis §4.4, meshgrid example](<2026-10-22 - What meshgrid does.png>)

```python
points = np.arange(-5, 5, 0.01) # 100 equally spaced points
xs, ys = np.meshgrid(points, points)
z = np.sqrt(xs ** 2 + ys ** 2)
```

---

## What `meshgrid` Does

Think of graph paper. You choose which x values the vertical lines sit at and which y values the horizontal lines sit at; every crossing is a point $(x, y)$. `meshgrid` writes down the coordinates of **all** the crossings, as two tables of the same shape:

```python
x = np.array([1, 2, 3])
y = np.array([10, 20])
X, Y = np.meshgrid(x, y)
```

```
X =                Y =
[[1 2 3]           [[10 10 10]
 [1 2 3]]           [20 20 20]]
```

| Array | What each cell holds | Pattern |
|---|---|---|
| `X` | the x-coordinate of that grid point | every **row** is a copy of `x`, so values change left to right |
| `Y` | the y-coordinate of that grid point | every **column** is a copy of `y`, so values change top to bottom |

Read the same cell in both: `X[1, 2]` = 3 and `Y[1, 2]` = 20, so cell (1, 2) is the point $(3, 20)$. Together the two arrays list all $3 \times 2 = 6$ points. The shape is `(len(y), len(x))`: rows follow y, columns follow x.

---

## Why the Arrays Are Filled (Follow-up)

Each **cell** of the 2 × 3 tables is one **intersection**, and the two tables split that point into its two coordinates:

| | column 0 | column 1 | column 2 |
|---|---|---|---|
| **row 0** | (1, 10) | (2, 10) | (3, 10) |
| **row 1** | (1, 20) | (2, 20) | (3, 20) |

`X` is the first number of every cell in this table, and `Y` is the second. So the repeats aren't padding: row 0 of `Y` is `[10, 10, 10]` because all three points in that row sit at height 10.

**Why not just use the two axes?** NumPy's arithmetic pairs elements **by position**: element 0 with element 0, element 1 with element 1. With the bare axes:

```python
x = np.array([1, 2, 3])
y = np.array([10, 20])
x + y        # ValueError: operands could not be broadcast together with shapes (3,) (2,)

y3 = np.array([10, 20, 30])
x + y3       # [11 22 33]: only (1,10), (2,20), (3,30), the diagonal; the other 6 points are missing
```

To get one answer per intersection, you need one x and one y **for every intersection, in the same position**. `meshgrid` builds exactly that by repeating the axes:

```python
X, Y = np.meshgrid(x, y)
X + Y        # [[11 12 13]
             #  [21 22 23]]   every x + y combination
X * Y        # [[10 20 30]
             #  [20 40 60]]   a little times table
```

> [!example] It's a times table
> In a multiplication table, the row headers and column headers are short lists, but every cell needs **its own** pair of numbers to multiply. `meshgrid` copies the column headers down every row (`X`) and the row headers across every column (`Y`), so a cell-by-cell `X * Y` fills in the whole table.

> [!tip] You're right that the copies are wasteful: broadcasting skips them
> NumPy can stretch the axes on the fly instead of storing the repeats. Make one axis a row and the other a column, and it combines them into the full grid:
> ```python
> x + y[:, None]                       # [[11 12 13] [21 22 23]], with no 2×3 copies stored
> xs, ys = np.meshgrid(x, y, sparse=True)   # shapes (1, 3) and (2, 1), same results
> ```
> That's **broadcasting** (Appendix A of the book). `meshgrid`'s full tables are simpler to read and are what plotting functions such as `plt.contour` expect, which is why the book uses them.

---

## Why the Book Wants a Grid

A formula with two inputs, like $f(x, y) = \sqrt{x^2 + y^2}$, has a value at every point of the plane. To evaluate it on the whole grid, NumPy needs `x` and `y` arrays **of the same shape**, so that element-wise operations pair each x with its y. That's exactly what `xs` and `ys` are:

```python
p = np.array([-1, 0, 1])
A, B = np.meshgrid(p, p)
print(np.round(np.sqrt(A**2 + B**2), 3))
```

```
[[1.414 1.    1.414]
 [1.    0.    1.   ]
 [1.414 1.    1.414]]
```

Each value is the distance from the centre: 0 at $(0, 0)$, 1 one step away, $\sqrt{2} \approx 1.414$ at the corners. The book does the same on a much finer grid from −5 to 5, which is why its `z` starts at $\sqrt{5^2 + 5^2} = \sqrt{50} \approx 7.0711$ in the corner $(-5, -5)$ and shrinks toward 0 in the middle. Plotted with `plt.imshow(z)`, that becomes the circular gradient picture in Figure 4-3.

> [!example] The same thing with loops
> `meshgrid` plus one vectorized line replaces this double loop:
> ```python
> z = np.empty((len(points), len(points)))
> for i, y in enumerate(points):        # rows follow y
>     for j, x in enumerate(points):    # columns follow x
>         z[i, j] = (x ** 2 + y ** 2) ** 0.5
> ```
> On a 1,000 × 1,000 grid that's a million Python-level steps; the NumPy version runs them in C.

---

## What It's For (Follow-up)

The book's goal is a **picture** of $z = \sqrt{x^2 + y^2}$ over the square from −5 to 5 (Figure 4-3). A picture is a grid of pixels, and each pixel needs **its own value**. So the steps are:

1. **`meshgrid`** gives the $(x, y)$ coordinates of every pixel (1,000 × 1,000 of them).
2. **`z = np.sqrt(xs**2 + ys**2)`** computes the value at every pixel in one line.
3. **`plt.imshow(z)`** paints each value as a shade of grey, which gives the circles (points the same distance from the centre get the same shade).

The same pattern shows up wherever you need a function of **two** inputs everywhere on a grid:
- **ML:** the loss as a function of two weights, to see the valley that gradient descent walks down.
- **Quant:** an option's price over a grid of strike prices × days to expiry.
- **Games:** a terrain height map, with a height for every (x, y) tile.

> [!note] `np.mgrid`: the same grid with slice syntax
> `np.mgrid` builds the same kind of grid without listing the points first. You write the ranges as slices, `start:stop:step`:
> ```python
> r, c = np.mgrid[0:2, 0:3]
> # r = [[0 0 0]      c = [[0 1 2]
> #      [1 1 1]]          [0 1 2]]
> ys, xs = np.mgrid[-5:5:0.01, -5:5:0.01]   # identical to the book's xs, ys
> ```
> Two differences from `meshgrid`: its **first** output is the row (y-like) coordinate, so it comes out as `ys, xs`; and a step written as a complex number means "how many points", e.g. `np.mgrid[-1:1:3j]` gives 3 points: −1, 0, 1. (Checked: the arrays match `meshgrid`'s.) It isn't used in this book; `meshgrid` is the more common, more readable choice.

---

## Reading the Book's Output

- **`ys`:** each row is constant (−5, then −4.99, then −4.98, …): row $i$ is the horizontal line at $y$ = `points[i]`. `xs` (not printed) is the same table turned sideways: each column is constant.
- **`z`:** symmetric left–right and top–bottom, because $x^2$ and $y^2$ don't care about sign.

> [!warning] The book's comment is off: it's 1,000 points, not 100
> `np.arange(-5, 5, 0.01)` steps by 0.01 from −5 up to (not including) 5, which is **1,000** values (−5.00, −4.99, …, 4.99). So `xs`, `ys` and `z` are each **1,000 × 1,000**: a million grid points. (Checked in NumPy 2.5: `len(points)` is 1000.)

---

> [!tip] Key Takeaway
> `meshgrid` turns "these x values" and "these y values" into two same-shaped tables holding the x and the y of **every** grid point, so a two-variable formula becomes one vectorized line over the whole grid.

---

## Related Documents
- **[Python for Data Analysis (Main)](<Python for Data Analysis (Main).md>)**: what each chapter of the book covers.
- **[The NumPy Module](<The NumPy Module.md>)**: your NumPy reference note (arrays, vectorized operations).
