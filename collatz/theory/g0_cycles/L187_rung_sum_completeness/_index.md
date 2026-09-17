---
name: theory/g0_cycles/L187_rung_sum_completeness
desc: |
  L187 (rung-sum completeness): below the bar eps* = beta_18 +
  beta_21 of the log2-3 convergent ladder, every b in [1, q_22) with
  margin delta(b) < eps* is exactly c_19 q_19 + c_21 q_21 with the
  margin exactly additive, and conversely -- the sub-eps* hit set IS
  the 159 admissible pairs. Sharp: q_21 - q_18 attains eps* exactly,
  so the bar cannot be raised at all. Proved; margin convention
  delta(x) = ceil(x theta) - x theta, theta = log2 3.
tags: []
sources: []
id: L187
statement: |
  Let theta = log2 3 with continued-fraction terms a_j, convergents
  p_j/q_j, beta_j = |q_j theta - p_j|, and margin convention
  delta(x) = ceil(x theta) - x theta. Set eps* = beta_18 + beta_21
  (certified eps* > 2.44e-9). For every b in [1, q_22) with
  delta(b) < eps*: b = c_19 q_19 + c_21 q_21 with 0 <= c_19 <= a_20
  = 15, 0 <= c_21 <= a_22 = 9, (c_19, c_21) != (0, 0), and the margin
  is exactly additive: delta(b) = c_19 beta_19 + c_21 beta_21,
  equivalently the integer identity ceil(b theta) = c_19 p_19 +
  c_21 p_21. Conversely every such pair with beta-sum < 1 realizes
  exactly that margin, so below any bar <= eps* the hit set is
  exactly the admissible-pair set below the bar. Sharpness: the
  threshold cannot be raised at all -- b = q_21 - q_18 = q_17 + q_20
  (support {17, 20}) attains delta = eps* exactly, and strict <
  excludes it.
status: proved
tier: 1
depends_on: []
created: 2026-07-23T16:21:07Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L187_rung_sum_completeness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L187_rung_sum_completeness/_proof|_proof]]: Proof of L187: window lemma (wrap branch dies against
max E = beta_1 - beta_22 < 1/2), parity and depth forcing of the
anchor into {19, 21} by telescoped stack bounds, additivity, the
converse, and the exact sharpness witness q_21 - q_18.

[[theory/g0_cycles/L187_rung_sum_completeness/evidence/_index|evidence/]]: Machine evidence for L187: exact certified recomputation of the
log2-3 convergent ladder and the four numeric legs, the sharpness
witness as an integer identity, and a complete adjacency-aware
branch-and-bound enumeration of all sub-eps* hits in [1, q_22)
confirming exactly the 159 admissible pairs, cross-checked against
a direct scan and a widened-bar mutation.

***

**Significance.** The powers 2^n and 3^k interlace, and the rungs where 2^n
barely clears 3^k -- small delta(k) = ceil(k theta) - k theta -- are exactly
where a cycle of the charter map could balance its books: for a rung word at
(n, k), delta(k) < eps iff D = 2^n - 3^k < 3^k (2^eps - 1). Any argument that
enumerates near-collisions below a bar therefore needs a *completeness*
theorem: a certified description of every b below the bar, not just a search
transcript. This claim is that theorem at the instance governing
b < q_22 = 65,470,613,321: below eps* the hit set is a 159-element lattice
rectangle {c_19 q_19 + c_21 q_21}, closed under an exactly additive margin.
Any downstream enumeration whose bars sit below eps* (the silent-regime
shortlists of the ladder program) is complete by this claim rather than by
exhaustion of a 6.5e10 range. The general-cap parametrization of the same
phenomenon -- with the warning that the pure-odd support here is a
continued-fraction coincidence of this instance -- is
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188]], whose support
theorem at (mLo, Mc) = (19, 22) re-proves this claim and sharpens its
original "within one rung" sharpness note to exact attainment.

