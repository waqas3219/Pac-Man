import pytest
from src.maze import Maze
from src.player import Player
from src.maze import Maze, NORTH, EAST, SOUTH, WEST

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

def test_request_direction() -> None:
    """Test requesting a movement direction."""
    maze = Maze(15, 15, 42)
    assert maze.generate()

    player = Player(maze)
    player.request_direction(EAST)

    assert player.next_direction == EAST

def test_move_without_direction() -> None:
    """Test movement without a requested direction."""
    maze = Maze(15, 15, 42)
    assert maze.generate()

    player = Player(maze)
    position = (player.x, player.y)

    assert not player.move()
    assert (player.x, player.y) == position

def test_successful_movement() -> None:
    """Test movement through an open corridor."""
    maze = Maze(15, 15, 42)
    assert maze.generate()

    player = Player(maze)

    player.x = 0
    player.y = 0

    player.request_direction(EAST)

    assert player.x == 1
    assert player.y == 0
    assert player.direction == EAST
    assert player.next_direction is None

def test_blocked_movement() -> None:
    """Test that the player cannot cross walls."""
    maze = Maze(15, 15, 42)
    assert maze.generate()

    player = Player(maze)

    player.x = 0
    player.y = 0

    player.request_direction(NORTH)

    assert not player.move()
    assert player.x == 0
    assert player.y == 0

def test_invalid_direction() -> None:
    """Test rejection of invalid directions."""
    maze = Maze(15, 15, 42)
    assert maze.generate()

    player = Player(maze)
    player.request_direction(999)

    assert player.next_direction is None
    assert not player.move()

def test_player_update() -> None:
    """Test time-based movement and interpolation."""
    maze = Maze(15, 15, 42)
    assert maze.generate()

    player = Player(maze)

    player.x = 0
    player.y = 0
    player.previous_x = 0
    player.previous_y = 0

    player.request_direction(EAST)

    # Movement starts immediately.
    assert player.x == 1
    assert player.y == 0

    # Check the initial visible position.
    assert player.get_render_position() == pytest.approx((0.0, 0.0))

    # Halfway through the first movement.
    player.update(0.1)

    assert player.x == 1
    assert player.get_render_position() == pytest.approx((0.5, 0.0))

    # Complete the first movement.
    player.update(0.1)

    assert player.x == 2
    assert player.get_render_position() == pytest.approx((1.0, 0.0))

def test_player_reset() -> None:
    """Test player reset after losing a life."""
    maze = Maze(15, 15, 42)

    assert maze.generate()

    player = Player(maze)

    spawn_x = player.spawn_x
    spawn_y = player.spawn_y

    # Simulate movement
    player.x = 2
    player.y = 3
    player.previous_x = 1
    player.previous_y = 3
    player.direction = EAST
    player.next_direction = NORTH
    player.move_timer = 0.15

    player.reset()

    assert player.x == spawn_x
    assert player.y == spawn_y

    assert player.previous_x == spawn_x
    assert player.previous_y == spawn_y

    assert player.direction is None
    assert player.next_direction is None
    assert player.move_timer == 0.0