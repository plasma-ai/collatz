---
name: theory/models_computation/L10901_weighted_binary_window_selection
title: "Weighted spanning on noncolliding binary words"
desc: "The last weighted spanning minimum has no proved uniform estimate at the required dyadic price."
tags: []
sources: []
id: L10901
statement: |
  For an aperiodic binary word s=(s_i)_(i>=0), suppose that for every
  sufficiently large n its length-n windows at starts 0,...,floor(15n/2)
  are pairwise distinct. Put lambda=243/128 and
  K(s)={L>=1:det(s_(i+j))_(0<=i,j<=L) is nonzero}. Gamma_(T,L) is the
  integer lattice of gamma=(gamma_0,...,gamma_T) for which
  sum_i gamma_i s_(i+j) is independent of j for 0<=j<L. Let mu_(T,L)
  be the least H such that lattice vectors of weighted norm
  sum_i |gamma_i|lambda^i<=H span the rational kernel. The open assertion
  is liminf_(L in K(s), L->infinity)(log2 mu_(2L,L)-7L)=-infinity.
status: open
depends_on: []
created: 2026-10-28T22:54:28Z
updated: 2026-12-09T08:08:24Z
---

# Weighted spanning on noncolliding binary words

[[theory/models_computation/_index|..]]

***

**Statement.** For an aperiodic binary word s=(s_i)_(i>=0), suppose that for every sufficiently large n its length-n windows at starts 0,...,floor(15n/2) are pairwise distinct. Put lambda=243/128 and K(s)={L>=1:det(s_(i+j))_(0<=i,j<=L) is nonzero}. Gamma_(T,L) is the integer lattice of gamma=(gamma_0,...,gamma_T) for which sum_i gamma_i s_(i+j) is independent of j for 0<=j<L. Let mu_(T,L) be the least H such that lattice vectors of weighted norm sum_i |gamma_i|lambda^i<=H span the rational kernel. The open assertion is liminf_(L in K(s), L->infinity)(log2 mu_(2L,L)-7L)=-infinity.

[[research/models_computation/source_sensitive_nonvanishing/window_selection|The window argument]] proves the source-conditioned lower bound this proposal would contradict. [[research/models_computation/source_sensitive_nonvanishing/applications|The applications]] state the one-way published-problem implication.

**Standing.** Unproved. No equivalence to a strictly weaker keystone is asserted. A qualitative liminf supplies no explicit original-root credit on its own.

**Verification.** Open proposal with author finite checks; no independent review or
Lean proof is claimed. The finite checks are described in
[[research/models_computation/source_sensitive_nonvanishing/evidence/_index|the deterministic evidence index]]. From the
repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite checks do
not replace a proof or construct an infinite ordinary source.

## Roadmap

- [ ] Prove that $\liminf_{L \in K(s)} (\log_2 \mu_{2L, L} - 7L) = -\infty$ for aperiodic binary words meeting the window-distinctness hypothesis, or construct a counterexample.
- [ ] Connect any resolution with the source-conditioned lower bound in [[research/models_computation/source_sensitive_nonvanishing/window_selection|the window-selection argument]] and explicit original-root credit in [[research/models_computation/source_sensitive_nonvanishing/applications|the applications note]].
