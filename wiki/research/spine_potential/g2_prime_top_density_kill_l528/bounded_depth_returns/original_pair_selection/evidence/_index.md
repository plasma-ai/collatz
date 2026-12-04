---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence
title: Exact evidence for original pair selection
desc: Rerunnable original-prefix calculations, complete threshold searches, full-depth witnesses, and native controls for the scoped pair-selection results.
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for original pair selection

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence/main.py|main.py]]: ...

***

**Standing and scope.** This is author evidence for the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/_index|original-pair construction]]
and its six author-recorded propositions L10273–L10278. The proof pages carry
the universal reductions. Finite checks do not establish independent
verification or L528.

Run the full declared evidence from the repository root:

    uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence/main.py

The same command with python -O checks that every obligation remains active
under optimization. The full run takes roughly two minutes on an ordinary
workstation; machine load can change this. Add --quick for only the named
original rows and joint-phase witnesses, Mersenne parameters $6,22,230$,
and four quinary local-reset controls. Quick mode omits the complete large
panels and says so in its transcript.

## Arithmetic, inputs and dependencies

The code uses Python integers and fractions.Fraction, plus the repository's
Checker and evidence_parser. All original sources, cut ranges, residue
requirements and expected exact witnesses are literals in main.py and the
local util modules. No cached success, private path, downloaded input or
external arithmetic package is required.

The pairs helper imports the sibling
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_phase_content/evidence/_index|terminal-phase evidence]]
by a path resolved from the entry point's repository, using its actual
prefix arithmetic, certified eventual-cycle envelopes for the eight
convergent fixtures, and terminal-pair comparator. Exhausting those finite
horizons fails the run. Mersenne and farther-pair depth certificates instead
use the unconditional finite horizon proved in L10277; they assume no
eventual cycle.

Every failed obligation raises an exception or produces a failed named check
and a nonzero process exit, including under python -O. The owning entry point
executes every required helper. Disposable JSON goes only to the ignored
output directory and is never read as evidence.

## Full checked domains

| Leg | Exact domain and obligation |
| --- | --- |
| Named witnesses | Four original rows, full-pd cuts, the empty eligible clearing bank, short-alignment failure, three missed CRT intervals and the $3725$ incompatibility |
| Free pairs | Eight sources through first descent; all shallow full-pd pairs with positive odd count; $1501$ pairs, $120158$ weights, $9006$ tail checks, $369$ pairs outside the clearing bank |
| Generic collisions | Eight sources with $B=0,\ldots,6$; $33$ budgets and $8008$ collisions, with full original height paid |
| Native row controls | $6036$ nonzero signed/quinary rows and $144$ source-zero cycle rows |
| Joint content | Six sources and the stated conductor list through ternary level six; $1364152$ equivalence checks, $2647$ incompatibilities, $680$ compatible classes missing the useful interval |
| Transport and reset | $197467$ ternary and $2932$ native transport checks; $20552$ simultaneous advances and $102760$ retuned overlap checks |
| Mersenne local reset | $m=6,22,\ldots,246$; $4224$ finite weight checks, exact attaining row, original floor, and full-future labels |
| Fixed window | $H=5,8$, base exponents $22,38$, lifts $534,2086$; $211917$ fresh-maximum threshold weights, raw valuations, floors, and old-row separation |
| Farther reselection | $m=6,22,38,54$; at most sixteen shallow full-pd cuts after reset and before first descent, capped at $m+128$; $440$ pairs, $52604$ weights |
| Clearing price | Odd originals $3\le n\le10001$, $325328$ paired cuts and $110001$ positive nonintegral centers, with explicit horizon failures |
| Native local reset | Four quinary sources, all $296$ useful-interval weights and sixteen tail checks |

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/witnesses|witness account]]
states the exact consequences and exclusions. The $m=230$ non-pd result
is checked explicitly to prevent inferring a uniform full-pd family from
the $m=22$ counterexample.

`util/README.md` describes the files in `util/`.
