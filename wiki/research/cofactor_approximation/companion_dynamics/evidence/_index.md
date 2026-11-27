---
name: research/cofactor_approximation/companion_dynamics/evidence
title: "Exact companion evidence"
desc: "Finite relative-chain identities, complete translation cylinders, clock obstructions and normalized ordinary donors."
tags: []
sources: []
created: 2026-10-28T07:05:32Z
updated: 2026-10-28T07:05:32Z
---

# Exact companion evidence

[[research/cofactor_approximation/companion_dynamics/_index|..]]

[[research/cofactor_approximation/companion_dynamics/evidence/main.py|main.py]]: ...

***

From the repository root, run the complete deterministic check:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/companion_dynamics/evidence/main.py
```

It uses Python integers, `Fraction`, the installed `gmpy2` package, and
the shared `tools.Checker`. No network, Lean build, random sample or private
file is required. Expected runtime is about one minute; the largest case,
\(h=18\), dominates. Memory is below one GiB. Every obligation remains
active under `python -O`; an unfinished trajectory causes failure.

The code lives in `main.py` and `util/dynamics.py`. The single input asset,
`assets/translation_rules.json`, is the exact six-bit cylinder table used
in [[theory/models_computation/L9240_haar_companion_absorption/_index|the accessibility proof]]. Its rows were obtained by
exhaustive finite residue search. The checker does not trust its recorded
endpoints or coefficients: it replays both literal paths, recomputes the
affine constant and checks the contraction inequality and complete coverage
of all 48 nonmultiples of four modulo 64.

The other checks are defined by their mathematical domains:

- 3,300 relative states, \(-12\le k\le12\), \(-16\le N\le16\),
  all phases and both bit outcomes, checked independently with rational
  coordinates and drift coefficients.
- 5,440 exact equal-phase pause counts and 2,448 all-phase pause bounds,
  including exponents \(\pm32,\pm64\); rational certificates for the
  rounded drift and its logarithmic cutoff.
- 6,195 independent integer-coordinate phase replays, including large
  positive and negative translations near \(3^{40}\).
- Exact count-hole and anchored-prefix witnesses, plus 768 comparisons of
  forced microstep paths with the complete representation recursion.
- Completed-clock decisions for all 2,000 odd originals below 4,000,
  including later starts before first descent and the same-original donor
  restriction; permanent obstructions at 3 and 13; eight completed rational
  controls at \(x=4\).
- All eight residual words and ratios, all 39 admissible literal donor
  prefixes for even \(2\le h\le12\), and their completed zero-head
  classifications.
- Finite residue bijections through 14 bits; 5,000 comparisons of batched
  and single-letter evaluation; every positive even \(h\le18\) for
  the [[theory/models_computation/L9243_normalized_terminal_comparison/_index|open terminal-comparison condition]].
- The generic terminal-comparison failure at 13 and native \(3x-1\)
  and \(5x+1\) cycle controls.

The full table lemmas are finite mathematical premises with complete
coverage. The sampled recurrence proof is an infinite argument and must
be read separately; finite pause tests do not prove its uniform bounds.
Likewise, the normalized terminal tests do not prove its open quantified
claim, and density one does not imply capture of every original. No
independent review is encoded by this author-written checker.
