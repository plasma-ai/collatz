---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent
title: Weighted root descent on a whole depth plateau
desc: |
  A whole-plateau literal budget pays integer weight height up to
  2^(4M). The full affordable module has a small index defect, and
  root division preserves its weight lattice. Selecting a useful
  relation within the complete budget remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T15:54:05Z
---

# Weighted root descent on a whole depth plateau

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/evidence/_index|evidence/]]: Exact weighted divisions on binary contacts, literal integer
forms on compatible finite seeds, and full-module conductor
controls at whole-plateau scales. No uniform selector is tested.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/generic_module_control|generic_module_control]]: At whole-plateau scales an integer-series control has an exact
codimension-one affordable span and a persistent simple evaluation
root throughout the budget. A positive continuous-ratio variant
retains the obstruction. Neither control is a binary word.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/_index|selective_relations/]]: A relation among several paid rows removes a determinant root only
when its leading minor survives. The complete product price fits a
larger per-root allowance. Literal size and denominator restrictions
alone do not supply that relation; the binary supplier remains open.

***

This is an author-recorded construction by Plasma AI. It connects the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/image_index_and_root_descent|polynomial
root operation]] to the actual integer weights of an arbitrary ordered
plateau. Its target is the logarithmic-depth class in
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824,
Section 6]], as one necessary part of L527. The selecting theorem is
still missing. No new word class is excluded by the results below.

The construction uses the full set of affordable rows, not the index
polynomial of a chosen pair. Nevertheless, the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/generic_module_control|full-module
control]] shows that small index defect, even defect one, does not by
itself pay root removal. That control is outside the discrete binary
class and has a separate bounded-model exit. It does not refute the
selective binary construction sought here.

## 1. A single window with a complete literal price

Write alpha=log_2(3). For all sufficiently large integers n, put

```text
M=2^n,       k=M-1,       d=n+6,
a=floor(alpha d)-2,       D=3^d,       x=2^a,
q=x/D in (1/8,1/4),       u=2^d/D,
r=ceil(7M/d),             L=M-r-1.
```

Then M/2<L<M-1. These are whole-plateau parameters. The rational
constant 7 avoids a dependence on any discrepancy hypothesis; it is
not an assertion about balanced choices. Let b_i be the arbitrary
short/long choices, and set

```text
s_i=sum_(j<i)b_j,       c_i=2^s_i,
H_M(z)=sum_(i<M)c_i z^i,
e_j=s_(L+1)-s_(L+1-j),       0<=j<=L.
```

In particular e_0=0 and every increment e_(j+1)-e_j is zero or one.
The integer contact lattice is

```text
A_(h,j)=c_(L+1+h-j)/c_(L+1-j),
       0<=h<r, 0<=j<=L,
AW=0,       Q_j=2^e_j W_j,
P=(QH_M)_(degree<=L).
```

Thus P,Q are integral, have degree at most L, and QH_M-P has
order at least M at zero. Write rho(P,Q)=W. If ||W||_infinity<=H,
the geometric sums at q give

```text
|Q(q)| <= H/(1-2q) < 2H,
|P(q)| <= H/(1-2q)^2 < 4H.                         (1)
```

For the second bound, expand the finite convolution defining P and
use e_j<=j and c_i<=2^i. The coefficient-height bound, when needed,
is at most (L+1)c_(L+1)H. It is not the weight bound H.

Suppose the original literal seed is a fixed rational A_0/B_0 in
lowest terms, with B_0>0 odd. Let y_k be the moved seed at run k,
and Y_k=B_0 y_k. The exact finite normalization in L824 gives

```text
Y_k in Z,       |Y_k|<=2^E_k(|A_0|+2B_0),
k<=E_k<3k,     y_k=Z_k-1.
```

The bound uses 0<=S_(r_k)<=2; it does not identify a real infinite
sum with a 2-adic value. With P^h=D^L P(q), Q^h=D^L Q(q), define

```text
I_B=(D-2^d)B_0 P^h+D Y_k Q^h.                     (2)
```

This is an integer. The literal block identity

```text
y_k=-(1-u)H_M(q)+q^M c_M y_(k+M)
```

and contact M prove that 2^(aM) divides I_B. All cleared
denominators are odd. This retains the denominator valuation loss
without requiring Q(0) odd or division by Q(q). Equation (1) gives

