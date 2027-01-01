*This project has been created as part of the 42 curriculum by muazeem and ekypraio*

# Maze Game

## Description

Guide the orange diamond through ten timed mazes. Clear every regular pellet to advance. Four ghosts chase you through the corridors. Collect a large corner pellet to turn the active ghosts blue for eight seconds. During that time, you can eat them for extra points. Each eaten ghost returns to its corner after five seconds.

Touching a normal ghost or running out of time costs one life. The player and ghosts return to their starting positions and the timer resets. Collected pellets stay gone. Scores and remaining lives carry over between levels. Clear the last maze to win.

## Instructions

Use Python 3.12, GNU Make and a graphical desktop. On WSL, graphical play requires WSLg or another working display server. Place the assigned `mazegenerator-2.1.0-py3-none-any.whl` beside the Makefile. From the repository root on Linux or WSL, create an environment once and install the dependencies.

```bash
python3.12 -m venv ~/maze-env312
source ~/maze-env312/bin/activate
make install
make run
```

If Python 3.12 is available through [uv](https://docs.astral.sh/uv/), you can replace the first command with `uv venv --python 3.12 --seed ~/maze-env312`. In later sessions, activate the existing environment and run `make run`.

The direct launch command is `python3 pac-man.py config.json`. Supply exactly one JSON file. To use another file through Make, run `make run CONFIG=practice.json`.

| Command | Purpose |
| --- | --- |
| `make test` | Run the automated tests in the tests directory |
| `make lint` | Run Flake8 and the required mypy checks |
| `make lint-strict` | Run Flake8 and strict mypy |
| `make debug` | Start pdb. Type `c` to continue or `q` to quit |
| `make clean` | Remove project caches while keeping saved scores |

# Two-person work plan

## Proposed responsibilities

| Area | Lead | Evidence to collect |
| --- | --- | --- |
| Configuration and maze | muazeem | Test comments, missing keys, invalid dimensions, repeated first seed and fresh later seeds. |
| Player, pellets and ghosts | muazeem | Show that walls block movement, pellets are reachable and frightened ghosts flee and respawn. |
| Gameplay in `engine.py` | muazeem | Check collision scoring, timeouts and carried lives across ten levels. |
| Rendering and menus | ekypraio | Check text spacing and document the MLX equivalent of each Pygame operation. |
| Screens and scores in `engine.py` | ekypraio | Save after both outcomes and verify the ranking after restarting. |
| Startup and packaging | ekypraio | Handle display errors, prepare a reproducible build and include launch instructions. |
| Release review | Both | MUAZEEM tests a clean installation. ekypraio checks gameplay. Both confirm the private download and review the README. |

### Controls

Use Up and Down to navigate menus and Enter to select. Use the arrow keys to move. A requested turn stays queued until the route opens. Escape pauses or resumes play. Choose Main Menu while paused to leave the run.

### Evaluation controls

During gameplay, F1 toggles invincibility, F2 advances one level, F3 freezes ghosts and their timers, F4 adds one life, and F5 toggles double player speed. F2 on the last level opens the victory screen. Starting a new game resets the cheats. Scores earned with cheats use the same leaderboard, so use a separate score filename for evaluation.

| Key | Effect during play |
| --- | --- |
| F1 | Toggle invincibility |
| F2 | Advance one level |
| F3 | Freeze or resume ghosts and their timers |
| F4 | Gain one life |
| F5 | Toggle double player speed |

F2 on the last level opens the victory screen. Starting a new game resets the cheats. Scores earned with cheats use the same leaderboard, so use a separate score filename for evaluation.

## Configuration

The root of [config.json](config.json) is a JSON object. Lines whose first non-space character is `#` are ignored. Unknown keys are ignored. Missing or invalid settings produce warnings and use defaults.

| Key | Fallback | Meaning |
| --- | --- | --- |
| `highscore_filename` | `highscore.json` | Score file path. The included configuration explicitly uses `highscores.json` |
| `lives` | 3 | Starting lives |
| `points_per_pacgum` | 10 | Regular pellet |
| `points_per_super_pacgum` | 50 | Corner pellet |
| `points_per_ghost` | 200 | Eaten ghost |
| `seed` | 42 | First maze seed |
| `level_max_time` | 90 | Seconds per level |
| `levels` | Ten square mazes | Ordered objects with integer width and height |

Default side lengths are 15, 15, 16, 16, 17, 17, 18, 18, 19 and 20 cells. Width ranges from 15 to 86 and height from 15 to 61. Invalid dimensions fall back to 15. Short lists are filled to ten levels. Additional valid levels are retained.

## Highscore

After a win or loss, type up to ten ASCII letters, digits or spaces. Backspace edits the name, Enter submits it, and Escape skips saving. Open Highscores to see the ten best results. Earlier entries win ties.

The game loads a JSON list at startup. JSON keeps the small leaderboard readable and requires only the standard library. The game writes a temporary file before replacing the previous list. A missing file starts an empty board. If the file is damaged, back it up and repair or rename it before retrying.

## Maze Generation

The Maze class calls the assigned A-Maze-ing package with the configured dimensions and `perfect=False`. Level one uses the configured seed. Later levels draw fresh random seeds. The package remains unchanged. The local `mazegenerator.pyi` describes its interface for mypy.

Each cell encodes walls using north 1, east 2, south 4 and west 8. The game checks those bits and the destination bounds before allowing movement.

## Implementation

A breadth-first search finds cells reachable from the player. Regular pellets fill eligible corridors, excluding the starting cell and power pellets. A second search calculates distances from the last cell the player reached. The ghosts share this map, selecting shorter routes to chase and longer ones to flee.

The loop measures elapsed time and interpolates positions between cells. Collision checks use the displayed positions. The renderer caches maze walls and redraws moving objects, pellets and bitmap text each frame.

## General Software Architecture

| Module | Responsibility |
| --- | --- |
| `pac-man.py` | Validate the command line, load Config and run Engine |
| `src/engine.py` | Coordinate menus, levels, input, timers, scoring and collisions |
| `src/config.py` | Parse settings and apply defaults |
| `src/maze.py` and `src/find_path.py` | Provide neighbors and shortest distances |
| `src/player.py` and `src/ghost.py` | Track positions, movement and character states |
| `src/pellets.py` | Place and collect pellets |
| `src/renderer.py` and `src/bitmap.py` | Draw screens and supply character patterns |
| `src/highscores.py` | Validate, rank and store scores |

## Project Management

Development proceeded in stages, starting with maze tests and adding movement, rendering, scoring, ghost decisions, menus and persistence. Automated checks and manual play helped identify integration issues. The [project record](project-management/README.md) lists fixes, test evidence and remaining release checks.

## Resources

- [Python deque](https://docs.python.org/3/library/collections.html#collections.deque) for breadth-first search and [JSON](https://docs.python.org/3/library/json.html) for configuration and scores.
- [Pygame documentation](https://www.pygame.org/docs/) for surfaces, keyboard events and display updates.
- [pytest](https://docs.pytest.org/), [Flake8](https://flake8.pycqa.org/) and [mypy](https://mypy.readthedocs.io/) for verification.
- The 42 assignment and the assigned maze generator wheel define the requirements and maze interface.

## AI Usage
We used AI only for understanding purpose which include explanation. we also used it to find the error.
