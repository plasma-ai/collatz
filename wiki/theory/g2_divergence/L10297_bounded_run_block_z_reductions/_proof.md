---
name: theory/g2_divergence/L10297_bounded_run_block_z_reductions/_proof
title: "Bounded-run block families and generalized Z-number implications: argument"
desc: "Three ordinary-source block families lie in the L528 class; Z numbers at 9/8 or 2187/2048 would give native divergent positive block orbits."
tags: []
sources: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-31T21:28:12Z
---

# Bounded-run block families and generalized Z-number implications: argument

***

Composition of the native steps gives

| parity block | native affine map |
|---|---|
| 1101110 | (243x+287)/128 |
| 1110110 | (243x+251)/128 |
| 110 | (9x+5)/8 |
| 101 | (9x+7)/8 |
| 11110111000 | (2187x+2363)/2048 |
| 11110110100 | (2187x+2491)/2048 |

All slopes exceed 1 and all intercepts are positive. In any infinite
positive native concatenation, block starts therefore grow at least
geometrically. Every intermediate value is at least the block start
divided by 2 to the block length, so the whole orbit tends to infinity.

For a positive ternary state x, d=v2(x+1) equals the number of consecutive
odd steps starting there: while x is odd, T(x)+1=3(x+1)/2 decreases this
valuation by exactly 1; valuation 0 means x is even. The concatenations
have odd runs of length at most 3,3,4 respectively, including junctions.
An integer depth sequence bounded by V has cofinally many full-pd times.
Indeed let d* be the largest value occurring infinitely often, discard
all occurrences of larger values, and use subsequent attainments of d*.
Every later depth is at most the depth at such a time, which is stronger
than the full-pd inequality. This proves the asserted inclusions. For the
eleven-step pair, every block start already has depth 4 and is full pd.

## The Z-number implication

The definition used here is the published generalized one in
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas
and Mossinghoff, Lower bounds for Z-numbers, Section 2, pp. 1839-1840]].
The same paper contains the first step below, from a Z-number to a
never-stopping guarded ceiling run. By their Lemma 3.1 (p. 1840), which
states the decoupled recurrences they recall from Mahler and Flatto, and
the remark after their Proposition 3.2 (p. 1841), for q<p<2q the integer
parts of a Z_(p/q)-number follow g -> ceil(pg/q) with digits 0 or 1.
Their Proposition 3.1 (p. 1841), read contrapositively with S={0,7} at
9/8 and S={0,221} at 2187/2048 (|S|=2 and p<2q), then gives a positive
start on which their map (1.1) never stops. The argument below
re-derives these steps, so no source theorem is a premise. The passage
to native block orbits, their divergence and H2 are proved here.

Assume 1<p/q<2 and set

    g_j=floor(lambda(p/q)^j), f_j={lambda(p/q)^j},
    e_j=qg_(j+1)-pg_j=pf_j-qf_(j+1).

Since 0<=f_j<1/q, the integer e_j lies strictly between -1 and 2;
therefore e_j is 0 or 1. Also g_j tends to infinity. For x_j=A g_j-B,

    q x_(j+1)=p x_j+(p-q)B+A e_j.                       (1)

Choose the two dictionaries

| p/q | A | B | g residue for e=0,1 | x residue for e=0,1 |
|---|---:|---:|---|---|
| 9/8 | 2 | 5 | 0,7 modulo 8 | 3,1 modulo 8 |
| 2187/2048 | 128 | 17 | 0,221 modulo 2048 | 2031,1647 modulo 2048 |

The g residues are forced by pg+e=0 modulo q. In the first row the two
intercepts in (1) are 5 and 7; in the second they are 2363 and 2491.
The x residues in the table are exactly the native cylinders of the
corresponding two parity blocks. This can be checked by successive parity
substitution; the evidence reconstructs each cylinder rather than assuming
that integer block endpoints imply the intervening word.

After one fixed finite shift, every x_j is positive. Each x_j follows
its prescribed native block and reaches x_(j+1) by (1). Hence the one
positive integer source x_0 after this shift realizes the whole infinite
concatenation. It is divergent and H2 by the preceding argument. This
proves

    Z_(9/8) exists or Z_(2187/2048) exists => not L528,
    L528 => no Z_(9/8) and no Z_(2187/2048).              (2)

There is no changing lift, formal independent tape or source-uniform
allowance in this implication. It does not show that either Z-number
exists. It gives no classical 3/2 implication, and no such implication
has been derived from the restricted GE_bin exclusion alone.

The exact finite examples used to test the dictionaries are ordinary
convergent sources, not Z numbers: source 106603 follows eight 110/101
blocks with code (0,1,1,0,1,0,1,1), and source 924287004271 follows four
eleven-step blocks with code (1,1,0,1). Their eventual preperiods are 111
and 291, both with period 2. The original GE_bin source 61570880603 has
code (0,1,1,1,1,0), preperiod 200 and period 2. Each source is held fixed
across its finite tests. Their convergence neither proves nor refutes
any infinite concatenation exclusion.
