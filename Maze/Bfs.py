"""Breadth-First Search pathfinding algorithm for maze solving."""
from collections import deque
from typing import Optional
from .Maze import cell, Maze


class Bfs():
    """BFS maze pathfinding using level-by-level cell exploration."""
    def bfs(self, maze: Maze, start: tuple, exit: tuple) -> list:
        """Find shortest path from start to exit using BFS algorithm."""
        start_x, start_y = start
        end_x, end_y = exit
        frontier = deque([(start_x, start_y)])
        visited = set()
        visited.add((start_x, start_y))
        parent: dict[tuple[int, int], Optional[tuple[int, int]]]
        parent = {(start_x, start_y): None}
        moves = [
            (0, -1, cell.North),
            (0, 1, cell.South),
            (1, 0, cell.East),
            (-1, 0, cell.West)
        ]
        while frontier:
            x, y = frontier.popleft()
            if (x, y) == (end_x, end_y):
                break
            current = maze.grid[y][x]
            for dx, dy, wall in moves:
                nx, ny = x + dx, y + dy
                if 0 <= nx < maze.width and 0 <= ny < maze.height:
                    if not current.has_wall(wall) and (nx, ny) not in visited:
                        visited.add((nx, ny))
                        parent[(nx, ny)] = (x, y)
                        frontier.append((nx, ny))
        path = []
        curr: Optional[tuple[int, int]] = (end_x, end_y)
        while curr is not None:
            if curr not in parent:
                return []
            path.append(curr)
            curr = parent[curr]
        path.reverse()
        return path
