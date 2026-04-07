"""Abstract maze structure with cells and wall management."""
from abc import ABC, abstractmethod
import random
from typing import Optional, Any


class cell:
    """Represents a single cell in the maze grid with walls."""
    North = 1
    South = 2
    East = 4
    West = 8

    map = [(1, 0, 0, 0, 1, 1, 1),
           (1, 0, 0, 0, 0, 0, 1),
           (1, 1, 1, 0, 1, 1, 1),
           (0, 0, 1, 0, 1, 0, 0),
           (0, 0, 1, 0, 1, 1, 1),]

    def __init__(self, x: int, y: int):
        """Initialize cell at position (x, y)."""
        self.x = x
        self.y = y
        self.visited = False
        self.is_42 = False
        self.walls = 15

    def remove_wall(self, wall: int) -> None:
        """Remove wall in the specified direction."""
        self.walls = self.walls & ~wall

    def has_wall(self, wall: int) -> bool:
        """Check if wall exists in the specified direction."""
        return (self.walls & wall) != 0

    def to_hex(self) -> str:
        """Convert cell wall configuration to hexadecimal."""
        return hex(self.walls)[2:].upper()


class Maze(ABC):
    """Abstract base class for maze generation algorithms."""
    @abstractmethod
    def __init__(self, width: int, height: int):
        """Initialize maze grid with specified dimensions."""
        self.width = width
        self.height = height
        self.grid = [[cell(x, y) for x in range(width)] for y in range(height)]

    @abstractmethod
    def generate(self) -> None:
        """Generate maze using specific algorithm."""
        pass

    def get_opposite_wall(self, wall: int) -> int:
        """Return the opposite wall direction."""
        if wall == cell.North:
            return cell.South
        elif wall == cell.South:
            return cell.North
        elif wall == cell.East:
            return cell.West
        else:
            return cell.East

    @abstractmethod
    def get_unvisited_neighbor(self, cell: cell) -> Any:
        """Get unvisited neighbor cells."""
        pass

    def display_42(self) -> None:
        """Mark cells in the special 42 pattern zone."""
        start_y = self.height // 2 - (len(cell.map) // 2)
        start_x = self.width // 2 - (len(cell.map[0]) // 2)
        for y in range(len(cell.map)):
            for x in range(len(cell.map[0])):
                if cell.map[y][x] == 1:
                    if (0 <= start_y + y < self.height
                            and 0 <= start_x + x < self.width):
                        self.grid[start_y + y][start_x + x].is_42 = True

    def get_cell(self, x: int, y: int) -> Optional[cell]:
        """Return cell at (x, y) if within bounds, else None."""
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x]
        return None

    def inperfect_maze(self) -> None:
        """Create multiple solution paths by randomly removing walls."""
        num_walls_to_remove = (self.width * self.height) // 20
        dir = [cell.North, cell.South, cell.East, cell.West]
        for _ in range(num_walls_to_remove):
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            curr = self.grid[y][x]
            if curr.is_42:
                continue
            direction = random.choice(dir)
            neighbor = None
            if direction == cell.North and y > 0:
                neighbor = self.grid[y - 1][x]
            elif direction == cell.South and y < self.height - 1:
                neighbor = self.grid[y - 1][x]
            elif direction == cell.East and x < self.width - 1:
                neighbor = self.grid[y - 1][x]
            elif direction == cell.West and x > 0:
                neighbor = self.grid[y - 1][x]
            if neighbor and not neighbor.is_42:
                curr.remove_wall(direction)
                neighbor.remove_wall(self.get_opposite_wall(direction))
