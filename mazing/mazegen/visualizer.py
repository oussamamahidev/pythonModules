import sys
from typing import Any


def print_grid(
    maze_entry: tuple[int, int],
    maze_exit: tuple[int, int],
    maze: list[list[Any]],
    color: str,
    path: list[tuple[int, int]] | None = None,
) -> None:
    """Print the generated maze to standard output using ANSI codes.

    Args:
        maze_entry (tuple[int, int]): The (y, x) entry coordinates.
        maze_exit (tuple[int, int]): The (y, x) exit coordinates.
        maze (list[list[Any]]): A 2D array of cell objects containing a
            'wall' integer representing bitwise wall definitions.
        color (str): The ANSI escape code string for the walls' color.
        path (list[tuple[int, int]] | None, optional): A list of (y, x)
            coordinates representing the solution path. Defaults to None.

    Returns:
        None
    """
    if path is None:
        path = []

    print("\033[H\033[?25l", end="")
    print(f"{color}\033[40m", end="")

    wall = "██"
    empty = "  "

    top_grid = wall
    for cell in maze[0]:
        top_grid += wall if (cell.wall & 1) else empty
        top_grid += wall
    print(top_grid)

    for cy, row in enumerate(maze):
        mid_line = wall
        bot_line = wall

        for cx, cell in enumerate(row):
            is_path = (cy, cx) in path
            interior = empty

            if cell.wall == 15:
                interior = f"\033[41m{empty}\033[0m{color}\033[40m"
            elif (cy, cx) == maze_entry:
                interior = "🐭"
            elif (cy, cx) == maze_exit:
                interior = "🧀"
            elif is_path:
                interior = f"\033[100m{empty}\033[0m{color}\033[40m"

            mid_line += interior

            east_path = is_path and (cy, cx + 1) in path
            if cell.wall & 2:
                mid_line += wall
            elif east_path:
                mid_line += f"\033[100m{empty}\033[0m{color}\033[40m"
            else:
                mid_line += empty

            south_path = is_path and (cy + 1, cx) in path
            if cell.wall & 4:
                bot_line += wall
            elif south_path:
                bot_line += f"\033[100m{empty}\033[0m{color}\033[40m"
            else:
                bot_line += empty

            bot_line += wall

        print(mid_line)
        print(bot_line)

    print("\033[0m\033[?25h", end="")
    sys.stdout.flush()
