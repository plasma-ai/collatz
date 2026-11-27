---
name: theory/g2_divergence/L888_long_run_local_coalescence
desc: |
  L888: after a sufficiently long odd run and a prescribed even gap,
  all smaller positive predecessors at the same elapsed time are
  the unit neighbor and, when integral, the divided neighbor.
  Odd counts may differ. This supplies no descent below an earlier seed.
tags: []
sources: []
id: L888
statement: |
  For an integer e>=1 put N_e=(2e+2)(2^(e+1)-1). Let d>=N_e be
  an integer and u a positive odd integer. Set n=2^d*u-1 and suppose
  that its actual
  shortcut parity prefix of length d+e is 1^d 0^e. Then the set of
  positive integers m<=n with T^(d+e)(m)=T^(d+e)(n) is exactly {n},
  together with n-1 when e>=2, and (n-2)/3 when e>=2 and 3 divides u.
  The smaller alternatives have respective actual words
  0 1^(d-1)01 0^(e-2) and 1^d01 0^(e-2), of weights d and d+1.
  No equal-odd-count restriction is imposed on m. [map: T]
status: proved
tier: 0
lean: Collatz.L888.claim
depends_on: []
created: 2026-10-21T12:39:23Z
updated: 2026-11-05T19:35:16Z
---

# theory/g2_divergence/L888_long_run_local_coalescence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L888_long_run_local_coalescence/_proof|_proof]]: Carry bounds reduce all same-horizon competitors to finitely many
rational shadows. A uniform height argument forces each surviving
shadow to -1, and the final short carry leaves exactly two neighbors.

[[theory/g2_divergence/L888_long_run_local_coalescence/evidence/_index|evidence/]]: Exact rational-shadow stopping bounds, complete short-word comparisons,
and literal long-run tests of the two permitted smaller predecessors.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[proof](_proof.md) is elementary. Its auxiliary rational trajectories
are stopped either at `-1` or after a prescribed number of even steps;
no convergence theorem for negative or rational orbits is assumed.
The declaration named in the `lean:` field, `Collatz.L888.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
are retained, so the tier stays as recorded. Author checks supply no
independent verification.

**Conventions.** The shortcut map is `T(x)=(3x+1)/2` for odd positive
integers and `T(x)=x/2` for even positive integers. A word lists
parities before each step, from left to right. The depth `d` is exact
because `u` is odd. The `e` even steps need not be the entire maximal
even run. Comparisons `m<=n` concern the starting value of this finite
segment, and both paths have exactly `d+e` steps.

**Scope.** The threshold is sufficient, with no optimality assertion.
It is uniform in `u`. For fixed `e`, increasing `d` therefore creates
no further smaller predecessors at this horizon, even when their odd
counts can change. The starting value of a late segment can tend to
infinity along a single orbit. Neither smaller alternative is thereby
smaller than that orbit's fixed original seed. Arbitrarily different
elapsed times and changes through the earlier prefix are outside the
statement. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/_index|ordered-prefix
repair sketch]] retains that separate open forcing problem.

**How to verify.** Read the finite-shadow bound and its final carry
classification in the proof. From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L888_long_run_local_coalescence/evidence/main.py
```

The driver recomputes finite rational-shadow bounds, enumerates short
words, and directly executes the possible integer predecessors in
specified long-run controls. It does not prove the infinite statement
by enumeration.

## Roadmap

The local classification has no open proof obligation at author
standing. Its application to global CARRY still owes an actual repair
through the earlier word, or another operation giving descent below
one fixed positive origin.
