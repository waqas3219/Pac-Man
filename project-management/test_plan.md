# Test plan and review results

[Timeline](timeline.md) · [Architecture](choices_and_architecture.md) · [Risks](risks.md)

## Recorded results

The review used Python 3.12.14 and Pygame 2.6.1. Automated display checks used SDL's dummy video driver. The corrected copy was tested separately from Git revision `ca3b8fa`.

| Check | Uploaded revision | Corrected review copy |
| --- | --- | --- |
| `make test` | 70 passed | 70 passed |
| `make lint` | Flake8 passed. Mypy rejected the exception handler at `pac-man.py:30`. | Both passed across 30 Python files |
| Unavailable display | Traceback while catching the Pygame module | Catches `pygame.error` and prints a readable error |
| Missing, extra or non-JSON argument | Usage or extension message | Repeat on the submitted revision |

## Repeat from the repository root

Use an activated Python 3.12 environment with the assigned wheel beside the Makefile. Run these commands on Linux or WSL.

```bash
make install
make clean
make lint
SDL_VIDEODRIVER=dummy make test
python3 pac-man.py
python3 pac-man.py config.json extra
python3 pac-man.py settings.txt
SDL_VIDEODRIVER=invalid python3 pac-man.py config.json
```

The last four commands should print clear messages without a traceback. The invalid driver applies only to that command. The optional stricter check is `make lint-strict`.

| Test files under `tests/` | Main checks |
| --- | --- |
| `test_config.py`, `test_maze.py` | Comment lines, invalid settings, dimensions, boundaries and open corridors |
| `test_player.py`, `test_pellets.py` | Spawn, movement, reachable cells and collection |
| `test_find_path.py`, `test_ghost.py` | Corridor distances, chase, flight and respawn |
| `test_cheats.py`, `test_levels.py` | Shortcuts, seed selection and score/life carry-over |
| `test_engine_results.py`, `test_highscores.py` | End screens, saving, reopening, top ten and file errors |

## Manual checks for the release

Use a copy of `config.json` called `review.json`. Set `highscore_filename` to an unused file such as `review-scores.json`. Run `make run CONFIG=review.json`. Keep the same file for the restart check.

- [ ] Start twice. Confirm the same first layout, four corner ghosts, four power pellets and a central player. Check the score, lives, level and time.
- [ ] Try a blocked turn, then an open corridor. A regular pellet adds 10 points once. A corner pellet adds 50 and turns active ghosts blue for eight seconds.
- [ ] Pause during the effect. Both timers should resume where they stopped. Eating a blue ghost adds 200 points. It returns after five seconds of active play.
- [ ] Touch a normal ghost and let the timer expire on separate lives. Verify one life is lost each time and collected pellets stay gone.
- [ ] Test F1 invincibility, F2 level skip, F3 ghost freeze, F4 extra life and F5 double speed. Start a new game and check that cheats reset.
- [ ] Save a loss and a victory under different names. Quit and reopen with the same configuration. Both scores should appear in descending order.
- [ ] Complete later levels without shortcuts to check the time limit. Automated progression tests simulate cleared levels.
- [ ] Rebuild and launch the downloaded package on a clean machine. Verify the bundled instructions, settings and score saving.

For each failure, record the commit, configuration, steps, expected result and observed result before retesting.
