from src.maze import Maze
from src.player import Player
from src.pellets import Pellets


def create_pellets() -> Pellets:
    """Create a maze, player and pellets for testing."""
    maze = Maze(15, 15, 42)

    assert maze.generate()

    player = Player(maze)
    pellets = Pellets(maze, (player.x, player.y))
    pellets.generate()

    return pellets


def test_generation() -> None:
    """Test pellet generation."""
    pellets = create_pellets()

    assert len(pellets.regular) > 0
    assert len(pellets.power) == 4


def test_spawn_empty() -> None:
    """Test that the player starts on an empty cell."""
    pellets = create_pellets()

    assert pellets.spawn not in pellets.regular
    assert pellets.spawn not in pellets.power


def test_no_overlap() -> None:
    """Test that pellet types never overlap."""
    pellets = create_pellets()

    assert pellets.regular.isdisjoint(pellets.power)


def test_power_corners() -> None:
    """Test that power pellets occupy reachable corners."""
    pellets = create_pellets()

    assert pellets.power == (
        pellets.get_corners() & pellets.get_reachable()
    ) - {pellets.spawn}


def test_collect_regular() -> None:
    """Test collecting a regular pellet."""
    pellets = create_pellets()

    position = next(iter(pellets.regular))
    before = pellets.remaining()

    assert pellets.collect(*position) == "regular"
    assert position not in pellets.regular
    assert pellets.remaining() == before - 1


def test_collect_power() -> None:
    """Test collecting a power pellet."""
    pellets = create_pellets()

    position = next(iter(pellets.power))
    before = pellets.remaining()

    assert pellets.collect(*position) == "power"
    assert position not in pellets.power
    assert pellets.remaining() == before - 1


def test_collect_twice() -> None:
    """Test that a pellet cannot be collected twice."""
    pellets = create_pellets()

    position = next(iter(pellets.regular))
    
    assert pellets.collect(*position) == "regular"    
    assert pellets.collect(*position) is None


def test_complete() -> None:
    """Test level completion after collecting regular pellets."""
    pellets = create_pellets()

    assert not pellets.is_complete()

    for position in pellets.regular.copy():
        pellets.collect(*position)

    assert pellets.is_complete()
