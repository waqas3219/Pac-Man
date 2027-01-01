# Maze Game development timeline

**42 Pac-Man project · muazeem and ekypraio**

[Technical choices](choices_and_architecture.md) · [Test plan](test_plan.md) · [Risks](risks.md)

The original plan allowed two weeks. The Git history spans 14 calendar days, from 19 December 2026 to 1 January 2027. The table compares the planned sequence with author dates in Git through `ca3b8fa`. A commit records progress on a date, not the time spent on a task.

| Planned window | Goal | Recorded progress |
| --- | --- | --- |
| Days 1–2 | Set up the repository and development tools | 19–20 Dec. Initial files appeared in `4df1fcc`. The Makefile and Python project metadata came later. |
| Days 3–5 | Load settings, generate mazes and store scores | 21–24 Dec. Configuration started in `7283dfd`. Maze movement and parsing were integrated in `1c0732d`. Score storage moved to day 12. |
| Days 6–8 | Implement movement and the game loop | 24–26 Dec. Neighbour lookup landed in `62f955d` and Pygame work began in `5436b90`. Engine integration continued into day 10. |
| Days 9–11 | Complete the interface and prepare packaging | 27–29 Dec. Pellet tests landed in `c946294`, the HUD and progression in `7fdb28b`, and collisions in `cafacc2`. Packaging remained open. |
| Days 12–14 | Test edge cases and prepare the handoff | 30 Dec–1 Jan. Ghost pursuit (`373521d`), pause (`b272639`), scores (`e101638`) and shortcuts (`de1af45`) came together. Build checks followed in `2fd73e2` and documentation in `ca3b8fa`. |

## Review and next milestone

The game reached automated testing within the planned window. The review found a startup error that the 70 passing tests missed. A separate corrected copy passed lint and the same suite. See the [test record](test_plan.md) for reproduction steps.

The next milestone is a build that both partners can reproduce and launch from a private or unlisted download. The uploaded revision does not include that build procedure.

## Proposed handoff

The repository README assigns gameplay and configuration review to **muazeem** and rendering, persistence and packaging review to **ekypraio**. Both partners share integration testing. For the defence, each partner can demonstrate one change and its test using the commits above.
