---
name: theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_proof
desc: "Native carry moments and odd-tail drift contradict each other under strict cross-moment contraction."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_proof

Standing: author-derived theorem. This is a conditional exclusion of a
nonempty open class of digit rotations, for every seed and translation. It
does not require parity-tilt decorrelation, does not classify the exceptional
pairs, and does not construct a weak proper value or prove L529.

## 1. A finite condition on the two rotations

Let R0,R1 be real d-dimensional orthogonal matrices. On triples of d by d
matrices, use the sum of squared Frobenius norms. Consider these six directed
edges, whose labels are input bit b and output bit e:

    old h   new k   b   e
      0       0    0   0
      0       1    0   1
      1       0    1   1
      1       2    0   0
      2       1    1   0
      2       2    1   1

Define a linear operator A by adding Rb Z_h Re^T / 2 to output block k
for each edge. Each vertex has two incoming and two outgoing edges, so A is
a contraction in this norm. Assume

    spectral radius(A) < 1.                                  (C)

This is a finite matrix condition of dimension 3d^2. It can be certified
without numerical eigenvalues. Define D by taking the difference of the two
unaveraged incoming terms in each output block. Then

    ||Z||^2 - ||A Z||^2 = ||D Z||^2 / 4.

Consequently [D; D A; ...; D A^(r-1)] having full column rank proves
||A^r||<1 by compactness. For rational matrices, full rank modulo one prime
not dividing a denominator proves full rank over the rationals.

For R0 the x-axis rotation with cosine 3/5 and sine 4/5, and R1 the y-axis
rotation with cosine 5/13 and sine 12/13, the exact script
`evidence/main.py` gives rank D=26 and rank [D;D A]=27 modulo 1000003.
This proves (C), including an open neighborhood of this pair. The identical
rotation control and the modulo-five pair from L8296 fail the test, as they
must; no conclusion below is extended to them.

Condition (C) also implies rho((R0+R1)/2)<1. Otherwise equality in the
triangle inequality gives a nonzero complex u with R0 u=R1 u=lambda u,
|lambda|=1. The constant triple Z_h=u u* is then fixed by A, contradicting
(C). Real and imaginary parts give a nonzero real fixed triple if needed.

## 2. Fair-word moments

Write G_b(z)=R_b z+c_b and Rbar=(R0+R1)/2. Center at

    mu=(I-Rbar)^(-1)(c0+c1)/2,
    a=z-mu,  v_b=R_b mu+c_b-mu.

Then v0=-v1. Let V be the smallest common R0,R1-invariant real subspace
containing v0; orthogonality makes it invariant under their inverses too.
For a fair independent digit word of length K, from any fixed initial state,

    E a_K=O(r^K),
    E a_K a_K^T=K Sigma+O(1),                               (1)

for some r<1, where Sigma is the orthogonal projection of v0 v0^T onto the
fixed space of Phi(X)=(R0 X R0^T+R1 X R1^T)/2. To verify (1), the exact
second-moment recursion has inhomogeneous term v0 v0^T plus an exponentially
decaying term coming from E a_K. Phi is a contraction, so its peripheral
eigenvalues are semisimple, sums of its powers are K times its fixed-space
projection plus O(1), and the assertion follows.

Sigma is PSD, invariant under each rotation, and positive definite on V.
Indeed its kernel projector P commutes with each rotation and is fixed by
Phi. Orthogonal projection therefore gives

    ||P v0||^2 = tr(P v0 v0^T)=tr(P Sigma)=0.

Thus the kernel is perpendicular to the common invariant span V. Conversely
Sigma is supported on V by its Cesaro construction from v0 v0^T.

We also need, uniformly for finitely many initial states,

    E ||a_K||^4 = O(1+K^2).                                 (2)

Here is an elementary proof, not a central limit theorem. Put
dbar=(R0^T v0+R1^T v1)/2 and eta=(I-Rbar^T)^(-1)dbar. In coordinates
x=a+eta the translations t_b=v_b+(I-R_b)eta satisfy

    (R0^T t0+R1^T t1)/2=0.

Hence E[||x_next||^2 | x]=||x||^2+tau^2 for a constant tau^2. In the
fourth-power expansion the only cubic term has coefficient equal to the
displayed zero vector. All remaining increments are bounded by C(1+||x||^2).
Summing gives (2), and also E||a_K||^2=O(1+K).

## 3. The carry chain uses actual finite numerals

In the low-to-high digit computation of 3m+r, with current carry h, the carry rule is

    e=(3b+h) mod 2,  h_next=floor((3b+h)/2).

