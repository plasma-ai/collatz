---
name: theory/spine_potential/L685_tape_form_divergence_shell
desc: |
  L685: the no-divergence shell L529 in tape coordinates. L529 is equivalent
  to saying that every parity word satisfying DIV* has a 2-adic seed with
  infinitely many nonzero binary digits. Equivalent, never a reduction; the
  coordinate is the tape coordinate, not the keyhole coordinate. Map: T.
tags: []
sources: []
id: L685
statement: |
  Map convention: `T(x) = (3x+1)/2` for odd `x` and `T(x)=x/2` for even
  `x`, on `Z_{>=1}`; the parity word records parity before each step. Use
  L601's tape vocabulary: for a parity word `w`, `ν(w) in Z_2` is its
  2-adic seed and `DIV*(w)` is the positional condition
  `P_N(1+S_N) -> infinity`, where `P_N=3^{O_N}/2^N` and
  `S_N=sum_{k<N} w_k 2^k 3^{-O_{k+1}}`. Let
  `DivStarTapeForm` be the statement that for every parity word `w`,
  `DIV*(w)` implies that `ν(w)` has infinitely many nonzero binary
  digits. Then the statement that no positive T-orbit tends to infinity
  (L529) is equivalent to `DivStarTapeForm`. An equivalence, never a
  reduction. [map: T]
status: proved
tier: 0
lean:
depends_on: [L529, L601]
created: 2026-07-31T03:30:00Z
updated: 2026-10-07T20:12:25Z
---

# theory/spine_potential/L685_tape_form_divergence_shell

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L685_tape_form_divergence_shell/evidence/_index|evidence/]]: Exact finite content checks for L685: the seed-tail recurrence on nine
canonical seeds and the all-even/all-ones DIV* boundary words.

***

## Significance

This is the assembled divergence iff-component in unrestricted word
coordinates: the tape form of L529 has no orbit quantifier.

## Proof

The proof is the Lean theorem `Collatz.L601.l529_iff_divStarTapeForm` (the
card's own `lean:` field is empty; see Current standing). If
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] holds and a
word satisfies DIV* while \(\nu(w)\) has finite binary support, the
localization theorem realizes the word by a natural number \(n\). DIV* excludes
\(n=0\) (the all-even word has scale \(2^{-N}\)), hence \(n\ge1\), and the
exact cylinder identity makes its orbit divergent, contradicting L529.

Conversely, a divergent positive orbit has canonical word \(w=\operatorname
{wordOf}(n)\) satisfying DIV*, while \(\nu(w)=n\) has finite binary support.
`DivStarTapeForm` rules this out, giving L529.

## Scope and sign-site

Equivalent, never a reduction: nothing here proves there is no divergent
orbit. The coordinate is the L601 tape coordinate, not the keyhole coordinate,
and no identification between them is claimed. The \(+1\) enters the tape
through the cylinder carry and the recurrence
\(\nu(\operatorname{tail}w)=T(\nu(w))\). This statement-equivalence does not
spend the sign-site and supplies no divergence kill; a future consumer must.

## How to verify

The universal proof is
`Collatz.L601.l529_iff_divStarTapeForm` in the L601 minimal-form module.
Finite content corroboration is:

```sh
python3 evidence/main.py
```

## Current standing

Proved, tier 0 — author-recorded. The statement is kernel-held as
`Collatz.L601.l529_iff_divStarTapeForm`, an interior theorem of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s namespace — no claim-surface declaration of this card's own exists,
so the ledger row's lean cell is deliberately empty (a lean cell certifies
a claim triple, never a pointer into another claim's namespace). The card/declaration pairing awaits a
non-author whole-statement fidelity audit.

## Roadmap

- [x] Exact iff statement, proof declaration, and finite content checks.
- [ ] Independent whole-statement fidelity audit.

**Next:**

1. Adversarially falsify the rendering against the Lean binder structure and
   localization fence.
2. Any kill consumer must spend the \(+1\) at L601's cylinder-carry sign-site;
   this equivalence alone licenses no kill.
