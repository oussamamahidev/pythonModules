import random
from typing import List, Optional, Tuple, Dict


class Error(Exception):
    """Custom exception raised for maze-related errors."""
    pass


class Cell:
    """Represents a single cell within the maze grid."""

    def __init__(self) -> None:
        """Initialize a cell with all walls closed and unvisited state."""
        self.visited: bool = False
        self.wall: int = 15


class MazeGenerator:
    """Generates and solves a maze using DFS and BFS algorithms."""

    def __init__(self, h: int, w: int) -> None:
        """Initialize the maze generator with the given height and width.

        Args:
            h (int): The height of the maze grid.
            w (int): The width of the maze grid.
        """
        self.width: int = w
        self.height: int = h
        self.grid: List[List[Cell]] = [
            [Cell() for _ in range(w)] for _ in range(h)
        ]
        self.path: List[Tuple[int, int]] = []
        self.logo_walls: List[Cell] = []

    def create_42_logo(self) -> None:
        """Mark perfectly centered cells for the '42' logo."""

        if self.width < 9 or self.height < 7:
            return

        shape_42 = [
            (0, 0), (0, 4), (0, 5), (0, 6),
            (1, 0), (1, 6),
            (2, 0), (2, 1), (2, 2), (2, 4), (2, 5), (2, 6),
            (3, 2), (3, 4),
            (4, 2), (4, 4), (4, 5), (4, 6)
        ]

        start_y = (self.height - 5) // 2
        start_x = (self.width - 7) // 2

        for dy, dx in shape_42:
            y, x = start_y + dy, start_x + dx
            self.grid[y][x].visited = True
            self.logo_walls.append(self.grid[y][x])

    def get_direction_offsets(self, d: int) -> tuple[int, int]:
        """Return the (y, x) coordinate offsets for a given direction.

        Args:
            d (int): The bitwise direction value (1=N, 2=E, 4=S, 8=W).

        Returns:
            tuple[int, int]: The (dy, dx) coordinate offsets.
        """
        if d == 1:
            return -1, 0
        if d == 2:
            return 0, 1
        if d == 4:
            return 1, 0
        if d == 8:
            return 0, -1
        return 0, 0

    def get_opposite(self, d: int) -> int:
        """Return the bitwise value of the opposite direction.

        Args:
            d (int): The current bitwise direction.

        Returns:
            int: The opposite bitwise direction.
        """
        return {1: 4, 2: 8, 4: 1, 8: 2}.get(d, 0)

    def make_imperfect(self) -> None:
        """Randomly remove about 5 percent of the remaining walls."""

        directions = [1, 2, 4, 8]

        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] in self.logo_walls:
                    continue

                for d in directions:
                    if self.grid[y][x].wall & d:
                        if random.random() < 0.05:
                            dy, dx = self.get_direction_offsets(d)
                            ny, nx = y + dy, x + dx

                            if 0 <= ny < self.height and 0 <= nx < self.width:
                                if self.grid[ny][nx] not in self.logo_walls:
                                    self.grid[y][x].wall &= ~d
                                    opp = self.get_opposite(d)
                                    self.grid[ny][nx].wall &= ~opp

    def generate(
        self,
        entry: Tuple[int, int],
        exit: Tuple[int, int],
        seed: Optional[int]
    ) -> None:
        """Generate a maze using iterative Depth First Search.

        Args:
            entry (tuple[int, int]): The (y, x) entry coordinates.
            exit (tuple[int, int]): The (y, x) exit coordinates.
            perfect (bool): True to create a perfect maze, False for loops.
            seed (int): The random seed for deterministic generation.

        Raises:
            Error: If the entry or exit points are placed inside the logo.
        """

        if seed is not None:
            random.seed(seed)

        self.grid = [
            [Cell() for _ in range(self.width)] for _ in range(self.height)
        ]

        self.path.clear()
        self.create_42_logo()

        in_logo: bool = (
            self.grid[entry[0]][entry[1]] in self.logo_walls or
            self.grid[exit[0]][exit[1]] in self.logo_walls
        )
        if in_logo:
            raise Error("Entry and exit cannot be located inside the logo.")

        stack: List[Tuple[int, int]] = [(entry[0], entry[1])]
        self.grid[entry[0]][entry[1]].visited = True
        directions: List[int] = [1, 2, 4, 8]

        while stack:
            y, x = stack[-1]
            random.shuffle(directions)
            carved: bool = False

            for d in directions:
                dy, dx = self.get_direction_offsets(d)
                ny, nx = y + dy, x + dx

                if 0 <= ny < self.height and 0 <= nx < self.width:
                    if not self.grid[ny][nx].visited:
                        self.grid[y][x].wall &= ~d
                        opp = self.get_opposite(d)
                        self.grid[ny][nx].wall &= ~opp
                        self.grid[ny][nx].visited = True
                        stack.append((ny, nx))
                        carved = True
                        break
            if not carved:
                stack.pop()

    def solve(self, entry: Tuple[int, int], exit: Tuple[int, int]) -> None:
        """Find the shortest path from entry to exit using BFS.

        Args:
            entry (tuple[int, int]): The (y, x) entry coordinates.
            exit (tuple[int, int]): The (y, x) exit coordinates.

        Raises:
            Error: If no valid path is found between entry and exit.
        """
        queue: List[Tuple] = [entry]
        visited = {entry}
        parent: Dict[Tuple[int, int], Tuple[int, int]] = {}

        while queue:
            curr = queue.pop(0)
            if curr == exit:
                break

            y, x = curr
            for d in [1, 2, 4, 8]:
                if not (self.grid[y][x].wall & d):
                    dy, dx = self.get_direction_offsets(d)
                    neighbor = (y + dy, x + dx)
                    if neighbor not in visited:
                        visited.add(neighbor)
                        parent[neighbor] = curr
                        queue.append(neighbor)

        curr = exit
        path = [exit]
        while curr != entry:
            curr_parent = parent.get(curr)
            if curr_parent is None:
                raise Error("No valid path exists!")
            curr = curr_parent
            path.append(curr)

        path.reverse()
        self.path = path
