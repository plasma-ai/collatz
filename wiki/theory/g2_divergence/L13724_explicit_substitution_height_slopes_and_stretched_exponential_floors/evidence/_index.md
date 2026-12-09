---
name: theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/evidence
desc: |
  Exact rational and 110-dps mpmath interval verification for L13724:
  two-state 1/(2 log_2 3) and telescoping controls, Rudin-Shapiro,
  Baum-Sweet, Paperfolding, Leech, Fibonacci, and Tribonacci slopes and
  finite-field rank certificates, knife-edge floor(exp(4 sqrt(j))) gates,
  and exact 2-adic lattice reduction through N = 2048 (default) and
  full 2^20 depth (--full-certificates) for j^3, floor(exp(sqrt(j))),
  and floor(exp(j^(1/3))).
tags: []
sources: []
created: 2026-12-08T14:55:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/evidence

[[theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/_index|..]]

[[theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/evidence/main.py|main.py]]: Verification driver for L13724 (default fast replay + `--full-certificates` complete replay).

***

The verification driver [main.py](main.py) uses exact `int`/`Fraction`
arithmetic and 110-dps `mpmath.iv` interval arithmetic to verify:

1. **Clause (a):** 110-dps enclosure of $1/(2\log_2 3) = 0.315464876785\dots > 3/10$,
   exact reference-tile telescoping identities $C_0 + A f(X)$ on
   Thue–Morse, Period-Doubling, and Mephisto Waltz tiles, and
   double-contact scalar rank checks (`scalar_check`).
2. **Clause (b):** 110-dps enclosures of `20019/90200 = 0.221940133037...`,
   `1/4 + 249920/(12000 * 15 * 1800) = 0.250771358024...`, Fibonacci
   `0.287156163619... > 7/25`, Tribonacci `0.172223903080... > 1/6`,
   RS/BS exact 2-channel identities, Paperfolding mod-$5$ rank sweep
   `pf(5, 4)` and Hadamard bound $(900\sqrt{3143})^{3143} < 3^{40000}$;
   plus complete finite-field polynomial-kernel verifiers `rs_check`,
   `paperfold_check`, and `leech_check` (invoked under
   `--full-certificates`).
3. **Clause (c):** Exact knife-edge $\lfloor e^{4\sqrt{j}}\rfloor$
   gates ($6\ln 2 \ln 44 < 16$, $s k > (1 - s)(k + 2\alpha/44)$, and
   $\alpha s + \delta/7 + (8/7)(1/16) < 1$).
4. **Clause (d):** Exact $2$-adic Lagrange–Gauss lattice reduction and
   exact $L_\infty$ shortest-vector enumeration over $\{v_1, v_2, v_1 \pm v_2\}$
   across **every** integer $1 \le N \le 2048$ (default; $1 \le N \le 512$
   in `--quick`) for all three sequences $j^3$, $\lfloor e^{\sqrt{j}}\rfloor$,
   and $\lfloor e^{j^{1/3}}\rfloor$ (including regression verification at
   $N = 3$ and $N = 28$ on $\lfloor e^{j^{1/3}}\rfloor$), plus the full
   zero-float 512-bit block $2^{20}$-depth lattice and sharpness-witness
   verifier `lattice_2e20` (invoked under `--full-certificates`).

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/evidence/main.py
```

Pass `--full-certificates` to additionally replay the complete
Rudin–Shapiro/Baum–Sweet, Paperfolding (all 7 primes), Leech (all 4
masks), and $2^{20}$-depth 512-bit block lattice certificates (~65s).
