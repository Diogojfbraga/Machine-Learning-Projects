from PIL import Image, ImageDraw


# ============================================================
# 1. MAZE REPRESENTATION
# ============================================================

# Test 1 - Original maze
# maze = [
#     ["#", "#", "#", "#", "#"],
#     ["#", "A", " ", " ", "#"],
#     ["#", " ", "#", " ", "#"],
#     ["#", " ", "#", "B", "#"],
#     ["#", "#", "#", "#", "#"]
# ]

# Test 2 - Unreachable destination
# maze = [
#     ["#", "#", "#", "#", "#"],
#     ["#", "A", " ", " ", "#"],
#     ["#", " ", "#", "#", "#"],
#     ["#", " ", "#", "B", "#"],
#     ["#", "#", "#", "#", "#"]
# ]

# Test 3 - Multiple possible routes
# maze = [
#     ["#", "#", "#", "#", "#"],
#     ["#", "A", " ", " ", "#"],
#     ["#", " ", " ", " ", "#"],
#     ["#", " ", " ", "B", "#"],
#     ["#", "#", "#", "#", "#"]
# ]

# Test 4 - Larger maze
# maze = [
#     ["#", "#", "#", "#", "#", "#", "#"],
#     ["#", "A", " ", "#", " ", " ", "#"],
#     ["#", "#", " ", "#", " ", "#", "#"],
#     ["#", " ", " ", "#", " ", " ", "#"],
#     ["#", " ", "#", "#", "#", " ", "#"],
#     ["#", " ", " ", " ", " ", "B", "#"],
#     ["#", "#", "#", "#", "#", "#", "#"]
# ]

# Test 5 - Compare DFS and BFS
maze = [
    ["#", "#", "#", "#", "#", "#", "#"],
    ["#", "A", " ", " ", " ", " ", "#"],
    ["#", " ", "#", "#", "#", " ", "#"],
    ["#", " ", " ", "B", " ", " ", "#"],
    ["#", "#", "#", "#", "#", "#", "#"]
]


# Display the maze in the terminal
def print_maze():
    for row in maze:
        print("".join(row))


print_maze()


# ============================================================
# 2. MAZE PREPARATION
# ============================================================

maze_height = len(maze)
maze_width = len(maze[0])

start_position = None
end_position = None

start_count = 0
end_count = 0

# Scan the maze to locate A and B
for row_index, row in enumerate(maze):
    for cell_index, cell in enumerate(row):
        if cell == 'A':
            start_position = (row_index, cell_index)
            start_count += 1
        elif cell == 'B':
            end_position = (row_index, cell_index)
            end_count += 1


# ============================================================
# 3. MAZE VALIDATION
# ============================================================

if start_count != 1:
    raise ValueError('Invalid starting position')

if end_count != 1:
    raise ValueError('Invalid ending position')

print("Maze is valid")


# ============================================================
# 4. MOVEMENT FUNCTIONS
# ============================================================

# Generate all four possible movements
def get_movements(position):
    row, col = position

    up = (row - 1, col)
    down = (row + 1, col)
    left = (row, col - 1)
    right = (row, col + 1)

    moves = {
        "up": up,
        "down": down,
        "left": left,
        "right": right
    }

    return moves


# Check whether a position is inside the maze boundaries
def is_inside_maze(position):
    row, col = position

    if row >= 0 and row < maze_height and col >= 0 and col < maze_width:
        return True
    else:
        return False


# Check whether a position contains a wall
def is_wall(position):
    row, col = position

    if maze[row][col] == '#':
        return True
    else:
        return False


# Return only movements that are inside the maze and not walls
def get_valid_movements(position):
    valid_movements = {}
    movements = get_movements(position)

    for movement, coordinate in movements.items():
        if is_inside_maze(coordinate) == True and is_wall(coordinate) == False:
            valid_movements[movement] = coordinate

    return valid_movements


# Check whether the current position is the destination
def is_goal(position):
    if position == end_position:
        return True
    else:
        return False


# ============================================================
# 5. MAZE VISUALISATION - PILLOW
# ============================================================


