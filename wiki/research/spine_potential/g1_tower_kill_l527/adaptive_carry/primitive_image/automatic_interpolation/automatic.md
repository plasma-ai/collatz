---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/automatic
desc: Exact automatic-theta coupling has no finite linear shift closure; dyadic splitting has growing functional rank and a separate open height problem.
tags: []
sources: []
created: 2026-10-26T22:50:00Z
updated: 2026-10-26T22:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/automatic

***

The definitions of the depth tape and $\alpha_D$ are in
[the calibration](calibration.md). The
[[theory/g1_tower/L3198_automatic_theta_independence/_index|finite-alphabet independence lemma]]
supplies the functional theorem below. Every evaluated suffix in this
account is read in $\mathbb Q_2$; coefficient heights use ordinary absolute
values. Function identities may be read formally.


## 2. The actual coupled mixture has no finite linear q-difference closure

Use q=2/3, r=q^6, R=q^24=r^4, an aligned phase anchor n=4s, and
D=d_n=4+6s. For fixed gap g put

    x=2^(4g) q^(4D-9),
    a1=2^g q^(D+1), a2=2^(2g) q^(2D+4), a3=2^(3g) q^(3D+9).

The generating function of the four-term block coefficients is

$$
\begin{aligned}
H_s(z)={}&T_R(xz)+\tfrac56 a_1T_R(xrz)
 +\tfrac56 a_2T_R(xr^2z)+a_3T_R(xr^3z)\\
&+\tfrac16 a_1F_{R,s}(xrz)+\tfrac16 a_2F_{R,s}(xr^2z).
\end{aligned}\tag{2}
$$

Its 2-adic value H_s(1) is the suffix alpha_D defined in [the calibration](calibration.md). The six
functions in (2), together with 1, are linearly independent over Q(z), by
L3198 with h=4.

There is no nontrivial finite identity

    sum_i A_i(z) H_s(q^i z) = B(z),  A_i,B in Q(z).       (3)

To prove this stronger shift statement, use L3198 with r=q and h=24.
If I is the largest shift with nonzero A_I, substitution of (2) into (3)
leaves the automatic function F_(R,s)(x q^(I+12)z) with the unique nonzero
coefficient a2 A_I/6. This contradicts the mixed independence lemma.
It includes shifts by r or R as special cases.

Thus a fixed finite linear q-difference system cannot be obtained merely
from the two-state Thue--Morse recursion. This does not rule out a growing
system, nonlinear relations, relations in additional parameters, or
dependencies at a single rational value of z.

In particular, (3) does not prove alpha_D irrational. Even a function with
no relation (3) can have a rational value: (1-z)H_s(z) has value zero at
z=1 and still has no relation of this form. Such a relation would multiply
A_i(z) by 1-q^i z and give the forbidden relation for H_s. Both real and
2-adic evaluation at z=1 converge for the present theta series.

## 3. Exact dyadic splitting, including shifted tails

Let B=2^b and write s=Bv+a, 0<=a<B. Splitting n=Bm+j gives

    F_(R,s)(z) = sum_(j=0..B-1) epsilon_((a+j) mod B)
       R^(j(j+1)/2) z^j
       F_(R^(B^2), v+floor((a+j)/B))
         (z^B R^(Bj+B(1-B)/2)).                         (4)

The quadratic exponent equality and
epsilon_(B(v+m)+a+j)=epsilon_((a+j) mod B)
epsilon_(v+m+floor((a+j)/B)) prove (4) coefficient by coefficient.
Ordinary T has the same splitting without the signs or tail offsets.
The shifted-tail clause matters at the specified anchors s=3,5,10.

Applying (4) to (2) gives 4B ordinary and 2B signed component functions.
This component count cannot be collapsed by linear identities over rational
functions.
For completeness, put

    r_B=r^B, R_B=R^(B^2)=r_B^(4B),
    x_B=x^B R^(B(1-B)/2), w=z^B.

