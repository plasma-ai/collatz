---
name: theory/models_computation/pair_trace/L6002_maximal_first_dip_carry/_proof
desc: "Proof of L6002: An attained first-dip carry maximum bounds every ordinary start that survives its first coefficient dip."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L6002_maximal_first_dip_carry/_proof

***

For a=0 the word is the one-step even word, with t_0=1 and B=0.
Otherwise let j_1<...<j_a be the zero-based odd input positions. The
last step is even, so 2^(t-1)<3^a<2^t and t=t_a. The first odd position
is zero; a leading even step would already dip. Immediately before the
k-th odd input for k>=2, the coefficient is 3^(k-1)/2^j_k>1. Hence

```text
j_k<=J_k=floor(log_2(3^(k-1))),
B=sum_(k=1)^a 2^j_k*3^(a-k) <= beta_a.
```

The J_k strictly increase. Put the odd inputs exactly there and fill
the other positions with zeros through length t_a. After k odd inputs,
every proper prefix before the next has length at most
floor(log_2(3^k)), so its coefficient exceeds one. The last step gives
the first dip and the carry equals beta_a. A finite parity word has
a positive integer realizer: lifting r modulo 2^j to r or r+2^j
changes its affine endpoint by the odd number 3^A, giving exactly one
lift of each next parity. This also proves uniqueness of its residue. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

For an actual start m and endpoint y at the dip, put d=2^t-3^a>0.
The affine identity and integrality give

```text
B-d*m=2^t*(y-m).
```

If y>=m then d*m<=B<=beta_a, proving m<=V_a. Conversely, no actual
descent can precede a coefficient dip because the affine intercept
is nonnegative. These two facts give the asserted conditional survival
equivalence at every t<=H.

## Limits of the maximum

The bound is attained over words with different residues. It is not a
maximum over continuations of one fixed m. At a=4, the words 1110100
and 1101100 have (B,r)=(73,7) and (85,59), respectively, at D=128,
P=81. The latter maximizes B but has the larger margin r(D-P)-B:
2688 instead of 256. Carry increase does not order dangerous residues.

Also beta_a/3^a>a/6 and 2^t_a-3^a<3^a, so V_a>=floor(a/6).
A fixed finite seed census cannot decide all levels using this envelope.

For multiplier five the same extremal construction at a=3 has
(t,P,beta,V)=(7,125,61,20), while the actual word 1110000 has
(B,r)=(39,13) and returns 13 to itself. The candidate interval correctly
retains the obstructing integer. For 3x-1 the cycle 5,7,10 never has a
coefficient dip; a first-dip estimate does not exclude it. Thus the
theorem supplies neither convergence nor the missing ordinary-residue
exclusion on coefficient-expanding words.
