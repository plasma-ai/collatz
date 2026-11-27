---
name: research/spine_potential/paid_excursion/paid_ancestry/asymptotic/ordinary_tail
desc: "The source price implies a polynomial stopping bound, but neither that bound nor fixed stopping densities supplies the required native eighth moment."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:37:16Z
---

# research/spine_potential/paid_excursion/paid_ancestry/asymptotic/ordinary_tail

***

The exact question is whether the global mixed supplier can survive
the exceptional populations forced by
[[theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/_index|L9026]].
If it holds at C, put kappa=2log(8/5)/(3log3). At arbitrarily large
scales X=27^r it forces at least X^kappa/(2C) distinct positive
originals below X to reach one common endpoint below X by actual
live paths with more than d X^(kappa/3) odd inputs, for an explicit
fixed d>0. Their capped eighth mean therefore diverges. A uniform
upper estimate for that mean would refute the mixed supplier.
No such native estimate is proved here.

## What the assumed source price itself supplies

[[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_index|L9030]]
uses the actual finite distinct-prefix carry estimate L6000 to
bound every state before the first repeat. It then pays a repeated
positive cycle using its contraction, rather than assuming that
positive cycles have already been excluded. The resulting bound is

    sigma(m)<=floor(H_m)+1+8H_m log(H_m/m),
    H_m=B_m[C(B_m+1)]^r,
    B_m=m exp((K/3)m^(-1/40)),
    K=8/(1-2^(-1/40)),    r=log(3/2)/log(q/(3/2)).

This is conditional on every original live prefix satisfying
q^N<=C(x+1), q>3/2. For uniform C and q=8/5 it gives
sigma(m)<=B_C m^8 log(m+1). A varying C_m does not give a uniform
B_C. The full statement and proof retain all inherited author premises.

Set a=483/500 and epsilon=log(500/483)/log2. The finite parity
census pays each source residue, including its one-original boundary:

    X^(-1)#{m<X:sigma(m)>t}<=(1+2^t/X)a^t<=2a^t

for0<=t<=floor(log2 X). The last bound ceases to follow beyond
that precision. Combining it with the conditional polynomial bound
gives an untruncated ordinary moment only for p<epsilon/8; the
exact choice p=1/169 works. At p=8 the same calculation leaves
X^(64-epsilon)log(X+1)^8. It cannot contradict L9026.

Unconditionally, the
[[research/spine_potential/paid_excursion/paid_ancestry/integer_tail|small-cutoff calculation]]
bounds the capped p moment for delta<=epsilon/p. At p=8 this
permits delta=1/168. The required delta=kappa/3 is greater than
1/11. Improving the polynomial degree slightly does not close this
gap, and an endpoint reset would change the source being priced.

## A precise numerical countermodel and the surviving native input

[[theory/spine_potential/paid_excursion/L9031_ordinary_density_moment_countermodel/_index|L9031]]
constructs a computable finite profile s(n) with1<=s(n)<=n. It
has every native fixed stopping density, also inside every fixed
arithmetic progression, and the same finite-precision bound2a^t
for every X. Nevertheless its capped eighth mean diverges already
at X^(1/11). Its failure of native parity is explicit: s(8)=2
although the actual coefficient stops at time1. Thus those numerical
properties alone do not supply the larger-cutoff moment.

The profile supplies no actual affine paths from its exceptional
originals to a common endpoint. That information in L9026 remains
available to a native repair. Taking each ancestor's first arrival
at the common endpoint yields a nonrepeating live prefix: a repeat
before that arrival would trap the deterministic orbit in a cycle
that either already contains the endpoint or never reaches it.
The finite carry bound therefore applies. Its first test gives only
the compatible polynomial envelope above, not a contradiction.

The remaining input is a quantitative bound on these deep,
coalescing native paths after the binary precision of their
originals is exhausted, or a paid bound on losses in the live-subpath
cover. The finite screen of fixed(time,odd-count,endpoint) collisions
found none among49373 live prefixes of odd originals below20000.
It is only a bounded observation, not an injectivity theorem or a
substitute for the required continuation estimate. No independent
branching law is available from the Haar mean, and no generic
averaging impossibility is asserted.

The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/common_endpoint|primitive-return reduction and complete cover charge]]
sharpen the missing native input. Let E(X) bound the odd length of
primitive first-arrival paths ending below X. First-arrival factorization
gives A(z)<=(D(z)E(X)+1)^3; under the global supplier this forces
E(X) of order at least X^(kappa/3)/log X. A smaller upper bound is
open. An exactly admitted family refutes a linear interior-height
bound even with every prefix price at C=1, while its logarithmic
length leaves that return-length input unrefuted. L9032 pays all
chain cuts, but only with reciprocal coefficient weights; it does
not supply the unweighted loss required here.

The mixed supplier, the genuine native eighth moment, and all three
positive block exclusions remain open. The
[[research/spine_potential/paid_excursion/paid_ancestry/block_obligations|recognized Z-number and positive-ceiling implications]]
keep their stated directions. No further recognized open-problem
implication for this larger-cutoff native moment is known here.
