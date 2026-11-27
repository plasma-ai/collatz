---
name: theory/g2_divergence/L8791_paired_odd_residue_rigidity/_proof
title: "Odd residue state does not contract the paired language \u2014 argument"
desc: "Argument, hypotheses and limits at author standing."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# Odd residue state does not contract the paired language — argument

***

Here one means odd. Input carries are $c_0=287,c_1=251$, and
$128x'=243x+c_e$. Every whole binary cylinder is intersected with every
odd residue $u\bmod M$; the rule is required on all integers in each
such intersection. In the current-block case, for every next label $f$,
$$
u'=(243u+c_e)/128\bmod M,\qquad
128\beta_{u',f}-243\beta_{u,e}+\alpha c_e\in\{251,287\}. \tag{1}
$$
These are affine identities, not statements restricted to an unknown
set of actual infinite positive realizers.

The finite set of offsets lies in
$$
I_\alpha=[(251\alpha-287)/115,\ (287\alpha-251)/115].
$$
Indeed an offset above its upper endpoint makes every successor strictly
larger, contradicting a finite maximum. An offset below its lower endpoint
makes every successor strictly smaller, contradicting a finite minimum.
The interval's width is $36(1+\alpha)/115<72/115<2/3$.

The source-cylinder modulus is $128M$. Integrality on all its integers
forces $\alpha=a/(128M)$ for an integer $a$. For fixed $e$, varying $u$
forces the fractional parts of the offsets to form a rotated equally
spaced grid of $d=M/\gcd(a,M)$ points. Since $d$ is odd, a nontrivial
grid has $d\ge3$ and cannot fit in a real interval of width below
$1-1/d\ge2/3$. Thus $M\mid a$.

Now each offset's integrality class modulo one is independent of $u$.
Since $I_\alpha$ has width less than one, $\beta_{u,e}=\beta_e$.
Set $h=\beta_1-\beta_0$. Varying $f$ in (1) gives
$128h\in\{0,36,-36\}$. If $h=0$, varying $e$ requires
$\alpha\in\{0,1,-1\}$. If $h\ne0$, each pair of output carries is the
full pair in the same order, and comparison across $e$ requires
$|\alpha|=243/128$. None permits $0<\alpha<1$.

With a future window of length $L$, use modulus $128^LM$. The same
extremum interval applies to the finite transition graph, and the same
fractional-part argument removes the odd denominator and residue state.
The remaining finite-window paired self-map is excluded by
[[theory/g2_divergence/L4507_paired_local_selfmap_rigidity/_index|L4507's local self-map rigidity]],
at that claim's recorded author standing.

All-state and whole-cylinder hypotheses are essential. A selector
conditioned on one ordinary source, a variable clock, an infinite state
set or a nonlocal rule is outside the statement. The result is an
architectural obstruction, not GE_bin and not L528. The shared evidence
tests all current-block slopes for $M=1,3,5,9,23,27,115$, with identity
and forward-block calibrations; the proof covers all odd $M$.
