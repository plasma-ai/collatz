---
name: state
desc: Current node state — charge discharged, package staged, what remains and what the parent inherits.
created: 2026-07-31T08:24:49Z
updated: 2026-07-31T08:24:49Z
---

# state

***

## Where the node stands

The single charge — prove any one of `GT6Census` / `GT6DyadicEventual` /
`GT6Dyadic` — is **discharged, exceeded**: all three targets are proved,
trio-clean and sorry-free, with two independent composition routes to
`Collatz.GarciaTalFloor` (`o3d_garciaTalFloor` via `garciaTalFloor_of_gt6Census`,
`cvg_garciaTalFloor` via `garciaTalFloor_of_gt6` with explicit constants and
threshold 29). Statement fidelity to the filed L683 row (`math/lemmas.md`,
spine_potential, tier 1) is exact; Seam B holds (closure = `Collatz/Core/` +
Mathlib only); the `+1` sign-site is the affine carry recurrence
`c_{N+1} = 3c_N + 2^N`.

Warrant on record: two full-depth adversarial passes at pre-merge HEAD
`4f6b768f`, then four independent purged-clone reproductions at merged HEAD
`7be0bafc` (attack, converge — Opus pin, resolve, review), each reading all
37 printed axiom lines (35 full trio; `o3d_exists_anchor` and
`o3d_interval_residual_dichotomy` at the strict subset `[propext,
Quot.sound]`), plus two independent statement transcriptions, a live
must-fail anti-probe, and `lake exe audit --check` green (3840/115/27). The
audit ledger `audits.md` carries the review verdict (SURVIVED) and the
fingerprint. No tier is asserted by this node for any of it.

## The staged package

`staged/l683o3/` — 21 files: amended `README.md` (per-component statement
correspondence, custody pins, recheck record, dependency fence, sign-site,
kernel-checked scope fence), top `DIGESTS.sha256` (20 entries, self-hash
`b8135c0f…0445`), byte-frozen correspondence records
(`component_correspondence.md`, `o3d_obligation_map.md`), the eight-file
converge promote set, the four-file resolve promote set (nested digest files
intact and pinned), `CVG892ScopeNote.lean` + its README + digest (the
kernel-checked conditional scope cap), and `consumed/` copies of the two
build-consumed external sources (`L683CensusCore.lean` `8afdeb67…`,
`L683QualitativeTarget.lean` `154a5c0e…`). The scratch mirror it was filed
from remains at `tmp/attack/staging_89.2/` (pre-amendment top digest
`c3c6ae84…a552b`). Runnable check: `bash converge_promote/check.sh
<repo-root> <workdir>` from the staged directory.

## What remains (COMMIT seat)

1. Battery `scripts/test.sh` — expected FULLY green (the display-gate defect
   `4245009B` is fixed upstream and verified green; the tolerated-red
   exception is obsolete). Any red = stop and investigate, never attribute.
2. Commit node-dir state (staged/, memory/, plans/).
3. Radio DISCHARGED to `main.collatz.kernel` at priority 7 (content drafted
   in the current plan's continuation section). No root radio — decided in
   the plan: commissioned lift of an already-filed tier-1 claim, not a
   breakthrough on the conjecture.
4. Verify the audits fingerprint as recorded, then
   `fractal node finish --reason="l683o3: DISCHARGED; …"` in the same
   iteration.

## What the parent inherits (radio these, they are not this node's to file)

- The staged package, ready for the parent's chain to verify and its REVIEW
  to file under the staged-triple protocol.
- Heppner-free framing correction: the corpus import record already records
  prose-level removal of the Heppner dependency
  (`…/garcia_tal_floor_import/_index.md`, "removal of the unread Heppner
  dependency by a full-strength in-pass proof of the needed census"); what
  is new here is the machine-checked form, and additionally the paper's
  drop split (`n ≤ k^{4/5}`) is not on the compiled critical path.
- "First formalization of Garcia–Tal" is NOT VERIFIED — supported only by
  one community-tracker check (Garcia–Tal 1999 and Heppner 1978 absent from
  ccchallenge.org's lists); needs a Mathlib/Zulip/preprint sweep before any
  priority claim.
- Super-linear growth corollary (parent's lead, priced $8–15): the compiled
  terms give full-orbit reciprocal summability + orbit injectivity for free;
  the corollary is genuinely a counting-function statement, not pointwise
  growth — a plan assuming the pointwise form will misprice.
- The `11/20` split lead is CLOSED (balanced optimum θ* ≈ 0.6092 would give
  ≈ 4.8× faster decay but has no consumer: census is ratio-indifferent,
  dyadic already at its own threshold floor).
- Tooling gap: `fractal node activity` rows carry no model column, so
  ATTACK-seat model attribution rests on session artifacts (pin-matched
  `gpt-5.6-sol`), not the step row.

## Lessons (bind future seats of this node)

- Never end an attached-step turn with work pending on a background task —
  the step closes and orphans it (this killed a REVIEW once; run long jobs
  in-tool or poll them to completion within the turn).
- Absolute paths only in shell work: `cd` persists across tool calls, and a
  relative node-dir path evaluated from a stale CWD fabricates a
  missing-artifact emergency (a false "tmp/ deleted" alarm cost this seat
  real minutes; nothing was ever missing).
