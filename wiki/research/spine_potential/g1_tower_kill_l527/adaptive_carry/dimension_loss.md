---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/dimension_loss
desc: |
  The open actual-chain dimension loss, its source limitation, and an
  explicit uniform arithmetic budget from Thue-Morse reset blocks.
tags: []
sources: []
created: 2026-10-26T10:30:00Z
updated: 2026-10-26T15:47:18Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/dimension_loss

***

The target is L527. The
[[research/spine_potential/g1_tower_kill_l527/linear_loss_strength/_index|actual-chain
supplier U]] implies that target; its converse is unknown. A new
arithmetic budget below applies to specific substitution blocks and
excludes a slow cube-free formal H1 word. It does not supply U on
arbitrary actual chains or exclude the three-reset staircase.

## The whole-target argument and its open input

Assume one positive integer satisfies H1. At successive sufficiently
late present-dominated anchors, retain one fixed initial bank M.
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|The exit-mass
argument]] gives selected depth F greater than 2N/5, where N is the
elapsed exit clock. As their depths tend to infinity, their count k
is o(N).

Eliminating the intermediate banks gives the positive exact chain

~~~text
2^K m_k=3^D M+sum_(i<k)3^alpha_i 2^beta_i A_i,  K=N,
R_epsilon=K-log2 M-sum_(i<k)log2 A_i
            -epsilon log2(2^K m_k).
~~~

The tolls A_i are positive odd integers determined by the intervening
words. The same M is used for every prefix. The
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|fixed-term
concentration proof]] would close this argument if
R_epsilon<=A(epsilon)k+B(epsilon) uniformly on actual chains.
The deciding coefficient is 2/5>log_3(3/2).

**Open input.** Prove that linear bound, or supply sufficiently small
losses on the cofinal chains of this one hypothetical H1 orbit.
No estimate on the number of exceptional solutions supplies it.
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's Theorem 2]]
provides a constant for each fixed dimension. Its proof passes through
exceptional linear relations with uncontrolled coefficient heights.
The argument yields no quantitative dependence on dimension.

For unrestricted positive smooth sums, a linear dimension loss is
actually false by
[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|the
sublinear-length smooth representations of powers of two]].
This does not refute U: the exponent clocks and word-derived tolls of
actual chains are additional restrictions.

The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_reset_packets|selective
packet splitting criterion]] remains a separate calibration. Its
quadratic threshold is correct, but no justified dimension estimate
has been substituted into it. Successful splitting of a toll into
smooth monomials also need not be selectable as additional anchors:
the actual stretch from the exit of seed 5 to anchor 1 is three even
steps with toll 7=1+2+4 and no intervening anchor.

## A nonliteral compression that does give a uniform bound

Thue-Morse depths d+t_j, with t_j the binary digit-sum parity, have
paired complementary blocks. Their affine maps have the same slope.
The intercept sum and difference obey separate product recurrences,
giving the product F(z)=product_j(1-z^(2^j)) at
z=2^(2d+3)/3^(2d+1).

[[theory/g1_tower/L3380_thue_morse_reset_budget/_index|The explicit
Mahler reset budget]] proves

~~~text
v2(F(z)-r)<=15log2 H(r)+12(2d+3)
~~~

for every rational r, uniformly in d>=2. The proof uses a single
integer polynomial of degrees three and two whose residual starts
at -8z^11. Iterating z to z^(2^h) makes its exact valuation exceed
its rational numerator height if the approximation were too good.
This also supplies nonvanishing, with no discarded integer root.

For a block of 2^n resets with either complementary depth word,
the consequence is the full rational starting-height budget

~~~text
K<15log2 H(Y)+97d+134.
~~~

No generic dimension loss or unspecified source constant appears.
The estimate still charges a rational backward extension's entire
height. That price is essential when an actual automatic segment
begins after a short irregular prefix.

[[theory/g1_tower/L3381_slow_cube_free_h1_exclusion/_index|The
slow cube-free H1 exclusion]] implements this extension. Its depths
are 6+2 floor(log2(log2(j+2)))+t_j. They tend to infinity much more
slowly than log time, and the depth word has no triple repetition.
Literal repeated-block compression has nonvanishing description cost
there. Nonetheless its long constant-base substitution segments
force unbounded lower bounds on one fixed initial integer.

## What this moves and what remains

The arithmetic can exploit a finite substitution relation without
requiring a finite relation for the entire growing-depth seed series.
This is a concrete replacement for literal repetition on the
displayed slow cube-free class. It is not a coverage theorem for H1.

An arbitrary H1 chain need not contain these blocks. The monotone
three-reset staircase already contains neither complementary
Thue-Morse block of length four. Thus selecting such a block from
every H1 word is false on the symbolic domain. Any whole-target
extension must use new actual-integer information or a broader
arithmetic construction.

