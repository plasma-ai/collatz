---
name: theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_proof
desc: "Initialized support in a balanced covariance channel makes every carry reward vanish; an odd signed cycle contradicts the required drift."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_proof

Standing: author-derived proof. The general covariance support argument has
not received independent examination. The whole boundedness target is open.

## Statement

Let R0,R1 be orthogonal matrices on a finite-dimensional real Euclidean space,
and let z(1)=s, z(2m+b)=Rb z(m)+cb. Then W(n)=floor(log2 n)+||z(n)||^2 cannot
be weak on every native shortcut 3n+1 edge n>=3. In conjunction with L8306,
the argument below covers every seed and translations, in every dimension.

We prove the remaining case in which the projection of (c0+c1)/2 onto
F=Fix(R0) intersect Fix(R1) is zero. The complementary case is exactly L8306;
its perpendicular-part estimate is not replaced by a claim about a separately
weak quadratic summand.

## Centering and the necessary one-sided tail bound

Write Rbar=(R0+R1)/2. Both ker(I-Rbar) and ker(I-Rbar^T) equal F, by equality
in the triangle inequality. Hence there is a vector mu solving
(I-Rbar)mu=(c0+c1)/2. Put a(n)=z(n)-mu. Its digit maps are

    a(2m+b)=Rb a(m)+(2b-1)v.

Set w=projection of c1 onto Fix(R1). Since a shift contributes (R1-I)mu,
w is also the projection of v onto Fix(R1).

If w=0, the odd affine powers G1^k s are bounded: on the orthogonal complement
of Fix(R1), the sum of the first k powers of R1 is bounded. But the actual
k-step segments from 2^(k+1)-1 to 2*3^k-1 then contradict W>=floor(log2 n).
Thus weakness forces w!=0.

For every fixed positive m the native odd edge between
(m+1)2^k-1 and (3m+3)2^(k-1)-1, divided by 2k as k tends to infinity, gives

    g(m)=<w,a(3m+2)-a(m)> <= ||w||^2.                (1)

Indeed ||G1^k x||^2=k^2||w||^2+2k<w,x>+O_x(1), while the two lengths differ
by a bounded amount for fixed m. Centering cancels from g. No probabilistic
assumption is used in (1).

## Low-to-high carry martingale

Take independent fair bits b0,...,b(K-1), let r=sum bi 2^i and m=2^K+r.
Start h=2 and the two row covectors u=t=w^T. At each bit put

    e=(3b+h) mod 2, h'=(3b+h)//2,
    reward=u((2e-1)v)-t((2b-1)v),
    u'=u Re, t'=t Rb.

The exact finite-numeral expansion gives

    g(m)=S_K+u_K a(3+h_K)-t_K a(1),

where S_K is the sum of rewards. The terminal term is uniformly bounded,
because h_K belongs to {0,1,2} and both covector norms are ||w||. In particular,
(1) makes S_K uniformly bounded above on EVERY finite bit path.

Since e=b xor (h mod 2), the reward is

    (2b-1) r_h(u,t),   r_h(u,t)=((-1)^h u-t)v.

Consequently S_K is a centered martingale with uniformly bounded increments.
Its one-sided uniform bound gives E|S_K|=O(1). Its fourth moment is O(K^2):
conditional symmetry removes the odd terms in the fourth-power expansion,
and E S_K^2=O(K). Holder interpolation yields

    E S_K^2 <= (E|S_K|)^(2/3) (E S_K^4)^(1/3)=O(K^(2/3)).       (2)

The next finite-dimensional lemma upgrades the sublinear variance to literal
zero rewards on every reachable path. Compact-group mixing is not assumed.

## Balanced orthogonal support lemma

Use three blocks of 2d-dimensional column vectors y=(u^T,t^T). Each carry edge
acts by the orthogonal matrix U=diag(Re^T,Rb^T). The six edges are

    h=0: b0 -> (h'=0,e0), b1 -> (h'=1,e1)
    h=1: b0 -> (h'=0,e1), b1 -> (h'=2,e0)
    h=2: b0 -> (h'=1,e0), b1 -> (h'=2,e1).

