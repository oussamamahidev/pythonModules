## MazeGenerator Documentation:

The MazeGenerator class is a robust tool for generating and solving grid-based mazes. It utilizes a Depth-First Search (DFS) algorithm for generation, includes an embedded "42" logo feature, supports creating imperfect (looped) mazes, and finds the shortest path using Breadth-First Search (BFS).

1. Instantiation and Custom Parameters
To instantiate the generator, you need to define the dimensions of your maze grid.

h (int): The height of the maze.

w (int): The width of the maze.

```python
from maze_module import MazeGenerator
```

# Initialize a 20x20 maze

maze = MazeGenerator(h=20, w=20)

Once initialized, you generate the actual maze paths by calling the .generate() method. This is where you pass your custom parameters for entry, exit, and the deterministic seed.

entry (Tuple[int, int]): The starting (y, x) coordinate.

exit (Tuple[int, int]): The ending (y, x) coordinate.

seed (Optional[int]): A seed for Python's random module. Providing a seed ensures the exact same maze is generated every time. Pass None for a completely random maze.

Note: The entry and exit points cannot be placed in the center of the maze if the grid is large enough (>= 9x7) to generate the "42" logo. Doing so will raise an Error.

2. Accessing the Generated Structure
The generated maze is stored in the maze.grid attribute, which is a 2D list (list of lists) of Cell objects. You can access specific cells using maze.grid[y][x].

Each Cell contains a wall attribute, which uses a bitwise integer representation to indicate which walls are currently standing. The directions are mapped as follows:

1 = North

2 = East

4 = South

8 = West

To check if a wall exists in a specific direction, use the bitwise AND (&) operator:

```Python
cell = maze.grid[0][0]

if cell.wall & 1:
    print("North wall is closed.")
if not (cell.wall & 2):
    print("East wall is open!")
```

3. Solving and Accessing the Solution
To solve the maze, call the .solve(entry, exit) method. This runs a BFS algorithm to guarantee the shortest path between the two points.

Once solved, the solution is stored as a list of (y, x) coordinate tuples in the maze.path attribute.

```Python
maze.solve(entry=(0, 0), exit=(19, 19))

# Access the solution path
print(f"Path length: {len(maze.path)} steps")
print(f"First 5 steps: {maze.path[:5]}")
```

4. Basic Example
Here is a complete example demonstrating how to initialize the generator, create a seeded imperfect maze, solve it, and access the underlying data structure.

```python
from maze_module import MazeGenerator, Error

def main():
    width, height = 15, 15
    entry_point = (0, 0)
    exit_point = (14, 14)
    
    try:
        # 1. Instantiate the generator
        maze = MazeGenerator(h=height, w=width)
        
        # 2. Generate the maze with custom parameters (seed=42)
        maze.generate(entry=entry_point, exit=exit_point, seed=42)
        
        # Optional: Knock down extra walls to create loops
        maze.make_imperfect()
        
        # 3. Solve the maze
        maze.solve(entry=entry_point, exit=exit_point)
        
        # 4. Access the generated structure and solution
        print("--- Maze Generated Successfully ---")
        print(f"Solution path calculated: {len(maze.path)} steps required.")
        print(f"Start: {maze.path[0]} -> End: {maze.path[-1]}")
        
        # Check a specific cell's structure
        test_y, test_x = 0, 0
        test_cell = maze.grid[test_y][test_x]
        print(f"\nCell (0, 0) Wall Status (Bitwise: {test_cell.wall}):")
        print(f"North Wall: {'Closed' if test_cell.wall & 1 else 'Open'}")
        print(f"East Wall:  {'Closed' if test_cell.wall & 2 else 'Open'}")
        print(f"South Wall: {'Closed' if test_cell.wall & 4 else 'Open'}")
        print(f"West Wall:  {'Closed' if test_cell.wall & 8 else 'Open'}")

    except Error as e:
        print(f"Maze Error: {e}")

if __name__ == "__main__":
    main()
```