---
name: research/models_computation/nine_row_independence_l11447/stage_h
title: Eventual independence through seven rows
desc: "A seven-row certificate and the resulting cutoffs for supports eight through thirteen."
tags: []
sources: []
created: 2026-12-28T06:12:29Z
updated: 2026-12-28T06:12:29Z
---

# Eventual independence through seven rows

[[research/models_computation/nine_row_independence_l11447/_index|..]]

***

A proposed computer-assisted proof for part of [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|L11447]]. Two implementations of the new finite search agree. They share the Fourier envelope from G. No formal verification or external review is claimed.

## Result

Assume n ≥ 2, p > 3 prime and R = ordₚ(8/9) > 2n. Use the same cutoff-two matrix and single binary tape as in C–G. After reversal and scaling the selected entries are y_{t+h_i}, with y_{u+1}/y_u = q^(u+x_u), q = 8/9, binary x, 0 = h₀ < ⋯ < h_{s−1} ≤ n−1 and 0 ≤ t ≤ 2n−2. No strict bit condition is needed.

**Every seven selected rows are independent for n ≥ T₇**, where

    M₇ = 23660605369569462068576431187798758200975150,
    T₇ = (7! · 9^(7M₇))^M₇.

Thus at this cutoff every nonzero row relation must have at least eight terms. T₇ is an extraordinarily large sufficient bound. The calculation below enumerates rational configurations, not matrices up to T₇.

A second result in §6 gives local independence through six rows. It removes the extra no-subsum hypothesis from the exact spacing reduction for supports 8–13 at sufficiently large n (§7). It does not establish independence for those supports. The full lemma and Collatz remain unresolved here.

## 1. The seven-row test inherited from G

Use C, F §§1–3 and G §§1–4,6–7 for the reduction, including G's finite filter for seven. All these notes and their certificates are retained with this research page. In brief, a seven-term relation has no vanishing proper subsum on nine consecutive columns by C, applied to the smaller side. F gives a return of length d ≤ M₇ with a grid indexed by integers a_i and D dividing d. In the notation of G the rational points are z_i = a_i/D. A dependence at the stated cutoff would force an entire rational factor of the lifted return problem to be singular. For that factor every allowed rotation k satisfies

    Σ_{i<j} E(‖k(z_i−z_j)‖) ≥ 7/12.                         (1)

Here ‖ ‖ denotes distance to the nearest integer. E is G's decreasing upper step function on [0,1/2] in real units, with maximum 3/5. The script returns values multiplied by 10⁸. G derives (1) from the trace and squared Frobenius norm of a seven by seven Fourier test matrix. A full-rank conjugate gives a nonzero minor whose scaled norm is divisible by p and at most T₇, impossible since p > 2n.

The ordinary rotations already suffice by G. In the remaining case m ≡ 4 modulo 8, D is a multiple of 2m, and

    0 = z₀ < ⋯ < z₆ ≤ 1/(2m).

All k modulo D coprime to m with the prescribed χ(k) are available. Here χ = +1 on ±1 modulo 8 and −1 on ±3. G leaves 11 values of m on the positive side and three of those again on the negative side. Each case represents potentially unbounded denominators.

## 2. Put a shared cap on equal gaps

Fix a single probability distribution on the allowed rotations for the entire configuration. Let h be a positive rational distance and t its multiplicity among the unordered pairs. Define

    C(h,t) = average_k min(7/12, t E(‖kh‖)),
    S(A) = Σ_h C(h,t_h(A)),

with A a nonempty subset of points and C(h,0) = 0. If (1) holds for every available k then S of the full set is at least 7/12. Before averaging, either one group reaches the cap or the sum is unchanged. Several identical gaps can no longer charge the full cost separately when they all peak together.

Two properties make the search finite.

* **Deletion.** For t > 0, C(h,t)/t is nonincreasing. In a uniformly chosen j-point subset of k points the expected number of retained pairs of each distance is t·binom(j,2)/binom(k,2). Thus the expected score is at least the original score times that ratio. Repeated deletion gives a nested chain of sets A_k with S(A_k) ≥ binom(k,2)/36 for every k from two to seven.
* **Extension.** Adding a point increases S by at most the sum of the single-pair costs to its neighbors. This follows from subadditivity of the cap, even if several new gaps coincide with old ones.

