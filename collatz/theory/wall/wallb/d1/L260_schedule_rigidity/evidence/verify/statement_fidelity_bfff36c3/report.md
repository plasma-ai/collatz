---
name: theory/wall/wallb/d1/L260_schedule_rigidity/evidence/verify/statement_fidelity_bfff36c3/report
title: "L260 whole-statement fidelity audit: `Collatz.L260.claim` against the card statement"
desc: "Whole-statement fidelity audit of `Collatz.L260.claim` against the L260 statement field at revision bfff36c3, by a fresh-context session (Claude Fable 5.1); verdict refuted-as-stated for the fidelity assertion: the 23 rendered conjuncts hold at equal or greater strength with conventions intact, but the per-window corollary, the window exhibit and the three rational-sign sentences are not conjuncts of the named declaration."
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T20:45:00Z
---

# L260 whole-statement fidelity audit: `Collatz.L260.claim` against the card statement

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Role: independent
  fidelity auditor, commissioned under the verification contract with a
  refutation charge. Not the author, not a collaborator, no prior contact with
  the subject.
- **Frozen subject revision:** `bfff36c3` (full
  `bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`), read from the read-only
  checkout at that commit (`git rev-parse HEAD` confirmed the
  commit; working tree clean).
- **Lean subtree identity at that commit:** `lean/` tree object
  `d700c72a23bd29d940896ca10852f6a16a55ec95`; toolchain
  `lean/lean-toolchain` = `leanprover/lean4:v4.32.0-rc1`; `lean/lakefile.toml`
  pins mathlib `79aee35d9696d759b73eed71d7dde666750bc35e` and builds every
  module under `Collatz/` by glob (`globs = ["Collatz.+"]`), with `audit` a
  default target.
- **Claim under audit:** the card
  `collatz/theory/wall/wallb/d1/L260_schedule_rigidity/_index.md`, front matter
  `statement:` field (map convention line through the closing
  `[map: T; q = 3 committed domain, sign law q-uniform]`), id `L260`,
  `lean: Collatz.L260.claim`, `status: proved`, `tier: 2`, `depends_on: []`.
- **Lean declarations:** `Collatz.L260.statement` (a `def : Prop`,
  `lean/Collatz/Wall/L260_ScheduleRigidity/Statement.lean` lines 233-246, the
  conjunction of 23 named part defs in that file) and `Collatz.L260.claim`
  (`theorem claim : L260.statement`,
  `lean/Collatz/Wall/L260_ScheduleRigidity/Proof.lean` lines 704-727).
  `lean/Manifest.json` claim record for `id: L260`: `module`
  `Collatz.Wall.L260_ScheduleRigidity.Statement`, `depends: []`, decls
  `statement` / `claim`, `axioms: ["propext", "Classical.choice",
  "Quot.sound"]`, and a `pretty` field that prints the 23-conjunct
  conjunction in the same order as the source.
- **Convention taken from the card:** T-normalised map
  `T(x) = (3x+1)/2` odd, `x/2` even; parity word records the parity BEFORE
  each step; the q-analog uses `(qx+1)/2` on odd `x`; `L3 = log2 3` in
  displays only, every committed sign decision an integer power comparison;
  "supercritical" = `3^k > 2^p` as integers; "realizes `w^inf`, even
  eventually" = some tail of the orbit word equals `w^inf`; `x_w = -a/d` in
  lowest terms with `a, d > 0`, `d` odd.

### Read set (repository-relative, with depth)

Law pages, in full: `wiki/verification.md`; `wiki/anatomy.md` section
"Tiers" (extracted by heading; the rest of the page was not read).

Card: `collatz/theory/wall/wallb/d1/L260_schedule_rigidity/_index.md` --
the whole file was printed (see the independence section for the
consequence). `collatz/theory/wall/wallb/d1/L260_schedule_rigidity/_proof.md`:
only grep-matched lines for convention words plus lines 18-25 (map and word
convention), 93-100 (lowest-terms convention) and 115-128 (the block/segment
reading); no other part of the proof page was read.

