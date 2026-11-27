---
name: theory/g0_cycles/L11649_two_clock_lag_interpolation/_proof
desc: "Exact argument and scope of L11649."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11649_two_clock_lag_interpolation/_proof

***

Write A=sum e and extend S by S_(j+K)=S_j+A. Define

\[
 \gamma_0=\frac{2^r-1}{2^b(2^g-1)},\qquad
 \gamma_t=\frac{2^g-2^r}{2^g-1},\qquad
 H_j=S_{j-t}+rI_j.
\]

At the lower clock level, a+c=L. At the upper level,
a*2^g+c=2^r L. Consequently the exact prefix identity is

\[
 Z_j=\gamma_0 2^{S_j}+\gamma_t2^{S_{j-t}}=2^{H_j}.
\]

Dividing the corresponding weighted values by Z_j gives precisely the two
rows in the statement. They are strict convex combinations: the weights are
positive and sum to one, including the upper row because
2^(g-r)a+(2^(g-r)-1)=L.

Since B_(j+1)-B_j=e_j-e_(j-t)=g(I_(j+1)-I_j), the target difference
H_(j+1)-H_j=f_j lies between the two positive exponents e_j and e_(j-t).
Also H_(j+K)=H_j+A, so f has the original total A. Multiplying each source
edge by its prefix weight gives

\[
 m Z_jY_j+dZ_j
 =\gamma_0 2^{S_{j+1}}X_{j+1}
   +\gamma_t2^{S_{j+1-t}}X_{j+1-t}
 =Z_{j+1}Y_{j+1}.
\]

This proves every literal edge and cyclic closure before any integrality
claim. No symbolic word is substituted for its actual fixed point.

Subtract X_(j-t) in each row. The remaining coefficient of
X_j-X_(j-t) is a/L or 2^(g-r)a/L. As L is odd and
gcd(L,a)=2^gcd(g,r)-1, the denominator after reduction is exactly N in
both cases. This proves the integer-admission equivalence with all prime
powers. In the lower row a is odd and c is even; in the upper row the
first coefficient is even and the second odd. Their numerators are odd
on an odd integer source. Dividing by odd L therefore leaves odd integers
whenever division is exact. The target edges then have exact valuations f_j.

Distinct phases of a primitive deterministic odd cycle have distinct values.
Because 0<t<K, each row mixes two distinct phases. Every Y_j is strictly
between min X and max X, so the two claimed strict extrema follow on the
finite cycle. The actual period divides K. If it is proper, period pays
rank; otherwise the strict maximum decrease pays rank. When min X>1 the
target also avoids 1. None of this treats a repeated presentation as a
smaller original period.

For the inverse retain the source word and t,r. Let C_j be the usual
numerator of the t-edge segment from j-t to j:

\[
 2^{B_j}X_j=m^tX_{j-t}+dC_j.
\]

The target row and this equation give

\[
 X_{j-t}=
 \frac{(\gamma_0 2^{B_j}+\gamma_t)Y_j-\gamma_0dC_j}
      {\gamma_0m^t+\gamma_t}.
\]

The positive denominator is nonzero. This recovers every original phase
with its original forcing. It is an inverse on the admitted decorated
image, not a claim about arbitrary decorations on arbitrary targets.

The argument also explains the controls. For multiplier five, the source
word (1,3,3) through 17 fails the integer residue condition; (1,1,5)
through 13 admits a descent to another multiplier-five cycle. The retained
minus cycles through 5 and 17 have no eligible two-level lag. The theorem
does not exclude those cycles unchanged. Its ordinary use is conditional
on both the clock and source-residue hypotheses.
