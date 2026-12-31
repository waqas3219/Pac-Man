from src.maze import Maze, NORTH, EAST, SOUTH, WEST
from src.ghost import Ghost
from src.find_path import FindPath


def test_ghost_initialization() -> None:
    """Test ghost initialization."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    assert ghost.x == 0
    assert ghost.y == 0
    assert ghost.direction is None
    assert ghost.move_timer == 0.0


def test_ghost_reset() -> None:
    """Test resetting ghost position."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    ghost.x = 5
    ghost.y = 6
    ghost.direction = EAST
    ghost.move_timer = 0.15

    ghost.reset()

    assert ghost.x == 0
    assert ghost.y == 0
    assert ghost.previous_x == 0
    assert ghost.previous_y == 0
    assert ghost.direction is None
    assert ghost.move_timer == 0.0


def test_get_possible_moves() -> None:
    """Test available movement directions."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    available = ghost.get_possible_moves()

    assert NORTH not in available
    assert WEST not in available
    assert EAST in available
    assert SOUTH in available


def test_choose_direction() -> None:
    """Test that the ghost chooses a valid direction."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    direction = ghost.choose_direction()

    assert direction in ghost.get_possible_moves()


def test_avoid_reverse() -> None:
    """Test that the ghost avoids reversing when possible."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    ghost.direction = WEST

    assert ghost.choose_direction() == SOUTH


def test_ghost_move() -> None:
    """Test that the ghost moves to a reachable cell."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    neighbors = maze.get_neighbors(0, 0)

    assert ghost.move()

    assert (ghost.x, ghost.y) in neighbors
    assert ghost.previous_x == 0
    assert ghost.previous_y == 0


def test_render_position() -> None:
    """Test interpolated ghost coordinates."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    ghost.previous_x = 2
    ghost.previous_y = 3

    ghost.x = 3
    ghost.y = 3

    ghost.move_timer = 0.15

    render_x, render_y = ghost.get_render_position()

    assert render_x == 2.5
    assert render_y == 3.0


def test_ghost_update() -> None:
    """Test automatic ghost movement."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    ghost.update(0.1)

    assert ghost.direction is not None
    assert ghost.move_timer > 0
    assert (ghost.x, ghost.y) in maze.get_neighbors(0, 0)


def test_ghost_frighten() -> None:
    """Test activating frightened mode."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    ghost.frighten()

    assert ghost.state == "frightened"
    assert ghost.frightened_timer == ghost.frightened_duration


def test_frightened_expiration() -> None:
    """Test returning to normal after frightened mode."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    ghost.frighten()
    ghost.update(ghost.frightened_duration)

    assert ghost.state == "normal"
    assert ghost.frightened_timer == 0.0


def test_eat_ghost() -> None:
    """Test eating a frightened ghost."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    ghost.frighten()
    ghost.eat()

    assert ghost.state == "eaten"
    assert ghost.respawn_timer == ghost.respawn_duration
    assert ghost.frightened_timer == 0.0


def test_ghost_respawn() -> None:
    """Test respawning after being eaten."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    ghost.x = 5
    ghost.y = 6

    ghost.frighten()
    ghost.eat()
    ghost.update(ghost.respawn_duration)

    assert ghost.state == "normal"
    assert ghost.x == ghost.spawn_x
    assert ghost.y == ghost.spawn_y
    assert ghost.respawn_timer == 0.0


def test_chase_player() -> None:
    """Test that the ghost chooses the shortest route."""

    maze = Maze(3, 3, 42)

    maze.grid = [
        [9, 1, 3],
        [8, 0, 2],
        [12, 4, 6]
    ]

    ghost = Ghost(maze, (1, 1), (150, 100, 255))

    finder = FindPath(maze)
    distances = finder.get_distances((2, 1))

    assert ghost.chase_player(distances) == EAST


def test_flee_player() -> None:
    """Test that the ghost moves away from the player."""

    maze = Maze(3, 3, 42)

    maze.grid = [
        [9, 5, 3],
        [12, 5, 6],
        [15, 15, 15]
    ]

    ghost = Ghost(maze, (1, 0), (150, 100, 255))

    finder = FindPath(maze)
    distances = finder.get_distances((2, 0))

    assert ghost.flee_player(distances) == WEST


def test_normal_ghost_decision() -> None:
    """Test chasing behaviour in the normal state."""

    maze = Maze(3, 3, 42)

    maze.grid = [
        [9, 1, 3],
        [8, 0, 2],
        [12, 4, 6]
    ]

    ghost = Ghost(maze, (1, 1), (150, 100, 255))

    finder = FindPath(maze)
    ghost.distances = finder.get_distances((2, 1))

    assert ghost.choose_direction() == EAST


def test_frightened_ghost_decision() -> None:
    """Test fleeing behaviour in the frightened state."""

    maze = Maze(3, 3, 42)

    maze.grid = [
        [9, 5, 3],
        [12, 5, 6],
        [15, 15, 15]
    ]

    ghost = Ghost(maze, (1, 0), (150, 100, 255))

    finder = FindPath(maze)
    ghost.distances = finder.get_distances((2, 0))

    ghost.frighten()

    assert ghost.choose_direction() == WEST


def test_eaten_ghost_decision() -> None:
    """Test that an eaten ghost cannot choose a direction."""

    maze = Maze(15, 15, 42)
    assert maze.generate()

    ghost = Ghost(maze, (0, 0), (150, 100, 255))

    ghost.frighten()
    ghost.eat()

    assert ghost.choose_direction() is None
