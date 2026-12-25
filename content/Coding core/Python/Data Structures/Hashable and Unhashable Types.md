# Hashable and Unhashable Types

_Python › Data Structures · why some values can go in a set or be a dict key, and others can't_

A value is **hashable** if Python can compute a fixed number for it (its *hash*) that never changes. Sets and dict keys are built on that number, so only hashable values can go inside a set or be a dict key. Lists can change, so they are **unhashable**. And a set itself is unhashable too: it's the **items inside** a set that must be hashable.

> [!abstract] Mental model
> A set is a wall of numbered lockers. `hash(item)` tells Python which locker to use, so finding an item is one jump, not a search. That only works if an item's locker number can never change. An item that changes while it sits in a locker is stranded in the wrong one, which is why mutable values like lists aren't allowed in.

---

## What "Hashable" Means

`hash(x)` turns a value into an integer, its "fingerprint". A hashable value follows two rules:

| Rule | Why it matters |
|---|---|
| Equal values give equal hashes | `"NVDA"` and `"NV" + "DA"` must land in the same locker, or the set couldn't tell they're the same |
| The hash never changes while the object exists | The set filed the item under that number; if it changed, the item would be lost |

```python
print(hash("NVDA") == hash("NV" + "DA"))   # True: equal values, equal hashes
print(hash((1, 2)) == hash((1, 2)))        # True
hash([1, 2])                               # TypeError: unhashable type: 'list'
```

---

## How a Set Uses the Hash

When you write `"NVDA" in tickers`:

1. Python computes `hash("NVDA")`.
2. It jumps straight to the locker for that number.
3. It checks whether the item there is equal (`==`) to `"NVDA"`.

A list has no lockers, so `in` has to compare items one by one. Measured on 1,000,000 numbers (Python 3.14, 2026-10-16):

| Lookup | Time per check |
|---|---|
| `999_999 in big_list` | about 3.4 ms (scans the whole list) |
| `999_999 in big_set` | about 0.0001 ms (one jump) |

Dicts work the same way: the **keys** sit in hashed lockers, which is why `d["AAPL"]` is fast and why keys must be hashable. Values can be anything.

---

## Why a List Can't Be Hashable

A list's hash would have to come from its contents, but the contents can change. Python forbids it for that reason, and the class below shows what would go wrong. `Box` cheats: it's mutable but defines a hash from its contents, like a "hashable list" would.

> [!example] A mutable item breaks the set
> ```python
> class Box:
>     def __init__(self, v): self.v = v
>     def __eq__(self, other): return self.v == other.v
>     def __hash__(self): return hash(self.v)   # hash depends on contents that can change
>
> b = Box(1)
> s = {b}           # filed in the locker for hash(1)
> b.v = 2           # change it while it's inside the set
>
> print(b in s)        # False: Python looks in locker hash(2), but b sits in locker hash(1)
> print(Box(1) in s)   # False: right locker, but the item there now equals 2, not 1
> s.add(Box(2))
> print(len(s))        # 2: two "equal" items, so the set is no longer a set
> ```
> The item is stranded: no lookup can find it, and duplicates slip in. Real lists have no `__hash__` at all, so this can't happen to them.

---

## What Is and Isn't Hashable

| Hashable ✓ (can be a set item or dict key) | Unhashable ✗ |
|---|---|
| `int`, `float`, `bool`, `str`, `None` | `list` |
| `tuple`, if everything inside is hashable: `(3, 4)` | `tuple` with a list inside: `(1, [2])` |
| `frozenset({1, 2})` (an unchangeable set) | `set`, `dict` |
| Objects of your own classes (hashed by identity, by default) | Your class, if you define `__eq__` without `__hash__` |

> [!warning] A set is not hashable
> A set can change (`add`, `remove`), so you can't put a set inside a set or use it as a dict key: `{{1, 2}}` raises `TypeError: cannot use 'set' as a set element`. Use `frozenset` when you need that: `{frozenset({1, 2}): "pair"}` works, and `frozenset({2, 1})` finds it.

> [!tip] Need a list as a key? Turn it into a tuple
> Coordinates, pairs and other fixed groups make good dict keys as tuples: `prices[("AAPL", "2026-10-16")] = 190`, or `grid[(3, 4)] = "x"`.

---

## What It Changes, and What It Doesn't

- **It decides where a value can go:** set items and dict keys only. That's the whole rule.
- **It doesn't change the variable or the list itself:** a list still works everywhere else, in other lists, as a dict *value*, or as a function argument.
- **It's tied to mutability:** Python makes the unchangeable built-ins hashable and the changeable ones unhashable, because a hash must never change. A tuple is only as hashable as what's inside it, the same "slots are fixed, contents may not be" idea as in [Tuples](<Tuples.md>).

---

> [!tip] Key Takeaway
> Hashable means "has a fingerprint that never changes". Sets and dict keys file items by that fingerprint for instant lookup, so only unchangeable values (numbers, strings, tuples of those, frozensets) are allowed. Lists, dicts and sets can change, so they're unhashable.

---

## Related Documents
- **[Sets](<Sets.md>)**: what a set is; Branch 5 covers what can go in one.
- **[Dictionary Methods](<Dictionary Methods.md>)**: dict keys follow the same rule; values don't.
- **[Tuples](<Tuples.md>)**: why a tuple is hashable only if everything in it is.
- **[List Methods](<List Methods.md>)**: the methods that change a list, which is exactly why it can't be hashed.

### Sources
- Python glossary, "hashable": https://docs.python.org/3/glossary.html#term-hashable
- Python data model, `object.__hash__`: https://docs.python.org/3/reference/datamodel.html#object.__hash__
- All examples run and checked in Python 3.14.6 (2026-10-16).
