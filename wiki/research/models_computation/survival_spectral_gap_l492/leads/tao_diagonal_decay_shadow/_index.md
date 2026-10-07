---
name: research/models_computation/survival_spectral_gap_l492/leads/tao_diagonal_decay_shadow
desc: |-
  Open lead (literature): the reopened_spectral_program door's
  live-tree sub-Markov operator is exactly the recursion of Lemma
  1.12 of Tao (arXiv:1909.03562), and Proposition 1.17 proves
  superpolynomial characteristic-function decay for its n-step law
  in the diagonal regime conductor = steps -- a published partial
  shadow for the door's gap(j) kill test: a certified collapse
  localizes against the diagonal decay, a certified hold extends a
  published regime. Tier-0 context.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T20:06:52Z
---

# research/models_computation/survival_spectral_gap_l492/leads/tao_diagonal_decay_shadow

[[research/models_computation/survival_spectral_gap_l492/leads/_index|..]]

***

**Status: open.** Author-recorded navigation; the literature values
are tier-0 context, and nothing here asserts standing.

**The observation.**
[[research/models_computation/survival_spectral_gap_l492/doors/reopened_spectral_program/_index|The
reopened_spectral_program door proposes certified enclosures of uniform
k-step character-sum contraction restricted to conductors
3^j <= 3^12 on the live-tree sub-Markov operator, with a kill-test
ordering under which a decaying gap(j) trend kills the theorem
face]], and [[../library/tao_2019_almost_all_orbits/_index|the analytic shelf's
Tao card records that this door pursues Tao-adjacent character-sum
contraction without citing the paper]]. The citation is exact, not
adjacent. In Terence Tao, *Almost all orbits of the Collatz map
attain almost bounded values*, Forum of Mathematics, Pi 10 (2022),
e12 (arXiv:1909.03562;
[[../library/tao_2019_almost_all_orbits/tao_2019_almost_all_orbits.pdf|the held
source on the analytic shelf]]), Lemma 1.12's recursive formula for
the Syracuse random variables,

    P(Syrac(Z/3^{n+1}Z) = x)
      = sum over a >= 1 with 2^a x = 1 mod 3 of
        2^{-a} P(Syrac(Z/3^nZ) = (2^a x - 1)/3),

IS the transition operator the door targets -- the move
x -> (3x+1)/2^a carrying weight 2^{-a}, which Remark 1.13 reads as a
Markov process on Z_3 -- and Proposition 1.17 proves superpolynomial
characteristic-function decay for its n-step law along the diagonal
regime conductor = steps (n = j), uniform in frequency. Convention
caution per the shelf card: the paper's Col and Syrac conventions
are distinct from the corpus's T and the shortcut family -- pin
before quoting.

**Where it points.** The door's two stacked conjectures acquire a
published partial shadow, and both branches of its kill test now
read against a named theorem instead of floating free. A certified
gap(j) collapse through j = 12 must be localized against Prop 1.17's
diagonal decay -- isolating fixed-conductor uniformity (j held while
k grows) as the failing quantifier, since the diagonal regime is
what print already delivers. A certified holding gap extends a
published theorem's regime, which sharpens the door's own success
criterion: the citable artifact it names -- a certified counting
exponent beyond the literature record -- is measured against the
x^0.84 density lower bound of Krasikov-Lagarias
([[../library/krasikov_lagarias_2003_bounds_difference_inequalities/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|the
held source, whose shelf card records the x^0.84 predecessor bound as
its Theorem 6.1]]), the literature exponent
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83 imports
statement-grade as the divergence-side size floor]]. That is the
G2' chain: the door's value channel, capped by its own riders at a
counting exponent below one, feeds the divergence-side survival-line
and counting programs.

**What it rests on.** Corpus side: the door's first-increment and
kill-test prose, and the analytic shelf's Tao card, both quoted as
they stand. Literature side, tier-0 context: the paper cited above
in full -- Lemma 1.12 (recursive formula for the Syracuse random
variables), Remark 1.13 (the Markov-process reading on Z_3), and
Proposition 1.17 (superpolynomial characteristic-function decay in
the diagonal regime).

**Fence.** Prop 1.17's diagonal regime is NOT the door's conjectured
fixed-conductor uniformity: the two stacked conjectures (uniform
gap + bridging lemma) remain exactly as unsupported as the door
records, and nothing here reorders the kill-test-first discipline
or lifts the value-channel cap. The literature carries no standing
in this
tree, and nothing here changes the status, tier, or statement of
this claim or any other.

**What would upgrade it.** File a one-page bridge note identifying
the door's sub-Markov operator with Lemma 1.12's recursion
restricted to the live tree (units mod 3^j), and pin Prop 1.17's
diagonal-regime statement -- exact quantifiers, exact conventions --
beside the kill-test protocol before the certified enclosure run:
the same pin-before-load-bearing-use discipline
[[research/g2_divergence/b2/tao_consumption_map_l434/doors/character_sum_import/_index|L434's
character_sum_import door mandates for this paper's character-sum
quantifiers on the divergence side]]. The bridge note filed and the
pin recorded would turn this observation into a developed route.
