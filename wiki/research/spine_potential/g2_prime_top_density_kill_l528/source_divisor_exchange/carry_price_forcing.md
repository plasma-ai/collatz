---
name: research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/carry_price_forcing
title: "Signed carries and the unresolved source-forcing step"
desc: "Exact carry prices, least-source predecessors, future-minimum tail bounds and bounded-defect controls isolate the remaining joint selection input."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Signed carries and the unresolved source-forcing step

The [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|whole-L528 sketch]]
still lacks AF: full H2 and global leastness must acquire arbitrarily long
paid schedules from one horizon-independent initial payment. The following
arguments are author-recorded. Published logarithmic results retain their
statement-level, proof-unverified standing. No necessary condition below
is substituted for AF or claimed to be a weaker keystone.

## Couple the residual and primitive cores

[[theory/g2_divergence/L12997_shifted_carry_price/_index|L12997 gives the exact shifted-carry price]].
For c=h/b, q_i=(X_i+c)/P_i and positive shifted endpoints, set

    A=3^(s_u-s_t)(bX_t+h), B=2^(u-t)(bX_u+h), D=B-A,
    W=D/(b2^(u-t)), g0=gcd(non6(bX_t+h),non6(bX_u+h)),
    I=non6(bX_t+h)non6(bX_u+h)/g0^2.

When D/gcd(A,B) is prime to6, Jstar=|W|I. That condition is forced
in the comparable branch with CS/H<1/2. Otherwise the full primitive
formula, including the remaining native factors, is required. Thus small
signed cancellation and a favorable gcd are not independent choices.

For c=1, every nonzero carry is at least1/2. For c>1 it can be signed
or much smaller: c=5 on the actual step1->2 gives D=-4. On the fixed
L12993 source, c=5 on58..77 gives W=-126441/524288, while c=23/11
on10..57 gives W=-67006165684185/387028092977152. Neither comparison
pays. The exact evidence tests all64098 nonzero birth comparisons with
t<u<=149, u-t<=120, payment at u, terminal at u+1, and shifts
0,1,5,23/11,7/5,19/5. Each family has zero paid pairs in that domain.
This does not cover arbitrary later payment cuts or affine combinations.

The six edge occurrences in
[[theory/g2_divergence/L12993_paid_affine_return_blocks/_index|L12993's successful supported schedules]]
instead have Jstar=|y'-y| non6(R)non6(S). Their consecutive core
products are11507,14117845, then5 or127295. They are actual coupled
successes and are outside the single-birth absence test.

The remaining input is a bound selecting one observed return basis and
supported affine coefficient for which residual, primitive cores and
terminal denominator pay together. A failed bank of birth rows does not
provide an actual source exit.

## What leastness actually bounds

Let n be the least positive divergent H2 integer. Forward states retain
divergence and H2, so X_t>n for t>0 and all states are distinct. Put
b=v3(X_t+1). The positive integer

    y=(2/3)^b(X_t+1)-1

follows b actual odd steps to X_t: its plus-one value is divisible by
2^b, and each of those steps multiplies it by3/2. Hence y is also
divergent H2, and leastness gives

    (3/2)^b <= (X_t+1)/(n+1).

In particular v3(n+1)=0. This is a valid use of ordinary integrality.
It does not bound b uniformly at later large states. Even after removing
all ternary content, y can be of order X_t^(log(2)/log(3)), well above
the fixed n. Replacing n by the future minimum is unjustified: this
ancestor need not occur in the forward tail. That missing comparison,
not the predecessor identity, blocks this exit argument.

The corresponding consecutive-run identity uses odd parts, not non6
cores; L12997 retains the explicit11,17,26,13 counterexample to that
substitution. Its ordinary full-pd control86093441 has plus-one value
2*3^16, preceded by an even step, and no future odd run longer than6.
Ternary content cannot be identified with a long-odd-run event.

## Future minima give a quantitative but insufficient repair

Let kappa_t=X_t/P_t and R_t=P_t(kappa-kappa_t). The
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|author-recorded reciprocal estimate of L6000]]
applied to every finite tail gives, with m_t=min_{i>=t}X_i and
K=8/(1-2^(-1/40)),

    R_t/X_t <= exp(K/(3m_t^(1/40)))-1.

