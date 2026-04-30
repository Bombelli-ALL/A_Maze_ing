import random

class cell():
    North = 1
    South = 2
    East = 4
    West = 8


    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.visited = False
        self.is_42 = False
        self.walls = 15

    def remove_wall(self, wall: int):
        self.walls = self.walls & ~wall

    def has_wall(self, wall:int):
        return (self.walls & wall) != 0
    

class Maze_DFS():
    def __init__(self, width: int, height: int, entry: tuple[int, int] = (0, 0), exit: tuple[int, int] = (0, 0)):
        self.width  = width
        self.height = height
        self.entry = entry
        self.exit = exit
        self.greed: list[list[cell]] = [[cell(x, y) for x in range(width)] for y in range(height)]
        self.canvas = [[f"--" for _ in range(width)] for _ in range(height)]
        self.path = []

    def _get_opposite_wall(self, wall: int):
        if wall == cell.North:
            return cell.South
        elif wall == cell.South:
            return cell.North
        elif wall == cell.West:
            return cell.East
        else:
            return cell.West
    
    def get_cell(self, x: int, y: int) :
        if x in range(0, self.width) and y in range(0, self.height):
            return self.greed[y][x]
        return None
    

    def get_unvisited_neighbor(self, cell: cell) -> tuple[int, cell]:
        neighbors = []

        direction = [cell.North, cell.East, cell.West, cell.South]
        for dir in direction:
            if dir == cell.North:
                neighbor = self.get_cell(cell.x, cell.y - 1)
            elif dir == cell.West:
                neighbor = self.get_cell(cell.x - 1, cell.y)
            elif dir == cell.East:
                neighbor = self.get_cell(cell.x + 1, cell.y)
            else:
                neighbor = self.get_cell(cell.x, cell.y + 1)
            if neighbor and not neighbor.visited:
                neighbors.append((dir, neighbor))
        return random.choice(neighbors) if neighbors else (None, None)
    
    def generator(self):
        stack = []
        first_cell = random.choice(random.choice(self.greed))
        first_cell.visited = True
        stack.append(first_cell)
        while stack:
            current_cell = stack[-1]
            direction, next = self.get_unvisited_neighbor(current_cell)
            if next and not next.visited:
                current_cell.remove_wall(direction)
                next.remove_wall(self._get_opposite_wall(direction))
                next.visited = True
                stack.append(next)
            else:
                stack.pop()


    def print_maze(self):
    # Top border
        print('+' + '---+' * self.width)
        for y in  range(self.height):
            row1 = '|'
            row2 = '+'
            for x in range(self.width):
                c  = self.greed[y][x]
                row1 += '   '
                if c.has_wall(cell.East):
                    row1 += '|'
                else:
                    row1 += ' '
                
                if c.has_wall(cell.South):
                    row2 += '---+'
                else:
                    row2 += '   +'
            print(row1)
            print(row2)

    def bfs(self):
        from collections import deque
        frontier = deque([self.entry])
        visited = set()
        visited.add(self.entry)
        parent = {self.entry: None}
        moves = [
            (0, -1, cell.North),
            (0, 1, cell.South),
            (1, 0, cell.East),
            (-1, 0, cell.West)
        ]
        while frontier:
            x, y = frontier.popleft()
            if (x, y) == self.exit:
                break
            current_cell = self.greed[y][x]
            for dx, dy, direction in moves:
                nx, ny = dx + x, dy + y
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    if not current_cell.has_wall(direction) and (nx, ny) not in visited:
                        visited.add((nx, ny))
                        parent[(nx, ny)] = (x, y)
                        frontier.append((nx, ny))
        curr = self.exit
        while curr is not None:
            if curr not in parent:
                return []
            self.path.append(curr)
            curr = parent[curr]
        self.path.reverse()
        
    def print_path(self):
        path_set = set(self.path)  # faster lookup

        print('+' + '---+' * self.width)

        for y in range(self.height):
            row1 = '|'
            row2 = '+'

            for x in range(self.width):
                c = self.greed[y][x]

                # Draw path or empty space
                if (x, y) in path_set:
                    row1 += ' * '
                else:
                    row1 += '   '

                # East wall
                if c.has_wall(cell.East):
                    row1 += '|'
                else:
                    row1 += ' '

                # South wall (ONLY depends on walls)
                if c.has_wall(cell.South):
                    row2 += '---+'
                else:
                    row2 += '   +'

            print(row1)
            print(row2)

        
        

ex  = Maze_DFS(8, 8, (0, 0), (7, 7))
ex.generator()
ex.bfs()
ex.print_path()