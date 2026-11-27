---
name: research/models_computation/height_preserving_phases/weighted_restarts
title: "Weighted restarts and the unresolved arithmetic charge"
desc: "An all-gap next-quiet bound and a continuous-profile obstruction leave a global actual-core estimate open."
tags: []
sources: []
created: 2026-10-24T22:56:35Z
updated: 2026-10-25T00:40:01Z
---

# Weighted restarts and the unresolved arithmetic charge

***

The target is uniform exponential decay of the size-twisted offset
character (H), as defined in the
[[research/models_computation/height_preserving_phases/_index|conditional
height sketch]]. The strongest local observation used here is
[[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_index|L1171's
unmarked quadratic comparison]]. The following argument does not establish
(H), nor does it remove the separate predecessor-density and exponent
interfaces needed for universal positive-integer convergence.

## Complete conditional argument

Let independent paired heights have P(b=h)=(h-1)2^(-h), h>=2, and let
B_i be their partial sums. At a fixed primitive xi put

    V_i(B)=|1-e_(3^(n-2i+2))(-xi 2^(1-B))|^2.

L1171 bounds the actual coefficient energy by
E product_i(1-V_i(B_i)/16). Its exact killed path conditioned on terminal
survival has one common law Q_2 and satisfies

    D(Q_2||P_2)+(1/16)E_Q2 sum_i V_i <= log(1/E_n).

The uniform sufficient input **[GAP H-EO]** is

    inf_nu {D(nu||P_2)+(1/16)E_nu sum_i V_i} >= c n

for some c>0, uniformly in primitive xi. By the Gibbs identity the
left side is -log E exp(-sum_i V_i/16). It is therefore equivalent to
exponential decay of this positive supplier, and to its exponential
small-phase lower tail. Necessity for the original Fourier hypothesis
is not asserted; its strength relative to the conjecture is unknown.

The intended mechanism is to charge compatible quiet crossings while
keeping the actual integer core, all original probabilities and the
initial and terminal conductor terms. A normalized surviving-prefix
law cannot silently replace its unnormalized mass: its normalization
is part of the entropy cost.

## The next-quiet bound and its exact boundary

At a quiet entry r=2^s R modulo 3^N, with R odd and prime to three, let
tau be the first paired height above s and let G=B_tau-s.
[[theory/models_computation/L1003_weighted_quiet_restart_bound/_index|L1003]]
proves the exact identities

    P(tau=j,G=g)=2^(-s-g)[(g-1)binom(s,2j-2)+binom(s,2j-1)],
    P(G=g)=g 2^(-g-1).

If every column from tau up to the next quiet entry is white, use its
fixed discount a in (0,1). Summing every white wait gives the generating
function

    F_a(z)=z/((2-z)^2-a z^2),
    F_a(g)=(rho_plus^g-rho_minus^g)/(4 sqrt(a)),
    rho_plus=(1+sqrt(a))/2, rho_minus=(1-sqrt(a))/2.

Conductor pinning then bounds the weighted probability that the next
quiet entry has depth at least ceil(log_2 n)+2 by C(1+s)^(-eta), with
eta=-log(rho_plus)/(2 log 2). Every overshoot and transition integer is
summed. Composing at stopping times retains the actual successor core;
two deep next-quiet entries with intermediate depth at least L have
weighted mass at most C^2(1+s)^(-eta)(1+L)^(-eta).

This gives only logarithmic cost per large depth. For K comparable
crossings of size n/K, K log(n/K)=o(n) when K=o(n). More seriously, a
next-DEEP entry may be preceded by shallow quiet returns, whose phase
loss can be arbitrarily small. Giving each of those states the same
white discount is invalid. Discarding their colors entirely gives

    F_1(z)=z/(4(1-z)), F_1(g)=1/4 for every g>=1,

so that scalar comparison loses its decaying height envelope. This
rejects that comparison, not the actual positive kernel or (H).

## The actual-core composition test

