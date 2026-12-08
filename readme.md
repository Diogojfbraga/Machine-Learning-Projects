# Machine Learning & Artificial Intelligence Projects

## About this repository

This repository documents my practical learning journey in Artificial Intelligence (AI) and Machine Learning (ML) using Python.

The objective is to develop a strong understanding of fundamental AI and ML concepts by building projects from scratch, gradually increasing their complexity and understanding how each algorithm works.

## Project 01 — AI Maze Solver

**Status: Completed — DFS and BFS implemented; A* fundamentals explored.**

### Objective

Develop a Python program capable of navigating a maze, avoiding obstacles and finding a destination using classical AI search algorithms. The project also includes graphical visualisation of solution paths and basic algorithm performance comparisons.

### Search algorithms

| Algorithm | Status | Search strategy |
|---|---|---|
| Depth-First Search (DFS) | Implemented | Last In, First Out (LIFO) |
| Breadth-First Search (BFS) | Implemented | First In, First Out (FIFO) |
| A* Search | Partial implementation | Lowest estimated total cost |

### Concepts covered

**Python fundamentals**

- Lists, tuples and dictionaries
- Nested loops and while loops
- Functions and return values
- Boolean logic and exception handling
- Input validation and coordinate systems
- List operations and membership checking
- Dictionary manipulation and cost-based selection using `min()`
- Absolute values using `abs()`
- Image generation using Pillow

**Artificial Intelligence**

- State representation and goal detection
- Frontier management and explored states
- Stack and queue operations (LIFO and FIFO)
- Uninformed and informed search
- Pathfinding and solution path tracking
- Heuristic functions and Manhattan distance
- Actual, heuristic and estimated total search costs
- Basic algorithm performance comparison

### Project progress

- [x] Maze representation and preparation
- [x] Maze validation
- [x] Movement generation, boundary checking and wall detection
- [x] Filtering valid movements and goal detection
- [x] Frontier and explored lists
- [x] Duplicate exploration prevention
- [x] Depth-First Search (DFS)
- [x] Breadth-First Search (BFS)
- [x] Solution path tracking
- [x] Graphical visualisation using Pillow
- [x] Separate DFS and BFS solution images
- [x] Solution length and explored position calculations
- [x] Basic algorithm performance comparison
- [x] Manhattan distance heuristic
- [x] Initial A* cost calculations and cost-based position selection

### Final implementation

#### Depth-First Search (DFS)

DFS uses a list as a stack, following the Last In, First Out (LIFO) principle. It explores one branch as deeply as possible before exploring alternative routes. DFS can find a valid solution in a finite maze with duplicate prevention, but does not guarantee the shortest path.

#### Breadth-First Search (BFS)

BFS uses a list as a queue, following the First In, First Out (FIFO) principle. It explores nearby positions before moving further away from the starting position. BFS guarantees the shortest path when all movements have the same cost.

#### A* Search — Fundamentals explored

A* is an informed search algorithm that prioritises positions according to their estimated total journey cost:

`f = g + h`

| Variable | Description |
|---|---|
| `g` | Actual cost of reaching a position |
| `h` | Estimated remaining cost to the destination |
| `f` | Estimated total journey cost |

The Manhattan distance heuristic estimates the minimum number of horizontal and vertical movements to the destination, ignoring walls:

`h = abs(current_row - goal_row) + abs(current_col - goal_col)`

The `a_star_step()` function calculates the costs of the immediate neighbours of the starting position, stores the estimated and actual costs in dictionaries, and selects the position with the lowest estimated cost using `min(costs, key=costs.get)`.

The complete A* search loop and cheapest-route tracking were intentionally deferred. This function demonstrates A* fundamentals but is not a complete maze solver.

### Algorithm comparison

| Feature | DFS | BFS | A* |
|---|---|---|---|
| Search type | Uninformed | Uninformed | Informed |
| Selection strategy | LIFO | FIFO | Lowest estimated total cost |
| Python method | `pop()` | `pop(0)` | `min()` |
| Uses a heuristic | No | No | Yes |
| Guarantees shortest path with equal movement costs | No | Yes | Yes, when fully and correctly implemented with a suitable heuristic |
| Solution path tracking | Implemented | Implemented | Deferred |
| Graphical visualisation | Implemented | Implemented | Deferred |
| Implementation status | Complete | Complete | Partial |

### Graphical visualisation

The project uses Pillow to generate graphical representations of the maze and highlight the solution path found by each completed algorithm.

| Colour | Meaning |
|---|---|
| Black | Wall |
| White | Available space |
| Green | Starting position |
| Red | Destination |
| Blue | Solution path |

When solutions are found, the program saves and opens the following images:

- `dfs_solution.png`
- `bfs_solution.png`

### Performance metrics

DFS and BFS report whether a solution was found, the number of movements required and the number of positions explored.

#### Example comparison

For the comparison maze included in the script:

```text
#######
#A    #
# ### #
#  B  #
#######
```

| Metric | DFS | BFS |
|---|---:|---:|
| Solution found | Yes | Yes |
| Solution length (movements) | 8 | 4 |
| Positions explored | 9 | 8 |

BFS finds a route requiring 50% fewer movements in this particular maze. Results depend on maze configuration and movement order.

### Testing

The script includes test mazes covering a simple reachable destination, an unreachable destination, multiple possible routes, a larger maze and a maze designed to compare DFS and BFS solution lengths. Individual functions were developed and tested incrementally.

### Requirements

- Python 3
- Pillow

Install Pillow:

```bash
python -m pip install pillow
```

### How to run

Navigate to the `Maze` directory and execute:

```bash
python main.py
```

The program displays and validates the maze, runs DFS and BFS, reports their results, generates separate solution images when a solution is found, and demonstrates the initial A* cost calculations. Images are saved in the current working directory.

### Technologies

- Python 3
- Pillow (PIL)
- Visual Studio Code
- Git and GitHub

### Learning outcomes

This project provided practical experience in building search algorithms from scratch, representing an environment with Python data structures, preventing repeated exploration, tracking solution paths and visualising results. It established a foundation in classical AI search before moving on to machine learning models that learn from data.

### Optional future extensions

The following features are outside the completed project scope and may be revisited in the future:

- Complete A* Search and its graphical visualisation.
- Load mazes dynamically from text files.
- Measure algorithm execution times.
- Compare all three algorithms across different maze configurations.
- Improve code organisation and efficiency.

## Future projects

Additional AI and Machine Learning projects will be added as my knowledge develops, with a focus on learning from data and building predictive models.

## Learning approach

- Build algorithms from scratch.
- Understand the logic before implementing the code.
- Break complex problems into smaller tasks.
- Learn one new concept at a time.
- Test individual functions independently.
- Gradually introduce more advanced concepts.
- Compare different approaches to solving the same problem.
- Visualise results to improve understanding.
- Document progress and learning outcomes.
- Prioritise understanding over completing projects quickly.
