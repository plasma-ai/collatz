---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/source_scope
title: "Finite-word scope and full-pd source controls"
desc: "Source-sensitive weights survive shared parity identities, full-pd horizons retain their height parameter, and word-measure rarity fails at its proposed scope."
tags: []
sources: []
created: 2026-10-28T10:53:46Z
updated: 2026-10-28T10:53:46Z
---

# Finite-word scope and full-pd source controls

***

## 1. The necessary coincidence price: valid after repairing its constant

Write W_N=L^W_(1,N) and kappa_N=W_N-M_N. L10287 proves
0<=kappa_N<=log4. If e_j bounds W_(A_(j+1))-W_(A_j) and its partial sums
are at most C, then at B=A_J

    M_B <= W_B <= C+W_(A_0).

Therefore L4823 gives, with C_star=C+W_(A_0)>0,

    P_B >= B^2 log(1+B)/(4 C_star) - B^2/2 + B/4.             (A1)

Replacing C_star by C+M_(A_0) would require additional control of the
bounded correction. The actual consequence is sum e_j>=M_B-M_(A_0)+kappa_B-kappa_(A_0). No monotonicity
of kappa was supplied. Use C_star above, or the weaker
C+M_(A_0)+log4. This correction leaves the asymptotic necessary order
B^2 log B unchanged.

A1 is a consequence of a sufficient mass estimate. A proof of that estimate
need not construct individual coincidences first: it may establish A1 through
the analytic implication. Nor does A1 put the coincidences at full-pd start
indices, or give B log B of them per shallow cut. H2 only gives a cofinal set
of shallow cuts, with no positive density in the hypothesis.

the necessary aggregate collision condition is therefore a necessary aggregate condition, not a replacement for
the sufficient joint charge bound on a sufficient sketch. L10288 refutes its converse only on its
forcing-failing tape. Whether an appropriate actual-orbit converse holds is
unknown. No inference of that converse is used here.

## 2. Lift scope: the cylinder-uniform version is proved; the frame exclusion fails

L4823's exact conclusion is this: if a fixed numerical upper bound for M_N
is valid for **every positive seed in one finite parity cylinder**, it is at
least N log(2N)/(2N-1). Almost all lifts in that cylinder have P_N=0. That
is a valid restriction on a uniform finite-word bound.

It does not say that every inequality derived using universal identities has
the same numerical value on all their solutions. The reset identities,
source reinsertion, conditional densities and their actual weights all depend
on the source. Their formulas transfer to lifts; their values need not.
Likewise C(n,V) transfers as C(n+2^M m,V), not as C(n,V). Full H2 membership
is not part of one finite cylinder.

A minimal exact test uses the complete sources 1 and 17, with N=M=4:

    source 1:  1, 2, 1, 2;
    source 17: 17, 26, 13, 20.

They have the same four parities 1010, and both source cuts are full pd of
depth one. At s=1 and a primitive cube root u,

    |F_4(1)|^2=4,              |F_4(17)|^2=7,
    1+|F_4(1)|^2=5,            1+|F_4(17)|^2=8,
    b_4(1)=21,                 b_4(17)=24.

Here b=1+|F|^2+|D|^2 is the actual W denominator. Thus even these very small
true inverse-density weights are not determined by the common parity word.
Both sources obey the exact successor and reset identities. This directly
invalidates treating the weights as unchanged under a lift.

For a global quantifier test, source 1 has M_N<=log6 at every N by its period
multiplier. The lift 1+2^64 has the same first 64 parities, P_64=0, and
M_64>=64 log128/127>log6. The last comparison is certified by the integer
inequality 128^64>6^127. This does not refute any source-dependent bound;
it shows why the bound cannot be carried with the old constant.

L4844 already states this exact limitation, including for completions with
full pd. L4846 retains a further explicit source-sensitive object:

    F_N^sharp(s,u,v)=sum_(t<N)s^t u^x_t v^(2^(N-t)3^o_t).

