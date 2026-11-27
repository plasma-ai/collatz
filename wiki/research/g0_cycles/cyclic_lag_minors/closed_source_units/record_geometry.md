---
name: research/g0_cycles/cyclic_lag_minors/closed_source_units/record_geometry
desc: "Exact rung coupling and modular-height attempts, with the gap-free order obstruction and chosen-prime cancellation control."
tags: []
sources: []
created: 2026-10-28T00:58:36Z
updated: 2026-10-28T00:58:36Z
---

# research/g0_cycles/cyclic_lag_minors/closed_source_units/record_geometry

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
novelty claim or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

Write mu*x_i+c=2^{e_i}x_{i+1} for one closed odd cycle,
with positive exponents, K phases, A=sum e_i, B_0=0 and
B_{t+1}=B_t+e_t. Extend x periodically and B by B_{t+K}=B_t+A.
Put D=2^A-mu^K and S_t=sum_{0<=u<t}mu^{t-1-u}2^{B_u}; S=S_K.
Then D*x_0=cS. For positive forcing and positive labels, D>0;
rotate to the minimum m=x_0. The target uses mu=3,c=1.
All signed and multiplier-five controls keep their native mu and c.
N_{2,3}(z)=|z|_infinity |z|_2 |z|_3 for nonzero rational z;
core_6(n) removes all factors two and three from |n|.

The record and order theorem is proved in [[theory/g0_cycles/L2967_record_ladder_gap_free_order/_index|L2967, including the logarithm domain and full-label order]].

## 2. First-crossing and rung-residue attempts

### 2.1 Tree first test: completed; a universal up-edge supplier is false

All three 306-state words have zero up-edges. Their second-smallest
labels point downward to the minimum: the edge length is 1 for the first
two and 27 for the third. The exact tree and masses are retained in
`record_tests.json` from the evidence run.

Ballot alone does not prohibit up-edges. For the unit rational word
(1,2,4), m=23/101, the edge from phase 1 to phase 2 has rise 4/101
and mass 3/4. It is a valid local non-integrality certificate, but does
not extend to GF words. The distinction between ballot and GF is essential.

The full declared first-test domain was enumerated, one representative
per primitive rotation:

    K<=12,
    ceil(K log2(3)) <= A <= ceil(K log2(3))+3.

There are 156331 primitive necklaces: 17612 ballot and 138719 with an
interior rung. Of the ballot words, 13493 have an up-edge and 13489
have an up-edge with N<=6. In particular even the finite non-GF sample
does not justify replacing the local mass test by a universal assertion.
No finite count is used as an infinite exclusion. L2967's inverse-order
conclusion was also checked on every word in this domain whose totals
satisfy GF, and on all 46665 phase pairs of each large word.

An up-edge search at gap-free totals cannot supply an exclusion.
The complementary block proves their absence. The real tree order is
usable structure for selected minors, but by itself has no unit-forcing
contradiction.

### 2.2 Rung residues and their coupling: identities proved, exclusion open

At an interior ordinary rung,

    kappa_t == cS_t * 2^(-B_t-1) (mod D_t),
    1 <= kappa_t < cS_t/2^(B_t+1).                       (2.1)

These are prime-to-six moduli. For c=1 the finite test computes every
charge in this interval and the corresponding positive odd candidate

    m_t=(S_t-2^(B_t+1)kappa_t)/D_t.

It then intersects the candidate minima across rungs. None of the 138719
interior words admits even a first-rung charge. Thus the finite test
did not provide two passing rungs to refute their joint compatibility.
It also did not supply a uniform theorem; this small prefix range is
already inside the bounded coefficient-stopping territory of L22.

The exact common-minimum coupling for t<u is

    D_u(cS_t-2^(B_t+1)kappa_t)
      =D_t(cS_u-2^(B_u+1)kappa_u).                       (2.2)

For E=B_t*u-B_u*t and g=gcd(D_t,D_u), if E!=0 then

    g | gcd(2^abs(E)-1, 3^abs(E)-1).                    (2.3)

Indeed raising the two congruences 2^B=3^t modulo g to the crossed
powers eliminates respectively three and two. If E=0, write
`(B_t,t)=a(p,q)`, `(B_u,u)=b(p,q)` with gcd(p,q)=1; the elementary
Euclidean identity gives

    g=2^(p*gcd(a,b))-3^(q*gcd(a,b)).

This is an exact gcd rule, not a lower bound forcing charge vanishing.
For the c=181 control, the first two rungs are (t,B)=(22,39),(23,42)
with charges 3,9, and their determinant is -27 and gcd is 1. All pairs in both retained interior controls satisfy the displayed identities. They preserve c;
they are not unit counterexamples.

**Failure point.** No estimate was obtained that makes (2.2) incompatible
with all the small unit charge intervals on the same closed source.
Including the final rung, where kappa_K=0, merely reconstructs m=S/D.
Dropping the closing source instead asks for a first-contraction
least-residue exclusion. L896 identifies the corresponding strict gap
with the open coefficient stopping assertion. The rung-residue method
therefore remains an unrefuted closed-source attempt, not a new proved
supplier and not a license to import coefficient stopping.

