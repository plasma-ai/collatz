---
name: theory/g2_divergence/pole_excursions/L4634_confined_negative_pole_transfer/_proof
title: "A confined negative pole window gives conditional full-depth transfer: proof"
desc: "Exact argument, integrality, controls and scope."
tags: []
sources: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# A confined negative pole window gives conditional full-depth transfer: proof

***

The exponents have the literal update specified in the statement. This makes the pole update exact. Fix an output-odd state $s\ge t$ and let its remaining odd run have length $L=d(y_s)$. Integrality forces the input bit to equal the pole's parity: the difference $x_s-c_s=206(y_s+1)/3^{J_s}$ is even. During output-odd steps the pole follows its own shortcut itinerary. Its binary agreement with the input drops by one per step, and at a pole $-1$,

$$d(x_{s+i})=L+1-i.$$

These facts also follow from L4625's exact shadow identity.

First suppose the pole's initial denominator has exponent $j\ge1$. Each odd step before clearing removes exactly one ternary denominator factor. Until the run ends or clearing occurs, the negative window gives

$$1-E\le |c_{s+i}|\le (1+S)\frac{3^{o_i}}{2^i},\qquad o_i\le j-1.$$

The upper estimate holds because $c<-1/3$ gives $|T(c)|\le(3/2)|c|$ on an odd branch. Hence

$$i\le (j-1)\log_2 3+\log_2\frac{1+S}{1-E}.$$

Apply this at the last uncleared output-odd state. Either the output run ends within $A$ steps or clearing occurs within $A$ steps. If the initial pole is an integer, use clearing time zero. This separate case is why $\max(1,jstar)$ is used.

After clearing, the confined integers belong to $\{-9,\ldots,-1\}$. Directly, $-2\to-1$, $-3\to-4\to-2\to-1$, $-6\to-3$, and $-8\to-4$; $-5\to-7\to-10$ and $-9\to-13$ leave the window. Thus a still-confined run reaches $-1$ within four more steps. A run ending first has length at most $B=A+4$; the pole at its terminating even state need not lie in the window.

For a longer run there is $i\le B$ with pole $-1$. Therefore

$$D_x(t)\ge3(L+1-i)-2(s+i-t),$$

or $3L-2(s-t)\le D_x(t)+5B-3$. Short runs contribute at most $3B$, while output-even states have depth zero. Taking the maximum over all future states proves the stated full-depth bound.

For a larger window, every confined cycle must be included; no classification of all negative integer cycles is assumed. A cycle-shadow envelope formed with $v_2(x-z)-k$ differs from the raw envelope by $3k$, so it cannot silently be identified with ordinary depth. Joint bounded-envelope recurrence would require one common cofinal set of cuts.

The conditional transport has a signed cousin under negation. A quinary version has the corresponding denominator and cycle data. These are transport estimates; none asserts source acquisition or excludes the cousins' cycles or divergent trajectories.
