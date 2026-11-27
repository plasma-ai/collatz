---
name: theory/models_computation/sparse_transport/L8074_large_index_small_lifts/_proof
title: "Large binary window index can coexist with unit lifts — proof"
desc: "Proof of large binary window index can coexist with unit lifts."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:01:35Z
---

# Large binary window index can coexist with unit lifts — proof

Every nonzero linear functional on F_(2^r) takes the value one at
2^(r-1) field elements. Two distinct nonzero F2-linear functionals are
independent, and both take the value one at 2^(r-2) elements. The
functionals x -> ell(a^m x) are distinct: if two agreed, multiplication
by their nonzero difference would force ell=0. The zero element never
contributes. Therefore VV^t=2^(r-2)(I+J).

The eigenvalues of I+J are 1, with multiplicity p-1, and p+1=2^r.
Taking the square root of its scaled determinant gives
|det V|=2^((r-2)2^(r-1)+1). Also VJ=2^(r-1)J, which verifies the
stated inverse by multiplication. Each inverse column has 2^(r-1)
positive entries 2^(1-r), and 2^(r-1)-1 negative entries of that
magnitude. For every binary t, each coordinate of tV^(-1) lies in
[-1,1]. Membership in the row lattice makes these coordinates integral.

All subsequent windows repeat, so even N=Kp rows for arbitrary K give
the same index. Its logarithm grows as (p/2)log2 p, ruling out a uniform
linear bound on log2(index). Nevertheless all later windows have
relative lift budget one. The gap g=6 is enough for the native monic
test since B^6<A^5(A-B).

The last row of 2V^t-J is c. The inverse identity gives
cV=2^(r-1)e_(p-1). The entries of c are +/-1, its sum is one, and
its norm is p. Its last-coordinate impulse rotates through the columns
of the periodic matrix, proving the isolated boundary. At width p-1
the kernel has dimension one, so its primitive generator c proves that
the first boundary content is exactly 2^(r-1).

For native B=2^63, u=floor((r-1)/63)+1<=p gives the cleared boundary
carry T_u=A^(u-1)2^(r-1), of valuation r-1<63u. Thus large boundary
content, like large index, is not itself an obstruction to selection.
These periodic test families do not supply a single infinite native path.
