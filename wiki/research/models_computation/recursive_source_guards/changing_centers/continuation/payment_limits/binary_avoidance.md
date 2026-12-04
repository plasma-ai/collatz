---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/binary_avoidance
desc: "Strict real windows, exact least lifts, and the repeated-factor obstruction for the open 243/128 binary-block problem; two transported congruences give one bound."
tags: []
sources: []
created: "2026-10-28T18:05:00Z"
updated: 2026-10-28T18:11:13Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/payment_limits/binary_avoidance

***

## Exact scope of the additional obligation

[[theory/models_computation/source_elimination/L10011_binary_block_reduction/_index|L10011 reduces GE_bin to a two-residue integral map]]:

    q*h_(n+1)=p*h_n+d*epsilon_n,
    (p,q,d)=(243,128,115),
    h_n=-epsilon_n modulo q, h_0=106 modulo d.

Each fixed positive h_0 determines its bits; independent finite CRT
lifts do not specify an infinite survivor. Eventually periodic words
cannot have a positive survivor. The open assertion is exclusion of
all positive aperiodic survivors. It is necessary for the full
Collatz target, but no embedding of every such source into L5511's
particular progression is established.

[[theory/models_computation/source_elimination/L10015_binary_block_repetition/_index|L10015 proves the strict rational-power formulation and repeated-factor bound]].
For xi=h_0+theta_0 one has h_n=floor(xi*(p/q)^n), with
0<theta_n<q/p for epsilon_n=0 and d/p<theta_n<1 for epsilon_n=1.
These windows plus the integer residue conditions give a converse.
The nearest-integer shadow xi*(p/q)^n/q occupies an arc of width 2/p.
Its inequality alone is not the retained converse. The residue of h_n
is its units digit in base 128, equivalently digit n of floor(xi*243^n),
not digit n of h_n.

## Published theorem boundary

[[../library/dubickas_2009_powers_small_interval/_index|Dubickas's Theorem 1 excludes eventual confinement to a closed torus arc of width 1/p]]
for coprime 1<q<p<q^2. Those arithmetic hypotheses hold here, but
the available width 2/p is too large. The
[[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_4|earlier spread theorem]]
also supplies the 1/p threshold. Neither statement proves GE_bin.
The former proof uses arithmetic and repeated words, so the failure
of its stated width hypothesis does not prohibit all arithmetic
refinements of that method.

No implication to or from the classical Mahler 3/2 Z-number problem
is established. The resemblance is a comparison of formulations.

## Least lifts and the attempted repetition repair

For a length-n word epsilon, the unique permitted class is

    h_0=-d*sum_(i<n) epsilon_i*q^i*p^(-i-1) modulo q^n,
    h_0=106 modulo d.

The evidence enumerates all 2^n words at every depth 1<=n<=16, using
exact CRT arithmetic, and replays each minimizing word. Selected minima
are m_4=785638016, m_8=55776180184539776,
m_12=335884062876954230381951 and
m_16=3520863198562766377308167871871. All sixteen pass m_n>=2^n.
The finite table neither proves this inequality for all n nor proves
that the minima tend to infinity.

Equal length-L factors at i<j give
q^L divides h_j-h_i and
j>(L log q-log(h_0+1))/log(p/q). Thus a survivor must have
liminf P(L)/L>=7.569101815457..., excluding Sturmian words.
To conclude by repetition one would need an arithmetic upper bound
below this threshold infinitely often. A binary alphabet permits
2^L factors and gives no such upper bound.

At a split k inside the repeated factors the difference is multiplied
by (p/q)^k. The resulting divisibility p^k*q^(L-k) cancels against
the transported upper value bound, giving the same q^L inequality.
This attempted two-place improvement therefore supplies no second
independent factor. The exact evidence checks every split of repeated
factors in the finite least lifts and four retained longer lifts.

For a native shortcut word the same calculation multiplies a common
prefix difference by 3^a/2^k and similarly cancels. In the 75 retained
blocked power certificates, all clocks t<b have

    x_t>(3^A-9)/18-1>2^b,

because A>=b+6 in every case. Thus the elementary small-state
repetition test is unavailable on that panel. This does not remove
the extra information in the full identity
2^t*(x_t+1)=3^(A+o_t)+K_t. No source-specific bound strong enough to
use that identity for cumulative payment has been proved here.
