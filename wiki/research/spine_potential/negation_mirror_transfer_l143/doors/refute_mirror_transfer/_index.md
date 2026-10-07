---
name: research/spine_potential/negation_mirror_transfer_l143/doors/refute_mirror_transfer
desc: |
  Walled door: the refutation program against the transfer -- the
  three prose joints (generic assembly, validity-transfer
  semantics with the cross-sign determinism lemma, the Corollary-1
  permutation argument) and the six-leg independent re-computation
  of every machine fact. All attacks run to ground: the joints are
  proved in full on the _proof.md page and every machine leg is
  re-realized in the claim's evidence with mutation controls.
tags: []
sources: []
status: walled
created: 2026-07-23T13:30:00Z
updated: 2026-10-07T21:14:20Z
---

# research/spine_potential/negation_mirror_transfer_l143/doors/refute_mirror_transfer

[[research/spine_potential/negation_mirror_transfer_l143/doors/_index|..]]

***

Every attack below was run to ground; the bricks
are the written-out lemmas on
[[theory/spine_potential/L143_negation_mirror_transfer/_proof|_proof]] and the
re-realized machine legs in the claim's evidence. Where the brick is
a theorem it is cited; the checklist items are honest prose
judgments recorded here so a future attacker starts where the last
one stopped. The bricks carry
[[theory/spine_potential/L143_negation_mirror_transfer/_index|L143]]'s
standing: proved and author-recorded at tier 0, with no independent
review record retained.

**Attack 1 (the assembly joint).** The claim compresses "valid C
implies every T_{a,b}-orbit reaches 1" into one clause over odd step
data (scoped to a >= 3, b >= -1), while the concrete assemblies of
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]] and
[[theory/spine_potential/L38_schema_v2_reduction/_index|L38]] are stated
for (3, 1) and narrower schema shapes. If any step
of the assembly read the sign of b, the transfer would collapse.
Run to ground: the assembly lemma is written out on the _proof.md
page at arbitrary odd (a, b) with a >= 3, b >= -1 -- domain
preservation, finite m(n) from the in-check firing sentences, the
amortized fold, and the m(n) >= 1 argument all (a, b)-uniform. Brick:
the assembly lemma via
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]], which is
abstract and reads no arithmetic.

**Attack 2 (the validity-transfer semantics).** Definition 3 could
be too weak (class closure instead of check-set fixedness -- closure
alone carries no weight) or too strong to instantiate; and the cell
form of the word correspondence silently needs the k-step parity
word to be a function of x mod 2^k over BOTH signs of
representative, since mirrored cells' positive representatives
mirror to negative integers. Run to ground: the two-step
decomposition is explicit in Definition 3 (the theorem lives in the
fixed-point clause); the cross-sign determinism lemma is proved by
induction on the _proof.md page; firing transfers as a CHECK (it is in
the check set by Definition 1, never argued from Fact B); the bare
target is coherent on the mirrored side since T'(1) = 1. Evidence:
legs B (both-sign representatives, every cell to k = 12), E, and F.

**Attack 3 (the Corollary-1 permutation).** The b-blind kill needs
mu to fix -- not merely permute into a different-but-equivalid set --
the check set of a word-only certificate (reading its word to fixed
finite depth), and the agreement could be
vacuous (all cells passing, or empty mirrored cells). Run to ground:
the permutation argument is written out in the Example on the
_proof.md page (same predicate text, mirrored cell's realized word equals the
original cell's word by Fact B, both cells nonempty in Z_{>=1});
evidence leg D realizes BOTH verdicts at k = 6, 8, 10, and mutation
leg G1 shows a b-READING check breaks the table agreement, so the
b-blind hypothesis is load-bearing, not decorative.

**Independent re-computation (six legs).** Conjugacy swept on three
step data; pointwise and cell-exhaustive word correspondence;
cross-sign cell determinism; falsifier orbit plus T'(1) = 1; b-blind
transport tables with non-vacuity; mu involution/bijection sanity.
All re-authored standalone in the claim's evidence (legs A-F), with
the mutation controls (leg G) guarding against vacuous passes; these
are the author's evidence legs, not an independent review record.

**Checklist sweep (prose judgments, no brick).** The proof uses
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] only in
the direction "certificate implies convergence" applied to a FALSE
conclusion -- the legitimate contrapositive shape; no
Collatz-equivalent statement is assumed. The mirror is exact on Z
(an identity of affine maps, no shift-space limit object is
transported). The falsifier is a finite exact computation used
exactly as finite computation legitimately can be: one realized
counter-cycle kills the mirrored universal conclusion. Every
quantifier over certificate structure is finite by Definition 1.
Rational constants are mu-fixed by definition; no real-valued
quantifier appears.
