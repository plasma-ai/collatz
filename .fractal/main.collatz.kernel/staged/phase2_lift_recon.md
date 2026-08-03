
# Phase-2 kernel-lift reconnaissance — the named interface spines

Tier-0, author-recorded, produced at the 139.3 CONVERGE seat after the L325
stage-2 verdict landed. Every fact below was read live from
`math/lemmas.md`, the claim pages' `depends_on:` frontmatter, and
`lean/Manifest.json` this session — none from memory.

**Why this exists.** The commission's own charge says a precise kernel-lift
obstruction is a first-class product — "exactly what the fidelity audit would
have caught later, caught earlier." Two of the six named Phase-2 targets carry
obstructions that would not surface until an ATTACK seat had already spent its
tranche. Naming them now is cheaper than discovering them twice.

## 1. Kernel-presence baseline (live manifest, 29 claims before L325 lands)

`L1 L2 L17 L18 L24 L25 L26 L92 L142 L153 L172 L175 L176 L212 L213 L244 L260
L261 L315 L347 L375 L526 L527 L528 L529 L582 L601 L619 L683`

Two of these are **statement-only** surfaces — a rendered open conjecture with
no `claim` declaration:

| id | decls | depends |
| --- | --- | --- |
| L527 | `statement` only | `['L529']` |
| L529 | `statement` only | `[]` |

(Contrast `L2`, `L619`: `['statement','claim']`.) This matters below: a lift that
"consumes L527" consumes a *hypothesis*, not a theorem.

Existing module coverage: `Collatz/G0Cycles/{L1,L2,L375,L619}`,
`Collatz/G1Tower/{L601}`, `Collatz/SpinePotential/{L24,L25,L26,L92,L142,L315,L526,L527,L528,L529,L683,L690}`.
**The G0 spine targets have zero kernel coverage; the G1 spine has L601 only.**

## 2. Dependency availability for the six named targets

| target | tier | `depends_on` | of those, kernel-present |
| --- | --- | --- | --- |
| L371 | 1 | `[L2, L328]` | L2 only |
| L369 | 1 | `[L2]` | L2 ✓ (all) |
| L372 | 1 | `[L328]` | none |
| L328 | 1 | `[]` | n/a |
| L577 | 1 | `[L527]` | L527 ✓ (all — but statement-only) |
| L578 | 1 | `[L577, L521, L134, L29]` | none |
| L600 | 0 | `[L527, L577, L379, L326]` | L527 only |
| L601 | 0 | — | **already landed and pinned** (`Collatz.L601.claim`) |

## 3. OBSTRUCTION A — L328 rests on an external theorem mathlib does not have

**What breaks.** The L328 row states the effective measure
`|log2(3) − p/q| > 1/(360·q^{143/10})` for all integers `p` and all `q ≥ 1`, and
records its provenance explicitly: "Derived from **Rhin's 1987 Proposition**
(p. 160: for rational integers `u0, u1, u2` with `H = max(|u1|,|u2|) ≥ 2`,
`|u0 + u1 ln 2 + u2 ln 3| ≥ H^(−13.3)`)". The corpus `depends_on: []` is honest —
it depends on no *corpus claim* — but the mathematical content depends on a
linear-form-in-logarithms lower bound that is not elementary.

**Checked, not assumed.** Searched the pinned mathlib for the needed machinery:
`Mathlib/NumberTheory/Transcendental/` contains `Liouville/` and `Lindemann/`
only; a case-insensitive grep for `irrationalityMeasure|LinearForms|baker`
across `Mathlib/NumberTheory/` returns **nothing**. Mathlib has no effective
irrationality measure for `log2 3`, and no Baker/Rhin-class linear-forms result.

**Consequence for a lift.** Three options, all with a price the plan must state
up front:

1. **Formalize Rhin's Proposition.** A serious analytic-number-theory
   formalization (Padé/hypergeometric integral machinery). Out of scale for a
   lane tranche.
2. **Render L328 conditionally** — `RhinProposition → L328statement` — a
   faithful, honest triple whose `statement` carries the external input as an
   explicit hypothesis. This is liftable at ordinary cost and is the shape the
   corpus already uses for open inputs (cf. L527/L529 as statement-only
   surfaces). **Recommended.** It must be labelled a conditional lift on the
   row, never as L328 itself.
3. **Wall it** and record the obstruction.

Note what is *not* the obstruction: the row's arithmetic half (the certified
window `79/50 < log2 3 < 8/5`, the `1/205` floors, the tenth-power exact-rational
comparisons, Case A closing without Rhin at all) is elementary and liftable. A
lift could kernel-certify **Case A plus the reduction of Case B to Rhin**, which
is a genuine partial product and isolates the external input to one hypothesis.

**Blast radius.** L371 and L372 both consume L328 for their all-`K`/all-`j`
tails. So this single external dependency gates the G0 spine's *uniform* clauses
— though not their finite parts (see Obstruction B).

## 4. OBSTRUCTION B — the G0 spine's finite content exceeds kernel-checkable scale

