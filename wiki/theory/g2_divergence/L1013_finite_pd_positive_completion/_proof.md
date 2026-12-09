---
name: theory/g2_divergence/L1013_finite_pd_positive_completion/_proof
title: Proof of positive completions preserving finite pd labels
desc: |
  L1013: any finite parity word ending in zero, with finitely certified
  pd positions, has arbitrarily large positive integer completions
  preserving those positions. The all-zero boundary is included.
tags: []
sources: []
created: 2026-10-24T21:23:56Z
updated: 2026-12-09T08:21:53Z
---

# Proof of positive completions preserving finite pd labels

***

Use the conventions of [[theory/g2_divergence/L1013_finite_pd_positive_completion/_index|the statement]].

For a word v of length L and O_v ones, literal iteration gives

```text
2^L T^L(n)=3^O_v n+C(v),
C(v)=sum_(i odd in v) 2^i 3^(O_v-O_(i+1)).          (1)
```

Induction on the word shows that exactly one residue modulo 2^L
realizes it. That residue is `-C(v)3^(-O_v)` modulo 2^L: at the next
step the two possible residue lifts produce opposite endpoint parities. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
Apply this to `v=w0^c`. Replacing its zero residue by the modulus leaves
the prefix unchanged and ensures positivity. In all cases
`n<=(q+1)2^(M+c)`.

Since `C(w)<3^O 2^M`, equation (1) bounds the endpoint y at time M+c by
`y<=(q+2)3^O`. For any positive x,

```text
T(x)+1 <= (3/2)(x+1),
2^(3d(T^h x)-2h) <= (x+1)^3(27/32)^h.             (2)
```

For any selected t and any time M+c+h, the logarithm of (2) bounds
the score as seen from t by

```text
3 log_2(y+1)-2c-2(M-t)+h log_2(27/32) <= 0.
```

The first two terms have nonpositive sum by the choice of c. The
remaining terms cannot increase it. During the inserted zero spacer
the depth is zero, and during w the asserted inequalities hold by
hypothesis. The depth at t is unchanged because its next zero occurs
inside w. Every t in A is therefore pd for its entire actual future.
Taking q arbitrarily large makes n arbitrarily large.

The weak inequality in the size bound is necessary. For w=0, q=0,
c=3, the residue is zero and the positive replacement is
`n=16=2^(M+c)`. A strict upper bound would be false.

Equation (2) also gives a finite exact test for any actual pd label:
iterate until `(x+1)^3(27/32)^h<=2^(3d(x))`, testing earlier scores.
All later scores are then certified at once. This uses `27<32`, not
an assumption that the orbit reaches one. ∎
