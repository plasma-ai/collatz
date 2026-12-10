---
name: theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/evidence
desc: |
  Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite for
  L13748 covering the dim-0.5768506779... entropy enclosure, brute-force
  cone_cost validation, exact expanding-window certificates including 1,880
  bits (m=16) and 5,522 bits (m=32) plus perturbed controls, exact two-coin
  and rank-(12 + 2^1893) plateau checks, and 8-hop extremal irregular H1
  raw-row certification.
tags: []
sources: []
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/evidence

[[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|..]]

[[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/evidence/main.py|main.py]]: Exact int, Fraction, and flint.arb verification driver for L13748.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/evidence/main.py
```

Exit status 0 means every check passed. Default (full) mode finishes in under
ten seconds; `--quick` mode finishes in under two seconds. Every numerical
check uses exact Python `int`/`Fraction` arithmetic or 256-bit `flint.arb` ball
arithmetic (zero bare `assert`s, zero uncertified float comparisons).

**What is checked.**

1. **Clause `(a)` — Reciprocal exponents and Hausdorff dimension enclosure.**
   Verifies $5^{40} < 2^{55} 3^{24}$, $3^{24} < 2^{39}$, $79/50 < \alpha < 8/5$,
   and certifies in both exact rational `2 atanh(t)` enclosures and 256-bit
   `flint.arb` that
   $\frac{3}{5} H_2\!\left(\frac{5/(2\alpha) - 1}{3/2}\right) \in (0.5768506779, 0.5768506780)$.
2. **Clause `(b)` — Exact `cone_cost`, expanding-window certificates, and sharpened `1,880` / `5,522`-bit floors.**
   Validates the lattice-fan `cone_cost(r, 2^k)` routine against exhaustive
   brute force for all odd residues across $1 \le k \le 9$; constructs the
   literal-word annihilator certificate rows $(A, B)$ and verifies positivity,
   exact congruence, a priori floors, exact common orders $E_*$, sharpened
   floors, and cone optima across:
   - `(64, 24, 2, 1, 010)` at $m = 8$ ($N = 4{,}400$, theorem $647$, opt $2{,}200$),
     $m = 16$ ($N = 11{,}872$, theorem $1{,}752$, $E_* = 11{,}264$, **sharpened $1{,}880$**, opt $5{,}935$),
     and (in full mode) $m = 32$ ($N = 36{,}032$, theorem $5{,}330$, $E_* = 33{,}216$, **sharpened $5{,}522$**, opt $18{,}015$);
   - nontrivial history `'101000100'` at $m = 16$ ($11{,}881$, $1{,}752$, opt $5{,}940$);
   - one-mode $j = 0$ ($m = 24, h = 1, j = 0, D = 16, G = 10, W = \emptyset$: $4{,}428$, $668$, opt $2{,}213$) and $h = 3, j = 1$ ($m = 20, D = 24, G = 10, W = \emptyset$: $15{,}360$, $1{,}123$, opt $7{,}677$);
   - popcount-perturbed negative controls at $m = 8, 16$ and (in full mode) $m = 32$ ($36{,}096$, $E_* = 22{,}721$, $-5{,}049$ bits, opt $18{,}047$ bits);
   - plus the analytical 256-bit `flint.arb` check of $B_*$, $F(1, 1)$, and
     $E_* = t + \nu + d_{2 m}$ for both $m = 16$ and $m = 32$ in both modes.
3. **Clause `(c)` — Exact two-coin formula and astronomical plateau control.**
   Constructs the exact rational shadow pullback after $12$ depth-$80$ runs,
   $11$ gaps of $47$, and a $160$-gap into the $(160, 94)$ tile ($g_0 = 47$,
   $g_1 = 94$, clearance $292$, $\lfloor \log_2 A \rfloor = 1887$), confirms
   exact agreement between the two-coin formula $(2^N + (A - B) u)/A$ and
   `cone_cost(r, 2^N)` at ranks $k = 44$ and $k = 268$, and verifies via
   compressed modular exponentiation that $\lfloor \log_2 S_{e_k + 1} \rfloor = 1887$
   at rank $k = 12 + 2^{1893}$.
4. **Clause `(d)` — Irregular geometrically growing `H1` raw-row certification.**
   Checks $2^{79} < 3^{50}$ and $3^5 < 2^8$, and replays an $8$-hop extremal
   alternating irregular construction with clustered ones verifying
   $8 d_i \le 5 d_{i + 1}$, $8 d_{i + 1} \le 13 d_i$,
   $3 G_i < 3 d_{i + 1} - 2 G_i < 5 d_i$, $0 \le C_i^+ \le c_i 3^{D_i}$, and
   exact valuation $v_2(3^{D_i} U + C_i^+) = c_i + d_i$ at every hop.

**What the run cannot show.** Evertse (1984), Theorem 2, display (14) is an
external published premise for Clause `(a)` alone (read status *claims checked;
proof not verified*); universal asymptotic and infinite-tape statements rest on
[the proof page](../_proof.md).
