---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/evidence
desc: |
  Machine evidence for the even-bank ledger cap (word-decided form):
  the exact anchor factorization, the rational cap, the fence-witness
  stream's whole-series bound below 31, L379's f-bracket against the
  reset-toll floor term, clause (f)'s cone with the bank retained,
  the stage-doubled convergence refutation, the adaptive-greedy band
  certificate, the word-decided dichotomy's finite skeleton, and the
  constant-1 tightness family. Exact int/Fraction; 8 legs, 8 firing
  mutations, exit 0 = green.
tags: []
sources: []
created: 2026-07-29T21:08:55Z
updated: 2026-10-02T20:10:12Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/even_bank_ledger_cap/evidence/verify/_index|verify/]]: Blind re-review of the even-bank ledger cap lead as it stood on
2026-10-02: the independent review record and its distinct grade.

***

## How to run

```sh
python3 main.py
```

Exit 0 with `OVERALL PASS` on the last line is green. No arguments, no output
files, no dependencies outside the standard library. Every decision is `int` or
`Fraction`; `log_2 3` enters only through integer certificates
(`3^12 > 2^19`, `3^17 < 2^27`, and two binary-search windows for the
stage-doubled word, of denominators `2^20` for the rule `r` and `2^21` for the
margin), all asserted at run time.

## The legs

- **(A) anchor factorization.** `(x_{r_j}+1)·2^{D_j+E_j} = (x_{r_0}+1)·3^{D_j}·P_j`
  on every anchor of the battery, in the multiplicative form so no logarithm
  enters.
- **(B) the cap.** `Σ u_j < (1/(x_{r_0}+1))·Σ 2^{D+E}/3^D` on every prefix, with
  the tightest observed ratio printed. The page claims the constant `2`; the leg
  reports how far the sharper constant `1` is from failing.
- **(C) the fence-witness stream, whole series.** `R_j` enclosed from the two
  certificates; the coefficient `2 log_2 3 − 3` bracketed away from zero; the
  head `Σ_{j≤12000} 2^{−R_j}` computed as one integer comparison at common
  denominator `3^{2J}`; the tail certified by the exact closed form
  `Σ_{j≥M} j x^j = x^M(M/(1−x)+x/(1−x)^2)` at `x = 8/9` under the per-j
  majorant premise `2·3^{κ_j} ≤ 3j·2^{κ_j}`; the whole series asserted `< 31`,
  and `31/ln 2 < 45` certified via `e < 27183/10000` and
  `27183^31 < 2^45·10^124`.
- **(D) L379's filed f-bracket, two-sided** (tier 1), re-verified, together
  with the comparison against the reset-toll floor term `(1/2)·2^g/A` —
  printing the count of blocks where the two coincide (exactly the `g = 1`
  blocks).
- **(E) clause (f) with the bank retained.** The exact `(x+1)` transfer, the cone
  `3a ≤ 2τ + Q_r`, and `A^3·3^{3O}·P^3 ≤ 2^{5τ+Q_r}·M^3` on (exit, later-time)
  pairs.
- **(F) the stage-doubled word is not a witness.** The repaired endpoint
  enclosure pairs lower with lower and upper with upper. Exact power
  comparisons reconstruct `A_n`, `B_n`, prove
  `rα−β > 346109/186833174528`, and certify the whole ordered-word series
  `<108`. Reinserting it as a divergent-series witness is the leg's required
  red mutation. The leg's substance — stage surplus, corrected enclosure, the
  `<108` bound — is checked unconditionally on every run; the mutation's
  verdict is decided by the computed margin (`rα−β ≤ 0` is what a divergence
  witness would need, and the exact margin is positive), not by a hard-coded
  failure.
- **(G) the word-decided dichotomy's finite skeleton.** Per block
  `1/(3(x'+1)) < u < 2/(x'+1)` (the bracket pushed through `2x+1 < 3(x+1)` and
  `x+1 ≤ 2x`); the `P`-sandwich `SC/P_N ≤ (x_{r_0}+1)·Σ1/(x_{r_j}+1) ≤ SC`;
  the product expansion `P_N ≥ 1 + Σu`; the anchor/odd-point run comparison
  `Σ_anc ≤ Σ_odd ≤ 3Σ_anc`; and the constant-1 tightness family — the ratio
  equals `1 − 2^{−(2k−1)}` exactly on `(4^k−1)/3`, `k = 7..12`.
- **(H) the adaptive-greedy corner word, all steps.** The exact certificates
  `(5/4)^3<2`, `(9/8)^6>2`, and `16<18`, together with the first-two-step
  base, discharge the two-case induction
  `|R_j−(1/2)log_2(j+2)|<1` for every `j`; the 20,000-block loop is only a
  replay, and it checks the strict band, matching the proved `< 1`. Hence NT and
  `2^{−R_j}>(1/2)(j+2)^{−1/2}` hold for all `j`. The strict suffix-score drop
  `5d_j+2−3d_{j+1}≥1` proves every anchor pd with `Q∈{1,4}`, so H2 holds at
  `V=1`.

## Mutations that must fire

Each leg carries a mutation the driver requires to fail:

- dropping the `(1+u)` factor from (A)'s right side breaks the factorization;
- replacing `2^{D+E}/3^D` by `3^D/2^{D+E}` in (B) inverts the cap and it fails;
- replacing `2 log_2 3 − 3` by `log_2 3 − 2` in (C) makes the coefficient
  certificate fail (the leg stops before any series is summed);
- widening (D)'s filed lower half from `1/(2x'+1)` to `1/(2x'−1)` breaks it at
  `g = 1`, the equality case;
- dropping the cone from (E) breaks the cubed inequality;
- in (F), reinserting the stage-doubled word as a divergent-series witness
  fails against its exact `<108` certificate;
- tightening (G)'s upper comparison to `1/(x'+1)` breaks on the extremal
  `A = 9, g = 3` block of seed 3;
- raising (H)'s greedy target to `θ = 3/2` (super-logarithmic) kills the
  divergence minorant — the repaired witness deliberately uses a
  below-critical logarithmic target, within the page's necessary form.
