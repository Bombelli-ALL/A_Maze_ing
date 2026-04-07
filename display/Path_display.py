"""Solution path visualization with animated color cycling."""
import time
import sys
from Maze.Maze import Maze
import random


RESET = "\033[0m"
BLUE = "\033[34m"
RED = "\033[31m"
GREEN = "\033[32m"
WALL_CHAR = "██"
PATH_CHAR = "  "
SOL_CHAR = "🐧​"
BRIGHT_RED = "\033[91m"
BRIGHT_GREEN = "\033[92m"
BRIGHT_YELLOW = "\033[93m"
BRIGHT_BLUE = "\033[94m"
BRIGHT_MAGENTA = "\033[95m"
BRIGHT_CYAN = "\033[96m"
BRIGHT_WHITE = "\033[97m"


class DisplayPath:
    """Handles visualization of solution path through maze."""
    def __init__(self, maze: Maze, canvas: list, solution_path: list) -> None:
        """Initialize path display with maze, canvas, and solution path."""
        visual_h = maze.height * 2 + 1
        self.maze = maze
        self.canvas = canvas
        self.cursor_up_seq = f"\033[{visual_h}A\r"
        self.path = solution_path

    def print_canvas(self) -> None:
        """Print canvas state to stdout."""
        for row in self.canvas:
            sys.stdout.write("".join(row) + "\n")
        sys.stdout.flush()

    def display_path(self, bol: int) -> None:
        """Animate and display the solution path with color cycling."""
        col = [BRIGHT_BLUE,
               BRIGHT_CYAN,
               BRIGHT_GREEN, BRIGHT_MAGENTA, BRIGHT_RED, BRIGHT_WHITE]
        if bol == 1:
            PATH = SOL_CHAR
        else:
            PATH = PATH_CHAR
        if self.path:
            time.sleep(0.5)
            for i in range(len(self.path)):
                COLOR = random.choice(col)
                time.sleep(0.05)
                px, py = self.path[i]
                vy = py * 2 + 1
                vx = px * 2 + 1
                if not self.maze.grid[py][px].is_42:
                    self.canvas[vy][vx] = f"{COLOR}{PATH}{RESET}"
                if i < len(self.path) - 1:
                    next_x, next_y = self.path[i + 1]
                    if next_x > px:
                        self.canvas[vy][vx + 1] = f"{COLOR}{PATH}{RESET}"
                    elif next_x < px:
                        self.canvas[vy][vx - 1] = f"{COLOR}{PATH}{RESET}"
                    elif next_y > py:
                        self.canvas[vy + 1][vx] = f"{COLOR}{PATH}{RESET}"
                    elif next_y < py:
                        self.canvas[vy - 1][vx] = f"{COLOR}{PATH}{RESET}"
                sys.stdout.write(self.cursor_up_seq)
                self.print_canvas()
