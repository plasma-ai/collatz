---
name: theory/g1_tower/L3866_four_feature_pd_obstruction/_proof
desc: A terminal power of two makes arbitrarily deep refill witnesses globally present-dominated and contradicts the four coefficient constraints.
tags: []
sources: []
created: 2026-10-28T05:10:46Z
updated: 2026-10-28T05:10:46Z
---

# theory/g1_tower/L3866_four_feature_pd_obstruction/_proof

All banks in one constructed prefix belong to one positive integer orbit.
The family varies that integer; it asserts no divergent trajectory.

## Terminating refill construction

Fix d>=2, e=d+1 and n>=1. Prescribe depths d,e,...,e with n+1 unit-gap
rows: one jump and n plateau rows. Compose their exact identities to obtain

    2^K u_last=3^P u_first+C,
    P=sum old depths, K=sum(next depth+1), C>0 odd.

Choose T satisfying

    2^T = 3^e C 2^(-K)-1 (mod 3^(P+e)).                  (1)

The right side is a unit congruent to -1 modulo three. Two generates the
units modulo 3^r: expansion of a cube proves inductively
v3(4^(3^j)-1)=j+1, so the order is 2*3^(r-1). Thus (1) has solutions,
and adding multiples of that order makes T arbitrarily large. Define

    u_last=(2^T+1)/3^e,
    u_first=(2^K u_last-C)/3^P.

They are positive odd integers once T is sufficiently large. Backward
substitution produces integral intermediate banks: reduce the composed
identity modulo the final power 3^e to recover the final row's divisibility,
strip that row and repeat. Each backward bank is odd because its numerator
is an even integer minus one and its denominator is odd. Positivity follows
after enlarging T. Consequently each forward numerator has exactly the
required binary valuation, giving the prescribed odd run and one even gap.

At the last anchor the odd run exits at 2^T. The rest of the actual orbit is
the descending powers of two followed by 1,2,1,2,... . Let tau_i be the anchor
times. The scores 3d_i-2tau_i decrease: the first jump obeys
3e<=5d+2 and every plateau does so as well. Inside an odd run the score
drops by five per letter; intervening even states have depth zero. All scores
on the final powers of two and on the cycle are smaller than the selected
anchor scores. Thus each selected anchor satisfies the stated global pd
condition, with no assumption about an uncomputed future.

At the last anchor H_e=1, since

    h_e(u_last)=2^T+2-2^(e+1)u_last,  T>e+2.

On a plateau, 2^(e+1)h_e(v)=3^e h_e(u), so at the first e-bank
H_e=n(e+1)+1. The preceding d-bank has H_d=d+1: substitute its row into
the identity below and use H_e(v)>=e+2 to see the exact leading binary
valuation. More explicitly,

    2^(e+1)h_e(v)=3^e h_d(u)+3^d 2^(d+1)u

when e=d+1; the second term has valuation d+1, whereas the left side has
larger valuation. Finally

    h_(d+1)(u)=3h_d(u)+2^(d+1)u-2

shows that H_(d+1)(u)=1 whenever H_d(u)>=2. Both fourth features at
the jump therefore equal one. The construction works for any fixed d above
the proposed depth cutoff.

## Three incompatible coefficient requirements

First beta_1>=0 is forced by the global lower bound. Fix d>=d_* and take
u=(2^T+1)/3^d for unbounded admissible T>d+2. This anchor runs directly to
2^T and then the cycle, hence is globally pd. Its H_d is one and its
H_(d+1) is two, while log2(u) tends to infinity.

Next use the refill construction with d,e fixed and n tending to infinity.
The ratio u/v=(2^(e+1)-1/v)/3^d stays between fixed positive constants.
The depth change is fixed, the two fourth features equal one, and the
post-jump H_e is unbounded while the preceding H_d=d+1. The required jump
inequality therefore forces beta_3<=0.

Take an interior plateau row with both H_e values at least two. Because
e>=3, its bank grows strictly; H_e decreases by e+1; and both fourth
features equal one. Hence

    Phi(u,e)-Phi(v,e)=beta_1 log2(u/v)+beta_3(e+1)<=0.

Its required reward is strictly positive:
(1-a)(e+1)-epsilon*alpha*e>0, since epsilon*alpha<c<1-a.
This is the contradiction.

## Controls and scope

The proof constructs ordinary positive integers with a verified terminal
power of two. It is not a claim about a family of formal words or arbitrary
2-adic sources. It rules out a uniform potential on the stated domain, which
contains terminating orbits. Restricting the domain to hypothetical H1 orbits
removes these witnesses and is not covered.

This is an obstruction, so an analogue for a control map would not prove
convergence of that map. The anticipatory signed identities in the linked
research are checked separately in y=x-1 and y=3x+1. Their vanishing cycle
forms prevent any unconditional divisibility-to-descent inference.