Only the existence of one such chain matters. The points of a subset need not generate the full original denominator D. Throughout deletion we retain the original distribution, whose gap marginals below depend only on the reduced gap and the case.

## 3. Rotation distributions and marginal costs

Choose k uniformly modulo D subject to k ≡ a modulo b and exclusion of multiples of the prime r, when present. Use the following table.

| m | side | b | a | r |
|---|---|---:|---:|---:|
| 4 | + or − | 8 | 1 or 3 respectively | none |
| 12 | + or − | 8 | 1 or 3 respectively | 3 |
| 20 | + or − | 8 | 1 or 3 respectively | 5 |
| 28 | + | 8 | 1 | 7 |
| 36, 108 | + | 8 | 1 | 3 |
| 44 | + | 8 | 1 | 11 |
| 52 | + | 8 | 1 | 13 |
| 60 | + | 24 | 7 | 5 |
| 84 | + | 24 | 7 | 7 |
| 100 | + | 8 | 1 | 5 |

For m = 4 use a mixture with weight 11/20 on the indicated distribution and 9/20 on uniform units modulo D in the same residue class modulo 8. These are proof choices. Any distribution supported on admissible conjugates is permitted. In the two modulus-24 cases, 24 divides D and the chosen class already avoids 2 and 3.

Write h = u/N in lowest terms and g = gcd(N,b). For the first distribution ku modulo N is uniform in the class au modulo g, excluding multiples of r only when r divides N. For the unit distribution also require coprimality to N. These claims follow prime by prime by lifting residues, with equal fiber sizes. In particular zero is included whenever eligible.

### All-orders cutoff

Set τ = 0.0205. The two-sided integral of E is at most 0.01743439. On a centered arc each evenly spaced progression has count discrepancy at most one from arc length times its count. Integrating the counts of superlevel arcs costs at most 3/5 times the normalized discrepancy. This applies to the capped single-edge function as well.

For one class modulo g with no exclusion the discrepancy is at most g/N. With r active, subtract its multiples, giving at most 2gr/((r−1)N). Thus the ordinary distribution need only be checked for

    N ≤ 200g                    if no exclusion is active,
    N ≤ 400gr/(r−1)             otherwise.

Beyond these values the upper mean is at most 0.01743439 + 0.003 < τ.

For m = 4 the primitive component has normalized discrepancy at most 2·2^ν(N)/φ(N), with ν counting distinct prime factors. Indeed count in one class modulo g = gcd(8,N) and include-exclude the odd primes. If N is even there are φ(N)/φ(g) eligible residues and at most 2^(ν(N)−1) progression terms, with φ(g) ≤ 4. Odd N needs only the ordinary unit count. Hence for N > 10000 and φ(N) ≥ 200·2^ν(N), the mixture is bounded above by

    0.01743439 + (11/20)·0.00048 + (9/20)·0.006 < τ.

The remaining exceptions above 10000 have N ≤ 66733 by G §4. The primary sieve finds 280 such orders. The second checker uses a separate odd-divisor discrepancy cutoff. Beyond 66733 the same analytic bound applies.

## 4. Finite enumeration

All comparisons use integers with unit 1/3600000000. Exact marginal means from the grid are rounded upward after mixing. Outside the finite ranges use tτ for a group with t copies. Each gap lies in (0,1/(2m)]. Enumerate all reduced gaps with single-pair upper bound above τ by the denominator limits, grouping numerators in the same class modulo g.

Start with pairs whose upper score reaches 1/36. For each surviving set A of size k−1, with upper score V, put

    need = binom(k,2)/36 − V.

The certificate asserts **need > (k−1)τ** for every attempted size and case, using the maximum retained V. The smallest strict margin was 2564684/3600000000. Therefore some new gap must have upper cost at least need/(k−1) > τ. Add or subtract each such gap from each old point, discarding duplicates and sets wider than 1/(2m). Test the sum of new individual bounds, then recompute the upper score with all repeated gaps grouped. Normalize by translation and optionally reflection. The comparison uses bounds on the true scores throughout. No assumption that rounded scores obey the deletion inequality is needed.

Numbers retained up to translation and reflection follow. A dash means an earlier size already had no survivors.

