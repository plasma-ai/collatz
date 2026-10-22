---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/remainder_coupling/phase_delay
title: A delayed character direction and its paired-coordinate repair
desc: |
  A duplicated sign source has a complete linear-remainder family whose
  escaping projection is still one dimensional. An exact projection and
  integral lift compare all its character minima with a smaller remainder
  lattice. A qualified control rejects one-step contraction and admits a
  quadratic-remainder repair; the source-uniform height estimate stays open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# A delayed character direction and its paired-coordinate repair

***

**Standing.** Elementary author arguments and exact finite checks by Plasma AI.
The attempted theorem is a source-uniform original-sign selector, obtained by
paying a nonzero character coset through simultaneous remainder extensions.
The deciding test below rejects a one-step sufficient estimate on an entire
qualified linear-remainder family. The paired-coordinate replacement is
proved as a projection and lift with explicit original norm bounds, and pays
that same finite input. It does not prove source-uniform selection.

## The estimate being tested

Use the [canonical complete families](construction.md) L_m and their
character-zero sublattices K_m. Suppose L_0 has rank two, q is any escaping
seed in it, and B_0 is a complete basis of K_0 with original Gram--Schmidt
trace T_0. A proposed local supplier for the [paid phase formula](reduction.md)
is

```text
min_(Q in q+K_1) ||Q||_2^2 <= r^8 T_0^(2/3)/4.          (P)
```

The quantifier is over the entire coset in L_1, and (P) is asserted for
every supplied complete old basis. The polynomial factor allows ordinary
rounding costs. No bound on a particular new basis is substituted for the
minimum. A lower bound N/2 on EVERY escaping member of L_1 disproves (P)
for a supplied old basis when

```text
8 N^3 > r^24 T_0^2.                                   (1)
```

This is stronger than the required favorable-level selector. Its failure
also does not refute the existential chain (SC) in the reduction account:
that chain can choose a larger initial frame, within its stated allowance.
Neither a single counterexample nor a failed local contraction refutes an
unspecified eventual bound.

## The source and the exact split

Let b_0,b_1,... be signs, F_b(Y)=sum b_j Y^j, and suppose its difference
sequence has an actual jump after 2s-2 terms. Assume its old normalized
connection C has degree s-1 and order s-1. Put

```text
a_j=b_(floor(j/2)+1),       Y=X^2,
r=2s-1,                    n=4s-4,
F_a(X)=(1+X)(F_b(Y)-b_0)/Y,
G_b(Y)=(1-Y)C(Y),           G_a(X)=(1-X)C(X^2).
```

These identities concern formal power series; division by Y removes the
zero constant term of F_b-b_0. The new difference series is D_b(X^2).
If C D_b=P modulo Y^(2s-2), substitution gives the new old pair
(C(X^2),P(X^2)). Coprimality follows by substituting in a Bezout identity.
Its exact order is 2s-2, since deg C(X^2)=2s-2 and
deg P(X^2)<=2s-4. The cross-polynomial minimality argument in the
construction proves this order on 4s-4 terms. Its next discrepancy is
the old nonzero discrepancy. Thus n is an ACTUAL new jump, and the
canonical centered connection is exactly C(X^2). In particular

```text
deg G_a=r,        deg V<=r,        pivot positions 1,...,r.
```

The only nonpivot coefficient is V(0). Since G_a F_a is an even series,
the pivot T has zero entries whenever its row and column have different
parity. It splits into Toeplitz blocks of sizes s and s-1. This is an
identity of the original integer system, including its modular prefix
errors; no exact rational prefix recurrence is assumed.

Write

```text
R=R_0(Y)+X R_1(Y),          V=V_0(Y)+X V_1(Y),
Q=Q_0(Y)+X Q_1(Y)=R-G_a V,
A=Q_0+Q_1,                 B=Q_0+Y Q_1.
```

Direct multiplication gives

```text
A=R_0+R_1-G_b V_1,        B=R_0+Y R_1-G_b V_0.          (2)
```

Both A and B have degree at most 2s-1. The odd and even original order
equations are respectively

```text
[A F_b]_j=0,       2s<=j<=3s-1,
[B F_b]_j=0,       2s+1<=j<=3s-1.                       (3)
```

For example the odd X-indices are 4s-1,...,6s-3, corresponding to
Y-indices 2s-1,...,3s-2 in A(F_b-b_0)/Y. The term b_0 A has no
coefficient at the resulting indices 2s,...,3s-1. The even indices
give the second line. This accounts for the endpoint shift in (3).

## A complete projection, with its lift and both norm bounds

For 0<=h<s define the integral family

```text
Xi_h={A=U-G_b W : U,W integral, deg U<=h, deg W<=s-1,
                      [A F_b]_j=0 for 2s<=j<=3s-1}.
```

Its square pivot is T_s[i,j]=[G_b F_b]_(2s+i-j), 0<=i,j<s.
The same old-jump calculation makes it invertible modulo p. Keeping
every coefficient of U and imposing every denominator congruence gives
the whole Xi_h, of rank h+1. The character is A(1)=U(1). This is a
staggered smaller window, not the standard M_s window; that distinction
matters in a source-level iteration.

