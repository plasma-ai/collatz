---
name: theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/evidence
desc: |
  Pure-Python evidence for L13589: 100-digit Decimal certification of the
  r = 4 (original and sharpened rational witness) and r = 10 Perron roots
  and drop thresholds, exact integer verification of all 6 disjoint-CRT
  counterexamples (B <= 1433), and exact check of B >= 8192.
tags: []
sources: []
created: 2026-12-07T09:15:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/evidence

[[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_index|..]]

[[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/evidence/main.py

## Checks performed

1. **100-digit Decimal certification of Perron roots and drop
   thresholds:** Brackets the unique root $\lambda>1$ of `(R)` by
   high-precision bisection for:
   - $(r,\mu,b,v)=(4,1,1,1/4)$ (verifying $\lambda_4<12711/10000$,
     $U_4$, $1-2U_4$, and residence exponent at $3/100$);
   - $(r,\mu,b,v)=(4,1,9055/10000,2874/10000)$ (verifying $+20.8\%$
     gain, $1-2U_4>368/10000$, and residence exponent at $368/10000$);
   - $(r,\mu,b,v)=(10,6/5,2/3,1/3)$ (verifying exact algebraic
     equivalence to $(\lambda-1)^2=(4/9)(3\lambda)^{-9}$, $\lambda_{10}$,
     $U_{10}$, and $1-\frac{11}{5}U_{10}>6/10000$).
2. **Exact integer disjoint-CRT counterexamples for `L13495` section 8
   ($m=1,\dots,6$):** For each $B\in\{409,614,819,1023,1228,1433\}$,
   finds a certified disjoint-CRT family and verifies in exact integer
   arithmetic: $128\lfloor 5B/1024\rfloor=128m$, injectivity
   $2^{g-o}(3^o-2^o)<3^j$, the exact integer inequality for
   $J(u,v)>\frac{41}{50}k$ on every counted $m_z$, and
   $N_{\mathrm{pass}}^2 > 2^B$.
3. **Exact check of the universal expectation threshold $B\ge 8192$:**
   Verifies $41\cdot 128\lfloor 5B/1024\rfloor > 25 B$ for every integer
   $B\in[8192,8600]$ (and failure at $B=8191$).
4. **Orbit drop-telescope check:** Verifies $0\le e^\mu_t\le 1+\mu$ and
   the exact telescope identity across positive-integer orbits for
   $\mu\in\{1,6/5,3/2\}$.