The ordinary arguments are x_B r_B^i w for all 0<=i<4B, so they form
the full independent ordinary set of L3198 with h=4B. The signed
arguments have indices i=k+4j, k in {1,2}, 0<=j<B. Their tail index is
v or v+1. Convert the second tail to the first using

    F_(R_B,v+1)(u) = [F_(R_B,v)(u/R_B)-epsilon_v]/u.

This replaces i by i-4B for that component and adds a rational term.
All 2B resulting signed indices are distinct, since the original indices
were distinct modulo 4B. Section 1 now gives independence of all 6B
components modulo Q(w). It also holds over Q(z): after clearing rational
denominators, separate a polynomial in z into its B residue classes modulo
B and apply the independence in w to each class.

This is a rank statement for this exact decimated function representation.
It is not a lower bound on every possible approximation algorithm or on
the primitive coefficient height of an evaluated form. Increasing B has
not been ruled out. The estimate needed for such a growing system remains
arithmetic, not a consequence of the finite automaton state count.

There is also no extra independent rationality premise from moving to many
anchors of the same tape. For any number k of phase advances,

$$
\alpha_n=\sum_{j<k}2^{gj}q^{K_j}
 +2^{gk}q^{K_k}\alpha_{n+k}.\tag{5}
$$

Thus rationality of each later alpha is the same single premise transported
through a rational affine map. In the six-component representation this
can be checked without appealing to (5). After l four-phase advances,
x changes to xR^l and a_i changes to a_i r^(i l). The usual tail identity
for both T and F_s expresses the component at that new anchor as its old
component minus its finite head, divided by

    R^(l(l+1)/2) (x r^i)^l.

Its new coefficient a_i r^(i l) cancels the r^(i l) in that denominator.
Hence the whole six-component coefficient vector is the old one times
the single factor [R^(l(l+1)/2)x^l]^(-1). All such anchor rows have rank
one after their rational heads are removed. These identities do not isolate
individual ordinary or automatic values. This rejects the extra-anchor
repair as an algebraic-rank construction, not a claim that extra anchors cannot
help an approximation construction which pays for its coefficients.

## 4. Common-multiplier requirement and tested growing forms

Write e_l for the block coefficients of H_s and

    E_j(w) = sum_(l>=0) e_(Bl+j) w^l, 0<=j<B.

Then H_s(z)=sum_j z^j E_j(z^B), and alpha_D=sum_j E_j(1).
The functions E_j are independent over Q(w) modulo Q(w): each contains
its own nonzero automatic components in the independent list of section 3.

Therefore a formal combination of separate approximations can give a
single affine form in sum_j E_j(w), with only a rational remainder, only
when all its component multipliers agree. Explicitly,

    sum_j C_j(w) E_j(w) = C(w) sum_j E_j(w)+A(w)

forces C_j=C for every j and A=0. Unequal denominators may still be
combined after taking a common denominator; that common cost is not free.
Nor does this statement forbid cancellation among finitely many residual
coefficients with a common multiplier.

The first explicit growing construction uses d=B N and
beta(w)=1+sum_(i=1..d)b_i w^i. Require

    [beta E_j]_k=0, d<k<=d+N, for every j.

There are BN=d equations. Where this normalized system is solvable, put
A_j=[beta E_j]_(<=d). Evaluation gives the
single form

    beta(1) alpha_D - sum_j A_j(1).

Every test solves the rational system, verifies each equation exactly,
clears both coefficients together, and removes the complete coefficient
gcd. No individual E_j(1) is asserted rational. A second construction
allows cross-channel cancellation: apply scalar degree-d diagonal Padé to
sum_j E_j(w), so its d canceled coefficients are k=d+1,...,2d.

Tested B,N=(2,1),(2,2),(4,1),(4,2), both constructions, at phase anchors
12,20,40 (depths 22,34,64). All tested systems are nonsingular; no
all-order normality theorem is asserted. All 24 original-seed surpluses are
negative.
The largest at each anchor is the separate-channel B=2,N=1 row:

| phase anchor | original valuation | primitive height bits | surplus interval |
| --- | --- | --- | --- |
| 12 | 1565 | 2455 | (-890,-889] |
| 20 | 2187 | 3380 | (-1193,-1192] |
| 40 | 4162 | 6336 | (-2174,-2173] |

