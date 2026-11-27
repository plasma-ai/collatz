---
name: theory/g0_cycles/L2880_fixed_block_cut_compression/comparisons
desc: |
  Adjacent mod-eight reciprocity and exact finite L576/L717 cut searches,
  with their bounded domains and the remaining uniform-level gap.
tags: []
sources: []
created: 2026-10-27T15:08:20Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2880_fixed_block_cut_compression/comparisons

***

These author-recorded supporting calculations accompany
[the fixed-block construction](_index.md). They do not establish a uniform
cut for growing standard-word levels. The repair and its prime-conductor
counterexamples are retained in
[[theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/_index|L2881's
exact boundary of the strengthened cut test]].

## Adjacent standard-word recursion


Let s_0=(1), s_1=(2), s_j=s_{j-1}^{a_j}s_{j-2}, with
the continued fraction of log_2(3) supplying (p_j,q_j). Put
r_j=rho(s_j), D_j=2^{p_j}-3^{q_j}, N_j=|D_j|.
Concatenation gives

    r_j == 2^{a_j p_{j-1}} r_{j-2} (mod r_{j-1}),
    D_j == 2^{a_j p_{j-1}} D_{j-2} (mod D_{j-1}).

The adjacent gcds are 1 by induction. Since D_j and D_{j-2}
have the same sign, the same positive recurrence holds for the N_j.
For `chi_2(t)=(2|t)` and `epsilon(t)=(t-1)/2 mod 2`, define

    R_j=(r_{j-1}|r_j), Q_j=(N_{j-1}|N_j).

For j>=2 they obey

    R_j=(-1)^{epsilon(r_{j-1})epsilon(r_j)}
        chi_2(r_{j-1})^{a_j p_{j-1}} R_{j-1},
    Q_j=(-1)^{epsilon(N_{j-1})epsilon(N_j)}
        chi_2(N_{j-1})^{a_j p_{j-1}} Q_{j-1},

with initial adjacent symbols 1. The determinant identities

    det(u,uv)=2^{A(u)}det(u,v),
    det(uv,v)=3^{K(v)}det(u,v), det((1),(2))=-2

give the Wronskian

    r_j D_{j-1}-r_{j-1}D_j
       =(-1)^j 2^{p_j+p_{j-1}-2}.

Thus gcd(r_j,D_j)=1 and

    (D_j|r_j)=R_j (-1|r_j)^{j+1}
                   (2|r_j)^{p_j+p_{j-1}-2}.

For j>=2, `r_j=7*3^{q_j-2} (mod 8)` because the first letter is
2 and only the first two numerator terms survive modulo 8.
Also `N_j=sgn(D_j)*(-3^{q_j}) (mod 8)`. These formulas suffice
for all three symbol recursions without forming the large integers.
The j=43 result is R_43=-1, Q_43=+1, (D_43|r_43)=-1.

This recurrence concerns adjacent unperturbed levels. The perturbations
in the L576 seam search are a different object; no induction connecting
their successful finite cuts to arbitrary j is supplied here.

## Exact computational scope

The controls include native 3x-1 cycles through 17; 5x+1 words
(1,1,5), (1,3,3), (1,4); signed 3x+1 cycles -1 and -5; and
the 3x+19 word (1,1,2,4,3). Every nonunit chord compares both gcds.
There are also 2520 parity-cell checks, with 1<=K<=40 and 3<=A<=65.

The adjacent recursion runs through j=43. Exact GMP integers and Jacobi
values check all indices through j=14, whose largest p is 16785921.
The direct j=14 computation is feasible; no j=30 integer is formed.
The CF coefficients are extracted from the agreeing endpoints of an
exact 256-bit rational enclosure, using the repository's exact-log tool.

Every pair of distinct cyclic seams and both independent signs is
searched at L576 levels 4 through 8 on the fixed standard-word
representative. All cuts up to cyclic rotation are covered by unordered
pairs of word vertices. Counts are configurations, not distinct necklaces.
The finite pass includes formally invalid letters, interpreted in
Z[1/2] modulo the odd conductor; they are not ordinary exponent words.

| j | K | A | valid configurations | formal invalid configurations |
|---|---:|---:|---:|---:|
| 4 | 12 | 19 | 92 | 172 |
| 5 | 41 | 65 | 1131 | 2149 |
| 6 | 53 | 84 | 1895 | 3617 |
| 7 | 306 | 485 | 63926 | 122734 |
| 8 | 665 | 1054 | 302303 | 580817 |

Every listed configuration has a rejecting original cut. This is not
proof of a uniform cut formula or of the infinite L576 statement.

The L717 search uses 2<=K<=16 and 1<=h,h'<=16, all positive k,k',
all m>=2 satisfying `(m-1)k+k'=K`, and distinct circuits. C' is
placed first; checking every chord covers every circuit position by
rotation. K<=16 alone would not bound h,h', so the additional bound
must accompany the result. Counts retain parameter representations:

    plus: 76947, rejected 76733, passing 214;
    minus: 2893, rejected 2891, passing 2.

The two minus passes are the two parameter presentations of the
17-cycle. The 214 plus passes have counts 112,83,13,6 at
K=2,3,4,5 respectively, and none at 6<=K<=16. Common-gcd
cancellation rejects five of the 214 parameter representations,
leaving 209; it does not enlarge the finite bounds.

Both explicit families' formulas are checked directly through n=257.
The general fixed-block compression is checked on seven specified block
pairs, n=1..64 restricted to positive cells: 445 checks. On the
22 tested n=5 modulo 12 members of the 17-cycle family, shifting
the cut to after B C rejects 6 and passes 16. All 22 retain a
rejecting singleton cut starting among vertices 0 through 4; no uniform
internal-cut selection is inferred.

The secondary census completes positive-exponent necklaces cell by
cell in increasing (A,K), starting A=3 and with a hard ceiling A=21.
It stops after the first non-odd-radical-saturated nonintegral pass
with K>=5, at (K,A)=(5,12), after 40 complete cells. At that cell
all 66 necklaces are nonintegral and unsaturated, and exactly one
passes: (1,3,1,4,3). The exact fraction is 1/66, not an estimate.
The phrase “far below 2^{-K}” has no specified numerical criterion;
this census refutes exact characterization, not an unstated probabilistic
claim. No all-cell result through A=30 is asserted.

## Remaining link and interpretation

The supplied compression works when the blocks remain fixed while their
repetition count grows. The unresolved L576 link is a cut construction
whose required moduli and reciprocity data remain controlled as the
standard-word level and both seam locations vary. The adjacent ladder
and the finite search do not establish that link.

The generic all-word supplier is false if it means every nonintegral word
must fail one original or common-gcd-cancelled chord: L2881 supplies two
prime-conductor counterexamples, one already inside L717.
This does not refute a supplier using additional ordinary-source
restrictions or a different observable. Full conductor divisibility is
still the arithmetic condition on the original positive integer source.

L576, L717 and L619 were inspected for their definitions, parameter
domains and relevant standing. Their whole proofs were not independently
audited. The Lagarias 1990 rational-cycle digest was read for the
rational-versus-integer boundary; no source proof from it is a premise
of these elementary derivations. The opposite-symbol and minus-two
route pages provide context for the compression gap, not imported
unproved premises. No priority over the literature or verification tier
beyond author-recorded is claimed.
