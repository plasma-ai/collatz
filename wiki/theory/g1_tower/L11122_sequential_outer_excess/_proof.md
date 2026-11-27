---
name: theory/g1_tower/L11122_sequential_outer_excess/_proof
desc: Exact telescoping identifies the excess, and a continuous rotation average proves its positive asymptotic rate on the two-cycle.
tags: []
sources: []
created: 2026-10-29T03:30:52Z
updated: 2026-10-29T03:30:52Z
---

# theory/g1_tower/L11122_sequential_outer_excess/_proof

## Causality, normalization and exact price

Use [[theory/g1_tower/L11121_full_phase_harmonic_tail/_index|L11121's complete block identity]]
with V_old=1+|B|^2, V_new=1+|B+P|^2, and
log V_new-log V_old=delta+kappa. For any bounded positive weight Q, denote
its positive-at-zero time outer factor by G_Q. At a fixed finite cut all
weights and their inverses are bounded. Define the recursion in the statement.

The integrated logarithm of its initial value changes by

    (1/2)integral kappa
      +(1/2)integral(log D-log V_new)=0.

Thus its initial logarithmic mean remains zero. Its squared boundary modulus
changes by exp(integral kappa) D/V_new, and its complete energy obeys

    E_new=exp(integral kappa) integral |H_old|^2 D.

Since D/V_old=exp(delta), multiplication of these exact identities from the
empty graph gives

    |H_J|^2 V_J=exp(sum_(j<J)integral kappa_j+S_J)
               =exp(M_J-integral S_J+S_J),
    log E_J=M_J+log integral exp(S_J)-integral S_J.             (1)

The final two terms are the nonnegative Jensen excess Gamma_J. Formula (1)
contains both multiplier and graph-product norms and all endpoint rows.

## Exponential excess on the actual native cycle

For the source 1, the shortcut orbit is 1,2,1,2,... . At N=2J put

    q=s^2, w=s chi(3/2), c_*=|1+w|^2.

The circles q,w are independent Haar: a character q^m w^n has time
exponent 2m+n and prime exponents from (3/2)^n, so its mean is zero unless
m=n=0. Up to a unit, the jth complete head block is (1+w)q^j. Thus

    |B_j|^2=c_* |1-q^j|^2/|1-q|^2,  |P_j|^2=c_*.

Fix q!=1. Let f(q,c_*,u) be delta with |B|^2 replaced by
c_*|1-u|^2/|1-q|^2 and |P|^2 by c_*. The complete scalar formula gives a
continuous function of u with

    0<=f(q,c_*,u)<=log(1+c_*)<=log 5.

It is strictly positive whenever c_*>0: evaluating the quadratic defining
D at W gives -c_*<0, whence D>W.

For q not a root of unity, finite geometric sums show that the average of
each nonconstant monomial in q^j tends to zero. Uniform trigonometric
approximation extends this to every continuous function of u. Consequently,
almost everywhere,

    S_J/J -> a(q,c_*)=integral_u f(q,c_*,u).

The uniform bound log 5 gives convergence of the means as well.

The function a is not almost everywhere constant. It is positive almost
everywhere, whereas a<=log(1+c_*) tends uniformly to zero when c_* tends
to zero; arbitrarily small positive c_* occupy sets of positive measure.
Thus, with A_*=essential supremum of a,

    A_*>integral a.

For every epsilon>0 the set a>A_*-epsilon has positive measure. Convergence
in measure of S_J/J to a leaves at least half that measure where
S_J/J>A_*-2epsilon for all sufficiently large J. Integrating the exponential
over this set yields

    liminf_J (1/J)log integral exp(S_J)>=A_*,
    liminf_J Gamma_J/J>=A_*-integral a>0.                     (2)

No sampled exponential average is used in this proof.

The original periodic multiplier 1-s^2 has squared norm 2 and leaves four
graph-product rows at every cut 2J, hence complete energy 6. Jensen bounds
M_(2J)<=log 6. Equations (1)-(2) therefore prove exponentially growing
complete energy for the specified recursive factors despite a bounded
normalized alternative.

## Global repair and its limitation

Take the time outer factor K_J with squared boundary modulus
exp(integral S_J-S_J). Its integrated initial logarithmic mean is zero.
Multiplication in (1) gives exactly

    |H_J K_J|^2 V_J=exp(M_J),
    E_J(H_J K_J)=exp(M_J).                                   (3)

This removes the entire excess and preserves the full normalization. It
still requires an upper bound on M_J at the intended original source.

The raw boundary factor 1/(1+r) is not a replacement for the outer factors.
For the actual source 4 at cut 3, normalize its marks 5,3,2 and write
z=s chi(3/5), eta=chi(10/9). The graph is 1+z+eta z^2. At eta=1, for the
last insertion let t=z+z^(-1). Its scalar functions satisfy

    D=(4+t+sqrt(t^2+4t+8))/2, r=(z+z^2)/D.

The branch values t=-2+2i and -2-2i each have a simple preimage inside the
unit disk under z+1/z. Their preimages are neither 0 nor -1, so the numerator
does not remove the square-root branches. Hence r cannot be the boundary
value of a time-Hardy holomorphic function. If 1/(1+r) were holomorphic,
then r would be meromorphic, also incompatible with these branches. A
nonzero negative Fourier coefficient persists on a neighborhood of eta=1
by continuity, so this is not just an exceptional parameter of measure zero.
The actual time outer ratio used above repairs this causality defect.

As a finite check retaining both norms, the same source admits

    h=1-(3/16)[s chi(3/5)+s^2 chi(2/5)+s chi(2/3)].

Direct convolution gives complete energy 55/16, with product rows through
time four. This finite construction neither proves (2) nor bounds a
divergent source. The signed and quinary cycles also retain their periodic
multipliers; the argument rules out only the specified unretuned recursion.

## Verification

The derivation is author-recorded and uses no unproved arithmetic input.
Its infinite claims are (1)-(3), justified above. The finite convolution
and control checks are reproducible from the linked evidence. There is no
independent tier or H1 supplier.