Post-mortem: the next useful calculation is on the *joint* small-charge
lattice (2.2) with the actual suffix rows and m, not on more independent
first-rung cases. The finite test supplied no unit candidate and hence
no evidence that the joint step is easier. This limitation is explicit.

## 3. Height-ray arithmetic: correction, exact tests, and its obstruction

Assume gcd(A,K)=1 and D>1. Choose integers u,v with Ku+Av=1 and set

    gamma=2^u*3^v (mod D),
    h_t=K B_t-A t.

Both two and three are units modulo D. Then

    gamma^K=2,   gamma^A=3,
    S == 3^(K-1) F(gamma) (mod D),
    F(gamma)=sum_(0<=t<K)gamma^h_t.                     (3.1)

The exact prefactor is 3^(K-1). The h_t occupy every residue modulo K
once, whether or not the word is balanced. On a ballot minimum
rotation h_t<0 for 0<t<K.

### 3.1 The short-order first test fails at its hypothesis

If n=ord_D(gamma), then gamma^K=2 implies D divides 2^n-1. Thus

    n >= ceil(log2(D+1)).                               (3.2)

The tests give:

| (A,K) | D | order or certified lower bound |
| --- | --- | --- |
| (8,5) | 13 | 12 |
| (65,41) | 420491770248316829 | 3433941554912820 |
| (485,306) | the retained 476-bit D | at least 476 > 306 |

For (65,41), D=19*29*17021*44835377399; the exact order and all
prime-factor minimality tests were checked. For the 476-bit D, its full
factorization and exact order were not needed: (3.2) decisively rules out
an order-at-most-K branch. The code also checks every exponent
1 through K directly. This is a proved bound, not an assumed order.

### 3.2 Sparse modular support does not ensure nonvanishing

Here is a control aimed at the proposed support argument, not at full
ordinary closure. Start with the minimum rotation of the first 306-state
word. Lower precisely B_19 and B_192 by one, changing the neighboring
exponents accordingly. All exponents remain positive, A=485, K=306,
and the word remains ballot. Coprime totals ensure primitivity.

For p=929 dividing D the resulting word satisfies

    gamma=737 (mod 929), ord_929(gamma)=928,
    F(gamma)=0 (mod 929), gcd(D,S)=929.

Its heights still occupy all 306 residues modulo K, but only 287 residues
modulo 928. Its minimum remains greater than 1438, and its reduced
denominator is D/929, not one. The complete word and exact root are in
`assets/controls.json` and the freshly reconstructed `height_residues.json`, key `modular_cancellation`. A finite dynamic
program on the 929 residues constructs the two edits; their correctness
is replayed by complete rational closure, not by trusting the search.

Thus a positive sparse sum with these ordered ballot heights can vanish
at a chosen conductor prime. This refutes a chosen-prime sparsity rule;
it does not refute the possibility of selecting a different prime or
using the full modulus. At full D, this particular sum is nonzero.

Native multiplier five also matters: the ordinary word (1,3,3), with
labels (17,43,27), has D=3, gamma=2, heights (0,-4,-2), and a zero height
sum modulo its entire D. A proof based only on positive ballot heights
and a complete residue system would include this existing unit cycle.

### 3.3 Balanced baseline and the charged defect equation

Write h=-r-Kn_r, with 0<=r<K and n_r>=0. Since gamma^K=2,

    F(gamma)=sum_r gamma^(-r) 2^(-n_r).

The balanced baseline is a unit:

    F_0=sum_(r=0)^(K-1) gamma^(-r)
       = gamma/[2(gamma-1)] (mod D).

Here gamma-1 is a unit: a common prime divisor of gamma-1 and D would
give 2=gamma^K=1 modulo that prime. Define C=2(gamma-1)/gamma and

    W=C sum_r gamma^(-r)(1-2^(-n_r)).

Then `C F=1-W` modulo D. For the three 306-state words, the maximum
depths are 31,31,14, the total depths are 5309,5307,1547, and the
numbers of zero-depth positions are 3,3,15. Clearing the displayed
dyadic coefficient denominators costs 2^H, with H the maximum depth;
lifting through gamma also needs a charged real interpretation.

**Failure point.** Full integrality is exactly W=1 modulo D. It is not
proved impossible by positivity of the depth profile. The balanced
unit is useful but cannot be propagated through arbitrary defects.
The earlier balanced/shell constructions and L2637's height descent
already retain this loss of integrality; this formula is not a new
resolution of it. Moreover no positive real gamma can simultaneously
satisfy gamma^K=2 and gamma^A=3 when D!=0. Treating the modular generator
as a small real number would omit the closing defect.

Post-mortem: retain the exact modular formula, but repair its absent real
height by an actual number-field lift. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/phase_lift|phase-algebra lift]]
supplies that real interpretation with its dyadic costs retained.
