---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/selection
desc: "Actual cross-divisor selection, complete compressed sources and the limited joint run-zero test."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/selection

***

## Exact source selector and its open uniform input

The complete compressed words are (3,5,4,0),3^s,0^r with
(r,s)=(1093595,19163808) and(2492178,43672133). Their counts are
k=28+4r+7s and E=44+8r+11s. The
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/calibrations|retained source-restriction calibrations]]
reconstruct both complete sources, their native matching, exact cross
sections, same-prefix image margins and candidate M=6718442632655.
The candidate satisfies the first28 prescribed physical rows, also29 and30,
but fails31. Thus the later exclusion is not unbounded ordinary survival.

In the specified section ordering, the first rejecting triples(j,edge,p)
are(21,2,229) and(13,4,13). Across both sources there are22 sections:
all16 nonempty sections are pullbacks of the same closed source residue
C/D, and the six empty
sections detect primes of its reduced denominator q. A nonempty residue
section may still exclude the particular ordinary height. The classification
does not forbid an adaptive uniform selector.

For a prime p coprime to six with p dividing D, the edge2 cross
determinant vanishes modulo p exactly when2^(S_j+1)-3^j does. For edge4
the corresponding expression is2^(S'_j-1)-3^j. Multiply the cross
determinant by its invertible power of two and substitute2^E=3^k modulo p.
This proves the prefix-localization identity at these native matched edges.

The proposal that every such rational source has a q-prime on an eligible
prefix determinant through j=28 is false. For the second complete word,
none of the prime divisors of those determinants has v_p(D)>v_p(C).
The new replay factors the finite small prefix determinants and computes
the valuations of the huge complete source by modular affine powering.
It increases prime-power precision until both valuations are determined;
it does not cap them at their order in the prefix determinant. In particular
v43(D)=v43(C)=1. The first word does have denominator primes5,7,11,13,17,19
in this finite prefix set. The counterexample concerns this short-prefix
rational-word supplier, not an integer cycle.

At unlimited prefix length, the exact closed source and height condition
reduce rejection to q>1. If q=1 its actual integer source passes every
sound necessary condition. The missing input is therefore a uniform
exclusion of q=1 on the remaining source class, or a new admitted literal
descent. Neither source-residue classification nor this logical reduction
is a general impossibility theorem for the selector. In particular
[[theory/g0_cycles/L11794_prefix_refined_image_gap/_index|the strict-image consumer]]
still requires both nonmembership and its explicit displacement margin.

## Simultaneous zeros have limited divisor growth

For an eligible one-run subinterval of length L>=2, put
b_L=3^L-2^(L+1), c_L=3^L-2^(L-1). By
[[theory/g0_cycles/L8707_matched_run_zero_classification/_index|the exact run-zero classification]],
zero path image means that the actual cross contents equal(b_L,c_L), up
to the stated matching orientation. In that case b_L c_L divides the
same canonical determinant D. Simultaneous zeros at several lengths imply
their lcm divides D. Repeated occurrences of one length add no factor.

The complete sources in the matched-path inputs give the following exact
test, including every subinterval of every padding run in both matching
orientations.

| source | eligible masks | zero masks | lengths with zeros | joint zero factor |
| --- | ---: | ---: | --- | ---: |
| run_zeros_39 | 87 | 87 | 2,3 | 1771 |
| run_zero_813 | 2169 | 2065 | 2,3 | 1771 |
| square_free_179 | 784 | 0 | none | 1 |

The39-return source has63 masks of length2 and24 of length3. The813
source has104 nonzero masks despite many individual zeros. Both actual
joint zero factors are1771=7*11*23 and divide D. For the square-free179
source, eligible lengths are2 through6; the hypothetical all-length lcm
is15403719430110781, which does not divide D. Its physical minimum has
floor7324. This is the anchor_counterexample input, distinct from the
179-return sparse_certificates input whose minimum has floor1024.

The three factors7,11,23 give only the count congruences
A=0 modulo6, A+2N=0 modulo10 and A+5N=0 modulo11. They leave an
unbounded common congruence class. Thus this test supplies no new uniform
selector or generic gcd-growth theorem. A repair would need new eligible
lengths with provable growth, actual cross-group conditions, or another
property specific to the one ordinary closed source. The square-free
control rules out assuming repetition without proving it.

## Constant descent and unbounded switching

For forcing c>0 and a block1^(l-1),5, set y=w+c. Direct expansion gives
y_next=(3^l/2^(l+4))y+15c/16. Multiplying the return ratios around a
positive closed word yields

\[
\Lambda=E\log2-k\log3
=\sum_i-\log\left(1-\frac{15c}{16(w_i+c)}\right)
<\sum_i\frac{15c}{16w_i+c}.
\]

For the actual integer forcing43 companion, w_i>=5237, so
0<Lambda<645N/83835. Rational atanh-series enclosures of log2 and log3
exclude every resonant A with0<=A<3N and A=8N modulo21 for23<=N<=40.
The source itself requires odd N; even N are merely additional arithmetic
checks. N=61,A=173,k=417,E=661 survives this inequality.

For each sufficiently large N the largest resonant A below the contraction
boundary leaves Lambda bounded by21 log(3/2), while the upper bound grows
linearly with N. Hence this count-only estimate cannot exclude all large
N. No uniform linear-form estimate is supplied by naming this route.
The offset59 cycle through133 with word1^5,5 satisfies the general bound
with its own forcing, as the exact replay checks.

**Standing.** The algebraic reductions and stated finite tests are
author-recorded. The arbitrary-switching selector remains open; none of
these rational calibrations is an integer countercycle.
