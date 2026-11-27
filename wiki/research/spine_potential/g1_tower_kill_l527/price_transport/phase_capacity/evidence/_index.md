---
name: research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/evidence
desc: A fully specified twenty-anchor integer checks coherent phases, exact source slack, and finite soft sums.
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:42:33Z
---

# research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/evidence

[[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/evidence/main.py
```

The default run constructs the 10801-bit source from the complete
parity word, verifies its orbit to time 93450 and its 1,2 tail, and checks
all twenty global pd anchors and minimum depth 307 through the last
selected exit. It scans the declared finite source cap 0 through 9752
and tests coherent terminal phases 0,1,4,17 with exact rational energies.
The soft comparison uses theta=100, source cap 9752 and target cap zero;
integer power bounds suffice, so no floating-point logarithms occur.
This does not certify an infinite low-price maximum or soft sum, and the
terminating fixture does not refute eventual H1 drift with a fixed
initial-source payment. Runtime is a few seconds.

All inputs are constructed deterministically in the retained program.
It uses exact integers and rational arithmetic, has no external data
dependency, writes no result files, and remains effective under Python -O.
