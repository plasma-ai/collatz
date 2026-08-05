---
name: spine_potential/L683_garcia_tal_floor/evidence/verify/staged_record/statement_correspondence
title: L683 statement-correspondence note (RESOLVE 70.6 repaired draft — Tier 0)
desc: Author note mapping the L683 row and page to the Lean surface; the subject record cross-checked by the fidelity audit.
tags: []
sources: []
created: 2026-08-05T01:06:43Z
updated: 2026-08-05T01:06:43Z
---

# L683 statement-correspondence note (RESOLVE 70.6 repaired draft — Tier 0)

## Standing and scope

**Candidate proof awaiting adversarial audit; Tier 0, author-recorded.** This
note maps the live L683 row and page to the Lean surface at
`lean/Collatz/SpinePotential/L683_GarciaTalFloor/`. It asserts no corpus tier
and authorizes no filing on its own: the kernel triple is one half of tier 2;
the non-author whole-statement fidelity audit (the other half) is
root-commissioned and has not run. `GarciaTalFloor` is conditional on a
divergent positive orbit; no such start is known. Consequently this candidate
neither proves nor disproves the Collatz conjecture, and no novelty or
priority claim is made for the Garcia–Tal formalization (the "first
formalization" note in the leaf's record is UNVERIFIED — single-source — and
must not ride any filing or radio).

Ground truth read for this transcription:

- `math/lemmas.md`, the `| L683 |` row (a generated view — cite the row, not a line number);
- `math/spine_potential/L683_garcia_tal_floor/_index.md` (the source card);
- `lean/Collatz/Core/Maps.lean:34` (the frozen shortcut map);
- `lean/Collatz/G2Divergence/OddPointExtraction.lean` (the landed
  actual-orbit/odd-point connector).

## Clause-by-clause correspondence

| Filed phrase | Lean rendering | Fidelity check |
| --- | --- | --- |
| `T(x)=(3x+1)/2` for odd `x`, `x/2` for even `x`, on positive integers | `Collatz.collatzT` and the binder `n : ℕ` with `1 ≤ n` | `Fidelity.lean`, MAP PIN |
| "divergent positive T-orbit" | `TOrbitDiverges n := Tendsto (fun k => collatzT^[k] n) atTop atTop` | DIVERGENCE PIN unfolds the actual shortcut clock; it does not substitute subsequential unboundedness |
| "reciprocal sum over its odd points" | `oddPointReciprocalSummable n := Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1)` | ODD-TIME and RECIPROCAL PINS; the REINDEX PIN identifies this subtype series with the `syracuse^[j] (oddPart n)` odd-point series (landed `summable_oddTimes_iff_oddPointValues`) |
| "and in fact the full actual-orbit reciprocal sum converges" | `fullOrbitReciprocalSummable n := Summable (tOrbitReciprocal n)` | RECIPROCAL PIN and the second CONSEQUENCE PIN |
| the common quantification of both conclusions | `statement := ∀ n, 1 ≤ n → TOrbitDiverges n → oddPointReciprocalSummable n ∧ fullOrbitReciprocalSummable n` | WHOLE-STATEMENT PIN is an independent inline transcription; `statement_iff_garciaTalFloor : statement ↔ GarciaTalFloor` is `Iff.rfl` (`Proof.lean`, committed); the row transcription is carried by committed bytes: the WHOLE-STATEMENT PIN `example` in `Fidelity.lean` states the row in primitive vocabulary and is inhabited by `claim` — kernel-checked on every build, no scratch record load-bearing |

The rigid claim declaration is

```lean
theorem Collatz.L683.claim : Collatz.L683.statement
```

and is proved through `o3d_garciaTalFloor`. The separately compiled
`claim_from_dyadic` reaches the same exact statement through
`cvg_garciaTalFloor`. The two are **two packagings of one census core** — the
direct census carries qualitative constants, the dyadic route explicit ones —
and not independent proofs: both rest on `o3d_dyadic_card_le` (`Dyadic.lean`
imports `CensusAssembly`, and `cvg_gt6Dyadic` calls `o3d_dyadic_card_le`
directly). The claim triple chooses one proof term. A reader must not credit
`claim_from_dyadic` as independent corroboration of the census core; a
genuinely independent second route would have to avoid `o3d_dyadic_card_le`.

## Quantitative scope (for consumers)

The filed statement is *convergence only*, and that is all the triple
asserts. For consumers who want explicit constants, the artifacts support
exactly this much:

- The dyadic packaging proves, unconditionally
  (`finiteSum_le_floorBound cvg_gt6Dyadic`), that every finite partial sum of
  a divergent orbit's reciprocal series is at most the named real
  `floorBound = ∑' j, dyadicMajorant j`. By the standard geometric identities
  (`∑ (j+1)tʲ = (1−t)⁻²`, not evaluated in Lean) this constant equals
  `29 + 2·1600 + 6·160000 = 963229 ≈ 9.6×10⁵`. An explicit numeric bound is
  therefore one tsum-evaluation lemma away, not present as a Lean literal.
- The qualitative census packaging alone yields the far weaker
  `C/(1−r) ≈ 3.3×10¹¹` with `r = exp(−1/400)`, and its census bound improves
  on the trivial `|F| ≤ 2ʲ` only for blocks `j > 8209`.
- Anything sharper (e.g. the paper's finer `n·k^{−1/20}` drop estimate, which
  `O3dFundamental` deliberately replaced with a cruder direct image census)
  is NOT formalized here.

## Scope disclosures deliberately outside `statement`

The following card sentences delimit what L683 does *not* claim; they are not
propositions conjoined to the positive mathematical content:

