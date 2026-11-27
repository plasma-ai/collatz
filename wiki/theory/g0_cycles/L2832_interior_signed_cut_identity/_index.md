---
name: theory/g0_cycles/L2832_interior_signed_cut_identity
desc: "Complete signed cut-weight identity for interior periodic strip paths, retaining the endpoint term and cleared conductor."
tags: []
sources: []
id: L2832
statement: |
  Let t,a be positive integers and d positive odd. Let x_i be one
  positive ordinary 3x+d cycle presented by a positive word w
  of length 2t and total 2a, with
  D=2^a-3^t>0. Use the normalized source variables defined below.
  For every periodic integer path q_i in [0,H_i] whose letters
  alpha_i+q_{i+1}-q_i are positive, put
  lambda_i=(2^q_i-2^ell_i)/(2^r_i-2^ell_i) when H_i>0,
  lambda_i=0 when H_i=0, and lambda_t=1-lambda_0. Then
  dN(q)=D(P_0-lambda_0 U_0)
  +sum_{j=1}^t (lambda_j-lambda_{j-1}) C_j U_j.
  For K=lcm_{H_i>0}(2^H_i-1), with empty lcm equal to one,
  both K times the baseline and K times the cut sum are integers.
  Ordinary target integrality D|dN(q) is equivalent to divisibility
  of the resulting integer right side by KD. Replacing KD by D
  can accept nonintegral targets.
status: proved
tier: 0
depends_on: [L2123]
created: 2026-10-27T10:00:13Z
updated: 2026-10-27T10:21:25Z
---

# theory/g0_cycles/L2832_interior_signed_cut_identity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2832_interior_signed_cut_identity/_proof|_proof]]: Summation by parts on the actual antiperiodic source and the full cleared modulus.

***

## Conventions

Indices of $w,x$ are cyclic modulo $2t$. For $0\le i\le t$ set

$$
h_i=\sum_{j=0}^{t-1}w_{i+j}-a,\quad
\ell_i=\max(-h_i,0),\quad r_i=\max(h_i,0),\quad H_i=|h_i|,
$$

and $\alpha_i=w_i-\ell_{i+1}+\ell_i$ for $0\le i<t$. The two
normalized paths are $P_i=2^{\ell_i}x_i$ and
$Q_i=2^{r_i}x_{i+t}$, with $U_i=P_i-Q_i$.
Write $A_j=\sum_{i<j}\alpha_i$,
$c_i=3^{t-1-i}2^{A_i}$, $C_j=3^{t-j}2^{A_j}$ for $0\le j\le t$,
and $N(q)=\sum_{i<t}c_i2^{q_i}$.
The path is periodic, $q_t=q_0$, while the source has the exchanged
seam $P_t=Q_0$, $Q_t=P_0$.

The [proof](_proof.md) is a summation-by-parts identity on the same
ordinary source. It permits all legal interior heights. It proves no
positive count of integral target paths.

**Dependency role.**
[[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|L2123 supplies the ordinary positive target interpretation of the divisibility test]].
The signed cut identity and the clearing argument are derived here.

**Standing.** Complete author-recorded proof, tier 0. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/_index|finite evidence]]
checks five complete strips, including seven interior targets at forcing
47 and four false positives caused by dropping the factor $K$ at forcing
1753. From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/main.py
```

## Roadmap

The identity is complete. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|weighted-count sketch]]
retains the unproved implication from an ordinary literal-unit source
to a nonzero target count. When $\gcd(d,D)=1$, the displayed
divisibility indicator alone is independent of $d$.
