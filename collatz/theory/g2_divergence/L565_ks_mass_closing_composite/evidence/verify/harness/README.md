---
name: theory/g2_divergence/L565_ks_mass_closing_composite/evidence/verify/harness/README
title: L565 independent attack harness
desc: Rebuild and rerun recipe for the batch verification's subject-1 refutation leg verify_l565.py kept in this directory.
tags: []
sources: []
created: 2026-08-05T01:06:43Z
updated: 2026-09-05T00:54:50Z
---

# L565 independent attack harness

***

From the repository root, reconstruct the frozen input in a new temporary
`<scratch>` directory (replace that placeholder in the commands):

```sh
mkdir -p <scratch>
git archive --format=tar dc7eab8c759a9aad567565a1301e03056373abae \
  math/g2_divergence \
  > <scratch>/g2_divergence.tar
tar -xf <scratch>/g2_divergence.tar \
  -C <scratch>
```

Exact rerun:

```sh
python3 \
  collatz/theory/g2_divergence/L565_ks_mass_closing_composite/evidence/verify/harness/verify_l565.py \
  --root <scratch>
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
