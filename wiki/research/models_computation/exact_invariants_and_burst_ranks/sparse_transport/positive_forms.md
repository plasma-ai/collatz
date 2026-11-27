---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/positive_forms
title: "Positive forms, actual source growth and repetition"
desc: "Exact original-source form transfer, ternary content, repetition scope and the missing positive-vector height estimate."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Positive forms, actual source growth and repetition

The target is the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|full sourced positive occupation estimate]].
This page develops the arithmetic continuation of
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/return_code_arithmetic|the exact closed-return code]].
All results are author-recorded; neither an arithmetic example nor a
formal code substitutes for the orbit of one positive integer.

## Original-source form interface

Set C=16679 and use the exactly guarded return
F_k(Z)=(3^k Z+C2^k)/2^(k+11). For centers k>=19, write
K_t=sum_(i<t)k_i, M_t=K_t+11t and g_t=K_t log2(3)-M_t.
The code series satisfies H_t=1+rho_(k_t) H_(t+1), where
rho_k=2^(k+11)/3^k. An actual infinite positive execution has
H_t=1-2048Z_t/C<0. A long enough finite prefix gives that equality
at its certified binary precision only.

[[theory/models_computation/sparse_transport/L5180_positive_forms_original_source/_index|L5180 proves the positive-form and pullback interfaces]].
For A>0,B>=0 and AH_t=B modulo 2^V, put mu=V-log2(A+B).
The nonzero integer (C-2048Z_t)A-CB and the real growth bound give

    log2(Z_0+100)>mu-g_t-11.                         (PF)

For the natural j=15 original, Z_0+100<256R, so
log2 R>mu-g_t-19. This is valid across arbitrary changing centers;
the previous growth g_t is not reset at a later window.

For a fixed H in Z_2, the optimum positive-form margin tends to
infinity exactly when H is not a negative rational. This equivalence
does not prevent constructing the needed forms. It identifies the
arithmetic task; the actual target only needs exclusion of the particular
negative values 1-2048Z/C at positive integral Z.

The raw pullback is

    A_raw=3^K_t A,
    B_raw=D_t A+2^M_t B,
    D_t=3^K_t sum_(i<t)2^M_i/3^K_i.

A raw ternary height loss is not a primitive-height obstruction.
Imposing B_raw=0 modulo 3^K_t cancels its entire ternary factor
without losing binary precision. This is bijective with

    aH_0=b mod2^(V+M_t), a>0, b>=S_t a, S_t=D_t/3^K_t.

The repair therefore gives the original form lattice with a slope
condition. It does not add an independent approximation gain.

One unchanged 585-bit source realizes the finite center list

    19,20,21,19,22,20,19,20,23,19,21,20,19,20,21,19,20,22.

At t=11, K_t=223, M_t=344 and V=180, the raw pulled margin is
-99 bits, the primitive margin is254, and the removed content has
ternary valuation223. At precision2000 on the same source's actual
negative rational targets, the primitive margins stay593--594. The
latter is a lattice control, not an asserted extension of its finite code.

## Two-phase height construction and its exact failure scopes

The alternating perturbation k_i=20+i+(-1)^i, indexed from0, gives

    q=2/3, Q=q^4, u=2048q^20, x=u^2q, v=qu,
    H=T_Q(x)+vT_Q(q^2x),
    T_Q(X)=sum_(t>=0)Q^(t(t-1)/2)X^t.

[[theory/models_computation/sparse_transport/L5183_coupled_form_height_witnesses/_index|L5183 retains exact form constructions and finite witnesses]].
Adjacent type-I forms of degrees11,12 have primitive maximum-coordinate
height4126 and remainder valuation4079. Thus eliminating a second
value after coefficient cancellation does not give a positive margin
at every degree. Changing the degree of P0 is executable through the
retained `grid` function; no tested degree panel is a theorem about
all possible forms or favorable subsequences.

Imposing P2(x)=vP1(x) before elimination instead uses a polynomial
with prescribed roots. For m>=n, its coefficient polynomial is

    R(y)=(alpha y+beta) product_(r=m+1)^(m+2n)(y-q^(2r)).

Its even and odd coefficients determine P1,P2. Choose alpha,beta
for the evaluated target relation and let P0 cancel degrees0 through m.
The resulting positive primitive sum-height and valuation pairs include