Its v=1 slice, the v=u^m lift slices, and its full three-torus integral are
different objects. Its source-specific relation counts describe a signed
correction; L4847 prevents assigning that correction a universal favorable
sign. This correction stays in the present mixed-correlation frame. It is not
made cylinder-invariant by the fact that its defining identity is universal.

The filed suppliers are also outside the claimed invariant numerical class:

* L4812 uses the actual inverse Gram matrix and arbitrary C(n,V).
* L4817 keeps the original coefficients, return memberships and signed bank
  terms, with a source-dependent bound.
* L4828 explicitly uses bit_length(n) in its permanent scale cutoff.
* L4830's conditional kernels use the actual density and true denominators.
  Its algebraic identity is universal; its numerical payments vary.
* L4832 retains the original phase algebra, a fixed source cutoff r0, all
  original coefficients and C(n,V).

These are open suppliers, not newly proved continuations. They do, however,
give inputs not covered by a cylinder-uniform bound.
The implication “all identities hold for lifts, so any signed corrector made
from them is lift-blind” is false. No completeness theorem reducing every
same-source weighted construction to a source-uniform finite-word number has
been proved.

Calling exact n “source magnitude” does not change this: exact n determines
all its coefficients and hence excludes no such construction. Replacing it
by only a height bound or log n=o(N) discards arithmetic information that the
original phases still retain. Neither reading forces a change of frame.

## 3. Height scope: valid height estimate, already retained; locality needs its height parameter

For y_h=x_h+1 on the positive ternary orbit,

    y_h <= (3/2)^h y_0,
    2^(3d_h-2h) <= y_0^3 (27/32)^h.                       (A2)

Thus the pd comparison is automatic as soon as the last expression is at
most 2^(3d_0). The remaining finitely many comparisons can be checked on the
actual integer orbit. This is exactly constraints.md equation (4),
localized_transfer.md equation (6), and the finite-horizon argument used in
L1013. It supplies a height-dependent finite test, not a uniform finite-word predicate.

The numerical horizon constant 12.24 is valid. The exact certificate

    3^306 < 2^485

implies 2/3-log_2(3/2)>25/306. Its stated coarser horizon follows. A sharper
horizon is the least integer H with y_0^3 27^H<=2^(3d_0)32^H. For all
h>=H, A2 then makes the pd comparison automatic.

One must distinguish an actual state computation from an unrestricted parity
cylinder. To decide d_h<=b_h from parity bits, with b_h=d_0+floor(2h/3), one
needs to see whether the b_h+1 bits beginning at h are all odd. In general
checking h<H by bits needs through max_(h<H)(h+b_h), unless a stated height
bound already identifies the integer seed. A prefix of length H for the small
source does not give the same global horizon to its arbitrarily large lifts.
Their height-dependent horizons increase.

For example take an even word length M, begin with the first M parities of
source 1, and choose a positive lift 1+2^M m with

    3^(M/2)m == -2 (mod 2^D), D>1+floor(2M/3).

Its state at M is 1+3^(M/2)m, so d_M>=D and the source cut fails pd, despite
the shared initial word. The lift's larger height is essential. This is an
explicit finite witness, with no assumption about its eventual behavior.

The quinary growth majorant gives 125/32>1, so **this height argument** yields
no finite horizon there. It does not prove that every quinary pd question is
genuinely infinite: bounded quinary cycles have finite periodic tests. The
ternary/quinary distinction remains real at its stated scope. The estimate
also permits signed positive cycles; it is not a cycle exclusion.

## 4. Same-word exclusion and the full-pd collision test

