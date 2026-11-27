---
name: theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/evidence
desc: "Exact reconstruction of the five-term residual on decorated words, its necessary size hypothesis, and the sign and multiplier controls."
tags: []
sources: []
created: 2026-10-24T17:50:00Z
updated: 2026-10-24T17:36:09Z
---

# theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/evidence

[[theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/_index|..]]

[[theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/evidence/main.py|main.py]]: ...

***

The entry point uses exact integers and rational numbers, and the shared
checker. It rebuilds the words at $(t,a,p)=(5,8,4),(41,65,4),(306,485,6)$,
checks the CRT indices, the separated-grid formula against the direct
rotation recurrence, and the odd residual strictly between zero and the
full conductor. The largest checked word has 25704 odd steps. A fourth
base checks failure of the unconditional size assertion. The specified
integer cycles are checked as sign and multiplier controls.

Expected runtime is a few seconds. No search output or reduced denominator
is an input. The infinite theorem rests on the accompanying proof.
