---
name: research/g0_cycles/changing_mass_trace/affine_repair
desc: "An explicit dyadic affine repair of the 918-letter obstruction succeeds rationally and retains the integer target-selection gap."
tags: []
sources: []
created: 2026-10-26T06:06:41Z
updated: 2026-10-26T06:06:41Z
---

# research/g0_cycles/changing_mass_trace/affine_repair

***

The positive-mixture obstruction of [[theory/g0_cycles/L2901_support_cover_obstruction/_index|L2901]] permits
translations as a possible repair. This exact test shows why its conclusion
must remain restricted to positive synchronous mixtures. It is an author
calculation on one fixture, not a source-coverage theorem.

It would be incorrect to extend the preceding obstruction to arbitrary
affine operations. The critical fixture has a smaller-maximum target

    v_i=floor((i+1)*485/306)-floor(i*485/306).

The exact check gives gcd(rho(v),D)=1 for D=2^485-3^306, and also
gcd(rho(w),D)=1. Since the source conductor is D times a factor coprime
to D, the source's reduced denominator q is a multiple of D. An explicit
dyadic affine loop therefore exists. If x_0=n/q, y_0=m/D, choose

    c_0 = (q/D)*m*n^(-1) modulo q,
    c_i = c_0*2^(E(i)-V(i)),
    d_i = y_i-c_i*x_i.

d_0 is an integer. The identities

    2^v_i c_(i+1)=2^e_i c_i,
    2^v_i d_(i+1)=3d_i+1-c_i

show that every c_i,d_i is dyadic and returns after K steps. The checker
verifies all 918 rows, exact return, negative offsets, min y>3, and
max y<max x. Thus this is an actual rational repair of the positive-mixture
obstruction, using the already-held affine reconstruction tool.

Its arithmetic input is D|q, not an integer-source supplier. On a source
with q=1, reaching the same literal target would instead require the target
itself to be integral; here its denominator is D>1. No argument above proves
gcd(rho(w),D)=1 uniformly for arbitrary source words or for all integer
countercycles. Promoting the exact fixture's gcd to such an assertion would
be the missing target-selection theorem. The repair therefore exposes the
same full-conductor gap, rather than closing it.

The [[research/g0_cycles/changing_mass_trace/evidence/_index|shared checker]] reconstructs the source,
target, initial coefficient and every transported affine row. The relevant
general [[research/g0_cycles/affine_reconstruction/_index|affine reconstruction
framework]] explains why closed target integrality is still a separate input.