Lean, in full: `lean/Collatz/Wall/L260_ScheduleRigidity/Statement.lean`,
`Fidelity.lean`, `Words.lean`, `Tables.lean`, `Census.lean`;
`lean/Collatz/Core.lean` (facade) and `lean/Collatz/Core/Maps.lean` (the
`collatzT` definition the card's T convention names).
`lean/Collatz/Wall/L260_ScheduleRigidity/Proof.lean`: the module docstring
(lines 1-66), the declaration list (`grep` of top-level keywords), the type
signatures of the theorems the `claim` term consumes, and lines 696-731 (the
`claim` theorem); proof bodies were not read. `lean/Collatz/Wall/Common.lean`:
header docstring and top-level declaration names only (to rule out namespace
shadowing). `lean/Manifest.json`: header, the L260 claim record, the
`declarations` list entries for L260 and the `modules` entries for the six
L260 modules. `lean/lakefile.toml` and `lean/lean-toolchain` in full.

Standing: `collatz/standing.md` header and the `L260` row, both in the
working tree and via `git show bfff36c3:collatz/standing.md`.

### Not read

No research pages, roadmaps, other claims' cards, other reviews or grades,
`evidence/` of this or any claim (including `evidence/verify/`),
`collatz/lemmas.md`, `lean/Audit/`, `lean/Collatz/Core/{Orbits,ParityVec,
CycleEquation}.lean` (the statement uses nothing from them), the L261 folder,
and no Lean proof bodies. No search outside the paths above except two
narrow greps: one over `lean/Collatz` for top-level definitions of the
twenty vocabulary names the statement uses (to detect duplicates), and one
over the three vocabulary/statement modules plus Core for `notation`, `open`,
`macro`, `set_option` and similar directives.

### Independent checks and code

A reviewer-written exact-integer Python script (run once, output recorded
below in "Attacks", not retained as evidence -- this is a fidelity audit of
statement types, not a claim computation) recomputed from the card's own
definitions: `c_w`, `D` and `x_w` at `(1,1,0)`; the `(k, p, D)` data of the
17-cycle word; that every `negTable` pair is its word's exact realizer value
and realizes that word; the negation conjugacy on `1..2000`; the 3n-1 cycle
from 17; the full `p <= 12` census by word enumeration (8190 words) and the
`q in {5, 9}`, `p <= 8` censuses; the tight family at `l = 0..12`; the
phase-uniform floor on `x in 1..5000`; and the sign of the rational `x_w` on
every supercritical word with `p <= 10`. Rerun: paste the script from this
session into any Python 3; it needs only the standard library.

## Independence

- Fresh context: this session received only the assignment text, the law
  pages and the files listed above. No message was exchanged with any other
  agent or person; no delegation; no sub-agents.
- The frozen subject stayed unchanged: `git rev-parse HEAD` in the checkout
  returned `bfff36c3...`, the tree was clean, and every path above was read
  at that revision. Nothing under the checkout or under `collatz/` was
  edited, created or deleted.
- **Read-set overreach, disclosed.** The allowed portion of the card was the
  `statement:` field and its stated conventions. The reviewer printed the
  whole `_index.md`, so the Significance, Conventions, Scope, Standing and
  Roadmap prose reached this context. The Standing prose contains the
  author's four "delivery nuances" (the author's own fidelity argument) and
  one-paragraph characterisations of earlier reviews of the mathematics
  (census verifications, a refutation review, a mutation battery), all
  reported as refutation-failed. The Conventions paragraph is within the
  allowed set. The Roadmap's research link was not followed. Effect on this
  audit: the four nuances are also stated in the allowed `Fidelity.lean` and
  `Statement.lean` headers, so no fidelity information reached the reviewer
  that the allowed set did not already carry; the earlier-review summaries
  concern the mathematics, not the Lean rendering, and this report's findings
  run against the fidelity assertion rather than with it. The grader decides
  whether this exposure voids the review.
- Minor overreach: `Proof.lean` lines 1-66 are a module docstring, read while
  locating the `claim` theorem. It restates the file's contents and names the
  four nuances; no proof body was read.

## (a) Restatement of the card statement in the reviewer's words

Fix `T(x) = (3x+1)/2` for odd `x`, `x/2` for even `x`, on the integers
(the card uses it on negative integers in T2), and its q-analog with
`(qx+1)/2` on odd `x`. The parity word of an orbit lists the parity of the
value before each step.

- **T1.** For a nonempty word `w` of length `p` with `k` ones, `p` steps of
  `T` along any integer whose first `p` parities are `w` equal
  `A_w(x) = (3^k x + c_w)/2^p` with `c_w = sum_{i : w_i = 1} 3^{k_i} 2^i`,
  `k_i` the number of ones strictly after `i`. `2^p - 3^k` is odd, so
  `x_w = c_w/(2^p - 3^k)` is a rational (and 2-adic) number; it is the unique
  fixed point of `A_w`; length-`l` words biject with residues mod `2^l`, so
  the set of 2-adic integers whose word is `w^inf` is a nested intersection
  of single residue classes, i.e. `x_w` is the unique 2-adic realizer of
  `w^inf`. Consequence: a positive integer whose T-word is eventually
  periodic is eventually a cycle.
- **T2.** Call `w` supercritical when `3^k > 2^p` (never equality). For
  `k >= 1`, `c_w >= 1` and `2^p - 3^k < 0`, so `x_w < 0`; hence no positive
  integer has `w^inf` as any tail of its word. Under `x -> -x`, `T` on the
  negatives is the 3n-1 map on the positives, and the integer realizers of
  supercritical schedules are exactly the 3n-1 cycles. Census over all 8190
  nonempty words of length `<= 12`: the negative integer realizer values are
  exactly the fifteen negated members of the three known 3n-1 cycles
  ({1}, {5,7,10}, the eleven members of the 17-cycle, word with 7 ones and
  `3^7 > 2^11`), each member realizing its own rotation. Worked core:
  `(1,1,0)^inf <-> x_w = 5/(8-9) = -5 <-> {5,7,10}`.
