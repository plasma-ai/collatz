---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/remainder_coupling/reduction
title: Simultaneous reduction with the modular character paid
desc: |
  Rigid shifts expose an unpaid boundary correction. Rounding in a full
  modular character kernel pays the original norm and the character together.
  An exact extension identity isolates the missing phase estimate, and a
  logarithmic contraction would supply a source-uniform exponential rate.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Simultaneous reduction with the modular character paid

***

This is an author argument by Plasma AI. Use the complete
[canonical chart](construction.md), and measure all norms on the ORIGINAL
coefficient vector of Q. Write H for its maximum absolute coefficient
and ||Q|| for its Euclidean norm. A parameter-space Gram matrix cannot
replace this norm.

## Exact consecutive-remainder transport

Let Q=R-GV belong to the chart at m<=e-2. A transport with remainder
exactly XR must have the form

```text
Q'=XQ+GU=XR-G(XV-U),             deg U<=d+1.
```

Its degree is at most 2r exactly when U_(d+1)=V_d. Since the rows of
MQ vanish, the remaining equations are

```text
[GUF]_(2r+1+i)=-[QF]_(2r) if i=0, and 0 if 1<=i<r.   (4)
```

They give membership in the original kernel and Q'(1)=Q(1). Conversely,
every integral chart vector with remainder XR gives U=XV-V', satisfying
these equations and the endpoint condition. Thus the correction family
is exactly the whole fixed-remainder fiber, not a selected section.

The original norm always obeys the conditional estimate

```text
H(Q')<=H(Q)+W H(U).                                    (5)
```

