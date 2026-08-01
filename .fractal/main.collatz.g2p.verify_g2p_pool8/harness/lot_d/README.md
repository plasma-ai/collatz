# Lot (d) verifier harness

`rerun_both.py` copies both pinned instruments, runs them concurrently with a
hard 2100-second parent timeout and the census program's own 2070-second budget,
and compares all j=16,18,...,30 records to the frozen JSON after deleting only
runtime seconds. Rerun from the worktree root:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_d/rerun_both.py --timeout 2100
python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_d/independence_attack.py
python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_d/independent_reverse_sample.py
bash .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_d/verbatim_rerun.sh
```

The first leg is an author rerun, not an independent reproduction.
`independence_attack.py` attacks the claimed independence itself: both purported
instruments enumerate every odd exit forward with the same Syracuse primitive,
valuation extraction, gap predicate, and chain predicate. Agreement therefore
does not protect against a shared forward-core bug. Its data check uses exact
integers/Fractions and rejects exact-halving as a concrete failing input.

Lot (d)'s structurally disjoint reproduction requirement is met by
`independent_reverse_sample.py` at j=16,18,20. It builds a reverse Syracuse
adjacency graph and traverses returns backward to exits, reproducing window
counts, minima, and both-proxy aggregates. Thus it shares neither enumeration
direction nor orbit-generation primitive with the two forward instruments. A
j=20 window-count-plus-one mutation is rejected.

`verbatim_rerun.sh` runs the evidence page's `rs_class_aggregates.py` command
from a clean copy of the committed directory. The program does not create its
hard-coded `census/` output directory (which is absent from the frozen tree),
so it prints all rows and then exits 1 with `FileNotFoundError`. The harness
passes only when this promised rerun instruction fails in exactly that way.
