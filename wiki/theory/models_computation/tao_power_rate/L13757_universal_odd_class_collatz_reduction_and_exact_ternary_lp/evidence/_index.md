---
name: theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/evidence
desc: |
  Zero-assert exact-integer and flint.arb verification suite for L13757
  live-constructing and verifying all 28 one-step LP certificates (through
  3^13 and 5^9, all ternary carries) and all 18 coherent multi-step block
  certificates (through 3^11 b=2 and 5^5 b=4) in unrounded Python integers,
  plus level-2 exact roots, quinary ceiling beta, retarded ceilings, class
  transport, and 2^24 witness replays.
tags: []
sources: []
created: 2026-12-10T01:22:00Z
updated: 2026-12-10T01:22:00Z
---

# theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/evidence

[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|..]]

[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/evidence/main.py|main.py]]: Zero-assert exact-integer and `flint.arb` verification driver for L13757 Clauses (a)–(c).

***

The verification driver [main.py](main.py) uses 60-digit `flint.arb` ball
arithmetic and unrounded arbitrary-precision Python integer / `Fraction`
arithmetic (zero bare `assert`s, zero uncertified floats, zero large binary
assets) to check:

1. **Analytic constants (Clauses (a)–(c)):** certified `flint.arb` enclosures
   for $\kappa = (2 - \log_2 3)^{-1} = 2.40942083...$, the exact level-2 roots
   $\alpha_3(2, 1) = 0.436588393391...$ and $\alpha_5(2, 1) = 0.257795312401...$,
   the quinary Haar ceiling $\beta = 0.650918639897975... \in (6509/10000, 651/1000)$,
   and both retarded backward-tree sums ($< 3$ at $p = 3, \theta = 3/4$; $< 5$
   at $p = 5, \theta = 1/2$).
2. **Exact-integer LP certificates (Clause (b2)):** live construction of every
   positive integer witness vector followed by independent unrounded
   pure-Python arbitrary-precision integer row verification (with exact
   integer $n$-th root weight brackets at denominator $D = 2^{24}$ for 1-step
   and $D^b$ for coherent $b$-step blocks) across **all** physical carries
   ($d \in \{1, -1, 5\}$ for $p = 3$, $d = 1$ for $p = 5$).
   - **Full mode:** all **28** one-step brackets (ternary $k \in \{2, 4, 8, 11, 12, 13\}$
     reaching $(863/1000, 864/1000)$; quinary $k = 2..9$ reaching
     $(464/1000, 465/1000)$) and all **18** coherent multi-step block brackets
     (including $(3, 11, b = 2) \to (845/1000, 846/1000) > \alpha_3(11, 1)$ and
     $(5, 5, b = 4) \to (411/1000, 412/1000) > \alpha_5(6, 1)$).
   - **`--quick` mode:** verifies the frontier brackets $(3, 13, 1)$,
     $(3, 11, 1)$, $(3, 11, 2)$, $(5, 9, 1)$, $(5, 5, 4)$, plus $(3, 2, 1)$ and
     $(5, 2, 1)$ (14 certificates).
3. **Algebraic and trajectory checks:** sterile replacement
   $u \mapsto 4 u + d$, transitivity of $\langle F_1, F_2 \rangle$ on
   $\mathbb{Z}/3^b\mathbb{Z}$ ($b = 1..4$), exact `s14.3` slope check
   $(1.96 + 0.26)/1.26 = 37/21 > 7/4$, all 5 late $3x+1$ hits in
   $21 \bmod 864$ through $2^{24}$ (`150, 164, 164, 150, 150` odd steps), and
   the 3-step $3x - 1$ witnesses $163 \to 17$, $811 \to 5$, $21 \to 17$.

## What the run cannot show

The driver certifies all 46 finite-level exact rational LP brackets, level-2
roots, quinary ceiling $\beta$, retarded obstructions, and finite algebraic
and trajectory identities live; the conditional reductions using `L13707(a)`,
`s14.3` `(79)`–`(83)`, and the per-head bound of `L13707/_proof.md`, along with
the physical frontier and block-depth equivalence theorems, are proved on
[the proof page](../_proof.md).

## Commands and runtime

Run from the repository root (default full mode takes under 15 seconds;
`--quick` takes under 8 seconds):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/evidence/main.py --quick
```
