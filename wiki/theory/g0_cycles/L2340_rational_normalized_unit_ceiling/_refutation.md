---
name: theory/g0_cycles/L2340_rational_normalized_unit_ceiling/_refutation
desc: "An exact compact H42 rational return refutes the broad real ceiling; both actual ordinary planes fail separately."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# theory/g0_cycles/L2340_rational_normalized_unit_ceiling/_refutation

***

## The primitive rational return

The tempting sufficient bound min_i v_i<1 is false even at a residual
height, with both gcd guards, odd reversal count greater than 19, a
primitive full word, and all rational source phases greater than one.
The counterexample is specified compactly and evaluated without expanding
its enormous word.

Put H=42, B=2^42, lambda=log_2(3/2), and

    r=170141183460469231731687303715884105727 = 2^127-1,
    t=12216047518482004490621126961358345212309,
    a=t+42*r=19361977223821712223351993717425477652843.

Here r is odd, gcd(t,r)=1, t=3 modulo 6, and t is the largest integer
congruent to 3 modulo 6 with lambda*t<42*r. Exact rational logarithm
enclosures prove

    2.086354056627 < Delta=42*r-lambda*t < 2.086354056628,
    0<Delta<6*lambda, 71<t/r<72.

No primality assertion about r is needed. Define cyclic block lengths

    m_i=floor((i+1)*t/r)-floor(i*t/r), 0<=i<r.

Each is 71 or 72. Block i consists of m_i-1 normal letters 1 and one
reversal letter 43. Thus T_i=m_i, R_i=3^m_i-2^m_i, and its sum exponent
total is a=t+42r. D>0 follows from Delta>0. Exact modular exponentiation
gives g_D=5, g_M=7, hence g=35. In particular both residual guards hold.

For this pattern write the normalized skip-two recurrence as

    v_(i+1)=A_i*v_(i-1)+b_i,
    A_i=3^(m_i+m_(i-1))/[B^2*2^(m_i+m_(i+1))],
    b_i=g*(3^m_i-2^m_i)/[B^2*2^(m_i+m_(i+1))].

Consider k successive skip-two edges, starting at vertex j. Their product
has logarithm to base two

    lambda*sum_(s=0)^(2k-1) m_(j+s)-2H*k+m_j-m_(j+2k).

Balanced floor differences make the sum differ from 2k*t/r by less than
one. Also |m_j-m_(j+2k)|<=1. For 0<=k<=r, therefore, this logarithm is
greater than -13*lambda-1>-9. Every such product exceeds 1/512. Each forcing
term is at least

    (3^71-2^71)/2^228.

The product around the complete skip-two cycle is 2^(-2*Delta)<1.
Solving its positive affine return, and using the lower bound on every
remaining partial product, proves at every cut

    v_i > r*(3^71-2^71)/2^237 > 5.

The last comparison is checked by integer cross multiplication. The exact rational lower bound is retained in
the exact witness input `evidence/assets/balanced_witness.json` of the linked research account.

All source phases exceed one. Indeed

    sigma_i=(2^m_i*v_i+3^m_(i-1)*v_(i-1))/35>1,

and l_i>sigma_i. Normal letters 1 increase values above one; reversal
outputs are the next positive cuts. The parity-cylinder construction or
L2338 supplies exact literal valuations. This is a complete rational
closed source, not a collection of local lifts.

The original literal word has r letters 85, all other letters 1, and length
2t. The gaps between letters 85 are determined by m_j+m_(j+1), sampled
around the odd skip-two cycle. If those gaps had a proper cyclic period
d dividing r, the pair-sum sequence would have period 2d in the original
block index. Since r/d is odd, this also gives period d. Differences
m_(j+d)-m_j would then alternate sign; the odd cycle forces them all to
vanish. Thus m itself would have period d, forcing r/d to divide both t
and r. This contradicts gcd(t,r)=1. The literal word, and hence its rational
cycle, has primitive rank 2t. The half heights have absolute value 42.

### Exact failure of difference integrality