**What breaks.** The lane's own gate forbids `native_decide`: the clean-clone
driver scans the staged triple with
`rg -n '\b(sorry|axiom|native_decide|unsafe|implemented_by|extern)\b'` and fails
on any hit. Kernel-reducible `decide` is therefore the only route for finite
verification — and the G0 rows carry finite content orders of magnitude beyond it:

- **L369**: "the certified census of **1,042,488,102** first-order candidates,
  each excluded by an exact-integer DIP or BUDGET certificate (zero survivors)",
  at a corner cell with `K = 205632218873398596256`,
  `A = 325919355854421968365`.
- **L371** (iii): "complete for `K ≤ 10^5` both signs by sweep"; (iv): three
  modexp residues at the determinant prime `17218217`.
- **L372**: "levels `j ∈ {3,4,6}` close by exact finite scan, all other `j ≤ 13`
  … certified per-position", plus "491 certified levels to CF depth 2997".

A billion-element exhaustive census is not `decide`-reducible in the kernel at
any realistic time or memory budget.

**Consequence for a lift.** The honest shapes are:

1. **Lift the reduction, hypothesize the census** — `CensusCertified → …`, with
   the census as a named explicit hypothesis and the exclusion *rule* (the DIP /
   BUDGET certificate predicate) kernel-defined so that the hypothesis is
   machine-meaningful rather than prose. This preserves statement fidelity and
   confines the unformalized part to one named input.
2. **Lift the small-scale legs only** — e.g. L371 (i) (`T = 3^K/Δ`,
   `F = T(1−(2/3)^K)`, `T − F = 2^K/Δ > 0`) is pure exact algebra and looks
   genuinely liftable as stated, as does (vi)'s inequality chain. These are
   real per-clause products.
3. Note the L683 precedent already in the tree: `L683_GarciaTalFloor/Dyadic.lean`
   carries `cvg_exp_le_399`, `cvg_two_pow_18_le` — the lane has an established
   pattern for kernel-certifying numeric facts symbolically rather than by
   `decide`. Whether it scales to a `10^9` census is the question to price, and
   the prior says it does not.

## 5. The tractable next target: L577

**L577 is the one Phase-2 target whose entire declared dependency set is already
kernel-present.** `depends_on: [L527]`, and `Collatz.L527.statement` exists.

Three properties make it the right next lift after L325:

- **No astronomic constants and no census.** Its content is structural: the run
  law `v_2(T(x)+1) = v_2(x+1) − 1` at odd `x`, the anchor/block tiling, the
  positional pd characterization, the one-block recursion
  `Q_r = max(0, 3d' − 2g, Q_{r'} − 2(d'+g))`, and the H1 equivalence.
- **Its vocabulary is already partly resident.** The row itself names
  kernel-held pieces on L527's statement module: `d3_isGreatest` (the attained
  max) and `exists_isPd_iterate_ge` (pd times recur). So the lift starts from
  existing declarations rather than from nothing.
- **L527 enters as a hypothesis, not a theorem**, which is exactly what a
  statement-only surface supports — no soundness tension.

Two fences the row states loudly that a lift must honor, or it will drift:

1. **Quantifier discipline.** Every display is the *eventually-always* TENDING
   form. The row warns that "a rate statement against merely-unbounded depths
   would overlap L528's H2 and register false progress", and calls the warning
   load-bearing. A lift that renders H1 as infinitely-often, or as a rate, is a
   fidelity defect even though it type-checks.
2. **The initial-segment fence.** The block tiling starts at the *first* anchor;
   an even seed's opening even segment belongs to no block and can contain
   depth-zero pd times. Every eventual quantifier is read past the first anchor.
   A lift must carry that offset explicitly.

Also worth carrying forward: the row records that the reset and carry branches of
the one-block recursion are **not exclusive** (they coincide at seed 27, anchor
`r = 18`: `d = 4, g = 1, d' = 1, Q_r = 1, Q_{r'} = 5`). That is a ready-made
refutation-class negative control for the lift's Fidelity module — a mutation
rendering the recursion as an exclusive case split should fail, and the row hands
over the witness.

## 6. Suggested ordering for the next plan (PLAN owns the pricing)

1. **L577** — all dependencies kernel-present, structural content, resident
   vocabulary, and a witness for a negative control already in the row.
2. **L371 (i) + (vi)** — exact-algebra clauses, liftable independently of L328
   and of the sweeps; a genuine partial that does not touch either obstruction.
3. **L328 as a conditional lift** (option 2 of §3), which unblocks the *shape*
   of L371/L372's uniform clauses without formalizing Rhin.
4. **L578 / L600** — both blocked behind L577 plus dependencies with no kernel
   surface at all (`L521, L134, L29` and `L379, L326` respectively). Not next.
5. **L369** — obstruction B at full strength (a `10^9` census). Wall or
   hypothesize; do not open blind.

**Rung.** Everything here is either a fact read off the live corpus/manifest
(§1, §2), a checked absence in the pinned mathlib (§3), a quotation of a filed
row (§4, §5), or a recommendation (§6). No mathematical claim is made or
implied, and nothing here is a lift.
