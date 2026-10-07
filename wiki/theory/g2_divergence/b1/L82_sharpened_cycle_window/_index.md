---
name: theory/g2_divergence/b1/L82_sharpened_cycle_window
desc: |
  L82 (sharpened cycle-pinning window, map C): every nontrivial
  C-cycle has odd-letter density in [log2/(log6 + 1/(3V)),
  log2/log6), V = 2^68 -- strictly narrower than L10(d)'s window,
  the strictness certified by the integer inequality 4 < 6. A free
  consequence of L10's density window and cycle pinning over the L9
  floor: the two lower edges cross, and the crossing is exact.
  Proved.
tags: []
sources: []
id: L82
statement: |
  Conventions: C is the charter map (C(n) = n/2 for even n,
  C(n) = 3n + 1 for odd n); a nontrivial C-cycle is a periodic
  C-orbit on Z_{>=1} not containing 1, with a odd values, e even
  values, period p = a + e, and odd-letter density a/p; V = 2^68 is
  the verified convergence floor of L9 (every n <= V reaches 1 under
  C). THEOREM (sharpened cycle-pinning window): every nontrivial
  C-cycle has odd-letter density in the half-open window
  [log2/(log6 + 1/(3V)), log2/log6), and this window is strictly
  narrower than L10(d)'s window
  [log2/log6 - 1/(6V log6), log2/log6): the two windows share the
  upper edge, and with eps = 1/(3V), X = log2/(log6 + eps) (this
  window's lower edge), Y = log2/log6 - eps/(2 log6) (L10(d)'s
  lower edge at floor W = V), the gap is exactly
  X - Y = (eps/log6) (1/2 - log2/(log6 + eps)), positive because
  log6 + eps > log6 > 2 log2 -- positivity certified by the integer
  inequality 4 < 6. [map: C; V = 2^68 per L9]
status: proved
tier: 0
depends_on:
  - L9
  - L10
created: 2026-07-24T06:20:00Z
updated: 2026-10-07T20:17:55Z
---

# theory/g2_divergence/b1/L82_sharpened_cycle_window

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L82_sharpened_cycle_window/_proof|_proof]]: Proof of L82 (sharpened cycle-pinning window): both edges from
L10's clauses over the L9 floor -- the upper edge is L10(d)'s
pinning, the lower edge prices the exact cycle identity with
log(1 + x) <= x -- plus the crossing identity showing the lower
edge sits strictly above L10(d)'s, certified by 4 < 6.

[[theory/g2_divergence/b1/L82_sharpened_cycle_window/evidence/_index|evidence/]]: Machine evidence for L82: the crossing identity as a rational
function identity on an exact grid, the 4 < 6 positivity
certificate, certified rational brackets on both window edges
(series with explicit tail bounds; Y < X < U with the proved gap
and width orders), and sign-specificity controls on the known
3n-1 cycles and the trivial cycle -- all exact arithmetic.

***

**Significance.** [[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]]
pins nontrivial-cycle odd densities twice, by two different
mechanisms: part (d) prices the cycle identity
2^e = 3^a prod(1 + 1/(3v)) over the floor and lands in
[log2/log6 - 1/(6V log6), log2/log6); part (c) prices arbitrary
B-orbit prefixes and gives a liminf lower bound
log2/(log6 + 1/(3V)). A cycle is itself a B-orbit whose density is
the LIMIT of its prefix densities, so both mechanisms bite at once
-- and the (c) edge sits strictly above the (d) edge. This claim
records the combined window: the intersection is nonempty (the
mechanisms cohere rather than refute each other) and strictly
narrower than (d)'s window alone, at zero new input. The strictness
reduces to one integer inequality, 4 < 6.

**The two edges cross exactly.** With eps = 1/(3V),
X = log2/(log6 + eps) and Y = log2/log6 - eps/(2 log6):

X - Y = (eps/log6) (1/2 - log2/(log6 + eps)),

an exact algebraic identity, and the bracket is positive iff
log6 + eps > 2 log2 = log4, which holds already without eps because
4 < 6. So X > Y always, for every V > 0, and the sharpening is
strict but small: the gap is eps/log6 times a bracket of about
0.113, with eps = 1/(3V) ~ 2^{-69.6}, so X - Y ~ 2^{-73.6}.

**Scope honesty.** Like L10(d), this window excludes no cycle by
itself -- it constrains what any nontrivial cycle must look like
(odd density within ~2^{-70} below log2/log6, now from both sides
at the sharper left edge). The sharpening is 3n+1-specific through
the sign of the +1/(3v) corrections: on 3n-1 the same identity
carries (1 - 1/(3v)) factors and pushes cycle densities strictly
ABOVE log2/log6, where real nontrivial cycles live (witnesses in
the evidence). The claim consumes
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] (b),(c) for the
floor (every nontrivial-cycle value exceeds V) and
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]]
(b),(c),(d) for the drift identity, the density window, and the
cycle pinning.

**How to verify.** [_proof.md](_proof.md) derives both edges from
L10's clauses over the L9 floor and proves the crossing identity;
it is short and self-contained given those inputs.
`evidence/main.py` machine-checks the exact algebra: the crossing
identity as a polynomial identity in formal symbols (log2, log6,
eps), the positivity certificate reduced to integers, certified
rational brackets on both edges (series with explicit tail bounds,
bracket widths below 2^{-100}; X - Y > 2^{-74} certified), and the
sign-specificity controls (the exact cycle identity and the
density-above-edge certificates 6^a > 2^p on the known 3n-1 cycles;
the trivial 3n+1 cycle sits below the window, consistent with the
V-floor). Exact integer/rational arithmetic throughout; both modes
run in under a second.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter is
the claim's area home: L82 sits in its bad-set lane as the combined
two-mechanism window on nontrivial-cycle odd density]].

**Standing.** Proved: the derivation in [_proof.md](_proof.md) is
complete given L9 and L10. The window statement keeps the row's
half-open form [X, log2/log6); the identity route in the proof in
fact gives the OPEN interval (X, log2/log6) -- the closed left edge
is the weaker committed form, kept for row fidelity. Recorded by
its author (tier 0); awaiting independent verification.

## Roadmap

The delivered window (both edges, the exact crossing identity, both
evidence modes green) is folded into the standing prose. Open:

- [ ] Tier 0 -- needs independent fresh-context adversarial
  verification before any other work consumes the window.

**Next:**

1. Fund the verification pass: the claim is a free consequence of L9
   and L10, so the audit surface is the crossing identity and the
   edge derivations, both short.
