---
name: research/models_computation/guarded_mod8_termination/joint_configurations/remaining_tests
desc: "Actual modulo-nine support, exact rate probes and the unresolved positive-integer recurrence."
tags: []
sources: []
created: 2026-10-24T23:53:22Z
updated: 2026-10-24T23:53:22Z
---

# research/models_computation/guarded_mod8_termination/joint_configurations/remaining_tests

## Actual modulo-nine fibers

For the K=8 wall, all later block endpoints are 1 modulo 9. Its cyclic
parity phases visit exactly {1,2,4,8} modulo 9. A mask for 5 or 7
therefore has zero acceptance on this wall and all its phase shifts.
Masks 0,3,6 are excluded by the unit domain. 'Nine classes on K=8' is
not a single feasible relevance test.

For the actual K=8 tail, S3 x Aff(Z/9) has group order 324 and joint
period 40455030. Its 648 decorated counts range from 61944 to 63091.
The exact smallest bracket lower bound is

    (26944/1000)/648 - 26*(63091/40455030)
      = 2013628/1950510375 > 0.

Thus the modulo-9 product test passes for the actual accessible phases.
L1221 and L1222 handle
the relevant length classes; a small atom in an unconditioned length
mixture is not used.

The alternative centers sigma=(110)^K 0^k are expanding for suitable K
and have residue -5/2^k modulo 9. The exact arithmetic first test takes
K=max(2,6k+2), k=0,...,5, and gives residues 4,2,1,5,7,8 respectively.
Their denominators are in `evidence/assets/reference_tables.json`, under
`reader.unit_centers`. In particular the last
three examples are enormous; no group-tail bracket on them was computed
or proved here. Existence of a center in a residue class does not imply
normality of its tail. These missing brackets remain explicit inputs.



## Arctic and exponential rate probes

The rate idea is a sufficient comparison only AFTER specifying the
accepted entrance/exit configuration and proving a compatible lower
rate for the actual top words. A norm upper bound on a periodic product
does not provide those inputs. Zero iid rate also remains a separate
case; the weighted killed example in L1226 already shows why a
linear-rate approximation can miss unbounded contributions.

The arctic rate probe uses explicit finite matrices. L1201
specifies a class rather than a retained list of numerical witness pairs,
so the test uses two explicit sparse members and one dense 3-by-3 pair:

1. Diagonal max-plus matrices giving max(C_0,C_1).
2. The S3 permutation supports with weight 1 on every 0 edge and 0 on
   every 1 edge, giving C_0 when all endpoints are allowed.
3. The dense three-state matrices displayed below.

$$
M_0=\begin{pmatrix}2&0&1\\1&0&0\\0&1&0\end{pmatrix},
\qquad
M_1=\begin{pmatrix}0&2&0\\1&0&1\\2&0&0\end{pmatrix}.
$$

The periodic rates on K=6 are computed exactly as the maximum cycle
mean of the full period product divided by 545746. They are 1/2, 1/2,
and 467782/272873 respectively. The first two iid rates are exactly
1/2 by the fair-bit law. For the dense pair, three seeded 262144-bit
experiments give the exact finite ratios 449502/262144,
449193/262144 and 449408/262144. The sampled brackets using
log_2(a)>5151/250 are all positive. The evidence recomputes the integer
path maxima and sample lengths. This is a promising first test, not a proved dense iid
rate bound. No rewrite inequalities are asserted for these test matrices.

The subadditive upper-bound mechanism survives: average all offsets of
length-ell partitions to bound a long path by window weights, and let
ell grow for a fixed model. What remains unproved for the general route
is the compatible accepted lower-rate estimate and its finite
configuration comparison, plus a wall supply and the zero-rate cases.
The result is therefore OPEN at those inputs, not 'reduced for every
arctic/exponential interpretation' in an unconditional sense.

## Direct positive-integer recurrence

The direct route asks whether there is an infinite positive integer
sequence with a_j in {5,6}, odd nu_j, and

    nu_(j+1)=(3^(2a_j+1) nu_j+1)/2^(3a_(j+1)+2).

Putting w_j=2^(3a_j+2)nu_j gives

    w_(j+1)=lambda_(a_j) w_j+1,
    lambda_a=3^(2a+1)/2^(3a+2)>1.

This makes the real expansion especially transparent, but does not solve
the integer divisibility constraint. In fact the exact identity is

    w_N/(lambda_(a_0)...lambda_(a_(N-1)))
      = w_0 + sum_(j=1..N) 1/(lambda_(a_0)...lambda_(a_(j-1))).

For a positive starting value the left-hand boundary term has a positive
real limit. Dropping it in an inverse-limit argument is false, even with
these particular powers-of-three multipliers. Periodic coding would force
a negative fixed point; an aperiodic integer coding is still not excluded.
The missing input is a theorem ruling out that infinite divisibility path,
not a contraction or real-sign observation. This is unknown here.
