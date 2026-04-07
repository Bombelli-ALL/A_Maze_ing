"""Prim's algorithm maze generation expanding from frontier cells."""
from .Maze import Maze, cell
import random


class PrimMaze(Maze):
    """Prim maze generation using frontier expansion algorithm."""
    def __init__(self, width: int, height: int) -> None:
        """Initialize Prim maze generator."""
        super().__init__(width, height)

    def generate(self) -> None:
        """Generate maze using Prim's algorithm."""
        start_cell = random.choice(random.choice(self.grid))
        start_cell.visited = True
        frontier = [neighbor for direction, neighbor in
                    self.get_unvisited_neighbor(start_cell)]
        self.display_42()
        while frontier:
            current_frontier = random.choice(frontier)
            visited_neighber = self.get_visited_neighbor(current_frontier)
            if visited_neighber:
                direction_to_visited, visited_cell = random.choice(
                    visited_neighber)
                current_frontier.remove_wall(direction_to_visited)
                visited_cell.remove_wall(
                    self.get_opposite_wall(direction_to_visited))
            current_frontier.visited = True
            new_unvisited_neighbors = self.get_unvisited_neighbor(
                current_frontier)
            for direction, new_cell in new_unvisited_neighbors:
                if new_cell not in frontier:
                    frontier.append(new_cell)
            frontier.remove(current_frontier)

    def get_unvisited_neighbor(self, cell: cell) -> list:
        """Get list of all unvisited neighbor cells."""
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
        return neighbors

    def get_visited_neighbor(self, cell: cell) -> list:
        """Get list of all visited neighbor cells."""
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
            if neighbor and neighbor.visited and not neighbor.is_42:
                neighbors.append((dir, neighbor))
        return neighbors
