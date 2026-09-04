---
name: library/dynamics/matrix_cocycles
desc: |
  Matrix cocycles and the joint spectral radius: the
  Hare-Morris-Sidorov-Theys explicit counterexample to the
  Lagarias-Wang finiteness conjecture, with maximal growth along
  Sturmian words, and Jenkinson's survey of ergodic optimization
  (maximizing measures, subactions, the Mane-Conze-Guivarc'h lemma).
tags: []
sources: []
created: 2026-07-25T02:24:57Z
updated: 2026-09-04T06:53:36Z
---

# library/dynamics/matrix_cocycles

[[library/dynamics/_index|..]]

[[library/dynamics/matrix_cocycles/damanik_lenz_2004_uniform_ergodic_theorem.pdf|damanik_lenz_2004_uniform_ergodic_theorem.pdf]]:
Damanik-Lenz (2004): under Boshernitzan's condition (all Sturmian subshifts),
every locally constant SL(2,R) cocycle is uniform — Lyapunov exponents exist as
genuine uniform limits.

[[library/dynamics/matrix_cocycles/hare_morris_sidorov_theys_2011_finiteness_counterexample.pdf|hare_morris_sidorov_theys_2011_finiteness_counterexample.pdf]]:
Hare-Morris-Sidorov-Theys (2011): the first explicit counterexample to the
Lagarias-Wang finiteness conjecture.

[[library/dynamics/matrix_cocycles/jenkinson_2019_ergodic_optimization.pdf|jenkinson_2019_ergodic_optimization.pdf]]:
Jenkinson (2019): survey of ergodic optimization -- maximizing measures,
subactions, and the Mane-Conze-Guivarc'h coboundary lemma.

[[library/dynamics/matrix_cocycles/morris_2011_mather_sets_jsr.pdf|morris_2011_mather_sets_jsr.pdf]]:
Morris (2011): Mather sets for sequences of matrices — the ergodic-optimization
structure theory of maximal-growth products and joint spectral radii.

***

## Card catalog

### hare_morris_sidorov_theys_2011_finiteness_counterexample.pdf

Kevin G. Hare, Ian D. Morris, Nikita Sidorov, and Jacques Theys, *An explicit
counterexample to the Lagarias-Wang finiteness conjecture*, arXiv:1006.2117v2
(2010; published Adv. Math. 226 (2011) 4667-4701; 27 pp.). Gives the first
completely explicit pair of 2x2 matrices whose joint spectral radius is attained
by no periodic product: an explicit value of the parameter alpha for which the
maximal growth rate of long products is achieved only along aperiodic (Sturmian)
driving words, with the continued-fraction machinery that locates them. The
exact shape of the survival cocycle's sup question -- whether periodic
CF-convergent rates exhaust the aperiodic sup -- feeding
[[models_computation/L494_cf_spectral_family/_index|L494's CF-convergent
spectral family, the periodic-rig rates in question]],
[[models_computation/L495_truncated_spectral_ladder/doors/close_the_sup/_index|L495's
dormant close-the-sup door, the program that would decide it]], and
[[models_computation/L47_survival_sturmian_cocycle/doors/exact_rate/_index|L47's
exact-rate door, where the question lives]] — held inputs to those programs, not
grounding any consumes yet.

Read status: unread — no consumer; the finiteness-counterexample theorem (the explicit alpha whose maximal growth is attained only along Sturmian words) is held as an input to L494's pin-the-aperiodic-rate door, L495's close-the-sup door, and L47's exact-rate door, none of which consume it; nothing in the tree records a read of its statement against the text.

### jenkinson_2019_ergodic_optimization.pdf

Oliver Jenkinson, *Ergodic optimization in dynamical systems*,
arXiv:1712.02307v1 (2017; published Ergodic Theory Dynam. Systems 39 (2019)
2593-2618; 26 pp.). Survey of ergodic optimization: maximizing orbits and
invariant measures, maximum ergodic averages, subactions and the
Mane-Conze-Guivarc'h lemma, typical periodic optimization. Pays three spine
fronts at once, all prospective -- named tooling, consumed nowhere yet: the LP
hook composing [[spine_potential/L142_syracuse_wedge_price/_index|L142's wedge
price]] with [[spine_potential/L112_germ_channel_lockin/_index|L112's episode
budget]], the LP kill probe over Markov measures with drift >= 0 carried by
[[spine_potential/L529_no_divergent_orbit/doors/derandomization_transfer/_index|L529's
derandomization-transfer door]], and
[[spine_potential/L143_negation_mirror_transfer/doors/component_level_blindness/_index|L143's
component-level-blindness door, which names a coboundary-style annihilation
argument as the machinery its component calculus needs -- the
subaction / Mane-Conze-Guivarc'h toolkit this survey carries]].

Read status: unread — no consumer; the subaction / Mane-Conze-Guivarc'h toolkit and the maximizing-measure LP frame are named as prospective tooling for L142 + L112's LP hook, L529's derandomization-transfer door, and L143's component-level-blindness door, none of which consume a statement of the survey; nothing in the tree records a read of any of its statements against the text.

### damanik_lenz_2004_uniform_ergodic_theorem.pdf

David Damanik and Daniel Lenz, *A Condition of Boshernitzan and Uniform
Convergence in the Multiplicative Ergodic Theorem*, arXiv:math/0403190v1 (2004;
published Duke Math. J. 133 (2006) 95-123; 38 pp.). On a minimal aperiodic
subshift satisfying Boshernitzan's condition — a class containing every Sturmian
subshift — every locally constant SL(2,R)-valued cocycle is uniform: the
Lyapunov exponent exists as a uniform limit over all points. The
uniform-convergence input for
[[models_computation/L498_m3_survival_upper_bound/doors/limit_existence/_index|L498's
limit-existence door, which holds it unconsumed]] and names Sturmian-specific
uniformity arguments as the plausible patch for exactly this upgrade -- that the
survival cocycle's rate over its Sturmian driving word exists as a genuine
limit, not merely a lim sup. The fit is not verbatim: this theorem covers
locally constant SL(2,R) cocycles, while the door's cocycle is a nonnegative
counting pair.

Read status: unread — no consumer; the uniform-cocycle theorem (locally constant SL(2,R) cocycles over Boshernitzan subshifts have uniform Lyapunov exponents) is held as the uniform-convergence input to L498's limit-existence door, which does not consume it and whose cocycle (a nonnegative counting pair) the theorem does not cover verbatim; nothing in the tree records a read of its statement against the text.

### morris_2011_mather_sets_jsr.pdf

Ian D. Morris, *Mather sets for sequences of matrices and applications
to the study of joint spectral radii*, arXiv:1109.4615v1 (2011;
published Proc. Lond. Math. Soc. 107 (2013) 121-150; 31 pp.). Builds
an ergodic-optimization structure theory for the sequences of matrices
whose products grow at the maximal exponential rate — Mather sets for
the joint spectral radius, transplanting Mane-Conze-Guivarc'h ideas to
matrix cocycles. The prospective ergodic-optimization frame for
deciding whether periodic CF-convergent rates exhaust the aperiodic
sup:
[[models_computation/L47_survival_sturmian_cocycle/doors/exact_rate/_index|L47's
exact-rate door]] and
[[models_computation/L492_survival_spectral_gap/_index|L492's
survival spectral gap]], companion to
[[models_computation/L495_truncated_spectral_ladder/_index|L495's
truncated spectral ladder]] — held inputs, unconsumed by those
pages' proofs.

Read status: unread — no consumer; the Mather-set structure theory for maximal-growth matrix products is held as the prospective ergodic-optimization frame for L47's exact-rate door, L492's survival spectral gap, and L495's close-the-sup door, none of which consume a statement of the paper; nothing in the tree records a read of any of its statements against the text.
