---
name: research/g0_cycles/trace_integrality/source_descent/limits
desc: "Exact failures of monotone completion, denominator monotonicity, ambient independence and unrestricted rotation interpolation, with the missing inputs preserved."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/source_descent/limits

***

These are limits of specific implications. They neither refute L526
nor justify ending an ordinary-source construction at a target criterion.
The [[research/g0_cycles/trace_integrality/source_descent/_index|live sketch]]
keeps the existence step explicit.

## Integer strip completion

For unit forcing and a literal source, restrict each phase to integers
x_i<=z_i<=2x_i with v2(z_i) in {0,1}. The partial return uses

```text
F_i(z_i) = (m*z_i+2^v2(z_i))/2^e_i,
```

only when its image is an integer in the next strip. Its numerator is
strictly increasing: at two different integers the change is at least
m-1>0. The source and its double give two fixed points. Any interior
fixed point gives a literal target after dividing each phase by its
power of two, but may not have lower original rank.

The [[theory/g0_cycles/L2123_dyadic_strip_target_consumer/_index|dyadic-strip
consumer]] also distinguishes the exact prefix-weight congruence and a
literal partial return from its missing fixed-point supplier. The binary
strip here has a different source interval; no fixed-point existence
statement from that claim is assumed or refuted.

Order and the two endpoint fixed points do not force an interior one.
For 5x+1 through (17,43,27), the complete partial return has only fixed
points 17 and 34. Completing by floor((m*z+2)/2^e) creates the interior
cycle 18 -> 46 -> 29 -> 18 with effective additive terms (2,2,-1).
The required terms are (2,2,1). Its odd states (9,23,29) fail the last
literal row: 5*29+1=146, whereas 16*9=144. Restoration of literal
forcing is the false step of that rounded repair.

The full small-anchor strip tests on the changed-forcing controls have
14, 19 and 42 fixed points for b=233,499,2617, including endpoints,
but no certified smaller-maximum height target. For b=191,251,277
there are only the two endpoints. Scalar closure and rank-compatible
closure cannot be conflated. A 3-specific ordinary theorem would need
an additional input beyond partial monotonicity and endpoint closure.

## Arithmetic observables and actual words

For Delta_(t,a)=2^a-3^t in Z[1/6],

```text
Delta_(u+v) = 2^a_u Delta_v + 3^t_v Delta_u.
```

Negating a vector multiplies Delta by a unit. Thus the generated ideal
depends only on the lattice Zu+Zv. For determinant magnitude N>0,
that lattice contains (N,0) and (0,N), whence

```text
gcd(Delta_u,Delta_v) divides gcd(2^N-1,3^N-1).
```

This identity bounds shared prime information. It does not say that
source integrality affects target selection only at shared primes.
Independent CRT coordinates in an ambient module need not be independent
on its finite realizable-word subset. Even repetition of the ordinary
word (2) produces integral word (2,2) with a new determinant factor
seven; this is not a descent, but defeats a general prohibition on
producing new prime divisibility.

Likewise, the fact that target integrality is a property of its word
does not erase the ordered source data available to a selector. Full
Smith-image membership is stronger than scalar-integral target closure.
Replacing one by the other changes the problem rather than proving a
barrier. No independence heuristic is used as a premise here.

For a source split e=XYZ and swap YXZ, exact concatenation gives

```text
rho_(YXZ)-rho_(XYZ) = 3^|Z| (rho_YX-rho_XY),
rho_XY-rho_YX = rho_Y*Delta_X-rho_X*Delta_Y.
```

In a fixed length and total, a carry determines its word: recover the
first exponent from v2(rho-3^(K-1)), divide, and continue; the total
determines the final exponent. Thus zero commutator forces XY=YX.
This supplies a same-cell divisibility test, not an integral-swap
existence law.

For a related residue-count first test, define F(n,d) as the largest
residue multiplicity modulo d among all binary shortcut carry words
of length n. Their carries are generated recursively from [0] by
adjoining 3*c+2^i at step i, as well as retaining c. Exact enumeration
gives F(5,5)=8, F(8,13)=23 and F(16,6487)=23. Thus the uniform bound
F(n,d)<n fails even for these cycle determinants. This refutes that
particular bound, not an asymptotic estimate with different constants
or a theorem conditioned on one ordinary source. The executable
evidence regenerates each complete binary domain.

The exact full-prime-power source law in L2638 avoids these invalid
independence inferences. Its limitation is specific: primitive cut
orders can block every intermediate height, and adjacent-letter
rotation convex hulls have no new lattice points. Canonical rational
smoothing can leave those convex hulls but can introduce new denominator
primes, as the 59-to-5 example shows. A repair must provide further
relations among the same source's level sums, or supply a literal
closing window from its inverse residues and actual endpoint intervals.

The [[theory/g0_cycles/L2902_rational_binary_target_supplier/_index|refuted
rational binary-target supplier]] supplies a stronger caution about
denominator preservation: its forcing-59 source has no smaller nontrivial
binary target of any period with denominator dividing 59. Canonical
rational smoothing may leave that denominator class; its real maximum
descent therefore does not evade the arithmetic obstruction by itself.

## Coverage discipline for finite cycle searches

A capped trajectory cannot be marked fully resolved merely because its
visited states were cached. With cap four and starts 1,3,5, the graph
1 -> 7 -> 9 -> 3 -> 5 -> 3 can be missed entirely by such a cache,
although the start three returns in two steps. Valid found cycles
remain valid; nonexistence or exhaustive multiplier-domain conclusions
from that algorithm are unproved. The finite-maximum graph used here
evaluates every vertex and discards only an edge leaving its explicitly
bounded interval, so it avoids this failure.

The needed ordinary input is still the same trajectory's force-one
closure and size. The 233/499 controls retain coprime or even-gcd
counts and high normalized minima; the 191/277 controls retain full
complementary cancellation and global least rank. The 251 control is
least only inside its height class. None refutes an ordinary-only law,
and none may be passed by restricting the target to even-even totals.