This uses distinct positive integer states. At the cofinally many genuine
future-minimum indices, m_t=X_t, so R_t=O(X_t^(39/40)). A finite
computed tail is not used as an infinite R_t.

The plus-one originals q_t^+=(X_t+1)/P_t are unchanged at odd steps
and increase by1/P_t at even steps. They tend to kappa. Every ordinary
positive integer has a future even step, so q_t^+<kappa and R'_t=R_t-1>0.
For every later distinct birth,

    D=3^O R'_t-2^L R'_u,
    (2/3)^d/(X_t+1) <= D/(3^O(X_t+1)) < R'_t/(X_t+1).

The lower bound uses the first positive even injection after d odd
steps. The upper bound tends to zero uniformly in u>t, proving late
comparability. It cannot be substituted for a lower bound on the same
ratio in a necessary price inequality.

If the old plus-one row also pays its leading at u=t+L, then
X_u+1<=(3/2)^L(X_t+1) and L12997's exact leading give

    (32/27)^L <= C_a^2 2^(2d)(X_t+1)^3.

Thus L=O(log X_t) and log X_u=O(log X_t). At a future minimum,
the positive logarithm log(q_u^+/q_t^+) is O(X_t^(-1/40)). Its
ratio has the form2^a3^b(k/g0)/(m/g0), with native exponents
O(log X_t) and rational height at most log I. Apply
[[../library/matveev_2000_linear_forms/_index|the retained primary Matveev2000 Corollary2.3]]
to2,3 and that rational, omitting the last logarithm when the rational
is1. The form is nonzero. At the source's claims-checked,
proof-unverified standing, the specialization yields for large X_t

    (1+log I)(1+log log X_t) >= c0 log X_t,

where c0>0 depends only on the fixed bounds. The rational height and
the O(log X_t) exponent bound are the two inputs to this specialization.
No new premise from Yu1998 is used here; its retained standing is unchanged.

This excludes bounded or polylogarithmic I in these windows. It does
not exclude the polynomial upper scale I<=2C_J X_u^eta needed by the
price test when eta=15/16. Nor is cofinal coincidence of shallow full-pd
anchors with the future-minimum indices proved. A stronger core estimate
or a joint time-selection theorem is still missing.

## Growing injections and bounded-defect controls

At a full-pd anchor of depth at most V, let z_j be the position just
after j even steps, with z_0=0. The next odd run has length at most
V+2z_j/3. Hence

    z_{j+1}<=(5/3)z_j+V+1,
    z_j<=(3/2)(V+1)((5/3)^j-1).

A window containing at most e even injections has length at most a
V-dependent constant times(5/3)^(e+1). The logarithmic windows required
by [[theory/g2_divergence/L12994_full_pd_anchor_price_floor/_index|L12994]]
therefore require at least order log log X injections. The recorded
fixed-dimensional S-unit statement supplies no uniform estimate when
the number of terms grows this way. Other regroupings are not excluded.

[[theory/g2_divergence/L12998_bounded_defect_h2_controls/_index|L12998 supplies the bounded-defect first test]]:
arbitrary concatenations of(110)^3 10 and(110)^4 10 expand, remain
depth-two, and inject exactly3/2 in the center-five coordinate at
each block. Their pure110 stretches stay bounded. Every finite word
has arbitrarily large positive full-H2 convergent lifts with no descent
inside it. Thus formal H2, real completion and long prefix expansion
do not themselves force the desired repeated-center compression.

## Consumer containment is not a supply equivalence

The [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/anchor_and_tail_limits|conditional Evertse consumer]]
gives an ineffective ceiling X_* for a paid edge with fixed constants.
Its implication is edge at t => X_t<=X_*. The converse is false.
On the positive cycle1,2 take C_a=C_v=c=1,C_J=1/4,eta=0. The
initial value1 is paid. At X=1 there is no distinct pair. At X=2
the free body is{1/2,1,3/2,2}, the required maximum is2 and the
minimum complete price is1/2. No edge is paid, although X is bounded.
L12998's evidence checks this exact finite body.

The local unrestricted rational bank can be parametrized using X alone;
history and source restrictions select a subset of it. Its ceiling
neither gives the subset a successor nor refutes an implication that
forces one from a hypothetical counterexample. A contradiction proof is allowed
to force an object which its consumer excludes. The
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/recovery_lattice|coupled recovery and native-denominator analysis]]
retains a tested affine escape while isolating another restricted failure.
