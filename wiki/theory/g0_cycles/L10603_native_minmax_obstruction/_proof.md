---
name: theory/g0_cycles/L10603_native_minmax_obstruction/_proof
desc: "The native 3x+5 source through 347 blocks every translated min-max and dyadic affine rotation-word descent at its counts, while one-unit window widening repairs it."
tags: []
sources: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:11:44Z
---

# theory/g0_cycles/L10603_native_minmax_obstruction/_proof

***

The source and lower target phases are displayed in the proof of L10600;
their rows, exact valuations and seams are checked directly. A complete
finite census starts every positive odd integer below 3397 and follows
its accelerated 3x+5 orbit for at most 17 odd steps, retaining only closed
cycles all of whose phases are below 3397. Every sought lower cycle is
contained in this range and is found from each of its phases. Retain only
closed primitive length 17 words of sum 27, and identify rotations. The
only class is the one through 187. Since gcd(17,27)=1, no proper repetition
can have these presented counts. This proves uniqueness in the whole
stated same-count slice, not merely in a selected height family.

L10599 implies that every min-max word has each letter at most max(e)=4.
The lower word has a letter 5. This excludes every rotation, every finite
support, every integer constant shift and every iterated expression of
the stated class. Iteration cannot enlarge the original window bounds.

For the affine obstruction, let M_ij=e_(i+j), with indices modulo 17.
Exact rational elimination gives det(M)=2147495787=27*79536881 and

    M^(-1)v=(47503485,-24064892,338508,12027641,-9739210,
      57002423,-31040423,-53074068,32588945,-4485557,
      -15553873,8038999,34699792,15331521,9894258,
      -50091101,50160433)/79536881.

Every displayed coefficient has reduced denominator 79536881. A dyadic
coefficient vector cannot equal this unique vector. Rotation permutes
coefficients and preserves the obstruction. The coefficient sum is one,
as follows by summing the equations, so allowing arbitrary dyadic linear
combinations rather than affine ones adds no solution.

The exact maximum excess of a target window over the source range is
one, computed over all 17 starting phases and all lengths 1 through 16.
A second, source-only enumeration generates every positive composition
of 27 into 17 parts satisfying those window guards. At width zero it
finds the stated 947852 words and at width one 3277651. Full native
admission uses d=5077565/gcd(5077565,5)=1015513. Carry reduction at this
entire modulus gives respectively 17 and 34 words, with the two stated
cycle classes. A separate scalar implementation replays the accepted
records. The lower class has the exact height and full-D witness in
L10600, so the successful repair does not stop at an integer seed.

These finite checks are exhaustive on their stated domains. They do not
exclude arbitrary odd division, nonlinear combinations, changed counts,
or source-conditioned constructions. The width-one repair and the
coupled-level witness make those distinctions substantive.
