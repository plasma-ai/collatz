# surveyor

Independently examine a precisely scoped frozen subject or grade a separate
review. Choose surveyor for a commissioned focused decision review,
whole-statement tier audit, kernel fidelity examination, or eligible independent
grading. An internal challenge in an author's research loop does not substitute
for this isolation. Review is commissioned when pivotal uncertainty threatens
substantial wasted effort, not automatically on sharing, reuse, gap closure, or
completion.

Supply one `commission` string in a private TOML values file. See
[station inputs](../README.md), [role selection](../../guides/stations.md), and
[commissioning](../../guides/commissioning.md). The commission supplies the
actual target, scope, resources, delegation and commit authority, and required
result. It is not a reusable template default.

The complete chain is:

| Ordered file | Model and context |
| --- | --- |
| `00-PREPARE.md` | Inherited Codex / gpt-6-astra / max, continuous |
| `01-PLAN.md` | Inherited Astra, same isolated continuous context |
| `02-EXAMINE.md` | Inherited Astra, same isolated continuous context |
| `03-REPORT.md` | Inherited Astra, same isolated continuous context |
| `04-COMMIT.md` | Inherited Astra, same isolated continuous context |

Every step inherits the node route; a whole-node Sol override therefore applies
to the full examination. PLAN designs the reviewer's attacks in the same
isolated context. There is no author-side Fable adviser or detached challenge.
The preset disables sync and sets every child limit to zero; the surveyor does
not launch children. Neither a separate model nor a station name establishes
eligibility for independent verification.

Read the full [neutral verification contract](../../../wiki/verification.md)
and [Fractal isolation procedure](../../guides/verification.md). In addition to
the ordinary authorized commissioning command, an audit needs these explicit
flags, with `COMMIT` replaced by its actual frozen subject revision:

```sh
--pin=COMMIT --blind --sealed --no-sync \
--max-depth=0 --max-children=0 --max-descendants=0
```

Compare the resolved pin with the commission's literal subject revision.
PREPARE checks the exact frozen extraction, actual isolation, permitted inputs,
and recovery state. It does not read ordinary messages or merge upstream.
Current dependency standing is read only through the narrow commissioned
channel at verdict filing. Missing authority or excluded exposure is not cured
by broadening the read set; consumed contamination requires a fresh reviewer.

The default delivery is a complete frozen private report and keeper evidence
package, ready for the parent to preserve unchanged in its durable home. The
reviewer does not grade their own report or promote their own work. A grading
commission requires a separate eligible grader and its own frozen report
subject. Project commits and the full gate are allowed only when their reads
and writes lie inside explicit authority; otherwise COMMIT checks and delivers
the permitted private package. The parent handles adoption and repository gates.

## Supported pruning

Apply the task-appropriate exclusions below before launch or at a fully stopped
boundary, then inspect the full deployed inventory. These exact, repeatable
`--exclude` arguments append to the ordinary `fractal node init` command and
its isolation flags. No downstream prompt rewriting or pasted workflow duties
in the commission is needed. Retain PREPARE and COMMIT, plus all NODE, config,
agent, and hook surfaces. Pruning does not shorten the applicable report or
independence contract; these recipes do not promise arbitrary subset support.

| Remove | Remove when |
| --- | --- |
| `steps/01-PLAN.md` | The narrow subject or supplied attack question lets EXAMINE choose attacks directly. |
| `steps/03-REPORT.md` | EXAMINE can develop and check the complete report as part of its examination. |

A narrow examination retains `PREPARE → EXAMINE → COMMIT`. EXAMINE selects its
attacks and owns the complete report; COMMIT checks the full delivered package:

```sh
--exclude=steps/01-PLAN.md \
--exclude=steps/03-REPORT.md
```

A supplied attack question with a separate report pass retains
`PREPARE → EXAMINE → REPORT → COMMIT`:

```sh
--exclude=steps/01-PLAN.md
```

An examination needing attack design but able to write its report during that
work retains `PREPARE → PLAN → EXAMINE → COMMIT`:

```sh
--exclude=steps/03-REPORT.md
```

No removed stage owes a new artifact. EXAMINE always owns the scientific
examination and complete report, and COMMIT always checks the actual final
package. A valid negative finding or void grading can satisfy the commission;
missing inputs, incomplete coverage, or contaminated context cannot. The
parent or operator observes actual completion and preserves unresolved handoff
obligations. Runtime completion, a saved fragment, or a force-save does not
establish an accepted audit or durable adoption.
