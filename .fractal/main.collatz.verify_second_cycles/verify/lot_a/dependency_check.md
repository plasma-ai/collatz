# Lot A dependency classification

This check uses the pinned cited pages and the live ledger read by
`git show main.collatz:math/lemmas.md`.  It distinguishes load-bearing claims
from definitions, identification targets, and contextual links.

## Load-bearing rows

- **L260(T1): live tier 2, no stale mark.**  Lemma 2 uses only the finite
  parity-vector bijection/unique residue class.  This is a genuine premise and
  satisfies clause (e).
- **L582(i)--(ii): live tier 2, no stale mark.**  Theorem 1 uses
  `gcd(C_N,3)=1`; Theorem 4 uses the exact order
  `ord_{3^d}(2)=2*3^(d-1)`.  Both are genuine premises and satisfy clause (e).
  ALET calls L582 tier 1, an innocuous under-reading of the live tier.
- **L577(D): live tier 1, no stale mark.**  The block-exit identity is used in
  Lemma 2/Theorem 4.  It satisfies clause (e); it was also re-derived directly
  from repeated odd steps.  ALET's pinned prose calls L577 tier 0, again an
  under-reading, not an inflated warrant.

## Definition-only and non-premise reads

- **L601: live tier 0.**  ALET imports only the definitions of `C_N`, `nu(w)`,
  and the label `TIF*` for “infinitely many nonzero binary digits” on the named
  `DIV* and H1` word class.  Theorem D proves the per-digit identity itself;
  its corollary then rewrites the defining infinite-bit condition.  It does
  **not** use L601's unverified theorem `L527 iff TIF*`, its H1-positionality
  theorem, or the later H1-implies-DIV* note.  This is admissible quoted
  definitional material, well-defined independently of L601's assertions.
- `band_to_digit_transfer` and `floor_forced_word_law` are tier-0 lead pages,
  not ledger claims.  They supply coordinate/branch names and are the explicit
  object Corollary 5 re-scopes.  The relevant content was independently checked
  from definitions: the high branch is `a>=P`; the corner scope is
  `3 does not divide C`, equivalent modulo 3 to odd final gap; the low branch
  is `a=[C Q^{-1}]_P=b`; and the floor page does contain the quoted coset-route
  identity/overlap statement.  No candidate theorem from either lead is used
  to prove ALET's boundary implication.
- `tail_fed_floor_instrument` is only a contextual duplicate-location link in
  the explicit no-exclusion scope paragraph.  It is not a premise.
- L527/L528/L529 and the ladder pages are identification targets/context, not
  premises: ALET expressly proves none of those rows.

## Clause-(e) verdict

The load-bearing external rows are L260, L582, and L577, at live tiers 2, 2,
and 1 with no stale marks.  L601 is definition-only; its equivalence theorem is
not consumed.  Dependency check **passes**.  This does not rescue the package:
the independent internal counterexample refutes Lemma 2's own consequence.

