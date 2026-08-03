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

## Seam A epilogue — the pin grant protocol (70.2)

Root grant `51FAA0B7` resolved Seam A: standing license for the
one-line `lean:` pin + `tools ledger` regen, worth exactly the four
priced applications (L582 consumed one). Per application, binding:
(a) tier cell untouched — the pin records kernel existence, never a
tier; (b) courtesy radio to the page's owning front in the SAME
iteration as the edit; (c) full battery green before COMMIT. The grant
applies only to scratch-verified, faithfulness-walked TRIPLES;
fragments (L581-PI pattern) declare no surface, need no pin, land
green on their own.

## Gate rule (learned 70.2, bit GlobalCap.lean)

**`lake env lean <module>` is NOT equivalent to `lake build`** in this
project: the lakefile sets `autoImplicit = false` under `[leanOptions]`
and `lake env lean` does not apply it — a module relying on an
auto-bound implicit passes the bare invocation and fails the build.
Always gate on `lake build`.

## Astronomic-literal rule (learned 70.7, twice-reproduced)

**Never `def` a Nat expression whose normal form is astronomically
large** (e.g. `def d : ℕ := 2 ^ A - 3 ^ K` at ~1e20-bit scale): the
kernel evaluates the generated equation lemma (`….eq_1`) and dies with
`(kernel) deep recursion detected`. Reproduced independently by ATTACK
(codex) and CONVERGE (opus) at 70.7. Repair: keep the carrier in ℚ
(`(2:ℚ)^A − (3:ℚ)^K` — symbolic, never normalized) and bridge to the
filed natural with one cast lemma (`cornerDelta_eq_natCast` pattern);
prove all inequalities on the ℚ carrier via exact rational brackets.
Same family: `norm_num [pow_succ]` on large powers (`(2/3)^592`) hits
the recursion ceiling — group exponents in blocks (`(2/3)^3 < 1/2`,
`592 = 3·197 + 1`) and keep every large exponent symbolic.

## Manifest-fingerprint blind spot (found 70.8; own-namespace half CLOSED 139.2)

**The 70.8 named-parts blind spot is closed.** The 139.2 rider
(`EB00ABFE` rider 2, landed by this lane) adds
`statement.sha256Unfolded` per claim: `Meta.deltaExpand` restricted to
the claim's own `Collatz.L<id>` namespace (predicate = the audit's own
`claimIdOf?`), then the same pinned ppExpr/width/SHA-256. Strictly
additive (legacy `pretty`/`sha256` byte-preserved on all 29 claims),
deterministic (double-emit byte-identical), regression-proved by
buildable scratch mutations on TWO claims (ATTACK's L2 `<`→`≤`;
CONVERGE's independent full-rebuild L244 `3 ≤ q`→`5 ≤ q`: legacy digest
frozen, unfolded digest moved, locality confirmed) plus a two-layer
recursion probe and an external-namespace null control.

**RESIDUAL blind spot (found 139.2 CONVERGE, measured): bare-namespace
`Collatz.*` definitions are tracked by NO digest.** The unfolding
predicate stops at the claim's own namespace, and no claim owns the
bare-`Collatz` constants — an edit to one moves no digest anywhere.
Executed: mutating `Collatz.CollatzConjectureC` itself
(definitionally-equal rewrite, full rebuild green, AUDIT PASS) left the
ENTIRE manifest byte-identical. Measured exposure: 24/29 claims reach a
bare-`Collatz` constant in their delta-unfolded statement body
(`Collatz.collatzT` alone sits inside 13); L315 and L526 have
`sha256Unfolded == sha256` (rider no-op for them). Rendering cost data:
own-namespace unfolded pretties total 249,250 chars, max 103,903 (L17)
— no pp wall at this depth, but widening is not free. Candidate
repairs: (1) widen predicate to all `Collatz.`-rooted constants; (2)
RECOMMENDED — additive per-claim `sharedDeps` digest over the
bare-namespace constants reached; (3) digest-pin the statement-critical
bare definitions in the manifest header. Repair is a Phase-2 docket
line (state.md), sized at PLAN; runnable check + full figures:
CONVERGE 139.2 §5/§12 (`tmp/converge/promote/RESIDUAL_BLIND_SPOT.md`
while scratch lives; the figures above are the durable record).

Consequence for this lane, UNCHANGED: **never cite manifest
byte-identity as fidelity evidence** — `sha256Unfolded` catches
own-namespace drift only; the Fidelity.lean pins + transcription probes
remain the mandatory defence.

## Corner-sign convention (fleet relay F6384CB9, complied 70.7)

Corner-cell sign decisions need ~40 digits of `log2(3)` — any
truncated-float surrogate gets the sign of Δ backwards. The standing
convention (L260's row): `log2(3)` in DISPLAYS only; every committed
sign decision is an integer power comparison or exact rational
arithmetic. This lane's surfaces comply: the L619 kernel certificate
decides `Δ > 0` by exact rational atanh brackets (kernel-checked); the
demo/verification scripts use `fractions.Fraction`; no lane instrument
decides a corner sign through a floating log.

## Verification method kit (carried from 70.2; transfers to L393)

Three cheap probes that carried the fidelity weight: (i) independent
hand re-derivation of the card's quantities (Python from the card
text) compared against `#eval` of the Lean definitions on a concrete
orbit; (ii) negative controls — ask the named theorem to prove WRONG
statements (wrong width, non-strict inventory) and read the printed
type mismatches; (iii) for `noncomputable` `max'`-style definitions
where `decide` cannot reduce (`Classical.propDecidable`/`Rat`
instances — a dead route, printed failure), pin the definition in both
directions with an attainment lemma instead. Plus REVIEW's: transcribe
the expected theorem type by hand from the card and elaborate it
against the named theorem (`example : <transcription> := <theorem>`).

