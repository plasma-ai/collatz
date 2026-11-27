---
name: theory/g0_cycles/L2579_monotone_literal_block_path/_proof
desc: "Two affine supersolutions, Euclidean block absorption and exact full-determinant admission."
tags: []
sources: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# theory/g0_cycles/L2579_monotone_literal_block_path/_proof

***

This proves [[theory/g0_cycles/L2579_monotone_literal_block_path/_index|the monotone literal block path]].

## Local block comparison

The maps of original shortcut blocks are composed in chronological order. Start with the one-symbol maps U(x)=(3x+1)/2 and V(x)=x/2. The following local lemma controls each transport.

Let two block maps, in a coordinate shifted by the fixed point of V, be

    U(z)=a*z+d,       V(z)=c*z,
    a>0, d>0, 0<c<1.

Consider a cyclic word containing N copies of U and L copies of V, with
a^N c^L<1. Let s_i be the number of V blocks after the i-th U and
before the next U. The positive U-entry values obey

    X_(i+1) = c^s_i (a X_i+d).

Put delta_i=1_(s_i>=1), s'_i=s_i+delta_(i+1)-delta_i, and let H solve

    c^(-s_i) H_(i+1)-a H_i = d(c^(-1)-1) delta_i.

The target U-entry values are exactly

    Y_i = c^delta_i (X_i+H_i).

Substitution proves its full periodic return, not just its root.
The inverse of the displayed periodic operator is positive: composing its
recurrences gives the positive geometric denominator 1-a^N c^L.
Two distinct supersolutions are essential:

    H_i <= (c^(-1)-1) X_i,
    H_i <= (a-1) X_i+d.

The first follows by comparing delta_i with 1. The second follows from

    L((a-1)X+d)_i = d(c^(-s_i)-1).

If some s_i=0 and another s_i>=2, both inequalities are strict at every
phase. At delta_i=1 the first gives Y_i<X_i; at delta_i=0 the second
gives Y_i<a X_i+d=X_(i+1). Hence max Y<max X.

If all s_i>=1, the first is an identity and Y=X: U's are isolated.
If all s_i<=1, the second is an identity and Y_i=X_(i+1): V's are
isolated. Thus the only non-strict cases are explicit identity/rotation
cases. No assumption that U is the more frequent symbol is needed.
Both supersolutions are needed; a bound using only the second does not establish the same unrestricted comparison.

This proves maximum descent for the entire expanded shortcut word too.
The function (a-1)X_i+d is strictly positive when both block types occur,
by the same positive inverse argument. Thus U raises each U-entry, and
V lowers each positive entry. A greatest U-entry must be followed by V,
and the greatest V-entry is a*max(X)+d. Every internal prefix of each
fixed original block is an increasing affine function of its entry.
The full maximum is consequently the maximum of these prefix functions
at max(X) and a*max(X)+d. Both arguments strictly decrease in a changed
transport. For positive 3x+1, the greatest full shortcut phase is
(3*greatest_odd_phase+1)/2, so the original odd-maximum rank decreases.

The generalized lemma was checked by an alternative author implementation on 6,163 exact parameter
and gap cases, including a<1, multiplier-five parameters, and unequal
rational a,c,d. The proof does not rely on the tests or on a>1.

## Finite recursion and original rank

Start with the actual binary shortcut blocks U=1 and V=0. Their maps have
a=3/2,d=1/2,c=1/2. Whenever the current cyclic block word contains both
UU and VV, swap every disjoint UV to VU. This is the strict operation
above, applied to actual blocks rather than an unrelated target word.

Otherwise absorb blocks without changing the expanded cyclic word:

* If U's are isolated, replace each UV by a new U; keep the old V.
  The new parameters are a'=ac,d'=cd,c'=c.
* If V's are isolated, keep U and replace each UV by a new V.
  Here ac<1. If a>=1 this follows from
  a^N c^L=a^(N-L)(ac)^L<1 and N>=L; if a<1 it is immediate.
  Shift the coordinate by t=cd/(1-ac). The new parameters are
  a'=a,c'=ac,d'=d(1-c)/(1-ac)>0.

Every absorption reduces the number of blocks. Between absorptions there
are only finitely many arrangements at fixed block counts, and strict
maximum descent prevents repetition. Thus the algorithm terminates.
All expanded words retain the original counts (K,A), every changed word
has a smaller maximum, and every endpoint equation is literal. Absorption
and cyclic rotation are bookkeeping, never credited as rank decrease.

