# Random Generators and Seeds (`default_rng`)

_Python for Data Analysis (McKinney, 3rd ed.) › Chapter 4 › §4.2 Pseudorandom Number Generation_

`np.random.default_rng(seed=7)` creates a **generator**: a machine that produces a fixed, long sequence of "random-looking" numbers. The **seed picks where that sequence starts**, and every draw **moves the generator forward** along it.

> [!abstract] Mental model
> A seed is like a deck of cards shuffled in one particular, recorded way. Two decks shuffled with the same seed deal **the same cards in the same order**. Dealing more from one deck gives you **the next cards**, never the ones already dealt.

---

## The Two Rules

| Rule | What it means | Example |
|---|---|---|
| **Same seed → same sequence** | Two separate generators made with the same seed produce identical numbers, call for call | `default_rng(7)` and another `default_rng(7)`: their first draws match |
| **Each draw moves the generator on** | Drawing again from the same generator continues the sequence | the 2nd `rng.uniform(...)` differs from the 1st |

```python
rng = np.random.default_rng(seed=7)
a = rng.normal(loc=100, scale=15, size=5)   # rng's draws 1-5
b = rng.uniform(0, 1, size=5)               # rng's draws 6-10

rng2 = np.random.default_rng(seed=7)        # a NEW generator, back at the start
a2 = rng2.normal(loc=100, scale=15, size=5) # rng2's draws 1-5  -> a2 == a  ✓
b2 = rng.uniform(0, 1, size=5)              # rng's draws 11-15 -> b2 != b

rng2.uniform(0, 1, size=5)                  # rng2's draws 6-10 -> equals b ✓
```

(Checked in NumPy 2.5: `a == a2`, `b != b2`, and rng2's next uniform draw equals `b`.)

## From Raw Numbers to `integers`, `uniform` and `normal` (follow-up)

The generator works in **two layers**:

1. **The bit generator** (NumPy's default is PCG64) is the fixed recipe. It produces one long stream of **raw 64-bit whole numbers**, each equally likely to be anything from 0 to about 18.4 quintillion ($2^{64}-1$). The seed picks where in that stream you start. `rng.bit_generator.random_raw(3)` with seed 7 → `[11530976094092348043 16550673365885938325 14308875409591826786]`.
2. **The `Generator` methods** turn those raw numbers into whatever distribution you ask for, with fixed math:

| You call | What it does with the raw numbers |
|---|---|
| `rng.random()` | keeps the top 53 bits of one raw number and divides by $2^{53}$, giving a float in $[0, 1)$. With seed 7, `(raw >> 11) / 2**53` → `[0.6251 0.8972 0.7757 0.2252]`, exactly what `rng.random(4)` gives |
| `rng.uniform(a, b)` | $a + (b - a)\cdot u$, with $u$ from above. `uniform(10, 20)` = `10 + 10 * random()` (checked: identical) |
| `rng.integers(1, 7)` | maps a raw number onto the 6 values 1–6 so that each is **exactly** equally likely (a careful version of "remainder after dividing by 6, plus 1") |
| `rng.standard_normal()` | turns raw uniform numbers into a bell curve with mean 0 and spread 1 (NumPy uses the *ziggurat* method; a classic textbook method is Box–Muller: $z = \sqrt{-2\ln u_1}\,\cos(2\pi u_2)$) |
| `rng.normal(100, 15)` | **shift and stretch** a standard normal $z$: $x = 100 + 15z$ |

So changing `loc=100` to another centre **doesn't change the stream**; it changes only the last step. With seed 7, `normal(100, 15, 5)` = `[100.018 104.481 95.888 86.641 93.18]` and `standard_normal(5)` = `[0.001 0.299 -0.274 -0.891 -0.455]`, and $(x - 100)/15 = z$ exactly.

> [!note] Why the next draw depends on what you drew before
> Every method **uses up** raw numbers from the same stream (a normal value can take more than one), so after drawing `a`, the next call starts further along. That's why `b2` differed from `b` in the quiz.

> [!tip] Why seeds matter
> A seed makes "random" work **repeatable**: re-run a backtest or a simulation with the same seed and you get exactly the same random data, so any change in the result comes from your code, not luck. Leave the seed out (`default_rng()`) and every run is different.

> [!example] Dice: `integers` excludes the top value
> `rolls = rng.integers(1, 7, size=100_000)` gives 100,000 whole numbers from **1 to 6**: `low` is included and `high` is not, like `range(1, 7)`. Counting them with `np.unique(rolls, return_counts=True)` gave about 16,700 of each face, with a mean of 3.498 (a fair die averages 3.5). (Seed 0, NumPy 2.5.)

> [!warning] It's the generator, not the function
> `b2` differs from `b` because `rng` has **already been used**, not because of `uniform`. The same calls in the same order on a fresh generator with the same seed always repeat.

---

> [!tip] Key Takeaway
> Same seed = same sequence from the start; each draw from one generator continues where the last one stopped.

---

## Related Documents
- **[ndim, shape and axes](<ndim, shape and axes.md>)**: other Chapter 4 basics.
- **[Random Distributions - uniform vs normalvariate](<Random Distributions - uniform vs normalvariate.md>)**: what `uniform` and `normal` draw.
- **[Python for Data Analysis (Main)](<Python for Data Analysis (Main).md>)**: what each chapter covers.