- **T3.** For supercritical `w` with `x_w = -a/d` in lowest terms
  (`a, d > 0`, `d` odd) and a positive integer `x` whose word agrees with
  `w^inf` to length `l`: `x == x_w mod 2^l`, so `2^l | d x + a`, `d x + a > 0`,
  hence `2^l <= d x + a`. Tight: `x = 2^l - 5` agrees with `(1,1,0)^inf` to
  exactly `l` and `x + 5 = 2^l`. Phase-uniform: the rotations of `(1,1,0)`
  have realizers `{-5,-7,-10}`, so agreement with any rotation gives
  `2^l <= x + 10`. Per-window corollary (declared by the card to be composed
  prose-side of the kernel delivery): over an `N`-step window of a positive
  orbit from `x_s` with ones-density `alpha`, every maximal agreement block
  from value `x_b` has `2^{l_b} <= d x_b + a`; the orbit obeys
  `2^o (x_j + 1) <= 3^o (x_s + 1)` with `o` the odd steps so far (odd steps
  exact: `x' + 1 = (3/2)(x + 1)`); hence
  `l_b <= log2(x_s + 1) + o_b (L3 - 1) + log2(d + a)`; the window splits at
  defects into segments of length at most the block cap plus one, so the
  defect count is at least `N/(log2(x_s+1) + alpha N (L3-1) + log2(d+a) + 1) - 1`,
  tending to `1/(alpha (L3 - 1))`. Window exhibit from `2^60 - 5`,
  `N = 3000`: 1447 blocks under the stated greedy tiling, maximal block 60.
- **T4.** The sign law is q-uniform: at `q in {5, 9}`, `q^k > 2^p` forces
  `x_w^{(q)} = c_w^{(q)}/(2^p - q^k) < 0`. Censuses at `p <= 8`: `q = 5`
  negative integer realizers `{-1, -2}` (the 5n-1 cycle {1,2}); `q = 9`:
  `{-1, -2, -4}` (the 9n-1 cycle {1,4,2}).
- **T2-sigma.** With `c in {+1, -1}`, `A^c_w(x) = (3^k x + c c_w)/2^p` has
  unique fixed point `x_w(c) = c c_w/(2^p - 3^k)`; `x_w(-c) = -x_w(c)`; for
  `k >= 1`, `sign(x_w(c)) = c sign(2^p - 3^k)`. Read as kill plus
  inhabitation: positive integer periodic cores at `c = +1` live only on
  subcritical schedules and at `c = -1` only on supercritical ones; `{1,2}`
  inhabit `(1,0)` at `c = +1`; `{1}`, `{5,7,10}` and the 17-cycle inhabit
  supercritical schedules at `c = -1`. Per-schedule existence is not claimed
  (`(1,0,0)` has `x_w = 1/5`).
- **Honesty clause and non-claims.** No G2' kill; census facts fenced at
  their caps and not cycle-freeness claims; no statement about divergent
  orbits beyond fixed-profile agreement; the words-residues bijection is
  folklore. Machine caps listed (census `p <= 12`/`p <= 8`, parity depth 26,
  bijection `l <= 14`, tight `l in [3,60]` and `180`, window `N = 3000`).

## Attacks run

### Attack 1 -- clause-by-clause map, card to Lean and back

Vocabulary check first (`Words.lean`, `Tables.lean`): `TInt q c x` is
`(qx + c)/2` on odd `x`, `x/2` on even `x`, over `Int` with Lean's `/` =
Euclidean division, exact in both branches for odd `q`, `c` (the reviewer
checked the division is exact so the rounding convention is immaterial).
`RealizesWord q c x (b :: v)` = `(Odd x <-> b) and RealizesWord (T x) v`,
so letter 0 is the parity of `x` before its step: matches the card's
BEFORE convention. `wordK` = count of `true`; `wordC` is the fold
`wordC (true :: v) = q^{wordK v} + 2 wordC v`, `wordC (false :: v) = 2 wordC v`;
the reviewer unrolled it against the card's closed form
`sum_{i : w_i = 1} q^{k_i} 2^i` (position 0 contributes `q^{k_0} 2^0` with
`k_0 = wordK v`; positions `i >= 1` of `b :: v` are positions `i - 1` of `v`
with the same `k`, doubled) -- identical; at `(1,1,0)` both give 5.
`wordD = 2^p - q^k`; `xwQ q c w = c c_w / D` in `Rat`; `affineA` is `A^c_w`
on `Rat`; `AgreesTo q c x w n` reads letter `w[i mod p]` for `i < n`;
`infPrefix w n` is the same prefix as a list, so `AgreesTo` and
`RealizesWord ... (infPrefix w n)` are two spellings of one predicate;
`RealizesInf` = `AgreesTo` for every `n`; `oddCount` counts odd values among
the first `j` orbit points; `wordsUpTo P` = nonempty words of length `<= P`
(`mem_wordsUpTo`), 8190 words at `P = 12`; `w110 = [T,T,F]`; `w17` is the
11-letter word with 7 ones whose orbit from -17 the reviewer recomputed
(`1,1,1,1,0,1,1,1,0,0,0`); `negTable`/`posTable`/`q5Table`/`q9Table` list
the fifteen, two, two and three (value, word) pairs. All twenty names are
defined once in the corpus (grep), in the bare `Collatz` namespace; no
`notation`, `open`, `macro` or `set_option` alters operator meaning in the
statement modules (the only grep hit is the word "prefix" in a docstring).

