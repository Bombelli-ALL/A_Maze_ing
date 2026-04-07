import random
from Maze import Dfs, PrimMaze, Bfs
# from typing import Optional


class MazeGenerator:
    """Standalone module for maze generation as required by the project."""

    def __init__(self,
                 width: int,
                 height: int,
                 seed: int | None,
                 algorithm: str = "dfs", perfect: bool = True):
        self.width: int = width
        self.height: int = height
        self.seed = seed
        self.algorithm: str = algorithm.lower()
        self.perfect: bool = perfect
        self.maze_instance: PrimMaze | Dfs | None = None
        self.grid: list = []

    def generate(self) -> None:
        """Generates the maze based on the initialized parameters."""
        if self.seed is not None:
            random.seed(self.seed)
        else:
            random.seed()
        if self.algorithm == "prim":
            self.maze_instance = PrimMaze(self.width, self.height)
        else:
            self.maze_instance = Dfs(self.width, self.height)
        self.maze_instance.generate()
        if not self.perfect:
            self.maze_instance.inperfect_maze()
        self.grid = self.maze_instance.grid

    def solve(self, entry: tuple[int, int], exit: tuple[int, int]) -> list:
        """Returns the shortest path using BFS."""
        if not self.maze_instance:
            raise ValueError("Generate the maze before solving.")
        path_solver = Bfs()
        return path_solver.bfs(self.maze_instance, entry, exit)
