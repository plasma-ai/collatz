---
name: theory/g2_divergence/L540_carry_window_trilemma
desc: |
  L540 (the CARRY window trilemma): zero-entropy collapse is
  constructively refuted at 1.5056439 bits/step, every union of odd
  dyadic classes is priced at deficit
  log2(3)-3/2 = 0.0849625... bits/step, and the +1 pole leaves the
  trivial cycle in every bounded-depth window. Open; (c) and the
  deficit enclosure verified in-tree. Map: T.
tags: []
sources: []
id: L540
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers.  For odd x put t(x) = v_2(x+1), and for B >= 1 call
  W_B = {x odd : t(x) <= B} the depth-B window.  The CARRY window
  trilemma, quoted here at author-recorded standing, is: (a)
  zero-entropy collapse is constructively refuted at
  h_inf = 1.5056439 bits per step; (b) the pin-ceiling lemma prices
  every union of odd residue classes modulo 2^ell at crossover
  deficit exactly
  log2(3) - 3/2 = 0.0849625... bits per step; and (c) the pole of
  t(x) at x = -1 in Z_2 leaves the trivial T-cycle {1,2}, whose odd
  point has t(1)=1, inside every W_B.  FENCE: L343(a)'s suffix
  composition does NOT transfer to the CARRY face; this is the
  non-transfer statement quoted in the SAT clause of L566's
  superseded statement, not an assumption that L343 fails on its
  own DIV-face domain.
  [map: T; depth t(x)=v_2(x+1) on odd points; W_B as defined above]
status: open
depends_on:
  - L325
  - L343
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T21:49:36Z
---

# theory/g2_divergence/L540_carry_window_trilemma

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L540_carry_window_trilemma/evidence/_index|evidence/]]: Exact evidence for L540's crossover-deficit display, the
v_2(x+1) pole ramp, and the trivial cycle in every depth ceiling.
The external entropy construction and pin-ceiling theorem remain
named registry inputs.

***

**Significance.** This files the window no-go cited in the SAT branch of
the superseded statement of
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]].  The three
clauses rule out three tempting window-only closures simultaneously: entropy
does not collapse, dyadic-class pinning retains a positive crossover deficit,
and excluding deep residue neighborhoods would also encounter the trivial
cycle.  The result is a trilemma/no-go, not a CARRY kill.

**Clause-level reconciliation.** L566's superseded statement quoted all three
clauses of the trilemma and carried the L343 non-transfer fence in the same
sentence.  That statement was refuted as stated by batch fresh-context
verification, whose defect record finds that L540--L542 do not warrant the
entropy and pin-ceiling theorems it consumed; L566's re-scoped statement no
longer quotes the trilemma.  This claim files that named input.  The nearby
constants in L341 are not duplicates: L341(v)'s \(1.50658\) is its Chernoff
drift entropy, while
\(1.5056439\) here is the trilemma's CARRY-language entropy.  The exact deficit
display is repeated deliberately because it is a clause of the quoted input
and one of the scalar displays that survive on L566.

**Sign-site.** Clause (c) is the sign-site: \(t(x)=v_2(x+1)\) is unbounded on
the exact ramp \(x=2^k-1\to-1\) in \(\mathbb Z_2\).  Its smallest value occurs
at the odd point \(1\) of the trivial \(T\)-cycle (and at every odd
\(x\equiv1\pmod 4\)), so every ceiling window \(W_B\), \(B\ge1\), contains
that point.  Clause (b)'s positive deficit is the
carry entropy left after pricing this \(+1\)-fed depth information.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter places this
trilemma on L566's bounded-depth SAT branch, where it fences window-only
instruments]].

**Standing and provenance.** Open: on 2026-10-07 the row was set to open,
because the tree holds its statement and no proof of it.  The statement is
quoted from L566's superseded statement, which recorded the trilemma at
author-recorded standing; the constructive entropy witness of clause (a) and
the pin-ceiling lemma of clause (b) are not present here, and L566's batch
verification names that absence among its defects.  What the tree does verify
is recorded without inflating it: clause (c), that the trivial cycle's odd
point has \(t(1)=1\) and lies in every \(W_B\), \(B\ge1\), and the exact
enclosure \(0.0849625\le\log_2 3-3/2<0.0849626\) of the deficit value named in
(b), both certified by `evidence/main.py`; neither is the trilemma.
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]] supplies the face
vocabulary; L343 is cited only as the object of the non-transfer fence.  No
warrant is inferred from the fact that L566 once quoted the trilemma.

**How to verify.** The SAT parenthesis of L566's superseded statement, the
quoted source of the three clauses and fence, survives only in the repository
history; L566's current card does not carry it.  Run
`python3 evidence/main.py --quick` for exact certificates
\[
  9>8,\qquad
  3^{80000}\ge2^{126797},\qquad
  3^{5000000}<2^{7924813},
\]
which prove \(0.0849625\le\log_2 3-3/2<0.0849626\).  The same leg checks
\(t(2^k-1)=k\), \(T(1)=2\), \(T(2)=1\), and \(t(1)=1\).  It treats
\(h_\infty=1.5056439\) as a named quoted constant and does not reconstruct
the entropy witness.

**What this claim does NOT assert.** It does not prove the zero-entropy
counterconstruction, the pin-ceiling lemma, or any orbit classification.
Containing the trivial cycle does not show that a hypothetical divergent orbit
visits it; it shows why membership in a depth ceiling is not itself a
divergence separator.  The fence concerns transfer of L343's suffix mechanism
to the CARRY face, not the validity of L343 on the DIV face.

## Roadmap

- [x] Clause (c), \(t(1)=1\) so the trivial cycle's odd point lies in every
  \(W_B\), and the exact enclosure \(0.0849625\le\log_2 3-3/2<0.0849626\)
  of the deficit value are certified in-tree by `evidence/main.py`.
- [ ] Clauses (a) and (b), the entropy construction at \(h_\infty=1.5056439\)
  and the pin-ceiling lemma, are open: no proof of either is filed in this
  repository.

**Next:**

1. Reconstruct the entropy witness and pin-ceiling quantifiers before using
   either as a theorem of this tree.
2. Audit any proposed SAT-window separator against all three clauses at once;
   evading only one arm does not evade the trilemma.
