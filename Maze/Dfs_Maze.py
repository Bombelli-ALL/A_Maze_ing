"""Depth-First Search maze generation using recursive backtracking."""
from .Maze import Maze, cell
import random
# from typing import Any


class Dfs(Maze):
    """DFS maze generation creating perfect mazes with single solution path."""
    def __init__(self, width: int, height: int) -> None:
        """Initialize DFS maze generator."""
        super().__init__(width, height)

    def generate(self) -> None:
        """Generate maze using DFS with backtracking from random start cell."""
        stack = []
        first_cell = random.choice(random.choice(self.grid))
        first_cell.visited = True
        stack.append(first_cell)
        self.display_42()
        while stack:
            current_cell = stack[-1]
            direction, next_cell = self.get_unvisited_neighbor(current_cell)
            if next_cell and not next_cell.visited and not next_cell.is_42:
                current_cell.remove_wall(direction)
                next_cell.remove_wall(self.get_opposite_wall(direction))
                next_cell.visited = True
                stack.append(next_cell)
            else:
                stack.pop()

    def get_unvisited_neighbor(self, cell: cell) -> tuple:
        """Get random unvisited neighbor or (None, None) if none exist."""
        neighbors = []
        direction = [cell.North, cell.South, cell.East, cell.West]
        for dir in direction:
            if dir == cell.North:
                neighbor = self.get_cell(cell.x, cell.y - 1)
            elif dir == cell.South:
                neighbor = self.get_cell(cell.x, cell.y + 1)
            elif dir == cell.East:
                neighbor = self.get_cell(cell.x + 1, cell.y)
            else:
                neighbor = self.get_cell(cell.x - 1, cell.y)
            if neighbor and not neighbor.visited and not neighbor.is_42:
                neighbors.append((dir, neighbor))
        return random.choice(neighbors) if neighbors else (None, None)
