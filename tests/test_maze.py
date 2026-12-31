from src.maze import Maze, NORTH, EAST, SOUTH, WEST


def test_generation() -> None:
    """Test maze generation."""
    maze = Maze(15, 15, 42)

    assert maze.generate()
    assert len(maze.grid) == 15
    assert len(maze.grid[0]) == 15


def test_boundaries() -> None:
    """Test maze coordinate boundaries."""
    maze = Maze(20, 15, 42)

    assert maze.generate()
    assert maze.is_valid_cell(19, 14)
    assert not maze.is_valid_cell(20, 14)
    assert not maze.is_valid_cell(0, 15)
    assert not maze.is_valid_cell(-1, 0)


def test_walls() -> None:
    """Test wall detection."""
    maze = Maze(15, 15, 42)

    assert maze.generate()
    assert maze.has_wall(0, 0, NORTH)
    assert maze.has_wall(0, 0, WEST)
    assert not maze.has_wall(0, 0, EAST)
    assert not maze.has_wall(0, 0, SOUTH)


def test_movement() -> None:
    """Test movement through maze corridors."""
    maze = Maze(15, 15, 42)

    assert maze.generate()
    assert not maze.can_move(0, 0, NORTH)
    assert not maze.can_move(0, 0, WEST)
    assert maze.can_move(0, 0, EAST)
    assert maze.can_move(0, 0, SOUTH)


def test_neighbors() -> None:
    """Test reachable neighboring cells."""
    maze = Maze(15, 15, 42)

    assert maze.generate()
    assert set(maze.get_neighbors(0, 0)) == {(1, 0), (0, 1)}
