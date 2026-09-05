# Fractal integration

This directory contains the optional Fractal setup for Collatz research. The
mathematical corpus and its contribution rules work without it: start with the
repository [README](../README.md) and [AGENTS](../AGENTS.md).

Install `plasma-fractal` for campaigns. Before launching, read
[AGENTS](AGENTS.md), the [commissioning guide](manual/commissioning.md), and the
[runbook](manual/runbook.md). Check the actual executable and package
provenance, render the intended template, and inspect the resulting task,
permissions, limits, and required reading before starting work.

| Task                                          | Guide                                                                                                                    |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Select and commission a role                  | [Commissioning](manual/commissioning.md) and [node types](manual/nodes/node_types.md).                                   |
| Operate, pause, resume, integrate, and finish | [Runbook](manual/runbook.md).                                                                                            |
| Keep campaign records private                 | [Runtime and publication](manual/runtime.md).                                                                            |
| Understand the method and nautical language   | [Doctrine](manual/doctrine.md).                                                                                          |
| Change templates and step behavior            | [Node authoring](manual/nodes/node_authoring.md) and [steps](manual/nodes/steps.md).                                     |
| Commission independent verification           | [Verifier procedure](manual/nodes/verify.md), implementing the neutral [verification standard](../wiki/verification.md). |

The [manual](manual/_index.md) is a reference wiki. The [nodes](nodes/)
directory holds the authoritative deployable templates: `crew` for sustained
research, `scout` for surveying approaches, and `steward_verify`,
`steward_kernel`, `steward_compute`, and `steward_general` for bounded
specialist work. A small task can use one leaf; it need not launch a fleet.

Actual missions, filled values, grants, budgets, assignments, messages, and run
logs belong in ignored repository `tmp/`, external storage, or Fractal's private
runtime records. Configure campaigns as local so node branches are not pushed.
The tracked `fractal/` integration is distinct from harness-managed `.fractal/`.
Private node commits are permitted; contributions to `main` and public PR
branches contain durable mathematics, reproducible evidence, reusable code, and
standing guidance. Review both the paths and the meaning of the contribution.
