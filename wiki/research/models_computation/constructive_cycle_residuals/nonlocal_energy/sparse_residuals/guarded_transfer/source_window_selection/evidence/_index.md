---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/evidence
desc: "Original-conductor replay of record bounds, mixed compilers, complete repetition counterexamples and native zero fibres."
tags: []
sources: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:25:35Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/evidence

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/evidence/main.py|main.py]]: ...

***

Run the full check from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/evidence/main.py
```

The full run takes several minutes on one processor and streams the
long numerators within 4 GiB. Dependencies are Python, `tools` and
gmpy2 from the repository environment. All mathematical obligations use
integer or rational arithmetic and remain active under `python -O`.
Floating values are displays. Every failed obligation exits nonzero.
Generated reports go only to ignored `output/`.

`--quick` omits all fourteen long-source cases and five of the six
coupled segment fixtures. It still checks both complete 306-letter
counterexamples, the exhaustive infinite-periodic repetition reduction,
the small record census, every native control and the finite first-crossing
comparisons. Quick coverage is explicitly reported and is not the full run.

## Exact inputs and provenance

- `assets/coupled_4255.json` is the full K=306,A=485 word formed
  around one actual seventeen-step forward and backward segment through
  4255, with the middle interpolation parameters retained. The checker
  treats the array as an input and recomputes its full source, both
  integer segments and every declared window. Its discovery search is
  not a premise.
- `assets/repeat_counterexample.json` is the full K=306,A=485
  word obtained by permuting the prescribed 127 ones and 179 twos and
  rotating to its record. It includes the original D and the original
  minimum, quotient and pair-gap numerators. These numbers are recomputed
  and compared; none is a cached success flag.
- `assets/delayed_47.json` is the complete odd exponent word of the
  54-shortcut-step prefix from 47 to 46. The checker reconstructs it
  from that integer trajectory before evaluating its rational source.
- `assets/long_certificates.json` specifies exact selected coefficient
  vectors, their parameters and costs, and finite repeat-domain counts.
  The replay scans the stated domains anew and evaluates every selected
  literal against original source numerators. Counts alone cannot pass
  the strictness or coefficient checks.

The two unchanged long exponent arrays remain at their existing homes:

    ../evidence/assets/near_critical_word.json
    ../mixed_fibres/evidence/assets/complete_word.json

These paths are relative to the source-window research topic, whose
parent is `guarded_transfer`. Their lengths and weights are
(15601,24727) and (190537,301994). The helper resolves their paths
from its own location, never from a private checkout or scratch folder.
No hash pin is used and no giant source coordinate is duplicated in a
success log as a premise.

## Replayed mathematical clauses

The small record domain is every primitive cyclic representative over
{1,2,3} of lengths 2,...,9 with D>0, minimum above one and 4A<7K:
295 words. Direct record comparisons check the fast selector on exposed
small cases. Exact source arithmetic verifies the record cap, finite
decoder and the two-record counterexample. The six low-coordinate
family instances have r=5,8,16,32,64,128; the infinite family assertion
uses the separately written affine proof.

For every long source the mixed search covers 0<=f,b<=40 at its
recomputed actual minimum. Both smallest scanned total length and
smallest scanned coefficient mass are retained as literal witnesses.
Record counts, span, first-contraction offsets and full-zero-subtracted
pair counts are checked on the same original source. The repeated-block
scan on long sources has h<=16 and rh<=K; it makes no exhaustive
all-period claim there.

Each long word has six specified rearrangements. Protect the windows
[-21,21) around index 164 for K=15601, and [-304,205) around
index 2 for K=190537, together with the first exponent-one unit edge.
List remaining positions cyclically from the anchor and sort their
letters in ascending or descending order. Four further variants swap
the first adjacent unequal unprotected letters found cyclically starting
at floor(K/d), d=2,3,4,5. The helper reconstructs all twelve variants
and checks each complete source. The arrays are not independent CRT data.

For the complete repetition counterexample, every period 1<=h<K and
every cyclic start is checked twice, using direct shift comparison and
a longest-common-prefix recurrence. The proof of L9676 reduces every
expanding B^r in the infinite periodic word to this finite set, including
windows longer than one period. There are exactly 131 maximal expanding
occurrences, all outside the strict cylinder. Its mixed repair, and the
two repairs of the coupled-4255 source, are evaluated literally.

The native cases are the complete 3x-1 cycles starting at 5 and 17,
the complete 5x+1 cycles starting at 13 and 17, and the terminal 3x+1
cycle, each repeated 1,2,3,5,8,20 times. Signed original conductors
are retained; for arithmetic on negative D the numerator and denominator
are both negated, never gcd-reduced. All 897 rotation/block coordinates
are checked odd integral. The 246363 eligible mixed images vanish.
The 4147 repeated-window observations contain 3952 exact zeros; all
others are even integers. Both calibration words, the elevated-cylinder
word and dilute one-block lengths 5,12,53,306 are separate tests.

Cap tests verify the forward-only false fixed point, remove three
specified nonintegral words with the bidirectional rule, and preserve
all thirty ordinary controls. Every proper height transport is checked
for both complete 306-letter candidates, followed by the actual integer
itinerary mismatch. Carry tests compare multiplication with congruences
without incorrectly inverting a 5x+1 conductor modulo six.

Finite first-crossing tests cover exactly the 99999 odd starts from 3
through 199999. Their maximum crossings are 85 odd steps and 135
shortcut steps, and no tested first crossing fails descent. These small
finite checks do not establish the coefficient stopping-time conjecture.

## Warrant and limits

The general proofs are L9672--L9675 and L9678. The complete witnesses
and the all-repetitions finite reduction support L9676 and L9677.
All have author standing only. Agreement of two enumeration algorithms
is not independent review. The checker supplies no universal nonzero
residual on a hypothetical ordinary cycle and changes no standing of
the cycle-exclusion target.
