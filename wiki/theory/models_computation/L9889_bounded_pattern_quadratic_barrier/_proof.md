---
name: theory/models_computation/L9889_bounded_pattern_quadratic_barrier/_proof
desc: "Author-recorded argument, with exact scope and remaining limitations."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9889_bounded_pattern_quadratic_barrier/_proof

***

Author argument, not independently examined. This is a certificate-class
barrier and does not solve Collatz.

Fix k in {1,...,6}. Let C_k(n) count all length-k blocks of the canonical
ternary word, H=bitlen(n), and b=(v2(n),v2(n+1),v2(n+10)). Let q be the
retained dense terminal machine. Suppose, apart from finitely many local
(q,H,b) overrides, F(n) is a polynomial of TOTAL degree at most two in
(C_k,H,b), with rational coefficients depending on q. Suppose F is bounded
below on positive ternary units. Then F cannot strictly pay every halted
unit edge. A natural scalar rank is therefore excluded.

The form need not be positive semidefinite and its coefficients need not
be nonnegative. The theorem does not cover full dense transition counts,
unbounded-degree expressions, arbitrary H-dependent coefficients, or guards
which select different quadratic pieces by comparing their values or the
count coordinates. It does not cover an arbitrary additional local Phi(H)
outside the stated polynomial-plus-finite-override form. It is scalar,
not a theorem for lexicographic tuples of these polynomials.

## 1. Ordinary-integer realizability of an open flow neighbourhood

Work only at q=41 and b=(0,1,0). Let N=ell-k+1 be the number of blocks and
let p0=1/3^k be the uniform block-frequency vector. Put alpha=log_2 3.
The space V of zero-total, zero-divergence flows on the k-block de Bruijn
graph has dimension 2*3^(k-1).

Every rational positive balanced flow p sufficiently close to p0 is
realized as a cyclic word frequency. Multiply its rational edge counts
by a common denominator. The resulting positive balanced directed
multigraph has an Euler circuit, giving a word u with those cyclic counts.
Use a fixed canonical positive prefix P, then u repeated t times, then
eight final ternary 2s. This gives

    C_k(n_t)=N_t p+O(1),   H(n_t)=alpha N_t+O(1).

The terminal state is exactly 41 because the final eight 2s reset it.
Choose P=1 modulo four. Reading u acts on residues modulo four by an
affine permutation x -> 3^|u| x + value(u). Restrict t to multiples of
its finite permutation order. The repeated part then preserves P modulo
four, and appending eight 2s also preserves it. Hence n_t=1 modulo four,
which is exactly b=(0,1,0). The last trit is 2, so these are units.

This realizes the whole rational open flow neighbourhood with the needed
joint guards. It is a lower-bound test on ordinary integers, not a claim
that the independently pumped words form an orbit. It does not introduce
independently chosen valuations or terminal states.

## 2. Consequences of the lower bound

After substituting q=41 and b=(0,1,0), write

    F(C,H)=P2(C,H)+P1(C,H)+P0,
    P2(C,H)=C^T A C+2H a^T C+beta H^2,

with A symmetric. Finite local overrides vanish on the long test words.
The previous realization and the lower bound imply

    p^T A p+2 alpha a^T p+beta alpha^2 >= 0

for every p in an open flow neighbourhood of p0, by continuity from the
rational points. Let gamma=P2(p0,alpha).

If gamma=0, p0 is an interior minimum on that affine space. Therefore

    v^T(A p0+alpha a)=0 for every v in V,
    v^T A v>=0 for every v in V.

These conclusions concern the ACTUAL jointly realizable flow directions.
There is no unsupported elimination of H*b or b^2 coefficients by
independent state/valuation cone realizers.

## 3. A positive normal coefficient fails on a climbing family

