---
name: theory/g0_cycles/L8625_seeded_debt_height_bound
desc: "Open quadratic height allowance in the dyadic debt scale for negative carry reachable from a native paired crossing seed."
id: L8625
statement: |
  Start with a native paired carry state (d,L,p,q), where d>=3, L is positive odd and 3L+1<2^d. Use Y=2^d X+L, d'=d+a-b and L'=(3L+1-2^d)/2^b, with positive ordinary odd inputs and both exponent words in the fragment automaton B--1-->O1--1-->O2, B/O1/O2--2-->T, T--2-->B. Every state (e,-M,pprime,qprime) reachable by a finite native path whose first row makes the carry negative and whose debts remain strictly positive satisfies M<4^e.
status: open
depends_on: []
created: 2026-10-28T09:48:51Z
updated: 2026-10-29T13:56:48Z
---

# theory/g0_cycles/L8625_seeded_debt_height_bound

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open, with no verification tier. A complete seed census
through initial debt 14 supports only that finite scope. The allowance
is unbounded in the debt; it is not a fixed relative-carry box.

The [[research/g0_cycles/nonone_returns/inverse_seed_cones|conditional consumer]]
is exact: a final row from debt one to zero requires $a=1,b=2$ and
$(3M+1)/4$ positive even, hence $M\equiv5\pmod8$ and $M\ge5$.
The proposed bound would instead give $M<4$. Combined with the
[[research/g0_cycles/nonone_returns/crossing_seeds|crossing-seed reduction]],
it would imply
[[theory/g0_cycles/L8622_paired_fragment_return_order/_index|paired order]].
It is sufficient; necessity or strict weakness relative to the source
exclusion has not been established.

A local common $1122$ path at debt five sends $M=793$ to $1039$,
across $4^5=1024$. Its complete inverse component contains no crossing
seed, so it refutes local interval induction but not this statement.
The [[theory/g0_cycles/L8624_inverse_paired_r2_chain/_index|parametric inverse reduction]]
excludes another infinite family of local arithmetic failures from
seed reachability.

## How to verify the finite tests

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8624_inverse_paired_r2_chain/evidence/main.py
uv run --no-sync python -O wiki/theory/g0_cycles/L8624_inverse_paired_r2_chain/evidence/main.py --extended
```

The first command exhausts all 47328 inverse components with debts
$1,2,3$, odd $4^d<M\le2000$ and all 16 phase pairs. None contains
a crossing seed. The second also checks the seeded cone through debt
14 inside the full seed census. No finite test proves the card.

## Roadmap

Classify every first exit from the cone using its full native inverse
history. The
[[theory/g0_cycles/L8630_inverse_paired_precision_stages/_index|additional inverse stages]]
cover debt six at high precision and an odd-debt common boundary, but
not their general terminal cases. The
[[theory/g0_cycles/L8626_initial_paired_high_resets/_index|initial high-reset classification]]
and [[theory/g0_cycles/L8627_frozen_prefix_cone_families/_index|frozen-prefix exclusions]]
settle specified families, including an unbounded internal reset.
They do not classify arbitrary later resets. The
[[theory/g0_cycles/L8629_first_left_one_interfaces/_index|first-left-one reduction]]
leaves two explicit valuation interfaces in one remaining initial class.
Low precision, mixed transitions and general phases remain open; the
[[research/g0_cycles/nonone_returns/seeded_resets/interfaces|full remaining scope]]
keeps these obligations together.

The [[theory/g0_cycles/L8636_high_debt_paired_fuel_positivity/_index|high-debt fuel candidate]]
is a sufficient repair after an ordinary low-debt fuel counterexample:
complete inverse graphs exclude all possible first exits at debts one
through three. Its exact row law does not yet pay cumulative mixed
returns. The [[theory/g0_cycles/L8637_continuing_paired_fuel_packets/_index|complete paid packet]]
handles an unbounded continuing loss on fifteen parameter classes.
The [[theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation/_index|auxiliary-cycle implication]]
also identifies a necessary obligation of this uniform bound, which a
closed-source-only supplier need not inherit.