| n=m | Sum-height bits | Exact valuation | Margin |
| --- | ---: | ---: | ---: |
| 1 | 185 | 270 | 85 |
| 6 | 1499 | 1725 | 226 |
| 12 | 4335 | 4395 | 60 |
| 16 | 6982 | 6735 | -247 |
| 24 | 14096 | 12759 | -1337 |

The negative witness refutes the all-degree nonnegative-margin claim
for this construction. It leaves unequal P1/P2 shapes and other
evaluated content savings open.

Freeing e=1,2,3 cancellation conditions gives e+1 forms after coupling.
For each retained lattice with n=m in {4,8,12,16}, its exact index has
binary valuation V equal to its least form valuation, ternary valuation21,
and odd first Hermite coordinate. At n=16,e=1, V=6355, a positive
candidate in the integral span has height5533, margin822. Saturating
at3 improves this candidate margin to840. A generic binary-lattice
candidate has margin3176. These are finite feasible vectors, not optima.

Full odd saturation gives exactly the binary form lattice, by L5180.
Its index does not control positive height. The control H=-5/7 has
a positive basis of determinant2^V, yet every positive form obeys
5A+7B>=2^V. A positive-cone height theorem must use structure beyond
index and sign of generators.

The next analytic input is an unbounded-precision positive-vector
height estimate for the structured span or a suitable unequal-degree
construction, transported by (PF) with the actual earlier K_t. Even
a proof for this one formal code would still require a coverage bridge
to arbitrary original integer paths.

## Repetition reserve and the entropy distinction

[[theory/models_computation/sparse_transport/L5179_repeated_return_reserve/_index|L5179 proves an unchanged-source repetition bound]].
If equal factors W occur at i<j, then

    log2(Z_0+100)>M(W)-g_j.

No periodic approximation optimality is used: the two actual positive
states have a positive difference divisible by 2^M(W). The complexity
consequence is log2(Z_0+100)>30n-g_K p(n) for centers in [19,K].
In particular p(n)=n+1 is excluded for K<=70. The known full
Thue-Morse exclusion L5174 is stronger than restricting such a code
by a small-alphabet complexity estimate.

Positive entropy is not the remaining class. Append all words of
length m, then a constant block twice the entire current length, at
each stage m. The resulting word has p(n)=2^n but unbounded
repetition score, so it is excluded. Conversely independent fair
19/20 codes have bounded score almost surely, with the exact tail bound

    Pr(score>=B)<2*620^2*2^(-B/31).

These formal words have full binary language almost surely. No integer
seed is asserted for either example. The surviving class must be
described by actual arithmetic conditions and the bounded score, not
by an entropy label. There is no proof that periodic approximants
exhaust all possible arithmetic constructions.

Cross-shift counting supplies no extra occurrence-time bound. Exact
de Bruijn prefixes of orders3 through8 have 2^n distinct first
length-n factors; each entire prefix is realized on one original.
At n=8 that original Z_0 has8041 bits. These are different sources
for different finite prefixes, not one infinite execution.

## Real tails and the remaining obligations

For a code with centers at least19, the positive real tail

    e_t=(C/2048)sum_(s>=1)product_(r=0)^(s-1)rho_(k_(t+r))

satisfies

    0<e_t<=8744599552/88519643, 98<8744599552/88519643<99.

Only centers at least26 give the stronger bound
e_t<=1119308742656/2404426874857<0.47. Constant center19 refutes
the stronger bound on the larger alphabet. The identity
lambda*3^K_t/2^M_t=Z_t+e_t therefore permits floor carries0 through98.
For every finite compatible code, choose a terminal real tail in this
interval and solve backwards. Nested real intervals at finite depth
are not an arithmetic contradiction for a positive integer source.

The held exclusions and new form identities leave three obligations:
exclude the remaining infinite integer macro codes; supply actual
smaller-source certificates for arbitrary paths, including failed guards;
and bound the full residual positive occupation. The first is implied
by convergence, but its strict weakness has not been established.
The unrestricted smaller-source selector and the full energy estimate
are C-equivalent; requiring a specified logarithmic correction cost
adds a sufficient condition whose converse is unproved.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/_index|continuation evidence]]
reproduces the exact finite checks and native cycle controls. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/guarded_exits|guarded merger construction]]
supplies a separate actual-path bridge for two countable classes,
with its coverage hypotheses still explicit.