## Nonlinear auxiliaries and the actual ternary conductor

For the staircase put p=2/3 and

~~~text
delta(3m+s)=3m(m+3)/2+s(m+2),  0<=s<3,
H(y)=sum_(j>=0)p^delta(j)y^j,
H(y)=1+p^2y+p^4y^2+p^6y^3H(py).
~~~

An integer realizer Y gives H(2p^k)=-Y_k at every plateau exit,
with 2^K Y_k=3^D Y+E, D=3k(k+3)/2 and K=3k(k+5)/2.
For P of degrees (a,b), clearing its evaluation produces

~~~text
A_k(Y)=2^(bK)3^(ak)P(2p^k,-(3^D Y+E)/2^K).
~~~

Every nonconstant coefficient is divisible by 3^D. Thus the ternary
valuation of A_k(0), capped at D, is also a lower bound on that of
A_k(Y) for every integer Y. This saves an actual arithmetic cost
that is absent from a bound using only binary precision and an
undivided coefficient norm.

The intermediate bank must then be eliminated completely. Divide
A_k by its full coefficient gcd, producing Q_k, and subtract the
binary part of that gcd from the clock. If the resulting precision
is V_k and the value is nonzero, the original seed satisfies

~~~text
V_k<=b log2 Y+log2 ||Q_k||_1.
~~~

Nonvanishing may come from an exact finite binary valuation or from
all coefficients of Q_k having one sign. Both tests retain the original
positive seed and its roots.

[[theory/g1_tower/L3382_fixed_auxiliary_shift_obstruction/_index|The
fixed-auxiliary shift obstruction]] proves that for every one fixed P,
even this fully divided margin tends to minus infinity quadratically:

~~~text
(V_k-log2 ||Q_k||_1)/b
   =-(3/2)(log2(3)-1)k^2+O_P(k).
~~~

The proof controls the binary, ternary and all outside-prime content.
It rules out copying the fixed-polynomial Mahler strategy by merely
shifting farther along this q-difference orbit. It does not cover
polynomials that vary with k.

## A growing two-point family and its remaining arithmetic gap

A concrete replacement uses b=2 and varying a. Set

~~~text
n=3(a+1), s=floor(5n/6), T=floor(2s/3), L=s-T,
J(u)=-sum_(j>=1)p^delta(-j)u^j.
~~~

In the full integer coefficient lattice impose

~~~text
ord_(y=0) P(y,H(y))>=T,
ord_(u=0) u^a P(1/u,J(u))>=L.
~~~

The latter is a formal condition. J need not converge in the ternary
metric; finite backward reset identities supply the actual local
congruences. Lower orders leave a lattice of dimension growing with a,
allowing coefficient minimization before evaluation. Its integer kernel
can be constructed by successive unimodular Bezout row operations;
clearing rational nullspace basis denominators separately is insufficient
to claim the whole kernel.

The [retained exact certificates](../../../../theory/g1_tower/L3382_fixed_auxiliary_shift_obstruction/evidence/_index.md)
show that this repair reduces coefficient costs and yields positive
primitive polynomials. They are finite tests, not an asymptotic bound.
A further useful reduction takes the full image of the coefficient
lattice in the three coefficients of A_k(Y), then reduces that image.
This performs cancellations after eliminating the intermediate bank.
It has no need to bound the large coefficients of a chosen preimage P.

The remaining arithmetic input is precise: supply cofinally a short
primitive image polynomial that is nonzero at the original positive Y,
with V-log2 ||Q||_1 tending to infinity. An alternative is three
linearly independent quadratic polynomials with their minimum such
margin tending to infinity; three independent quadratics cannot all
vanish at the same number. The finite image tests do not prove either
input at all orders.

Volume alone does not supply the latter alternative. For any V>=1 the
rank-three lattice of integer quadratics Q with Q(1)=0 mod 2^V has
basis X-1, X(X-1), 2^V and determinant 2^V. Its first two directions
can stay bounded while every Q with Q(1) nonzero has coefficient norm
at least 2^V. Thus a third useful direction needs arithmetic information
about this particular image, beyond its rank and determinant. This
also preserves the positive cyclic control and its admissible root.

The corresponding whole-L527 input remains open. Arbitrary H1 does
not provide the q-difference relation or these two interpolation
branches. A supplier on this staircase would still need a replacement
on cofinal actual H1 chains; no implication from the calibration to U
is asserted, and no strictly weaker keystone is claimed.

The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/source_minor_images|full
source-minor image construction]] makes this replacement explicit for
arbitrary consecutive-anchor words. It removes the need for bounded
source rank, but its unconditional short-squarefree supplier is false
on an actual finite orbit. Cofinal H1 arithmetic escape remains the
whole-target gap, separately from the fixed three-reset calibration.
