import sys
import os
from mazegen import MazeGenerator, Error, print_grid
from typing import List, Tuple, Dict, Optional

COLORS: List[str] = [
    "\033[37m", "\033[32m", "\033[34m", "\033[35m", "\033[36m", "\033[31m"
]
RESET: str = "\033[0m"
color_idx: int = 0
show_path: bool = False


def clear_screen() -> None:
    """Clear the terminal screen completely."""
    os.system('cls' if os.name == 'nt' else 'clear')


def parse_config(file_path: str) -> Dict[str, str]:
    """Parse the configuration file into a dictionary of parameters.

    Args:
        file_path (str): The file path to the configuration text file.

    Returns:
        dict[str, str]: A dictionary containing configuration keys and values.
    """
    config: Dict[str, str] = {}
    with open(file_path, 'r') as f:
        for line in f:
            if '=' in line and not line.startswith('#'):
                key, val = line.split('=', 1)
                config[key.strip().upper()] = val.strip()
            elif '=' not in line:
                raise ValueError(f"Invalid key: {line}")
    return config


def parse_tuple(key: str, val: str) -> Tuple[int, int]:
    """Convert an 'X,Y' string format to an internal (Y,X) integer tuple.

    Args:
        val (str): The string representation of the coordinates.

    Returns:
        tuple[int, int]: The parsed (y, x) coordinates.
    """
    parts: List[str] = val.split(',')
    if len(parts) != 2:
        raise ValueError(f"Invalid {key} config! please use x,y")
    return (int(parts[1]), int(parts[0]))


def write_output_file(
    file_name: str,
    maze: MazeGenerator,
    entry: tuple[int, int],
    exit: tuple[int, int]
) -> None:
    """Save the maze grid details and solution path to the output file.

    Args:
        file_name (str): The name of the file to save the data to.
        maze (MazeGenerator): The fully generated maze object.
        entry (tuple[int, int]): The (y, x) entry coordinates.
        exit (tuple[int, int]): The (y, x) exit coordinates.

    Raises:
        Error: If writing to the file encounters any exceptions.
    """
    try:
        with open(file_name, 'w') as f:
            for row in maze.grid:
                hex_row: str = "".join([hex(c.wall)[2:].upper() for c in row])
                f.write(hex_row + "\n")
            f.write("\n")

            f.write(f"{entry[1]},{entry[0]}\n")
            f.write(f"{exit[1]},{exit[0]}\n")
            for i in range(len(maze.path) - 1):
                cy, cx = maze.path[i]
                ny, nx = maze.path[i + 1]
                if ny < cy:
                    f.write("N")
                elif ny > cy:
                    f.write("S")
                elif nx < cx:
                    f.write("W")
                elif nx > cx:
                    f.write("E")
            f.write("\n")
    except Exception as e:
        raise Error(f"Failed to write output file: {e}")


def main() -> None:
    """Execute the main interactive loop for the maze generator."""

    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        sys.exit(1)

    global color_idx, show_path

    try:
        config: Dict[str, str] = parse_config(sys.argv[1])

        w = None
        w_str: Optional[str] = config.get("WIDTH")
        if w_str is None:
            raise ValueError("Width config is missing!")
        w = int(w_str)
        if w <= 0:
            raise ValueError("Invalid Width value!")

        h = None
        h_str: Optional[str] = config.get("HEIGHT")
        if h_str is None:
            raise ValueError("HEIGHT config is missing!")
        h = int(h_str)
        if h <= 0:
            raise ValueError("Invalid HEIGHT value!")

        entry_str: Optional[str] = config.get("ENTRY")
        if entry_str is None:
            raise ValueError("ENTRY config is missing!")
        entry: Tuple[int, int] = parse_tuple("ENTRY", entry_str)

        exit_str: Optional[str] = config.get("EXIT")
        if exit_str is None:
            raise ValueError("EXIT config is missing!")
        exit: Tuple[int, int] = parse_tuple("EXIT", exit_str)

        perfect_str: Optional[str] = config.get("PERFECT")
        if perfect_str is None:
            raise ValueError("PERFECT config is missing!")
        perfect_str = perfect_str.upper()
        if perfect_str == "TRUE":
            perfect = True
        elif perfect_str == "FALSE":
            perfect = False
        else:
            raise ValueError("Invalid PERFECT value!")

        if entry == exit:
            raise ValueError("Entry and Exit can't be the same!")

        out_file: Optional[str] = config.get("OUTPUT_FILE")
        if not out_file:
            raise ValueError("Output config is missing!")

        seed = None
        seed_str: Optional[str] = config.get("SEED")
        if seed_str is not None:
            try:
                seed = int(seed_str)
            except ValueError:
                raise ValueError(f"Invalid SEED value: {seed_str}")

        maze: MazeGenerator = MazeGenerator(h, w)
        maze.generate(entry, exit, seed)
        if not perfect:
            maze.make_imperfect()
        maze.solve(entry, exit)
        write_output_file(out_file, maze, entry, exit)
        not_enough_cells = False
        if w < 9 or h < 7:
            not_enough_cells = True
        while True:
            clear_screen()
            print_grid(
                entry,
                exit,
                maze.grid,
                COLORS[color_idx],
                path=maze.path if show_path else None
            )
            if not_enough_cells:
                print(f"\n{COLORS[5]}Not enough cells "
                      f"to draw 42 pattern!{RESET}", end="")
            print("\n=== A-Maze-ing Interactive Menu ===")
            print("1. Regenerate a new maze")
            print("2. Hide/Show the path")
            print("3. Rotate the maze color")
            print("4. Exit")

            try:
                choice: str = input("Select an option (1-4): ").strip()
            except (KeyboardInterrupt, EOFError):
                clear_screen()
                sys.exit(0)

            if choice == '1':
                maze.generate(entry, exit, seed)
                if not perfect:
                    maze.make_imperfect()
                maze.solve(entry, exit)
                write_output_file(out_file, maze, entry, exit)
            elif choice == '2':
                show_path = not show_path
            elif choice == '3':
                color_idx = (color_idx + 1) % len(COLORS)
            elif choice == '4':
                clear_screen()
                break

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