```text
|I_B|<2(|A_0|+4B_0) 2^E_k H D^(L+1).              (3)
```

For H<=2^(4M), put delta=alpha d-a in (2,3). Since alpha>3/2,

```text
r alpha d >= 7 alpha M > (21/2)M,
E_k+4M+delta M-r alpha d < -M/2.                  (4)
```

Consequently (3) is smaller than 2^(aM) for all sufficiently
large n, depending only on the fixed seed. Every such affordable
row must therefore have I_B=0. Two rows with independent evaluated
pairs contradict this, because B_0(1-u) is nonzero. A separately
proved literal non-equality for one row also suffices.

The conclusion uses the same rows, same cap L, same contact M and
same weight H throughout. It does not import the larger o(Md)
coefficient allowance available at a different window length.

## 2. The index belongs to the full affordable module

For a positive integer H, define

```text
Sigma_H={ (P_W,Q_W): W in ker_Z A, ||W||_infinity<=H },
S_H=span_Q Sigma_H,       N_H=Q[z] Sigma_H,
u_0=L+1,                 t_0=2L+2-M.
```

Map the integer cube [0,H]^(u_0) by A. Its image has at most

```text
product_(h<r)(u_0 H 2^h+1)
 <=(H+1)^r u_0^r 2^[r(r-1)/2]
```

points. Each fiber lies in an affine translate of S_H: subtract
one point of that fiber, and every difference is in Sigma_H.
If s=dim S_H, projection onto s suitable coordinates is injective
on that translate. A fiber consequently has at most (H+1)^s
points. Counting the cube gives the sharper defect bound

```text
t_0-s <= c(H),
c(H)=[r log_2(u_0)+r(r-1)/2]/log_2(H+1).           (5)
```

Suppose N_H has polynomial rank two. Let chi_H be the primitive
polynomial gcd, over all pairs in Sigma_H, of

```text
(P V-U Q)/z^M,
```

with all powers of z removed. Then

```text
deg chi_H <= t_0-s <= c(H).                        (6)
```

Here is the module argument behind this bound. A row-reduced basis
of N_H has degrees nu_0<=nu_1 and independent leading coefficient
vectors. Such a basis is obtained over Q[z] by cancelling dependent
leading vectors until the degree sum stops decreasing. A reduced
basis has predictable degree: the degree of a combination is the
maximum of its two summands' degrees. Since N_H is generated by
rows of degree at most L and has rank two, nu_1<=L. Its determinant
is z^M T, and

```text
dim(N_H intersect {degree<=L})
 =2L+2-(nu_0+nu_1)=t_0-deg T.
```

This space contains S_H. The basis determinant is the polynomial
gcd of all generating minors, up to a nonzero rational constant:
express generators in the basis for one divisibility, and express
the basis in the generators for the other. Removing powers of z
can only lower the degree. This proves (6), without assigning a
height bound to these field-level basis operations.

There is a finite generating replacement for the full affordable
set. Apply the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/_index|complete reduced-prefix lemma]]
directly to the integer weight lattice, with Euclidean cutoff
sqrt(u_0)H. It contains S_H and is generated by weight rows
of height at most 2^(u_0/2)sqrt(u_0)H. At H=2^M this is
2^(3M/2+O(log M)); in the rank-two branch its index polynomial
divides chi_H. This leaves (5/2)M-O(log M) logarithmic slack
inside the literal budget. It does not price the field-level
relations, their denominators or repeated root removal.

At H_0=2^M, (5) gives c(H_0)=O(M/d^2+1). Put R=Dz-x.
There is a pair in Sigma_(H_0) realizing

```text
mu_0=ord_R chi_(H_0)<=c(H_0).                     (7)
```

If mu_0=0, its two evaluated vectors already give the contradiction
in Section 1. If mu_0>0, Section 3 shows that a minimizing pair
cannot have a zero evaluated row. This is a selective input about
the whole cube. The gcd of a sampled collection of minors is only
an upper multiple of chi_H and cannot certify (7)'s minimum.

## 3. Polynomial operations in the actual weight lattice

If F is in Z[z], multiplication of a row by F(2z) preserves its
integer W coordinates, whenever the product stays under cap L.
For a term of degree i contributing to coordinate j, the extra
integer factor is 2^(i+e_(j-i)-e_j). Thus

