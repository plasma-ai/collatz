---
name: theory/models_computation/weak_proper_interpretations/L8302_three_dimensional_orthogonal_obstruction/_proof
desc: "Carry-section rigidity excludes irreducible O(3) pairs; complement tails and a scalar cycle exclude reducible pairs."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8302_three_dimensional_orthogonal_obstruction/_proof

Standing: author-derived complete class exclusion, using the native
carry-variance theorem in [[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_index|the native carry-variance theorem]]. This extends the held
two-dimensional and fixed-pair results. It is not a proof of boundedness,
not an independent review, and not a claim about dimension four or higher.

Let z(1)=s, z(2m+b)=R_b z(m)+c_b, with R_b in O(3), and let
W(n)=floor(log2 n)+||z(n)||^2. There is no choice of s,c0,c1 for which W
is weak on every native shortcut 3x+1 edge n>=3.

## 1. Irreducibility forces the carry cross-moment gap

Use the six-edge carry operator A from [[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_index|the native carry-variance theorem]]. Suppose
R0,R1 have no proper common invariant real subspace and rho(A)=1.
Since A is a contraction, it has a complex eigenvector Z=(Z0,Z1,Z2) with
unit eigenvalue lambda. Equality in the norm contraction forces, for each
edge h->k with labels b,e,

    R_b Z_h R_e^T=lambda Z_k.                               (1)

In particular all Z_h have the same nonzero norm. At vertex zero the input
matrices of the one-edge loop and the two-edge loop are R0 and R1 R0.
Consequently H=Z0 Z0* commutes with R0 and with R1 R0, hence with both
generators. Its real symmetric part is scalar by real irreducibility.
Its imaginary part is i times a real skew-symmetric commuting matrix.
A nonzero real skew-symmetric matrix in dimension three has a one-dimensional
kernel, which would be a common invariant subspace. Thus H is a positive
scalar multiple of I. Each Z_h is invertible.

Taking determinants in the vertex-zero one-edge loop gives lambda^3=1.
The two-edge loop at that vertex gives

    (R1 R0) Z0=lambda^2 Z0 R1^2.                            (2)

Its determinant forces det(R0)det(R1)=1. If both determinants are negative,
replace both R_i by -R_i. This changes neither A nor common invariant
subspaces and puts both matrices in SO(3). Thus only SO(3) needs analysis.

Write A0=R0 and B0=R1 for this paragraph. Neither is the identity, and their
rotation axes are not parallel, by irreducibility. If lambda!=1, the
one-edge loops imply similarity of A0 to lambda A0, and of B0 to lambda B0.
Their traces are therefore zero. Both rotations have angle 2*pi/3, with
oriented unit axes u,v.

If lambda=1, the vertex-zero loop relations imply for every k>=0

    tr(B0 A0^(k+1))=tr(B0^2 A0^k).

Cesaro averaging in k uses the orthogonal projection onto the axis of A0.
If b is the cosine of B0's angle and c=u dot v, the resulting equality is

    b+(1-b)c^2 = (2b^2-1)+(2-2b^2)c^2.

Since c^2<1, this gives b=1 or b=-1/2. The identity case is excluded, so
B0 has angle 2*pi/3. The same argument at vertex two, whose one-edge loop
is B0 and whose two-edge loop has input A0 B0 and output A0^2, proves that
A0 also has angle 2*pi/3.

Thus in all cases both rotations have angle 2*pi/3, with oriented axes
chosen to make that angle positive. Equation (2) gives tr(B0 A0)=0 because
tr(B0^2)=0. Rodrigues' formula at these angles yields

    tr(B0 A0)=(3/4)(3c+1)(c-1).

Parallel equal axes are excluded, so c=-1/3. This leaves one simultaneous
orthogonal-conjugacy class of ordered rotation pairs. Representatives are

    A0 = [[0,0,1],[1,0,0],[0,1,0]],
    B0 = [[0,0,-1],[-1,0,0],[0,1,0]].

Their oriented axes are (1,1,1) and (1,-1,-1), after normalization.

The carry graph has the closed path

    0 -> 0 -> 0 -> 1 -> 2 -> 1 -> 0,

with input word 000011 and output word 001001. Applying (1) around this
loop would make its input and output products similar because lambda^6=1.
But their exact traces are

    tr(B0^2 A0^4)=-1,
    tr(B0 A0^2 B0 A0^2)=3.