The attempted sufficient bound H(U)<=2(2r+1)H(Q) would give
H(Q')<=K H(Q), K=1+2(2r+1)W. Its failure predicate is

```text
min_(whole fixed-remainder fiber) ||Q'||^2
                         >(2r+1)(K H(Q))^2.             (6)
```

The [complete affine-line certificates](controls.md) prove (6) at both
supplied p=5 windows. Therefore no correction in the asserted family
satisfies the proposed bound. The equations (4) and estimate (5) remain
valid. The failure is of the polynomial correction estimate, not of the
source-uniform selector. Dividing the result by content changes the fixed
remainder and is outside this transport rule.

Allowing R=tX, rather than prescribing t, does not repair the large
control: that whole plane also exceeds rate 5. Allowing both coefficients
but fixing Q(1) at its least positive value2 still fails there. The
surviving construction must let the literal sum vary while keeping its
required nonzero residue.

## Rounding in a modular character kernel

Let L be any integral lattice of original kernel vectors in a rational
space W, and let chi:L->F_p be their sum modulo p. Supply an escaping
q in L and independent integer vectors b_1,...,b_k in ker chi spanning
W over Q. They need not be a basis of the entire character kernel.
Let b_i^* be their exact Gram--Schmidt vectors and put

```text
d_i=||b_i^*||^2,                 T(B)=sum_i d_i.
```

Starting from q, for i=k,...,1 subtract the nearest integer multiple of
b_i to its current b_i^* coordinate. The final Q is integral, in the
same original kernel, and has chi(Q)=chi(q)!=0. Orthogonality gives

```text
Q=sum_i f_i b_i^*,       |f_i|<=1/2,
||Q||^2=sum_i f_i^2 d_i<=T(B)/4,
H(Q)<=sqrt(T(B))/2.                                   (7)
```

Every subtraction preserves chi. Later subtractions do not alter the
already rounded higher orthogonal coordinates. This proves (7) without
an assumed integral normalization or a bound on a separate Cramer column.
The exact energy sum_i f_i^2 d_i can be smaller than the trace bound;
it is the full cost of the particular coset, not a product of minima.

Given a complete basis of L with a nontrivial character row, the congruence
algorithm of the construction produces the complete index-p coefficient
lattice for ker chi. Its ORIGINAL images are a usable B. A unimodular
reduction of their original Gram matrix preserves this completeness.
Reduction in parameter coordinates would not establish (7)'s budget.

There is also no need to demand a short integral basis when a short rational
frame is available. Suppose integer q_1,...,q_k span W, H(q_i)<=H_0,
and W contains an integral escaping seed. If one q_i escapes, it suffices.
Otherwise all q_i have zero character. Express the seed as sum t_i q_i
over Q and subtract sum round(t_i)q_i. This is an integral escape and
has height at most k H_0/2. To prescribe the seed's particular nonzero
residue when an individual q_i already escapes, a centered scalar of
absolute value at most(p-1)/2 suffices. Thus a short full rational frame
can pay the character with only a polynomial factor. This is an implication
from a supplied short frame, not a proof that such a frame exists.

## The exact cost of adding a remainder coordinate

Consider consecutive complete integral families L_m,L_(m+1), either the
whole charts or the explicitly restricted families Lambda_m^a. Their real
spans W_m,W_(m+1) differ by one dimension. Let

```text
K_m={Q in L_m:chi(Q)=0},          K_(m+1) likewise.
```

The old escaping seed remains available in L_m. The new remainder
coefficient maps L_(m+1) onto h Z for a positive integer h. It has kernel
L_m. It maps K_(m+1) onto the SAME h Z: subtracting a suitable multiple
of the old escaping seed removes the character without changing the new
coefficient. Its kernel in K_(m+1) is exactly K_m. Therefore an integral
lift w in K_(m+1) of h gives

```text
K_(m+1)=K_m+Z w,                       a direct sum.    (8)
```

Let b_1,...,b_k be a complete integer basis of K_m, B its original
Gram matrix, and decompose

```text
w=sum_i alpha_i b_i+w_perp,           eta^2=||w_perp||^2>0,
q=sum_i beta_i b_i.
```

Here q is the old escaping seed. Since p q is in K_m, p beta is
integral, while beta is not integral: it is a nonzero p-torsion point
in W_m/K_m. Every vector in q+K_(m+1), with signs of the parameters
chosen for convenience, has the exact norm and character

```text
Q=q-sum_i z_i b_i-t w,                    z in Z^k,t in Z,
chi(Q)=chi(q)!=0,
||Q||^2=(beta-z-t alpha)^t B (beta-z-t alpha)+t^2 eta^2.  (9)
```

This proves the quantitative implication: a hit of the torus point beta
with tangential cost at most delta^2 and |t|<=T gives an original
escaping Q with H(Q)<=sqrt(delta^2+T^2 eta^2). The integer multiplier
cost is part of the bound. An unpriced dense orbit is not sufficient.

All data in (9) are rational and can be computed exactly. A Hermite
reduction of the new remainder row proves the entire image h Z and the
whole old kernel; checking only a chosen lift w would omit those
completeness obligations. In the [two controls](controls.md), the short
modularly rounded output satisfies (9) with both costs paid.

The primitive normal spacing eta does not specify the tangential phase
alpha. Nor does a small product of orthogonal lengths bound their sum.
The elementary extension argument gives a basis with trace
T(B)+eta^2: append w after the old basis. Reducing its old coordinates
also gives ||w_reduced||^2<=eta^2+T(B)/4. These are additive estimates,
not a contraction of the inherited expensive directions. Obtaining such
a contraction requires simultaneous rebasing that uses alpha. This is
the exact failure point of a proof based only on determinant ratios and
nearest-plane reduction in the old space.

## What the source equations say about consecutive columns

There is an exact relation to the original Toeplitz pivot, beyond the
abstract extension identity. Let Z be the r by r downward shift, let
e_0,e_last be the first and last coordinate vectors, and put

```text
rho_j=b_(N-1-j),                    0<=j<r,
t_r[i]=b_(N+i-r),                   0<=i<r.
```

Checking each entry gives the rank-two displacement identity

```text
T Z-Z T=e_0 rho^t-t_r e_last^t.                         (10)
```

The vector t_r is a virtual next column; it need not be a legal retained
coefficient of V. This distinction is essential at the degree boundary.
For the rational unit-remainder section, define

```text
u_j[i]=a_(2r+1+i-j),      v_j=T^(-1)u_j,
h=T^(-1)e_0,             k=T^(-1)t_r,
delta_j=a_(2r-j)-rho^t v_j.
```

Since u_(j+1)=Z u_j+a_(2r-j)e_0, (10) proves

```text
v_(j+1)=Z v_j+h delta_j+k (v_j)_last.                  (11)
```

This exposes precisely the two rational charges that a simultaneous
integral combination must manage. It does not make their individual
sections cheap. For example, with v=H(v_j), the direct bound is only

```text
H(v_(j+1))<=v+H(h)(1+r W v)+H(k)v.                     (12)
```

Neither H(h) nor H(k) has a paid uniform bound here. They have the same
possible determinant denominator as the old sections, while delta_j
itself contains those denominators. The fact that the result of (11) has
a common denominator dividing det T is exact cancellation, not an upper
bound for its primitive integral numerator. Applying (12) separately and
then H(Q)<=H(R)+W H(V) leaves the original r log r cost unpaid.

Thus the attempted source-specific proof reaches (11), but not (SC).
The [delayed-character reduction](phase_delay.md) proves that these two
charges admit an exact resonance: a new coordinate can have zero displacement
in the entire expensive character quotient. Its paired-coordinate lift
repairs the specified input. The [block version](block_reduction.md) also
pays the determinant compression when a delay is sufficiently long.
The remaining supplier must exploit the TWO charges in simultaneous integer
combinations while maintaining the remainder-sum character. It must bound
the resulting original vectors or the paid phase hit in (9), rather than
iterate separate bounds on the rational columns. The complete Gamma_m
congruences remain necessary throughout.

## A sufficient contraction and the rate it would prove

The following is an OPEN sufficient estimate, not a theorem inferred from
the preceding parametrization. Fix one nonpivot coefficient and use
Lambda_m^a from the construction. At a qualifying level r>=4, set

```text
u=floor(log_2 r),                 0<=m<=u-1.
```

Low score proves that all these families exist. Seek character-zero
integer frames B_m spanning their real spaces, with original traces T_m,
whose first frame obeys construction (3) and whose consecutive costs obey

```text
T_(m+1)<=r^8 T_m^((m+2)/(m+3)),       0<=m<u-1.        (SC)
```

The exponent 8 is a fixed polynomial allowance in this proposed sufficient
estimate. No derivation of (SC) from the source conditions is available.
Replacing 8 by any other fixed exponent would give the same asymptotic
implication. It is essential that T_m prices original character-zero
vectors and that the frames span the space containing the escaping seed.

Here is the full conditional calculation. Put k=m+2. Multiplying the
logarithm of (SC) by m+3 and summing gives

```text
log_2 T_m <= (2/k)log_2 T_0
              +(8 log_2 r/k) sum_(j=3)^k j.             (13)
```

Since p<=23 and W<=22r, construction (3) gives

```text
log_2 T_0<=3r log_2 r+2r log_2 22+O(log r).
```

At m=u-1 one has k=u+1>log_2 r. Formula (13) yields

```text
log_2 T_(u-1)<=6r+O(r/log r+log^2 r).
```

Applying (7) to the original escaping seed therefore gives
H(Q)<=2^((3+o(1))r), and in particular H(Q)<=2^(4r) for all
sufficiently large levels on which (SC) holds. The constants are uniform
in the source. An explicit sufficient threshold for the rate 4 conclusion
is r>=4096. Indeed, p^2+1<=530, 2r+1<=3r, 1+W<=23r and 484<512 give

```text
T_0<2^(20+9r) r^(3r+3).
```

For u=floor(log_2 r)>=12, k=u+1 and x=log_2 r<k, (13) then gives

```text
log_2 T_(u-1)<6r+18r/13+10+4(u+1)(u+2)<8r.
```

For the last inequality, 10+4(u+1)(u+2)<=2^(u-1)<=r/2 follows at u=12
and persists by induction: that quadratic expression grows by less than
a factor two at each increment. Finally 6+18/13+1/2<8. Thus the entire
original rounding allowance is paid, conditional on the whole chain (SC).

L811 would supply the needed unbounded levels if (SC),
or the final energy bound it implies, were established on an unbounded
subset of its outputs. This proves the conditional rate with all costs;
it does not prove its supplying estimate.

Only the first m=0 to1 comparison of (SC) is checked on the two supplied
windows. It is checked exactly as T_1^3<=r^24 T_0^2, using complete
original character-kernel bases. No higher-m or unbounded inference is
drawn from those comparisons.

The strongest useful next test concerns the phase in (9): derive a
source-dependent arithmetic relation between a BLOCK of phases and the
p-torsion target beta that pays a hit, including their orthogonal cost.
The complete r=6143 control rejects the local coset bound (P) in the
delayed-character account. It does not refute (SC), whose initial frame
is existentially chosen. A proof of (SC) would pay the cost for a full frame.
A cheaper hit of beta at a favorable m is sufficient for the target and
may survive even when a full-frame estimate fails.

## Post-mortems and scope

1. **Fixed shifted remainder.** The boundary correction is integral and
   character-preserving, but its proposed polynomial cost is false over
   the entire affine fiber. The failure cannot be repaired by choosing
   another representative in that fiber. Move to simultaneous remainders.
2. **Least positive literal sum.** Keeping both linear coefficients but
   normalizing their sum to2 still leaves the large control's whole affine
   plane too tall. The actual selector asks only for a nonzero residue;
   preserving a literal generator is an unnecessary extra constraint.
3. **Normal spacing or determinant alone.** The valid extension estimate
   is additive. It does not shrink the old large directions. This is a
   failed sufficient derivation, not a qualifying counterexample to (SC).
   A replacement must price the phase in (9), or prove another simultaneous
   original-coordinate reduction.
4. **Contraction at every coordinate.** An exact source projection shows
   that the entire m=1 family can keep the same expensive rank-one character
   image as m=0. This defeats the quantified local coset estimate (P),
   including all integral rebasings. Grouping coordinates repairs that
   finite input. Long block delays have a paid smaller determinant, but
   bounded block lengths leave the smaller staggered height problem open.

**Verification record.** The displayed conditional implications and exact
extension identities are elementary author arguments. The contraction (SC)
and the source-uniform character-cost bound remain open. Finite evidence
has precisely the scope in [its account](evidence/_index.md).
