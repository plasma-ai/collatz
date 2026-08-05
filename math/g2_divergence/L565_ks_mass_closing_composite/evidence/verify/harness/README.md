---
name: g2_divergence/L565_ks_mass_closing_composite/evidence/verify/harness/README
title: L565 independent attack harness
desc: Rebuild and rerun recipe for the pool2 lot-1 refutation leg verify_l565.py kept in this directory.
tags: []
sources: []
created: 2026-08-05T01:06:43Z
updated: 2026-08-05T01:06:43Z
---

# L565 independent attack harness

The frozen input is reconstructed from repository root with (`<node>/` — the
pool steward's session node home, scratch outside the durable corpus):

```sh
mkdir -p <node>/tmp/frozen
git archive --format=tar dc7eab8c759a9aad567565a1301e03056373abae \
  math/g2_divergence \
  > <node>/tmp/frozen/g2_divergence.tar
tar -xf <node>/tmp/frozen/g2_divergence.tar \
  -C <node>/tmp/frozen
```

Exact rerun:

```sh
<node>/tmp/venv/bin/python \
  math/g2_divergence/L565_ks_mass_closing_composite/evidence/verify/harness/verify_l565.py \
  --root <node>/tmp/frozen
```

The program is standard-library-only. All mathematical verdict paths use
integers and `fractions.Fraction`; floats are absent. It is structurally
disjoint from the author evidence: it uses algebraic crossover derivation,
logical countermodels to missing premises, and a direct frozen-surface audit,
not the author's `tools.Checker` scans.

Exit 0 confirms the refutation finding (not L565): the frozen record does not
entail its universal KS-MASS conclusion. A repaired artifact with promoted
financing premises, a composed proof, and closed gap doors is an input that
makes this leg exit nonzero.
