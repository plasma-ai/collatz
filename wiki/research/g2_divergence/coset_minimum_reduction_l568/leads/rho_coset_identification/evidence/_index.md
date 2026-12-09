---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification/evidence
desc: |
  Runnable evidence for the delivered Upgrade (UW)/(UT): exact
  integer arithmetic, stdlib only, deterministic, exit 0 iff every
  asserted identity holds. Covers (L3)+(UW)+(UT) on every unimodular
  pair with A, K <= 26, the eight L568 rung pairs, the smoothness
  control, the S_a single-step boundary, the N5 crosscheck, and the
  <2>-index non-vacuity table over the nine rungs (an index at eight;
  rung (3,2) has D = 1).
tags: []
sources: []
created: 2026-07-29T20:40:00Z
updated: 2026-12-09T06:13:26Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification/evidence/main.py|main.py]]: ...

***

## What it checks

1. **(L3)+(UW)+(UT)** on every unimodular cell pair with `A ≤ 26`,
   `1 ≤ K ≤ 26` (820 pairs): exact mediant concatenation
   `w(m) = w(u)·w(v)`, descent exponents against direct factorization
   `W = 2^x 3^b`, and both transport congruences with their signs.
2. **The eight consecutive L568 rung pairs** as (UT) instances, oriented by
   slope, each asserted unimodular, with the `(b, x)` witnesses printed.
3. **The discriminating control**: `{2,3}`-smoothness of `W` over all
   ordered mechanical cell pairs with `A ≤ 12`, `K ≤ 12` — asserted 100 pct
   on the unimodular subset, rare in general (the background count is
   printed). Smoothness is what makes (UW) content, not bookkeeping.
4. **The S_a boundary**: `S_a` is not `{2,3}`-smooth for `a = 2, 3, 4` at
   any mechanical cell with `A, K ≤ 10` (asserted 0/100 each), with the
   standard-ladder residuals `S_2(s_2) = 17`, `S_2(s_3) = 499` asserted
   exactly — single-step transport is the whole theorem.
5. **The N5 crosscheck**: on the CF standard words the adjacent Wronskian
   is `(−1)^j 2^{p_j+p_{j−1}−2}` (pure 2-power, `b = 0`) at `j = 2..7`,
   while `W(w(19,12), w(8,5)) = +2^7 3^{11}` on the mechanical words, and
   `w(19,12)` is asserted a proper rotation of `s_4` — (UW) and N5 are
   different identities of one shape.
6. **Non-vacuity at the rungs**: `util/rung_index.py` lists the nine
   rungs, skips (3,2) as degenerate (`D = 1`) and re-derives
   `I = φ(D)/ord_D(2)` at the seven factorable rungs (fresh Brent–Pollard
   factorizations, each verified by remultiplication and deterministic
   Miller–Rabin, `ord` certified minimal); the (149,94) closure runs from
   frozen constants — factorization re-verified in stdlib, `2^ord ≡ 1` and
   `ord | φ` with `φ/ord = 1920` asserted, certifying `I ≥ 1920` (the
   exact equality, i.e. ord-minimality at the frozen value, is certified
   in the authoring iteration's record).

## Invocation

```sh
uv run --no-sync python wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/rho_coset_identification/evidence/main.py
```

Stdlib only, single-threaded, deterministic; measured runtime on the
repository host is under two seconds. Exit 0 iff every assertion holds.

## What this cannot establish

A passing run proves the transport identity and its boundaries; it proves
no lower bound on any windowed coset minimum, no door movement, no route
adoption, and no tier above author-recorded.
