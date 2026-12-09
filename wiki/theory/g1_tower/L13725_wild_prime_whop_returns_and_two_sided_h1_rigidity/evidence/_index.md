---
name: theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and exact integer verification for L13725
  checking affine-line realizers for W = 1, 2, 3, equal-bank return
  enumerations, c_0 < 2 - alpha threshold, live L1452 toll cancellation,
  and C_rig(2/5) = 49.8235426128....
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/evidence

[[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|..]]

[[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/evidence/main.py|main.py]]: Verification driver for L13725.

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact integer orbit checks to verify:

1. Clause (a): exact affine-line parameterization $m_i(t)$ across $t = 0..5$
   for representative $W = 1, 2, 3$ anchor words, confirming exact $T$-orbit
   preservation of all $(d_i, g_i)$.
2. Clause (b): certified 60-digit value of $2 - \alpha = 0.415037499278...$,
   exact $W = 1$ equal-bank return enumeration ($d_0 \le 40$, finding the
   exact 3 solutions $(1,1,1,1)$, $(2,3,1,1)$, $(3,4,1,3)$ including wild
   bank $m = 3$), and exact $3^{e_3}$ cancellation in the place-$3$ bridge
   vector $\mathbf{z}$.
3. Clause (c): certified 60-digit values of $f_0(2/5)$, $q_0(2/5)$,
   $B_0(2/5) = 46.6371189427... < A_0(2/5) = C_{\mathrm{rig}}(2/5) = 49.8235426128...$,
   and live multi-anchor `L1452` composed-identity and sharp stretch-toll
   verification on concrete Collatz orbits.

## What the run cannot show

The script verifies finite small-$W$ equal-bank enumerations, exact affine
parameterizations, live orbit toll identities, and all analytic constants in
60-digit interval arithmetic; the qualitative finiteness in Clauses (b) and
(c) rests on the published Subspace Theorem (Schlickewei 1977 /
Evertse–Schlickewei 2002) and Evertse (1984) Theorem 2 on
[the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/evidence/main.py
```
