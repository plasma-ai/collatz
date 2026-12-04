---
name: theory/models_computation/L12015_zero_overlap_binary_coding/_proof
title: "Zero-overlap tails with exponentially many binary prefixes \u2014 argument"
desc: "For beta=243/128 a real-tail subsystem avoids the branch overlap while supporting exponentially many binary prefixes; ordinary integrality is not supplied."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Zero-overlap tails with exponentially many binary prefixes — argument

***

**Standing: author-recorded, tier 0.** This is a counterexample to a proposed real-dynamics premise, not to native integer exclusion.

For an infinite binary word put D_k=(beta-1)sum_{m>=1}b_{k+m-1}beta^(-m).
These tails lie in [0,1] and satisfy D_{k+1}=beta D_k-(beta-1)b_k.
For beta=243/128 the branch overlap is I=[115/243,128/243]. Take any
infinite word avoiding 000 and 111. If its leading digit is 0, group the
following digits into triples. Each triple has at most two 1s, so its
weighted contribution is bounded by 110. Its normalized tail obeys

    D<=M=(beta^2-1)/(beta^3-1)=47488/106537<115/243.

The gap is 712171/25888491. Complementation gives D>=1-M>128/243 for
a leading 1. Every tail therefore avoids I entirely. Outside I the digit
is forced, so this coding is injective on the constructed set.

Arbitrary concatenations of 01 and 10 avoid both forbidden triples and
give 2^m distinct prefixes of length 2m, including arbitrary aperiodic
choices. Their combinatorial entropy is at least (log 2)/2 per digit,
although their overlap-visit density is zero. Thus zero overlap alone
does not give rotation/Sturmian coding. Additional ordinary-integrality
restrictions would require a new argument.

As a native finite first test, 01100110 has GE u-source
65703641975635474 and endpoint 11085617126780166788 after eight actual
steps 128u'=243u+106+b. The whole path is in the retained evidence assets.
This is not one positive integer realizing one of the infinite words.

The positive-overlap-density counting proposal remains **open**: counts
of surviving residue classes do not contradict existence of one fixed
ordinary source. No integer exclusion or switch-uniform floor follows.
Its unresolved ordinary-integrality input is separate from the real construction.
