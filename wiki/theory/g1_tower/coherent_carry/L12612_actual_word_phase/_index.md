---
name: theory/g1_tower/coherent_carry/L12612_actual_word_phase
desc: A finite actual-orbit continuation potential has a quadratic source-height bound and exact odd, even, and maximizing-endpoint identities.
tags: []
sources: []
id: L12612
statement: |
  For a positive integer x under shortcut-3x+1, let d_n=v_2(x_n+1),
  D_x(n)=sum_{i<n}d_i, S_x(n)=sum_{i<n}(x_i mod 2), and
  W(x)=max_{n>=0}(D_x(n)-2n-S_x(n)^2). For every integer b>=1
  with x<2^b, this maximum is attained and
  0<=W(x)<=3/8 max(b-7/3,0)^2. Its earliest maximizing horizon ell
  is zero or ends just after an odd letter; in the latter case,
  if q is its odd count and a its last intervening even count,
  5q+3ell+12a+10<=6b. Every such nonzero horizon has ell<=2b-5.
  W(x)=max(0,W(Tx)-2) at even x. At odd x, choose the earliest
  maximizing continuation of Tx, with horizon n, odd count s and
  depth sum D. Put q=s+1 and
  sigma=d(x)+D-2(n+1)-(s+1)^2-W(x)<=0. Then
  W(Tx)-W(x)=2-d(x)+2q-1+sigma.
  On any one orbit, the absolute earliest maximizing endpoints P_n
  are nondecreasing. With A(n)=D_x(n)-2n and
  Q_n=S_x(P_n)-S_x(n),
  W(x_N)-W(x)+A(N)=A(P_N)-A(P_0)+Q_0^2-Q_N^2.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T19:37:44Z
---

# theory/g1_tower/coherent_carry/L12612_actual_word_phase

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12612_actual_word_phase/_proof|_proof]]: Finite quadratic lookahead, marginal-contact bounds, and full changing-endpoint accounting on an actual integer orbit.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
uses positivity, integer depth and the multiplier $3/2$. Finiteness of
the maximum does not assume convergence of the orbit. No independent
review is recorded.

For the last-even count $a$, count even letters between the last and
penultimate odd letters, or initial even letters when $q=1$.
All continuations are actual complete words. The local bit bound used
to evaluate $W(x_N)$ does not replace the original source budget.

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/depth_payment|depth-payment sketch]]
uses the exact even identity to remove the virtual addition defect.
The endpoint identity still has an unpaid odd contribution; it is not
a proof of the upper bound in
[[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|L12613]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/main.py
```

The finite checks reconstruct the identities, contact bounds and
countercells on declared sources. The proof supplies the general result.

## Roadmap

The stated construction and identities are complete. The source-paid
endpoint refresh estimate in L12613 remains open.
