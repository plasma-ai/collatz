---
name: theory/spine_potential/paid_excursion/L11391_signed_admission_consumer/_proof
desc: "Exact admission, amplification from one ordinary source, and signed recursions with their frequency loss."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/spine_potential/paid_excursion/L11391_signed_admission_consumer/_proof

***

## Admission and the fixed original

Iterating the recurrence gives

    q^L v_L=p^L v_0+sum_(i=0..L-1)p^(L-1-i)q^i(r+e_i).

Reduction modulo q^L gives exactly A_L. The full congruence also
implies all intermediate congruences modulo q^k, hence integral
admission at every prefix. Two words differing first at i=k have
residue difference q^k times a unit modulo q. Their residues
therefore differ modulo q^L. This proves cardinality 2^L. Every
positive representative remains positive because r+e>=0.

Suppose v_0 has an infinite positive orbit. Put rho=p/q and
B=v_0+(r+1)/(p-q). Then

    v_(s+1)>=rho v_s>v_s,       v_s<=B rho^s.

For every L and s, the same orbit state v_s admits the next L
steps. For 0<=s<=floor((log Y_L-log B)/log rho), it lies in
[1,Y_L], and these integers are distinct. Since Y_L<q^L,
they are distinct elements of A_L, with no period ambiguity.
Write C_L(Y)=#{a in A_L:1<=a<=Y} for Y<q^L. Thus

    C_L(Y_L)>=1+floor((log Y_L-log B)/log rho)

when Y_L>=B. The parameter B is paid once by v_0 and is unchanged
at every horizon. Using its suffix states in the count is not an
assumption of a separate uniform constant for new sources.

For 0<=t<=Y_L/q^L=1/(2H_L), the sine form of the kernel and
sin u>=2u/pi on [0,pi/2], sin u<=u give

    K_(H_L)(t)>=4/pi^2.

The kernel is nonnegative everywhere, so
C_L(Y_L)<=pi^2 S_L/4. For q>2, eventually Y_L>=B; combine
with the count and divide by L. For q=2 the asserted lower
slope is zero and follows directly from S_L>=0.

## The two exact Fourier recursions

Use positive-sign Fourier coefficients

    Ahat_L(h)=sum_(a in A_L) exp(2 pi i h a/q^L)
      =exp(2 pi i h b/q^L)
         product_(i<L)(1+exp(2 pi i h lambda_i/q^L)).

The elementary finite Fourier expansion of K_H yields, for every H>=1,

    S_(L,H)=sum_(a in A_L)K_H(a/q^L)
      =2^L/H+(2/H)sum_(1<=h<H)(1-h/H)Re Ahat_L(h).       (1)

At H=H_L the constant term is exactly 2. All phases and both
nonpositive fixed atoms of the 9/8 row remain in this expression.

Let a=p^(-1) modulo q^(L+1). Prepending one carry gives

    A_(L+1)={a(qx-r-e) modulo q^(L+1):x in A_L,e=0,1}.

There are no collisions, by the admission argument. Hence

    Ahat_(L+1)(h)
      =exp(-2 pi i h a r/q^(L+1))
         (1+exp(-2 pi i h a/q^(L+1))) Ahat_L(ha mod q^L). (2)

Alternatively, each residue of A_(L-1) has exactly two lifts in
A_L: extending either allowed final carry specifies one further
q-adic digit. It follows that

    Ahat_L(qh)=2 Ahat_(L-1)(h).

For q dividing H, split (1) into multiples and nonmultiples of q:

    S_(L,H)=(2/q)S_(L-1,H/q)+R_(L,H),                   (3)
    R_(L,H)=(2/H)sum_(1<=h<H,q does not divide h)
                         (1-h/H)Re Ahat_L(h).

At H=H_L, the inherited bandwidth is (2/q)H_(L-1), not
H_(L-1). Thus 2/q is no contraction on the diagonal S_L.
The remaining terms are signed and require their own bound.

## Why fixed narrow frequency bands do not close (2)

After j uses of (2), a frequency h reaches
h_j=h p^(-j) modulo M, where M=q^(L-j). Put P=p^j. For
1<=h<=P<M/2 there is an exact identity

    P h_j=h+kM,       k=-h M^(-1) modulo P, 0<=k<P.

As h runs from 1 through P, k runs through all P residues. For
each fixed j and sufficiently large L these h lie in the initial
Fejer band h<H_L. The normalized frequencies h_j/M approach
all centers k/P, since their distances are h/(PM)<=1/M.
No intermediate binary factor vanishes: a zero would require h
to be half the corresponding q-power modulus, whereas h<M/2.
The affine phase has modulus one.

Consequently no fixed finite collection of bands shrinking to
fixed rational centers contains all frequencies required by exact
iteration to arbitrary j. This statement does not prohibit broad
bands, weighted infinitely many bands, or cancellation between them.
Already at 9/8, L=2 to 3, initial frequencies 1,2,3 map to
57,50,43 modulo 64, outside the previous band with centered h=+-1.

## Controls

At 9/8 the negative fixed source v=-1 obeys 8v=9v+1.
It lacks the positive strict growth used above. Reflection changes
the sign of the added carry, so it is not the same positive
recurrence. The residues of v=0 and v=-1 are both retained in S_L.

For (p,q,r)=(3,2,0) or (5,2,0), binary carries form the full
ceiling alphabet and yield genuine infinite positive integer
orbits. Here A_L is every residue, Y_L=1 and kappa=0. The
consumer excludes neither control. The 5/2 ceiling map is a
control of this generic recurrence, not the native 5x+1 map.
