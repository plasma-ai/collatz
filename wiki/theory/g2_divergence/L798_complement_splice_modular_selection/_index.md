---
name: theory/g2_divergence/L798_complement_splice_modular_selection
desc: |
  L798: an uncountable class AC of aperiodic complement-spliced sources
  has explicit height-one modular Padé witnesses at unbounded unshifted
  levels. Its pair-balanced germs have finite collision excess and lie
  outside QP and TW; its sources are not Thue-Morse or paperfolding tails.
  Proved, tier 1. Independent review and a separate PASS grade cover
  the literal construction and the direct AC/SM exclusion.
tags: []
sources: []
id: L798
statement: |
  Put b = 1^1 0 1^2 0 1^3 0 ... and start a binary word with
  W_0 = b[0:64]. At stage m let P_m be the length already written,
  L_m = ceil(P_m/2) + 1, and append C_m, the complement of the last
  L_m letters already written. Append W_m, the next 2P_m unused
  letters of b after those used by the earlier W blocks. In W_m one
  may either make no change or flip the middle letter (the earlier
  middle letter when the length is even) of the first complete 1-run
  of length at least 21 wholly contained in its first P_m letters;
  if no such run exists, make no change. Later C blocks copy the
  actual letters, including any flip. Let AC be the set of infinite
  words obtained by these choices. This construction is well-defined;
  every copied tail lies wholly in the preceding W block. For
  xi in AC put a_j = (-1)^(xi_j), F(X) = sum_{j>=0} a_j X^j,
  r_m = floor(P_m/2), and Q_m(X) = 1 + X^(L_m). Then r_m tends to
  infinity, deg Q_m <= 2r_m, ||Q_m||_infinity = 1, Q_m(1) = 2, and
  [Q_m F]_j = 0 for every 2r_m+1 <= j <= 3r_m. Thus Q_m belongs to
  the integer kernel Lambda_(r_m) of M_(r_m)[j,k] = a_(j-k),
  j = 2r_m+1,...,3r_m and k = 0,...,2r_m, and its coordinate sum
  is nonzero modulo both 5 and 23. AC is uncountable and all its
  words are aperiodic. For d_(2j) = 2+xi_j, d_(2j+1) = 3-xi_j,
  N_t = sum_{i<t}(d_i+1), and D_t = sum_{i<t}d_i, the collision
  excess sup{N_(t+M)-D_t log_2(3): 0<=s<t, M>=1,
  d[s:s+M]=d[t:t+M]} is finite. Both symbols of xi have positive
  upper density, and xi has no occurrence of b[0:55] starting at
  position 64 or later. Consequently its germ is outside the QP
  and TW classes of the steady-drift return lead. No xi in AC is
  eventually a shift of Thue-Morse, paperfolding, or their complements.
status: proved
tier: 1
lean: Collatz.L798.claim
depends_on: []
created: 2026-10-20T02:30:00Z
updated: 2026-12-04T02:58:42Z
---

# theory/g2_divergence/L798_complement_splice_modular_selection

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L798_complement_splice_modular_selection/_proof|_proof]]: Proof of L798: complementary copies cover the entire unshifted Padé
order window, while disjoint underlying quadratic-gap intervals keep
every agreement run sublinear in its position. Isolated flip choices
give uncountably many sources and preserve the placement exclusions.

[[theory/g2_divergence/L798_complement_splice_modular_selection/evidence/_index|evidence/]]: Exact finite evidence and independently examined proof subjects for the complement-splice modular selection construction.

***

**Significance.** This supplies the infinite modular-selection alternative
of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|Theorem SM(a)]]
on the exact named class AC. The witnesses use the original source, with
no shifting cost, no unproved height estimate, and no requirement that the
selected levels be full or be Berlekamp--Massey jump levels. The selection
does not route through equal factors of the depth word: every AC germ has
finite collision excess. It enlarges the union of the named exclusions,
without containing all sources or the steering counterfamily.

**How to verify.** [_proof.md](_proof.md) proves the construction, selection,
and placement. The executable checks are in the associated
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/complement_splice_selection/_index|research product]],
whose evidence independently reconstructs the splice positions and checks
the resulting kernel equations, boundary cases, and placement on finite
prefixes. Those finite checks corroborate the proof; they are not the
source of its infinite quantifiers.

**Current standing.** Proved, tier 1. The
[whole-conclusion independent review](evidence/verify/report.md) examined
the literal construction and every stated consequence, together with the
direct AC/SM positive-realizer exclusion, on 2026-10-20; its verdict was
**refutation-failed**. A separate [independent grade](evidence/verify/grade.md)
passed those exact scopes. The reviewer and grader were distinct, each
using gpt-6-astra in a fresh context, separate from authorship.
The [filing account](evidence/verify/_index.md) retains their exact subjects,
keepers and custody limitation: the historical assertion that the original
delivery contained `uv.lock` is rejected, and its exact reconstruction
remains separately labeled. Project mathematics is credited to Plasma AI.

The declaration named in the `lean:` field, `Collatz.L798.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier rests on the review and grade recorded above.

The combinatorial claim consumes no project theorem. The direct AC/SM
composition does not consume L797. The separate irrationality implication
was graded conditional on L797(c); L797 was accepted first on 2026-10-20
at tier 1, covering that unchanged antecedent. This records the resulting
composition in dependency order, without changing the historical grade.
No universal kernel-height theorem, all-aperiodic-source exclusion, P5,
rung (ii), or L528 is certified.

## Roadmap

The construction, selection and direct AC/SM exclusion have been
independently examined at the scope in the
[verification account](evidence/verify/_index.md). The separate
irrationality implication uses L797(c), accepted before its application.
The general height gap remains on the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus sketch]].
