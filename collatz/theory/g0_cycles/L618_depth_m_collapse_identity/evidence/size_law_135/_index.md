---
name: theory/g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135
desc: |
  The independent exact 135-pair re-derivation: factor-two rescaled
  bracket by integer cross-multiplication on every pair, zero
  sandwich/splitting/valuation exceptions, the (14,11) wall and T-form
  j = 11 slack fixtures, CF ladder certified through index 17.
tags: []
sources: []
created: 2026-07-30T07:40:10Z
updated: 2026-09-17T00:52:45Z
---

# theory/g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/_index|..]]

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135/pairs.tsv|pairs.tsv]]: ...

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135/probe.py|probe.py]]: ...

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135/result.json|result.json]]: ...

***

`probe.py` (fresh definition-level reimplementation; gmpy2-backed
bignum arithmetic — `gmpy2` is not in the repository's dependency groups,
so supply it on the command line, `uv run --no-sync --with gmpy2 python
collatz/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/size_law_135/probe.py`)
recomputes K_{r,j} from the L618(i) recurrence for
every pair 0 <= r < j, 2 <= j <= 16, and certifies: the exact
factor-two rescaled bracket 1/2 <= K q_{r+1}/(2^(p_j-p_{r+1}) q_j) <= 2
on 135/135 pairs by integer cross-multiplication; the c = 4 sandwich,
classical-continuant splitting identities, and the valuation law
v_2 = 0, v_3 = q_r [m even] with zero exceptions; the (14,11) wall
figures (excess 125,771 bits; unit-depth excess 46; gcd(K_{2,14},
D_14) = 1); and the T-form j = 11 slack ladder. The CF ladder is
certified in-run through index 17 (unimodularity and conductor sign
alternation, exact); the default `--sign-through 17` reproduces the
committed 18 conductor signs. The backend version is recorded in
`result.json` (committed receipts: gmpy2 2.3.1), and split/sandwich/
valuation exceptions gate the exit code (`status: exceptions`,
exit 1). The c = 4 sandwich is checked on all 135/135 pairs.
Receipts: `pairs.tsv` (one row per pair) and `result.json`, exactly the
committed files. Deterministic; floats never decide a verdict.
