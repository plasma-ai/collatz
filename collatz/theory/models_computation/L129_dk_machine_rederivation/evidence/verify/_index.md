---
name: theory/models_computation/L129_dk_machine_rederivation/evidence/verify
desc: |
  Second-route check for L129, preserved from the fresh-context
  adversarial verification round: a THIRD minimal-DFA construction
  (residual-descriptor consing — per-class trichotomy folded to a
  two-integer tail descriptor, a Moore-minimized descriptor tail
  system, bottom-up consing of the prefix layers, a final
  cross-system Moore pass) matching all recorded minimal complete
  sizes, with a semantic oracle, the b = -1 piece census, and a
  sabotage control. Exit 0 = green (~5 s).
tags: []
sources: []
created: 2026-07-23T22:35:47Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L129_dk_machine_rederivation/evidence/verify

[[theory/models_computation/L129_dk_machine_rederivation/evidence/_index|..]]

[[theory/models_computation/L129_dk_machine_rederivation/evidence/verify/l129_dfa.py|l129_dfa.py]]: ...

[[theory/models_computation/L129_dk_machine_rederivation/evidence/verify/run.py|run.py]]: ...

***

**Provenance.** `l129_dfa.py`
was written by the fresh-context verifier of the carry band from the
L129 statement text alone, written before its _proof.md or evidence was
read, and is committed here verbatim. It is structurally different
from both constructions the page commits (threshold-fold and
event-union): the trichotomy per class folds to a two-integer tail
descriptor A_s = [0, P] cup [T, inf) over the high part, descriptors
drive a closed finite Moore-minimized tail system, the acyclic
prefix layers cons bottom-up, and a final cross-system Moore pass
catches prefix-versus-tail merges. Its minimal complete sizes match
the statement's tables on all 42 (rig, k) cells, including the nine
even-k DP values 5 through 645.

**Running it.** `python3 run.py` (~5 s; exact integer arithmetic):
runs the preserved checker in a scratch directory and gates on the
nine even-k DP diffs, the exact (3, -1) and (5, +1) statement
tables, the trichotomy first-witness piece, and the sabotage
control — the preserved script prints its diffs but does not gate its
own summary, so the wrapper supplies the gate.