Each vertex has two incoming and two outgoing edges. On triples of symmetric
matrices define

    (Phi X)_k=(1/2) sum_(h,b: h'=k) U_(h,b) X_h U_(h,b)^T.

Phi is trace-preserving, maps the identity triple to itself, and is a
contraction for the sum of squared Frobenius norms. Start X0 in carry 2 at
(w,w)(w,w)^T and zero elsewhere. The Cesaro mean of Phi^i X0 converges to a
PSD fixed triple Sigma (a finite-dimensional contraction has semisimple
peripheral eigenvalues).

For a fixed triple, equality in the Frobenius contraction forces equality of
the two incoming transported matrices at EACH vertex. Thus every edge obeys

    Sigma_k=U Sigma_h U^T.                                  (3)

Let P_h be the orthogonal projection onto ker Sigma_h. Equation (3) gives
P_k=U P_h U^T. It follows directly that Phi^*(P)=P. Therefore

    sum tr(P_h (X0)_h)=sum tr(P_h Sigma_h)=0.

The actual initial vector is in range Sigma_2; by (3) every reachable vector
is in the corresponding range Sigma_h. This is the step that a mere
peripheral-eigenvalue assertion or an assumed mixing statement would miss.

Let H_h be the PSD square of the functional r_h. The martingale variance is

    E S_K^2=sum_(i<K) sum_h tr(H_h (Phi^i X0)_h).

Divide by K and use (2). Then sum_h tr(H_h Sigma_h)=0. Each term is
nonnegative, so r_h annihilates range Sigma_h. The support result proves
that EVERY reachable reward is zero, with no strict spectral contraction,
no finite-group assumption, and no restriction on the dimension.

## A signed multiplication-by-three cycle forces the odd drift to vanish

For j>=1 and r in [0,2^j), let R_[r,j]=R_b0...R_b(j-1), retaining all j bits,
including its leading zeros, and define f_j(r)=w^T R_[r,j] v. The reached
state after reading r has h=floor((3r+2)/2^j) and output residue
r'=(3r+2) mod 2^j. Its zero reward says

    f_j(r')=(-1)^h f_j(r).                                 (4)

Put M=2^j and s=r+1 in {1,...,M}. The residue map becomes multiplication
by 3 on these representatives: s'=3s-hM, h=floor((3s-1)/M).
For j>=3 the orbit of s=1 is exactly the residues congruent to 1 or 3 modulo
8. It has length 2^(j-2), and its sum is

    sum s = 2^(j-1) (2^(j-2)-1).

To justify the orbit description, v2(3^(2^k)-1)=k+2 for k>=1 follows by
factoring successive differences of squares. It gives order 2^(j-2);
all powers of 3 lie in the two stated classes, which have that same size.

Summing 3s-s'=hM around the orbit gives

    sum h = 2 sum s/M = 2^(j-2)-1,

which is odd. Multiplying the signs in (4) around this cycle forces

    0=f_j(0)=w^T R0^j v,                  every j>=3.       (5)

An invertible matrix's positive-power tail spans the same cyclic space as
all its powers: Cayley-Hamilton has a nonzero constant term. Hence (5)
implies w^T v=0. But w=P_Fix(R1) v gives w^T v=||w||^2, contradicting w!=0.
This completes the zero-common-mean case, and L8306 completes the theorem.

## Tests, controls and limits

`evidence/main.py` checks the signed cycles through j=16, the exact
finite-numeral expansion and variance identity through K=10, and centered
modulo-5,7,11,13,17 permutation examples with noncontracting carry sections.
Every such example has positive stationary reward variance and an actual
m violating (1). These are interface tests; the general support lemma and
cycle calculation above carry the all-dimensional proof.

The number 3, offset 2, odd-tail family and positive actual leading digit are
used explicitly. This theorem has not been transported to 3n-1 or 5n+1.
Their bounded cycles remain compatible with weak properness. The tested
3n+1 segments are finite segments of actual integers; no changing family of
starts is claimed to be one divergent orbit. A singular PSD readout is covered
only when the digit maps preserve that form and hence descend to genuine
orthogonal maps on its quotient. General affine maps with a PSD readout are
not covered.

The peripheral obstruction: strict carry contraction is
sufficient but not necessary. Centering makes the exact native difference a
martingale, and a one-sided pathwise bound is stronger than cancellation of
its averaged second moments. The balanced finite covariance channel retains
the initialized support even on its peripheral space. The signed cycles then
use the arithmetic that an arbitrary coherent section does not encode.
