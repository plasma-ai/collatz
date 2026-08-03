# Lot (a) harness

Run from the worktree root:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_a/independent_exact.py --max-h 2000000
python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_a/mutation_gate.py .fractal/main.collatz.g2p.verify_g2p_pool8/tmp/frozen_a2bc488a --timeout 120
```

`independent_exact.py` is the structurally disjoint reproduction leg.  The
author starts from a typed convergent ladder, certifies it by recurrence, builds
the characteristic word forwards, and uses bit-mask phase comparisons.  This
leg discovers the ladder by exact Stern--Brocot direction changes and builds
the word backwards from its final power bracket.  Thus a mistyped ladder or a
forward-state/update bug is not shared.  All load-bearing comparisons use only
Python integers; there is no floating-point or decimal arithmetic.

The leg would fail if any discovered convergent differs, if a plateau boundary
moves by one, if a claimed `B_safe` inequality fails, or if any entering point
differs from 67/490/24737.  Its explicit negative controls check that the next
bit fails each boundary.

`mutation_gate.py` attacks the author's evidence rather than reproducing it. It
changes each computed entering ceiling to one less immediately before the
author's gate.  The mutant still exits zero and prints `ALL PASS`, demonstrating
that the page's three exact entering-point constants are printed but not
exit-determining.  It would fail as an attack if the pinned source shape changed,
the mutant returned nonzero, or all three mutated outputs were not observed.