def draw_maze(path, filename):
    cell_size = 50

    width = maze_width * cell_size
    height = maze_height * cell_size

    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)

    for row_index, row in enumerate(maze):
        for col_index, cell in enumerate(row):
            position = (row_index, col_index)

            if cell == "#":
                colour = "black"
            elif cell == "A":
                colour = "green"
            elif cell == "B":
                colour = "red"
            elif position in path:
                colour = "blue"
            else:
                colour = "white"

            x1 = col_index * cell_size
            y1 = row_index * cell_size
            x2 = x1 + cell_size - 1
            y2 = y1 + cell_size - 1

            draw.rectangle(
                (x1, y1, x2, y2),
                fill=colour,
                outline="grey"
            )

    image.save(filename)
    image.show()


# ============================================================
# 6. DEPTH-FIRST SEARCH (DFS)
# ============================================================


def dfs():
    frontier = []
    explored = []
    frontier.append(start_position)

    paths = {}
    paths[start_position] = [start_position]

    destination_found = False

    while len(frontier) > 0:
        # Remove the last position (LIFO)
        current_position = frontier.pop()
        explored.append(current_position)

        if is_goal(current_position) == True:
            print("Destination found!")
            destination_found = True

            solution_path = paths[current_position]
            print("Movements:", len(solution_path) - 1)
            print("Positions explored:", len(explored))

            draw_maze(solution_path, "dfs_solution.png")
            break

        movements = get_valid_movements(current_position)

        for movement, coordinate in movements.items():
            if coordinate not in frontier and coordinate not in explored:
                frontier.append(coordinate)
                paths[coordinate] = paths[current_position] + [coordinate]

    if destination_found == False:
        print("No solution found!")
        print("Positions explored:", len(explored))

    return destination_found


# ============================================================
# 7. BREADTH-FIRST SEARCH (BFS)
# ============================================================


def bfs():
    frontier = []
    explored = []
    frontier.append(start_position)

    paths = {}
    paths[start_position] = [start_position]

    destination_found = False

    while len(frontier) > 0:
        # Remove the first position (FIFO)
        current_position = frontier.pop(0)
        explored.append(current_position)

        if is_goal(current_position) == True:
            print("Destination found!")
            destination_found = True

            solution_path = paths[current_position]
            print("Movements:", len(solution_path) - 1)
            print("Positions explored:", len(explored))

            draw_maze(solution_path, "bfs_solution.png")
            break

        movements = get_valid_movements(current_position)

        for movement, coordinate in movements.items():
            if coordinate not in frontier and coordinate not in explored:
                frontier.append(coordinate)
                paths[coordinate] = paths[current_position] + [coordinate]

    if destination_found == False:
        print("No solution found!")
        print("Positions explored:", len(explored))

    return destination_found


# ============================================================
# 8. A* SEARCH
# ============================================================

# Calculate the estimated distance to the destination
def manhattan_distance(position, goal):
    row, col = position
    goal_row, goal_col = goal

    return abs(row - goal_row) + abs(col - goal_col)


def a_star_step():

    movements = get_valid_movements(start_position)

    costs = {}
    actual_costs = {}

    # Starting position has an actual cost of zero
    actual_costs[start_position] = 0

    for movement, coordinate in movements.items():

        # Actual cost
        g = 1

        # Estimated remaining cost
        h = manhattan_distance(coordinate, end_position)

        # Estimated total cost
        f = g + h

        # Store both costs
        costs[coordinate] = f
        actual_costs[coordinate] = g

    # Select the position with the lowest total cost
    if len(costs) > 0:
        current_position = min(costs, key=costs.get)
        print("Current position:", current_position)
    else:
        print("No valid movements!")

    print("Total costs:", costs)
    print("Actual costs:", actual_costs)


# ============================================================
# 9. PROGRAM EXECUTION
# ============================================================

print("\nDEPTH-FIRST SEARCH")
print("------------------------------")
print(dfs())

print("\nBREADTH-FIRST SEARCH")
print("------------------------------")
print(bfs())

print("\nA* SEARCH - DEVELOPMENT")
print("------------------------------")
a_star_step()
