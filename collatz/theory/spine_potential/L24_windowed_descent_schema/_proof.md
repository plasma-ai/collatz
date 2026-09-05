---
name: theory/spine_potential/L24_windowed_descent_schema/_proof
desc: |
  Proof of L24 (windowed descent schema) by minimal counterexample
  over the well-founded potential order.
tags: []
sources: []
created: 2026-07-23T11:43:30Z
updated: 2026-07-24T21:55:27Z
---

# theory/spine_potential/L24_windowed_descent_schema/_proof

***

**Claim.** Let S be a set, F : S -> S a map, t in S a target, (W, <) a
well-founded strict partial order, Phi : S \ {t} -> W, and
m : S \ {t} -> Z_{>=1}. Suppose that for every n in S \ {t} at least one of
the following holds:

- (a) t is among F(n), F^2(n), ..., F^{m(n)}(n); or
- (b) F^{m(n)}(n) != t and Phi(F^{m(n)}(n)) < Phi(n).

Then for every n in S there is a k >= 0 with F^k(n) = t.

**Proof.** Let S_bad = { n in S : F^k(n) != t for all k >= 0 } and suppose
S_bad is nonempty. Note t is not in S_bad, since F^0(t) = t.

The image Phi(S_bad) is a nonempty subset of W (S_bad avoids t, so Phi is
defined on it), so by well-foundedness it has a minimal element w: no element
of Phi(S_bad) lies strictly below w. Choose n in S_bad with Phi(n) = w. Since
n != t, the hypothesis applies at n.

Case (a) would place t on the orbit of n, contradicting n in S_bad. So case
(b) holds: n' := F^{m(n)}(n) satisfies n' != t and Phi(n') < Phi(n) = w.

The orbit of n' is a tail of the orbit of n: if F^j(n') = t for some j, then
F^{m(n)+j}(n) = t, contradicting n in S_bad. Hence n' is in S_bad, and
Phi(n') is an element of Phi(S_bad) strictly below w -- contradicting the
minimality of w.

So S_bad is empty: every orbit reaches t. QED.

## Remarks

1. The argument uses only that nonempty subsets of W have minimal elements --
   well-founded suffices; no well-ordering, no totality of <, and no
   transitivity either: the statement's "strict partial order" is stronger
   than what the proof consumes, and a bare well-founded relation (the
   kernel-level `WellFounded`) supports the identical argument. The
   statement is kept in its filed form; a formalization is free to take
   the weaker hypothesis.
2. The induction is a minimal-element argument over W and never presupposes
   that any orbit terminates; no density or averaging appears anywhere.
3. The converse (every-orbit-reaches-t implies a witness (W, Phi, m)) is
   immediate with W = N, Phi = steps-to-target, m = 1; see the honesty note
   in [the claim page](_index.md).
4. Condition (b) also weakens at zero cost: the proof only needs SOME
   iterate F^j(n), 1 <= j <= m(n), with F^i(n) != t for 1 <= i <= j and
   Phi(F^j(n)) < Phi(n) -- descent anywhere in the window, not at its
   endpoint (the tail argument runs from that j unchanged). Both this and
   the bare-relation weakening of Remark 1 are machine-checked in
   `evidence/main.py`, which finds no small counterexample to either
   variant at its search ranges.