**Classical input.** Ostrowski numeration
([[library/ostrowski_1922_hamburg/_index|Ostrowski 1922 (card unread; statement read in Allouche-Shallit Theorem 3.9.1)]];
Rockett-Szuesz, *Continued Fractions*;
[[library/allouche_shallit_2003_automatic_sequences/allouche_shallit_2003_automatic_sequences.pdf|Allouche-Shallit
ch. 3, the held citation base for exactly these expansion and carry rules]]):
unique digit expansions b = sum_j c_j q_j with 0 <= c_0 <= a_1 - 1,
0 <= c_j <= a_{j+1}, and c_j = a_{j+1} forcing c_{j-1} = 0, together with
E(b) = b theta - sum_j c_j p_j = sum_j c_j (-1)^j beta_j and the recurrence
beta_{j+1} = beta_{j-1} - a_{j+1} beta_j. Everything else is elementary
manipulation plus four certified numeric facts: the continued-fraction tail
(a_19..a_23) = (1, 15, 1, 9, 2), the sign alternation of q_j theta - p_j,
eps* > 2.44e-9, and the per-hit ceil identities. Reading limit recorded on
the Ostrowski card: Theorem 3.9.1 and the two carrier pages read contain the
digit conditions only; the identity for E(b) is its definition and the
recurrence is derived in [_proof.md](_proof.md) itself, so the carrier
covers the carry rules, not the expansion identity and recurrence.

**How to verify.** [_proof.md](_proof.md) is the complete argument: a
window lemma putting E(b) in (-eps*, 0) (the wrap branch dies against
max E = beta_1 - beta_22 < 1/2, not against the too-weak |E| < 1), parity
and depth forcing of the lowest nonzero digit into {19, 21} by telescoped
stack bounds, then additivity and the converse. `evidence/main.py`
recomputes the whole ladder exactly (certified log2-3 enclosures; every
comparison an integer power comparison at heart), checks the four numeric
legs and the sharpness witness as integer form identities, and -- the
heart -- re-enumerates ALL b in [1, q_22) with delta(b) < eps* by an exact
adjacency-aware branch-and-bound over the Ostrowski digit space,
independent of the proof's telescope argument, confirming the hit set is
exactly the 159 pairs. A direct exhaustive scan cross-checks the
enumerator at small caps, and a widened-bar mutation confirms the harness
can falsify.

**Standing.** Proved. The registry sharpness form (exact attainment at
q_21 - q_18) supersedes the weaker "within one rung of best possible"
sharpness of the original writeup, via the general floor theory of L188;
both the exact-attainment identity and the strict exclusion are checked in
evidence. The claim classifies above-side margins delta(b) < eps* on
b < q_22 only; nothing is asserted for larger b, for the below side, or
for bars above eps* -- at general caps the pure-odd hit-set shape fails,
see L188's even-site floors.
Holding at tier 1: an independent fresh-context refutation review --
an independent DP ladder reproducing the 159-pair hit set, a basis-strip
enumeration with no Ostrowski machinery reproducing it again, and the
exact sharpness witness re-verified -- failed to refute the claim. No record
of that verification (revision, scope, verdict) is retained in this
repository; the tier rests on this card's assertion until a record is filed
under `evidence/verify/` or the tier is revised.

**Provenance note.** Two old-corpus registry rows are absorbed by this
page's content: L124 (the silent-regime additive decomposition) and
the window-sweep leg of L123 (dense certified window sweeps; the rest
of L123 lands with [[theory/g0_cycles/L367_rc0_statement/_index|L367]]). The
old ids are retired, not refiled.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the Hercher-capstone stratum: the completeness theorem that
makes the silent-regime shortlist a classification rather than a
search transcript]].

## Roadmap

- [x] Proved, with the exact-attainment sharpness form; the evidence
  re-enumerates every sub-eps* hit in [1, q_22) independently of
  the proof's telescope argument.
- [x] Tier 1: an independent fresh-context refutation review
  survived (two independent enumerations reproduce the 159-pair hit
  set).
- [x]
  [[research/g0_cycles/rung_sum_completeness_l187/doors/raise_the_bar/_index|raise_the_bar]]
  walled -- the bar is exactly attained at q_21 - q_18 (L188's anchor floor
  F(17) at cap 22).

Closed -- nothing open; the instance is classified completely below
eps*, and general caps are
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188]]'s
territory.

## Research

Approaches and exploratory work concerning L187 are collected in
[[research/g0_cycles/rung_sum_completeness_l187/_index|its research collection]].