```text
||rho(F(2z)v)||_infinity
 <=||F(2z)||_1 ||rho(v)||_infinity.                 (8)
```

The one-norm includes the factors 2^i. An unscaled multiplication
by z can leave this lattice.

If both coordinates of an integral contact row T vanish at q,
Gauss's lemma makes T/R integral. The shifted division obeys

```text
U=zT/R,       deg U<=deg T,       contact(U)>=M+1,
rho(U) in Z^(L+1),
||rho(U)||_infinity<=||rho(T)||_infinity/(D-2x).    (9)
```

For the weight assertion, write the denominator of T as R tau.
Descending from its leading coefficient, the equation
Q_j=D tau_(j-1)-x tau_j and oddness of D show
2^e_j divides tau_(j-1). With
sigma_j=tau_(j-1)/2^e_j, including zero endpoint terms, it gives

```text
D sigma_j=W_j+x 2^(e_(j+1)-e_j) sigma_(j+1).
```

Taking the maximum proves (9), since the extra factor is at most
two and D-2x>D/2. Division by R preserves order at zero, and
multiplication by z raises it. This proves membership and price
together. Applying (9) to a zero evaluated row of a pair minimizing
(7) would keep it in Sigma_(H_0) and lower that pair's R-order,
a contradiction.

For nonzero collinear evaluated rows v,w, suppose b is a nonzero
integer and F an integer polynomial such that

```text
F(2q)v(q)=b w(q),       deg F+deg v<=L.
```

Then the row and determinant identities are

```text
w_new=z[bw-F(2z)v]/R,
det(v,w_new)=b z det(v,w)/R.                       (10)
```

The row has contact at least M, integral weights and cap L. If the
old maximum weight height was H, the new maximum is at most tau H,
where

```text
tau=max(1,(|b|+||F(2z)||_1)/(D-2x)).               (11)
```

Each step removes exactly one R-root. Common-row divisions use
(9). These are the weighted operations needed in place of a bare
coefficient-height application of L772. Their algebra is complete;
the existence of relations at a useful price is not inferred.

For example, with actual degrees delta<=beta, let f,g be matching
coordinates, f(q)!=0, and set

```text
f_h=D^delta f(q),       g_h=D^beta g(q),
t=L-delta,             e=L-beta.
```

Any relation of this form requires b to be a nonzero multiple of
f_h/gcd(|f_h|,|g_h|D^e). Conversely this scale permits an integer
representative at 2q of degree at most t, because gcd(2x,D)=1.
Vacant degree can remove D-primary loss from this scale. It cannot
remove an arbitrary outside-D conductor, and the weighted one-norm
in (11) is an additional charge.

## 4. The exact selecting theorem still owed

Starting with a minimizing pair from (7), it is sufficient to
remove all its R-roots, allowing fresh pairs and other explicitly
priced operations, while keeping

```text
log_2 H_0 + total logarithmic price <=4M.           (12)
```

One sufficient construction would supply at most mu_0 operations
(10), each with tau<=(MD)^K for one absolute K. Equations (5)-(7)
would then give total logarithmic price O(M/d+d)=o(M), so both
terminal rows would have weight height 2^(M+o(M)). Section 1
would exclude a fixed rational seed on every cofinal plateau where
this construction succeeds.

This uniform bound is OPEN. Re-selecting from a larger affordable
module is allowed, but its minimum R-order must be recomputed or
bounded by the order already obtained; the obstruction cannot be
reset without accounting. An alternative row with a proved bounded
literal comparison is also allowed. It must belong to the same
priced window. The rank-one branch and the extension beyond this
logarithmic family remain separate gaps.

The attempted shortcut was to deduce (12) from the small defect of
the full affordable module. The linked control defeats that
inference outside the binary class even when every allowable fresh
pair is considered: the minimum root persists across the entire
budget. Positivity and continuous adjacent-ratio bounds also fail
to repair that generic implication. Both controls have bounded
positive models, so they are already outside the uncovered class
for a literal-exit argument. They do not decide the selective binary
theorem. No link excluding an additional arbitrary-choice word has
been proved.

