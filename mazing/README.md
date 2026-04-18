*This project has been created as part of the 42 curriculum by oumahi ,melmoara .*

## Description:
This project is a comprehensive Python-based Maze Generator and Solver. Its primary purpose is to procedurally generate grid-based mazes, embed a custom "42" logo within the structure, and calculate the shortest path from a given entry to an exit point. The project demonstrates the practical application of fundamental pathfinding algorithms, bitwise operations for memory-efficient state management, and reusable object-oriented software design.

## Instructions
Prerequisites
Python 3.8 or higher.

(Optional) A virtual environment to keep dependencies isolated.

- for installing packages
```bash
make install
```

- for run the program
```bash
make run
```

- for run the debug mode
```bash
make debug
```

- for check linting
```bash
make lint
```

## Resources:
External References:

Wikipedia: Maze generation algorithms

Wikipedia: Graph traversal (DFS & BFS)

Python Official Documentation

AI Usage:

Code Documentation: AI (ChatGPT/Gemini) was used to format and generate the Python docstrings according to standard typing conventions.

README Generation: AI was utilized to draft this global README structure and the short documentation for the reusable module.

(Note: Update this section to accurately reflect any other ways you used AI, such as debugging specific algorithm loops or refactoring bitwise operators).
## description of the configuration file:
The project uses a configuration file (e.g., config.json) to allow users to generate mazes without altering the codebase.

Structure and Keys:

width (int): The number of cells horizontally across the maze.

height (int): The number of cells vertically across the maze.

entry (list/tuple): The [y, x] coordinates for the maze's starting point.

exit (list/tuple): The [y, x] coordinates for the maze's ending point.

seed (int or null): The seed used for the random number generator. If set to a specific integer, the exact same maze will be generated every time. If null, a random maze is generated.

imperfect (boolean): If true, the generator will knock down a percentage of walls to create loops (multiple paths). If false, it generates a "perfect" maze with only one valid path.
## The chosen maze algorithm:
Generation: Iterative Randomized Depth-First Search (DFS).
Solving: Breadth-First Search (BFS).
## The reason of choosing this algorithm:
DFS for Generation: Randomized DFS was chosen because it naturally creates "long rivers" with low branching factors. This results in mazes that are visually appealing, winding, and generally more challenging for humans to solve. The iterative version (using a stack) was chosen over the recursive version to prevent Python RecursionError (stack overflow) when generating massive mazes.

BFS for Solving: BFS explores nodes layer by layer. In an unweighted grid like this maze, BFS mathematically guarantees that the first time it reaches the exit, it has found the absolute shortest possible path.


## A short documentation about the maze generator reusable module.

The MazeGenerator class is designed to be easily integrated into other projects.

1. Instantiation:
Create a generator by passing the height and width.

Python
from maze_module import MazeGenerator
maze = MazeGenerator(h=20, w=20)
2. Custom Parameters & Generation:
Pass the custom entry, exit, and deterministic seed to the generate() method. You can optionally call make_imperfect() to add loops.

Python
maze.generate(entry=(0, 0), exit=(19, 19), seed=42)
maze.make_imperfect() # Optional
3. Accessing the Structure & Solving:

Grid: Access the maze topology via maze.grid[y][x].wall. Walls are represented via bitwise integers (1=N, 2=E, 4=S, 8=W).

Solution: Call maze.solve(entry, exit). The shortest path will be saved as a list of (y, x) tuples inside maze.path.

Python
maze.solve(entry=(0,0), exit=(19,19))
print("Shortest path:", maze.path)


## The team and project management :
 ## The roles of each team member.
 Roles of Each Team Member
oumahi: Handled the core algorithmic logic (DFS/BFS implementations), bitwise operations, and the implementation of the "42" logo parsing.

melmoara: Handled the project architecture, file parsing (Config file), CLI implementation, code refactoring/typing, and documentation.

## anticipated planning 
Anticipated: We planned to spend 2 days on research, 3 days on building the perfect maze generator, 2 days on the solver, and 1 day on the config/README integration.

Evolution: The DFS algorithm was implemented faster than expected, but embedding the "42" logo caused unforeseen edge cases (e.g., pathing getting blocked or entry/exit conflicts). We had to extend our algorithm phase by an extra day to create the safety checks (in_logo validation) and adapt the DFS logic to build around the logo.

## Wath worked well and what could be improved.
Worked Well: Dividing the project into "Backend logic" and "Integration/Architecture" allowed us to work simultaneously without too many Git merge conflicts. Using a bitwise representation for walls made the memory footprint incredibly small and the conditional checks very fast.

Could Be Improved: We could have implemented a visualizer (using Pygame or Tkinter) earlier in the process. Debugging bitwise arrays through the terminal was difficult; having a visual grid to track the DFS generation step-by-step would have sped up debugging.
## Tools Used
Git / GitHub: For version control, branching, and merging code safely.

Notion / Trello: For assigning daily tasks and tracking project requirements.

Visual Studio Code: As the primary IDE, utilizing Live Share for pair programming on complex algorithm loops.

Discord: For daily stand-up meetings and general communication.

## README PACKAGING 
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