"""Maze generator and solver application with interactive UI."""
from Maze import Maze
from Parsing_File import parsing_file
from display import DisplayMaze, DisplayPath
import sys
import os
import random
from mazegen import MazeGenerator
from typing import Optional


ITALIC = "\033[3m"


def generate_maze(
        config: dict,
        algorithm: str,
        color: str, sed: bool) -> tuple:
    """Generate maze using specified algorithm and solve with BFS."""
    width: int = config["WIDTH"]
    height: int = config["HEIGHT"]
    entry: tuple[int, int] = config["ENTRY"]
    exit: tuple[int, int] = config["EXIT"]
    perfect: bool = config["PERFECT"]
    output_file: str = config["OUTPUT_FILE"]
    seed: Optional[int] = config.get("SEED")
    maze = MazeGenerator(width, height, seed, algorithm, perfect)
    maze.generate()
    assert maze.maze_instance is not None
    solution_path = maze.solve(entry, exit)
    print(f"\nSolving maze from {entry} to {exit} using BFS...")
    if not solution_path:
        print("No solution found!")
    else:
        print(f"Shortest path found! Length: {len(solution_path)} steps.")
    display_maze = DisplayMaze(maze.maze_instance, entry, exit, color)
    display_maze.display_maze()
    display_path = DisplayPath(
        maze.maze_instance, display_maze.canvas, solution_path)
    display_path.display_path(1)
    write_in_out(maze.maze_instance, output_file, entry, exit, solution_path)
    return display_maze, display_path


def write_in_out(maze: Maze,
                 output_file: str,
                 entry: tuple[int, int],
                 exit: tuple[int, int],
                 path: list) -> None:
    """Write maze grid to output file in hexadecimal format."""
    hex_output = [[cell.to_hex() for cell in row] for row in maze.grid]
    f = open(output_file, 'w')
    for row in hex_output:
        f.write("".join(row) + "\n")
    f.write(f"{entry}\n")
    f.write(f"{exit}\n")
    path_cell = [[cell.to_hex() for cell in row if (cell.x, cell.y) in path]
                 for row in maze.grid]
    for ele in path_cell:
        f.write("".join(ele))
    f.close()


def maze_app(file: str) -> None:
    """Interactive menu for maze generation, solving, and visualization."""
    config = parsing_file(file)
    if not config:
        print("Failed to load configuration.")
        return None
    os.system('clear')
    print(" "*25 + f"{ITALIC}Welcome to the Maze Generator!")
    current_color = "blue"
    current_algo = "DFS"
    bol = 0
    display_maze, display_path = generate_maze(
        config, current_algo, current_color, True)
    if not display_maze:
        return None
    while True:
        random.seed()
        print("\n" + " "*20 + "="*43)
        print(" "*20 + f"            {ITALIC}MAZE GENERATOR MENU")
        print(" "*20 + "="*43)
        print(" "*20 + "  🤬  [1] Generate Maze")
        print(" "*20 + f"  🎨  [2] Change Color     (Current: {current_color})")
        print(" "*20 + f"  🧩  [3] Change Algorithm (Current: {current_algo})")
        print(" "*20 + "  ⚒️   [5] Wall [🧱][🟫]")
        print(" "*20 + "  🧭  [4] SHOW / HIDE PATH")
        print(" "*20 + "  🏃🚪[0] Exit")
        print(" "*20 + "="*43)
        print()
        choice = input("Enter your choice (0-3): ").strip()
        if choice == '1':
            os.system('clear')
            print("\n>>> Generating maze using " +
                  f"{current_algo} and {current_color} color...")
            display_maze, display_path = generate_maze(
                config, current_algo, current_color, False)
            if not display_maze:
                break
            continue
        elif choice == '2':
            print("  [1} Blue")
            print("  [2] Red")
            print("  [3] Green")
            msg = ">>> Enter new color (e.g., red, blue, green): "
            new = input(msg).strip()
            if new in ['1', '2', '3']:
                if new == '1':
                    new_color = "blue"
                elif new == '2':
                    new_color = "red"
                elif new == '3':
                    new_color = "green"
                current_color = new_color
                os.system('clear')
                display_maze.change_color(new_color)
                print(f"[*] Color successfully updated to '{current_color}'!")
            else:
                print("[!] Invalid color! Please choose red, blue, or green.")
        elif choice == '3':
            msg = ">>> Enter new algorithm ([1]DFS, [2]Prim): "
            new_algo = input(msg).strip()
            os.system('clear')
            if new_algo == '1':
                current_algo = 'Dfs'
                generate_maze(config, current_algo, current_color, False)
                ms = f"[*] Algorithm successfully updated to '{current_algo}'!"
                print(ms)
            elif new_algo == '2':
                current_algo = 'Prim'
                generate_maze(config, current_algo, current_color, False)
                ms = f"[*] Algorithm successfully updated to '{current_algo}'!"
                print(ms)
            else:
                print("invlaid algorithm ,choose [1] or [2]")
        elif choice == '0':
            print("\nThank you for using the Maze Generator! Goodbye!\n")
            break
        elif choice == '4':
            os.system('clear')
            print("\nGenerated Maze:\n")
            display_path.print_canvas()
            if bol == 0:
                display_path.display_path(0)
                bol = 1
            elif bol == 1:
                display_path.display_path(1)
                bol = 0
            else:
                print("\n[!] Please generate a maze first (Option 1).")
        elif choice == '5':
            os.system('clear')
            print("\nGenerated Maze:\n")
            display_maze.change_color('wall')
        else:
            ms = "\n[!] Invalid choice. Please enter a number between 0 and 4."
            print(ms)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <config_file>")
        sys.exit(1)
    config_file = sys.argv[1]
    try:
        maze_app(config_file)
    except BaseException:
        sys.exit()
