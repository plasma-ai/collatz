---
name: theory/g1_tower/L3325_wide_contact_image_stabilization
desc: |
  Full integral two-contact images have exact index |a|^p b^q and
  stabilize in degree p+q, or p+q-1 for normal constants, without
  a nonroot price conclusion.
tags: []
sources: []
id: L3325
statement: |
  Let p,q>=1, let f(z) be a rational-coefficient formal power series
  in z and g(z) a rational-coefficient formal power series in z^(-1),
  and let a be a nonzero integer and b a positive integer with gcd(a,b)=1.
  For N>=max(p,q), let K_N be the lattice of pairs A,B in Z[z],
  each of degree at most N, such that B+A f has zero coefficients
  of z^0,...,z^(p-1), and B+A g has zero coefficients of
  z^(N-q+1),...,z^N. Define
  I_N={(b^N A(a/b),b^N B(a/b)):(A,B) in K_N} subset Z^2.
  Then I_N subset I_(N+1). For every N>=p+q the image has
  rank two, its index in Z^2 is |a|^p b^q, and I_N=I_(p+q).
  Only the first p coefficients of f and first q coefficients
  of g enter the definition. If f(0)=0 and the constant coefficient
  of g is 1/t for a nonzero integer t, the same index and
  stabilization conclusions hold already for N>=p+q-1.
  The bound p+q cannot universally
  be replaced by p+q-1: p=q=1, f=g=0, N=1 has image rank one.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:50:00Z
updated: 2026-10-28T16:36:45Z
---

# theory/g1_tower/L3325_wide_contact_image_stabilization

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3325_wide_contact_image_stabilization/_proof|_proof]]: A primitive coisotropic lattice gives sharp local image determinants;
Bezout nesting then proves finite degree stabilization.

[[theory/g1_tower/L3325_wide_contact_image_stabilization/evidence/_index|evidence/]]: Exact integral-kernel images test the degree bound, signed and unit
evaluations, and retained roots at the same integer.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the index and stabilization for arbitrary rational jets. Its local
alternating-pairing argument is included, with no external theorem imported
as a premise. Finite exact calculations test the construction; they do not
supply its infinite quantifiers. No independent review is claimed.

The theorem bounds the useful degree enlargement of a complete integral
contact image. It concerns the full coefficient lattice before individually
dividing evaluated rows or taking an odd saturation. Those operations can
produce a different image and must be stated separately.

**Application to original forms.** Suppose an integral original pullback
maps an evaluated pair (x,y) to

\[
(U,V)=(3^S x,E x+2^{T-d}y),\qquad S\ge0,\quad T\ge d.
\]

For a=2^d and b=3^(d-1), with d>=1, the full original-image index at
every N>=p+q (or N>=p+q-1 under the normal constants) is exactly

\[
2^{T+d(p-1)}3^{S+(d-1)q}.
\]

Its common integer content therefore has no prime factors other than
2 and 3. Neither its common content nor the position of the lattice is
determined by the displayed index. In particular this is not an ordinary
price bound, a source-precision assertion for mismatching jets, or a
nonzero-value theorem.

The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/_index|reflection construction supplies the complete four-state contact setting]]
to which this degree bound applies. It does not replace
[[theory/g1_tower/L3324_matching_reflection_images/_index|L3324's distinct primitive-character image and one-bit price comparison]].
The original L3002 aligned lattice has not been identified with this family.
The four reflection contact states all have f(0)=0 and constant
coefficient g_0=1/2. Thus their full integral images stabilize at
degree 2h-1 when p=q=h.

**Controls and integrality.** This is algebra over the integers and local
integer rings. It holds at signed evaluation points and with multipliers
other than three. It consequently gives no Collatz exclusion by itself.
For any integer M, choose f=g=M. The full image contains (1,-M) at every
degree, by the Bezout polynomial in the proof. Thus the exact image index
and stabilization retain a root at that same M, including M=1 and M=7.
The ordinary positive-integer consumer still needs a separate nonroot form
and its paid original norm. Formal words and finite realizers do not provide
an infinite integer realization.

Normal constants alone also permit the same positive integer to be a root.
For M=1 or M=7 set
A(z)=a(1-2M)+2Mbz and B(z)=-Mbz. Expand -B/A at zero and infinity
to obtain f and g. Their constant terms are 0 and 1/2 respectively,
both contacts hold exactly, and the evaluated pair is proportional to
(1,-M). These are rational-jet controls; they do not assert that these
jets are Thue moments or are realized by a Collatz orbit.

**Verification.** The
[[theory/g1_tower/L3325_wide_contact_image_stabilization/evidence/_index|finite evidence checks full integral kernels, exact images, nesting and root controls]].
It uses exact integers and fractions, not a rational nullspace sampled as
though it were an integral basis.

## Roadmap

The stated image theorem is complete. A cofinal bound on a nonroot
original image class, with its actual source precision and full content,
remains open in the linked construction. Degree enlargement beyond p+q,
or p+q-1 for the normal constants, cannot improve the optimum over the
full image at fixed jets.
