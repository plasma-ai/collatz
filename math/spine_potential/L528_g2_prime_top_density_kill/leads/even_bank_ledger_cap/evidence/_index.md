---
name: spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence
desc: |
  Machine evidence for the even-bank ledger cap (word-decided form):
  the exact anchor factorisation, the cap in its exact rational
  form, the fence-witness stream's whole-series bound below 31,
  L379's filed two-sided f-bracket against the reset-toll floor
  term, clause (f)'s cone with the bank retained, both corner words
  (stage-doubled and adaptive-greedy), the word-decided dichotomy's
  finite skeleton with the anchor/odd-point run comparison, and the
  constant-1 tightness family. Exact int/Fraction; 8 legs, 8 firing
  mutations, exit 0 = green.
tags: []
sources: []
created: 2026-07-29T21:08:55Z
updated: 2026-07-29T21:13:52Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/main.py|main.py]]: The eight legs, exact int/Fraction, standard library only.

[[spine_potential/L528_g2_prime_top_density_kill/leads/even_bank_ledger_cap/evidence/run.log|run.log]]: ...

***

## How to run

```sh
python3 main.py
```

Exit 0 with `OVERALL PASS` on the last line is green. No arguments, no output
files, no dependencies outside the standard library. Every decision is `int` or
`Fraction`; `log_2 3` enters only through integer certificates
(`3^12 > 2^19`, `3^17 < 2^27`, and one `2^20`-denominator binary-search window
for the stage-doubled word), all asserted at run time.

## The legs

- **(A) anchor factorisation.** `(x_{r_j}+1)·2^{D_j+E_j} = (x_{r_0}+1)·3^{D_j}·P_j`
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
- **(F) the residual corner is ledger-satisfiable (stage-doubled word).** NT,
  H2 at `V = 1` at every hop, and `Σ_j 2^{−R_j} = ∞` via `R_j = Θ(log_2 j)`
  with the exponent `c ≤ 0.5098 < 1` printed. The stage table prints `A_n`,
  `B_n` and the block count so the density is auditable.
- **(G) the word-decided dichotomy's finite skeleton.** Per block
  `1/(3(x'+1)) < u < 2/(x'+1)` (the bracket pushed through `2x+1 < 3(x+1)` and
  `x+1 ≤ 2x`); the `P`-sandwich `SC/P_N ≤ (x_{r_0}+1)·Σ1/(x_{r_j}+1) ≤ SC`;
  the product expansion `P_N ≥ 1 + Σu`; the anchor/odd-point run comparison
  `Σ_anc ≤ Σ_odd ≤ 3Σ_anc`; and the constant-1 tightness family — the ratio
  equals `1 − 2^{−(2k−1)}` exactly on `(4^k−1)/3`, `k = 7..12`.
- **(H) the adaptive-greedy corner word.** `d_j = 2` iff
  `3^{2D} < 2^{2(D+E)}(j+2)` (i.e. `R_j < (1/2)log_2(j+2)`): the band
  `|R_j − τ_j| ≤ 1` at every one of 20,000 blocks, hence NT, and
  `2^{−R_j} ≥ (1/2)(j+2)^{−1/2}` at every j — divergence by the p-series at
  exponent `1/2`; H2 at `V = 1` and true clearance `Q ≤ 4` at every hop over
  this alphabet.

## Mutations that must fire

Each leg carries a mutation the driver requires to fail:

- dropping the `(1+u)` factor from (A)'s right side breaks the factorisation;
- replacing `2^{D+E}/3^D` by `3^D/2^{D+E}` in (B) inverts the cap and it fails;
- replacing `2 log_2 3 − 3` by `log_2 3 − 2` in (C) makes the coefficient
  negative and the series diverge;
- widening (D)'s filed lower half from `1/(2x'+1)` to `1/(2x'−1)` breaks it at
  `g = 1`, the equality case;
- dropping the cone from (E) breaks the cubed inequality;
- in (F), substituting the fence-witness density (`(1,1)` blocks only at
  `j = 2^t`) for the tuned density makes the slope excess linear and the series
  converge — the word leaves the corner, which is exactly (c)'s statement;
- tightening (G)'s upper comparison to `1/(x'+1)` breaks on the extremal
  `A = 9, g = 3` block of seed 3;
- raising (H)'s greedy target to `θ = 3/2` (super-logarithmic) kills the
  divergence minorant — the corner needs sub-logarithmic runaway, which is
  exactly the page's necessary form.
