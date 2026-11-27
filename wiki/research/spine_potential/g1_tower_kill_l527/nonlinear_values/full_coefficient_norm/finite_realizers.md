---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/finite_realizers
title: Finite realizers and prescribed coefficient costs
desc: |
  The free signed envelope bounds positive residues; its converse does not extend automatically to a prescribed growing kernel family.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Finite realizers and prescribed coefficient costs

Let $\alpha\in\mathbb Z_2$ and let $r_\nu$ be its least positive representative
modulo $2^\nu$, using $2^\nu$ for the zero residue. Let $C_\mu$ be the
[[theory/g1_tower/L3487_integer_root_free_envelope/_index|integer-root-free signed l1 envelope]].
For $\mu\le\nu$, every allowed pair satisfies

$$
0\ne ar_\nu+b\equiv0\pmod{2^\mu},\qquad
2^\mu\le|ar_\nu+b|\le r_\nu(|a|+|b|).
$$

Hence $C_\mu\le r_\nu$. The finite trap from the same theorem implies that
if $2^\nu>4C_\nu^3$, some $k$ satisfies

$$
2^k\le C_\nu,\qquad r_{\nu-k}<2C_\nu^2.
$$

The precision shift is essential. Since $r_{\nu+1}$ is $r_\nu$ or
$r_\nu+2^\nu$, bounded residues stabilize at a positive integer equal to
$\alpha$. Together with the signed-envelope theorem this gives

$$
\sup_\nu C_\nu<\infty\quad\Longleftrightarrow\quad
\alpha\in\mathbb Z_{>0}\quad\Longleftrightarrow\quad
\sup_\nu r_\nu<\infty.
$$

For any nonzero integer polynomial $R=gz$ of degree at most $D$, an actual
lift norm $W\ge\|R\|_1$, and a root-free primitive $z$ with order certified
to $\kappa\le\nu$, evaluation at $r_\nu$ yields

$$
2^\kappa\le |z(r_\nu)|\le r_\nu^D W/g.
$$

This proves the forward comparator for constrained lifts too. It does not
supply a converse for their chosen windows. A fixed full-rank rational
kernel has a fixed right inverse with finite norm, so a liberal envelope
that reuses it at all precisions may recover the free equivalence. That
observation does not price inverses for growing prescribed contact cutoffs.

There is an explicit restricted-family counterexample. For

$$
f(q)=\sum_{j\ge1}2^{j-1}q^{j(j+1)/2},
$$

[[theory/g1_tower/L3484_triangular_tail_value/_index|the triangular-tail construction excludes a positive rational bank]],
so $r_\nu$ is unbounded. But fixing $L=1$ and demanding quadratic contact
through $M\ge21$ leaves a zero coefficient kernel. The nonzero coefficient
at $s=10$ has preceding zeros $7,8,9$, and the
[[theory/g1_tower/L3488_zero_gap_nonlinear_rank/_index|zero-gap rank theorem]]
applies at $2s+L=21$. The affine subkernel is zero as well. Thus no
blanket converse holds for prescribed families. This does not decide the
union over all possible growing degrees and separately certified precisions.

Every finite word having some positive realizer does not preclude proving
that its least realizer grows. For instance, $\alpha=4/3$ has the allowed
pair $(3,-4)$ at every precision and finite-order gain $2^\nu/7$.
The triangular-tail construction also supplies a genuine H1 subclass with
paid auxiliary gains. Neither example gives automatic transfer to all H1.
Target equivalence prevents a strict-keystone claim; it does not prohibit
constructing the required certificates.

For multiplier three and positive offset the seed residue is $\alpha-1$,
not $\alpha$. In signed controls the original bank is $(p-2)x_0+e$.
For multiplier five, the least positive bank residue need not itself be in
the integral seed congruence class; the universal polynomial inequality
still holds, but that extra dynamical identification is not assumed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/evidence/_index|exact finite evidence]]
uses the original bank, the strict Thue--Morse ramp rather than digit parity,
and exact floor-sum minima. It checks 465 prefixes from fifteen words at
31 precisions through 160, all 254 residues through precision seven by
independent enumeration, and 596 polynomial/content comparisons.
These are finite interface checks, not an H1 escape theorem.
