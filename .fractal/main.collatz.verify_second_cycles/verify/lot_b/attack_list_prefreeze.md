# Lot B second-cycle attack list — fixed before first-cycle disclosure

Freeze: `009a3af42b189bd38eb6cf0a99a102c5c69b9313`.

This list was derived only from the frozen lead page and its author evidence.
No file under the frozen `evidence/verify/` directory had been opened when this
list was written and hashed.

## Family A — consequence-sentence polarity and internal consistency

Target the final owner-grade sentence separately from the displayed theorem,
as required by the consequence-sentence audit rule. The theorem says every
eventually periodic `DIV*` word **satisfies** `TIF*`; the owner grade says the
record **excludes** eventually periodic words from the `TIF*` class. Exhibit
the page's own pure-period `1110` object by independently computing
`(k,p,C_p,D,nu) = (3,4,19,11,-19/11)`, proving `27 > 16`, and proving that a
negative rational 2-adic integer cannot have finite support. The attack fails
only if the frozen owner-grade sentence actually says `TIF* counterexample
class` (or if the witness is not eventually periodic or not in `TIF*`). A
keeper leg will bind both the exact frozen sentence and the exact arithmetic.

## Family B — all-phase asymptotic attack on rung (1)

Replace the author's six-word finite-growth sampling with an exact phase
recurrence. For `N = L + mp + r`, derive
`P_N = A_r (3^k/2^p)^m` and the corresponding finite geometric expression for
`S_N`. Check every phase `0 <= r < p`: if `3^k > 2^p`, then `P_N` tends to
infinity; if `3^k < 2^p`, then `P_N(1+S_N)` is bounded uniformly over the
finitely many phases; equality is impossible for `p > 0`. Attack prefixes,
zero-one periods, and phase offsets explicitly. This family fails on a
word/phase for which the claimed dichotomy and exact recurrence disagree.

## Family C — affine-composition attack on rung (2)

Derive conductors from the integer affine block identity
`2^m x_m = 3^{O_m} x_0 + C_m`, not from the author's forward modular-residue
routine. Close a period to obtain `(2^p - 3^k)x = C_p`, then pull it backward
through an arbitrary prefix. Exhaustively generate short prefixes and period
blocks as bit tuples, compose affine pairs, and compare the resulting exact
fraction with direct repeated affine maps. Boundary attacks include `L = 0`,
prefix conductor zero, a single-one period, and all-one periods. This family
fails at the first tuple for which the displayed formula, sign, or direct
composition differs.

## Family D — evidence-clause and mutation-teeth attack

Audit whether each prose claim can turn a leg red. In particular, make a
scratch-only mutation of the final owner-grade class noun while leaving all
author scripts untouched; run the author driver on both page versions and
compare exact normalized outputs. If both pass, the owner-grade consequence is
an unwatched claim surface. Separately run all three author mutations and
require nonzero exit with the intended named first failure, rejecting the
mutation driver's permissive crash fallback as insufficient evidence if any
mutation merely crashes. This family fails (finds no coverage defect) only if a
committed leg actually reads and distinguishes the owner-grade clause and all
three mutations die at their intended checks.

## Planned harness split

- `semantic_contradiction.py`: frozen-prose binding plus exact `1110` witness;
  this is the candidate strongest attack.
- `affine_phase_reproduction.py`: exact block-pair enumeration and phase-safe
  symbolic checks, deliberately avoiding the author's modular-residue primitive.
- `page_mutation_blindness.py`: scratch page mutation with identical author-leg
  outcome comparison.

The final disjointness claim will be made only after the first-cycle method is
disclosed and compared. If any planned reproduction primitive overlaps it, the
keeper leg will be redesigned rather than relabeled.
