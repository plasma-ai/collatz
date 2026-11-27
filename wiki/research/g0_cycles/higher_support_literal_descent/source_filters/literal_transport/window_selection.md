---
name: research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/window_selection
desc: "The ordinary window congruence is exactly target integrality; smooth-window decoding supplies literal candidates but no uniform changed ordinary return."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:34:08Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/window_selection

The [[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/_index|literal transport sketch]] requires a changed lower-rank
ordinary target from one least hypothetical ordinary source. The
[[theory/g0_cycles/L2544_finite_lap_projection_repair/_index|finite-lap theorem]]
removes a formal projection defect once actual conductor containment
holds. The [[theory/g0_cycles/L2545_small_carry_ordinary_descent/_index|small-carry theorem]]
supplies rank descent once the target is ordinary and changed. The
simultaneous target-selection problem remains open. All deductions and
finite results on this page are author-recorded.

## The source matrix and its exact distinguished congruence

For a positive word w with counts (K,A), let

$$
M_{j,t}=2^{S(j-t)},\quad D=2^A-m^K,\quad
N_w=\sum_{j=0}^{K-1}m^{K-1-j}2^{S(j)}.
$$

For native forcing b, telescoping the source recurrence gives

$$
\sum_{t=1}^K m^{t-1}2^{S(j-t)}
=\frac Db x_j2^{S(j)-A}.
$$

After lap reduction the corresponding vector is
$s_0=m^{K-1}2^{-A}$ and $s_t=m^{t-1}$ for 1<=t<K.
At a unit-forcing ordinary source Ms vanishes modulo all of D.
The factor 1/b must be retained for native offset and negative controls.

The left vector $\ell_j=m^{-j}$ satisfies

$$
(\ell M)_t\equiv m^{-t}\frac{N_w}{m^{K-1}}\pmod D.
$$

Indeed replace j-t by its representative modulo K; each wrap introduces
a power of $2^A/m^K\equiv1\pmod D$. These congruences take place
in $\mathbb Z[1/(2m)]/(D)$ and retain every prime power. If B is in
$R_D$, the rationals with reduced denominators coprime to D, then
MB=U at an ordinary unit-forcing source imposes ell U=0 modulo D.
It is illegal to reduce an arbitrary rational B at a prime of its denominator.

For any permitted target-label permutation, however,

$$
\ell U=\sum_j m^{-j+c_j}2^{H(j-c_j)}
\equiv \frac{N_v}{m^{K-1}}\pmod D.
$$

The permutation and the same wrap identity prove this formula. Thus the
distinguished congruence is exactly $D\mid N_v$, ordinary target
integrality for unit forcing. It is independent of relabeling and carry
laps. This explicit kernel is a necessary equation, not a new supplier
for the missing target. Other modal defects can change with labels.

## Matrix assumptions that fail

M acts by multiplication by $F_w(T)=\sum_j2^{S(j)}T^j$ in
$\mathbb Q[T]/(T^K-2^{-A})$: the wrapped product coefficients are
exactly M B. Therefore its nullity is the degree of the polynomial gcd.
If gcd(K,A)=1, the modulus is irreducible over Q. Every root has
2-adic valuation -A/K, and a monic rational factor of degree d would
have constant-term valuation -Ad/K, an integer. Hence K divides d,
excluding every proper factor. The degree-(K-1) polynomial F_w cannot
share a factor, so M is nonsingular in the coprime case.

Primitivity alone is insufficient. Put P=(1,2,2), Q=(2,1,2), and
take the primitive word PQQP, of counts (12,20). It has G=59,
q=8765, and positive phases

$$
(45503,72637,56669,44693,35711,57949,
45653,36431,59029,46463,74077,57749)/8765.
$$

The matrix rank is nine and the polynomial gcd is $T^3+1/32$.
With z=32T^3, one has
$F_w=(1+z^3)F_P+(z+z^2)F_Q$, which vanishes at z=-1.
Its odd Smith diagonal is eight ones, 3, 0, 0, 0. The correct
formulation in singular cases is the solution polyhedron MB=U,
B>=0, rather than an assumed inverse.

Generic nullity one modulo determinant primes also fails on ordinary
controls. The following odd Smith factors are those of $2^A M$
after discarding powers of two:

| Native word | D | Odd Smith factors |
| --- | ---: | --- |
| 3x-1, 12 | -1 | 1,1 |
| 3x-1, 1112114 | -139 | six ones, 54905 |
| 5x+1, 115 | 3 | 1,15,15 |
| 5x+1, 133 | 3 | 1,3,3 |
| 5x+1, 14 | 7 | 1,7 |
| Offset-59, 121213 | 295 | five ones, 15 |
| 3x+1, (1^12,2,3,7) | 2428309 | fourteen ones, 256742180068097460927056593599679 |

Both native ordinary 5x+1 three-phase controls have nullity two at
three. The offset-59 source is ordinary without M being singular at
59; its unscaled numerator has G=5. This does not refute the unit-forcing
self line. Negative 3x+1 controls share the matrices of their 3x-1 conjugates.

