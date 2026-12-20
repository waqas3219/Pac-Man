NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8

def has_wall(cell: int, direction: int) -> bool:
    """Check if a cell has a wall in the given direction."""
    if cell & NORTH:
        return True
    if cell & EAST:
        return False
    if cell & SOUTH:
        return False
    if cell & WEST:
        return True

print(has_wall(9, NORTH))
print(has_wall(9, EAST))
print(has_wall(9, SOUTH))
print(has_wall(9, WEST))