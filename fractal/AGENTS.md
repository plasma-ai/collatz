# Fractal agent guidance

These instructions apply to operating or maintaining this repository's optional
Fractal integration. Every deployed template explicitly directs its agent here,
including agents whose work is elsewhere in the repository.

Read the root [AGENTS](../AGENTS.md), [corpus anatomy](../wiki/anatomy.md), and
[verification standard](../wiki/verification.md). Those pages own the shared
rules. Read the [commissioning guide](manual/commissioning.md),
[runbook](manual/runbook.md), and [runtime boundary](manual/runtime.md) before
operating a campaign; read [node authoring](manual/nodes/node_authoring.md)
before changing a template.

1. A reusable template is not a grant of authority. Supply the actual task,
   permissible actions, scope, resource limits, and completion conditions as
   private run inputs. Existing authorization remains applicable to its task; a
   fresh clone inherits no historical campaign mandate.
2. Configure local operation before spawning. Keep node branches and their
   histories private. Review integration into `main`; neither an ignore rule nor
   the normal runtime-path filter detects run diaries hidden in prose.
3. Keep run state in ignored scratch or private runtime storage. The manual
   contains reusable procedures and inert examples, never a live orders page,
   balance, queue, assignment, or chronological run record.
4. Preserve mathematical results and verification warrants in their corpus
   homes. A report's exact subject, independent reasoning, verdict, substantive
   independence facts, and accepted grading are durable evidence. Raw command
   logs, inbox histories, prices, and administration are private.
5. The source of deployable behavior is `nodes/`; the manual explains it. Render
   Jinja templates through the supported workflow, inspect the deployed files,
   and validate source, includes, values, paths, and required reading.
   Explanatory excerpts may remain in the manual, clearly identified as
   reference material; the template remains the single source of deployed text.
6. A verifier's isolation implements the neutral verification standard. An
   author's own loop review never promotes that author's claim, regardless of
   model switching or the number of internal attacks.
7. Screen contributions before integration. Fractal bookkeeping exclusions
   require explicit `--exclude-prefix .fractal/` with `tools screen`; an
   exclusion is not permission to publish the excluded files. Check the final
   contribution and all relevant repository gates.
8. On interruption or completion, record recovery and handoff details privately.
   Integrate only internally consistent durable work with honest mathematical
   limits. A new contributor must not clear a predecessor's run before working.
