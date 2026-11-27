---
name: research/g0_cycles/nonaffine_words/phase_admission/selectors
desc: "Exact reduced phase differences, failed single-lag selection and tested nearby-lag repairs."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:04:40Z
---

# research/g0_cycles/nonaffine_words/phase_admission/selectors

***

For a primitive native positive 3x+d cycle, set
core6(n)=|n|/(2^v2(n)*3^v3(n)) for n!=0. For actual phases i and
j=i+ell, choose s to be their actual segment exponent sum. At the
window beginning at j, [[theory/g0_cycles/L11677_binomial_source_phase_quotient/_index|the exact binomial quotient]] has b=0
and core6(Nhat)=(D/d)core6(X_i-X_j). Thus the missing condition
core6(X_i-X_j)<d gives precisely the required full-divisor size after
removing units. There is no missing nonvanishing or denominator estimate
in this subcase.

## Exact arithmetic factors

For binary words, [[theory/g0_cycles/L11680_binary_phase_difference_valuations/_index|common future and past words determine the valuations]]:
v2(X_i-X_j)=R_f+1 and v3(X_i-X_j)=p, where R_f is the exponent
sum of the common future and p the common past length. These are
properties of the same two phases whose real distance must be small.
Selecting an unrelated long repeated word does not supply a certificate.
With general exponents the backward endpoint can carry extra factors of 3;
the binary equality must not be silently extended.

The [[theory/g0_cycles/L11681_native_reduced_phase_pair_supplier/_index|unrestricted native pair assertion]] passes all 86103
primitive positive-D words of lengths 2 through 8 on letters 1,2,3,4
and all 169 retained sources named by the evidence. To suppress long
repeats, the assets also retain 21 binary words of counts (306,485)
with every cyclic length-9 factor distinct. They were obtained as Euler
circuits in connected subgraphs of the binary order-9 de Bruijn graph.
All counts, distinct factors, native phases and all-pair minima are
verified directly from the literal words; their discovery optimizer is
not a premise. All 21 have a qualifying pair, despite the absence of
nine matching future letters. Their minima are below the ordinary floor,
so they are not floor-qualified ordinary-source controls.

The universal native assertion is nevertheless refuted by the literal
15601-letter words in the [[research/g0_cycles/nonaffine_words/phase_certificates/finite_reduction|complete pair reduction]]. One has normalized minimum floor 346801 and no actual equal half,
yet no phase pair has core below its native forcing. The earlier passing
finite domains do not imply this supplier.

## The one-lag failure and its repair

For gcd(K,A)=1, let ell=A^(-1) mod K and s=(A*ell-1)/K. Requiring
the actual ell-block sum to be s can fail even to name a phase: for
(1,1,1,4), counts (4,7), the proposed (ell,s)=(3,5), but the segment
sums are 3 and 6.

More strongly, the [[theory/g0_cycles/L11682_single_farey_lag_supplier/_index|single-lag counterexample]] permits all
actual segment sums and still fails. On the retained block-256 binary
word of counts (15601,24727), every phase difference at lag 665 has
core at least d. There are 1621 phases with exact segment sum 1054,
and their smallest core has 24712 bits against 24709-bit d.

For the 21 short-repeat assets, the lag is 53 and the proposed sum is
84. Zero-based assets 2,13,20 have respectively 88,78,75 such segments,
but none has core below d. All phases at lag 53 fail too. Their best
restricted cores have 477 bits against 476-bit d.

Searching lags ell_e=(e*A^(-1)) mod K and actual source sums repairs
these tests. The three short-repeat failures pass at e=2,2,4, with
lags 106,106,212 and sums 168,168,336. The large block-256 word passes
at e=5, phases (5577,8902), lag 3325 and sum 5270. Its determinant
A*ell-K*s is 5. The difference has factors 2^26 and 3^0 and a
24706-bit core below the 24709-bit d. The block-64 comparison word
passes at e=1, phases (2394,3059), with factors 2^21 and 3^0.
All 23 witnesses pass before e=6; 32 is only the declared finite
search limit, not a proposed universal theorem.

For any actual segment determinant delta=A*ell-K*s, its local linear
form is s log 2-ell log 3=(ell*Lambda-delta*log 2)/K. This explains
the use of small determinants. The lag index e fixes only delta modulo K;
it does not bound the actual determinant until the segment sum is selected.
All determinant values quoted above use the actual source segment sums.

## Exact remaining failure point

Let S_i be the actual ell-block sum, h_i=s-S_i, and
c_i=(2^h_i X_i-X_(i+ell))/d. The source recurrence gives

\[
c_{i+1}=\frac{3c_i+2^{h_i}-1}{2^{a_{i+ell}}},
\qquad
c_i=2^{-S_i}\left((2^s-3^{ell})\frac{X_i}d-C_{segment}\right).
\]

When 2^s<3^ell all c_i are negative. Hence the tempting sign-crossing
proof of a small carry fails exactly at its sign-change inference.
For determinant one the product of the corresponding positive phase
ratios is 2^(Ks-A*ell)=1/2, consistent with all these signs.

With Y_i=X_i/d and Lambda=A log 2-K log 3>0, positivity gives the
exact product identity and the resulting bound

\[
\Lambda=\sum_i\log(1+1/(3Y_i)),
\qquad \min_iY_i\le\frac{K}{3\Lambda}.
\]

For an actual segment of total s the same recurrence gives

\[
\frac{X_{i+ell}-X_i}d
=\frac{(3^{ell}-2^s)Y_i+C_{segment}}{2^s}.
\]

A small local linear form bounds the multiplier; the global inequality
bounds the least phase. Neither places a sufficiently low phase at a
selected segment with enough matching context to pay its distance.
That simultaneous selection is open. Word-context pigeonhole alone
supplies no upper bound on the real distance of the selected pair.

No selection across unweighted phase-pair lags can cover the whole native
domain, because a literal word has no qualifying pair at any lag. The
[[research/g0_cycles/nonaffine_words/phase_certificates/_index|ordinary-specific and larger-combination repairs]] retain the simultaneous source-selection question. Passing native tests
do not cover arbitrary ordinary words, noncoprime counts or unbounded
exponents. No literal rank descent is supplied by a
phase difference unless it separately forms a closing ordinary target.
