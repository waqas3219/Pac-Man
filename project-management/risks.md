# Project risks and mitigation

[Timeline](timeline.md) · [Architecture](choices_and_architecture.md) · [Test plan](test_plan.md)

Priorities reflect the potential impact on play or evaluation. The status refers to the uploaded revision `ca3b8fa` unless a separate fix is named.

| Priority | Risk and consequence | Control or next action | Status |
| --- | --- | --- | --- |
| High | An unavailable display produces a traceback before the menu opens. | Catch `pygame.error` at startup. Run the invalid-driver check and `make lint` on the submitted commit. | Fix verified in a separate copy |
| High | A fresh clone can start with old scores. Git contains two records even though the working file is empty. | Stop tracking `highscores.json`, keep its ignore rule and verify a clean clone starts empty. | Open |
| High | The evaluator cannot reproduce a release from the uploaded tree. | Add a root packaging script or spec, bundle the configuration and instructions, then install the private or unlisted download on another machine. | Open |
| High | An unsupported graphics call could violate the MLX equivalence requirement. | Map display, surface, pixel and event operations to the available MLX API. Review any unmatched call before release. | Open |
| High | Documentation may be missing from the evaluated commit. | Commit the management files, check the root README link in a fresh clone and rehearse a one-minute tour. | Verify after integration |
| Medium | A generator update could change the wall representation or break movement. | Keep the assigned 2.1.0 wheel unchanged. Reinstall it and repeat boundary, neighbour and seed tests. | Uploaded wheel matched the supplied file |
| Medium | Invalid settings or damaged score files could prevent startup or erase scores. | Validate config values, reject malformed score entries, report write failures and replace the score file only after a temporary write succeeds. | Automated cases passed |
| Medium | Larger mazes may be too difficult within 90 seconds. | Play the final 19×19 and 20×20 levels without cheats. Record completion times and remaining lives. | Manual check open |
| Medium | The development environment may lack a compatible Pygame wheel. | Use the tested Python 3.12 environment and Pygame 2.6.1. Verify installation on the target machine. | Development setup verified |

## Review ownership

Under the proposed team split, muazeem checks maze behaviour, settings and level timing. Ekypraio checks rendering, score storage and packaging. Both partners review the clean clone and record remaining failures in the [test plan](test_plan.md).
