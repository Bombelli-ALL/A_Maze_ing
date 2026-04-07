import time
import sys
from Maze.Maze import cell, Maze
import random


RESET = "\033[0m"
BLUE = "\033[34m"
RED = "\033[31m"
GREEN = "\033[32m"
BRIGHT_WHITE = "\033[97m"
WALL_CHAR = "██"
PATH_CHAR = "  "
WALL1 = "🧱"
WALL2 = "🟫"
ENT = "🐧​"
EXI = "🏔️ "
SCO = "🌐"


class DisplayMaze:
    def __init__(self,
                 maze: Maze,
                 entry: tuple[int, int],
                 exit: tuple[int, int], color: str = "blue"):
        visual_h = maze.height * 2 + 1
        visual_w = maze.width * 2 + 1
        self.maze = maze
        if color == "red":
            self.wall_color = RED
        elif color == "green":
            self.wall_color = GREEN
        else:
            self.wall_color = BLUE
        WALL = random.choice([WALL1, WALL2, WALL_CHAR])
        self.canvas = [[f"{self.wall_color}{WALL}{RESET}"
                        for _ in range(visual_w)]
                       for _ in range(visual_h)]
        self.cursor_up_seq = f"\033[{visual_h}A\r"
        self.entry = entry
        self.exit = exit

    def print_canvas(self) -> None:
        for row in self.canvas:
            sys.stdout.write("".join(row) + "\n")
        sys.stdout.flush()

    def display_maze(self) -> None:
        print("\nGenerated Maze:\n")
        self.print_canvas()
        for y in range(self.maze.height):
            for x in range(self.maze.width):
                time.sleep(0.01)
                curr = self.maze.grid[y][x]
                vy = y * 2 + 1
                vx = x * 2 + 1
                if curr.is_42:
                    self.canvas[vy][vx] = f"{SCO}"
                else:
                    self.canvas[vy][vx] = PATH_CHAR
                if not curr.has_wall(cell.East):
                    self.canvas[vy][vx + 1] = PATH_CHAR
                if not curr.has_wall(cell.South):
                    self.canvas[vy + 1][vx] = PATH_CHAR
                if (x, y) == self.entry:
                    self.canvas[vy][vx] = f"{ENT}"
                if (x, y) == self.exit:
                    self.canvas[vy][vx] = f"{EXI}"
                sys.stdout.write(self.cursor_up_seq)
                self.print_canvas()

    def change_color(self, color: str) -> None:
        if color == "red":
            new_wall_color = RED
        elif color == "green":
            new_wall_color = GREEN
        elif color == 'blue':
            new_wall_color = BLUE
        else:
            new_wall_color = random.choice([WALL1, WALL2])
        for r in range(len(self.canvas)):
            for c in range(len(self.canvas[r])):
                item = self.canvas[r][c]
                if color in ["red", "blue", "green"]:
                    if WALL1 in item or WALL2 in item or WALL_CHAR in item:
                        wal = f"{new_wall_color}{WALL_CHAR}{RESET}"
                        self.canvas[r][c] = wal
                else:
                    if WALL1 in item or WALL2 in item or WALL_CHAR in item:
                        self.canvas[r][c] = f"{new_wall_color}{RESET}"
        self.print_canvas()
