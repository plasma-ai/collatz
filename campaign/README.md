# Campaign

Campaign holds the stations and guides for sustained Collatz research using
Fractal. [Fractal](https://github.com/plasma-ai/fractal) is an
agent-orchestration harness: it launches a station as a node, an autonomous
agent loop in its own worktree that can spawn bounded children, and it is
installed separately from the repository's uv environment. The mathematical
corpus works without it; begin with the repository [README](../README.md) and
[AGENTS](../AGENTS.md) for the shared contribution rules.

[Stations](stations/README.md) are reusable role templates. A launched instance
is a **node** with its own private commission and resources. The seven stations
are admiral for research direction and integration, scout for discovering
routes, crew for sustained attacks, surveyor for commissioned independent
examination or grading, shipwright for faithful Lean construction, engineer for
computational instruments and execution, and librarian for source holdings,
digests, and canonical extractions. A launch keeps its station's core steps and
composes any optional modules by their keep-when tests. Surveyor and librarian
have no optional modules. Librarian's five-step author chain delivers a frozen
candidate for a separate parent-commissioned focused Surveyor fidelity pass and
bounded repair before intake. A small research assignment can use one crew leaf.
Supporting code can stay with the worker who owns the result.

Read [Campaign AGENTS](AGENTS.md), then follow
[commissioning](guides/commissioning.md): supply the problem and authority,
compose the chain, verify compatible tooling, render the station, inspect the
actual inputs and limits, and start with supervision ready. Continue through
[operations](guides/operations.md) and the [runtime boundary](guides/runtime.md)
to integrate a useful result.

| Task                                                     | Guide                                                                        |
| -------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Choose a role, compose the chain, or launch a node       | [Stations](guides/stations.md) and [commissioning](guides/commissioning.md). |
| Compose the smallest child that does the job             | [Children](guides/children.md).                                              |
| Sustain an attack, find a route, or plan useful probes   | [Research](guides/research.md) and [principles](guides/principles.md).       |
| Supervise, pause, continue, or finish                    | [Operations](guides/operations.md).                                          |
| Preserve mathematics and keep run records private        | [Runtime and integration](guides/runtime.md).                                |
| Change station behavior or a deployed node               | [Templates](guides/templates.md).                                            |
| Validate a settled configuration before substantial work | [Readiness](guides/readiness.md).                                            |
| Commission or grade a warranted independent audit        | [Verification](guides/verification.md).                                      |
| Operate an unattended campaign from a fresh clone        | [Captain](guides/captain.md).                                                |
| Read a converted paper and its renderings during a run   | [Sources](guides/sources.md).                                                |

The [guides](guides/_index.md) are a reference wiki; the station sources own
deployed behavior. Shared research guidance lives in root [AGENTS](../AGENTS.md)
and the [repository guidance](../docs/_index.md). Stations retain each harness's
native instructions and explicitly direct owners and advisers to the applicable
repository documents. [Research](guides/research.md) applies the shared method
to station work.

The reusable [station validator](scripts/validate_stations.py) exercises
deployment and dispatch without model calls; the readiness guide explains its
external fixtures and the separate runtime and live checks.

Actual assignments, grants, filled values, budgets, messages, and checkpoints
stay in ignored `tmp/` or private runtime storage. Configure local operation
before launching; node branches may retain private commits. Public contributions
preserve useful mathematics, exact evidence, reusable code, and timeless
guidance so a fresh contributor can continue without recovering an old run.
