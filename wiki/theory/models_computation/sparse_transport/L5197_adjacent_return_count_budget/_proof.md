---
name: theory/models_computation/sparse_transport/L5197_adjacent_return_count_budget/_proof
title: "L5197: Adjacent coupled return counts share an arithmetic budget — proof"
desc: "Actual binary and ternary valuations constrain consecutive D/P counts through a fixed two-dimensional Subspace Theorem estimate."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T10:39:05Z
---

# L5197: Adjacent coupled return counts share an arithmetic budget — proof

***

Consider consecutive actual integer $D$ inputs in
[[theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_index|the coupled difference-six return grammar]].
Put $u_i=(z_i+61)/4$, let $p_i$ be the number of $P$ returns following
$D$, and retain the same original and companion. The exact recurrence is

$$ u_{i+1}=\frac{3^{7p_i}(6561u_i+152597)}{2^{11p_i+14}}. \tag{1} $$

At the odd guarded integer inputs, with $p=p_{i-1}$ and $q=p_i$,

$$ v_3(u_i)=7p,\qquad
v_2(6561u_i+152597)=11q+14. \tag{2} $$

The first equality follows from the preceding return, since the affine
numerator is a three-unit; the second is exact because $u_{i+1}$ is odd.
This excludes half-integral exit endpoints from the statement.

For every $\varepsilon>0$ there is an ineffective constant
$C_\varepsilon$ such that

$$ 3^{7p}2^{11q+14}\le C_\varepsilon u_i^{1+\varepsilon}. \tag{DP} $$

Use the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|published finite-place rational Subspace Theorem]]
in dimension two on $(u_i,1)$. At infinity and three choose coordinate
forms; at two choose $(6561X+152597Y,Y)$. They are independent and their
product, by (2), is

$$ \frac{u_i}{3^{7p}2^{11q+14}}. $$

Failure of (DP) on unbounded $u_i$ would put infinitely many distinct
$(u_i,1)$ on finitely many proper rational lines. Each line has at most
one such point, a contradiction. The finitely many remaining values can
be absorbed in $C_\varepsilon$. This proof uses the fixed two-dimensional
theorem only; it makes no claim of effective thresholds.

Let $H_i=\log_2u_i$, $a=\log_2 3$ and
$\gamma=7a/11>1$. Then

$$ H_{i+1}\le\gamma H_{i-1}
       +(\gamma-1)\varepsilon H_i+O_\varepsilon(1). \tag{3} $$

To verify the elimination explicitly, put $d=7a-11$, $b=8a-14$ and
$c=152597/6561$. Equation (1) gives

$$ H_i-H_{i-1}=dp+b+\log_2(1+c/u_{i-1}), $$

and (DP) gives $7ap+11q\le(1+\varepsilon)H_i+O_\varepsilon(1)$.
Substitute the bound for $q$ into the next recurrence. Since
$d/11=\gamma-1$ and the positive logarithms are uniformly bounded for
$u_i\ge1$, its coefficients simplify to (3).

Because $\gamma>1$, (3) is not a descent estimate. It permits changing
all-large return counts and supplies no bound on their total number or
coverage of their exits. It is a coupled adjacent-count restriction,
not two independently imposed residue conditions.

The six evidence cases $(p,q)=(14,14),(14,15),(15,14),(14,40),(40,14),
(20,40)$ reconstruct a positive original and replay both literal paths
through the next $D$ guard. They check (1), both valuations and the exact
form product. They do not determine $C_\varepsilon$. The classical
source theorem is imported; the application is author-recorded with no
independent review asserted. No occupation atom or control cycle is
excluded by this fixed-dimensional bound.
