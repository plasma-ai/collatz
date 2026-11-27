---
name: research/g0_cycles/phase_sensitive_cycle_counting/run_factors
desc: "Separate odd-run minima do not combine; exact canonical residues of proper factors detect structure lost by the density bound."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T22:04:04Z
---

# research/g0_cycles/phase_sensitive_cycle_counting/run_factors

***

The [transport argument](branching.md) can also be tested through local
forcing. An odd run of length a begins at \(2^a t-1\) and ends at
\(3^a t-1\), with positive integer t. A cycle below B therefore
requires \(3^a\le B\). Agreement within the run has a-1 odd steps,
to which the [qualified small-block calibration](calibration.md) applies.
Its exact Rhin input and its claims-checked, proof-unverified source
qualification are unchanged.

Separate runs cannot simply be aggregated: the literal word 11101 has
the orbit \(7,11,17,26,13,20\). Its four odd steps end at 20, below
\(3^4-1=80\). The intervening division changes the ternary residue.

## A structured family surviving the density supplier

For r>=3 let h be minimal with \(2^{r+h}>3^r\), and set

\[
w_r=(1^r0^h)(1^r0^h)(1^r0^{h+1}).
\]

Its unique longer even run makes it primitive. Here K=3r,
N=3(r+h)+1<2K and D>0. Put \(A=(3/2)^r\) and
\(\alpha=3^r/2^{r+h}<1\). The real full multiplier is
\(\alpha^3/2<1/2\), and the universal height numerator gives

\[
U=\frac{A^3-1}{1-\alpha^3/2}>A^3-1>3^r-1.
\]

Thus every separate run minimum fits below B. A proper cyclic factor's
multiplicative amplification is at most A: pair every completed odd
run with the following even run, whose combined multiplier is at most
one; at most one final partial odd run remains. Therefore the real
density condition \(3^t<2^{\ell}B\) also holds for every factor of
length ell and weight t. The leading margin in the RF inequality is
on its permitted side, since \(3\log(3/2)-\log3=\log(9/8)>0\).

This is a family of rational words, not a family of integer cycles or
words passing every canonical test. It only defeats the stated
density and separate-minimum suppliers.

## Retaining the exact canonical residue

For a factor u of length ell and weight t, define

\[
a_u=[-\rho(u)3^{-t}]_{2^{\ell}},\qquad
b_u=\frac{3^t a_u+\rho(u)}{2^{\ell}}.
\]

Any actual integer start with that factor is \(a_u+j2^{\ell}\) for
some nonnegative integer j. Its endpoint is \(b_u+j3^t\). Thus a cycle
below B necessarily has both \(a_u<B\) and \(b_u<B\) for every
factor. This retains the discrete carry information absent from the
real amplification test.

The first proper cyclic factors violating either bound, when lengths
and then starting positions are scanned in increasing order, are:

| r | (N,K) | B | Factor length | a_u | b_u |
| --- | --- | ---: | ---: | ---: | ---: |
| 3 | (16,9) | 54 | 6 | 55 | 71 |
| 4 | (22,12) | 148 | 8 | 215 | 206 |
| 8 | (40,24) | 22652 | 15 | 16639 | 29987 |
| 16 | (79,48) | 326469002 | 28 | 253853695 | 366375311 |
| 32 | (154,96) | 111326917318515584 | 55 | 34904550674530303 | 145411066623780971 |

The route's `run_factors` evidence section constructs the words and
checks all proper cyclic factors, as well as the literal separated-run
foil. It does not infer a uniform exclusion from these five cases.

## A uniform symbolic proper factor

[[theory/g0_cycles/L1116_repeated_prefix_overflow/_index|L1116]] supplies
such a factor for every r>=3. If u has length ell and canonical residue
R, its opposite next-bit extensions have canonical residues R and
\(R+2^{\ell}\). The endpoints of those two lifts after ell steps
differ by an odd power of three, so their next parities are opposite.

Put \(V=1^r0^h\) and \(L=r+h\). The word \(V^3 0\) contains the
proper factors \(V^2 1\) and \(V^2 0\), at phases 0 and L. Moreover

\[
B\le U+1<2A^3<9^r<2^{2L}.
\]

Consequently the larger canonical residue is above B. Compute R for
\(V^2\), take the parity epsilon of its endpoint, and choose
\(V^2(1-\mathrm{epsilon})\). This explicitly constructs the overflowing
factor without testing full D-divisibility. Its length is 2L+1<N.
At the five displayed parameters these lengths are 11,15,27,53,103;
they need not be the shortest factors listed above. The `overlaps`
evidence section checks this construction.

The uniform result concerns this structured family. On the seven
full-denominator (46,29) words, the longest common prefixes of two
distinct rotations have lengths 9,10,9,8,9,10,10. Their powers of two
are all below B=5174657, so this global-height supplier gives no
certificate there. [Pair-specific phase separation](phase_pairs.md)
repairs that finite failure, while its unrestricted version has two
small counterexamples. Arbitrary block counts remain open.
