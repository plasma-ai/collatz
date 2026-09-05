---
name: theory/models_computation/L20_dk_exactly_regular/evidence/verify
desc: |
  Second-route check for L20, preserved from the fresh-context
  adversarial verification round: a complete-DFA rebuild under a
  THIRD comparator semantics (boolean geq-flag against the page's
  relation-state and ceil-halving forms) with its own Moore
  minimization -- even-k minimal counts diffed exactly, the odd-k
  minimal table computed, DFA-vs-oracle exhaustion, the
  threshold-straddling sweep, and the M_c = 1 census extended to
  all k <= 18 including odd. Exit 0 = all six legs green.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L20_dk_exactly_regular/evidence/verify

[[theory/models_computation/L20_dk_exactly_regular/evidence/_index|..]]

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/dk_lib.py|dk_lib.py]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/l20_check.py|l20_check.py]]: ...

[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/run.py|run.py]]: ...

***

**Provenance.** `dk_lib.py` and `l20_check.py` were written by the
fresh-context verifier of the regularity band from the L20 statement
text alone, completed
before any author surface -- _proof.md, evidence code, or outputs --
was opened, and are committed here verbatim. The comparator is a
genuinely third semantics: a boolean geq-flag automaton, against the
page evidence's relation-state form and the proof page's recorded
ceil-halving form. Because minimal complete DFAs are unique up to
isomorphism, the exact agreement of minimal counts from raw machines
that differ (262,148 vs 262,154 states at k = 18 before
minimization) is strong corroboration.

**What it re-establishes.** Leg E: even-k minimal counts 5, 7, 10,
25, 38, 75, 118, 352, 645 exactly. Leg O: the odd-k minimal table
(k = 1..17), whose non-Beatty levels exactly repeat the k-1 size --
the automaton-side corroboration of
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]'s
dip-level law quoted on both Standings. Leg X: DFA against a
definitional orbit oracle, exhaustive per k. Leg S: the verifier's
own threshold-straddling sweep. Leg M: max M_c = 1 for all k <= 18
including odd (the statement claims even k only -- the extension
holds). Leg H: the hand-derived k = 2 five-state machine.

**Running it.** `python3 run.py` (~8 s; exit 0 = green). The wrapper
runs the preserved checker in a scratch cwd; the checker carries its
own exit discipline and mutation modes (`--mutate thresh|cmp|enc`,
all caught in the verification round).
