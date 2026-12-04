---
name: theory/g0_cycles/L8563_largest_height_gap_separation/_proof
desc: "Maximum-height amplitude bounds and conditional all-width separation when amplitude survives."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# theory/g0_cycles/L8563_largest_height_gap_separation/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

The proof uses [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies its stated input]].

At p=4Mc, transport backwards for t<p and forwards for t>=p:

    x_t=Q_t*x_p+c_t,       Q_t=P_(0,t)/P_(0,p).

Then |c_t|<=64 on the climb and <=4 on descent and closing. Full backward
climb blocks act by z ->(64z-c)/81 with c<=179, keeping offsets below
179/17 in absolute value. A partial suffix has inverse multiplier at most
8/3 and bounded offset; 64 is conservative. Forward descent offsets are
at most one, and closing contributes a bounded amount. These are identities
at the actual closed-source state, not a free peak variable.

The stronger offset bound 16 is false: tested climb offsets exceed 25; exact
witnesses remain in the executable evidence output. At this reference Q_t*x_p>=x_t/2 also holds
on the backwards portion. For two normalized canonical forms,

    |C_peak|<=384*max_(i,t)|u_i*c_(i,t)|.

There is no extra 2^W. This does not shorten a mixed leading exponent range.

## Full amplitude at the largest active height

**Elementary author argument.** Use the bounded global peak reference above. For original form i,
let J_i be its highest active height, B_i its largest absolute primitive
coefficient, and u_i its actual unit. Put

    J=max J_i, H=min active height, V=max_i(s_i+alpha*t_i),
    B_u=max_i |u_i|*B_i,
    A=max_(full expansion terms) |z_j|*x_peak/G.

Here the full expansion is referenced at the peak and uses the actual
G=g1*g2; A is before any zero-subsum deletion. For sufficiently large PS
sources (all states at least eight),

    A >= 2^(J-V)/16,
    A >= B_u^2*2^H/32,
    (A/B_u)^2 >= 2^(J+H-V)/512,       |C_peak|<=384 B_u. (AH)

For a three-height triangle, its highest-state coefficient is
(2^w-2^v)/g and has magnitude at least B_i/2. A primitive pair has equal
active heights, and a fallback also has all heights equal, so choose a
largest coefficient at that height. That label's coefficient is expanded
into at most four units after clearing the other divisor. The peak identity
has Q_t*x_peak>=x_t/2. Consequently

    A >= |u_i|*B_i*2^(J_i)/16.

The form attaining J has B_i>=1 and |u_i|>=2^(-V), proving the first bound.
The form attaining B_u has B_i<=2^(J_i-H+1), including fallback conventions,
and |u_i|<=1. Thus J_i>=H+log2(B_u)-1, proving the second. Multiply those
bounds for the third. The peak bound gives the last bound with the whole C retained.

This comparison pays neither a clearing-divisor loss nor a width loss in
the ratio of full amplitude to the affine constant. A deletion loss must
still be paid.

## Conditional separation after deletion

**Author implication, conditional on precisely L2324's qualified S-unit
specialization, with ineffective onset.** For a nonalias choose a nonempty
zero-subsum-free residual, let theta be its largest term divided by the
largest term of the full expansion, and put ell=-log2(theta). In either of
the following geometries, for every fixed eta>0, a sufficiently high
distinct close gap must satisfy

    V+2*ell > (1-eta)*J:                                (SA)

* all active labels lie in one monotone region, or a peak arc of O(W+1)
  rows;
* J>=theta0*K for a fixed theta0>0, allowing arbitrary mixed supports.

There is **no restriction on W/H** in this statement. The second condition
uses the largest active height, not the smallest one. The projective height
in either geometry obeys log2 Q<=C*(J+1)+2V: in the first case W<=J and
the support arc is O(W), and in the second case K=O(J).

Suppose V+2ell<=(1-eta)J. Choose epsilon so that its loss from Q is at most
eta J/4, with bounded terms absorbed at the eventual threshold. Qualified
separation and AH yield both

    |R|x_peak/B_u >= c*2^((J+H-V)/2-ell-eta*J/4),
    |R|x_peak     >= c*2^(J-V-ell-eta*J/4).

The first tends to infinity, and the second does too. Therefore |R|x_peak
eventually exceeds both 2|C_peak| and four, contradicting |Z|<2. Deletion
changes R only; every deleted affine constant remains in C_peak.

For any fixed d<1/2, the expected number of distinct close gaps in these
geometries admitting theta>=2^(-dJ) tends to zero. Choose beta>0 with
beta+2d<1. SA forces V>beta J, and L8561 charge one prime of one form at
precision floor(beta J/10). Possible labels of height at most J occupy
O(J+1) deterministic rows over the two regions, and each has an absolute
number of height patterns; there are O((J+1)^6) candidate pairs. Summing
poly(J)*2^(-cJ) over J>=b0 proves the claim. CT's logarithmic onset and
the K/4 precision cap hold eventually, using J<=1.7K+O(1) and the logarithmic width onset of L8561.

In particular, zero-subsum-free full expansions, or expansions with a
uniform positive surviving fraction, are covered at every width in these
geometries. This is not a proof of uniform amplitude survival. Combined
with L8561 at J>>log K, it isolates a remaining wide gap in these geometries
to a deletion loss of essentially J/2 or more.

## Verification and limits

This is an author-recorded argument. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|exact finite checks]] validate their declared finite domains only. No finite pass proves the probability limits, the external premises, or L526.