| m | side | gaps above τ | pairs | triples | four | five | six | seven |
|---:|:---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | + | 279 | 52 | 314 | 350 | 38 | 2 | 0 |
| 4 | − | 275 | 53 | 328 | 232 | 3 | 0 | — |
| 12 | + | 109 | 21 | 293 | 713 | 181 | 1 | 0 |
| 12 | − | 105 | 14 | 104 | 31 | 0 | — | — |
| 20 | + | 49 | 9 | 9 | 1 | 0 | — | — |
| 20 | − | 37 | 5 | 1 | 0 | — | — | — |
| 28 | + | 33 | 7 | 0 | — | — | — | — |
| 36 | + | 54 | 14 | 136 | 293 | 72 | 0 | — |
| 44 | + | 28 | 6 | 0 | — | — | — | — |
| 52 | + | 26 | 7 | 0 | — | — | — | — |
| 60 | + | 41 | 5 | 1 | 0 | — | — | — |
| 84 | + | 18 | 2 | 0 | — | — | — | — |
| 100 | + | 18 | 2 | 0 | — | — | — | — |
| 108 | + | 22 | 4 | 2 | 0 | — | — | — |

The only six-point sets retained, in units of 1/1440, were

    m = 4     0, 6, 10, 15, 18, 170
    m = 4     0, 6, 10, 18, 102, 170
    m = 12    0, 6, 10, 15, 18, 30

These are survivors of a necessary inequality, not examples of dependent rows.

## 5. Conclusion

No nested chain reaches seven. Hence in each outstanding orbit there is a rotation violating (1). G §7 now gives the contradiction for exact support seven. Smaller supports are excluded at this cutoff by C, F and G. This establishes the proposed result.

## 6. A local consequence through six rows

There is a way to lift a single return before F's common-grid argument. It gives information on short portions of a much larger matrix.

For s = 4,5,6 use M₄ = 1575, M₅ = 26812350 and M₆ = 3190574317950312750. Put

    W_s = M_s + 9,      U_s = (s! · 9^(s M_s))^(M_s²).

**If n ≥ U_s, any s selected rows are independent on any W_s consecutive columns.** Work by increasing s, using C for at most three rows. An exact s-term relation on this interval would have at most M_s states among starts with nine or more columns remaining, by F §§1 and 3 applied to that interval alone. For s ≤ 6 the smaller side of a proper vanishing subsum has size at most three. The interval has M_s+1 eligible starts. Choose a return of length d ≤ M_s and write W_i for the weight of row i on those d steps, C_i(t) for its t-step prefix weight. By C §1,

    d h_i + W_i − W₀ = b_i R,      0 = b₀ < ⋯ < b_{s−1} < d/2.

Here d ≥ 2 and p > d. In the algebraic closure of the residue field choose r of order dR with r^d = q. Indeed a generator of the dR roots raised to d generates the R roots. Its exponent giving q is coprime to R and we can lift that exponent modulo dR to avoid all remaining primes dividing d by CRT.

Let ρ be the positive real d-th root of 8/9. Its polynomial X^d − 8/9 is irreducible over the rationals. The absolute constant term of a monic factor of degree j is q^(j/d), which can be rational only when d divides j by the valuations 3 and −2. Thus ρ can be reduced to the chosen r. Extend this reduction from ℤ[1/6,ρ] to the ring adjoining all lcm(d,8)-th roots of unity by lying over and choosing an embedding of the residue extension into the algebraic closure. Since p does not divide d, the d-th roots reduce distinctly, by separability of X^d−1. Choose a primitive complex d-th root ξ reducing to r^R.

After common column scalings and normalization of the starting entries the rank-deficient return matrix is the reduction of

    B_{i,t} = ξ^(b_i t) ρ^(−W_i t) q^C_i(t),       0 ≤ t < d.

Indeed r^(d h_i) = (r^R)^b_i r^(W₀−W_i). The factor r^(W₀t) is common to the column.