1. no downstream `kill(DIV)` / `kill(FD)` consequence is asserted here;
2. nothing here proves a divergent orbit exists or decides L526–L529;
3. no `3n-1` twin theorem is asserted.

Their absence from `Collatz.L683.statement` is therefore fidelity, not
omission. These disclosures belong in prose beside the triple (here).

## Integration seam and custody

The landing contains eight modules:

1. `O3dFundamental.lean` — custody-exact to the staged package;
2. `CensusCore.lean` — custody-exact;
3. `QualitativeTarget.lean` — the settled connector seam only (replace
   `import Collatz.Core` by the connector import; delete the three
   vocabulary defs, byte-identical in the connector, and the duplicate
   injectivity theorem, token-identical there modulo the `_plain` rename and
   re-wrapping; rename its three use sites);
4. `CensusAssembly.lean` — final import paths only;
5. `Dyadic.lean` — final import path only;
6. `Statement.lean` — the rigid L683 statement;
7. `Proof.lean` — two assemblies and `claim`;
8. `Fidelity.lean` — correspondence pins.

No proof body is otherwise edited. `check_integration_diff.py` reconstructs
the transformation from the custody source and rejects every extra byte; it
ran green inside all four verification gates listed below.

Although the connector module imports a module whose *path* contains `L393`,
the L683 triple's transitive constant closure reaches no `Collatz.L393.*`
constant. The fresh generated manifest records `depends: []`; this is the
machine check of Seam B and agrees with the page's empty `depends_on` field.

Plain-namespace hygiene (flagged, non-blocking): the package introduces 113
plain `Collatz.*` declarations, overwhelmingly prefixed (`o3d_*`, `cvg_*`,
`gt6*`, …); nine generic names (`collatzT_pos`, `collatzT_iterate_pos`,
`binomial_upper_tail_le`, `exp_add_exp_neg_le`, `one_add_exp_eq`,
`sum_choose_mul_exp`, `linGeom_le_tsum`, `card_le_two_pow`,
`blockSum_le_card`) enter the shared namespace from a claim directory. No
fully-qualified name collides at HEAD (machine-checked twice). Promoting the
generic ones to `Collatz/Core` is future hygiene work, deliberately not done
here to preserve verified-byte custody.

## Two candidate byte-sets (RESOLVE 70.6)

The verification chain refuted the sources' own description of the two
assembly routes as "independent" (see above). Two byte-sets are staged, both
gate-proven; **this chain recommends the FIXED set**:

- **Canonical bytes** (attack originals; three prior full gates):
  `Proof.lean 585d1fb9…`, `Fidelity.lean f0a97392…` and six more — full list
  in the landing record. Their doc comments still carry the refuted
  "independent routes" wording; if these bytes land, this note is the
  correction of record.
- **Fixed bytes** (RESOLVE 70.6; doc-comment-only repair of exactly that
  wording, in `Proof.lean` and `Fidelity.lean`):
  `Proof.lean 61b7286ad6b0d5e3a1a07c54eacb026a4bae5e803fdad2423f393abeadf5995f`,
  `Fidelity.lean 5ae6b8d94473f0ef6c6b985aefb24cb2a9d681c603e18f6ed256dc36ecd2dd8b`;
  the other six modules byte-identical to canonical. Comment-stripped
  sources of all eight modules are byte-identical between the two sets
  (machine-proven), so the elaborated content is the same; a fourth full
  landing gate ran on the fixed bytes.

## Verification record and rerun

Four independent purged-clone gates have passed on this composition at HEAD
`830b9788…` (each: APFS copy of `lean/`, every Collatz/Audit olean + IR + the
audit binary purged, candidate installed at the exact final paths, full
`lake build` 8,783 jobs, `lake exe audit --emit` + `--check` → 4,207
constants / 128 modules / 28 claims AUDIT PASS, L683 manifest row with
exactly `statement`+`claim`, the standard trio, `depends: []`, five positive
probes, three must-fail controls failing at `Type mismatch`):

1. ATTACK `verification_run3/` (also run 2; run 1 is an instrument defect,
   not evidence);
2. CONVERGE regate (`tmp/converge/scratch/regate/`), plus CONVERGE's own
   row-transcription (`rfl`-equal to `statement`) and three negative
   controls at its own sites;
3. RESOLVE gate, canonical bytes
   (`tmp/resolve/scratch/landing/gate_run/`) — emitted `Manifest.json`
   **byte-identical** to ATTACK run 3's preserved manifest (`9d97bf40…`);
   semantic delta vs. HEAD's committed manifest exactly +8 modules /
   +1 claim (L683), zero shared rows changed;
4. RESOLVE gate, fixed bytes (`tmp/resolve/scratch/landing_fixed/gate_run/`).

Full-depth proof-body walk coverage (union covers every landing line):
CONVERGE — `O3dFundamental`, `CensusAssembly`, CensusCore's Chernoff
constant; RESOLVE — `Dyadic`, the edited `QualitativeTarget`, `Statement`,
`Proof`, `Fidelity` (pin-by-pin). Axiom closure: the universal audit covers
every constant; additionally all 120 top-level source declarations were
`#print axioms`-swept — closures all within
`[propext, Classical.choice, Quot.sound]` (13 strictly smaller, 2 empty).

Re-run, from committed bytes alone (the original clean-clone driver was
scratch and is not part of this record; the equivalent committed-tree gate
is):

```sh
cd lean && lake exe cache get && lake build && lake exe audit --check
```

with the axiom closure re-derivable per declaration via `#print axioms`
on any of the eight `Collatz.SpinePotential.L683_GarciaTalFloor` modules'
declarations (the WHOLE-STATEMENT PIN and negative-control boundary pins
are committed in `Fidelity.lean` and re-elaborate on every build).
