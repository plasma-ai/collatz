---
name: theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/evidence
desc: |
  Verification suite for L13703 checking the harmonic product bound,
  monotonicity of U(K)/K, exact omega(C) = 2 cutoff K <= 132, exhaustive
  omega(C) = 3 prime and radical ceilings, L13653 exact Lambda = H^(-3)
  equalities (positive and swapped negative frames), Schoenfeld theta(p)
  bound, and 3x - 1 cycle controls.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/evidence

[[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|..]]

[[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/evidence/main.py|main.py]]: Executable verification suite for `L13703`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Part (a) harmonic bound & $\omega(C) = 2$ kill:** Verifies $y_{(j)} \ge 2 j + 3$, $\prod_{j=1}^K (1 + 1/(3(2 j + 3))) < ((2 K + 3)/3)^{1/6}$, strict decrease of $U(K)/K$ for $K \ge 100$, and the exact $\omega(C) = 2$ cutoff ($K = 132$ fails, $K \ge 134$ passes against $7^{K/2}$).
2. **Part (a) $\omega(C) = 3$ ceilings:** Verifies $U(12276)/12276 = 0.41694201...$, reciprocal-log floor $1.19920753...$, $p \in \{5, 7, 11\}$, $q \le 31$, $r \le 6{,}145{,}850$ (asymptotic $27{,}243$), and exhaustive maximum $R_C = 215{,}104{,}750 < 2.16 \times 10^8$.
3. **Part (b) `L13653` exact frames & Schoenfeld bound:** Verifies $\log_2\log_2 B_{2,3,1,0} = 514.457... > \log_2\log_2 144$, exact $\Lambda(\mathbf{x}) = H_{\mathbb{Q}}(\mathbf{x})^{-3}$ on positive Syracuse steps and swapped-frame negative ($3x - 1$) steps (plus failure of the unswapped frame on $3x - 1$), $1 + \ln(6 R_C) < 22$, $(6/\ln 5)\cdot 22 < 83$, and Schoenfeld's $\theta(p) < 1.000081 p$.
4. **Part (c) peak-drop exponent & `3x - 1` cycle controls:** Verifies $(1 - \delta)(1 + \varepsilon_\delta) < 1 - \delta/2$ across $\delta \in (0, 1)$ and checks `L77` product/support closure on the negative $T$-cycles $\{5, 7\}$ and $\{17, 25, 37, 55, 41, 61, 91\}$.

**What the run cannot show.** Parts (b) and (c) depend on the provisional statements-only imports `L13653` and `L13637`, whose proofs remain unreleased and are assumed as premises.
