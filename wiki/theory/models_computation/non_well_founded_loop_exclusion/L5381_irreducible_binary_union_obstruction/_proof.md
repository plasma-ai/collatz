---
name: theory/models_computation/non_well_founded_loop_exclusion/L5381_irreducible_binary_union_obstruction/_proof
desc: "Perron pairing, mixed-cylinder rigidity, a finite reset, and prescribed finite integer segments eliminate both strict rows."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5381_irreducible_binary_union_obstruction/_proof

Write S=F+T and V=A+B+C. The sum of the six carry defects is
D=VS-SV>=0. Positive Perron vectors l,v of the irreducible S give
lDv=0. Hence D=0, and each nonnegative carry defect is zero.
The three boundary comparisons and positive binary row sums imply
that A,B,C each have positive row sums, so V is nonzero.

The result of
[[theory/models_computation/non_well_founded_loop_exclusion/L5379_exact_carry_measure_rigidity/_index|L5379 gives a common normalized weight for every binary word]].
With alpha=rho(S)/2 and Dv=diag(v), set

    N_b=Dv^(-1) M_b Dv/alpha, M_0=F, M_1=T.

There is a positive probability row pi with
(N_0+N_1)1/2=1 and pi N_w 1=1 for every word. Thus
||N_w||_infinity<=1/min_i pi_i. By
[[theory/models_computation/non_well_founded_loop_exclusion/L5380_bounded_martingale_reset/_index|L5380 there is a product Z=N_z and delta>0 with Z N_w 1>=delta 1]]
for all w.

## 1. Canonical normalization and growth bounds

Let X(1)=a, X(2n+b)=M_b X(n), and H(n)=rX(n). The six
carry inequalities and three leading-unit inequalities give

    X(3n+d)<=N'_d X(n), n>=1,
    N'_0=A, N'_1=B, N'_2=C.

This is the finite
[[research/models_computation/non_well_founded_loop_exclusion/_index|canonical mixed-base normalization]]:
move ternary digits to the leading unit by the six carries and
eliminate them there using the three boundaries. Consequently

    H(2n)-H(n)=eX(n)>=0,
    H(2n+1)-H(3n+2)>=oX(n)>=0, n>=1.       (1)

Let ell(n) be the number of binary digits after the leading one.
Since Dv^(-1)a is bounded above and below by positive multiples of 1,
the product and reset bounds imply constants K,c>0 such that

    H(n)<=K alpha^ell(n),
    X_i(n)>=c alpha^ell(n) for all i whenever bin(n) ends in z.  (2)

The reversal between written digits and matrix products only changes
which finite suffix is called z. The fixed suffix contributes a
fixed factor alpha^|z|, absorbed in c. States for all positive
integers remain positive, so H(1)>0.

## 2. Integer segments force alpha=1

Even descent gives H(2^k)>=H(1)>0, whereas (2) bounds it by
K alpha^k. Hence alpha>=1.

Let h=|z| and let q be the value of z. Choose a fixed m>=2 with
m-1=q modulo 2^h. For arbitrarily large k divisible by the order of
3 modulo 2^h (with no restriction if h=0), the integers

    n_j=3^j 2^(k-j)m-1, 0<=j<=k,

form k actual odd shortcut steps. Every input exceeds one. The final
integer n_k=3^k m-1 ends in z. The first and last binary lengths are
k+O(1) and k log2(3)+O(1), respectively. Weak descent and (2) give

    c' alpha^(k log2(3)+O(1)) <= K alpha^(k+O(1)).

This is impossible for alpha>1. Thus alpha=1, H is globally bounded,
and all coordinates of a state ending in z are uniformly positive.

## 3. Repeated finite parity prescriptions eliminate strictness

If e or o is nonzero, (1) gives a fixed drop at least epsilon>0
for that parity whenever its prefix state ends in z. This is a
condition on h+1 low bits of the current integer: the bits of z
followed by the required parity bit.

For the shortcut map, the first L parities are in bijection with
residue classes modulo 2^L. Indeed, at each step division by two
reveals the next high bit with an odd coefficient; induction gives
exactly one extension of a residue for either next parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Take the
length-(h+1) parity word corresponding to the required low bits and
repeat it N times. A positive integer in the resulting residue class
realizes this finite prescription. Adding a sufficiently large
multiple of its modulus makes every prescribed intermediate integer
greater than 2^(h+2). Each prefix therefore has at least h digits
after its leading unit. At each block start the low bits again give the
required suffix and parity, so H loses at least N epsilon.

All remaining steps are weak decreases. Since H is nonnegative and
globally bounded, arbitrary N is impossible. Both e and o vanish.

The same growth/reset argument applies to any positive canonical
state system and nonnegative output having (1) and (2), even when
its normalized binary aggregate is reducible. That form is used in
the completely reducible extension.

## Controls and integrality

The final contradiction uses finite trajectories of positive integers
with the specific 3n+1 odd rule, not an arbitrary infinite binary
itinerary. The measure and reset lemmas alone exclude no cycles.
The known 3n-1 and 5n+1 control cycles cannot admit any strict
context-compatible certificate: telescoping their exact rewrite
loops already rejects such a certificate. No sign-blind conclusion
about either control map is drawn from the growth argument here.
