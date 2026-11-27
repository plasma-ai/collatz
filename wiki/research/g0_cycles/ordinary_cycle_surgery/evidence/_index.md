---
name: research/g0_cycles/ordinary_cycle_surgery/evidence
desc: "Exact source and target witnesses, complete declared center/profile searches, and ordinary and native controls for cycle surgery."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:08:36Z
---

# research/g0_cycles/ordinary_cycle_surgery/evidence

[[research/g0_cycles/ordinary_cycle_surgery/_index|..]]

[[research/g0_cycles/ordinary_cycle_surgery/evidence/main.py|main.py]]: ...

***

Full execution takes about ten seconds on a recent workstation. Runtime
varies with hardware; all declared ranges are used by default.


Run the full computation from the repository environment:

```sh
uv run --no-sync python wiki/research/g0_cycles/ordinary_cycle_surgery/evidence/main.py
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/evidence/main.py
```

The default has no reduced ranges. `--quiet` suppresses successful stage lines.
All comparisons use integers or exact fractions, and all checks remain active
under optimized Python. The driver uses `tools.Checker` and
`tools.evidence_parser`, exits nonzero on failure, and writes disposable reports
only to its own `output/` directory. No other evidence owner or stored output is
imported. Only Python's standard library and the repository's shared harness
are required.

This is author evidence for the stated finite witnesses and computations. It
does not prove a universal selector, supply a positive nontrivial ordinary
`3x+1` cycle, or independently review the associated arguments. Rational source
cycles are explicitly kept separate from ordinary integer cycles. Full gcd
admission on a rational source means containment of its denominator, not unit
denominator.

## Inputs and checks

`assets/sources.json` contains the six exact rational source words.
`assets/affine_witnesses.json` contains all 19 accepted affine-center records,
including their source cuts, slopes, centers, exact target words, minima and
full gcds. Their distribution is `q59: 2`, `affine9: 0`, `module8: 0`,
`S1: 8`, `S2: 2`, and `V7: 7`.

`assets/helper_controls.json` supplies the ordinary open controls, native
source words, mixed-profile pair, and declared finite ranges.
`assets/selector_scope.json` gives the exact slope lists and grouped-family
parameters. The `expected_*.json` files preserve exact output specifications,
including accepted target inputs. Every specified result is recomputed and
compared field by field; cached output is never used to establish success.

The nine driver stages cover the following scopes.

1. **Integer centers.** For slope `1/3`, exhaust every positive odd integer
   center in the complete smaller-minimum interval at every source cut. The
   triples below are `(centers tested, integral numerators, returns)`:

   | Source | Exact triple |
   | --- | --- |
   | q59 | (10, 4, 1) |
   | affine9 | (12, 2, 0) |
   | module8 | (20, 3, 0) |
   | S1 | (4008, 2128, 0) |
   | S2 | (3636, 2011, 0) |
   | V7 | (4035, 2102, 0) |

   The same complete center scan runs on every `P^r Q^s`, with
   `P=(1,2)`, `Q=(1,2,2)` and `1<=r,s<=16`. Of 256 parameter pairs,
   exactly 169 have positive defect and minimum above 1; exactly 38 of these
   source members have at least one return. All per-member counts are compared
   with the retained exact specifications.

2. **Fractional centers.** At every cut, exhaust the odd numerator progression
   in the complete positive smaller-minimum interval for slopes
   `1, 1/3, 1/9, 1/27, 7/9, 17/9, 29/9, 17/3, 17/27`. The scan has no offset
   cap and recomputes every per-slope candidate count, every hit, and all 19
   accepted records. The absence of hits on `affine9` and `module8` is thereby
   established for this finite slope list only. The local decoder checks the
   exact numerator after reconstructing the unique word at the requested
   separate counts. Its cached values depend only on those counts.

3. **Affine returns and ordinary open guards.** Replay all 19 records by a
   separate orbit implementation: exact letters, cyclic closure, separate
   counts, full numerator and affine-function identities, smaller original
   minimum, preserved full denominator, positive negative-sign dual path and
   endpoint, and a synchronized crossing. On ordinary open guards
   `(y,K,A)=(63,34,54),(71,32,51),(795,17,27)`, check every stated state and
   endpoint, the positive dual corridor, and the failure of the next block to
   preserve the budget. Enumerate all odd seeds `3<=s<y` satisfying the proposed
   one-block invariant rule. Their initial candidate counts are `0,0,16`;
   their pruning round counts are `0,0,2`; all survivor sets are empty.