Singular primes of M need not equal the primes of G=gcd(D,N_w).
The primitive positive unit-forcing rational word 111223 has D=295,
G=1 and odd Smith factors five ones, 775=25*31. Modulo five,
$F_w(2)=3$ while $F_w(3)=0$: the distinguished root $m^{-1}=2$
does not vanish, but a different root does. Extra modes cannot be
discarded by inspecting G alone.

## Decode complete targets from positive coefficients

For m=3 or m=5, choose nonnegative integer atoms beta_t, 0<=t<K,
not all zero, and form

$$
W_j=2^A\sum_t\beta_t2^{S(j-t)}.
$$

These are positive integers. Strip powers of 2 and m from each.
If their remaining cores agree, write
$W_j=g m^{c_j}2^{A+h_j}$ with gcd(g,2m)=1. Check that j-c_j
is a permutation modulo K. If so, assign the unique extended prefix
potential $H(j-c_j)=h_j$, $H(n+K)=H(n)+A$. Require every
successive difference, including the seam, to be positive. Subtract
H(0) and set $B_t=\beta_t/(g2^{H(0)})$, using the unnormalized H(0).
Every resulting window is exactly $m^{c_j}2^{H_{\rm normalized}(j-c_j)}$.
The positive differences decode a complete literal target word.

If gcd(g,D)=1, all B lie in R_D. The convex weights and crossing
terms also lie in R_D. Multiplying the source identity by q_source
then gives $q_{\rm source}y\in R_D$. The closed target denominator
divides D, so q_target divides q_source. This uses the entire
determinant, not merely its distinct prime factors. Smooth windows
alone do not guarantee the permutation, positive edges, or the core
condition. The target is genuinely changed only if it is not a source rotation.

The complete support-at-most-four box uses distinct shifts 0,...,K-1,
$\beta_t=u_t2^{\lfloor tA/K\rfloor}$, positive u_t in
{1,2,3,4,8,16}, and gcd of the chosen u_t one:

| Native source | Candidates | Smooth windows | Literal returns | Accepted lower rank |
| --- | ---: | ---: | ---: | ---: |
| (1^12,2,3,7), 3x+1 | 1488950 | 15 | 15 | 0 |
| 3x-1 through 5 | 21 | 4 | 2 | 0 |
| 3x-1 through 17 | 42056 | 49 | 7 | 0 |
| 5x+1 through 13 | 211 | 17 | 9 | 3 |
| 5x+1 through 17 | 211 | 15 | 6 | 0 |
| Least 5x+1 cycle 14 | 21 | 6 | 4 | 0 |
| Offset-59 source 121213 | 18896 | 35 | 6 | 0 |
| Mixed source 11311213, 3x+1 | 81726 | 74 | 8 | 0 |

The retained fifteen-phase source returns only its monomials; every
other candidate has unequal cores. The mixed eight-phase source likewise
returns only its eight rotations. In the native 5x+1 success,
beta=(1,8,0) decodes 115 -> 133 with g=1, normalization exponent
one and constant carries one. The least native controls lose target
integrality, with denominators three and seven. Conjugating the 3x-1
tests by x to -x preserves the decoder, conductors and absolute-rank test.

For the fifteen-phase source, a second complete box imposes the factor
$1+256T^5+65536T^{10}$:
$\beta_{r+5l}=u_r2^{\lfloor8r/5\rfloor+8l}$, where
u_r belongs to {0,1,2,3,4,8,16}, not all zero, with gcd one.
All 13651 candidates fail at unequal cores. This finite restriction
does not include the rational coefficient law in the
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/lap_repair|closed period-five example]]. Enlarging both support and
coefficient alphabet instead gives the
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/bounded_carries|positive eight-phase decoded repair]].

## The exact remaining selector

Choose a least hypothetical nontrivial ordinary source in the fixed
rank (primitive odd period, maximum). A sufficient construction would
supply a nonnegative source filter with common core coprime to D,
permuted labels, positive target differences, carry span at most nine
and a target not rotating the source. The decoder would give ordinary
literal closure, and L2545 would supply strict original-rank descent.
Common counts with 1<A/K<2 would make the target nontrivial.

That simultaneous source-conditioned construction is open. Its
uniform assertion on least hypothetical sources is equivalent to L526
by leastness and vacuity, not a weaker keystone. The rational repair
is a successful first instance, not coverage. The broader construction
also remains available: accept actual conductor containment, apply
L2544, and check rank separately for larger carry spans or smaller
primitive periods. Coefficient locality is sufficient, not necessary
for that broader projection class.

The [[research/g0_cycles/higher_support_literal_descent/source_lattices/_index|full local image-lattice continuation]]
keeps every inverse-denominator prime power and couples the target
prefixes to all label permutations. It supplies a fully positive
weighted fold on the fifteen-phase source and the complete canonical
eight-phase label cell. Simple source-height ordering fails that cell;
the unrestricted coupled labels repair it. The remaining issue is
uniform ordinary nonemptiness, not the existence of a matrix inverse
or a single congruence.

The [[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/_index|window-algebra, window-search and decoder groups]]
recompute the matrix invariants and every stated finite search. The
failure of the small boxes identifies their exact scope; it does not
establish the absence of a changed ordinary target.
