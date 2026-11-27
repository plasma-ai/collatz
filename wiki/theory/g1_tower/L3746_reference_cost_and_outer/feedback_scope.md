---
name: theory/g1_tower/L3746_reference_cost_and_outer/feedback_scope
desc: Exact sign feedback makes the reference cost unbounded at one character, with positive finite integer realizers and a formal H1 expansion embedding, without an infinite ordinary source.
tags: []
sources: []
created: 2026-10-28T13:08:06Z
updated: 2026-10-28T13:08:06Z
---

# theory/g1_tower/L3746_reference_cost_and_outer/feedback_scope

***

At u=-1 put s_t=(-1)^p_t. For any odd multiplier and odd toll the literal
reference has diagonal one and

    (R_K)_ij=s_(i-1)s_(i-1-j),  i>j.                              (1)

Meanwhile f_t(u^2)=1 for the actual graph, regardless of the integer source.

## Exact feedback

After K-1 signs have been chosen, let g,V,tau be the reference optimum and
constrained inverse. They are real, g_0=1, V e_0=0 and 0<=V<=I. Set
w=(0,s_(K-2),...,s_0), choose s=sign(wg), taking +1 at zero, and append s.
The new reference row is v=e_0+s w. The one-row form of the block identity is

    eta=vg=1+|wg|,
    ell=vVv*=wVw*<=K-1,
    tau_R,K+1-tau_R,K=|eta|^2/(2+ell)>=1/(K+1).                    (2)

Starting at tau_R,1=2 therefore yields tau_R,N>=1+H_N, where H_N is the
N-th harmonic number. The actual causal cost at u^2=1 is at most three,
using coefficients 1,-1 for N>=2. The complete correction 1-s has energy
four since its product with sum_(t<N)s^t is 1-s^N. Both the multiplier norm
and terminal coefficient are included.

Every finite sign word is realized by a positive ternary integer. If its
parities have affine data 2^N x_N=3^o_N n+C_N, choose

    n=-3^(-o_N) C_N mod 2^N,

with representative 2^N when the residue is zero. The parity congruence
induction verifies the full word. Thus (2) rules out a uniform pointwise
comparison tau_R,N<=C tau_N over all finite positive integer prefixes.

For the first eighteen feedback choices the word is
011000101111101001, a positive realizer is 211462, and

    tau_R,19=536112448726534/46553330326033.

The evidence reconstructs the matrices by exact rational inversion and checks
each increment and the literal source word. The harmonic lower bound for all
lengths follows from (2), not from the finite computation.

## Formal H1 and expansion do not repair the pointwise comparison

Prescribe odd runs of lengths D_i=16+i, followed by gaps
g_i=floor(D_i/3). Force the first and last step of every gap to be even, and
use the exact feedback choice (2) at every other gap step. This is a well-defined
infinite parity tape; no ordinary integer realizing the entire tape is claimed.

Depth at a tape position means the number of remaining consecutive odd steps.
Call a time present-dominated when 3d_t-2t is at least every future score. Run
starts have times of order i^2 and depths of order i, so future maxima are
attained and present-dominated times are cofinal.

A gap position has depth at most g_i-2 and distance at most g_i to the next
run. Present-domination would require depth at least D_(i+1)-2g_i/3, a
contradiction. In a prescribed run, a present-dominated position of remaining
depth d must satisfy

    5d>=3D_(i+1)-2g_i.

Hence all sufficiently late present-dominated depths tend to infinity. Each
run and gap has branch multiplier at least 3^D_i/2^(D_i+g_i), which grows
exponentially because 3^3>2^4. The cumulative branch products tend to infinity
even at positions inside gaps: previous logarithmic growth is of order i^2,
and the current partial gap costs only order i.

There are order i feedback steps in block i, at indices of order i^2. Their
contributions 1/(K+1) in (2) have divergent sum; all forced rows have
nonnegative innovations. The reference cost therefore diverges on this formal
H1 expansion tape.

This is only a word and pointwise obstruction. Its finite realizers change
with the word length. At each finite cut continuity gives a neighborhood of
u=-1, but no uniform width is proved as the integer exponents grow. It gives
neither a Haar lower bound nor an infinite positive integer counterexample.