If gamma>0, use the native climbing blocks with a final eight odd steps,
which force q=41 at every measured endpoint. Choose their dyadic tail
denominators sufficiently large that their k-block frequencies are as
close to p0 as desired. The deterministic head lemma retained with L9886 and the
climbing construction give, on ONE positive unit and jointly at all
endpoints,

    N_i-N_(i-1) = (1-log_3 2) j_i+O(J_(i-1))+O(1),
    C_i=N_i p0+E_i,
    ||E_i|| <= epsilon j_i+O(J_(i-1))+o(s),
    H_i=alpha N_i+O(1),   N_0=ceil(s^(5/4)).

All b values equal (0,1,0); fixed prefixes and the appended native odd
run change only the fixed constants. Choose epsilon small and the
escalation ratio large before s tends to infinity. Expanding P2, its
positive normal change is of order gamma N_0 j_i. Error terms are
O(epsilon N_0 j_i)+O(N_0 J_(i-1))+o(N_0 s)+O(j_i^2)+O(N_0).
They cannot cancel that increase. The linear polynomial changes by
O(j_i)+o(s), and the finite overrides are zero. Thus F increases over
an actual positive native segment, contrary to payment.

## 4. The zero-normal case is a positive energy or bounded-slope recovery

Suppose gamma=0. At each measured endpoint of a balanced forced-state
family, fix the first and last k-1 trits and the ternary length. The
divergence of C_k is then fixed. Choose one fixed vector e of total zero
and that divergence, so

    C_k=N p0+e+v,  v in V,
    H=alpha N+eta,  |eta|<=a fixed constant.

Expansion and the vanishing derivative on V give the v-dependent part
of F exactly as

    v^T A v + [2 A e+2 eta a+ell_1]^T v,

where ell_1 is the fixed linear-count coefficient. Crucially the term
proportional to N vanishes. The remaining linear coefficient is uniformly
bounded, independently of N. All omitted terms agree at endpoints with
the same N,H and boundary words.

If A is nonzero on V, its restriction to V is positive semidefinite by
section 2. The exact periodic vectors for denominator exponents
11,...,10+2*3^(k-1) span V. Some such vector therefore has positive A
energy. The forced-state escalating balanced construction makes this
energy increase quadratically in the newest tail length; its uniformly
bounded linear term cannot reverse it. Binary lengths have at most two
values, so choose two of three measured endpoints with the same H.
Every other local guard is already fixed. Their F values increase.

If A vanishes as a quadratic form on V, polarization makes its bilinear
restriction to V zero. On each fixed (N,H,b,boundary) slice, F is therefore
a linear function of v with a Lipschitz constant bounded independently
of the slice. Use a sufficiently large tail denominator and the balanced
construction to make the actual count displacement smaller than the
strict lattice margin times the native separation. The same restricted
uniform-Lipschitz argument as in L9886 is now applicable. It contradicts
strict payment. Rational polynomial coefficients put F on one fixed
discrete lattice, as required by that last argument.

The three cases gamma>0, gamma=0 with positive energy, and gamma=0 with
zero restricted energy exhaust the hypotheses. L9883 and L9885 check the finite reset and span identities;
L9884 checks a literal forced-state source. The open-flow realization above is
an elementary constructive proof, not an untested independence premise.

The whole native chain may be chosen above every exceptional lookup height:
its source has logarithmic size of order s^(5/4), and its total parity
precision is O(s). Thus all internal iterates, as well as measured endpoints,
avoid the finite overrides. The rational polynomial's common lattice
margin therefore applies to every edge summed in the last contradiction.

## Controls and remaining distinction

All descent contradictions use one positive ordinary integer realizing
its complete parity word, with every intermediate value greater than
one. The separate positive 3x-1 and 5x+1 cycles still contradict any
globally strict rank by telescoping. This proof makes no claim that a
feature's name or isolated positivity separates those controls.

The full-DFA centered contrast repair is outside this theorem: those
counts retain arbitrarily long state history, and no finite-width pattern
replacement has been proved for their fluctuations. A larger periodic
span theorem, or a different joint-domain argument, is still needed there.
