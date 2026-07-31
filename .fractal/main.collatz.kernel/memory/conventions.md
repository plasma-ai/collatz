---
name: conventions
desc: |
  The landing-surface contract this lane builds against, verified in
  code and by experiment -- the rigid triple law, the two seams
  (lean:-pin join and the dependency fence), the staged-triple
  protocol, and the house patterns to reuse.
tags: []
sources: []
created: 2026-07-31T00:06:47Z
updated: 2026-07-31T00:06:47Z
---

# conventions

## The landing surface (lean/README.md, verified live 70.1)

- Rigid triple in `namespace Collatz.L<id>`: `statement : Prop`
  (conjunction of NAMED part defs, never anonymous nests),
  `claim : L<id>.statement` (type syntactically the constant), and
  `Fidelity.lean` pins (restatement pins as `example := <name>`,
  definition pins on worked cores, consequence probes, non-vacuity
  witnesses — L260's Fidelity is the exemplar).
- Gate = `lake build` + `lake exe audit --check`: every `Collatz.*`
  constant on the trio `[propext, Classical.choice, Quot.sound]`
  only; no sorry/native_decide/axiom/unsafe/implemented_by/extern;
  manifest freshness-checked. `Manifest.json` regenerates via
  `lake exe audit --emit` — never hand-edit.
- Vocabulary landings (kernel scope narrower than the filed
  statement) go as plain `namespace Collatz` decls, no triple, no
  manifest claim surface (L224 precedent, `wiki/lean_wall_layout.md`).
- `lake exe cache get` before building, always. Full corpus build
  ≈2m40s warm on this box.

## Seam A — the `lean:` pin join (verified in code + experiment, 70.1)

`tools reflint` `_lint_lean_manifest` backward join: ANY surfaced
`Collatz.L<id>.{statement,claim,refutation}` in the manifest requires
the claim's `math/` page frontmatter to carry `lean:` naming one of
its surfaced decls — else reflint red, and reflint rides this node's
`scripts/test.sh` and repo convention 6. `math/` is read-only for
this lane ⇒ every triple landing needs a cross-pen one-line edit
(`lean: Collatz.L<id>.claim`, placed after `tier:`, exactly L315's
pattern) + `tools ledger` regen (one ledger cell). Rehearsed green
at tier 1 (CONVERGE 70.1 Finding 2) — no tier-2 assertion forced.

**Staged-triple protocol (interim):** whole proof content lands as
plain-namespace decls (gates green, real kernel-checked progress);
the surface-named triple is scratch-verified, then staged byte-exact
under the node dir's `staged/<target>/` (beside `memory/`, outside
the wiki — `.lean` files fail wiki page-name rules) with digests +
landing procedure;
it moves in the iteration after the grant/pin merges.

## Seam B — the dependency fence (verified in audit source, 70.1)

`collectClaimDeps` (`lean/Audit/Main.lean:119`) records a manifest
`depends` row for ANY `Collatz.L<m>.*` constant in the claim's
closure — DEFINITIONS included, not just claims — and reflint gates
that row against the page's `depends_on`. Consequences:

- A triple may only reach vocabulary from claims on its page's
  `depends_on` list (and Core, which is id-free).
- Cross-claim vocabulary equivalences go in a SIBLING module the
  triple never imports (the D3Bridge pattern: bridge references
  `Collatz.L527.*`, triple stays `depends: ["L260"]`, claim count
  unmoved).
- Targets whose `depends_on` rows have no kernel surface (L581-PI,
  L393(a)+(b)) cannot cite their premises — hypothesis-form
  conditional fragments are FORCED, with kernel-scope disclosure.

## House reuse rule

Before defining anything, read `Collatz/Core/` and the nearest
kernel-resident claim's modules. L260's `Words.lean` already holds
parity words (`List Bool`, `true` = odd, parity-before-step),
`wordK`, `wordC`, `RealizesWord`, `TInt`, `composite_identity`,
`odd_dvd_transfer`, `realizes_add_two_pow` — L582 consumed all of
it and added one bridge lemma. Never redefine; bridge conventions
with a proved lemma and record it in the correspondence note.

## Detached-seat hygiene (learned 70.1)

- ATTACK/CONVERGE/RESOLVE write scratch only; REVIEW files. Attack
  trees may carry loose scratchpads (`Check.lean`, `Scratch.lean`)
  outside the lakefile globs — copy module FILES, never tree roots.
- Verification against attack products: APFS COW clone
  (`cp -Rc`), purge `.lake/build/lib/lean/Collatz` + `Audit` + `ir`,
  rebuild from source, run `audit --check` against the ATTACK's
  preserved manifest (non-circular).
- Shell sessions persist `cd` — always return to the worktree root
  before relative-path filing.