Reversing these edges gives precisely the table in Section 1. Start its
high-to-low chain with h uniform in {0,1,2}, choose each of the two outgoing
edges with probability 1/2, and initialize

    x_0=s=z(1),  y_0=z(3+h).

At an edge apply x_next=G_b x and y_next=G_e y. After K steps, condition on
the final carry being r. The pair is exactly

    (x_K,y_K)=(z(m),z(3m+r)),
    m uniform in [2^K,2^(K+1)).                             (3)

Every such m has exactly one reverse path for each chosen r, each of
probability 1/(3*2^K). The initial leading prefix is retained: the second
numeral starts at 3+h, rather than at a free seed. The unconditioned input
word is uniform. The output bits are fair independent bits even conditional
on the initial carry, because each vertex's two outgoing edges have output
labels 0 and 1. Thus both marginals satisfy the O(K) second-moment and
O(K^2) fourth-moment bounds above. Conditioning on one final carry costs at
most a factor of three for these nonnegative moments.

All conditional first moments are bounded uniformly in K. For completeness,
their unnormalized block vectors obey an affine recursion f_next=B f+g,
where B is a contraction: every transition is orthogonal and the carry
chain is doubly stochastic. The carry probabilities are constantly 1/3,
so g is constant. In finite dimension this recursion is a bounded sequence
plus K times the fixed-space projection of g. Its first-moment magnitude
is O(sqrt(K)) by the second-moment bound, ruling out the linear term. Hence
f_K=O(1). This argument permits unit eigenvalues and needs no further
unproved arithmetic-mixing assumption.

Now let M_h(K)=E[x_K y_K^T 1_(carry=h)]. Its exact affine recursion is

    M(K+1)=A M(K)+F(K),

where F(K) is bounded, since it consists of the bounded conditional first
moments and constant translation terms. By (C),

    M_h(K)=O(1)                                             (4)

for every carry. This is the native cross-moment estimate that replaces the
rare-parity argument for this class.

## 4. Long odd tails contradict (C)

Suppose W(n)=L(n)+||z(n)||^2 were weak on every native edge n>=3. Let
w be the orthogonal projection of c1 onto Fix(R1). If w=0, all powers
G1^k s are bounded. The actual finite Collatz segments from 2^(k+1)-1 to
2*3^k-1 then contradict W>=L. Thus w!=0.

For a fixed m>=1, the native odd edge from (m+1)2^k-1 to
(3m+3)2^(k-1)-1 compares G1^k z(m) with G1^(k-1) z(3m+2). The exact
orthogonal decomposition gives

    ||G1^k z||^2=k^2||w||^2+2k<w,z>+O_z(1).

After division by 2k, weakness therefore forces

    g(m)=<w,z(3m+2)-z(m)> <= ||w||^2                       (5)

for all m. Length differences are bounded for fixed m and disappear in this
limit. The finite starts in these comparisons are positive and exceed two.

Because c1=(I-R1)mu+v1, we have w=P_Fix(R1) v1, hence w belongs to V.
It is nonzero, so a=w^T Sigma w>0. Condition the carry chain on final
carry two. By (1), (3), (4), and nonnegativity of the y-square term,

    E g(m)^2 >= a K-O(1),
    |E g(m)|=O(1),
    E g(m)^4=O(1+K^2).                                    (6)

But (5) bounds the positive part of g uniformly; bounded E g then also
bounds E|g|. Holder interpolation gives

    E g^2 <= (E|g|)^(2/3) (E g^4)^(1/3)=O(K^(2/3)),

contradicting (6). This excludes every seed and both translations for the
fixed rotations whenever (C) holds.

## 5. Exact remaining boundary and controls

The exceptional case rho(A)=1 remains. Its peripheral space consists of
coherent matrix sections across the six carry edges; merely failing the
rank test does not produce an interpretation. The modulo-five representation is an exact exceptional control; its coherent sections are retained in the evidence. Already retained full native covariance
identities exclude that fixed pair by a different argument.

This theorem supplies a reusable finite necessary test before searching
translations or invariant sets. It does not prove the parity-conditioned
gain estimate, does not extend this matrix condition to singular or
expanding maps, and does not supply the four invariant sets needed by the
whole-target construction.

The use of 3x+1 is explicit in both the carry machine and the odd-tail
comparison (5). A 3x-1 rule changes the affine constant and tail relation.
A 5x+1 rule changes the carry machine and the exact suffix relation. No
control orbit is asserted divergent, and bounded cycles remain compatible
with weak properness. Every stochastic average above is over actual finite
numerals of positive integers, not over a 2-adic orbit.
