# Technical choices and architecture

[Timeline](timeline.md) · [Test plan](test_plan.md) · [Risks](risks.md)

## From startup to one frame

1. `pac-man.py` expects one JSON filename. `Config` reads it and supplies validated settings to `Engine`.
2. `Engine` creates the display and loads the leaderboard. Starting a game creates a maze, a player, two sets of pellets and four ghosts.
3. The loop handles keyboard events, advances the active game using elapsed time and draws the current screen. During a pause the game clock and movement stop.
4. A win or loss opens the name-entry screen. Saving writes the score and returns to the menu.

## Why the movement rules live in Maze

`src/maze.py` calls the assigned `MazeGenerator` with the level dimensions, seed and `perfect=False`. It reads the integer grid from `generator.maze`. A fixed first seed makes movement tests repeatable. Later levels use fresh seeds for variety.

Both `Player` and `Ghost` use the same `Maze` instance. Its `can_move()` checks the wall and destination bounds. Separate classes let the player queue turns while ghosts choose their own direction.

Each cell stores north, east, south and west walls as bits 1, 2, 4 and 8. For example, 9 combines north and west. The east and south exits are open if the destination is inside the grid.

## Two uses of breadth-first search

- **Pellet placement.** `src/pellets.py` starts at the player spawn and follows open corridors. Reachable corners receive power pellets. Other reachable cells receive regular pellets, excluding the spawn. Clearing the regular set completes a level.
- **Ghost decisions.** `src/find_path.py` computes distances along corridors. All four ghosts share the distance map. They prefer shorter routes when chasing and longer routes when frightened. Counting corridor steps accounts for walls that straight-line distance would miss.

## Drawing and timing

Python 3.12 and Pygame 2.6.1 are the tested combination. `Renderer` caches static walls on a surface and draws pellets, characters and the HUD each frame. `src/bitmap.py` stores the text patterns. The renderer draws pixels directly. The MLX equivalence review remains open.

The player normally takes 0.2 seconds per cell and ghosts take 0.3 seconds. Interpolation gives positions between cells for drawing and collisions. Pellet collection uses the cells actually reached, so an item stays visible until arrival.

## Configuration and scores

`src/config.py` skips whole lines beginning with `#` after whitespace. It ignores unknown keys and warns when replacing invalid values. The supplied configuration starts with three lives, ten levels and 90 seconds per level.

`src/highscores.py` keeps the ten highest scores in JSON. A small local file makes the ranking easy to inspect. Names allow up to ten ASCII letters, digits or spaces. A temporary file is written before replacing the old leaderboard. The supplied configuration uses `highscores.json`, while the fallback is `highscore.json`.
