from src.maze import Maze
from src.find_path import FindPath


def test_start_distance() -> None:
    """Test that the starting cell has zero distance."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    finder = FindPath(maze)
    distances = finder.get_distances((0, 0))

    assert distances[(0, 0)] == 0


def test_neighbor_distance() -> None:
    """Test that immediate neighbors have distance one."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    finder = FindPath(maze)
    distances = finder.get_distances((0, 0))

    neighbors = maze.get_neighbors(0, 0)

    assert neighbors

    for neighbor in neighbors:
        assert distances[neighbor] == 1


def test_invalid_position() -> None:
    """Test invalid starting coordinates."""

    maze = Maze(15, 15, 42)
    assert maze.generate()
    finder = FindPath(maze)

    assert finder.get_distances((-1, 0)) == {}
    assert finder.get_distances((0, -1)) == {}
    assert finder.get_distances((15, 0)) == {}
    assert finder.get_distances((0, 15)) == {}


def test_shortest_path() -> None:
    """Test shortest distances in a small open maze."""

    maze = Maze(3, 3, 42)

    maze.grid = [
        [9, 1, 3],
        [8, 0, 2],
        [12, 4, 6]
    ]

    finder = FindPath(maze)
    distances = finder.get_distances((0, 0))

    assert distances[(0, 0)] == 0
    assert distances[(1, 0)] == 1
    assert distances[(1, 1)] == 2
    assert distances[(2, 1)] == 3
    assert distances[(2, 2)] == 4


def test_unreachable_cell() -> None:
    """Test that isolated cells are excluded."""

    maze = Maze(3, 3, 42)

    maze.grid = [
        [9, 5, 3],
        [10, 15, 10],
        [12, 5, 6]
    ]

    finder = FindPath(maze)
    distances = finder.get_distances((0, 0))

    assert (1, 1) not in distances
    assert len(distances) == 8


def test_distance_consistency() -> None:
    """Test distances between neighboring cells."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    finder = FindPath(maze)
    distances = finder.get_distances((0, 0))

    for position, distance in distances.items():
        x, y = position

        for neighbor in maze.get_neighbors(x, y):
            assert neighbor in distances
            assert abs(distances[neighbor] - distance) <= 1