For the further shape repair, scalar Padé on the original four-term block
series has denominator degree N, numerator cutoff L, and N vanishing
coefficients k=L+1,...,L+N. Tested N=1,2,4,6 and L=2N,3N at all three
anchors. All 24 full original-seed surpluses are negative. The largest
at each anchor occurs at N=1,L=2:

| phase anchor | original valuation | primitive height bits | surplus interval |
| --- | --- | --- | --- |
| 12 | 729 | 1019 | (-290,-289] |
| 20 | 1159 | 1652 | (-493,-492] |
| 40 | 2654 | 3895 | (-1241,-1240] |

For every one of these 48 forms, the local primitive coefficients U,V have
opposite signs. Since the original positive-bank prefix is affine with
positive multiplier and positive offset, its pulled-back original seed
root is negative. In particular, none was discarded as an actual positive
integer root. All full pullback gcds are one in this sample. Thus the
failure in these rows is height, not root capture or an omitted content
division. These finite results are not a bound on the complete family or
on the complete primitive carry image.

The displayed heights are ordinary two-coefficient heights. No unproved
identification with the weighted carry quotient is used. If a cofinal
nonzero family with unbounded surplus in this ordinary norm were proved,
the elementary fixed-integer ceiling |aM+b|<=(M+1)(|a|+|b|) would itself
give a contradiction. That lower family is not supplied by the tests.

## 5. Checks, controls, and the exact open link

The modular finite closure checks use prime 1000003, s=0,3,5,10 and
(shift bound, coefficient and right-side degree)=(1,1),(3,2),(7,1),
(7,2),(7,3), with coefficients through index 139. Every automatic matrix has full
column rank. The ordinary-mixture control has ranks 15 of 16, 19 of 24,
and 23 of 32 for the last three templates. This checks the separation
predicted by the proof; the infinite statement is proved in L3198,
not inferred from those ranks. Equation (4) has 6400 exact coefficient
checks, including nonaligned s. Six-component moving-anchor pullbacks have
16 exact proportionality checks.

All 48 reported valuations are rechecked by a second algorithm against the
original seed residue computed by composing the full shortcut-x parity
prefix, without the alpha-series residue formula. The original pair and
height were recomputed through the y=x+1 affine prefix, independently of
the odd-bank pullback used by the constructors. The entry point requires every comparison to pass.

The signed control coordinate remains y=(a-2)x+eta: odd steps multiply
by a/2 and even steps send y to (y+eta)/2. Exact cycle checks retain
3x-1: (5,7,10), and 5x+1: (13,33,83,208,104,52,26), with the
five-map state filter y=1 modulo 3. Their depths are bounded. The actual
seed-seven form remains Delta(s)=9(s-7)/4096, zero at the original s=7.

The sign-dependent hypothesis is explicit. The general bank identity is
2^(g+d')m'=a^d m+eta(2^g-1), and the formal inverse-series value is
alpha=-a^D m/[eta(2^g-1)]. For eta=-1, an actual positive bank has
positive alpha. Thus the positive alpha root of a form with opposite local
coefficient signs need not be excluded; the positive-offset argument used
for the 48 plus-map forms does not transport to this control. For a=5 the
original affine coordinate is 3M+1, not M+1, before any content division.

The functional obstruction is also valid with q=2/5, or with the offset
sign changed; it proves no orbit exclusion. The arithmetic-ramp positive
height margin in [the calibration](calibration.md) fails for multiplier five. No control is
discarded by declaring its actual integer root inadmissible.

Closed link: finite linear q-difference compression of the automatic theta
mixture is impossible. The stated growing common-multiplier and
off-diagonal constructions have been completed and tested, with no useful
surplus at the tested parameters.

Open link: produce an explicitly controlled sequence of common-multiplier
forms, or another original-bank construction, whose full primitive
valuation-minus-height tends to infinity and whose root is excluded for
the same original positive integer. Functional rank, the dyadic identity,
and finite normality do not give that arithmetic estimate. No claim is
made that it is false for the growing system. Even a successful theorem
for this automatic ramp would leave all-H1 occurrence, including shallow
bursts, open.
