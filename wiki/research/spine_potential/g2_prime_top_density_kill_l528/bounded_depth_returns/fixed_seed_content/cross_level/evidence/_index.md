---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence
title: Exact evidence for cross-level content and occurrence
desc: |
  Exact content, positive fixtures, three-return lattices, integer-operation counterexamples and signed/quinary controls.
tags: []
sources: []
created: 2026-10-26T11:47:25Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for cross-level content and occurrence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence/main.py`
from the repository root. The default is the full declared finite check;
there is no reduced `--quick` mode. Expected runtime is several minutes on
one CPU thread, memory below 3 GiB. The shared Checker remains active under
Python optimization. Results go to ignored `output/` and are not premises.

Coverage:

- 44,200 exact all-prime concatenations, including the signed and quinary
  controls, plus the explicit inherited-content family.
- Direct bivariate gcd comparison for all 247 words of lengths one through
  seven containing a one. Complete formal and numerical content of 39
  de Bruijn crossings, 39 Thue-Morse crossings, and 72 distinct-tail spans.
  Full original-prefix precision and first mismatch are checked on all 150.
- Signed absolute heights on 3,909 finite factors and 1,663 near-cycle dip
  cases, with exact near-unit fixtures and the failed multiplier-gcd proxy.
- The literal non-stammering positive witness, residue synthesis through
  exponent ten, five neutral-tail positive lifts, and the complete actual
  pd certificates on the first two pairs. Both control cycles retain their
  vanishing forms; quinary finite lifts stay in $z\equiv1\pmod3$.
- Unit-gap separation, low-complexity calibration, high-complexity finite
  blocks, the two-return lattice determinant and exact cone minima.

The assets specify the stage cuts and compact exact positive witnesses.
Stage words are regenerated using the neighboring fixed-seed evidence's
`growing_span_probe.py` and `contact_avoiding_selector.py`; their mathematical
inputs remain in that canonical evidence home. These are repository paths,
not private runtime dependencies. Infinite assertions are supported by the
written proofs of L4300–L4307 and the supporting scope pages, not by this
finite computation. No independent verification tier is asserted.


Additional finite coverage:

- Repeated composite factors for three control maps and six parameters,
  with six complete original-prefix comparisons of a word and its square.
  The contracting-content and three-primary-cofactor counterexamples are
  replayed exactly. Reported logarithms are diagnostics; height inequalities
  use exact rational comparisons.
- Fixed-count deposit injectivity for all binary suffixes through length
  twelve, for each control map; thirty-two conditional suffix congruences;
  small exhaustive Bernoulli content masses through length sixteen.
- Twenty-four affine-state collisions on one common finite positive lift
  and a 128-block positive shadow fixture with exact conditional widths.
- Exact determinant valuations on 672 actual triples and full odd-modulus
  projections on twenty-four endpoint-residue triples. The moduli include
  15 and 45, retaining the three-primary contribution. Kernel directions
  and nonzero evaluations are checked separately before and after full
  odd saturation. The signed cycle remains rank one with zero evaluation.
- Six compact anisotropy parameters. Only the first, $m=4,k=266$,
  has its entire positive orbit replayed; larger exponents remain symbolic.
  Every case retains the full inherited content and primitive form $z+4$.
- Six positive local mergers, all thirty-one subsets of a five-site swap
  word, twenty-five long-swap checks and thirty-two signed/quinary checks.
  Three retained same-integer additive relations have their first failed
  future shift and complete nonzero form recomputed.

`assets/three_return_witnesses.json` supplies exact source/triple/modulus
inputs, compact exponents and additive-relation supports with shifted
sums. They are regenerated and checked against those inputs on each run.
No cached success output is read. The probability-one claims use their
written proofs; the tests assert no infinite positive divergent orbit and
no fixed-source asymptotic conclusion from varying positive lifts.

`assets/README.md` and `util/README.md` describe the files in those
folders.
