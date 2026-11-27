---
name: theory/g0_cycles/L2118_proper_run_swap_minimum_descent
desc: "A proper integral subset of complete-run swaps supplies a strict decrease of the ordinary cycle minimum; subset existence remains open."
tags: []
sources: []
id: L2118
statement: |
  Put p=3^12, q=2^17, s=3^10, r=2^16 and K=111031013. Choose
  (c_A,c_B)=(K,0) or (607537,70025), and a positive integer d. Let a
  mixed cyclic word T in A(X)=(pX+d*c_A)/q and B(X)=(sX+d*c_B)/r
  have positive ordinary integer values. Rotate T so its initial B
  leads to a global minimum. The disjoint blocks B A^(k_j), one for
  each maximal A-run, all lie inside this linear word; number the
  initial block by j=1. Put D=q^m*r^n-p^m*s^n, where m,n are the
  letter counts, E_k=(p^k-q^k)/(p-q), and
  delta_j=(c_A*(r-s)+c_B*(p-q))*E_(k_j)*q_(P_j)*p_(Q_j), with P_j,Q_j
  the prefix and suffix outside that block and q_P,p_Q their unreduced
  denominator and numerator multipliers. Then D is positive, and
  D divides d*sum_j delta_j. If a nonempty proper subset I satisfies
  D dividing d*sum_(j in I) delta_j, choose J=I if 1 is not in I and
  J=I^c otherwise. Replacing B A^(k_j) by A^(k_j) B for j in J gives
  a positive ordinary integer cycle with the same A and B counts and
  strictly smaller global minimum. Every occupied fixed-count cell
  therefore has an ordinary representative for which the full set is
  the only nonempty subset satisfying this congruence. No decrease of
  primitive period or existence of a proper subset is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T17:20:00Z
updated: 2026-10-26T17:24:15Z
---

# theory/g0_cycles/L2118_proper_run_swap_minimum_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2118_proper_run_swap_minimum_descent/_proof|_proof]]: The complementary zero subset preserves the first B, turning a strict numerator decrease into a strict cycle-minimum decrease.

[[theory/g0_cycles/L2118_proper_run_swap_minimum_descent/evidence/_index|evidence/]]: Complete subset checks in both coordinates, with longer A-runs, run merging, and the minimal zero-sum modulo-seven control.

***

The [proof](_proof.md) supplies the decreasing effect required by the
[[research/g0_cycles/coupled_height_excursions/excursion_reductions|global swap attempt]].
It permits arbitrary maximal A-runs, including runs longer than one.
The subset or its complement preserves the B step into the old minimum.
Both the integrality test and the rank decrease use the same source word.

**Standing.** Author-recorded, tier 0. The argument is elementary and uses
no logarithm estimate or independent verification. The forcing parameter
d is fixed throughout each construction. Its inclusion makes the changed
forcing controls genuine tests of this consumer; it does not make them
ordinary unit-forcing sources.

The rank here is the minimum within one fixed-count macro cell. It is
not the original primitive-period rank in the half-cell selector.
In particular, this result neither constructs a literal half target nor
identifies arbitrary source seed intervals with A/B words.

## How to verify

Read the proof and run the [exact controls](evidence/_index.md) from the
repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2118_proper_run_swap_minimum_descent/evidence/main.py
```

## Roadmap

The conditional descent is complete. The live supplier must exclude the
minimal zero-sum alternative for ordinary unit forcing, or supply another
operation on it. No uniform proper-subset theorem is proved. The original
half-cell occupancy and arbitrary-source coverage obligations remain open.