## Hypothesis-form design defaults (validated 70.2)

Expose the cited kernel-absent row at the altitude the TARGET card's
own fence sentence names (weaker hypothesis = stronger conditional;
the discharge direction must be filed-row ⇒ exposed-hypothesis, walked
and ideally kernel-checked); prove definitional bridges (L325(c)
pattern) inline, never hypothesize what elementary induction closes;
derive guards (distinct values) rather than assume them; guard the
exposed hypothesis by exactly the cited row's own hypothesis
(odd-point injectivity, not whole-orbit). Weakening moves on constants
ride the card's own certified rational brackets (`1552/1000` for
`(10/9)e^{1/3}`), ninth roots cleared by raising both positive sides.

## Staged-surface temporal custody (learned 70.9, five instances)

**Staged correspondence bytes freeze while the corpus moves under
them** — every authoring-time coordinate in `staged/**` decays as
later landings change the referent. Five instances found and repaired
at 70.9 (all `E53E3EA2`'s custody class; two mechanisms — authentic
historical blobs gone stale, and prose assertions consumed by
landings), in four sub-classes:

1. **Stale digest of a mutable referent** — never pin the global
   generated `lean/Manifest.json` (or any regenerating view) in a
   checksum manifest; pin only the claim-local module bytes.
2. **Stale negative assertion** — "there is no `Collatz.X`" is false
   the moment the lift lands; write negatives as authoring-time
   statements ("as authored there was no …") with the landing named.
3. **Stale line anchor** — `math/lemmas.md:NNN` decays when any claim
   sorts above the target (generated view). Cite the `| L<id> |` ROW,
   never a line number, in every staged note.
4. **Consumed procedure precondition / expected output** — landing
   procedures and expected audit counts ("must stay 25") are
   authoring-time measurements; after execution, retitle EXECUTED and
   state which invariant survives (claim-count deltas, not totals).

Positive-existence sweeps (digest match, path/name resolution) are
structurally blind to 2–4 — a staleness pass over staged surfaces
must also grep negatives (`there is no`/`does not exist`/`not yet`),
`path:line` anchors, and procedure sections. **The linter is LANDED
(139.3): `<node_dir>/scripts/staleness_lint.py`** — usage
`python3 scripts/staleness_lint.py <staged_root> <out_dir>`; exit 0
clean / 1 findings / 2 error; JSON+TSV+MD reports; all four
sub-classes as rules (`mutable_expected_count`,
`mutable_generated_digest`, `stale_negative`,
`generated_line_anchor`, `unretitled_procedure`); sensitivity AND
specificity seed-proven (one finding per seeded rule, zero on a
properly-framed baseline). Run it at any REVIEW that touches
`staged/**`; findings are review candidates, not proved defects.
Known limits (CONVERGE 139.3 code review, open): an unexpected
exception exits 1 — same code as "findings" (cheap fix: broaden the
status-2 `except`); `stale_negative` is low-precision by design
(flags timeless mathematical negatives).

## Detached-seat hygiene (learned 70.1)

- ATTACK/CONVERGE/RESOLVE write scratch only; REVIEW files. Attack
  trees may carry loose scratchpads (`Check.lean`, `Scratch.lean`)
  outside the lakefile globs — copy module FILES, never tree roots.
- Scratch drivers may resolve default INPUTS relative to
  `Path(__file__).parent` (139.2: two of five documented re-run
  commands did not run verbatim from a fence-respecting copy) — when
  re-running a copied driver, pass every input explicitly through its
  own options; never edit the driver to fix its defaults.
- Verification against attack products: APFS COW clone
  (`cp -Rc`), purge `.lake/build/lib/lean/Collatz` + `Audit` + `ir`,
  rebuild from source, run `audit --check` against the ATTACK's
  preserved manifest (non-circular).
- Shell sessions persist `cd` — always return to the worktree root
  before relative-path filing.

## Canonical gate-battery mode (ruled 139.1 PLAN, carried from the 70.9 finding)

The completion-requirement battery (`scripts/test.sh`) computes
`BASE_REF=$(git merge-base HEAD main || git rev-parse HEAD)`; in a clean
checkout with no local `main` the fallback silently vacuates the two
conditional legs (pytest on touched `tools/`, FULL-mode touched
`math/*/evidence/main.py` runs) while still printing
`gate battery: all green`.

- **Canonical mode: the NODE WORKTREE at clean state**, where
  `git merge-base HEAD main` resolves and all evidence legs are in
  scope.
- A clean-clone battery run is honest ONLY if it first creates a local
  `main` ref at the node tree's recorded merge-base
  (`git branch main <merge-base>`); otherwise its result is reported as
  "unconditional legs green — touched-evidence legs vacuous", never
  "all green".
- Run the battery FOREGROUND to completion inside the seat that reports
  it (70.9 learning) — never background it across a turn boundary.
