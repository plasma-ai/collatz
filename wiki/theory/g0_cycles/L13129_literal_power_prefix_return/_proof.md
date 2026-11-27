---
name: theory/g0_cycles/L13129_literal_power_prefix_return/_proof
desc: "Literal power-prefix identities preserve the full divisor; convex returns strictly lower the original maximum."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L13129_literal_power_prefix_return/_proof

***

## Literal carry and admission

For a positive exponent word v of length K with prefix sums Q_t, write
C(v)=sum_(t=0)^(K-1) 3^(K-1-t)2^Q_t. Set C_i=C(rot_i a).
All subscripts on source phases are cyclic modulo K.

Multiplying the power-prefix identity by 3^(K-1-t) and summing gives
q C(b)=sum_i n_i C_i. Every actual source phase satisfies D x_i=c C_i.
If q is a unit modulo the complete D, it follows that D|c C(b), with
all prime powers retained. Alternatively q|sum n_i x_i proves directly
that y_0=c C(b)/D is integral. The denominator of every rational target
phase divides odd D; cyclic transport divides only powers of two, so
integrality at the initial phase implies integrality at every phase.
Since c, C(b), D are odd, the phases are odd. They are positive because
c>0, D>0 and every literal carry is positive. The cyclic word closes by
its carry formula. No clearing of denominators changes forcing.

Define lambda_i(t)=n_i 2^P_i(t)/(q 2^B_t). These weights sum to one.
Their relation lambda_i(t+1)=lambda_i(t)2^a_(i+t)/2^b_t and the actual
source rows show that z_t=sum_i lambda_i(t)x_(i+t) obeys
3z_t+c=2^b_t z_(t+1). At t=0 it equals y_0; hence z_t=y_t at all phases.
All clocks and the closing seam have been used.

If the coefficients are nonnegative with at least two distinct phases in
support, every y_t is a strict convex combination of distinct states of a
primitive cycle. Thus max y<max x. A nontrivial ordinary source has
3^K<2^A<4^K, by multiplying 2^a_i=3+1/x_i. A constant target word
would have integer A/K, impossible in (log2 3,2). Its primitive period
is at most K. Admission and strict maximum therefore give the claimed
original rank decrease. This is a consumer conditional on the displayed
prefix identities and admission, not their source-forced existence.

## Convex first test and exact obstruction

If two phase prefixes have P_j(t)-P_i(t) in {0,2} throughout, then

    (2*2^P_i(t)+2^P_j(t))/3 = 2^((P_i(t)+P_j(t))/2).

The output clocks are their positive integer means, q=3 is a unit
modulo D, and all transported weights are (2/3,1/3) or (1/3,2/3).
The replay uses a_i=1+2(floor(4563(i+1)/15601)-floor(4563i/15601)),
with phases 0 and 14271. Counts are (15601,24727), g=1, normalized
minimum floor 154637225, and the target is primitive of period 15601
with maximum ratio approximately 0.9999407635274625. This mechanical
native calibration was already excluded from ordinary admission by
L11671; it is not new source coverage.

No nontrivial synchronous convex identity of this form exists on a
primitive binary word. At the first disagreement of the supported
rotated clocks, their previous prefix sums coincide and their new sums
differ by one. A strict convex average of two adjacent powers of two
lies between them, so is not a power of two. If there is no disagreement,
the rotations coincide and primitivity makes them the same phase.
This obstruction covers any number of positive weights; it does not
cover signed or asynchronous combinations.

With two coefficients of opposite signs, signs persist in the transported
weights. When the positively weighted phase reaches the source maximum,
the other phase is smaller, so the target exceeds that maximum. This
is a maximum obstruction; a smaller primitive period could still lower
rank. With gcd(K,A)=1 every same-count word is primitive, so that escape
is unavailable. The explicit (3,-1)/2 prefix-gap {0,1} repair exhibits
this maximum increase. Coefficients (1,1,-1) satisfy the power identity
exactly when the negative prefix equals one of the two positive prefixes
at each time; output clocks must still be positive. Complete small tests
are [[research/g0_cycles/nonaffine_words/source_selection/continuation/returns|retained at their finite scope]].

## Signed repair with all phase costs paid

A larger signed combination has a strict original-rank return:

    w=(1,1,2,2,2,2), D=295, g=5, c=59,
    x=(221,361,571,443,347,275),
    n=(4,-2,1,-1,2,-2), q=2,
    b=(1,2,1,2,1,3), y=(217,355,281,451,353,559).

The power-prefix identity holds for every t=0,...,6 and every literal
row closes at forcing 59. Both words are primitive, and 559<571.
The initial rational coefficient norm is six; the maximum of the
transported norms is 15, with denominators at most two. This example
shows why failures of two or three phase repairs do not imply a blanket
signed-return barrier. It is a native example, not an ordinary cycle.

The algebra extends to odd multiplier m and signed odd c when the
source is positive: replace three by m and retain c/D>0. The stated
controls are therefore meaningful. The 5x+1 cycle through 13 admits a
convex return with coefficients (4,1)/5 to the cycle through 17,
reducing maximum 83 to 43; this preserves both real control cycles.
The other tested controls and the native G=5 input do not yield a strict
return in the specified sparse test. None is claimed to be excluded.
