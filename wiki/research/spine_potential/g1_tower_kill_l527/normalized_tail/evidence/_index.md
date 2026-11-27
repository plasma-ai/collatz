---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence
desc: |
  Recomputed exact reset, primitive-content, restart, kernel, and squarefree-pair tests with cyclic controls.
tags: []
sources: []
created: 2026-10-26T08:39:05Z
updated: 2026-10-27T03:33:22Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/automatic_minors.py|automatic_minors.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/height_interfaces.py|height_interfaces.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/neighbor_recurrence.py|neighbor_recurrence.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/prime_character.py|prime_character.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/projected_cosets.py|projected_cosets.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/projected_minors.py|projected_minors.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/projected_modules.py|projected_modules.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/sheared_carry.py|sheared_carry.py]]: ...

***

The common entry point checks L3162-L3164 and the normalized-tail
research calculations using exact Python integers, rational arithmetic, and
python-flint from the repository environment. The mathematical arguments
are in the claim proofs; these finite tests do not establish an infinite
content rate, cofinal full rank, H1 coverage, or independent verification.

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/main.py
```

The default is the complete check; there is no reduced mode. A full run
normally takes less than a minute. Optional `--output <path>` writes
recomputable JSON tables to explicit scratch storage. No saved output is
read as evidence. The inputs are the formulas and finite domains in the
code; no external service or private path is needed.

The checked domains are:

- Fifty convex sampled determinants: five irregular depth/gap families
  for n=2,...,8 and the three constant-bank cyclic controls for n=2,...,6.
  They check affine degree, both exact coefficient valuations, full gcd,
  compatible residue evaluation, and positive odd finite replay. Replay
  stops before the chosen dyadic precision is exhausted.
- Twenty-four original-prefix pullbacks, for starts 1,3,10,30 and orders
  2,3,4,6,8,10; twelve exact primitive cofactor projections, for h=3 and
  an irregular increasing tape at the same six orders.
- Twenty-four weighted determinants for h=1, h=3, and an irregular
  increasing tape, at orders 2,3,4,5,6,8,10,12. Interpolation is checked
  at two additional points, and full gcd and compatible valuations are
  recomputed. The entire proposal is rebuilt; no earlier JSON is read.
- Three-phase cofactor formulas for n=2,...,20, including the full
  Vandermonde expansion through m=5, deletion minors through n=8,
  neighboring resultant, exact norms, known odd divisors, and the reduced-neighbor gcd bound. The displayed witness C_7=2059 rejects coprimality.
- Mixed-phase kernels for m=1,...,20 and 24,30,40,50,60,80, including
  direct mixed determinants through m=6 and exact primitive valuations.
- Twelve nonsquarefree-generator pencils with squarefree common gcd, a
  common-double-factor negative control, and the actual aligned lattices
  with n=7,14 and shifts 0,...,n. Exact unimodular transformations certify
  the returned bases; global shortest-vector optimality is not asserted.

The aligned polynomial builder is reused by its repository-relative path,
`wiki/theory/g1_tower/L3000_aligned_hankel_lattice/evidence/util/core.py`.
Its polynomial evaluation, primitive-content and domain checks are included
in the shared Checker. Every failure exits nonzero under Python -O.
This dependency constructs the original nonlinear shifted polynomials;
it is not interchangeable with the normalized affine family.

The separate [projected-coset driver](projected_cosets.py) checks the
[joint projected-minor construction](../projected_cosets.md). Its full
domain includes all 7680 recent-carry projections on the two specified
noise tapes at n=6,9,12; the first-column rate samples through n=30;
complete value-coset families at n=6,9,12; and one-column-exchange
families at n=6,9,12,18,24. It checks exact HNF membership in both
directions, the value kernel's index two, unimodular basis reduction,
finite bank values after full primitive division, and nonnegative
coefficient representatives. The sliding subsets and fixed integer
centers supply negative controls; both offsets and multiplier 5 are
rebuilt in their stated finite domains. No saved output is consumed,
and `--quick` runs only the smaller domains stated in its code.

The separate [projected-module driver](projected_modules.py) checks
[odd saturation, quotient closure, jet defects and the positive cyclic-pencil countermodel](../projected_modules.md).
It rebuilds sparse projections on both tapes at n=6,9,12,18,24,
verifies exact odd lifts into the original primitive value class,
and computes quotient denominators through n=12. The sign and
multiplier controls are rebuilt at n=6,9,12. Its positive-pencil
controls use a=3,5, h=1,2,3,6,10 and offsets 1,h^2, checking the
whole resultant determinant, every jet, actual column replacements,
and the absence of a false positive margin at bank 1. These are
countermodels to a general module implication, not H1 orbit fixtures.
The argument on the owning page supplies their all-order warrant.
The separate clock control retains Hankel overlap, the depth/gap
clock identities, formal H1 and positive bounded real tails, but
explicitly fails the carry recurrence; its maximal minors are checked
at h=1,2,3,4 for both multipliers, with full coefficient rank only
claimed in that finite domain.
No saved output is read; `--quick` states its smaller domain in code.

The separate [height-interface driver](height_interfaces.py) checks the
[same-bank deflation and window reductions](../height_interfaces.md).
It rebuilds fifteen deflation/root-window cases, 561 complete-window
kernels from the eight specified actual prefixes, six shorter-window
Thue orders n=4,8,12,16,24,32, and 21 homogeneous reset-index Pade
comparisons at r=1,2,3,4,6,8,10 for (a,eta)=(3,1),(3,-1),(5,1).
The multiplier-five window images use their actual q0=2/5. It also
checks the first 64 seed-one cycle prefixes and ten rationally enclosed
real shadows at j=6,12,18,24,30,36,48,60,72,90, including the
displayed rescaled fractional-part interval at j=12.

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/height_interfaces.py
```

The default is the full domain, normally under a minute, using only
Python integers/fractions, python-flint and the shared Checker.
Optional `--output <path>` writes disposable recomputed tables; no
output is read as evidence. Every check remains active under Python -O.
The finite witnesses imply no shortest-vector optimality, cofinal
height estimate, H1 coverage or independent verification.

The separate [sheared-carry driver](sheared_carry.py) checks the
[finite real identities and full-prefix restart budgets](../sheared_carry.md).
It loads L3345's retained band implementation by its repository path,
recomputes six finite image lattices and positive-root lifts, checks
twelve balanced-residue examples of small real values, and checks
ten exact restart budgets. The root lifts are not claimed to minimize
height. Default execution normally takes less than a minute; --quick
uses four image lattices and six small-value examples. Its exact
checks use the shared Checker and remain active under Python -O.

The separate [prime-character driver](prime_character.py) checks the
[content-normalized root character and curved-clock budget](../prime_character.md).
It rebuilds fourteen finite band banks on four formal words, the constant-gap
source-content repairs at gaps two and six, and five actual integer
controls. Every nonzero-character basis vector is checked for full
primitive content, integer-root escape, exact cancellation, weighted tail
precision and the explicit complete-kernel lift cost. The curved-clock
count tests run through depth 65536 without constructing the quadratic-size
word; the interior pd condition is separately checked through depth 127.
They include the full pigeonhole norm charge and weighted precision,
giving positive first-image budgets at the tested boundaries from 256 on.
At levels E=1,2,3 of the rigid repeated-block clock it recomputes the
entire earlier affine carry, the block identity, the original-bank
pullback and its conditional precision. The rational test bank checks
identities; it is not asserted to realize the word in positive integers.
Default execution normally takes less than a minute. --quick uses the two
smaller orders for each formal word. No saved output is read, no minimum
height is claimed, and every check stays active under Python -O.
