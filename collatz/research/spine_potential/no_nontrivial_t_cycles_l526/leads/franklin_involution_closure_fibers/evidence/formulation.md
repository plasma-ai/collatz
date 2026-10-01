---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/franklin_involution_closure_fibers/evidence/formulation
title: Formulation actually probed
desc: |
  The necklace-local instantiation probed, distinguished from the
  enriched signed/cross-necklace survey proposal.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Formulation actually probed

***

## Survey lead (original)

> Find a signed enriched configuration space whose signed count equals the
> distinguished closure-fiber count (N_0), together with a weight-preserving
> sign-reversing involution whose exceptional set is empty for the forward
> (3n+1) corner but is nonempty on inhabited (3n-1) twin fibers.

## Sharpened crude instantiation

> The configuration space is the set of binary cycle words (w\in\{0,1\}^A)
> of weight (K) whose carry
> 
> \[
> \rho(w)=\sum_{i=1}^K3^{K-i}2^{q_i}
> \]
> 
> is (0\pmod{|2^A-3^K|}).  The proposed involution is *necklace-local*:
> it preserves every orbit of cyclic rotation and pairs members of that orbit
> without fixed points.  Thus rotation necklaces themselves supply the
> enrichment/pairing; an odd necklace is a forced exceptional component.

This is deliberately the cheapest implementation suggested by Survey 01 C2,
not the unrestricted Franklin-class idea.  The probe falsifies this
necklace-local implementation if an odd-period closure necklace occurs where
the method would need a free pairing.  It does **not** falsify an enrichment
with extra signed states or an involution that mixes necklaces.

## Exact observation tested

Every cyclic orbit has cardinality dividing (A).  Hence, when (A) is odd,
every nonempty orbit is odd and every orbit-preserving involution has a fixed
point.  The corner has odd (A=325919355854421968365), so a necklace-local
fixed-point-free pairing cannot rule out a hypothetical corner hit: it has a
fixed point on every nonempty orbit before any Collatz-specific information is
used.  The exhaustive toy computation checks the carry convention, closure
preservation, and this obstruction on the live twin fixtures from L371(iii).