Keep ρ fixed and rotate ξ by units u modulo lcm(d,8) with χ(u) = +1. These automorphisms exist by the degree argument of G §2 applied to ρ. For even d the action fixes ρ^(d/2) = √q, so any required adjustment is an even rotation of ρ. For odd d all rotations of ρ are available over the cyclotomic field. The points in the Fourier test are the distinct fractions v b_i/d modulo one, where ξ = exp(2π i v/d). The positive weights are exactly q^(C_i(t)−W_i t/d). For any gap, averaging over these u gives the ordinary primitive distribution or the appropriate character side of G §4. The five-point bound of G §5 applies to arbitrary distinct rational points, with no grid-width requirement. It gives total upper cost below 0.6 for six or five points. Four points need only the single-edge bound 0.04794040. Consequently some conjugate has full rank by G §3.

For the norm use the smaller field ℚ(ρ,ξ), of degree at most d φ(d) ≤ d². Each exponent C_i(t)−W_i t/d is between ±t(d−t)/d, by separating the prefix and suffix. Set h = ceil(d/4). Multiplying an entry by 72^h makes it integral, as is seen by taking d-th powers and clearing powers of both 8 and 9. Every scaled conjugate magnitude is at most 81^h ≤ 9^d for d ≥ 2. A nonzero scaled minor at one conjugate gives a nonzero norm divisible by p as in G §7. Thus p ≤ (s! · 9^(sd))^(d²) ≤ U_s, impossible. This proves the local assertion.

## 7. Consequence for supports eight through thirteen

Let W = W₆ and n ≥ U₆. For 8 ≤ s ≤ 13 an exact s-term relation has no proper nonempty zero subsum on W consecutive columns, because one side has at most six terms. Each column span on such an interval has only scalar invertible diagonal automorphisms. Otherwise polynomial interpolation on the distinct diagonal values projects onto a proper coordinate class, contradicting that subsum property.

For an explicit, deliberately loose state bound set

    P₁ = 1,
    P_k = (2^s−1)^(k−1) ∏_{j=1}^{k−1} (P_j + W^(s+1)),
    M* = Σ_{k=1}^{s−1} P_k.

For a fixed rank-k space with only scalar diagonal automorphisms, encode any spanning interval from either end by its first k greedy basis columns, projectively normalized by dividing rows by the starting entries. A description of those columns determines the starting state since two such normalizations differ by a diagonal automorphism. At growing rank j the span is known in normalized coordinates. If its diagonal automorphisms are scalar, encode the endpoint before the next pivot by the rank-j procedure in reverse, giving at most P_j states. Otherwise that prefix has length below W. Its length and all s bit counts determine the endpoint, in at most W^(s+1) ways. In either case one more step pattern determines the next pivot. The rank-one state in a fixed line is unique. This proves the recursion. Suffix spans are nested, so at most M* states occur on starts with at least W columns remaining.

For n ≥ max(U₆,6(M*)²) the tree and overlap argument in F §2 applies on starts 0 through 2n−1−W. They include the first M*+1 starts and every row offset. In the final slope estimate replace 2n−10 by 2n−1−W. The excess over D/2 is bounded by D(2M*+W)/(2n−1−W) < 1/2 since W ≤ M* and D ≤ M*. Thus the same exact grid and slope restriction hold. In particular the reduced offsets a_i have maximum below M*/2.

The remaining obstacle is the rank of these larger return matrices. For eight rows the trace argument asks for mean pair cost below 1/49. The seven-row bound 1/36 does not suffice, and the ordinary primitive maximum from G is also too large for that direct test.

## 8. Reproduction and limits

Use the retained programs and inputs under this page's evidence folder. Run with Python 3.10 or later, assertions enabled. Only the standard library is needed.

    python -B seven_cert.py
    python -B seven_check.py
    python -B audit_h.py

The first program uses direct residue enumeration and reflection symmetry. The second uses divisor sums for coprimality, keeps reflections distinct and generates candidate extensions in integer coordinates. Its count pairs are the raw count and the number invariant under reflection after translation. The audit checks agreement via their half-sum. It also tests the generator lift for small orders. Those regression tests do not replace the general algebraic arguments.

The two enumerators import the same rational envelope from six_cert.py. See verify_g.py for G's separate arithmetic check of that envelope. The retained evidence includes C through G unchanged with the earlier replay files. All three G programs were rerun with matching logs during this stage. Earlier results are inputs to this argument. This is not a second independent review of the full chain.
