# Python Reference

_A growing, example-driven reference on Python — every method and function has a runnable, verified example (tested against `E:\Python`). Built alongside Automate the Boring Stuff (3e) and Python for Data Analysis._

> This is the **index**. Notes are grouped into folders by theme. Each note runs directly in the Obsidian Execute Code plugin.

---

## Core Language

- **[Star Parameters - args and kwargs](<Star Parameters - args and kwargs.md>)** — what `*` and `**` do in function parameters and calls.
- **[Classes and OOP](<Classes and OOP.md>)** — classes, instances, `__init__`/`self`, inheritance, composition, `__str__`.
- **[Any and All](<Any and All.md>)** — the `any()` / `all()` built-ins for testing a condition across a collection.
- **[Lambda Functions](<Lambda Functions.md>)** — one-line anonymous functions for inline use with `key=`/`map`/`filter`.
- **[Generators and Yield](<Generators and Yield.md>)** — `yield` for lazy, memory-light streams of values.

---

## Data Structures

- **[List Methods](<List Methods.md>)** — all 11 `list` methods (`append`, `extend`, `pop`, `sort`, …).
- **[Dictionary Methods](<Dictionary Methods.md>)** — all 11 `dict` methods (`get`, `setdefault`, `update`, `pop`, …).
- **[The Enumerate Function](<The Enumerate Function.md>)** — pairing items with their index in a loop; what's iterable.
- **[Tuples](<Tuples.md>)** — the immutable sequence: packing/unpacking, when to use vs. a list.
- **[Sorting](<Sorting.md>)** — the `sorted()` function and `.sort()` method: `key`, `reverse`, stability.
- **[The Zip Function](<The Zip Function.md>)** — pairing several iterables together to loop over them at once.
- **[Sets](<Sets.md>)** — unordered collection of unique items: dedup, membership, and set math.
- **[Map and Filter](<Map and Filter.md>)** — the `map()` / `filter()` built-ins for transforming and filtering iterables.

---

## Strings and Text

- **[String Formatting and Methods](<String Formatting and Methods.md>)** — f-strings, `%s`, `.format()`, and the `str` methods.
- **[The format Function](<The format Function.md>)** — the `format()` built-in and the `__format__` protocol behind f-strings.
- **[Escape Sequences](<Escape Sequences.md>)** — `\n`, `\t`, quotes, raw strings, Unicode escapes.
- **[The ord and chr Functions](<The ord and chr Functions.md>)** — characters ↔ Unicode code points.
- **[The Regex Module](<The Regex Module.md>)** — `re`: search methods, groups, `\d`/`\w`/`\s`, lookaround, flags.

---

## Files and Paths

- **[Pathlib - Building and Inspecting Paths](<Pathlib - Building and Inspecting Paths.md>)** — constructing paths and reading their parts.
- **[Pathlib - File System Operations](<Pathlib - File System Operations.md>)** — reading, writing, listing, creating, deleting files.
- **[File Open Modes](<File Open Modes.md>)** — `open()` modes: `r`/`w`/`a`/`x`/`b`/`+` and `'w'` vs `'a'`.

---

## Debugging

- **[The Assert Statement](<The Assert Statement.md>)** — sanity-check tripwires for catching bugs early.
- **[The Logging Module](<The Logging Module.md>)** — recording timestamped messages about what your program does.
- **[Exceptions - try except finally](<Exceptions - try except finally.md>)** — catching errors with `try`/`except`, and guaranteed cleanup with `finally`.

---

## Modules and Libraries

- **[Random Modules](<Random Modules.md>)** — the `random` module: floats, ints, sequences, distributions.
- **[The Datetime Module](<The Datetime Module.md>)** — dates, times, durations, and text ↔ date conversion.
- **[The Itertools Module](<The Itertools Module.md>)** — lazy iterator tools: chain, islice, groupby, combinations, product.
- **[The Collections Module](<The Collections Module.md>)** — `Counter`, `defaultdict`, `namedtuple`, `deque`, `OrderedDict`.
- **[The Pyperclip Module](<The Pyperclip Module.md>)** — reading and writing the system clipboard.
- **[The Yfinance Library](<The Yfinance Library.md>)** — downloading Yahoo Finance market data into pandas.
- **[The NumPy Module](<The NumPy Module.md>)** — ndarrays, vectorized math, Boolean/fancy indexing, `default_rng`, ufuncs, `where`, axis statistics, linear algebra — with exercises.

---

## Related folders

- **Conda** — environment and package management (`Conda Environment Basics`, `Conda vs Pip`).
