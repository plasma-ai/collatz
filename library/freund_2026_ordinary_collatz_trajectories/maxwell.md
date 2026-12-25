---
name: freund_2026_ordinary_collatz_trajectories/maxwell
title: "Multiplicity in real and ternary coordinates"
desc: |
  At a random endpoint the normalized multiplicity has a
  Maxwell distribution in the limit.
tags: []
sources: []
created: 2026-12-24T23:44:42Z
updated: 2026-12-24T23:44:42Z
---

# Multiplicity in real and ternary coordinates

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** In [MAXWELL, §§1–5](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/iris/MAXWELL.md#L1-L313)
a word of length $n$ acts on both coordinates of
$\mathbb R\times\mathbb Z_3$ by applying
$x\mapsto(3^e x+e)/2$ for each successive letter $e$. Give $D=[0,1)\times\mathbb Z_3$
uniform product probability, using additive Haar measure on
the second factor. Let $M$ count the images of $D$ containing
a point, once per word.

At the endpoint obtained by choosing a uniform seed and an
independent uniform word, $M/\sqrt n$ tends in law to
$4x^2e^{-x^2}/\sqrt\pi$ on the positive half-line.
All real moments of orders above $-3$ converge. Those of
orders below or equal to $-3$ tend to infinity. Under
uniform volume on the support the limiting density becomes
$2xe^{-x^2}$. In natural units the conditional entropy of the
word given the endpoint is
$\tfrac12\ln n+1-\ln 2-\gamma_{\rm E}/2+o(1)$, where
$\gamma_{\rm E}$ is Euler's constant.

The article gives the endpoint law also at a fixed seed.
In the multiplicity each covering word may use a different
starting point. The accelerated experiment in §6 has a
different averaging condition.
