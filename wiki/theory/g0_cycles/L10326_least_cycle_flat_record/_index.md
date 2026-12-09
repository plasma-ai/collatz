---
name: theory/g0_cycles/L10326_least_cycle_flat_record
desc: Ordinary least-cycle flat-record supplier; an open input which follows vacuously from the Collatz conjecture.
tags: []
sources: []
id: L10326
statement: |
  Let Sigma be the set of nontrivial positive integer odd Collatz
  cycles, modulo cyclic rotation, with their primitive exponent words.
  Rank a cycle lexicographically by (K,E,m), its odd period, total
  exponent and least odd value. If Sigma is nonempty, its least cycle
  has a flat homogeneous record at depth t=ceil(log2 H)+1, with
  H=K/[3(1-3^K/2^E)] and flatness defined below.
status: open
depends_on: []
created: 2026-10-29T15:25:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L10326_least_cycle_flat_record

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open. This is an ordinary integer statement. No strict
weakening of cycle exclusion, independent review or proof is claimed.

At a rotated source let $u_j=3^j/2^{e_0+\cdots+e_{j-1}}$ and
$\rho=3^K/2^E$. A homogeneous record has $u_j>\rho$ at every
proper prefix. Put $M_i=2^{1+e_i+\cdots+e_{i+t-1}}$, cyclically.
It is flat when every nonclosing row obeys

$$
\frac{3u_i(H-1)}{M_i3^t}\le1\qquad(0\le i<K-1).
$$

The closing row is automatically forced under the
[[theory/g0_cycles/L2626_exact_row_zones/_index|flat-record construction]]. The language $\Gamma$ consists of the primitive
ordinary words for which every homogeneous record has some strict reverse
inequality. Thus the statement is exactly that the least ordinary cycle
under the displayed rank has no word in $\Gamma$. Lexicographic order on
positive integer triples is a well-order; no finiteness of the cycle set
is assumed.

The Collatz conjecture implies this statement because it makes $\Sigma$
empty. Together with F, exclusion of every ordinary cycle having a flat
record, it would exclude every nontrivial ordinary cycle: take the least
one, obtain a flat record, and apply F. Both inputs remain open. This
elementary conditional implication is not progress on either input.

The stronger statement that every ordinary cycle has a flat record is
also open. The rational injective-occupancy question in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/compatibility|compatibility tests]] is an auxiliary diagnostic, not an assumed
premise or the target of this card. The
[[theory/g0_cycles/L10327_anchored_block_source_capacity/_index|anchored-block capacity theorem]] excludes a specified language in a
specified height range, without supplying this unrestricted statement.

## Roadmap

- [ ] Prove that the least nontrivial ordinary cycle under the displayed rank admits a flat record (no word in $\Gamma$), or exhibit a counterexample.
- [ ] Pair a proof with the separate open exclusion $F$ of ordinary cycles having a flat record to resolve [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