This contradiction proves rho(A)<1 for every real-irreducible pair in O(3).
The carry-variance theorem now excludes all seeds and translations for
every such pair. There is no residual tetrahedral exception.

The explicit rank replay for the representative pair gives ranks 22,26,27
for D, [D;DA], [D;DA;DA^2], in agreement with this trace contradiction.
Its complement-tail condition also fails already at h=3, since
P_bar(3)v has inner product -1 with v=(1,-1,-1), while P_bar(9)v=v has
inner product 3. These are counterexample tests, not substitutes for the
classification argument.

## 2. Reducible pairs reduce the fixed drift, not the whole readout

An orthogonal reducible pair in dimension three preserves a real line and
its orthogonal plane. Write their restrictions as (epsilon_b, M_b), where
epsilon_b is +/-1 and M_b belongs to O(2). Let w=P_Fix(R1)c1.
If w=0, bounded odd powers already contradict the all-ones fuel test.
For w!=0 the long-odd-tail derivation gives

    <w,P_bar(3h)w> <= <w,P_bar(h)w>                          (3)

for all h>=1, where the complement digit maps are R1 for a zero and R0
for a one. To derive this from the native odd-tail bound, set
m_N=2^N-(h+1). The numerals of m_N and 3m_N+2 have fixed leading
prefixes, long one runs, and bottom words complementing h and 3h.
Their leading affine drifts are P_bar(h)w and P_bar(3h)w; the second
prefix, which may start with 10, changes only a bounded term. Divide
the native scalar tail bound by N and let N tend to infinity. Padding
with leading zeroes in a complemented word does not change its action
on w, since R1 w=w. We will force R0 w=w directly from (3); there is no inference
that the individual summands of the quadratic readout are weak.

If M1 has no fixed vector, the plane component of w vanishes. For h=1,
the left side is the line square, while the right side is epsilon_0 times
that square. Thus the line component is fixed by R0.

If M1=I, the full R1 is scalar on each of the line and plane, so it commutes
with R0. For b_j=<w,R0^j w>, (3) gives b_popcount(3h)<=b_popcount(h).
The integers h=5,23,11 have count pairs (2,4),(4,3),(3,2), forcing
b_2=b_3=b_4. Concatenate each word with 2^j-1 across a zero gap
of length at least j+3. No carry crosses the gap, so both counts
increase by j. Hence b_j is constant for all j>=2. The sequence
of its first differences obeys the characteristic recurrence of R0,
whose last coefficient is nonzero. Running it backwards gives b_0=b_1. Hence R0 w=w.

The remaining case is a plane reflection M1. Its fixed component of w is
horizontal after a plane rotation. If M0 is a reflection, h=1 in (3) gives
on both line and plane a nonnegative difference

    ||w_part||^2-<w_part,R0 w_part>.

Both differences must vanish. If M0 is a rotation, use h=35 and 3h=105.
On the plane, the complemented words act on the horizontal fixed vector as
M0 and I respectively. This follows either by the reflection identity or
the exact exponent counts kappa(35)=1, kappa(105)=0. On the line the numbers
of one bits are three and four, so their actions are epsilon_0 and 1.
Again the two nonnegative differences sum to at most zero. Hence R0 w=w.

Finally the long odd tail followed by the even weak edge forces
<w,c0>>=0. The scalar u(n)=<w,z(n)>/||w||^2 then satisfies

    u(2m)>=u(m),
    u(2m+1)=u(m)+1,
    u(3m+2)<=u(m)+1.

These contradict the retained finite positive-weight cycle

    47 ->31 ->62 ->41 ->20 ->13 ->26 ->53 ->107 ->71 ->47.

The arrows are lower bounds on u, of weight zero except 41->20 of weight
-1 and 26->53,53->107 of weight +1, giving total weight one. Every argument
is a positive integer and every needed native comparison is above the tail.
This finishes the reducible case and hence all of O(3).

## 3. Remaining construction gap

An orthogonal construction now needs dimension at least four and cannot
satisfy the strict carry cross-moment gap. Dimension four is not ruled out
by this proof: the modulo-five permutation example, after removing the
common fixed line, is a natural exceptional representation to test. Its
already held full native covariance certificate excludes that particular
pair, but not every four-dimensional pair.

The singular and expanding affine construction branches also remain open.
No interpretation or four companion invariant sets have been supplied.
The whole-target sketch and L529 remain open. The controls and finite-integer qualification are those stated in
the carry-variance proof; the new trace calculation alone says nothing
about the boundedness of any arithmetic map.
