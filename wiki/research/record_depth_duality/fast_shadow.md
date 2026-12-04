---
name: research/record_depth_duality/fast_shadow
desc: |
  Every divergent orbit has one finite real shadow; quantitative tails and an all-time approximation floor leave the original-integer FAST exclusion open.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T06:07:33Z
---

# research/record_depth_duality/fast_shadow

***

The FAST problem in the
[[research/record_depth_duality/_index|complete record-depth sketch]]
has one fixed real shadow on EVERY hypothetical divergent positive integer
orbit. Reciprocal summability is already the conclusion of
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]. The
self-contained finite-path estimate
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies both summability and a quantitative tail bound]]
without importing an external theorem. The divergent-reciprocal-sum
branch F_inf is empty. These inputs retain their recorded standing;
the consequences here are author-recorded, without independent review.

## Finite occupation and the fixed shadow

L6000 states that a distinct literal finite path with every value at least
M>=1 satisfies

    sum 1/x_j <= K M^(-1/40),
    K=8/(1-2^(-1/40))<480.

Its finite compression proof counts visits below2^k by4*2^(39k/40).
A length-k word with at most3k/5 odd letters ends below2*3^(3k/5);
distinctness makes these endpoints injective. The complementary binomial
tail, and the last k uncharged positions, fit the same bound. Dyadic
summation proves the displayed estimate. The proof and full evidence
are at L6000; no new summability result is asserted here.

There is also a finite-horizon explanation of the transfer from parity
rarity to occupation. Fix log2(3)/2<theta<1. In the dyadic band
[2^n,2^(n+1)), let B_n contain inputs whose first n iterates exceed
the starting value to the power theta. Their odd count satisfies
k log2(3)>n theta-2 for all large n. The parity bijection gives
|B_n|<=2^(n H(theta/log2(3))+o(n)). A visit outside B_n reaches a
value below2^((n+1)theta) within n steps. Each target TIME has at most
n such incoming visits, and distinctness makes target values unique.
Thus the band's occupation is at most

    |B_n|+n*2^((n+1)theta).

Both exponents are below one, so its reciprocal contribution is summable.
For a finite path its final n positions must be paid separately. At
theta=1 the strict all-future set is empty because it includes its input;
suffix-minimum counting uses the non-strict inequality instead.

Let b_n=x_n mod2, k(n)=sum_(j<n)b_j, and

    P_n=3^k(n)/2^n, A_n=x_n/P_n,
    sigma_n=A_n-x_0=sum_(j<n) b_j 2^j/3^k(j+1).

Direct iteration gives A_(n+1)=A_n(1+b_n/(3x_n)). A divergent integer
orbit is injective, so L6000 applied to every finite prefix proves
sum1/x_n<infinity. Hence A_n increases to one finite Theta>0. Define

    epsilon_n=P_n(Theta-A_n)>0,
    x_n+epsilon_n=Theta P_n.

Every such tail has infinitely many odd inputs. The exact recursion is
epsilon'=(3epsilon-1)/2 on odd inputs and epsilon'=epsilon/2 on even
ones. With m(n)=min_(j>=n)x_j, the same finite bound on every tail yields

    0<epsilon_n/x_n
      <=exp((K/3)m(n)^(-1/40))-1 ->0.              (TAIL)

Consequently P_n tends to infinity and x_n/(Theta P_n) tends to one.
This proves neither a bounded absolute error nor positive pointwise
exponential growth. The
[[research/record_depth_duality/shadow_repairs|global-cone repair]]
states a sufficient extra hypothesis and tests the failed weaker passage.

The same estimate bounds total log2 additive correction on every distinct
finite sub-record path by K M^(-1/40)/(3 ln2). This is valid without a
large-minimum hypothesis. It does not put arbitrary paths in a narrow
strip, price their crossings, or restore a moving large-minimum premise.

## The all-time error floor

In fact epsilon_n>1. If epsilon_N<1, subsequent branches do not increase
it, and each odd branch decreases it by at least(1-epsilon_N)/2,
contradicting positivity. If epsilon_N=1, any later even branch gives
the excluded case. An all-odd positive integer tail is impossible:
x_(N+j)+1=(3/2)^j(x_N+1) would require2^j | x_N+1 for every j.

