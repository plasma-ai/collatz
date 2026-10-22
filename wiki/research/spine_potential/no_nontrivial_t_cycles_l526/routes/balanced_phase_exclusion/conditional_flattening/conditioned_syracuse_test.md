---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/conditioned_syracuse_test
desc: |
  Fixing the total exponent invalidates a direct fine-scale Syracuse
  mixing supplier. On an infinite family in the required deep strip,
  the conditional oscillation tends to its maximal value. Exponential
  tilting repairs the conditioning cost but not the support obstruction.
tags: []
sources: []
created: 2026-10-21T02:37:57Z
updated: 2026-10-21T02:37:57Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/conditioned_syracuse_test

***

This author-recorded source test by Plasma AI concerns a proposed
replacement for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/rotation_band_filter|grouped
rotation estimate]]. It decides the direct fixed-sum use of a fine-scale
mixing theorem. It does not refute that theorem, a length-dependent signed
estimate, or the cycle target.

## The source law and the needed conditioning

For a positive exponent tuple `e=(e_1,...,e_K)`, put

\[
 F_K(e)=\sum_{j=1}^K3^{K-j}2^{-(e_j+\cdots+e_K)}.
\]

The source is Tao, *Almost all orbits of the Collatz map attain almost
bounded values*, arXiv:1909.03562v7. Its definition (1.22) uses
`F_K(Geom(2)^K) mod 3^K`, where the entries are independent and have
probability `2^(-e)` at `e>=1`. Its
[[../library/tao_2019_almost_all_orbits/proposition_1_14|Proposition 1.14,
printed pages 11-12]], bounds the full-sum total variation distance from
averaging within cosets of `3^m Z / 3^K Z`, uniformly for `1<=m<=K`,
by `C_beta m^(-beta)` for each fixed `beta>0`.

The source card is claims-checked and proof-unverified. The definitions
on printed pages 5-6 and 9, and the statements and interpretation on
pages 11-12, specify the comparison used here. No proof step from its
Sections 6 or 7 is consumed. Its primitive-frequency Proposition 1.17
is also for that unconditioned law at the modulus `3^K`; it supplies
no conditional-length or changed-modulus conclusion.

An `A`-bit, weight-`K` binary word beginning with one has the unique
form

\[
       10^{e_1-1}\,10^{e_2-1}\cdots10^{e_K-1},
       \qquad e_j\ge1,\quad\sum_j e_j=A.              \tag{1}
\]

Its literal carry satisfies `S=2^A F_K(e)`. There are
`N1=binom(A-1,K-1)` such tuples. Independent geometric entries,
conditioned on their sum being `A`, give exactly the uniform law on
these tuples. This conditioning is required, not optional: otherwise
neither the fixed cell nor its conductor is fixed.

For the source parameter, the conditioning probability is `N1*2^(-A)`.
In the required strip it is exponentially small by the balanced route's
entropy bound. A bound on the unconditioned characteristic function
does not even imply a bound divided by this probability: different
lengths can cancel in that characteristic function. A joint error
estimate would be needed before division could be justified.

There is a separate modulus mismatch. The actual conductor
`D=2^A-3^K` is coprime to three, whereas the source modulus is a power
of three. The following obstruction occurs even if that mismatch is
temporarily set aside and the conditioned law is tested at the source's
own modulus.

## An infinite fixed-sum obstruction

Let `mu_(K,A)` be the law of `F_K(e) mod 3^K` under (1).
Let `U_(m,K)` be uniform on `3^m Z / 3^K Z`, independently.
Use the source's full-sum convention, with maximum total variation two.
Then for every `1<=m<=K`,

\[
 \|\mu_{K,A}-\mu_{K,A}*U_{m,K}\|_1
 \ge 2\left(1-\frac{\binom{A-1}{K-1}}{3^{K-m}}\right).
                                                               \tag{2}
\]

To prove this, the support `E` of `mu_(K,A)` has at most `N1`
elements. Every atom of the smoothed law is at most `3^(-(K-m))`.
Its total mass on `E` is therefore at most `N1/3^(K-m)`. The
deficits on `E` and on its complement each contribute at least
`1-N1/3^(K-m)` to the full sum. If that number is negative the
display is merely a vacuous lower bound. No injectivity modulo `3^K`
is assumed.

Take the explicit family

\[
 A=8r,\quad K=5r,\quad m=\lfloor r/10\rfloor,
                    \qquad r\ge14.                  \tag{3}
\]

It lies in the required strip: `5/8>4/7`, `3^5<2^8`, and
`2*243^14<256^14` implies `D>=2^(A-1)` for every `r>=14`.
The binomial theorem at probabilities `5/8,3/8` gives

\[
 \binom{8r-1}{5r-1}\le\binom{8r}{5r}
 \le\left(\frac{8^8}{5^5 3^3}\right)^r.
\]

Consequently

\[
 \frac{N1}{3^{K-m}}
 \le\left(\frac{8^8}{5^5 3^8}\right)^r3^{r/10}
 <(5/6)^r3^{r/10}<2^{-r/10}.                          \tag{4}
\]

The two strict comparisons use only
`6*8^8 < 5^6*3^8` and `6*5^10 < 6^10`.
Combining (2)-(4) proves

\[
             \operatorname{Osc}_{m,K}(\mu_{K,A})
                         >2(1-2^{-r/10}).             \tag{5}
\]

The oscillation tends to two although `m` tends to infinity. Thus the
source's fine-scale conclusion cannot hold uniformly after this
fixed-sum conditioning, for any fixed power and constant. The proof
applies to the actual full fixed-sum support, including repeated tuples.
It is not a special profile or a translated target. Further restrictions
on the words only decrease the support bound when compared at the same
coset scale.

Equation (5) does not refute a primitive-character estimate for a
different conditional law by itself. The source's equivalence between
its two formulations belongs to the original law and cannot be moved
to a changed law without its proof and hypotheses.

## Tilting repairs one loss, not the obstruction

For `0<p<1`, replace the entry law by
`Pr(E=e)=p(1-p)^(e-1)`. Conditioning on `sum E=A` still gives (1),
since each tuple has the same probability `p^K(1-p)^(A-K)`.
At `p=K/A`, write the conditioning probability as

\[
 \pi_{A,K}=\binom{A-1}{K-1}p^K(1-p)^{A-K}
  =p\binom AKp^K(1-p)^{A-K}\ge\frac p{A+1}.           \tag{6}
\]

Here the `K`-th mass is a mode of the binomial distribution and hence
at least `1/(A+1)`. Thus the cost is at most `7(A+1)/4` in the
cycle strip. In contrast, at the source value `p=1/2`, family (3)
has conditioning probability at most `(4/5)^r`, because
`5*2^16 < 4*5^5*3^3`.

The tilt is an exact repair of the rare-length loss. It does not change
`mu_(K,A)` at all, so (5) survives it. A source argument proving an
unconditioned result for the tilted law would still need a joint-length
estimate; no such argument is imported here.

## Post-mortem and replacement

The hoped-for implication was that fine-scale mixing of a geometric
offset law survives the exact total-length conditioning with a manageable
loss. That implication fails: (5) is a counterexample at the source
modulus itself. Better numerical constants, a tilted marginal, or
removal of short-period words does not repair the stated total-count
supplier. This rules out that supplier, not every use of the source's
pairing method or a genuinely joint signed estimate.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/renewal_operator|replacement
operator]] keeps the length variable until coefficient extraction and
works at the actual conductor. It retains every tuple, the literal
offset and the target zero. Its elementary norm estimate and its own
limitation are proved there. No bound sufficient for the repetition
consumer is obtained by the change of representation.
