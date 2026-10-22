---
name: theory/g0_cycles/L889_central_balanced_carry_envelope/_proof
desc: |
  Proof of the central rotation cover, its total-count normalization,
  the explicit quarter-length coarse envelope and the half-length
  entropy bound, with all dilations and no-wrap intervals specified.
tags: []
sources: []
created: 2026-10-20T23:19:32Z
updated: 2026-10-20T23:19:32Z
---

# theory/g0_cycles/L889_central_balanced_carry_envelope/_proof

***

This is Plasma AI's author-recorded proof of
[[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|L889]].
Logarithms are to base two, except where a base is displayed.

## Rotation covers the central fiber

For a cyclic word `w`, let `j_s` count the ones in the window of
length `a` starting at position `s`. Consecutive counts differ by at most
one and `j_(s+a)=K-j_s`. Thus some count is at most `floor(K/2)`
and some is at least that value. The integer walk between them visits
`j=floor(K/2)`.

Partition a rotation-invariant family into its distinct rotation orbits.
Each orbit has at most `A` words and at least one word in the central
fiber. Summing proves the asserted cardinality inequalities. An orbit
of a repeated word can have fewer than `A` members; the same inequality
still holds. No primitive-word restriction is used.

The fiber sizes are

\[
 f(i)=\binom ai\binom a{K-i},\qquad
 \sum_i f(i)=\binom{2a}K=N.
\]

On consecutive valid indices,

\[
 \frac{f(i+1)}{f(i)}
 =\frac{(a-i)(K-i)}{(i+1)(a-K+i+1)}.
\]

The numerator minus the denominator is
`(a+1)(K-2i-1)`. Hence the central index is a maximum. There are
at most `a+1` valid indices, proving `p=f(j)/N>=1/(a+1)`.

## Carry normalization and the count

Direct composition of `x/2` and `(3x+1)/2` gives

\[
 S(uv)=\alpha S(u)+2^aS(v),\qquad\alpha=3^{K-j}.
\]

At fixed length and weight, carries are distinct even modulo the
corresponding power of two: from

\[
 S(bv)=b3^{K-b}+2S(v)
\]

the parity recovers the first bit; subtract its term, divide by two,
and continue. This proves ordinary integer injectivity as well.

For the rotation `w'=b_1...b_(A-1)b_0`, composition gives