If v=v_2(x_n), the following v inputs are even. Therefore

    epsilon_n=2^v epsilon_(n+v)>2^v.               (SG-all)

The exact affine identity also shows that sigma_n tends to Theta-x_0
in R and to -x_0 in Q_2, with

    |sigma_n+x_0|_2=2^(-n-v_2(x_n)).

Indeed ordinary integrality gives n+v_2(x_n)>=n, which tends to infinity.
Thus the product of the two errors is

    |Theta-x_0-sigma_n| |sigma_n+x_0|_2
      =epsilon_n/(3^k(n) 2^v_2(x_n))
      >1/3^k(n)>=1/H_n,                          (PLACE)

where H_n is the standard rational height of sigma_n after the first odd
letter. Its denominator is exactly3^k(n): the last odd contribution is
a unit modulo3, and subsequent even steps leave sigma unchanged.
On a finite real limit H_n is comparable to3^k(n).

Thus even times do not evade the height-minus-one obstruction. Neither
the identities nor high odd density supply a gain H_n^(-1-delta).
No algebraicity of Theta is proved, so an algebraic approximation theorem
cannot be imported merely because two limits are present. This rules out
the specified approximation shortcut, not every arithmetic use of them.

## Record rates and the remaining exclusion

For an unbounded orbit let M(t)=max_(j<=t)x_j,
lambda=liminf log2 M(t)/t, Gamma=limsup log2 M(t)/t, and b=log2(3/2).
Consecutive records obey R'<= (3R+1)/2. Hence the union over C of
eventual record bounds tau_i<=C log2 R_i is exactly lambda>0. A bounded
orbit must be excluded from this equivalence, since it has finitely many
records. The complementary rate class is lambda=0.

The finite total correction gives

    log2(x_n/x_0)=k(n)log2(3)-n+O(1).

At fast records odd density is therefore at least(1+r)/log2(3)-o(1)
for the stated positive rate r. Its threshold exceeds one half because
3<4. A rare full parity cylinder still need not avoid the prescribed x_0.

One geometric restriction survives without a pointwise rate assumption:
if lambda>0 but liminf log2 x_t/t=0, then

    1/lambda-1/Gamma >=1+1/b.                     (OSC)

To prove it, choose such low times t, the last record R at tau, and the
next record at sigma. Dropping from R to x_t takes at least log2(R/x_t)
steps. Returning to a new record takes at least log2(R/x_t)/(b+eta)
steps eventually, since the orbit tends to infinity. Meanwhile
tau>=log2 R/(Gamma+eta) and sigma<=log2 R/(lambda-eta)+1.
Since log2 R>=(lambda-eta)t, divide by log2 R and let eta tend to zero.
In particular lambda<=b/(b+2). If the running-maximum rate has a positive
limit r, consecutive record gaps are o(t), and the bounded downward
increment implies log2 x_t/t tends to r as well.

**Remaining FAST input.** Exclude lambda>0 for one prescribed positive
integer with its actual parity word, finite Theta, TAIL and SG-all.
Neither the real/2-adic description, the occupation estimate, nor the
[[research/record_depth_duality/shadow_repairs|repeated-block and ordered-defect repair]]
supplies this exclusion. Backward depth, native RET and coverage remain
separate gaps. No additional summability supplier is needed for FAST.

## Controls and evidence

The finite compression proof also bounds nonrepeating positive 3x-1
paths; repeated cycles fail distinctness and are preserved. At multiplier
five no p can satisfy both p>1/2 for the binomial saving and p log2(5)<1
for compression. This is a failure of that proof for five, not a claim
that a particular five-map orbit diverges or fails summability.

The [[research/record_depth_duality/evidence/_index|portable exact checks]]
retain all-time periodic symbolic error tests, finite first-hit fibres,
native record excursions for all three controls, and rational geometry.
Periodic symbolic shadows and positive lifts of their finite words do
not select an infinite positive integer. A same-band parity collision
also supplies no critical inverse return:319 and479 on the orbit from27
share four odd steps but both leave their dyadic band. This local failure
is independent of the excluded F_inf antecedent.