4. **Actual-source offsets.** Check the pointwise signed-offset recurrence on
   all 19 rational witnesses and on the native controls. None of those 19
   rational repairs has integral offsets at all phases. The native `3x-1`
   17-cycle repeated twice and 5-cycle repeated seven times have 14 phases but
   budgets 22 and 21. The `5x+1` 17-to-13 comparison has offsets `(2,5,-28)`.
   The comparison with the cycle through 1 remains marked as a base-cycle leak.

5. **Sparse edits and binary profiles.** Test every ordered pair of edited
   positions and every permitted positive transfer on all native and rational
   sources, retaining both arc divisibility criteria and the strict charge
   bounds. Separately enumerate every word with multiplier 3 or 5, length
   `2<=K<=5`, and letters in `{1,2,3,4}`: 2,720 words and 71,904 edits, with
   17 words satisfying the stated rigidity threshold. The extra named-source
   loops perform 5,958 edits. Complete residue dynamic programs test every
   admissible binary cyclic profile with value 1 at a source minimum and at
   least one zero. All six rational fixtures admit a profile; all five native
   controls do not. Independent brute-force profile loops find counts
   `3,1,5` on `q59,affine9,module8` and zero on the five native controls.
   The signed mixed-profile pair and all stated rational numerical inequalities
   for the shared-arc estimates are also checked.

6. **Four-event distributed charges.** Enumerate all ordered four-position
   choices satisfying the donor constraints, checking the signed charge,
   full divisor, and the specified circular separation guard. The counts are:

   | Source | Eligible | Negative | Admitted negative | Separated admitted |
   | --- | ---: | ---: | ---: | ---: |
   | q59 | 2 | 0 | 0 | 0 |
   | affine9 | 4 | 2 | 1 | 0 |
   | module8 | 8 | 3 | 3 | 1 |
   | S1 | 140554 | 39555 | 5635 | 131 |
   | S2 | 128489 | 24590 | 0 | 0 |
   | V7 | 140142 | 40397 | 5713 | 128 |

   This is 409,199 eligible choices. All retained best targets are replayed.
   Separately align each of the 19 affine witnesses at its own source and target
   minima; none first gains at its first differing letter.

7. **Forced pulse and binary tail.** For each eligible upward pulse, run the
   complete constrained binary-tail residue program. It stops at its first
   accepted witness. Accepted targets occur on `affine9,module8,S1,S2,V7`,
   with `4,4,6,14,8` changed positions. The full finite attempted family fails
   on `q59` and the four native controls. Every failed attempt, including absent
   dominating suffixes and exact reachable-residue counts, is compared with
   the retained specification. This is not absence for arbitrary profiles.

8. **Mersenne, crossing, and changed-count controls.** Check the offset
   recurrence, exact valuation trichotomy, and crossing directions; the
   admitted two-unit `5x+1` transfer and failed one-unit transfer; the native
   changed-count comparison; and the base-cycle leak. Exhaust 62 permitted
   single-site edits, whose only integer admission is a leak to the base
   cycle; 10 adjacent three-row pulses, with no integer admission; and 45
   two-site net-`+1` edits, with no integer admission. Test every one of the
   4,083 smaller positive odd seeds below `2^nu-1`, `2<=nu<=12`, for the
   first-gain property. These are prefixes, not claimed source cycles. The
   count-only loop `1<=K<=5000`, with least `A` such that `2^A>3^K`, finds
   `2^A-3^K<2^(A-K)` only at `(K,A)=(1,2)`. The mixed-profile witness is
   replayed directly; its discovery search is unnecessary.

9. **Fractional dual bridge.** Exhaust 13,400 tuples with multiplier 3 or 5,
   `1<=K<=5`, `K<=A<=4K`, positive defect, odd `1<=y<=99`, and
   `alpha` in `{1,3,5,11}`. Check bridge equivalence, exact prefix synchrony,
   and simultaneous first budget overshoot. Additional exact controls retain
   the native negative-sign cycles through 5 and 17, the positive `5x+1`
   cycles through 13 and 17, sign jumps, unequal endpoints despite matching
   budgets, the 55 open guard, optional integral dual starts, and the two
   pointwise product/crossing examples. Fractional dual starts are never
   excluded by an initial-integrality requirement.

The general ordinary-source construction remains open. These computations
preserve the exact successful witnesses and finite failures without extending
their stated scopes.
