---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/rozier_terracol_import
desc: |
  Rozier–Terracol's paradoxical windows (arXiv:2502.00948) are
  subcritical windows carry-financed; the bracket verified and
  independently re-enumerated (593 window pairs; 559/593 shallow at
  BOTH endpoints). The asymptotic Div-only exclusion instantiation is
  dead — no L326 consumption, and its o(1) slope needs unproved
  q = o(n). Surviving object: the exact finite tail-minimum bound,
  the sharpest quantitative form of the reset-chain funding-cap question.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T22:15:27Z
updated: 2026-10-07T21:14:04Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/rozier_terracol_import

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/rozier_terracol_import/evidence/_index|evidence/]]: Exact re-derivation of the bracket at tail minima, independent
enumeration reproducing all 593 paradoxical window pairs and the
source's seven (j, q) counts, full v2(x+1) endpoint distributions,
and the bracket-constant control (1/(3h) ↦ 1/(4h) fails on all 593).

***

**Status: open.**

**The import.**
[[../library/rozier_terracol_2026_paradoxical_behavior/_index|Rozier–Terracol]]
(Discrete Mathematics 2026, arXiv:2502.00948v5) study windows of the
shortcut orbit that end at or above their start despite a subcritical
odd-step proportion — "paradoxical" windows (their Definition 1.1:
`3^q/2^j < 1` and `T^j(n) ≥ n`), exactly the carry-financed species: the
excess is paid by the +1 carry term `E`, undefined on the ghost, reversed
on the twin. Their Theorem 4.2 brackets `E/n` between `1 − 3^q/2^j` and
`((3 + 1/h)^q − 3^q)/2^j`, `h` the harmonic mean of the window's odd
terms. At a hypothetical divergent tail minimum `n` with window data
`(j, q)` (steps, odd steps), `h ≥ n`, and the bracket specializes to the
exact bound

```
max(0, j·log 2 − q·log 3)  ≤  q·log(1 + 1/(3n))  ≤  q/(3n)
```

which holds with no asymptotic input. The definition-level enumeration from the
paper's own window notion reproduces exactly 593 window pairs over starts
`3 ≤ n ≤ 4614` (550 distinct starts) and the paper's seven `(j, q)`
counts (its Theorem 1.3 and Table 1) — the import is faithful, not
paraphrase.

**Endpoint depth structure (new data).** 559/593 window starts and
559/593 window ends have `v2(x+1) ≤ 3`: the paradoxical species is
overwhelmingly shallow-pd at BOTH endpoints. The full distributions are
in the evidence. This puts the carry-financed exceptional windows in the
shallow band the L528 horn targets — window financing and bounded-depth
returns are one terrain here, not two.

**The obstruction (what died).** The advertised upgrade — bracket
restarted at tail minima plus an
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]]-cap strengthening,
yielding a divergence-only exclusion law with tail-window slopes `o(1)`
nats subcritical — fails twice, exactly:

- the derivation never consumes L326: deleting the cap breaks nothing,
  and L326(ii)'s bound is not uniformly sharper than `q/n` (exact
  witness `q = 1, n = 41`: `1581/1000 > 1/41`);
- the `o(1)` slope conclusion requires `q = o(n)` along divergent tail
  minima, which nothing supplies.

The honest object is the boxed finite bound in the evidence
`DERIVATION.md` — per-window, exact, constants displayed.

**What would sharpen it.** Any mechanism forcing `q = o(n)` along the
tail minima of a divergent orbit, or a per-window exact cap replacing
the slope law. Either would make this the funding-cap half of
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/reset_chain_transience/_index|reset_chain_transience]]'s
missing object; the residual corpus-original question (value-record ↔
depth-record coupling) stands unquantified.
