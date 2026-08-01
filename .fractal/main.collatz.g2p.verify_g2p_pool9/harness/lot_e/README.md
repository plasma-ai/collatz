# Lot (e) independent return-system audit

Run from the repository root:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_e/independent_return_system.py
```

The leg uses only Python integers and `fractions.Fraction`; decimal floating
point is absent from every verdict-bearing check.  Its bounded domains are
`0 <= r <= 6`, `5 <= u < 2000` with `u = 2 (mod 3)`, all 1,024 valuation-one
residues modulo `2^12`, every reset word of length at most five over
`{0,1,2,3}`, and exact valuations 3 through 14 for the F4 salvage search.

**Structural disjointness.**  The frozen author driver scans odd positive seeds
forward through the literal shortcut orbit (and synthesizes one representative
for each C3 valuation).  This leg never uses that orbit scanner: it generates
the `(r,u)` coordinates algebraically, exhausts the valuation-one residue ring,
and composes the affine maps as rational functions of reset words.  Thus its
main reproduction route has a different generation method and algorithmic
primitive.  The frozen-text checks additionally read committed bytes with
`git show` and do not trust committed output as evidence.

The real discrimination input changes the checked F2 cell at even `r`,
`u = 7 (mod 8)` from admitted to depth-exit.  It must print the named table
mismatch and exit nonzero:

```sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_e/independent_return_system.py --tamper-f2
```

The normal leg also exhibits three findings rather than hiding them: the
stronger mod-27 spent-side law contradicting the unqualified “no larger
modulus” sentence, the filed F4 proof witness's domain failure, and the frozen
artifact defects (undefined `R3`; six stale absolute paths in the committed
JSON).  It constructs valid F4-domain witnesses separately, so the proof gap
is not misreported as a counterexample to the underlying non-congruence fact.

**C4 counts, corrected interpretation (148.5 AUDIT).**  The printed
`C4 coarse/lift/full counts=(1, 2, 1)` are exact facts about two different
objects.  Coarse/lift: the law's word for reset `[0]` is one class modulo
`2^7` (residue 123) with exactly two lifts (123, 251) modulo `2^8` — this
CONFIRMS the frozen sentence "one class at `2^(3K+2R+4)`, exactly two at
`2^(3K+2R+5)`".  Full: the EXACT-terminal-gap object (`(1,1)` with gap
exactly one, a 9-parity-entry condition) is one class modulo `2^9`
(residue 379).  The frozen page's augmented code is the 8-parity-entry
prefix word — "(two further parity entries)" in its own text, the
prefix-cylinder convention of its sole dependency L647 — and residue 123
follows that word (its exact third block `(1,2)` extends the `(1,1)`
prefix).  The earlier reading of these counts as a one-bit-short
counterexample to the page was unsound and is withdrawn; the assertion
lines in the leg remain, as true statements about the exact-gap object.
