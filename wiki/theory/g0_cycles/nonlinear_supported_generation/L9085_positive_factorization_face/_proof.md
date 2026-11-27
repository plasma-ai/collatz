---
name: theory/g0_cycles/nonlinear_supported_generation/L9085_positive_factorization_face/_proof
desc: "Proof and precise limitations of L9085."
tags: []
sources: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9085_positive_factorization_face/_proof

***

All vectors are integral. A rational nonnegative representation of $b$
with $q_t>0$ clears denominators to

$$
L b=\sum_{s\in P}N_s v_s,\qquad N_s\in\mathbb Z_{\ge0},\ N_t>0.
$$

Unique prime factorization makes this exactly the literal identity

$$
\left(\prod_{i\in I}\frac{i+1}{i}\right)^L
=\prod_{s\in P}\left(\frac{s+1}{s}\right)^{N_s}.
$$

All right-hand factors are already actual supported unit gaps by the
hypothesis on $P$. This is the required single permitted operation.
It does not assert that each new ratio separately belongs to the old
integer ratio lattice.

Let $J$ be the set of indices occurring positively in some real
nonnegative representation of $b$. Average one representation for each
index in $J$ to obtain a representation positive at every index of $J$.
Put $F=\operatorname{cone}\{v_j:j\in J\}$. If $x,y\in C_P$ and
$x+y\in F$, choose a representation of $x+y$ by the generators of $F$.
A sufficiently small $\epsilon>0$ makes $b-\epsilon(x+y)$ a
nonnegative combination of those same generators. Adding expansions of
$\epsilon x,\epsilon y$ in $C_P$ expresses $b$ positively at every
index used in either expansion. Those indices belong to $J$, so
$x,y\in F$. Hence $F$ is a face. Every face containing $b$ contains
all positive summands of every representation of $b$; thus $F$ is the
least such face. This also shows that a generator lying in $F$ occurs
positively in a representation of $b$, even if its index was not in a
chosen generating list for $F$.

A real solution with prescribed positive support can be replaced by a
rational one with the same support: the corresponding affine equations
have rational coefficients and rational nullspace basis, and rational
points are dense in their solution affine space. Strict positivity on
finitely many coordinates persists under a small perturbation.

Finally every face containing all currently available vectors contains
every factor in an allowed factorization of them. Induction confines all
reachable rows to $F$. A face contains $b$ if and only if it contains all
initial vectors, by the face property. This proves necessity and sufficiency.

Unequal positive initial multiplicities can be increased to a common
multiplicity by multiplying both sides by original ratios. Accepted signed
products are included by moving negative powers of available ratios to the
other side. Roots, gcd extraction and arbitrary Pell-class substitutions
are not among the operations characterized here.

When every row is eligible for one native multiplier $m$ and sign $c$,
its $m$-valuation is the same nonzero number $-c$. Thus the certificate
has equal arities on both sides. For a cyclic initial source, the full
factor family has nonnegative integer multiplicities, unchanged prime
balance, and counts $Lk,LA$. It need not have an integral ordering or
literal matching. Allowing ineligible or opposite-sign factors removes
even this native occupation interpretation.
