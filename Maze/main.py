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

# Calculate the maze dimensions
maze_height = len(maze)
maze_width = len(maze[0])

# Store the starting and ending coordinates
start_position = None
end_position = None

# Count the starting and ending positions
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

# Check that there is exactly one starting position
if start_count != 1:
    raise ValueError('Invalid starting position')

# Check that there is exactly one ending position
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

    # Size of each maze cell in pixels
    cell_size = 50

    # Calculate the image dimensions
    width = maze_width * cell_size
    height = maze_height * cell_size

    # Create a blank image
    image = Image.new("RGB", (width, height), "white")

    # Enable drawing on the image
    draw = ImageDraw.Draw(image)

    # Loop through every cell in the maze
    for row_index, row in enumerate(maze):
        for col_index, cell in enumerate(row):

            position = (row_index, col_index)

            # Choose the colour of each cell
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

            # Calculate the rectangle coordinates
            x1 = col_index * cell_size
            y1 = row_index * cell_size

            x2 = x1 + cell_size - 1
            y2 = y1 + cell_size - 1

            # Draw the cell
            draw.rectangle(
                (x1, y1, x2, y2),
                fill=colour,
                outline="grey"
            )

    # Save the image using the supplied filename
    image.save(filename)

    # Open the image
    image.show()


# ============================================================
# 6. DEPTH-FIRST SEARCH (DFS)
# ============================================================

def dfs():

    # Frontier: positions waiting to be explored
    # Explored: positions already visited
    frontier = []
    explored = []

    # Begin the search from the starting position
    frontier.append(start_position)

    # Store the path taken to reach each position
    paths = {}
    paths[start_position] = [start_position]

    destination_found = False

    # Continue searching while positions remain in the frontier
    while len(frontier) > 0:

        # Remove the last position (LIFO)
        current_position = frontier.pop()

        # Record the current position as explored
        explored.append(current_position)

        # Check whether the destination has been reached
        if is_goal(current_position) == True:
            print("Destination found!")
            destination_found = True

            # Retrieve the solution path
            solution_path = paths[current_position]

            # Display search results
            print("Movements:", len(solution_path) - 1)
            print("Positions explored:", len(explored))

            # Generate the DFS graphical solution
            draw_maze(solution_path, "dfs_solution.png")

            break

        # Discover the next valid positions
        movements = get_valid_movements(current_position)

        # Add positions that have not been discovered or explored
        for movement, coordinate in movements.items():

            if coordinate not in frontier and coordinate not in explored:

                frontier.append(coordinate)

                # Remember the path to the new position
                paths[coordinate] = paths[current_position] + [coordinate]

    # Handle a maze without a solution
    if destination_found == False:
        print("No solution found!")
        print("Positions explored:", len(explored))

    # Return whether the destination was found
    return destination_found


# ============================================================
# 7. BREADTH-FIRST SEARCH (BFS)
# ============================================================

def bfs():

    # Frontier: positions waiting to be explored
    # Explored: positions already visited
    frontier = []
    explored = []

    # Begin the search from the starting position
    frontier.append(start_position)

    # Store the path taken to reach each position
    paths = {}
    paths[start_position] = [start_position]

    destination_found = False

    # Continue searching while positions remain in the frontier
    while len(frontier) > 0:

        # Remove the first position (FIFO)
        current_position = frontier.pop(0)

        # Record the current position as explored
        explored.append(current_position)

        # Check whether the destination has been reached
        if is_goal(current_position) == True:
            print("Destination found!")
            destination_found = True

            # Retrieve the solution path
            solution_path = paths[current_position]

            # Display search results
            print("Movements:", len(solution_path) - 1)
            print("Positions explored:", len(explored))

            # Generate the BFS graphical solution
            draw_maze(solution_path, "bfs_solution.png")

            break

        # Discover the next valid positions
        movements = get_valid_movements(current_position)

        # Add positions that have not been discovered or explored
        for movement, coordinate in movements.items():

            if coordinate not in frontier and coordinate not in explored:

                frontier.append(coordinate)

                # Remember the path to the new position
                paths[coordinate] = paths[current_position] + [coordinate]

    # Handle a maze without a solution
    if destination_found == False:
        print("No solution found!")
        print("Positions explored:", len(explored))

    # Return whether the destination was found
    return destination_found


# ============================================================
# 8. PROGRAM EXECUTION
# ============================================================

print("\nDEPTH-FIRST SEARCH")
print("------------------------------")
print(dfs())

print("\nBREADTH-FIRST SEARCH")
print("------------------------------")
print(bfs())