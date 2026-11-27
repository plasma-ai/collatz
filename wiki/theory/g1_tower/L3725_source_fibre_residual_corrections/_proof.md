---
name: theory/g1_tower/L3725_source_fibre_residual_corrections/_proof
title: Source quotients, complete Gram certificates and residual repairs
desc: The truncated inverse of the two-branch prefactor bounds the full finite minimum and preserves signed source and return accounting.
tags: []
sources: []
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# Source quotients, complete Gram certificates and residual repairs

This proves [[theory/g1_tower/L3725_source_fibre_residual_corrections/_index|L3725]]
at author standing. Inner products and norms use normalized Haar measure.

## The growing source quotient

Fix one positive integer n and its actual finite parity word. In the
free affine-source group of
[[theory/g1_tower/L3724_residual_block_moments/_index|L3724]], put

    X=s chi(a/2), Y=s chi(1/2), Q=(1-X)(1-Y),
    W^0=Q Phi^0,
    C^0=P_(time>0)(|Q|^2+|W^0|^2).

Let K contain 1 and every monomial in C^0 at every cut visited so
far. Thus K grows and all its nonconstant elements have positive time.
Formal corrections have arbitrary coefficients on K with p_0=1.
At n, group the monomials by (time, actual rational character).
Keep one basis monomial per distinct fibre. In particular do not
discard a fibre when its coefficients in C^0 sum to zero: a later
independent choice of coefficients may use it.

The actual space is exactly the image of the entire formal coefficient
space. The evaluation map may have a kernel; the quotient basis
removes duplicate columns before optimization. In both bases the
complete energy is v^*Gv, where

    G_ij=<Q m_i,Q m_j>+<W m_i,W m_j>.

The monomials are orthonormal before multiplication. Every coefficient
of each product, including rows beyond the original graph cut, occurs
in G. Since Q_0=1 and every nonconstant m_i has positive time, h=Qp
has h_0 identically one.

## Exact finite-minimum enclosures

Let L bound the times in K. The time-truncated inverse of Q is

    [1/Q]_(<=L)=sum_(i,j>=0,i+j<=L) X^i Y^j.

Its coefficient absolute sum is C_L=(L+1)(L+2)/2. For every p in
the space, p is the projection through time L of this inverse times
Qp. Young's inequality and orthogonal projection give

    ||p|| <= C_L ||Qp||,
    B=G_(i,j>0) >= C_L^(-2) I.

This argument holds in both groups and does not depend on the number
of prime characters. Completing the square around a trial v, v_0=1,
with r=(Gv)_(i>0), gives

    E_min=E(v)-r^*B^(-1)r,
    E(v)-C_L^2||r||^2 <= E_min <= E(v).

The [retained witnesses](evidence/_index.md) have common dyadic
denominators. Integer product-row sums compute both norms and every
component of r exactly, so all interval endpoints are rational. A
floating optimizer may propose these coefficients, but is not a
premise of the certificate. There is no uncomputed polynomial tail.

For a formal trial v0, fold its coefficients into actual fibres to
obtain w. Set delta=E_actual(w)-E_formal(v0). Then exactly

    E_actual,min=E_formal(v0)+delta-r^*B_actual^(-1)r,
    r=P_actual G_actual w.

The residual includes all directions in the actual space. It cannot
be replaced just by a specialization difference when the spaces grow.
The enclosure above bounds the true saving without solving its inverse
exactly.

At a new cut retain all old monomials and zero-extend the old trial v.
Define D=E_new(v)-E_old(v), using the complete new pair. Then

    E_new,min=E_old(v)+D-r_new^*B_new^(-1)r_new.

For a new explicit trial u, its realized saving is
E_new(v)-E_new(u). Substituting this saving gives the exact trial
balance E_new(u)=E_old(v)+D-saving. The difference from the optimal
saving is bounded by the same residual enclosure. D need not be
positive in general; no term is dropped because of its sign.

## Two complete paths of a source relation

At the block starts t_beta let b_beta=z_(t_beta), and use the
generators X,Y and

    Z_beta=s^(t_beta) chi(b_beta/b_0), beta>=1.

In the formal group these generators are independent. Each noninitial
root appears in just its corresponding ratio, forcing that exponent
to vanish in any relation. Independence of X,Y then finishes the
argument. This uses L3724's distinct-root theorem.

At the actual source form the integer matrix whose columns are the
generators' time and prime valuations. An integer null vector gives
an actual product identity. Split it into positive and negative parts.
Starting at 1, multiply the generators of the positive part in a
fixed order along one path, and do the same for the negative part
along a second path. Every nonorigin vertex has positive time; the
two endpoints agree in the actual group but differ formally.

Adjoin both complete formal paths, including both endpoints, to K.
Quotient the actual duplicates and compute the full Gram. This pays
both arms at the normalized origin and every additional overlap.
It makes no assumption that the overlap graph is an isolated cycle.
Keep all earlier path vertices at every later cut. Short relations
are a finite construction choice, not a claim that they suffice for
the cumulative estimate.

## The entire positive-time residual

For an explicit normalized p put

    R=P_(time>0)(conj(Q)Qp+conj(W)Wp),
    rho=||R||^2, gamma=||QR||^2+||WR||^2.

This is a finite polynomial in the positive-time parameter space.
Orthogonality gives <Qp,QR>+<Wp,WR>=rho. If R is nonzero, then
gamma>0 because multiplication by the nonzero polynomial Q is
injective. Expanding both product norms proves

    E(p-tR)=E(p)-2t rho+t^2 gamma,
    E(p-(rho/gamma)R)=E(p)-rho^2/gamma.

The time-zero coefficient remains one. This residual includes the
old-space components of an approximate minimizer as well as every
new direction. The construction is finite and exact at each cut;
the amount saved as the cut grows has no bound here.
