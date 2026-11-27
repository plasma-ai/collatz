---
name: research/g0_cycles/nonaffine_words/source_selection/scans
desc: "Complete ternary-trie reductions distinguish scoped absence from successful sparse witnesses."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/source_selection/scans

***

The full-integer predicate for an odd numerator N is
core6(N)<D, equivalently |N|<3^v3(N) D. Every relevant sum is odd,
so numerical zero and unpriced binary cancellation are absent.

## All-clock increment scan

For B_i=C_(i+1)-C_i, enumerate i<=j and both signs in
N=B_i+B_j+sigma C_k. Store C_k modulo 3^39 in a ternary trie, with
the phases at each vertex sorted by floor(C_k/D). Query the desired
residue -(B_i+B_j)/sigma. At the first differing ternary digit p, the
valuation is exactly p. With f_i=floor(B_i/D), t_k=floor(C_k/D),

    |N/D-(f_i+f_j+sigma t_k)|<3.

Hence a strict candidate must lie in the closed floor interval of radius
3^p+3. Binary search lists every such phase in the differing subtree.
The matching child continues to the next digit. A singleton is checked
by its exact residue valuation. Residue zero modulo 3^39 is emitted
unconditionally; Python then computes its full valuation. There is no
assumption that 39 is a valuation bound.

For the clock-one restriction query instead
L=C_i+C_j+2D+2 sigma C_k. Its floor expression for L/D has error
below four, and strictness requires |L|<2*3^p D. The search radius is
therefore 2*3^p+4. Eligibility a_i=a_j=1 is literal. Both scans allow
phase repetitions and both signs; i<=j removes only a symmetric duplicate.

Python decides every emitted numerator with the original D. The driver
fails if the scanner reaches its output limit. Input floors have a checked
bound below 2^120, leaving room for all arithmetic in signed 128 bits;
the retained large inputs in fact use at most 72 bits. Ternary residues
and modular products use unsigned 128-bit intermediates. Negative B_i
are floored mathematically, not truncated toward zero.

Both scanners are compared with cubic brute force on twelve small words,
including variable clocks up to five. This implementation check does not
replace the complete reduction above or confer independent standing.

## Global Schur test

Choose q=3^beta>2 max(C_i/D), and F_i=C_i/D modulo q. A modular
Schur triple F_i+F_j=F_k would give the odd nonzero numerator
C_i+C_j-C_k divisible by q and of magnitude below qD. The executable
enumerates every unordered pair and keeps residue multiplicities; it
reports ordered and pairwise-distinct-phase triple counts. Exact equality
of 128-bit residues, not hash equality, decides membership. q<2^126
keeps every intermediate sum in range.

At beta=46, the retained floor-qualified pair word and the small-weight
word both have zero triples. Yet the former has a local unit certificate
at phases (3589,3626,3546), v3=10 and core/D approximately
0.99484202496. The global-modulus native supplier is therefore false;
varying the modulus escapes that failure. It does not refute ordinary-only
selection or every unit combination.

The required inputs, candidate programs and full decisions are held in
[[research/g0_cycles/nonaffine_words/source_selection/evidence/_index|the replay package]]. A positive witness needs only its phases and literal word. An absence
claim needs the full candidate reduction and exhaustion, never a search log.

## Finite raw-strip counting

For width R<2, any allowed positive clock is at most three, since
|theta-a|<R. The exact recurrence stores the current height above the
minimum and the current range. Appending a letter a adds theta-a. If
the new current height is negative, move the minimum to it and subtract
it from the old maximum; otherwise enlarge the maximum if necessary.
Reject a state exactly when its range is at least R. Heights are stored
as integer pairs representing u theta-v, and comparisons reduce to
integer powers of two and three. Counting multiplicities of equal states
therefore counts every allowed word, without rounding or sampling.
