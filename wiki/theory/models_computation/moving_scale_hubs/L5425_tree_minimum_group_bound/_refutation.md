---
name: theory/models_computation/moving_scale_hubs/L5425_tree_minimum_group_bound/_refutation
title: "Tree minima do not bound exit groups by a fixed power \u2014 argument"
desc: "Complete inverse components with arbitrarily many actual lower entrances remain above one fixed fraction of their upper boundary."
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# Tree minima do not bound exit groups by a fixed power — argument

[[theory/models_computation/moving_scale_hubs/L5425_tree_minimum_group_bound/_index|Claim and standing]]

## Exact inverse edges

For an odd vertex \(v<H\), an odd predecessor with next odd vertex \(v\) is

\[
u=(2^e v-1)/3.
\]

It is admitted before the first upper exit precisely when it is a positive
integer and \(2^{e-1}v<H\). The latter is the ordinary shortcut peak;
merely checking \(u<H\) is insufficient. At residues \(2,1,0\pmod3\),
the allowed exponents are respectively odd, even, or absent. Consecutive
allowed children satisfy \(u_{e+2}=4u_e+1\).

## A narrow itinerary with sterile side branches

Normalize by \(H\), start at \(x_0=4/5\), and prescribe type \(2\pmod3\)
main vertices as follows. At \(x\ge3/16\), use inverse exponent 1 and replace
\(x\) by \(2x/3\). Below \(3/16\), use exponents 3 then 2, multiplying
first by \(8/3\) and then by \(4/3\). Call this block a turn. Run \(N\)
turns, then append exponent 1 and require its child to be divisible by 3.

After the initial descent, type-2 vertices lie in \((1/8,2/3)\). A turn
starts in \((1/8,3/16)\), has a type-1 intermediate vertex in
\((1/3,1/2)\), and ends in \((4/9,2/3)\). The next exponent forces the
stated residue type of each nonterminal vertex.

Every side edge is accounted for:

- At a type-2 vertex at least \(1/4\), only exponent 1 is allowed.
- At a descending type-2 vertex in \((3/16,1/4)\), exponents 1 and 3 are
  allowed. Its chosen exponent-1 child is type 2; the other child is
  \(4u+1\equiv0\pmod3\).
- At a turning type-2 vertex in \((1/8,3/16)\), its exponent-3 child is
  type 1. Its exponent-1 sibling is therefore divisible by 3.
- At the intermediate type-1 vertex in \((1/3,1/2)\), only exponent 2
  is allowed.
- The final appended edge starts in \((4/9,2/3)\), is the only allowed
  edge, and ends at a sterile vertex.

No exponent 5 is admitted at any type-2 vertex. Every main vertex is above
\(H/8\) in a sufficiently accurate integer realization; every side leaf is
above \(H/12-1/3>H/16\) for large \(H\).

## Ordinary integer realization and completeness

Let \(e_1,\ldots,e_L\) be the finite word. Set \(s_i=\sum_{j\le i}e_j\),
\(b_0=0\), and \(b_i=2^{e_i}b_{i-1}+3^{i-1}\). Its inverse values are

\[
v_i=\frac{2^{s_i}v_0-b_i}{3^i}.
\]

Choose \(v_0\equiv2^{-s_L}b_L\pmod{3^{L+1}}\). This makes every
prefix integral and the last value divisible by 3. Choose an odd positive
representative within \(2\cdot3^{L+1}\) of \(4H/5\). Such a representative
exists for every sufficiently large dyadic \(H\); each inverse value is odd.
For fixed \(L\), \(v_i/H\to x_i\). All comparisons are strict: the
homogeneous values retain a factor 5 in their reduced denominators, whereas
the thresholds have denominators built from 2 and 3. Thus one sufficiently
large \(H\) preserves every side-edge decision and source interval.

The root satisfies \(2H/3<v_0<H\), so its next shortcut value
\(a=(3v_0+1)/2\) is its first upper exit. The preceding cases exhaust all
odd predecessors in this component; all remaining predecessors lie on their
even halving rays. Every admitted vertex reaches \(a\) below \(H\) until
that exit, so repetitions and internal cycles are impossible. In particular,
this is the whole component of an ordinary positive integer, not a formal
word tree. All vertices have the minimum bound, including sources not used
in the following injection.

The realization can also be chosen with \(H=\exp(O(L))\). Separations from
the finitely many thresholds are bounded below by a constant times
\(3^{-L}\); the root congruence error is \(O(3^L)\) and its affine
propagation is bounded along this normalized itinerary. A sufficiently
large dyadic \(H\) above a constant multiple of \((L+1)3^{2L+2}\) suffices.
This observation permits logarithmic group growth along the family, but is
not needed for the refutation.

## Distinct actual selected sources

Write \(y_j\in(1/8,3/16)\) for the successive turn starts. Between turns
there are three or four exponent-1 steps. With \(R=256/243\),

\[
y_{j+1}=\begin{cases}Ry_j,&Ry_j<3/16,\\(2/3)Ry_j,&Ry_j>3/16.\end{cases}
\]

If \(y_j\ge1/6\), at most two unwrapped multiplications put it above
\(729/4096\), since \(R^2/6>729/4096\). The following wrapped value is
at most \(R/8=32/243<1/6\). Thus every four consecutive turns contain
one with \(y_j<1/6\). Its preceding descending vertex lies in
\((3/16,1/4)\). Integer realization therefore gives at least
\(\lfloor N/4\rfloor\) distinct type-2 vertices \(b\in(3H/16,H/4)\).

For each such \(b\), put \(n=(8b-1)/3\). The strict interval inequalities
ensure, for sufficiently large \(H\), that \(H/2\le n<2H/3\),
\(n\equiv1\pmod4\), and the first-dip path is exactly

\[
n,\quad4b,\quad2b,\quad b.
\]

The first three values are in \([H/4,H)\); the last is below \(H/4\).
Hence \(n\) is selected and \(b\in S_A^-\). Distinct \(b\)'s give
distinct endpoints with the common exit \(a\). The full-group minimum
satisfies \(\mu_a>H/16\), by completeness of the component above. Choose
\(N\) so that \(\lfloor N/4\rfloor>C8^{1+\epsilon}\), and then choose
\(A\ge A_0\). This contradicts the proposed inequality.

## Scope of the obstruction

Every supported endpoint's odd part lies on the main spine. A sterile side
leaf has no odd predecessor other than itself, whereas a selected odd start
is at least \(H/2\) and the endpoint's odd part is below \(H/4\). Thus
all source parts are comparable by ancestry and the branch-only statistic
vanishes. This does not hold for all narrow components: the retained finished
congruences include a complete component above \(H/16\) with 25 supported
sources and 506 ordered branch pairs at \(H=2^{230}\).

The ternary control \(3x-1\) permits analogous finite components with
fertility residues reversed. This theorem does not exclude its cycles.
The finite \(5x+1\) controls use all annular odd sources because the selected
returning source is empty. No finite component is asserted to be divergent.