The evidence of L1003 evolves exact masses after the old top exit.
A white landing receives a=64/65 for epsilon=1/8. At a shallow quiet
landing it either stops, testing the next-quiet theorem, or continues
with factor one, testing the repaired next-deep relaxation. The first
deep quiet landing retains its full (N',r') before a second transition.
All pre-exit losses are discarded, so this is an upper relaxation,
not the Fourier energy. Escaped height mass is a retained upper error.

The four input triples (N,s,R) are (40,40,-55105), (32,30,1),
(64,72,1) and (96,108,1); every mode uses cutoff 2N above the old top.
On the first triple the next-quiet mass exceeds 2/5 and allowing shallow
returns raises it above 1/2. No tested two-restart path reaches the
chosen total-depth threshold 9N/5, but omitted mass is nonzero; this
is not a uniform exclusion. Exact inputs, recurrence comparisons and
rational outputs are reproducible from the claim's evidence entry point.

## The continuous-profile potential test

A natural repair tries a potential W_N(r) for the full phase-weighted
kernel, including shallow states. Suppose its leading exponential size
is a continuous function of normalized dyadic depth and odd-core size:

    log W_N(r)=N f(v2(r)/N,log|oddcore(r)|/N)+o(N)

uniformly over primitive centered integer states. Suppose also that an
all-state fixed m-column inequality contracts it by exp(-delta).
[[theory/models_computation/L1004_continuous_profile_potential_obstruction/_index|L1004]]
proves

    delta/(2m)<=f(0,0)<=kappa

for every uniform upper bound W_N<=exp((kappa+o(1))N). Thus the certified
contraction cannot exceed the initial conductor charge. Finite positive
sums of powers of conductor, depth and core magnitude are covered, as
are uniform subexponential corrections and every fixed grouping length.

Two separate actual fixed-probability words force
f(log_2(3),0)<=f(0,log3)<=f(0,0). A full original-law coherent family
has probability and total phase weight tending to one; it travels from
depth log_2(3)N-o(N) to o(N), leaving conductor
(1-log_2(3)/2)N+o(N). Iteration gives the displayed ceiling. The two
forced words have different cores and are compared only by the proposed
profile. They are not concatenated into a slow-path counterexample.

**[GAP H-W]** The required global estimate must retain distinctions
between actual cores that this profile identifies, at leading exponential
scale if using this potential strategy. No such bound has been obtained
for arbitrary shallow strings and growing numbers of entries. A proved
reached-state restriction or a different Fourier argument also lies
outside the obstruction. These are open mechanisms, not established
repairs. The original two-restart and potential first tests are complete;
more samples of the same local norm cannot supply the missing estimate.

## Integer lifts and the reached law

Summing over every ordinary integer lift is a concrete arithmetic
alternative to a continuous size profile.
[[theory/models_computation/L1005_integer_lift_potential_obstruction/_index|L1005]]
proves that this sum converges, but its exact operator introduces nine
old-conductor classes. Genuine fixed-probability paths give unbounded
row ratios for every nonzero power of the sum. Geometric completion over
all lower conductors, its reciprocal, and finite positive sums of direct
completions also fail to pay a positive net rate at their stated scopes.
These arguments do not assume the lift sum has a continuous profile.

The
[[research/models_computation/height_preserving_phases/integer_lift_potentials|actual-prefix formulation]]
keeps all prefix masses and the terminal survival factor. Its missing
input is a global information or phase estimate under that single law.
No such contraction follows from reindexing lifts or from normalizing
the surviving prefix. The result closes the tested construction and
repairs, while EO and H remain open.

## Controls and standing

All new estimates and obstructions here are author-recorded. No independent
review is inferred from exact executable checks. Negation preserves the
phase geometry. L1003's early-column comparison uses 3^3<2^5; L1004's
long coherent family uses 9<16. The corresponding multiplier-five
steps fail. Every object here is an exact finite integer residue or a
finite-word probability law; none selects the infinite itinerary of
one positive integer. The whole conjecture remains open.
