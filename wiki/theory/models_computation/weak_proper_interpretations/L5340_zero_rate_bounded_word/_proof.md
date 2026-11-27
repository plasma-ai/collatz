---
name: theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word/_proof
desc: "Author argument with exact hypotheses, positive-integer comparisons, and explicit scope."
tags: []
sources: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T03:07:43Z
---

# theory/models_computation/weak_proper_interpretations/L5340_zero_rate_bounded_word/_proof

***

## Vector bounded-word theorem

The proof uses finite-dimensional separation and an explicit feedback construction.

Let V:{0,1}* -> R^r, V(empty)=0, satisfy

    ||V(uv)-V(u)-V(v)|| <= D                            (QD)

in Euclidean norm. Suppose its fair-Bernoulli rate is zero in every
coordinate: E V(U_N)/N -> 0 for a uniform N-bit word U_N.

**Claim Z. There is an infinite binary word all of whose prefix values V
remain in one bounded set.** Arbitrarily long bounded words would suffice
for the application.

### 2.1 Homogeneous rates and a scalar rigidity fact

Bounded-error additivity gives, for every nonempty word v,

    h(v)=lim_k V(v^k)/k,       ||h(v)-V(v)|| <= D.

Existence follows coordinatewise by adding/subtracting the scalar defect
and using the two Fekete inequalities. The norm bound follows by taking
the limit in ||V(v^k)-k V(v)|| <= (k-1)D. Also E V(U_N) is a
bounded distance from its limiting linear function, so the zero-rate
assumption makes these expectations bounded. Single-letter increments
bound ||V(w)|| by a constant times |w|.

Here is a useful scalar consequence. Let q be a real function of defect d
and zero fair rate. If h_q(v)>=0 for every word v, then

    -d <= q(v) <= 3d   for every v.                   (BR)

The lower bound follows from h_q(v)<=q(v)+d. For the upper bound, fix v
of length m and cut a uniform word of length Nm into N grid blocks. Mark
those equal to v, and let J be their number. Its mean is N*2^(-m).
Combine adjacent unmarked blocks into gap words. There are at most J+1
gaps, each with q>=-d, and at most 2J concatenations. Hence

    q(U_(Nm)) >= J*(q(v)-3d)-d.

If q(v)>3d, expectation divided by Nm has a positive limit inferior,
contrary to zero fair rate. This proves (BR). The argument does not
assume that successive gaps are independent.

### 2.2 The rotation set has zero in its relative interior

Let R be the closed convex hull of h(v)/|v| over nonempty v, and let
S be its linear span. R is compact. Since h(U_N)/N differs from
V(U_N)/N by at most D/N, averaging shows 0 is in R.

If a linear functional ell is nonnegative on R, the scalar q=ell V
has nonnegative homogeneous rates and zero fair rate. By (BR), q is
bounded on *all* words. Its homogeneous rates therefore vanish, so ell
vanishes on R and S. Thus no nonzero functional on S supports R at zero.
Finite-dimensional separation implies that 0 is in the relative interior
of R in S.

Also the S-perpendicular component of V is uniformly bounded. Each member
of an orthonormal basis of S-perp annihilates all homogeneous rates; apply
(BR) to it and to its negative. This is a finite list of bounds.

### 2.3 Bounded feedback path

If S={0}, the preceding paragraph already bounds V on every word.
Otherwise choose finitely many words v_j whose rate vectors have a convex
hull containing a relative ball around zero. Consequently there is eta>0
such that for every unit z in S, some j satisfies

    z dot (h(v_j)/|v_j|) <= -eta.

For one sufficiently large fixed N, put k_j=floor(N/|v_j|) and
B_j=v_j^(k_j). All k_j are positive. Uniformly over this finite list,
V(B_j)/N tends to h(v_j)/|v_j| as N grows. Choose N so large that
for every unit z some j has z dot V(B_j) <= -a, with a>D.
Let B=max_j ||V(B_j)||.

At a current word u put z=proj_S V(u). Choose such a block B_j in the
direction z (choose any block if z=0), and append it. The projected
concatenation error has norm at most D. Therefore

    ||proj_S V(u B_j)||^2
       <= ||z||^2 - 2(a-D)||z|| + (B+D)^2.

Outside a fixed ball the norm cannot increase; inside it one step can
increase it by at most B+D. Iteration gives arbitrarily long words with
bounded S-projection and hence bounded V. The appended blocks come from
one finite set, so their proper prefixes have bounded V as well. Applying
(QD) once more bounds every intermediate prefix of the resulting infinite
word. This proves Claim Z.

**Pivotal checks.** The norm bound on h-V is D, not r separate unbounded
errors. The feedback acts on S only; the orthogonal directions are bounded
by (BR), not assumed controllable. The block lengths are fixed before the
feedback starts. Randomness enters only the scalar expectation argument;
its output is an actual infinite word and actual finite prefixes.

## 3. Positive fair rate for every proper finite lattice combination

View a canonical scalar as a function U(w) on w=b(n), including the empty
word. Here bounded increment dependence (BID) means that the difference between the increments from appending a word w to any two prefixes is bounded by one constant. Taking one prefix empty implies, on subtracting U(empty),

    |V(uv)-V(u)-V(v)| <= D,

by taking the comparison prefix to be empty. Finite collections give
(QD) after increasing the Euclidean defect once.

Let U_1,...,U_r be BID, let lambda_i be their fair rates, and let Phi be
any fixed finite expression in min and max of its arguments. Such a Phi
is coordinatewise monotone, positively homogeneous, and 1-Lipschitz in
sup norm. Put W=Phi(U_1,...,U_r) and lambda=Phi(lambda_1,...,lambda_r).

Apply Claim Z to the centered vector

    V_i(w)=U_i(w)-U_i(empty)-lambda_i |w|.

It supplies arbitrarily long words with all centered coordinates bounded.
On them

    W(w) = |w| lambda + O(1).

Therefore uniform properness forces **lambda>0**. In particular there
is no zero-rate exception for a *finite* lattice combination. Fixed
additive constants in the expression change this argument only by O(1).
No individual U_i is assumed proper.
