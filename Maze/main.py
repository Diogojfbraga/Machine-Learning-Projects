maze = [
    ["#", "#", "#", "#", "#"],
    ["#", "A", " ", " ", "#"],
    ["#", " ", "#", " ", "#"],
    ["#", " ", "#", "B", "#"],
    ["#", "#", "#", "#", "#"]
]


# Maze representation
def print_maze():
    for row in maze:
        print("".join(row))

print_maze()

# Maze preparation
maze_height = len(maze)
# print(maze_height)

maze_width = len(maze[0])
# print(maze_width)

# Find the starting and positions
start_position = None
end_position = None

# Make Validation
start_count = 0
end_count = 0

for row_index, row in enumerate(maze):
    for cell_index, cell in enumerate(row):
        if (cell) == 'A':
            start_position = (row_index, cell_index)
            start_count += 1

        elif (cell) == 'B':
            end_position = (row_index, cell_index)
            end_count += 1


# Validate start_count
if start_count != 1:
    raise ValueError('Invalid starting position')

# Validate end_count
if end_count != 1:
    raise ValueError('Invalid starting position')

else:
    print("Maze is valid")


# Movement functions




