---
name: verdict_ra_next_rung
desc: |
  The (R-a) verdict: next supercritical rung (50508, 31867), D 50491 bits,
  exhaustive defect staircase with plateau end L* = 176250 = p + p' - 1,
  exact ceilings 37633 (prefix) / 125758 (shifted) matching the ceiling law
  (third exact rung), conditional frontier x_r < 2^125718. Tier 0.
tags: []
sources: []
created: 2026-07-29T23:16:38Z
updated: 2026-07-29T23:16:38Z
---

# verdict_ra_next_rung

**Tier 0, author-recorded.** Verified this iteration by an independent
fresh-context pass (CONVERGE) with structurally disjoint reimplementations; no
tier is asserted beyond 0, and nothing here is self-promoted.

## The rung

The continued fraction of L3 = log2 3 extends past L261's committed prefix
`[1;1,1,2,2,3,1,5,2,23]` by the partial quotients `2, 2`. The next
**supercritical** convergent (3^q > 2^p) and its subcritical flank are

    (p, q)   = (50508, 31867),        3^31867 > 2^50508
    (p', q') = (125743, 79335),       3^79335 < 2^125743

and `D = 3^31867 − 2^50508` is exactly **50491 bits**. Rung status: *proved* —
each convergent's side is settled by its own exact integer power comparison, and
the partial quotients are certified by a Stern–Brocot mediant descent (every
step one exact comparison) followed by the continued fraction of the resulting
open interval. `(50508, 31867)` is the next supercritical rung, verified rather
than inferred from index alternation. Check: `scripts/indep_cf.py`.

## The defect staircase (exhaustive in L, not sampled)

Against the rung's lower-Christoffel profile, minimised over all 50508 phases
(L261's committed conventions: `W(n) = e(n+1) − e(n)`, defects = Hamming
distance to the profile's periodic extension at a phase):

    d_min(L) = 0   for L <= 50507                  (phase 0)
    d_min(L) = 1   for 50508 <= L <= 176250        (phase 25781)
    d_min(L) = 2   for L = 176251 only             (phase 25781)

so the plateau end is `L* = 176250 = 50508 + 125743 − 1 = p + p' − 1`, matching
the CF agreement-length prediction exactly. The shifted word `W[1:]` is
defect-free through `L = 176249 = L* − 1` at phase 25782 and picks up its first
defect at 176250. The staircase is exhaustive in L because the defect count at
length L is the number of mismatch positions below L, hence monotone in L; the
maximum over phases of the (j+1)-th mismatch position IS the last L with
`d_min(L) <= j`. Status: *computational evidence* (exact integers throughout).
Check: `scripts/indep_z.py --stage new`.

## The exact cells and ceilings

With `c_φ` the exact rotated affine constant (the accumulated +1 carries, the
sign-site), the cell fire test `2^(L − d) > (D·2^b0 + c_φ)^(d+1)` gives

    prefix   cell (L, φ, d) = (176250, 25781, 1):  largest firing b0 = 37633
                                                   (37634 does not fire)
    shifted  cell (s, L, φ, d) = (1, 176249, 25782, 0):
                                                   largest firing b0 = 125758
                                                   (125759 does not fire)

Each ceiling is two exact integer inequalities. `c_φ` has 50521 bits (prefix)
and 50522 bits (shifted) and is carried inside `D·2^b0 + c_φ` in every
comparison — no pre-kill. The implication that turns the inequality into an
exclusion is L261 Theorem A / Theorem Z (live tier-2 ledger row), cited.

## The ceiling law, third rung — and its derivation

Both measured ceilings equal the law's values,
`floor((L* − 1)/2 − log2 D) = 37633` and `floor(L* − 1 − log2 D) = 125758`,
in the exact integer forms (largest b with `D²·2^{2b} < 2^{L*−1}`, resp.
`D·2^b < 2^{L*−1}`) — the same forms that reproduce the two recorded old
ceilings `208` at (84,53) and `11849` / `24739` at (1054,665). So the law is
exact at three rungs with no failure.

Beyond the data point, the law's exactness is DERIVED, not observed — see
`ceiling_law_derived.md`: the shifted form is unconditional on the whole ladder
(Lemma A + the phase-free bound `c_φ ≤ q·3^q`), and the prefix form reduces to
one exact integer comparison whose slack at this rung is a relative 2^−37603.
The only conjectural ingredient that remains in the per-rung ceiling law is the
plateau datum `L* = p_k + p_{k+1} − 1`.

## Frontier

Through the lead's exact stage-2 pad conversion
(`L568/leads/mechanical_pad_z_exposure/evidence/z_bisections.py`,
`thr = ((1 << (b0+5)) // 3^28) * 1023 // 1024 − 32`, valid for a fired cell with
`L <= 531441 = 3^12`; both new cells satisfy that bound), the shifted ceiling
gives an exact threshold of bit length 125719, hence

    x_r < 2^125718     (prefix cell alone: x_r < 2^37593)

against the recorded `2^24699`. **Conditional**, and the rider must travel with
the sentence: the exclusion rides (i) L261 Theorem A (tier 2, cited) and (ii)
the lead's stage-2 pad conversion, which is tier-0 author-recorded prose and is
NOT audited by this cell. The conversion's own gate reproduces: at the recorded
`b0 = 24739` it returns exactly `2^24699`.

## Fence

Per-scale, per-computed-rung certificates for the zero-entropy canonical
mechanical prefix/shift mechanical-pad family only. No F1 / F2 / F3, no G2′-Z,
no all-scale or uniform-intercept claim, no irrationality-measure route, no
SC_HIRC, no Collatz conclusion. L320 is context, not a dependency. The (3n−1)
twin is outside the conclusion: Theorem B's sign law puts the positivity floor
on the supercritical side, which is the only side these certificates touch.
