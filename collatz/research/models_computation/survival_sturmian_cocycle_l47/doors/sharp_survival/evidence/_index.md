---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/evidence
desc: |
  Exact checks of generating identities, shifted minimum splitting,
  record heights, endpoint blocks and renewal atoms, together with the
  affine/residue interface and the 3n-1 controls. Finite certificates
  supply explicit aggregate constants; conditional failures retain their
  crossing weights, residue lifts, empty mass and terminal remainders.
tags: []
sources: []
created: 2026-09-15T06:53:01Z
updated: 2026-09-15T06:53:01Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/evidence

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|..]]

[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python collatz/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/evidence/main.py
```

The default run checks length counts through 320, weight aggregates through
180, every endpoint in the bivariate identity through 24, and every binary
word through 11 for the minimum decomposition. Affine realization is checked
through length 10 for four odd offsets and three signed lifts per residue.
First-failure thresholds are compared with actual map iteration, and the
finite non-descent bound is tested on starts 1 through 4096 at all lengths
1 through 10. The canonical extremal threshold is compared with every
first-failure word through length 10. Its exact table through 512 and
the 64-step count in the arithmetic page are rebuilt in both modes.
The minimal-prefix construction's threshold lower bound
is checked at every jump through length 320. Two deliberate formula
changes must be detected. `--quick`
reduces those ranges as documented in the program.

Both modes run the full finite certificates of
[the effective bounds](../effective_bounds.md): unmarked upper bounds
through 1024, integer-weighted upper bounds through 4096, logarithmic
prefix sums through 256 and 512, and the exact rational-rate comparisons.
These finite obligations are sufficient through the written bootstrap.
The marked counts use letter weights 3 and 4 and are exactly
$3^kN_k(4/3)$. Literal endpoint counts cross-check both implementations
through length 64; weaker certificate constants must be rejected.

All decisions use exact integer or rational arithmetic. Equality at the
boundary of a word started from zero is impossible; substituting a weak
inequality there would be a no-op and is not advertised as a mutation test.
The separate abstract starting-height reset below does attain zero.
The script uses explicit failure checks, including under optimized Python.

The positive-walk checks additionally enumerate both signs through length
11 (quick: 8). Six exact starting-height ratios check the shifted weak
minimum factorization, including equality at height $-\beta$.
Three rational letter probabilities, $1/3$, $1/2$, and $2/3$, test the
finite three-block independence bound; these finite identities do not
require the mean-zero bias. Exact height comparisons check ascending-record
duality and the difference between strict and inclusive renewal potentials.
The weight/boundary dictionary includes the formal empty word. Its finite
renewal-mass sum through length 160 (quick: 50) keeps the actual terminal
survival probability, rather than replacing it by its infinite limit.
The implementation is `util/positive_walk.py`.

The conditional-failure checks in `util/first_failure.py` verify every
future-loss tail through length 320 (quick: 120), including the initial
half-mass and the exact finite remainder used in phase-jump cancellation.
Raw words through length 12 (quick: 9) check the conditional first-crossing
weight law; the finite exponential-moment identity retains its censored
terminal mass at three rational marks. Actual residues for offsets
$-1,1,3$ check the conditional extension census through length 10
(quick: 7). All-ones residue cylinders check every extension through six
further letters (quick: four). At the abstract phase of starting height
$\beta$, a zero step hits height zero: strict failure occurs immediately,
whereas a weak boundary delays it. This checks the ceiling convention at
a phase which is not an attainable boundary-seeded word endpoint.
The two-height three-block bound is checked by raw words through length
9 (quick: 7), with initial height ratios $1,3/2,2,9/4$ and the same
three rational letter probabilities. Its universal upper constants and
the resulting bounded-height continuation estimate remain analytic.

Expected runtime is about ten seconds. A passing finite check alone does not prove
the asymptotic, the uniform local-renewal error, the optimal limiting tail,
the critical moments, the all-phase transfer and conditional limit laws,
convergence of the phase profiles, the irrationality measure,
or a universal descent conclusion. Those scopes remain with the written
arguments and L328's recorded premise.
