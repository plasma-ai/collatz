---
name: theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches/evidence
desc: |
  Test seven positive vectors on the symmetry classes of
  the ternary recurrence and verify the eight density
  intervals by rational bounds on logarithms.
tags: []
sources: []
created: 2026-12-23T04:47:43Z
updated: 2026-12-23T04:56:43Z
---

# theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches/evidence

[[theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches/_index|..]]

[[theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches/evidence/main.py
~~~

Allow a few seconds using the standard library and repository
checker. The optional `--quick` mode checks vector zero alone
and the density inequalities given all seven multipliers.
Use the full mode to check all seven vectors.

## Symmetry and ordering

For equation (2) of the [proof](../_proof.md), order the rows
lexicographically by $(r_2,r_3,r_4,s,w)$ with least nonnegative
residues and the first mask bit most significant. Keep the rows
passing the first test with some child passing the first test.
To check existence of that child it suffices to test its
target modulo three, common to the three choices modulo $27$.

Permute the two positive slots, the two negative slots, and
exchange the two pairs. Put $r_1=0$. If slot $i$ becomes first,
subtract $r_i$ from all permuted exponents, permute the mask,
and multiply the target by $\sigma_i2^{-r_i}$ modulo $27$,
where the slot signs are $(1,1,-1,-1)$. These eight operations
preserve (2). Indeed after removing the first gaps the same
normalization applies with $r'_i=r_i+g_1-g_i$. The new numerator
is the old one multiplied by $\sigma_i2^{-r'_i}$ modulo $27$.
After division by three this gives the required factor modulo
nine, so multiplication permutes the full set of child lifts
to the transformed set. Disjoint masks and the sum of the
four gaps are preserved. This also proves invariance of both
retention tests.

There are $734832$ retained rows and $96947$ orbits. Each
file `assets/vector0.txt` through `assets/vector6.txt`
gives one positive integer per orbit, in order of its least
row. The program enumerates these representatives and uses
their entries throughout each orbit. If $j$ is the gap sum
and $b_i$ are the three child sums, the comparison is
$$
 (10^8 U^j V^{8-j})^\kappa\sum_i b_i^\kappa
       \le (P L)^\kappa .
$$
For $\kappa=11/2$ round each square root of $b_i^{11}$ up
to an integer, then square both sides.

## Density inequalities

Normalize logarithm arguments by powers of two into $[1,2]$.
For $z=(x-1)/(x+1)$ use the odd series for $\ln x$ through
degree $49$ with remainder at most $3/3^{51}$ since
$0\le z\le1/3$. Divide by the corresponding bounds for
$\ln2$ and round outward to multiples of $10^{-13}$.
All subsequent comparisons are rational. For each pair the
cost minus the target, multiplied by $p$, is quadratic.
The program tests both endpoints and any interior maximum.
The projection argument and the use of the Subspace Theorem
remain on paper.
