---
name: openai_2026_deterministic_quasipolynomial_mean_payoff_games/theorem_1_1
title: "Theorem 1.1: deterministic quasipolynomial mean-payoff winning set"
desc: |
  A uniform deterministic algorithm returns the exact zero-threshold winning
  set of a finite mean-payoff game with signed binary weights in at most
  2^(C (log_2(L+2))^2) bit operations, L the explicit input length. Claims
  checked; proof not verified; unrefereed release preprint.
tags: []
sources: []
created: 2026-10-06T00:00:00Z
updated: 2026-10-07T19:37:02Z
---

# Theorem 1.1: deterministic quasipolynomial mean-payoff winning set

[[openai_2026_deterministic_quasipolynomial_mean_payoff_games/_index|Source digest]]

***

## Conventions and statement

A game is a finite directed graph G = (V, E) on V = {1, ..., n}, n >= 1, in
which every vertex has at least one outgoing edge, V is split into V_Max and
V_Min, and each edge e carries a weight w(e) in Z written in binary. Self-loops
and parallel edges are allowed, and parallel edges are separate entries of the
explicit edge list. At a vertex its owner chooses the next edge, and both
players' strategies may depend on the entire finite history. For an infinite
play pi = (e_0, e_1, ...), MP_w(pi) is the lower limit, as T grows, of the
average of w(e_0), ..., w(e_(T-1)). L is the length of a fixed conventional
binary encoding of the graph, endpoints, ownership and weights.

Statement. A uniform deterministic algorithm returns, for every such game,
exactly the set U of vertices v for which some Max strategy makes MP_w of the
induced play from v at least 0 against every Min strategy. For an absolute
constant C > 0 the complete computation uses at most 2^(C (log_2(L+2))^2) bit
operations in a standard model polynomially equivalent to a uniform
deterministic Turing machine; the bound includes preprocessing, exact
arithmetic, recursion and the output of U.

Scope remarks. Both quantifiers range over history-dependent strategies;
positional optimal strategies exist, and the source's Corollary 7.1 returns them
with the exact rational value of every vertex in 2^(O((log_2(L+2))^2)) bit
operations. The resource parameter is the binary length of the input, so weights
of large magnitude are allowed; a polynomial bound in L is not claimed. The
statement concerns two-player arenas. For a graph all of whose vertices belong
to one player, v lies in U according to the sign of the largest (Max) or
smallest (Min) mean of a cycle reachable from v, a polynomial-time computation
by classical minimum-mean-cycle algorithms, which the paper does not discuss.

## Proof and role

**Read status: claims checked; proof not verified.** Section 1.1 and Theorem
1.1 were read in the canonical reading copy (lines 13-22) and checked against
the PDF, page 2. The proof (Sections 2-6, pages 5-18) replaces each weight
w(e) by (n+1)w(e)+1, imports the finite-box comparison interface from the
[[openai_2026_randomized_quasipolynomial_mean_payoff_games/_index|randomized companion]],
labels vertices by the simultaneous boundary requirements of mass-bounded
subsolution and supersolution witnesses (Theorem 2.4, page 8), and recurses on
box width and witness mass; it was followed for its architecture only, and no
step of it is verified here. The source is an unrefereed release preprint, and
the release's Lean catalog lists no formalization of this paper.

Role. The corpus consumes this theorem as a qualifying note only, on
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_shallow_hover/_index|the shallow-hover door's two game-framed entries]]
and
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/doors/unexplored_leads_div_carry/_index|the DIV/CARRY door's energy-stratum synthesis]].
The arenas those entries pose have one chooser, so the theorem adds nothing
to them as posed; it would matter for a two-player arena, for weights of
large binary length, or for certified positional strategies. No corpus claim
depends on it.
