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
        self.greed = [[cell(x, y) for x in range(width)] for y in range(height)]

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
    

    def get_unvisited_neighbor(self, cell: cell) -> tuple:
        neighbor = []

        direction = [cell.North, cell.East, cell.West, cell.South]
        # for dir in direction:
        #     if dir == cell.North:
        #         pass
        #     elif dir == cell.West:
        #         pass
        #     elif if dir == cell.:
        #         pass
        #     elif 