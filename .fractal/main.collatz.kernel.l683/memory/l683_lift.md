---
name: l683_lift
desc: |
  The L683 (GT-FLOOR) Lean-lift thread state: the 75.1 dossier verdict
  WALLED at O3, the machine-certified sharpening (O3 is the only gap), the
  staged-draft custody digests, the exact remaining wall content, and the
  tranche arithmetic the next pose prices against.
tags: []
sources: []
created: 2026-07-31T01:46:16Z
updated: 2026-07-31T01:46:16Z
---

# l683_lift

## State after iteration 75.1

**VERDICT: WALLED at O3** — settled by ATTACK's dossier
(`../dossier/dossier.md`, filed verbatim; verdict line at its §4), verified
by CONVERGE (four plan duties passed), independently re-verified by RESOLVE,
and audited SURVIVED at REVIEW ([[audits]]). Radioed to `main.collatz.kernel`
at priority 6. Completion requirement 2 (construction) is N/A under
verdict (b).

## What the wall is, precisely

O3 = the Garcia–Tal window estimate GT(6) (with the Heppner exceptional
census `g(k) = O(k^δ2)`). No Mathlib coverage: three independent sweeps of
the pinned checkout (rev `79aee35d`) found no Garcia–Tal, Heppner, Collatz,
Syracuse, or Hasse-map content. No `Collatz/Core/` carrier. Bespoke price
$215 (O3.a $42 / O3.b $38 / O3.c $62 / O3.d $48 / O3.e $25) against a
post-iteration tranche of ≈$145. Custom axioms, finite runners, and
cross-claim imports are all inadmissible under the audit and dependency
fences — the wall is structural, not merely priced out.

## The sharpening (CONVERGE N-work, RESOLVE-audited, REVIEW-audited)

- **O3 is the ONLY gap**: `garciaTalFloor_of_gt6 : GT6Dyadic → GarciaTalFloor`
  compiled clean — O1 eliminated (no Hasse vocabulary needed), O2/O4/O5/O6
  and assembly proved, the complete-transversal/quotient/choice machinery
  eliminated (Fundamental Lemma 3's contrapositive consumes only
  collision-freedom). ≈$70 of the dossier's priced tree is now built rather
  than priced.
- **O3.c analytic core proved**: the binomial upper tail
  `∑_{20q ≥ 11N} C(N,q) ≤ 2^N e^{−N/200}`, probability-free, exact exponent.
- **O3.a/O3.b base proved**: the affine/carry identity
  `2^N T^N(n) = 3^{oddSteps n N} n + c`, `c + 2^N ≤ 3^N`, on Core's own
  parity vocabulary (`oddSteps` is the audit's `q`).
- All three drafts: axioms `[propext, Classical.choice, Quot.sound]` only,
  `Collatz.Core` + Mathlib closure, plain `namespace Collatz`, no
  claim-surface name. Each survived an independent fresh-session adversarial
  audit (RESOLVE), and REVIEW recompiled the reduction fresh
  (byte-identical, exit 0, printed axiom line).

## Staged drafts (custody)

At `../staged/l683/` with `DIGESTS.sha256`:

| file | sha256 | rung (author-recorded; no tier asserted) |
|---|---|---|
| `L683AffineCarry.lean` | `5b9e6043…7db12113` | Proved (unconditional) |
| `L683CensusCore.lean` | `8afdeb67…451665d4` | Proved (unconditional, Mathlib-only) |
| `L683Reduction.lean` | `27f76107…0ccb223b` | Conditional (proved implication; antecedent `GT6Dyadic` = O3, unproved) |

If ever landed under `lean/` (parent's call, next pose): all gates must run
there — `lake build`, `lake exe audit --check`, manifest via
`lake exe audit --emit`. None has run as tracked content.

## Remaining wall content (the paper's geometric/arithmetic heart)

- **O3.d** ($48, untouched): Fundamental Lemma 3's two interval-translation
  pigeonholes + the `z₁ = 0` boundary repair.
- **O3.a** parity↔residue bijection; **O3.b** drop-split inequalities.
- Real-power seams: `2^{N+1}e^{−N/200} ≤ 2k^{199/200}` (k ≥ 2^29).
- `GT6Dyadic` itself remains unproved — that IS the wall; no artifact here
  claims otherwise.

## Recommendation radioed to the parent

A dedicated O3 construction pose rather than filing L683 as unliftable: the
wall is now precisely one published theorem, with its easiest third already
formalized and machine-certified as the only gap.
