# Random Distributions — `uniform()` vs `normalvariate()`

_Python › Modules and Libraries · how the shape of randomness differs between the two_

Both functions return a random **float**, but they draw it from differently shaped distributions. `random.uniform(a, b)` makes every value between `a` and `b` equally likely. `random.normalvariate(mu, sigma)` makes values near `mu` common and values far from it rare, the familiar **bell curve**. (Both are functions in the `random` module, not attributes you read: you call them.)

> [!abstract] Mental model
> `uniform` is a **flat table**: drop a ball anywhere between the two edges, every spot equally likely, never past an edge.
> `normalvariate` is a **hill**: most balls land near the top (`mu`), fewer and fewer down the slopes, and there are **no edges**, so a very rare ball can roll far out.

---

## The Two Functions

| | `random.uniform(a, b)` | `random.normalvariate(mu, sigma)` |
|---|---|---|
| Shape | Flat: every value in the range equally likely | Bell curve, centred on `mu` |
| Arguments | The two **ends** of the range | The **centre** (`mu`, the mean) and the **spread** (`sigma`, the standard deviation) |
| Possible values | Only between `a` and `b` | Any real number; far-out values are just very rare |
| Defaults | None: you must give `a` and `b` | `mu=0, sigma=1` (Python 3.11+), so `random.normalvariate()` works |
| Typical use | "Pick any value in this range fairly" | "Model something that clusters around an average": heights, measurement noise, daily returns |

---

## Seeing the Difference

10,000 draws from each, with the same centre (170), grouped into 10-wide bins (one `#` = 100 draws):

```python
import random
random.seed(42)
flat = [random.uniform(140, 200) for _ in range(10_000)]
bell = [random.normalvariate(170, 10) for _ in range(10_000)]
```

```
uniform(140, 200)                          normalvariate(170, 10)
140-149: ################  1684             130-139:                                    14
150-159: ################  1657             140-149: ##                                225
160-169: ################  1649             150-159: #############                    1374
170-179: ################  1673             160-169: #################################  3394
180-189: #################  1713            170-179: #################################  3396
190-199: ################  1624             180-189: #############                    1357
                                           190-199: ##                                229
                                           200-209:                                    11
```

- `uniform`: every bin gets about the same count, and nothing falls below 140 or above 200.
- `normalvariate`: two thirds land within one `sigma` of the centre (160–180: **67.9%**), and 95% within two (150–190: **95.2%**). A few land beyond 200 or below 140, since there's no hard limit.

> [!tip] The 68–95–99.7 rule
> For a normal distribution, about **68%** of values fall within `mu ± sigma`, **95%** within `mu ± 2·sigma`, and **99.7%** within `mu ± 3·sigma`. So `sigma` tells you how wide the hill is.

> [!warning] `sigma` is not a range
> `normalvariate(170, 10)` doesn't mean "160 to 180". It means "centred on 170, typically about 10 away". Unlike `uniform(a, b)`, it has no guaranteed minimum or maximum. If you need hard limits, clamp the result: `min(max(x, lo), hi)`.

---

## Which to Use

- **`uniform`:** when every value in a range really is equally likely, or you just need *some* value in a range. Examples: a random spawn position on a map, a random delay between 1 and 3 seconds.
- **`normalvariate`:** when values cluster around a typical value. Examples: simulated heights, sensor noise, a stock's daily return (`random.normalvariate(0.0005, 0.02)`: usually small, occasionally large, up or down).

> [!note] `gauss()` vs `normalvariate()`
> As your [Random Modules](<Random Modules.md>) note says, both draw from the same normal distribution. `gauss()` is slightly faster but not thread-safe; `normalvariate()` is safe to call from several threads. For everyday scripts, either is fine.

> [!info] For quant work
> Real daily returns have **fatter tails** than a normal distribution: big crashes happen more often than the bell curve predicts. A normal model is a good first simulation, but don't trust it for extreme moves.

---

> [!tip] Key Takeaway
> `uniform(a, b)` spreads values **evenly between two hard limits**; `normalvariate(mu, sigma)` piles them up **around a centre**, with a spread of `sigma` and no hard limits. Choose by the shape the real-world quantity has.

---

## Related Documents
- **[Random Modules](<Random Modules.md>)**: Branch 2 (random floats) and Branch 5 (statistical distributions).
- **[The NumPy Module](<The NumPy Module.md>)**: `np.random.default_rng().uniform(...)` and `.normal(...)` generate whole arrays at once.

### Sources
- Python docs, `random` (real-valued distributions): https://docs.python.org/3/library/random.html#real-valued-distributions
- Histogram and percentages above: run in Python 3.14.6 with `random.seed(42)` (2026-10-21).
