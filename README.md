# A-Maze-ing

*This project has been created as part of the 42 curriculum by maboulai, alerradi.*

---

## Description

A-Maze-ing is a Python maze generator that creates mazes from a configuration file and outputs them in a hexadecimal wall-encoding format. The program supports perfect maze generation (a single unique path between entry and exit), visual ASCII rendering in the terminal, shortest-path solving via BFS, and an embedded "42" pattern drawn with fully closed cells.

Key features:
- Multiple generation algorithms: **DFS (Recursive Backtracker)** and **Prim's Algorithm**
- **BFS** for shortest-path solving
- Terminal ASCII visual rendering with colour customization
- Maze generation animation
- Reproducible generation via seed
- Reusable `MazeGenerator` module packaged for `pip` installation

---

## Instructions

### Requirements

- Python 3.10 or later
- Dependencies listed in `requirements.txt`

### Installation

```bash
make install
```

### Run

```bash
make run
# or directly:
python3 a_maze_ing.py config.txt
```

### Debug

```bash
make debug
```

### Lint

```bash
make lint
```

### Clean

```bash
make clean
```

---

## Configuration File

The configuration file uses `KEY=VALUE` pairs (one per line). Lines starting with `#` are comments and are ignored.

| Key           | Description                          | Example             |
|---------------|--------------------------------------|---------------------|
| `WIDTH`       | Maze width in cells                  | `WIDTH=20`          |
| `HEIGHT`      | Maze height in cells                 | `HEIGHT=15`         |
| `ENTRY`       | Entry cell coordinates `(x,y)`       | `ENTRY=0,0`         |
| `EXIT`        | Exit cell coordinates `(x,y)`        | `EXIT=19,14`        |
| `OUTPUT_FILE` | Path to the output file              | `OUTPUT_FILE=maze.txt` |
| `PERFECT`     | Generate a perfect maze (`True`/`False`) | `PERFECT=True`  |
| `SEED`        | Random seed for reproducibility      | `SEED=42`           |
| `ALGORITHM`   | Generation algorithm (`dfs` or `prim`) | `ALGORITHM=dfs`   |

A default `config.txt` is provided at the root of the repository.

---

## Maze Generation Algorithm

Two algorithms are supported:

### DFS — Recursive Backtracker (default)
Starts from a random cell and carves passages by recursively visiting unvisited neighbours, backtracking when stuck. It produces long, winding corridors with few dead-ends. We chose it as the default because it is intuitive, easy to implement, and guarantees a perfect maze efficiently.

### Prim's Algorithm
Grows the maze from a starting cell by randomly selecting and carving walls from a frontier list. It tends to produce mazes with shorter, more branching corridors and a different visual texture compared to DFS.

### BFS — Shortest Path
Once the maze is generated, BFS is used to find the shortest valid path from entry to exit, which can be shown or hidden during visual display.

---

## Reusable Module

The maze generation logic is packaged as a standalone `MazeGenerator` class inside a pip-installable package located at the root of the repository (e.g., `mazegen-1.0.0-py3-none-any.whl`).

### Installation

```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

### Basic Usage

```python
from mazegen import MazeGenerator

# Instantiate with custom parameters
gen = MazeGenerator(width=20, height=15, seed=42, algorithm="dfs", perfect=True)

# Generate the maze
gen.generate()

# Access the maze grid (2D list of cells with wall bitmasks)
grid = gen.grid  # grid[row][col] -> int (4-bit wall encoding)

# Access the solution path
path = gen.solve(entry=(0, 0), exit=(19, 14))
# Returns a list of directions, e.g. ['S', 'S', 'E', 'E', ...]
```

### Building the Package from Source

```bash
python -m pip install build
python -m build
# Outputs .whl and .tar.gz in dist/
```

The reusable module exposes:
- `MazeGenerator(width, height, seed, algorithm, perfect)` — constructor
- `.generate()` — runs the generation
- `.grid` — the raw maze structure
- `.solve(entry, exit)` — returns the shortest path as a list of `N/E/S/W` moves

---

## Bonuses

- **Multiple algorithms**: both DFS and Prim's are selectable via the config file
- **Generation animation**: watch the maze being carved step by step in the terminal
- **Colour customization**: change wall colours interactively during display

---

## Resources

- [Maze generation algorithms — Wikipedia](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Think Labyrinth: Maze algorithms](http://www.astrolog.org/labyrnth/algrithm.htm)
- [Recursive Backtracker explained — Jamis Buck](https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracking)
- [Graph theory and spanning trees — Khan Academy](https://www.khanacademy.org/computing/computer-science/algorithms)
- [Python `typing` module docs](https://docs.python.org/3/library/typing.html)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### AI Usage

We used AI (Claude) to assist with:
- Understanding the structure and architecture of the project before starting
- Understanding how DFS and Prim's maze generation algorithms work conceptually
- Clarifying graph theory concepts (spanning trees, BFS)

All AI-generated content was reviewed, tested, and understood by the team before being integrated. No code was copy-pasted without full comprehension.

---

## Team & Project Management

### Roles

| Member     | Responsibilities                                      |
|------------|-------------------------------------------------------|
| `maboulai` | Configuration file parsing, DFS maze generation, parts of the display, README |
| `alerradi` | Prim's algorithm, BFS path solving, ASCII rendering, animation, colour support |

### Planning

**Initial plan:**
- Week 1: Project setup, config parsing, DFS generation
- Week 2: Output file format, BFS solver
- Week 3: ASCII display, colour, animation
- Week 4: Packaging, README, testing, polish

**How it evolved:**
The core generation and parsing went smoothly in the first week. The "42" pattern embedding required more thought than expected and took extra time. Animation and packaging were added at the end once the core was stable.

### What Worked Well
- Clear separation of responsibilities made parallel work easy
- Implementing DFS first gave a solid foundation before adding Prim's
- Using a seed early made debugging reproducible

### What Could Be Improved
- We underestimated the time needed for the "42" pattern embedding
- More unit tests from the start would have caught wall-coherence bugs earlier
- Better interface between the generator module and the display layer

### Tools Used
- `git` for version control and collaboration
- `pytest` for unit testing
- `mypy` + `flake8` for static analysis and linting
- `build` for Python packaging
- AI (Claude) for conceptual understanding and project structure guidance