the same-word exclusion is correct: two length-h blocks with the same parity word have the
same affine intercept and multiplier 3^o/2^h. Equality of their displacements
on distinct starting states would force

    (3^o-2^h)(x_t-x_t')=0,

which is impossible. This excludes same-word collisions. It does not exclude
cross-word coincidences or the joining of the two terms in the reset equation.
The reset equation of L10287 explicitly retains two different predecessor classes. Own-word transport
is not a proof that their weighted cross term cannot produce an estimate.

The retained L4843 proof already gives a collision starting at 13850, from
source 2430; that start is not full pd. The requested stronger test succeeds
on source 10075. Its complete distinct prefix has length 62 and ends in the
2,1 cycle. Time zero is full pd of depth two, and

    x_0=10075, x_24=2875, x_29=7280, x_53=80,
    x_24-x_0=x_53-x_29=-7200.                              (A3)

Its first two successors are 15113 and 22670. The whole future pd property
is checked from the exact completed orbit, including the terminal cycle.
For g=29,h=24 the word equation gives

    D=-8155476229523,
    Num=-82166423012444225=10075 D.

There is also the symmetric g=24,h=29 coincidence. Both are counted at their
own lag in P_N. All witnesses and depths are in the portable evidence driver.

This goes above the suggested 10^4 start threshold and starts with actual
growth. The collision window itself later descends below 10^4, to 80. Thus it
is not a window remaining above 10^4, and certainly not a divergent source.
The earlier finite census on its specified three sources is not contradicted;
its extrapolation to an absence of high-start full-pd carriers is false.
A3 supplies no cofinal B^2 log B production law. The necessary aggregate collision condition remains open.

## 5. First test of the proposed horizon-rarity mechanism

The proposed finite-word argument named a horizon-local cylinder measure test. It can be answered
without a large census. For an independent parity tape with one-probability
p, condition on its first three bits being 100. Then d_0=1, and the tests at
h=1,2 pass. At h>=3, failure requires at least 2+floor(2h/3) consecutive
ones. The union bound gives

    Pr(full pd at 0 and d_0=1)
      >= p(1-p)^2 [1-(2+p)p^4/(1-p^2)].                   (A4)

For p=1/2 this is 19/192>0. For p=2/3 it is 14/3645>0.
The latter word measure has positive mean logarithmic multiplicative drift,
since (2/3)log3-log2>0, equivalently 9>8. No probability limit theorem is
needed for A4 or for that mean computation.

An exact run-state dynamic program, calibrated against exhaustive enumeration
at horizons 3 and 6, gives the following enclosures for the full event at
horizon 48. The error is the explicit union bound for all later run starts:

    p=1/2: 0.19366792048 <= probability <= 0.19366792052;
    p=2/3: 0.09808357071 <= probability <= 0.09808444061.

The proof uses the rational bounds in the portable evidence output, not the displayed
decimal rounding. Earlier horizons 3,6,12,24 are retained as well.

Therefore bounded-depth pd cylinder measure does not decay to zero merely
because its tested horizon grows, even in this positively biased formal-word
control. This falsifies that particular proposed rarity explanation. It does
not model a fixed positive integer orbit or disprove a magnitude-conditioned
arithmetic statement. Such a statement would require the very ordinary-source
information that the word measure discards.


## Standing and remaining construction

All deductions here are author-recorded. Finite examples do not assert
anything about a divergent positive orbit. The word-measure probability
bound is proved by its union-bound argument; it is not a model for the
parities of one fixed ordinary integer. The finite dynamic program is an
additional exact check, with a separately bounded infinite tail.

The required comparison still has to control original inverse-density
variation, joining, curvature and source reinsertion jointly. Neither the
necessary collision count nor a universal identity supplies this bound.
The source sensitivity demonstrated here prevents a false frame exclusion;
it does not prove any of the open suppliers.

The finite evidence is rebuilt by the driver attached to
[[theory/g2_divergence/L10289_original_density_variation/_index|L10289, which separately proves the curvature-payment obstructions]].
Its source constants, cuts and probability horizons are explicit inputs.
No cached output is a premise. The exact source10075 collision descends to80;
it does not certify a window remaining above10000.
