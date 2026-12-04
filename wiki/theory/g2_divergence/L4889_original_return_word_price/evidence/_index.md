---
name: theory/g2_divergence/L4889_original_return_word_price/evidence
title: "Exact original preparation and return-word checks"
desc: "Complete finite histories, inverse record trees, fixed loop families, original subtraction and native controls."
tags: []
sources: []
created: 2026-10-28T08:38:29Z
updated: 2026-12-04T04:00:12Z
---

# Exact original preparation and return-word checks

[[theory/g2_divergence/L4889_original_return_word_price/_index|..]]

[[theory/g2_divergence/L4889_original_return_word_price/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L4889_original_return_word_price/evidence/main.py`
from the repository root. Expected runtime is under a minute. Python
integer and Fraction arithmetic is exact; there is no numerical tolerance.
The entry point uses tools.Checker, fails on every checked obligation,
and writes no output files. The full check is the default.

Inputs are literal in util/preparation.py and util/loops.py. The former
also reads the original integers in
`wiki/theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/evidence/assets/ordinary_prefixes.json`.
That retained asset supplies two additional ordinary controls; no cached
claim verdict is consumed. The literal loop prefix and all modular-source
constructions are recomputed, so no scratch output is required.

Coverage: seven complete ordinary source pairs and 2531 normalization
edges; fifteen inverse trees at endpoints41,242,4616,6560,531440 and
cap factors1,4,16; the monotone record family through exponent256;
the stated finite ladders and maximal-run unit identities; actual carry
returns at (n,t,L)=(17023,26,2),(17023,12,57),(5535,25,3);
seven loop-family rows R=1,2,4,8,16,32,64 (six distinct originals);
complete future envelopes for those rows; rational inverse insertions
j=1 through6; primitive original subtraction and binary valuations;
the minus cycle and native quinary coordinate and half-source defects.

The inverse trees have a 300000-state resource guard; a nonexhaustive
tree fails the retained completeness check. Ordinary histories have a
100000-step guard and must reach the final1,2 cycle. Finite samples
prove no divergent ordinary orbit or infinite H1/H2 occurrence.
The universal divisibility and valuation assertions use the written proof.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_original_preparations|research argument]] states each control's logical role.

`util/README.md` describes the files in `util/`.
