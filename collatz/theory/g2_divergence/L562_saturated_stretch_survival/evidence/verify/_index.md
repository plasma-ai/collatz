---
name: theory/g2_divergence/L562_saturated_stretch_survival/evidence/verify
desc: |
  Independent generative attack on the whole L562 survival row: words built
  from block lengths and cross-tallied against a transfer-matrix recurrence,
  the seam as an XNOR mask identity, both branch families out to ~2^120, and
  the short and long displayed fences recomputed arrow by arrow.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L562_saturated_stretch_survival/evidence/verify

[[theory/g2_divergence/L562_saturated_stretch_survival/evidence/_index|..]]

[[theory/g2_divergence/L562_saturated_stretch_survival/evidence/verify/independent_nuclei.py|independent_nuclei.py]]: ...

[[theory/g2_divergence/L562_saturated_stretch_survival/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` is adopted byte-for-byte from the isolated
fresh-context verifier's delivered `independent_check.py` for the whole row
frozen at pin `55465184a61da3df2b34fbb9dcf21524001ec3bf`.  The checker is
unedited; only this claim-local index and path give it a durable corpus home.
`independent_nuclei.py` is the commissioner's own second corroboration leg,
adopted byte-for-byte from the grading battery.  Revision
`55465184a61da3df2b34fbb9dcf21524001ec3bf` is not in the repository's history.
The reviewed pages at it are preserved as plain files under
`../assets/frozen_subject_55465184/`: `_index.md.txt`, `_proof.md.txt`,
`evidence__index.md.txt` and `evidence_main.py.txt`, each mapped to its original
path in `provenance.json` there.

**Disposition.** The verifier verdict is refutation-failed, and the
commissioning grade records the report contract-complete; the filing promotes
L562 to tier 1.  Clause (d) was adjudicated in its proved parse,
\[
 \bigl[S(x)\text{ positionally saturated}\ \wedge\ S(x)>1\bigr]\iff a=2,
\]
and the alternate English parse was mounted as the verifier's strongest attack
and refuted.

**Why this is a second route.** The author's `../main.py` *filters* odd
integers by the string test `"00" not in f"{x:b}"`, splits blocks by string,
takes \(v_2\) by `(n & -n).bit_length() - 1`, and compares against a hardcoded
expected grid tuple.  This checker *generates*: words are built arithmetically
from block lengths and never string-tested, 00-freeness is the bit identity
`x | (x >> 1) == 2^L - 1`, saturation is greedy arithmetic stripping of
trailing `01` pairs, \(v_2\) is divmod trial division, and the seam is a
whole-word XNOR mask.  The enumeration is reconciled against a *third*
mechanism — a transfer-matrix recurrence — and against a closed-form
parametric count, so a mis-enumeration by filtering cannot co-occur with the
same mis-enumeration by generation.  The parametric leg reaches integers near
\(2^{120}\), far outside the author's \(2^{22}\) box.

**Running it.** From this directory run

```sh
python main.py --quick
python main.py
python independent_nuclei.py
```

Quick exhausts the odd 00-free grid below \(2^{18}\) (6763 inputs, 89
survivors, split \(81+8\) with 9 re-entries), the parametric family
\(a+2m\le60\), and orbits from every odd \(x<2^{13}\) and every \(2^k-1\),
\(k\le40\).  Full adds the grid below \(2^{22}\) (46366 inputs, 131 survivors,
split \(121+10\) with 11 re-entries), the family \(a+2m\le120\), and orbits to
\(2^{16}\) and \(2^{64}-1\) — 32830 orbits, maximum consecutive saturated run
exactly two.  The `fences` leg recomputes both displayed stretches arrow by
arrow, pinning the saturated sets \(\{7,13,5\}\) and
\(\{2047,127,29,13,5\}\); the `seam` leg is required to FAIL at \(x=9\), so it
is exercised on both sides of its boundary.  Exact integers throughout, no
RNG; the checker exits nonzero on the first falsifier.  Exit 0 means the
stated finite grids passed; it does not prove the universal clauses, which
rest on `../../_proof.md`.
