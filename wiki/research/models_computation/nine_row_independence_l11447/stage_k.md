---
name: research/models_computation/nine_row_independence_l11447/stage_k
title: A phase-aligned window removes ordinary nine-row failures
desc: "The signed window test and exclusion of ordinary rotations at nine rows."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# A phase-aligned window removes ordinary nine-row failures

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

Proposed computer-assisted result for [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. This depends on the arguments in C–J. It has local arithmetic checks, no outside review and no Lean verification.

## Main consequence

For the matrix of [[research/models_computation/nine_row_independence_l11447/stage_i|stage I]], let p > 3 be prime, q = 8/9 modulo p, and R the multiplicative order of q, with R > 2n. Use the large cutoff of J §1. **If R is not congruent to 4 modulo 8, every nine selected rows are independent.** The same conclusion holds for all allowed R in the zero-drift branch, in the sense that no nine-term relation can give such a grid.

Indeed all ordinary orbits are excluded below. In an exceptional orbit, m = gcd(D,R) is 4 modulo 8 and D/m is even. Hence 8 divides D and the exact power of 2 dividing R is 4. Using J, the only remaining possibilities for (m,f) are (4,1), (4,3), (12,1). Section 4 further restricts the actual gaps in those cases.

This leaves open the exceptional cases, the vast range below the cutoff, and arbitrary larger supports. It does not settle L11447 or the Collatz conjecture.

## 1. Input and the change to the test

As in I, after reversing and scaling, row i consists of the values y at offsets t + h_i on one tape with y_(u+1)/y_u = q^(u+x_u), x_u binary and 0 ≤ t ≤ 2n−2. Write W = W6 and M = M* of H §7 at support nine. Use

    n ≥ max(T8, U6, 6M², M(M³+W+10), (9! · 9^(9M³))^M).

Here T8 is from I and U6 from H. The prior results exclude smaller supports. We use J §1 and the lift of G. A nine-term failure yields increasing integers 0 = a0 < … < a8 = A < D/2 with gcd one and a return length d divisible by D. Set z_i = a_i/D. The bit densities μ_i of these nine tracks lie in [0,1] with spread fA/(D/m) ≤ 1/2. For every allowed rotation k the following complex rows are dependent on one period.

    exp(2πi k z_i t) w_i(t),       w_i(t) = q^(C_i(t)−μ_i t).

Here q = 8/9 in the reals and C_i counts bits. Extend periodically to all integer times. This is legitimate since both the carrier and the weight repeat and the relation is pointwise. The log increments of w_i are λ(μ_i−bit) with λ = log(9/8). We use only units k modulo D, hence every rotated gap x = ‖k(z_i−z_j)‖ is positive. In an ordinary orbit all units occur. The exceptional orbit supplies all units on one side of the character χ modulo 8, positive at ±1 and negative at ±3.

Let E(x) be the unadjusted upper step cost E0 from J §2, in real units, indexed by floor(80000x). The new claim for each singular rotation is

    Σ_{i<j} min(15, E(x_ij)) ≥ 28.                                      (K)

The old cap was 28. The main issue is a single very close pair. We choose a window centered where the two terms of the putative relation have nearly the same phase. They cannot cancel efficiently there. Controlling how this same window changes the other 35 tests is essential.

### The signed form of the cost

Take coefficients c_i of a nonzero complex row relation and apply a common nonnegative window b(t) with finite positive masses S_i = Σ_t b(t)w_i(t). For each row let P_i be the distribution with weights b(t)w_i(t)/S_i. The vector with entries c_i S_i is a left null vector of the matrix whose ij entry is the P_i average of exp(2πi k(z_i−z_j)t). Normalize the vector to norm one and write its entries v_i exp(iθ_i) with v_i ≥ 0. Phases at zero coefficients can be arbitrary.

Multiply by the conjugated column vector and take real parts. With t_ij = 2v_i v_j we obtain 1 ≤ Σ h_ij t_ij if h_ij is any nonnegative upper bound on the mean of the two expectations under P_i and P_j of

    −cos(2π k(z_i−z_j)t + θ_i−θ_j).

In this display both directed terms have the same real part at a fixed time. On other pairs we may bound the absolute Fourier coefficients instead. J §2 gives Σ t_ij²/(2−t_ij) ≤ 1. The scalar inequality obtained by maximizing ht − (2/5)t²/(2−t) gives

    Σ G(h_ij) ≥ 28,       G(h) = (280/3)(√(h+2/5)−√(2/5))².

If no cost exceeds 15, J already proves (K). If two do, their capped sum is 30. Suppose just one exceeds 15 and (K) fails. Then the other costs sum to less than 13. By the certified step table the special gap has x < 552/80000 = 0.0069 and all other gaps have x ≥ 0.0069.

## 2. Window and integer certificate

Write i,j for the special pair and μ* = (μ_i+μ_j)/2. Use the signed representative ±x for the frequency difference modulo one. Choose an integer t0 nearest a real time when the two phases coincide for this representative. At t0 the phase error is at most πx. Use the common window on the entire integer line, with r = t−t0,

    b(t) = exp(−r²/882 − λ(μ*−1/2)r).

For row l, absorb the factor exp(λ(μ_l−μ*)r) into the Gaussian, shifting its center by 441λ(μ_l−μ*). The remaining weight has log increments ±λ/2. Round the shifted center to the nearest integer and express time u relative to it. Up to a constant the row mass is then

    exp(−u²/882) V(u),     V(0) = 1,    0.941 ≤ V(u+1)/V(u) ≤ 1.062.

The same bounds hold going backwards since λ/2 + 1/882 bounds the absolute log increment in either direction. On the special pair the shift before rounding is at most 441λ/4 < 13, so the phase offset in turns at either rounded center is at most 13.5x < 0.1. Centering other rows separately changes only the phase of their Fourier coefficients.

The certificate windowK.py gives the following two bounds uniformly in V.

* For 0 ≤ x ≤ 0.0069 and phase offset at most 0.1 turns in absolute value, the normalized expectation of minus the cosine is at most 0.245.
* For 0.0069 ≤ x ≤ 1/2 the absolute normalized harmonic H satisfies G(H) ≤ 1.92 E(x).

Consequently the entire cost is strictly below

    2.9 + 1.92 · 13 = 27.86 < 28,

since G(0.245) < 2.9. This proves (K). We do not apply it to a rotation where two points coincide.

### How to check the bounds

For a frequency j/Q with Q = 20000, a direction p/Q in turns and a target h, maximize the sum of

    exp(−u²/882) V(u) [cos(2π(ju+p)/Q) − h].

A negative upper bound suffices. The two rays away from zero can be optimized separately. From the outside in, multiply the future upper sum per unit of V by 1.062 if positive or 0.941 otherwise, then add the current weighted term. Round upwards at every step. This relaxes any correlation between the two rays.

At T = 180 the outward ratio of successive full masses is at most 1.062 exp(−361/882) < 0.8 and decreases thereafter. The absolute contribution beyond T on each ray is at most 8 times the mass at T, using |cos−h| ≤ 2. The implementation seeds a reserve of 10 Gaussian weights at T before the last ratio multiplication. At least 9.41 remain per unit V(T). This constant reserve also covers the tails **between** grid points. Interpolate only the terms through T and keep the same reserve. The frequency interpolation error per unit mass is bounded by (2πT/Q)²/8 < 0.000410.

For the special pair add a half turn to the direction and test offsets from 0 through 0.1 turns at step 1/160, using reflection for negative offsets. The additional interpolation error is below 0.000200. The tested target 0.244390 plus both errors gives 0.245. For the other pairs test 32 evenly spaced directions, reduced by reflection to 17. The best projection is at least cos(π/32) > 0.995 times the modulus. At frequency node j use the smaller allowance E at index min(4j+4,40000). This works for both incident intervals by monotonicity. With z = 3 · 1.92 E / 280 the inverse bound is z + √(1.6z). Round it down, multiply by 0.995 and subtract the frequency interpolation allowance.

The script encloses the Gaussian on a 10^18 scale by Taylor bounds, and cosines on a 10^9 scale using degree 24 on [−π,π] and a Machin interval for π. More precisely the Gaussian upper sum is degree 160 and the lower bound subtracts term 161. Integer upward rounding and integer square roots handle the remaining comparisons. All 2,363 pair tests and 167,671 other tests passed. The decimal checks in auditK.py are diagnostics only.

## 3. Ordinary rotations

Write u/N in lowest terms for a positive gap. Averaging over units modulo D gives the primitive mean at N. Let C(x) = min(15,E(x)). Its two-sided step integral is 23789237228 / 40000000000 < 0.595. The standard centered-arc argument of J gives an upper bound

    0.595 + 15 · 2^ω(N) / φ(N),

where ω counts distinct prime divisors. This uses the artificially extended value 15 at zero only in the integral and summation formulas. The primitive means here have N ≥ 2 and omit zero.

In normalK.py the default for large orders is 0.620. For φ(N)/2^ω(N) ≥ 610 the displayed bound is smaller. Use the J sieve for other orders, keeping a J bound if it is already small and otherwise summing the capped values over half the primitive residues by reflection. The largest upper mean is 0.880456 at N = 120.

The required total on nine vertices is 28. Iteratively deleting a vertex of at most average incident weight produces nested sets of size k whose totals are at least 28 binom(k,2)/36. At each extension the search tests that the required total in millionths, rounded up, exceeds the largest surviving previous total plus (k−1) times the default. Thus at least one new edge exceeds the default. Choose a heaviest new edge and enumerate the rest using triangle constraints. For each prime the largest valuation in a triangle must occur at least twice. At 2 the three valuations cannot coincide at a positive value. At 3 four vertices cannot have all six valuations equal and positive. These follow by clearing denominators and reducing modulo the prime. They need only be necessary.

The first search uses the generator from orders9.py, changing its default and input table. replayK.py instead uses 0.679 as default, factors integers independently, and applies inclusion-exclusion to sums over all residues. Its cutoff ratio is 180. Seven distinct primes already give ratio at least 720. With at most six primes and ratio below 180, N < 180 · 64 · 30030/5760 < 61000. This replay generates third edges one prime at a time and keeps labelled extension sequences without the vertex sorting of J. Both programs use the same E from means9.py.

| Vertices | First search | Labelled replay | Maximum replay total |
|---:|---:|---:|---:|
| 2 | 12 | 12 | 0.880456 |
| 3 | 15 | 51 | 2.509573 |
| 4 | 35 | 246 | 5.019146 |
| 5 | 26 | 1,028 | 7.948397 |
| 6 | 8 | 798 | 11.705007 |
| 7 | 0 | 0 | — |

The smallest positive extension margin in the replay is 0.042632 at size five. Neither search reaches seven, which contradicts the necessary chain for a nine-row relation. The size-seven threshold here is inherited from nine rows.

## 4. Exceptional gaps

For the exceptional character side σ = χ(k) take only allowed units. If 8 does not divide N, the gap still has the ordinary primitive distribution, since either side covers both odd classes modulo 4 equally and the odd components are independent. If 8 divides N, the rotated numerator is uniform on units of character σ χ(u). This follows by equal lift counts.

**At least one gap u/N must have χ(u) = σ and N in this list.**

    48 72 80 88 96 104 112 120 128 136 144 152 160 168 176 192 200 216 240 264 360

In particular N divides D. Since u/N ≤ 1/(2mf), the numbers of possible reduced fractions on this list before any other tests are

| mf | σ positive | σ negative |
|---:|---:|---:|
| 4 | 75 | 71 |
| 12 | 28 | 21 |

To verify, the character-restricted discrepancy bound replaces 15 by 30 in the numerator of the ordinary error term. Inclusion-exclusion uses only the odd primes, with two classes modulo 8 for each divisor, and the sample size is φ(N)/2. Ratio at least 360 now suffices for the 0.679 default. The same prime bound gives N < 121000 otherwise. signK.py sums one of the two reflected classes after removal of each odd squarefree divisor, adjusting the character for its multiplier. It computes 1,012 pairs of upper means. auditK.py checks all 2,024 values by direct primitive residue enumeration. The maxima on the two numerator sides are 1.663936 at 120 and 0.695515 at 448, respectively.

Suppose no edge has a computed signed mean above 0.900 among orders divisible by 8. Bound every such order by the larger of the still eligible side values, retaining its true upper value even when both are small. Use 0.679 for the unenumerated tail. Use ordinary bounds from the replay at all other orders. The same nested search in finerK.py retains 15, 22, 52, 17, 21, 14, 31, 0 arrays for sizes two through nine. Every extension margin is positive. Thus some edge has a signed upper mean above 0.900. Those entries are precisely the list displayed, all on the positive rotated numerator side.

This is a necessary condition. It does not convert the remaining search to only 21 configurations. Other gaps and the common denominator can still vary. A trial at 0.930 with default 0.649 and ratio cutoffs 280 and 560 failed at size five. The extension margin was −0.123112, so the search could miss an extension involving only low edges. No exclusion follows from that trial. A natural next test is to anchor a listed gap and compare allowed rotations conditional on that gap.

## 5. Replay and limits

Use the retained programs and inputs under this page's evidence folder. Use Python 3.10+ with assertions enabled and run each command in a fresh process.

    python -B windowK.py
    python -B normalK.py
    python -B replayK.py
    python -B finerK.py
    python -B auditK.py
    python -B tightK.py

The last command reproduces the inconclusive trial. The retained evidence includes signK.py as a helper and the retained J programs and inputs. The printed sign flags 0 and 1 denote positive and negative. The first ordinary run uses the existing means9.json. The replay and the signed table calculations do not need its values. The decimal audit independently evaluates the cosine and Gaussian tables numerically and reconstructs five extremal paths on the truncated window. Only the integer proof handles every grid direction and the infinite tails.

The new checks concern the window and the order bounds. They do not independently reprove the finite-field reduction, the large cutoffs, the algebraic orbit argument or the earlier small-support claims. The exceptional search uses J's enumeration routine. No claim of formal verification or priority is made.
