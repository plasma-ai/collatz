---
name: theory/g2_divergence/L4897_binary_affine_recoding_classification/_proof
title: "Classification of finite-lookahead affine recodings: proof"
desc: "Every universally valid finite-lookahead affine rule is a constant, shift or negative reflection; nonlinear and infinite-only rules remain outside the claim."
tags: []
sources: []
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:15:00Z
---

# Classification of finite-lookahead affine recodings: proof

***

Write rho=p/q and lambda=q/p. Every word of length h+1 has arbitrarily
large positive integer realizers in z=106 modR: its block equations
give one residue modulo q^(h+1), and CRT imposes the independent
coset modulo R. For an edge w to w' in the full binary word graph,
substituting the affine rule in its required recurrence leaves a term
p(A_w'-A_w)z. All other terms, including R eta, remain bounded as
this realizer grows. Hence A_w'=A_w. The graph is connected, so
all slopes equal A and

~~~text
eta = A e_0+(qG_w'-pG_w)/R = f(e_0,...,e_h).
~~~

Here f is Boolean. The finite-cylinder requirement makes this identity
valid on every formal binary address, without asserting that such an
address has an ordinary infinite source.

For a formal address e define

~~~text
phi(e)=(R/p) sum_(j>=0) e_j lambda^j,    0<=phi(e)<=1.
~~~

The unique bounded real solution of the input recurrence is
z_k=-phi(shift^k e). Applying the finite table of affine rules gives
a bounded output solution, also unique. Therefore

~~~text
phi(f(e))=A phi(e)-G_(e_0...e_(h-1)).
~~~

Flip input bit j>h from 0 to 1. The offset is unchanged, and only
output positions j-h through j can change. Writing these changes
as d_0,...,d_h in {-1,0,1} and cancelling the common factor yields

~~~text
sum_(s=0)^h d_s lambda^s = A lambda^h.
~~~

Compare two arbitrary surrounding inputs. The difference is an integer
polynomial in lambda=q/p whose coefficients have absolute value at
most two. Such a polynomial cannot vanish unless it is zero: if m is
its last nonzero degree, multiply by p^m and reduce modulo p. Since
gcd(p,q)=1, p must divide that last coefficient, impossible for p=243.
Thus each d_s is independent of all surrounding input bits. Each
discrete derivative of f is constant. A Boolean function with constant
discrete derivatives is constant, one coordinate, or its complement;
two nonzero derivatives would give a range of diameter at least two.

If f copies coordinate s, then A=rho^s and the offset is exactly
the s-step affine deposit, giving Y_k=z_(k+s). A complement gives
Y_k=-z_(k+s)-1. Constant f gives respectively Y=0 and Y=-1.
The offsets are unique: the difference between two choices would be
a bounded homogeneous sequence G_shift=rho G and so vanish.
All listed rules are indeed integral on the specified finite inputs.
For positive inputs z_(k+s)>=z_k, since rho>1 and deposits are
nonnegative; the other outputs are nonpositive. None is a positive
contraction.

The exact finite check solves the rational consistency equations for
every Boolean rule at h=0,1,2,3: respectively 4,16,256,65536 rules,
with exactly 4,6,8,10 compatible ones, the displayed constants,
copies and complements. This is a check of the conventions, not the
proof for arbitrary h.

The theorem does not cover nonlinear state functions, extra ordinary
residue states, known past states, unbounded lookahead, or rules
required only on the unknown infinite ordinary survivors. Its use
of arbitrary formal addresses is justified by the universal finite
input hypothesis, not by treating a formal address as an integer.
