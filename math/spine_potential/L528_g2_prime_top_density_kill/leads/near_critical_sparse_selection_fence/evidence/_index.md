---
name: spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence/evidence
desc: |
  Exact-integer evidence for Family N: the certified log_2 3 enclosure
  and the alpha/beta irrationality certificate, the two-sided band on
  the selected boundary (exact power comparisons where 3^D is workable,
  certified enclosure throughout), the brute-force ledger check of the
  materialized prefix, the density decay, and three input-driven
  mutations. Standard library only; no floating point in any decision.
tags: []
sources: []
created: 2026-07-30T04:10:00Z
updated: 2026-07-30T05:11:15Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence/evidence/band.py|band.py]]:
The band lemma's arithmetic and the proved greedy on the one-letter sub-family,
replayed for every block it builds. Self-contained; imports nothing local.

[[spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence/evidence/band_run.log|band_run.log]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence/evidence/main.py|main.py]]:
The two-letter family, its closed forms, and the finitely-verified band.

[[spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence/evidence/run.log|run.log]]: ...

***

## How to run

From the repository root:

```sh
LEAD=math/spine_potential/L528_g2_prime_top_density_kill/leads/near_critical_sparse_selection_fence
python3 $LEAD/evidence/main.py
python3 $LEAD/evidence/band.py
```

Neither driver takes arguments and neither writes anything. Each prints every
decision it makes and exits 0 only with `OVERALL PASS`. All arithmetic is exact
integers and
`Fraction`; the rational enclosure of `log_2 3` is used only where an integer
power comparison is out of size, and it is derived by outward-rounded interval
squaring and cross-checked against two independently power-certified brackets.

## Legs

1. **The `log_2 3` enclosure.** `3^665 > 2^1054` and `3^306 < 2^485` are
   verified directly, and the interval-extracted enclosure is checked to lie
   strictly inside both brackets. The `alpha/beta` irrationality certificate
   confirms no `(s,t)` in range solves `3^(2t+s) = 2^(3t+2s)`.
2. **The band, exactly.** `|rho_n − log_2(n+2)| < 1` is decided by integer power
   comparison — `3^{D_n} < 2^{p_n+1}(n+2)` and `2·3^{D_n} > 2^{p_n}(n+2)` — on
   every block where `3^{D_n}` is of workable size. The lower side is asserted
   from `n = 1`; at `n = 0` the exact tie `rho_0 = 0`, `tau_0 = 1` is asserted
   non-strictly.
3. **The band, throughout.** The same two-sided check via the certified
   enclosure, on every block, together with `Delta R_n >= 0` at every block (a
   property of the two-letter greedy, not of the band lemma, which does not need
   it), so the divergence minorant is the harmonic series.
4. **Structure, brute force.** Over the materialized prefix, the ledger's
   positions, suffix records, clearances, and pd flags are recomputed by one
   backward pass from the definitions, and every block is checked for: the deep
   anchor pd with clearance at most `5`; the deep closed form `5 − sigma_n`;
   every shallow closed form `(5 − sigma_n) + 2(e_j − e_n)`; **no** shallow
   anchor pd; cone tightness; and skipped mass of quadratic order in the block
   length (the measured ratio against `len^2` is printed and settles near
   `1/2`).
5. **Pointwise runaway.** `R_i >= rho_n` is verified at every anchor of every
   checked block by an exact cross-multiplied power comparison, so the runaway
   holds at every anchor and not only along the selected subsequence.
6. **Density decay.** The running selected density is printed as an exact
   `Fraction` at sampled blocks.
7. **Three mutations, each input-driven.** (a) Giving a deep anchor less depth
   than the cone allows readmits pd shallow anchors into the previous block —
   the leg that proves the sparsity is bought by cone-tightness, not assumed.
   (b) Halving the depth-one shallow counts breaks the band's upper side.
   (c) Flattening every deep anchor to depth two returns the pd density to one.
   Each mutation changes the word and recomputes the ledger; none is a
   flag-triggered assertion.

## The band lemma's legs (`band.py`)

8. **The induction's certificates**, decided exactly: `beta < 1/2` via
   `(4/3)^2 < 2`; `beta < 9/20` (so `beta + delta < 1/2` at `delta = 1/20`) via
   `4^20 < 2^9 * 3^20`; `a > 0`; `a*3 > 1 + beta`, which is what makes the
   deep jump exceed `beta` from `Delta_n >= 3` on; the REACHABILITY
   certificate `3^80 > 2^121` (`a*Delta >= 41/20` from `Delta >= 4`); the
   GROWTH certificate `3^220 > 2^341` (`Delta_(n+1) >= Delta_n + 1` from
   `Delta_n >= 7`); and the two breakage certificates `3^60 < 2^101` and
   `3^100 < 2^161` the mutation leg leans on.
9. **The proved greedy, replayed** on the one-letter sub-family for 120 blocks
   from `delta0 = 20` (the lemma's hypothesis is `Delta_0 >= 7`), asserting:
   every window reachable, `Delta_(n+1) >= Delta_n + 1` at every block, and
   both clauses of the lemma separately — during the CLIMB each block gains at
   least `delta`, and in STEADY STATE the error stays inside `beta + delta`.
   The band `|e_n| < 1` is asserted for every `n >= 1`, and `e_0 = -1`
   non-strictly. The exact power comparison is run wherever `3^D` is of
   workable size.
10. **The same structure legs** on the one-letter word: pd set exactly the deep
    anchors, the two clearance closed forms, the in-block floor
    `R_i >= min(rho_n, rho_{n+1})`, the harmonic divergence minorant, and the
    density decay.
11. **The hypothesis mutation, input-driven.** Rebuilding from `delta0 = 3`
    makes the block-0 climb window unreachable (the greedy reports it and
    stops); from `delta0 = 4` the forced `L_0 = 1` is cone-tightened to
    `Delta_1 = 3` and block 1 is unreachable. Both must fire — they are what
    makes the band lemma's `Delta_0 >= 7` hypothesis load-bearing rather than
    decorative.

## Scope

The word is a max-plus grammar object. The driver does not search for or assert
an infinite positive-orbit realisation, and the parent page prices what a
realisation would have to consume. The band is verified on the blocks the
driver builds; the infinite conclusions are carried by the parent page's band
lemma and closed forms, not extrapolated from the sample. Block sizes
grow geometrically, so the materialized prefix covers fewer blocks than the
symbolic run — both counts are printed.