For m=2h or 2h+1 with m<r, define

```text
pi:L_m -> Xi_h,       pi(Q)=Q_0+Q_1,
iota:Xi_h -> L_(2h),  iota(A)=A(X^2).                   (4)
```

Equation (2) proves that pi has the required integral degrees and
equations. Conversely, for A=U-G_b W take

```text
R=U(X^2),                    V=(1+X)W(X^2).
```

These have the required degrees and give iota(A). Its two projected
polynomials in (3) are both A; the second order interval is contained in
the first. Thus iota is an integral lift and pi iota is the identity.
Consequently

```text
L_m=iota(Xi_h) + ker pi,       an internal direct sum,
Q(1)=pi(Q)(1),                (ker pi)(1)=0,
H(pi Q)<=2H(Q),               ||pi Q||_2^2<=2||Q||_2^2,
H(iota A)=H(A),               ||iota A||_2=||A||_2.      (5)
```

The last two statements use disjoint even and odd coefficient positions
and (x+y)^2<=2x^2+2y^2. They price ORIGINAL coefficients. No inverse
pivot norm or denominator is omitted from the lift.

For any fixed nonzero residue c modulo p, let h_c and mu_c be the least
height and squared Euclidean norm, respectively, in that character
class. Equations (4)--(5) prove

```text
h_c(Xi_h)/2 <= h_c(L_m) <= h_c(Xi_h),
mu_c(Xi_h)/2 <= mu_c(L_m) <= mu_c(Xi_h).                 (6)
```

All these minima are finite: a p-unit common denominator times the
constant-remainder section supplies each character class. Formula (6)
compares the complete integral families, not selected vectors or a
determinant root. Increasing m from 2h to 2h+1 changes the escaping
minimum by at most the fixed factor allowed in (6). A large gain first
becomes possible when a new coordinate reaches Xi_(h+1).

This identifies the source of the failed phase estimate. At m=0 and 1,
the image is the SAME rank-one lattice Xi_0. Its character-zero image
has index p. An extension vector in K_1 can be changed by an old K_0
vector so that its image is zero. This integral extension contributes
nothing to the expensive quotient, while an escaping seed has a nonzero
residue there. Its tangential and orthogonal parts can each have nonzero
projection, which cancel. Any purported
cheap phase hit must pay both parts and the retained nonzero image of
the resulting Q. A small normal spacing alone cannot pay that quotient
direction. The two-charge displacement identity therefore admits exact
character persistence even on the source domain.

## The qualified whole-family failure

The literal input in `evidence/assets/doubled_source.json` is the displayed
duplication of `evidence/assets/source.json`, with s=3072. It contains
all 18430 signs used by the r=6143 window. The exact checks give

```text
p=5,  n=12284,  old order=6142,  post order=6143,
L_p(3r-1)=9214,    ranks r and r+1,    deg G_a=r,
max(1750R-231(i+k))=28532 < 25r=153575.
```

The signed-score maximum is over both signs and all maximal runs in
[1,3r]; there are 63617999 such runs. Its witness is i=14,k=14,R=20
with the positive sign. The exact bound 243^250>2^1981 implies
beta>231/250, so this certifies E_r<r/10. The order certificate also
proves 5L_p(3r-1)>=6r-5. All qualifications concern this same prime
and actual level. L809's
[[theory/g2_divergence/L809_principal_block_certificate/bounded_score_extension|bounded-score continuation]]
puts this prescribed prefix inside a computable aperiodic source with
eventually low score; it supplies no unbounded bad levels.

Here Xi_0 is exactly Z A_*. To construct its primitive generator, solve
the square pivot for constant U, take the least common denominator D,
and put A_*=D-G_b W. The checker verifies gcd(D,coefficients of W)=1.
The polynomial A_* is primitive as well: its content divides A_*(1)=D,
and Gauss's lemma applied to primitive G_b would otherwise divide W
by the same content, contradicting the displayed gcd.

The exact generator has 31537-bit height and squared norm N of 63083
bits; A_*(1) is a unit modulo 5. Every escaping Q in the ENTIRE L_1 has
pi(Q)=k A_* with a nonzero integer k. Hence

```text
||Q||_2^2 >= N/2 > (2r+1)2^(10r).                      (7)
```

Every such Q has H(Q)>2^(5r). The leading coefficient of G_a is -1,
so integral polynomial division shows that this also covers every integer
kernel polynomial with rational remainder degree at most one, including
primitive normalization and every change of integral basis.

For (P), the evidence constructs a COMPLETE old basis. The lift iota(A_*)
generates the entire projection image. The kernel of pi in L_0 is one
primitive integer line, obtained from the size-(s-1) block with its one
free coefficient. These two vectors form a complete basis by (4).
The index-p character kernel and its exact original trace T_0 are then
computed. Inequality (1) is checked with integers after clearing the
positive denominator of T_0. This rejects (P) over its whole proposed
coset; it is not an inference from a tall displayed vector.
The full exact N, literal sum, old trace and paired-plane parameters are
retained in `evidence/assets/delayed_certificate.json` and regenerated
from the literal source by the checker.