\[
 2S(w')=3^{b_0}S(w)+b_0D.
\]

The positive integer `D=2^A-3^K` is coprime to both two and three,
so `D|S(w)` is rotation-invariant. Apply the preceding orbit count to
this family and multiply by `D/N` to obtain

\[
 pQ_c\le Q\le ApQ_c.                                  \tag{1}
\]

The Fourier expression on the card is the finite geometric-sum identity
`sum_(h=0)^(D-1) exp(2 pi i hs/D)=D*1_(D|s)`, averaged over
the `Nu*Nv` independent pairs. It is a signed sum, including frequency
zero. Formula (1) compares these complete nonnegative functionals;
it is not an inequality between their individual Fourier terms.

## Support and half-word counts

Moving a `1` one place to the right across a `0` increases the carry.
Thus the maximum at length `A`, weight `K`, is

\[
 S_{\max}=2^{A-K}(3^K-2^K)<2^A(3/2)^K.
\]

If `K/A<log_3 2`, then

\[
 (3/2)^K<2^{A(1-\log_3 2)}<2^{3A/8},                 \tag{2}
\]

where the last inequality follows from `3^5<2^8`. Consequently
`Smax<2^(11A/8)<=2^M` for `M=ceil(11A/8)`.
Both positive dilated factors and their sum lie in this interval.

For `A>=32`, both `j/a` and `(K-j)/a` lie in `[1/2,2/3]`.
The lower bound follows from `4/7-1/A>1/2`; the upper bound follows
from `log_3 2<19/30` and `19/30+1/32<2/3`.
The first of these upper comparisons is the integer inequality
`3^19>2^30`.

For integer `k` in this range, the mode of the binomial distribution
with parameter `k/a` is `k`, so its mass is at least `1/(a+1)`.
Writing `h` for binary entropy gives

\[
 \binom ak\ge\frac{2^{ah(k/a)}}{a+1}
 \ge\frac{2^{9a/10}}{a+1}.                            \tag{3}
\]

Indeed `h` decreases on `[1/2,2/3]` and
`h(2/3)=log_2 3-2/3>9/10`, equivalently `3^30>2^47`.
These observations prove (3) for both half-word counts.

## A genuinely coarse envelope with explicit gain

Take `t=floor(A/4)` and `W=2^t`. Since `W|2^a`,

\[
 \left\lfloor\frac{\alpha S(u)+2^aS(v)}W\right\rfloor
 =\left\lfloor\frac{\alpha S(u)}W\right\rfloor
   +2^{a-t}S(v)=X+Y.                                  \tag{4}
\]

There is no omitted rounding carry. Also
`alpha>=3^(a/2)>2^(3a/4)>W`, so distinct left carries stay distinct
after division by `W` and taking the floor. Right carries stay distinct
as well. Therefore their counting norms are `Nu^(-1/q')` and
`Nv^(-1/q')`.

A coarse interval `[Wz,W(z+1))` contains exactly `W` integers.
Injectivity of the full carries bounds its number of central pairs by
`W`. Hence the largest atom of `law(Z)` is at most `W/(Nu*Nv)`.
For any probability law `rho`,
`sum rho(x)^q<=max(rho)^(q-1)`, so

\[
 \|\operatorname{law}(Z)\|_q
 \le\left(\frac W{N_uN_v}\right)^{1/q'}
 \le (a+1)^{1/q'}2^{-A/(5q')}
       \min(\|\operatorname{law}(X)\|_q,
            \|\operatorname{law}(Y)\|_q).              \tag{5}
\]

The last inequality uses (3), `a=A/2`, and `t<=A/4`.
Normalizing the original carries by `2^M` realizes (4) on the grid
`2^(-(M-t)) Z` in `[0,1)`, without wrapping. The window grows
exponentially with `A`; this is an upper bound on coalescing bins,
not an assertion of atom-scale equality. It is nevertheless only a
marginal bound and does not distinguish the arithmetic residue zero.

## Entropy at the half-length window

Now use the different window `W0=2^a`. The right rounded law is the
uniform carry law on `Nv` atoms. Each left bin has at most
`ceil(2^a/alpha)` original integer carries, so

\[
 \max\operatorname{law}(X_0)
 \le\frac{\lceil2^a/\alpha\rceil}{N_u}
 \le 2(a+1)2^{-13a/20}.                               \tag{6}
\]

Here `alpha>2^(3a/4)`, and (3) was used. For all finite `q>1`,
the Renyi entropy `Hq(rho)=-q' log_2 ||rho||q` is at least
`-log_2 max(rho)`. Consequently

\[
 H_q(X_0)\ge13A/40-\log_2(A+2),\qquad
 H_q(Y_0)\ge9A/20-\log_2(a+1).                         \tag{7}
\]

For `A>=128`, `log_2(A+2)<=A/16`: it holds at 128 and the
difference is increasing, using `ln 2>1/2`. Thus the first entropy
is at least `21A/80>A/4`, and the second is still larger.

Let `m0=ceil(7A/8)`, `m=B ceil(m0/B)` and `M0=a+m`.
Then `m0<=m<m0+B`, `M0>=ceil(11A/8)`, and `m<=A` when
`A>=8B`. The factors divided by `2^m` and their sum lie in
`[0,1)` by (2). Their probability weights, hence counting norms,
are unchanged. Equations (7) now give `Hq>=m/4` for both laws.

This establishes a source-compatible grid and positive entropy.
It proves no contradiction to an inverse theorem's regular branching
alternative. In particular, a lower entropy bound is not a porosity
theorem and cannot be used as one.
