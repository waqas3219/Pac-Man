import pytest
from src.maze import Maze
from src.player import Player

def test_no_valid_spawn() -> None:
    """Test a maze without accessible cells."""
    maze = Maze(15, 15, 42)

    maze.grid = [[15] * 15 for _ in range(15)]

    with pytest.raises(ValueError):
        Player(maze)


def test_player_initialization() -> None:
    """Test player initialization."""
    maze = Maze(15, 15, 42)
    assert maze.generate()

    player = Player(maze)

    assert player.maze is maze
    assert player.direction is None
    assert player.next_direction is None
    assert player.is_valid_spawn(player.x, player.y)

def test_invalid_spawn() -> None:
    """Test invalid spawn coordinates."""
    maze = Maze(15, 15, 42)
    assert maze.generate()

    player = Player(maze)

    assert not player.is_valid_spawn(-1, 0)
    assert not player.is_valid_spawn(0, -1)
    assert not player.is_valid_spawn(15, 0)
    assert not player.is_valid_spawn(0, 15)

def test_blocked_center() -> None:
    """Test fallback when the maze center is blocked."""
    maze = Maze(15, 15, 42)
    assert maze.generate()

    maze.grid[7][7] = 15

    player = Player(maze)

    assert (player.x, player.y) != (7, 7)
    assert player.is_valid_spawn(player.x, player.y)