Modulo 79, the complete oriented affine return in coordinates (l,sigma,1)
is

    [ 0  71   9 ]
    [69   0  55 ]
    [ 0   0   1 ].

Its fixed-point equation is

    (1-71*69)*l = 71*55+9 (mod 79), i.e. 0=43.

Thus the original phases have a denominator divisible by 79. Also
D=16, M=0, and B-1=7 modulo 79, so this is a failure of the actual
difference-height divisibility, not an allowed actual divisor of B-1.
The number 43 here is the affine closure numerator, not a claimed residue
of the skip-two kernel K.

### Independent failure of full sum integrality

At block cuts, the normalized sum z=S/(B+1) obeys

    z_(i+1)=s_i*z_i+(s_i-1/B), s_i=(3/2)^m_i/B.

Every contiguous product of at most r such coefficients is less than
3/2, by the same balanced-prefix estimate. The whole product is
2^(-Delta)<1/4. In the closed-return expansion, each forcing contribution
is smaller than the contiguous product beginning at that contribution.
Consequently z_0<2r and

    0<S_0<2*(B+1)*r
      =1496577676627184870607494207164937186726310599196670.

The first 138 sum letters have total exponent 180: 70 letters 1, then 43,
then 67 letters 1. If their numerator is R, the exact prefix identity gives

    S_0 = -(B+1)*R*3^(-138) (mod 2^180).

The least nonnegative residue is

    1359584517342952416328558191009453096561542900800815103.

This exceeds the strict positive real upper bound and is below 2^180.
Therefore S_0 is not an integer. The actual reduced sum denominator does
not divide B+1. In particular this is neither an SH counterexample nor an
ordinary E_min source.

The real-ceiling failure retains the full rational return, primitive rank,
height, both coarse guards and positive phases. It does **not** retain the
actual ordinary difference grid or the ordinary sum conductor. It rules
out min v<1 on this broader rational domain, not an inequality that uses
those additional hypotheses.

## Fast exact evaluation

the linked research evidence implementation `evidence/util/balanced_kernel.py` uses rational series enclosures

    log((1+z)/(1-z))=2*sum_(k>=0) z^(2k+1)/(2k+1),

at z=1/5 and 1/3 for log(3/2) and log 2. The tail after n terms is bounded
above by 2*z^(2n+1)/[(2n+1)*(1-z^2)]. One hundred terms certify the integer
t and the displayed interval for Delta. All decisive tests use integers
or fractions, not floating point.

To evaluate a mechanical word of length n with k ones, let

    epsilon_i=floor((i+1)k/n)-floor(ik/n).

Its zero runs before successive ones have lengths q-1 or q, where
n=q*k+s. Their choice word is the reversal of the lower mechanical word
of length k with s ones. Thus an ordered matrix product reduces by the
Euclidean algorithm: replace the two matrices A0,A1 by A1*A0^(q-1) and
A1*A0^q and reverse the shorter choice word. When the requested word is
reversed, use A0^(q-1)*A1 and A0^q*A1 and remove the reversal flag. The
constant-word cases terminate the recursion. This proves the recursion,
including its ordering for noncommuting matrices.

For block length m, the ordinary affine matrix is

    [0, c_m, c_m-1;
     c_m/B^2, 0, (c_m-1)/B^2;
     0,0,1],             c_m=(3/2)^m.

Modulo an odd prime this is evaluated with modular inverses. The retained
implementation agrees with direct products on 2068 small mechanical
words, including reversal, and with literal ordinary-coordinate steps for
the H42 balanced words at r=17,31,127. Exact normalized units at those
three sizes satisfy the derived lower bound. The enormous case uses only
the logarithm certificate, Euclidean recursion modulo 79, and 138 sum
letters; no enormous integer or full word is built.


## Verification record

Author-recorded refutation, tier 0. The entire construction, primitivity argument, bounds and two failures of actual plane integrality are stated above. No independent or Lean review is claimed. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/_index|The exact executable evidence]] recomputes the compact input without expanding its word and includes literal small controls. The rational counterexample does not refute the ordinary-source target or the actual-difference repair.
