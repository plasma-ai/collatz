---
name: theory/g2_divergence/L10273_finite_pair_weight_search/_proof
title: Proof of complete finite search for useful dyadic prefix pairs
desc: Complete author argument at the stated parameter range.
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T04:45:00Z
---

# Proof of complete finite search for useful dyadic prefix pairs

This is the complete author-recorded argument for [[theory/g2_divergence/L10273_finite_pair_weight_search/_index|L10273]].

Use [[theory/g2_divergence/L4913_original_pair_content/_index|L4913's exact content formula]] with its actual-prefix hypotheses. All deposits here are positive and $O>0$. Write
$$
Q=\frac{2^{v_2(E)}3^\rho\gamma}{|A|+|B|},
\qquad
\gamma=\operatorname{oddpart}\gcd(\Delta,C).
$$
Since $\rho\le s_i$, $\gamma\le C$ and
$|A|+|B|\ge3^{s_i}|\Delta|$,
$$
Q\le\frac{2^{v_2(E)}C}{|\Delta|}.                 \tag{1}
$$
For $d\ge D_+>0$, the two terms of
$E=2^{N_i+d}X_i-2^{N_j}X_j$ have unequal valuations:
$N_i+d+v_i>N_j+v_j$. Thus $E\ne0$,
$v_2(E)=N_j+v_j$, and
$$
|\Delta|=2^d-3^O
 \ge2^{D_+}-3^O>\frac{2^{N_j+v_j}C}{q}.
$$
Equation (1) gives $Q<q$ on this whole infinite tail.

For $d=-e\le-D_-$, the two valuations in
$E=2^{N_i}X_i-2^{N_j+e}X_j$ instead obey
$N_i+v_i<N_j+e+v_j$. Hence
$v_2(E)=N_i+v_i$ and
$$
|\Delta|=2^e3^O-1
 \ge2^{D_-}3^O-1>\frac{2^{N_i+v_i}C}{q}.
$$
Again (1) gives $Q<q$. Both sets of cutoff conditions hold for sufficiently large positive integers, because the exponential terms increase without bound.

The unique possible valuation-alignment weight
$d=L+v_j-v_i$ is strictly between the two omitted tails. No cancellation case is discarded. At a zero evaluation $Q$ is undefined, and the statement explicitly excludes it; L4913 separately supplies nonvanishing on a divergent positive original.

These estimates use one pair of actual original rows and its full coefficient height. Similar estimates hold for control maps. They supply no divergent-orbit exclusion and no uniform bound on useful weights across moving pairs.