The next meaningful test must use a property absent from those
controls. It can price a relation using the discrete ordered
ratios and the actual full module, or use literal equality to
construct a different affordable row with controlled real value.
For a proposed counterfamily, both binary membership and the
failure of available bounded-model exits are obligations. A large
charge on one supplied pair, a small sampled index, and a positive
model with a simple root do not decide this remaining question.

## 5. Selective relations and literal arithmetic

The [several-row construction](selective_relations/_index.md) reduces
the selecting problem to an integer relation among evaluation values
that does not annihilate the leading determinant coefficient. Its
shifted division lowers the minimum root order of the full affordable
module. This also permits a larger sufficient price: a logarithmic
charge at most d^2/16 per root gives total height logarithm at most
(97/32+o(1))M after the one-time complete-prefix inflation. The
entire price still fits below 4M. No uniform bound for that integer
relation is proved.

Properness and local literal arithmetic alone do not supply it. The
[large-comparison control](selective_relations/arithmetic_control.md)
has a positive integer comparison between 2^(2M) and 2^(2M+1), a
growing genuine preceding segment, and affordable defect at most six.
Every independently evaluated contact row exceeds coefficient height
2^(6M). This controls the whole cube, not selected pairs. Its first
future coefficient is negative, so it is not binary. It does not
establish an uncovered actual word or a global rational seed.

The [matrix-lift test](selective_relations/binary_matrix_lift.md)
fails in its integral form by parity. The
[full-prefix pole proof](selective_relations/matrix_normalization/paid_pole_exclusion/_index.md)
also excludes the determinant-one rational construction at degree
ceil(4M/(3d)): every inverse pays order Md denominator bits,
exceeding its O(M) coefficient budget. The
[polynomial-determinant successor](selective_relations/matrix_normalization/paid_pole_exclusion/nonconstant_determinant.md)
has a linear corrected-prefix equation and no polynomial Bezout
inverse. The conditional conductor and weight prices still compose,
but its binary prefix, literal comparison and coefficient price are
unsupplied. The actual supplier and global literal-exit alternative
remain open.

## Compatibility with the separate pole interface

There is also a complete-list comparison test that uses this exact
weight budget. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/projected_error|projected-error
construction]] applies the two evaluation functionals directly to
the integer weight prefix of Section 2. Its individual common-root
stripping uses (9), so every added row stays paid. Independent
evaluated pairs give literal separation without any relation or
angle estimate. In the collinear case their exact finite error ratio
rho_k gives y_k=(1-u)(rho_k-H_M(q)). Exact signed growth
requires |y_k|>=c_nu2^E_k, E_k>=M-1. Thus the bound
|rho_k|<=C2^(theta M), for theta<1, would suffice instead.
Its supply remains open. Evaluated rank one can occur in a rank-two
polynomial module, and no real relation is divided at zero integer
cost by this test.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/j2_substitution|exceptional-model pole substitution]]
uses a slightly different r, but its same-modulus proof only needs
r=o(M). It therefore also applies at r=ceil(7M/d), if a reduced
integer model with Q(0)!=0, delta<=r-v, contact K=M-v and
0<=v<r satisfies its input inequality

```text
|Q(q)|/N(Q)<2^(1-K-E),     E>=M-1.
```

For constant Q the relative evaluation is one and already
contradicts the displayed bound. Otherwise its determinant length
is at least M-2r, so the common pole modulus is eventually at
least 1/3 by L857. The relative
evaluation is then at least 10^(-r), contradicting the displayed
inequality. This is a conditional statement about those exact
models, not a deduction that the rank-two module supplies one.

The full open pole hypothesis would also have compatible constants:
(M/r)/log_2 r tends to 1/7>1/8, and its pole-width loss divided
by M tends to 7/4<2. Thus changing this window's r does not
create a numerical interface failure. The mixed-modulus hypothesis,
the exceptional-model supply and the rank-two selector remain
separate missing implications. No pole statement substitutes for
the weighted relation price (12).

## Evidence and standing

The sibling evidence checks the weighted operations and their full
repeated-root price on prescribed actual binary contacts, literal
integer forms on finite compatible seeds, and the full-module
controls at exact whole-plateau scales. The universal implications
and the countermodel's all-row bound are proved in the prose; finite
checks do not establish the selecting theorem.

All results here are author-recorded. There is no independent review,
new accepted exclusion, or standing change. The full L527 target,
the binary root selector, and nonlimiting chronological escape remain
open.