| Card clause | Lean part(s) | Direction check |
| --- | --- | --- |
| T1 composite `A_w` on realizers | `compositeIdentity`: `2^p T^p x = q^k x + c c_w` for `x` realizing `u`, any odd `q`, `c` | Card at `q=3,c=1`; Lean stronger; cleared integer form of the same identity |
| T1 `x_w` well-defined, unique fixed point | `fixedPointUnique` (odd `q`, `w != []`, any `c`) | Faithful; `D != 0` is implied by the conjunct's truth |
| T1 words <-> residues bijection | `residueInjective` (two realizers of a length-`l` word are congruent mod `2^l`) and `realizerExists` | Together with "every integer realizes exactly one length-`l` word" (definitional) and a `2^l`-vs-`2^l` count, these give the bijection and that each word's realizer set is one full class |
| T1 nested single residue classes / unique 2-adic realizer | `companionCongruence`: agreement to `n` gives `2^n \| D x - c c_w` | Residue-tower form; no `Z_2` object (disclosed nuance iii); the tower is the inverse-limit content -- accepted as a rendering |
| T1 rigidity (eventually periodic word => eventual cycle) | `rigidity`: `RealizesInf q c x w -> T^p x = x`, all integers `x`, odd `q`, `c` | Card's eventual form is the instance at `x_s = T^s x`; card restricts to positive `x`, Lean does not -- stronger |
| T2 supercritical => `x_w < 0` (rational) | **none** | See Finding 2 |
| T2 kill "no positive integer realizes any supercritical schedule, even eventually" | `supercriticalKill`: odd `q >= 3`, `x >= 1`, `w != []`, `2^p < q^k`, all `s`: `not RealizesInf q 1 (T^s x) w` | Faithful at `q = 3`; q-uniform strengthening; `w != []` and `k >= 1` are implicit in "supercritical" |
| T2 negation conjugacy sentence | **none** (c = -1 side formalized as c = +1 at negative integers) | One-line definitional identity `TInt 3 1 (-x) = -TInt 3 (-1) x`, reviewer-verified; not a conjunct. Finding 4 |
| T2 census, `p <= 12`, negatives exactly the 15 cycle members | `censusNegSound` (fence word with integer `x_w < 0` => `x_w in negValues` and supercritical) + `censusNegAttained` (each of the 15 pairs `RealizesInf`) | "Precisely" needs both halves; both present. The 15 values match the reviewer's independent census. Fence membership of the table words (lengths 1, 3, 11) is by inspection |
| T2 census positives `{1, 2}` (card's non-claim item 2) | `censusPosSound` + `censusPosAttained` | Faithful, fenced |
| T2 17-cycle "7 ones; `3^7 > 2^11`" | `seventeenCycleCells` gives `wordD 3 w17 = -139` and `3^7 - 2^11 = 139`; `wordK w17 = 7`, length 11 by inspection | Faithful; the `-139` datum is an extra conjunct, see Finding 5 |
| T3 floor `2^l \| d x + a`, `2^l <= d x + a` (lowest terms) | `defectFloor`: `2^l <= (q^k - 2^p) x + c_w` (unreduced) | **Weaker as a conjunct** when `g = gcd(c_w, q^k - 2^p) > 1`; the card's form follows from `companionCongruence` + `D` odd + `x >= 1`. Finding 3 |
| T3 tight `x = 2^l - 5` | `tightFamily` for all `l >= 3`: positivity, agreement to `l`, not to `l+1`, `x + 5 = 2^l` | `l >= 3` is exactly positivity of `x`; strengthens the caps |
| T3 phase-uniform `2^l <= x + 10` | `phaseUniformFloor` over the three rotations, `x >= 1` | Faithful |
| T3 odd steps exact `x'+1 = (3/2)(x+1)` | `oddStepExact`: `2 (T x + 1) = 3 (x + 1)` for odd `x` | Faithful (cleared) |
| T3 growth ledger `2^o (x_j + 1) <= 3^o (x_s + 1)` | `growthLedger` for `x >= 1`, all `j` | Faithful; instance at `x_s` |
| T3 block cap in log form, segment split, defect-count bound and its limit, "positive constant per window", window exhibit 1447/60 | **none in `claim`** (`block_cap`, `defect_pigeonhole` exist in `Proof.lean` outside `claim`; the tiling/composition is not formalized) | Card declares the corollary prose-side inside the statement. Finding 1 |
| T4 sign law q-uniform, `x_w^{(q)} < 0` at `q in {5,9}` | **none** for the rational sign; the integer kill at `q = 5, 9` is an instance of `supercriticalKill` | Finding 2 |
| T4 censuses `p <= 8` | `censusQ5Sound`/`Attained`, `censusQ9Sound`/`Attained` | Faithful; sets match the reviewer's census |
| T2-sigma unique fixed point `x_w(c)` | `fixedPointUnique` (any `c`) | Faithful |
| T2-sigma involution | `sigmaInvolution` (all `q`, `c`, `w`) | Faithful |
| T2-sigma `sign(x_w(c)) = c sign(2^p - 3^k)` for `k >= 1` | **none** (pinned only as `example`s in `Fidelity.lean` from `xwQ_*` theorems outside `claim`) | Finding 2 |
| T2-sigma kill both signs | `signKillBothSigns`: odd `q >= 1`, `c = +-1`, `x >= 1`, `w != []`, `RealizesInf` => (`c = 1 -> q^k < 2^p`) and (`c = -1 -> 2^p < q^k`) | Faithful; "periodic core" = `RealizesInf` (equivalent by rigidity) |
| T2-sigma inhabitation `{1,2} <-> (1,0)` at `c = +1` | `censusPosAttained` (+ `censusPosSound` for subcriticality) | Faithful |
| T2-sigma inhabitation of the three cycles at `c = -1` | `censusNegAttained` at `c = +1` on negative values | Faithful up to the unformalized conjugacy (Finding 4) |
| Non-claim `(1,0,0)` has `x_w = 1/5` | none (illustration of a non-claim) | Not a claim surface; reviewer recomputed `1/5` |
| Honesty clause, what is not claimed, machine caps | quantifier fences: censuses over `wordsUpTo 12`/`wordsUpTo 8`; no cycle-free or G2' conjunct | Faithful; Lean strengthens bijection to all `l` and tightness to all `l >= 3` |

Back direction (Lean to card): every one of the 23 parts maps to a card
clause except `seventeenCycleCells`, whose `-139 = 2^11 - 3^7` datum is not
in the statement field (Finding 5). No Lean part carries a hypothesis the
card lacks: `w != []` (period `p >= 1`), `Odd q`/`Odd c` (the card's `q`
odd, `c = +-1`), `1 <= x` (the card's positive integer), `3 <= l`
(positivity of `2^l - 5`), `3 <= q` in the kill (the card's `q = 3`).

### Attack 2 -- strengthening or weakening

- Hypotheses added: none beyond those the card states or implies (above).
- Domain and range: the card's `T` acts on `Z` (T2 uses negatives); `TInt`
  acts on `Z`; Core's `collatzT` is on `N` and is only bridged by a lemma
  outside `claim`, which is fine because the statement never uses `collatzT`.
- Off-by-one: `AgreesTo ... l` reads indices `0..l-1`; the tight family's
  "exactly `l`" is `AgreesTo l and not AgreesTo (l+1)`; `oddCount x j` counts
  odd values at steps `0..j-1`, which is the card's "odd steps so far" before
  reaching `x_j`; `wordsUpTo 12` has 8190 = `2^13 - 2` words. No slip found.
- Numeric literal types: `2 ^ w.length < 3 ^ wordK w` inside the `q = 3`
  census parts elaborates in `Nat`, elsewhere in `Int`; the truth value is the
  same. No sign or type coercion changes a conjunct's meaning.
- Weakening found: `defectFloor` is the unreduced floor (Finding 3);
  omissions found: Findings 1, 2, 4.

### Attack 3 -- axioms and declaration type

`lean/Manifest.json` records for L260: axioms exactly `propext`,
`Classical.choice`, `Quot.sound`; no `sorryAx`, no `Lean.ofReduceBool`
(so no `native_decide`). The census legs use `decide +kernel`, which is
kernel reduction of a `Decidable` instance and adds no axiom; the hand-rolled
`instDecidableRealizesWord` is a genuine `Decidable` term and cannot decide a
false proposition. `theorem claim : L260.statement` has exactly the type
`Collatz.L260.statement`, whose unfolding is the 23-part conjunction printed
in the manifest's `pretty` field, in the same order as `Statement.lean`.
The `claim` term's 23 components are named theorems whose types (read) are
the corresponding parts up to binder order. Outcome: the declaration proves
exactly the Lean statement; the assignment did not ask for and the reviewer
did not run a build (see Limitations).

### Attack 4 -- shared bare-namespace narrowing

All statement vocabulary lives in `namespace Collatz` in `Words.lean` and
`Tables.lean` (a staging leaf shared with L261 per its header). A grep over
`lean/Collatz` finds each of the twenty names defined exactly once.
`Wall/Common.lean` (`wE`, `rho`, `Realized`, ...) is not imported by any
L260 module and defines disjoint names. The import chain is
`Words <- Tables <- Statement <- Proof` with `Census <- Tables`; Core enters
only through `Words`, and the statement uses no Core name. No auxiliary
definition narrows a quantifier: the only fences are the explicit
`wordsUpTo 12`/`wordsUpTo 8` domains the card itself states. Outcome: no
silent narrowing.

### Attack 5 -- reviewer's own recomputation of the pinned numerics

Independent route: enumerate words and compute `c_w`, `D` from the card's
closed form (not the Lean fold), enumerate integers directly for orbit
words. Results: `c_w(1,1,0) = 5`, `D = -1`, `x_w = -5`; `w17`: `k = 7`,
`p = 11`, `D = -139`; all fifteen `negTable` pairs are exact realizer values
and realize their words; `T(-x) = -T_{3,-1}(x)` on `1..2000`; the 3n-1 cycle
from 17 is `17,25,37,55,82,41,61,91,136,68,34` (11 members, 7 odd); the
`p <= 12` census gives negatives exactly the fifteen tabled values and
positives `{1, 2}`, each negative word supercritical and each positive word
subcritical; `q = 5`: `{-1, -2}`; `q = 9`: `{-1, -2, -4}`; the tight family
holds for `l = 0..12` (so the Lean's `l >= 3` is the positivity cut, not a
mathematical restriction); the phase floor holds on `1..5000`; every
supercritical word with `p <= 10` has rational `x_w < 0`. All agree with the
Lean tables and parts. This leg is a spot-check on the translation, not
claim evidence.

## (b) Checklist verdicts

Canonical failure modes (the subject is a statement translation; each is
judged as to whether the Lean statement introduces or hides it):

- "almost all" upgraded to "all": not applicable; no density quantifier in
  either statement. Pass.
- induction presupposing termination: not applicable to statement types;
  `rigidity` concludes periodicity from a hypothesis, not termination. Pass.
- probabilistic or averaging heuristics as proofs: not applicable; the
  per-window density corollary is not rendered at all (Finding 1) rather than
  rendered heuristically. Pass with the finding noted.
- circular use of an equivalent statement: not applicable; the packaged
  parts are independent conjuncts, none restates the conclusion as
  hypothesis. Pass.
- exceptional sets dropped from density arguments: not applicable (no
  density argument in Lean). Pass.
- finite verification cited as more than base-case coverage: the census
  parts quantify explicitly over `wordsUpTo 12`/`wordsUpTo 8`; nothing in
  the Lean statement extends them. Pass.
- convergence of a relaxed or averaged system standing in for actual
  objects: not applicable. Pass.
- 2-adic conjugacy misuse (Collatz-specific): the Lean states nothing in
  `Z_2`; the residue tower is over `Int`, so no true-for-the-shift claim is
  transported to the integers. The card's `Z_2` uniqueness is delivered as
  the tower (nuance iii); this is a weaker-looking but equivalent inverse-limit
  form. Pass.

Named patterns:

- Model-class transport instead of entailment: not applicable (no axiom
  system classification). Pass.
- Uniformity over an infinite family from finitely many instances: the Lean
  strengthens the card's finite caps (bijection `l <= 14`, tight `l in
  [3,60] cup {180}`) to all `l`; the direction is from finite to proved, not
  the reverse. Census parts stay finite. Pass.
- Extremal claims audited in the claim's own units: the tight family is
  stated in the card's own coordinates (`x + 5 = 2^l` with equality); the
  phase floor in `x + 10`. Pass.
- Consequence sentences are claim surfaces: this is where the audit bites.
  The card's consequence sentences "so `x_w < 0`", "`sign(x_w(c)) = c
  sign(2^p - 3^k)`", "`q^k > 2^p` forces `x_w^{(q)} < 0`", the per-window
  defect-count bound and its limit, and the window exhibit have no conjunct
  in `claim`. **Fail** on coverage (Findings 1, 2).
- Carry hypotheses actually used: every Lean part carries `x >= 1`,
  `w != []`, oddness and the supercritical comparison where the card relies
  on them; no hypothesis is dropped. Pass.
- A composition inherits its unproved premises: `claim` composes only proved
  Lean theorems; the prose-side composition of the per-window corollary is
  outside `claim` and is exactly Finding 1. Noted.
- Reproducibility notes are claims: the card's machine caps and the
  "1447 blocks" exhibit are not rendered in Lean (Finding 1); this audit did
  not rerun the evidence harness (out of read set). Not audited here.
- Verifier quotations are claims: the card's Standing asserts a non-author
  statement audit with no retained record; this report is such an audit and
  its findings contradict "renders the whole statement faithfully" as a
  literal reading. Noted for the grader.
- Verdict words in full: this report writes refuted-as-stated and
  refutation-failed in full. Pass.
- Certified-bracket functions fail loudly: not applicable (no numeric
  enclosures in the Lean statement). Pass.
- A harness leg with no failing input is decoration: not applicable to
  statement types. The reviewer's own recomputation would fail on a wrong
  table value or a wrong census set. Pass.
- A gate that reads caches instead of re-running: the manifest is a
  generated view; the reviewer did not re-run the Lean build (Limitations).
  Not re-executed.

Neighbouring disciplines: no statistical inference and no computational
coverage claim are made by the Lean statement; nothing to report under
approach vetting or the evidence contract beyond Finding 1.

## (c) Weakest steps, re-derived

1. **The `-139` and the rational signs are vocabulary consequences, not
   theorem content?** Re-derivation: `wordC q w >= 1` whenever `wordK w >= 1`
   and `q >= 1` (induction on the fold: a `true` letter contributes
   `q^{k} >= 1` and doubling preserves nonnegativity), and `wordD q w < 0` is
   the supercritical hypothesis verbatim; hence `xwQ q 1 w < 0` and, by the
   involution, `xwQ q (-1) w > 0`. So the omitted sign sentences are two-line
   consequences of the definitions in `Words.lean`. That is the strongest
   reason to treat Finding 2 as a coverage gap rather than a mathematical
   defect; it does not make the sentences appear in `claim`.
2. **Does `companionCongruence` really entail the card's lowest-terms
   floor?** Re-derivation: agreement to `l` gives `2^l | D x - c_w` with
   `D = 2^p - q^k` odd. Write `-D = g d`, `c_w = g a` with `g` the (odd,
   since it divides `D`) gcd. Then `2^l | -g (d x + a)`, and `2^l` coprime to
   `g` gives `2^l | d x + a`; with `x >= 1`, `d, a >= 1` the quantity is
   positive, so `2^l <= d x + a`. Entailed, using only the conjunct and the
   definitions; but the conjunct named `defectFloor` alone yields only the
   `g`-times-weaker bound.
3. **Is "precisely" in the census rendered without a hidden step?** A
   negative integer `x` realizing a fence word `w^inf` satisfies `T^p x = x`
   (`rigidity`) and `2^p x = 3^k x + c_w` (`compositeIdentity` over one
   period), so `x = c_w / D` is the tabled quotient and `censusNegSound`
   applies; conversely `censusNegAttained` realizes each tabled value. The
   table words have lengths 1, 3, 11, inside the fence by inspection. No
   hidden step beyond definitional unfolding.

## (d) Strongest attack

The strongest attack was the exhaustive both-direction clause map (Attack 1)
read against the tier law's sentence "faithfully renders the claim's whole
statement" and the checklist's "consequence sentences are claim surfaces".
It succeeded in the sense the assignment defines: it exhibits card clauses
with no counterpart in the type of `Collatz.L260.claim`. Exact witnesses:

- Card statement, T3, from "PER-WINDOW COROLLARY" through "maximal block 60
  (the constructed prefix, never again)": no conjunct of
  `Collatz.L260.statement` mentions a block, a segment, a defect count, a
  window, `N`, `alpha`, or the exhibit; the only window-side conjuncts are
  `oddStepExact` and `growthLedger`.
- Card statement, T2 "so `x_w < 0`"; T4 "`q^k > 2^p` forces `x_w^{(q)} < 0`";
  T2-sigma "for `k >= 1`, `sign(x_w(c)) = c sign(2^p - 3^k)`": no conjunct
  constrains the sign of `xwQ`; the only conjuncts mentioning `xwQ` are
  `fixedPointUnique` and `sigmaInvolution`.

What the attack did not achieve: no Lean conjunct was found to be false, to
carry a hypothesis the card lacks, to change the map, domain, index base or
census fence, or to be narrowed by a shared definition. Where the Lean
renders a clause, it renders it at equal or greater strength, with the single
conjunct-level exception of the unreduced floor, which another conjunct
closes.

## Findings

1. **Severity: high for the tier-2 assertion; load-bearing for "whole
   statement", not for any mathematics.** The card statement's per-window
   corollary -- block cap in log form, segment decomposition, the defect-count
   lower bound and its `N -> infinity` limit, the "positive constant per
   window" sentence, and the `N = 3000` exhibit (1447 blocks, maximal block
   60) -- has no conjunct in `Collatz.L260.claim`. `Proof.lean` proves
   `block_cap` (integer form) and `defect_pigeonhole` outside `claim`; the
   maximal-block tiling and the composition are not formalized at all
   (`Fidelity.lean` says so under "What this file does NOT pin", items 2
   and 4). The card statement itself labels the corollary "prose-side of the
   kernel delivery". Under `wiki/anatomy.md` "Tiers", a declaration proving
   only a fragment is a partial kernel warrant whose card "keeps its
   evidence-earned tier and its standing prose explicitly names the covered
   scope"; the card names the scope and asserts tier 2 anyway. The grader
   must decide whether an in-statement carve-out can satisfy "whole
   statement". Witness: `Statement.lean` lines 233-246 versus the card
   statement from "PER-WINDOW COROLLARY" to "never again)".
2. **Severity: medium; load-bearing for the literal fidelity assertion, not
   for consumers' mathematics.** Three rational-sign sentences of the card --
   T2 "so `x_w < 0`", T4 "`q^k > 2^p` forces `x_w^{(q)} < 0`" at
   `q in {5, 9}`, and T2-sigma "for `k >= 1`, `sign(x_w(c)) = c sign(2^p -
   3^k)`" -- have no conjunct. The integer consequences (`supercriticalKill`,
   `signKillBothSigns`) are rendered, the sentences follow from the
   vocabulary definitions in two lines (see (c) 1), and `Proof.lean` proves
   them as `xwQ_neg_of_supercritical`, `xwQ_pos_of_supercritical_neg`,
   `xwQ_pos_of_subcritical`, `xwQ_neg_of_subcritical_neg`, pinned as
   `example`s in `Fidelity.lean`; but they are outside the audited
   declaration and are not among the four disclosed delivery nuances.
   Witness: grep of `Statement.lean` for `xwQ` returns only
   `fixedPointUnique` and `sigmaInvolution`.
3. **Severity: low; not load-bearing.** The `defectFloor` conjunct renders
   the T3 floor in the unreduced form `2^l <= (q^k - 2^p) x + c_w`, which is
   weaker than the card's lowest-terms `2^l <= d x + a` by the odd factor
   `g = gcd(c_w, q^k - 2^p)` whenever `g > 1` (example: the all-ones word of
   length 2 has `q^k - 2^p = 5 = c_w`, `g = 5`). The card's form, including
   the divisibility `2^l | d x + a`, is entailed by `companionCongruence`
   together with `D` odd and `x >= 1` (see (c) 2), so the conjunction as a
   whole covers the card clause; the theorem `defect_floor_reduced` with
   explicit gcd hypotheses exists in `Proof.lean` outside `claim`. Disclosed
   as nuance (i).
4. **Severity: low; not load-bearing.** The negation conjugacy sentence
   ("T on the negative integers is conjugate to the 3n-1 map on the
   positives") and the `c = -1` inhabitation are rendered as `c = +1`
   statements at negative integers; the conjugacy `TInt 3 1 (-x) = -TInt 3
   (-1) x` is not a conjunct. It is a one-line definitional identity (both
   branches are exact divisions), reviewer-verified on `1..2000` and by
   hand. Disclosed in `Fidelity.lean` ("What this file does NOT pin", item 3).
5. **Severity: informational; not load-bearing.** `seventeenCycleCells`
   (`wordD 3 w17 = -139` and `3^7 - 2^11 = 139`) has no counterpart in the
   statement field (the `139` datum appears only in the card's Significance
   prose). An extra true conjunct strengthens the declaration and does not
   misrepresent the card; it is recorded because the assignment asked for
   "nothing added".
6. **Severity: informational.** The manifest's `module` field for the L260
   record names the Statement module; the `claim` theorem itself lives in
   `Proof.lean` (line 704). The record's `decls` list distinguishes the two
   roles, so this is a reading note, not a defect.

No finding disputes the truth of any Lean conjunct, the axiom set, or the
map, word, index and fence conventions.

## (e) Dependencies and dependency standing

The card statement cites no claim id (the token `L3` in it denotes
`log2 3`, not claim L3). `depends_on: []` on the card and `depends: []` in
the manifest record agree. The Lean statement imports only Core (unused by
the statement) and mathlib. There is no consumed premise to check; (e) is
satisfied vacuously.

Standing read for the record, from `collatz/standing.md` at `bfff36c3`
(identical in the working tree):
`| L260 | schedule rigidity | wall | proved | 2 | Collatz.L260.claim |`.
The subject claim's own tier is what this audit informs; no other row was
consulted.

## Verdict

**refuted-as-stated**, in the sense the assignment defines for this audit:
the Lean statement `Collatz.L260.statement`, proved by `Collatz.L260.claim`
under axioms `propext`, `Classical.choice`, `Quot.sound`, does not render the
whole card statement. The exact mismatches are Finding 1 (the per-window
corollary and window exhibit, absent from the declaration and declared
prose-side by the card itself) and Finding 2 (the three rational-sign
sentences, absent and not disclosed as a nuance); Finding 3 is a
conjunct-level weakening closed by another conjunct.

Scope of the verdict, stated plainly so it is not over-read: this refutes the
fidelity assertion "renders the whole statement faithfully", not the
mathematics. Every clause the Lean does render is rendered at equal or
greater strength with the card's conventions intact; the reviewer found no
false conjunct, no added hypothesis, no map or index or fence discrepancy,
and no namespace narrowing. If the grader rules that an in-statement
"prose-side" carve-out defines the kernel scope and that consequences of the
vocabulary definitions count as rendered, the residue is Finding 2 alone,
whose content is elementary and separately proved in `Proof.lean` but is not
part of the named declaration. Under `wiki/anatomy.md` "Tiers" the pattern
matches "partial kernel warrant"; the tier decision is the grader's, not the
reviewer's.

## Limitations

- No Lean build or axiom audit was executed by the reviewer: the checkout is
  read-only and a build writes under `lean/.lake`. The axiom set and the
  declaration's pretty-printed type are taken from `lean/Manifest.json` at
  `bfff36c3` and cross-read against the source; a non-author clean-checkout
  gate at promotion remains the tier law's requirement.
- Proof bodies were not read (assignment: types only), so this report says
  nothing about proof quality; the kernel is the warrant there.
- The evidence harness (`evidence/main.py`, `evidence/verify/`) and the
  ledger row were outside the read set; the card's machine caps and the
  1447-block exhibit were not rerun.
- The `_proof.md` was read only at the convention passages listed; the
  greedy-tiling convention for the block count was not examined beyond
  noting that the Lean does not render the count.
- The reviewer's Python leg is a translation spot-check in scratch, not
  retained evidence, and carries no claim tier.
- Read-set overreach on `_index.md` as disclosed under Independence.

## Independence facts

- Fresh-context session, Claude Fable 5.1; role: reviewer. Not the author,
  not a collaborator, no prior context on L260 or its Lean.
- Allowed material read: the law pages, the card statement and conventions,
  the six L260 Lean modules (Proof.lean at declaration-type depth plus its
  docstring), Core facade and Core/Maps, Wall/Common declaration names, the
  manifest record, lakefile and toolchain, the standing row. Excess: the rest
  of `_index.md`, as disclosed; nothing else outside the set.
- No messages sent or received; no delegation; no sub-agents; no web access.
- The frozen subject `bfff36c3` resolved and was unchanged throughout; no
  file under the checkout or under `collatz/` was modified.