The block count updates are the subtractive Euclidean algorithm. At
termination the full word is W^g, g=gcd(K,A), with W having counts
(K/g,A/g). Its primitive odd period is K/g: any smaller period would
divide these coprime counts. Comparing the target to the original
primitive source therefore always uses the requested rank. In the
nontrivial ordinary count band, the target cannot be the constant one-word.

For completeness, the endpoint conductor also has a direct certificate.
For an original binary block B put

    d_B=2^length(B)-3^ones(B),     C_B=carry(B).

For the two current blocks define

    J=d_V C_U-d_U C_V.

Initially J=1. Replacing U by UV multiplies J by 3^ones(V);
replacing V by UV multiplies J by 2^length(U). Consequently J is a
positive 2,3-unit throughout. Any common divisor of d_W,C_W divides
the final J; since d_W is coprime to 6, gcd(d_W,C_W)=1.
Thus the terminal unit conductor is exactly abs(d_W).
For positive unit forcing an ordinary endpoint would require d_W=1.
The equation 2^a-3^k=1 has only (a,k)=(2,1): for a>=3, reduction
modulo 8 is impossible, and the two smaller a are immediate. The
endpoint would therefore be the trivial 1,2 cycle.

This gives the endpoint conductor directly. L2551 has the corresponding balanced-word conductor and L2549 gives balanced global minimax. Identification of this endpoint with a chosen mechanical-word presentation is not needed for the conductor or rank proof.

There is a useful exact ordinary-source interface before any transport.
For the actual cyclic arrangement of the two blocks, let

    W_j=2^(total prefix length) * 3^(total suffix odd count),
    P=sum_(block j is U) W_j,     Q=sum_(block j is V) W_j.

The same two totals give both incident return coefficients:

    D=d_U P+d_V Q,     C=C_U P+C_V Q.

Since J is a unit modulo the entire D, D divides b*C implies
D divides b*P and b*Q. On a positive ordinary source, therefore,

    p=b*P/D, q=b*Q/D are positive integers,
    b=d_U p+d_V q.

In particular two contracting Euclidean blocks, d_U,d_V>0, cannot
support a positive ordinary unit source containing both blocks. This
uses the actual integer forcing 1; the offset version has b on the
right and is not excluded. All identities and conditional integer
tests were checked at every stage of the finite block census.

This interface does NOT imply that the sub-sum over UV boundaries
vanishes modulo D. The ordinary return forces the two whole block
totals, whereas a changed transport needs a proper correlated boundary
total. That is the exact missing implication, not a local-ring no-go.

## Full determinant admission

Intermediates are allowed to be rational. Their role is to specify a
finite final word, whose integrality and original rank are checked at
the end of a selected circuit. Imposing separate ordinary guards at
each step would discard legitimate composite operations.

For the first two phase-shift rules, if H_j is the cumulative shift of
source phase j, the entire circuit has

    v_j=e_j+H_(j+1)-H_j,
    2^H_0 C(v)=C(w)+R,
    R=sum_j T_j (2^H_j-1).

These are identities from the original source, even when no intermediate
word is ordinary. For a general block circuit, keep

    C(current)=alpha*C(source)+beta,

where alpha is a 2,3-unit in Z[1/2] and beta is dyadic. A disjoint
block transport adds its exact total carry defect to beta. Rotating
past a prefix P of length a and odd count k updates

    alpha' = 3^k alpha/2^a,
    beta' = (3^k beta+D*C(P))/2^a.

These identities retain the cut through every operation. For an ordinary
unit source, a selected target is ordinary if and only if the numerator
of beta is divisible by D. Literal closure removes any residual power
of two. This is the full-D test used in the evidence.

For an original primitive source, a same-count target has primitive odd period
at most K. If that period remains K, its strictly smaller maximum lowers the
second rank coordinate; otherwise the first coordinate decreases. A
nontrivial positive ordinary unit source satisfies 3^K<2^A<4^K: multiply
the rows and use that every odd phase exceeds one. In this band A/K is not
an integer, so a same-count target cannot be a repeated one-odd-phase word.
Thus any changed admitted target is positive, ordinary, nontrivial and below
the original primitive rank. The existence of an admitted stage is not proved.
