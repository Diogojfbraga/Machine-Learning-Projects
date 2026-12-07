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
        for cell in row:
            print(cell, end="")
        print()


print_maze()