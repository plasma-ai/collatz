---
name: research/models_computation/tao_power_rate/tree_and_pinning
title: Permutation averaging, conductor pinning, and the remaining global cost
desc: Exact permutation and pinning mechanisms retain their narrower scopes; the missing step is a uniform common-frequency lower tail or weighted description bound.
tags: []
sources: []
created: '2026-10-24T21:00:00Z'
updated: '2026-10-24T21:00:00Z'
---

# Permutation averaging, conductor pinning, and the remaining global cost

***

The target remains a power upper bound for the logarithmic density of
starts with Syracuse minimum above a fixed threshold. The conditional
density step is held; uniform joint exponential mixing is open.
The mechanisms below identify precise sufficient inputs and distinguish
them from local facts that do not yet provide a rate.

## Tree averaging keeps more phases, but its lower tail is open

For a word block U write lambda_U=3^|U|2^(-A_U).
The [[theory/models_computation/tao_power_rate/L1172_permutation_tree_coherence/_index|tree partition theorem]] gives

    Z_(U,V)(eta)
      =[Z_U(eta)Z_V(eta lambda_U)+Z_V(eta)Z_U(eta lambda_V)]/2,
    E|Z_n|^2=E exp(-L_n),    L_n=sum_v -log kappa_v.

The expectation on the right includes the original letters and
independent fair ordering choices. The local charges depend on those
choices and inherited frequencies. Existence of a positive exponential
rate for E|Z_n| is equivalent to one for E|Z_n|^2 and to

    P(L_n<=delta n)<=C exp(-cn)                         (TL)

for some delta,c>0 uniformly in primitive frequencies. It is sufficient
for joint mixing. No converse from joint mixing to this supplier, or
equivalence between (TL) and a deterministic depth budget, is proved.

For any alpha<(log_2 3)/2, actual dyadic heads of length floor(alpha n)
at ambient modulus 3^n have E|Z-1| exponentially small under every
value-independent permutation average. In the tree partition their
total charge is exponentially unlikely to exceed any fixed positive
constant. A successful argument must also charge the remaining part
of the full word; an observation on every early head is false.

Full height-fiber averaging is a different operator. Its compositions
can have different multisets. The
[[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/composition_fibers|typical-fiber observation]]
gives a polynomial unit-phase deficit, and the
[[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_index|quadratic Schur comparison]]
transfers it to an original-law positive upper bound.
Jensen has the wrong direction to transfer that deficit to the tree.
At height four, the two-letter permutation orbits already give an
explicit counterexample to that inference.

## Fixed descriptions do not count all compatible chains

The [[theory/models_computation/tao_power_rate/L1173_composite_conductor_pinning/_index|composite pinning theorem]]
fixes an odd initial core, all full top rises, conductor offsets and
transition integers. Their composite coefficient is a two-adic unit;
N is then pinned modulo 2^(T-2), where T is the sum of full rises.

A full rise is next remaining depth plus the white gap. Omitting that
gap is false for an actual retained n=40 chain. Fixing depths without
gaps also fails to fix the composite coefficient, as the explicit
two-chain integer example in the proof shows.

Pinning uniqueness alone is not a growing-description bound. A
purported entropy count must say what is fixed, which descriptions
are identified, and which original-law or weighted measure is counted.
An average count has no automatic implication for every actual chain.
The fixed-number Subspace-Theorem budget does not provide thresholds
uniform in the number of entries, and no effectiveness claim is made
for that source method.

The local successor estimate is valid under its stated size condition:
after a depth-s crossing, a next black entry with bounded vertical gap
and depth at least ceil(log_2 n)+2 has probability at most
C/sqrt(1+s)+C exp(-cs). This gains only a logarithmic cost per crossing
in an entropy calculation.

## The weighted description sum that remains

Let p_s(j,z) be the actual law of the first marked exit column and
vertical overshoot from a depth-s entry, and let omega be the future
independent holding increments. For a proposed compatibility event F
and actual white cost W,

    E[1_F exp(-qW)]
      =sum_(j,z) p_s(j,z)
           E_omega[1_F(j,z,omega)exp(-qW(j,z,omega))].    (1)

A first-passage atom estimate can bound the factor depending on j
by C/sqrt(1+s), with exponential overshoot tails. A fixed-description
pinning result can bound the number of j inside one fully specified
description. Neither bounds the sum over transition integers, gaps
and later descriptions in (1).

Even a constant weighted capacity after each crossing would yield
only a product of inverse-square-root costs. If K crossings have
lengths comparable to n/K, their logarithmic cost is of size
K log(n/K), which can remain o(n). Short crossings interposed between
large ones also cannot be assigned a long-crossing atom bound.
This is the unresolved range of a probability-weighted repair.

## The quadratic route makes its measure precise

The [[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_index|exact quadratic path theorem]]
keeps one primitive xi and gives

    D(Q_2||P_2)+(1/16)E_(Q_2) sum_i V_i <= log(1/E_n),

where P_2 is the original paired-height law, Q_2 is a particular
terminal-conditioned killed law built from the actual amplitudes, and
V_i observes every paired output phase. If mixing fails, both costs
on the left are sublinear at actual frequencies.

An open sufficient input is a linear lower bound for

    D(nu||P_2)+(1/16)E_nu sum_i V_i

over all path laws nu at the same xi. Equivalently, seek an exponential
lower tail for the unmarked phase sum under P_2. This input is stronger
than merely constructing the positive representation and is not claimed
equivalent to the original Fourier estimate.

The common-frequency restriction must survive every restart. A useful
next test retains the free energy paid by the prefix when pricing a
long crossing, a short intermediate crossing, and another long crossing.
A conditional pinning count should be inserted into (1) together with
that prefix cost, rather than charged independently by its smallest atom.
The required new estimate is a linear global entropy or phase cost.
No such estimate is supplied by the local lemmas.

## Controls and standing

All identities and local lemmas cited above are author-recorded.
No fitted decay exponent or finite Monte Carlo average is a premise.
Negating frequency preserves every modulus, count and entropy cost,
as required by the 3x-1 comparison. The operator and entropy identities
also hold at base five; the missing global input must therefore use
base-three arithmetic. The density implication uses positive-integer
cylinders and inverse counting, not a claim about every individual orbit.

Neither a permanent logarithmic window loss under arbitrary mixing nor
failure of every positive exponential rate for the actual base-three
oscillation has been established.