## Paired-coordinate repair and its limit

At h=1 the complete Xi_1 is a plane. Its two exact denominator
congruences are imposed simultaneously, with the full lattice algorithm
from the construction. The reduced ORIGINAL A vectors lift by (4) to
quadratic-remainder members of L_2. Both lifts satisfy the original
order equations, escape modulo 5, and have H^2<=2^(6r).
Their heights have 15768 and 15769 bits, and their characters are 4 and 1.

Thus a paired-coordinate step repairs the same qualified window that
defeats the entire linear-remainder family. This is not a full rational
span of the rank-(r+1) original kernel. It supplies two actual integral
escapes and an exact reduction for every legal h in (6).

A separate useful transfer pays the staggered endpoint when a short full
span is available. Suppose the base standard kernel at level s has integer
generators q_i spanning its rational kernel, each of height at most H.
Choose q_j with q_j(0)!=0 and form

```text
w_i=q_j(0)q_i-q_i(0)q_j,                 H(w_i)<=2H^2.  (8)
```

These span its intersection with q(0)=0. If that functional vanishes on
the whole space, use the original generators instead. Dividing each w_i
by X gives integer polynomials A of degree at most2s-1 with
[A F_b]_j=0 on 2s,...,3s-1. Their lifts A(X^2) lie in the doubled
original kernel with the same height. This transfer uses the original
order equations directly; it does not require integral division by a
nonmonic G_b or assert that every transferred A belongs to Xi_h.

This subspace contains an arbitrary-height same-prime escape. Indeed the
base pivot shifts XG_b,...,X^sG_b are supported on the constant-zero
coefficient coordinates, have sum zero, and map invertibly onto F_p^s.
They prove full row rank on those coordinates. Start from X and subtract
a rational combination of these shifts to cancel its row image. This
leaves its value at one equal to1; clearing the p-unit pivot denominator
gives an integral escape with constant coefficient zero. Thus the same
restricted column set is untrapped at this prime.
The [rational-frame rounding argument](reduction.md) therefore supplies
an integral escape in the doubled source with height at most

```text
p(s+1) H^2.                                             (9)
```

The loose factor covers both a prescribed nonzero residue and rounding a
seed when every short frame member has zero character. Thus H<=2^(cs)
with c<5 gives, for any fixed c' with c<c'<5, a doubled-source escape
within 2^(c'r) for sufficiently large s. This is a proved conditional
transfer from a FULL short base span. It neither constructs that span
nor upgrades an arbitrary single base selector to such a span.

There is a weaker sufficient input than a full span. Suppose two integer
base-kernel vectors q,u, each of height at most H, satisfy

```text
q(0)u(1)-u(0)q(1) != 0 modulo p.                        (10)
```

Then w=q(0)u-u(0)q has constant coefficient zero, nonzero character,
and height at most 2H^2. Thus A=w/X and Q=A(X^2) give an original
escape of height at most 2H^2. No full base span is needed. The exact
mixed vectors on the two base controls have evaluation pairs
(q(0),q(1)) modulo 5 equal to (2,3),(4,2),(1,3) at r=570, and
(2,3),(4,3),(4,1) at r=3072. The first two determinants are 2 and 4,
respectively. These are finite transversality checks. An arbitrary single
escape need not satisfy q(0)=0 or supply the second direction in (10).
Only the larger base control supplies the qualified doubled window used here.

The direct attempt to turn the paired construction into an unconditional
rate stops at a specific step. The complete Xi_1 plane has an exact
original Gram determinant, but that product does not bound its escaping
minimum. In a Gauss-reduced basis u,v, a character-zero shortest vector
can leave the escaping vector in the longer direction. Equations (2)--(6)
remove the artificial extra direction; they give no uniform bound on this
remaining anisotropy or the two-functional transversality budget (10).
For general sources there is also no supplied
projection pi or integral lift of norm one. Both obligations are visible
before any further extrapolation from the finite repair.

## Post-mortem and surviving link

The one-coordinate attempt failed because the new direction lay in the
literal character-zero kernel of a whole-family projection. This is a
source-specific integral resonance, compatible with the actual jump,
surplus and low score. A new basis, primitive normalization or a different
point in L_1 cannot repair (7).

The replacement groups coordinates before measuring character progress.
It proves a bounded integral retraction and prices its complete lift in
original coefficients. It also makes the same finite window affordable.
The [even-block extension](block_reduction.md) proves that a sufficiently
long delay of this exact form has a compensating smaller determinant:
block length k>=log_2 s gives original rate 9/2. Its fixed-source boundary
and the unpaid bounded-block case are stated there.
The source-uniform link remains open: one still needs a quantitative
coupled reduction on favorable windows of EVERY source, allowing such
delays, with a single rate below five. Requiring contraction at every
coordinate or a short frame of every intermediate space is unnecessary
slack. The fixed-source favorable-subsequence selector is not refuted.

**Verification record.** Elementary author proofs of (2)--(6), the complete
projection-line lower bound, and the conditional transfer (8)--(9), with
exact finite evidence for the one specified qualified window. No independent
review or new claim tier is asserted.
