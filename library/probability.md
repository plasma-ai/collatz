---
name: probability
desc: |
  Probability foundations for mixing, tree models, large deviations, and
  perturbations, with explicit deterministic transfer questions.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-05T06:03:24Z
---

# probability

***

These sources develop tools for stochastic objects. The cards provide reading
maps and record their actual read depth; no Collatz transfer theorem is supplied
by cataloging them. Read alongside
[[collatz_stochastic_models|the Collatz stochastic sources]] and the
[[reading_routes|ensemble-to-arithmetic route]].

**Mixing and dependence.**
[[levin_peres_wilmer_2009_markov_chains_mixing_times/_index|Levin–Peres–Wilmer]]
is pinned to the first edition. A candidate use begins with a specified state
space, transition rule, stationary distribution, and the observed trajectory
functional. The bridge question is whether a finite-state model approximates
the deterministic ensemble with errors controlled as depth and modulus grow.
A mixing estimate for the model alone does not establish that approximation.

**Conditioning on survival.**
[[champagnat_villemonais_2016/_index|Champagnat–Villemonais]]
studies uniform exponential convergence to a quasi-stationary distribution for
absorbed continuous-time Markov processes under conditional minorization and
survival comparison. The consumed statements were checked in arXiv v2;
the proofs and journal text were not inspected.

**Trees and harmonic methods.**
[[lyons_peres_2016_probability_trees_networks/_index|Lyons–Peres]]
organizes branching, random walks, networks, and boundary methods. For inverse
Collatz trees, first determine whether the object is a deterministic rooted
tree, a random model, or a network with specified conductances. Ask whether
capacity, flow, or boundary estimates give information on the required roots;
branching-model expectations are not automatically rootwise bounds.

**Rare events.**
[[touchette_2009_large_deviation_statistical_mechanics/_index|Touchette]]
provides a route from scaled cumulants and rate functions to deviation bounds.
Identify the sequence of measures, speed, limiting object, and regularity
hypotheses. For a Collatz application, the useful question is how errors behave
under conditioning on non-descent and whether the estimate remains informative
in the exceptional regime that the proof actually needs.

**Regular variation.**
[[bingham_goldie_teugels_regular_variation/_index|Bingham–Goldie–Teugels]]
provides the Uniform Convergence and Potter theorems for slowly varying
functions. The two consumed theorem statements were checked in the publisher
preview; no proof is verified.

**Perturbations.**
[[freidlin_wentzell_2012_random_perturbations/_index|Freidlin–Wentzell]]
concerns random perturbations of dynamical systems. Any smoothing or noise
model of an arithmetic map must specify the perturbation parameter and prove
the relation between perturbed and unperturbed events. A rare transition in the
noisy model does not itself decide an exact integer trajectory. A promising
bridge would control an invariant or estimate uniformly as the noise vanishes.

[[flajolet_sedgewick_2009_analytic_combinatorics/_index|Flajolet–Sedgewick]]
complements these sources when probabilities can be encoded by a rigorously
specified combinatorial class and generating function.
