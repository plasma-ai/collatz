# L565 independent attack harness

The frozen input is reconstructed from repository-root with:

```sh
mkdir -p .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen
git archive --format=tar dc7eab8c759a9aad567565a1301e03056373abae \
  math/g2_divergence \
  > .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen/g2_divergence.tar
tar -xf .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen/g2_divergence.tar \
  -C .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen
```

Exact rerun:

```sh
.fractal/main.collatz.g2p.verify_g2p_pool2/tmp/venv/bin/python \
  .fractal/main.collatz.g2p.verify_g2p_pool2/harness/l565/verify_l565.py \
  --root .fractal/main.collatz.g2p.verify_g2p_pool2/tmp/frozen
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
