# Tree Nursery

A Python console application for managing a nursery of saplings. Saplings are loaded from a file, browsed interactively, and analysed — counting fruit trees and calculating what percentage of selected decorative trees are conifers.

---

## Features

- Loads and saves sapling data from/to a structured `.txt` file
- Supports two sapling types: **Fruit** and **Decorative** (with conifer flag)
- Interactive menu for adding saplings, selecting subsets, and running statistics
- Polymorphic class hierarchy using Python's `abc` module
- Custom exception hierarchy for robust error handling
- Unit tests via the standard `unittest` framework

---

## Project Structure

```
.
├── main.py           # Entry point – runs tests or launches the menu
├── menu.py           # Interactive console menu
├── nursery.py        # Nursery logic – selection, counting, persistence
├── sapling.py        # Sapling class hierarchy (base + Fruit + Decorative)
├── filemanager.py    # File I/O
├── exceptions.py     # Custom exception hierarchy
├── test_sapling.py   # Unit tests for Sapling classes
└── saplings.txt      # Data file
```

---

## Classes

### `Sapling` (abstract base)
Defined with `ABC`; enforces `get_type()` on all subclasses.

| Method | Description |
|---|---|
| `get_name()` | Returns the sapling's name |
| `get_type()` | Returns `"Fruit"` or `"Decorative"` |

### `FruitSapling(Sapling)`
Represents a fruit-bearing tree. `get_type()` returns `"Fruit"`.

### `DecorativeSapling(Sapling)`
Represents a decorative tree with a conifer flag set at construction.

| Method | Description |
|---|---|
| `get_type()` | Returns `"Decorative"` |
| `is_conifer()` | Returns `True` if the tree is coniferous |

### `Nursery`
Manages the full and selected sapling collections.

| Method | Description |
|---|---|
| `load_saplings(file_manager)` | Reads saplings from file |
| `save_saplings(file_manager)` | Writes current saplings to file |
| `input_new_sapling()` | Prompts the user to add a sapling |
| `start_selection()` | Lets the user select a subset of saplings |
| `count_fruit_saplings()` | Counts fruit saplings in the selection |
| `count_decorative_conifers()` | Returns % of selected decorative trees that are conifers |

### `FileManager`
Handles all file I/O, decoupled from business logic.

| Method | Description |
|---|---|
| `read_saplings()` | Parses the data file and returns a list of sapling objects |
| `write_saplings(saplings)` | Serialises sapling objects back to file |

### `Menu`
Wraps `Nursery` and `FileManager` and drives the interactive console loop.

---

## Exception Hierarchy

```
Exception
└── SaplingException
    ├── NotNumberException   – non-numeric menu input
    ├── OverflowException    – out-of-range menu input
    └── FileError            – file not found or I/O failure
```

---

## Data File Format (`saplings.txt`)

Each line holds space-separated fields:

```
<Name> <Type> [isConifer]
```

| Field | Values |
|---|---|
| `Name` | Any single-word string |
| `Type` | `Fruit` or `Decorative` |
| `isConifer` | `true` or `false` — only required for `Decorative` saplings |

Example:
```
Oak Fruit
Pine Decorative true
Maple Decorative false
```

---

## Running

```bash
python main.py
```

By default `main.py` runs the test suite (`DEBUG = True`). To launch the interactive menu instead, set `DEBUG = False` in `main.py`:

```python
DEBUG = False   # switch to menu mode
```

You can also run the tests directly:

```bash
python -m unittest test_sapling.py
```

### Menu options

```
1. Add new sapling
2. Select saplings
3. Count fruit saplings
4. Calculate decorative conifers percentage
5. Exit
```

---

## Tests

`test_sapling.py` uses `unittest` and covers:

- Creating `DecorativeSapling` and `FruitSapling` and verifying their properties
- Conifer status for both coniferous and non-coniferous decorative saplings
- Polymorphic `get_type()` dispatch through a base `Sapling` reference
- Empty name raises `SaplingException` (for both subclasses)
- Non-boolean `is_conifer` argument raises `SaplingException`

---

## Requirements

- Python 3.7 or later
- No third-party dependencies
- `saplings.txt` present in the working directory at runtime
