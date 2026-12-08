# Machine Learning & Artificial Intelligence Projects

## About this repository

This repository documents my practical learning journey in Artificial Intelligence (AI) and Machine Learning (ML) using Python.

The objective is to develop a strong understanding of fundamental AI and ML concepts by building projects from scratch, gradually increasing their complexity and understanding how each algorithm works.

## Project 01 — AI Maze Solver

**Status:** In progress

### Objective

Develop a Python program capable of navigating a maze, avoiding obstacles and finding a destination using classical AI search algorithms.

The project also includes graphical visualisation of solution paths and comparison of search algorithm performance.

### Search algorithms

| Algorithm | Status | Search strategy |
|---|---|---|
| Depth-First Search (DFS) | Implemented | Last In, First Out (LIFO) |
| Breadth-First Search (BFS) | Implemented | First In, First Out (FIFO) |
| A* Search | Planned | Heuristic-based search |

### Concepts covered

**Python fundamentals**

- Lists, tuples and dictionaries
- Nested loops
- Functions and return values
- Boolean logic
- Exception handling
- Input validation
- List operations and membership checking
- Dictionary manipulation
- Coordinate systems
- External Python libraries
- Image generation using Pillow

**Artificial Intelligence**

- State representation
- Goal detection
- Search algorithms
- Frontier management
- Explored states
- Stack and queue operations
- LIFO and FIFO principles
- Pathfinding
- Solution path tracking
- Uninformed search
- Algorithm performance comparison
- Heuristics (planned)

### Project progress

- [x] Maze representation
- [x] Maze preparation
- [x] Maze validation
- [x] Movement generation
- [x] Boundary checking
- [x] Wall detection
- [x] Filtering valid movements
- [x] Goal detection
- [x] Frontier and explored lists
- [x] Duplicate exploration prevention
- [x] Depth-First Search (DFS)
- [x] Breadth-First Search (BFS)
- [x] Solution path tracking
- [x] Graphical visualisation using Pillow
- [x] Separate solution images for each algorithm
- [x] Solution length calculation
- [x] Explored positions calculation
- [x] Basic algorithm performance comparison
- [ ] Manhattan distance heuristic
- [ ] A* Search
- [ ] Maze loading from text files
- [ ] Execution time measurement
- [ ] Comprehensive algorithm performance comparison
- [ ] Final code optimisation
- [ ] Project documentation

### Current implementation

The program currently implements two classical AI search algorithms: Depth-First Search (DFS) and Breadth-First Search (BFS).

Both algorithms explore valid positions, avoid repeated exploration, track the route taken and determine whether the destination is reachable.

#### Depth-First Search (DFS)

DFS uses a list as a stack, following the Last In, First Out (LIFO) principle.

The algorithm explores one branch as deeply as possible before exploring alternative routes.

Although DFS can find a valid solution in a finite maze, it does not guarantee the shortest path.

#### Breadth-First Search (BFS)

BFS uses a list as a queue, following the First In, First Out (FIFO) principle.

The algorithm explores nearby positions before moving further away from the starting position.

BFS guarantees the shortest solution path when all movements have the same cost.

### Algorithm comparison

| Feature | DFS | BFS |
|---|---|---|
| Search type | Uninformed | Uninformed |
| Data structure | Stack | Queue |
| Processing order | LIFO | FIFO |
| Python method | `pop()` | `pop(0)` |
| Finds a valid solution | Yes | Yes |
| Guarantees shortest path with equal movement costs | No | Yes |
| Tracks solution path | Yes | Yes |
| Graphical visualisation | Yes | Yes |

### Graphical visualisation

The project uses the Pillow library to generate graphical representations of the maze and highlight the solution path found by each algorithm.

Each maze cell is represented by a coloured square.

| Colour | Meaning |
|---|---|
| Black | Wall |
| White | Available space |
| Green | Starting position |
| Red | Destination |
| Blue | Solution path |

The program generates two separate image files:

- `dfs_solution.png`
- `bfs_solution.png`

These images allow visual comparison of the routes selected by each algorithm.

### Performance metrics

The program currently collects the following metrics:

- Whether the destination was found.
- Number of movements required to reach the destination.
- Number of positions explored.

#### Example comparison

Using a maze containing multiple routes of different lengths:

| Metric | DFS | BFS |
|---|---:|---:|
| Solution found | Yes | Yes |
| Solution length | 8 | 4 |

In this example, BFS finds a solution that requires 50% fewer movements than DFS.

Results depend on the maze configuration and the order in which movements are explored.

### Testing

The project includes several test mazes designed to evaluate different scenarios:

- Simple maze with a reachable destination.
- Maze with an unreachable destination.
- Maze with multiple possible routes.
- Larger maze with more complex routes.
- Maze designed to compare DFS and BFS solution lengths.

### Requirements

- Python 3
- Pillow

Install the required Python library:

`python -m pip install pillow`

### How to run

Navigate to the Maze directory and execute:

`python main.py`

The program will:

1. Display the maze in the terminal.
2. Validate the starting and ending positions.
3. Execute Depth-First Search.
4. Display the DFS search results.
5. Generate the DFS solution image if a solution is found.
6. Execute Breadth-First Search.
7. Display the BFS search results.
8. Generate the BFS solution image if a solution is found.

### Technologies

- Python 3
- Pillow (PIL)
- Visual Studio Code
- Git
- GitHub

### Next development steps

- Understand heuristic functions.
- Implement Manhattan distance.
- Understand actual and estimated search costs.
- Implement A* Search.
- Compare DFS, BFS and A*.
- Load mazes dynamically from text files.
- Measure algorithm execution times.
- Improve code organisation and efficiency.

## Future projects

Additional AI and Machine Learning projects will be added as my knowledge develops.

## Learning approach

- Build algorithms from scratch.
- Understand the logic before implementing the code.
- Break complex problems into smaller tasks.
- Test individual functions independently.
- Gradually introduce more advanced concepts.
- Compare different approaches to solving the same problem.
- Visualise results to improve understanding.
- Document progress and learning outcomes.