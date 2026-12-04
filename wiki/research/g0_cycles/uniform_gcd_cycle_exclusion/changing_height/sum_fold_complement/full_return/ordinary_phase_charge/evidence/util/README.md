# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/ordinary_phase_charge/evidence/util

Exact source reconstruction, return-graph replay, ordinary pair checks and H31 arithmetic.

`return_balance.py` implements complete numerator and return identities and
replays the retained graph. `complete_source.py` rebuilds the full mixed
source from its literal cycle formula. `pair_maximum.py` checks actual local
grids and maximum charges. `h31_delay.c` replays the two long H31 paths with
explicit arithmetic and overflow checks. The owning `main.py` runs the required
clauses and propagates failures, including under Python optimization.
