---
name: theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope
desc: Independent five-leg harness preserved for L619 -- leg1_mechanism.py re-derives the budget mechanism, leg2_swap_rmin.py the adjacent-swap exact tail minimum, leg3_caps_chain.py the cap chain, leg4_closure_exclusion.py the class-exclusion conclusion, and leg5_author_run.py re-runs the frozen author evidence; run_all.py requires every real leg to pass and every planted control to flip.
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/_index|..]]

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope/README|README]]: Rerun instructions and leg inventory for the batch subject-5 harness preserved for L619.

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope/leg1_mechanism.py|leg1_mechanism.py]]: ...

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope/leg2_swap_rmin.py|leg2_swap_rmin.py]]: ...

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope/leg3_caps_chain.py|leg3_caps_chain.py]]: ...

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope/leg4_closure_exclusion.py|leg4_closure_exclusion.py]]: ...

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope/leg5_author_run.py|leg5_author_run.py]]: ...

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/corner_rescope/run_all.py|run_all.py]]: ...

***

The independent harness preserved for L619's corner re-verification.
Four mathematical legs re-derive the budget mechanism, the
adjacent-swap exact tail minimum, the cap chain, and the
class-exclusion conclusion without author code; leg 5 re-runs the
frozen author evidence. run_all.py executes every real leg and requires
every planted control to flip; README carries the rerun contract.

`leg5_author_run.py` reproduces the author evidence and ledger row as they
stood on 2026-07-30 (its row pattern has no Lean column); it is declared
historical and is not rerun, so `run_all.py`, which starts it, no longer
passes as a whole on the current tree.
