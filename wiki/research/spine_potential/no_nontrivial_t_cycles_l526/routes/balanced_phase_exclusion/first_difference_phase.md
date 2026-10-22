---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/first_difference_phase
desc: |
  Exact first-disagreement factorization retaining both conductor
  components and the forced offset. An actual near-zero band has
  positive correlation with the other component even after opposite
  first bits are fixed. A product of marginal phase bounds is unproved.
tags: []
sources: []
created: 2026-10-20T23:31:08Z
updated: 2026-10-20T23:31:08Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/first_difference_phase

***

This author-recorded attempt by Plasma AI concerns the signed supplier for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
phase sketch]]. The first-disagreement identity is exact. The proposed
negative-dependence estimate below is false. No claim is made that
every signed or two-component estimate fails.

## The factorization and the proposed gain

First take `A=2a,K=2k`, `q=2^a`, `B=3^k`, `q>B` and
`D=q^2-B^2`. A central pair has two words `u,v` of length `a`
and weight `k`, with closing carry `B S(u)+q S(v)`.
For unequal words, fix their common prefix `p` of length `m` and
weight `ell`, and consider the orientation

\[
 u=p0u',\qquad v=p1v',\qquad
 n=a-m-1,\quad r=k-\ell,\quad
 |u'|_1=r,\quad |v'|_1=r-1.                            \tag{38}
\]

Both tails have length `n`, and `1<=r<=n`. Direct composition gives

\[
\begin{split}
 B S(u)+q S(v)={}&(q+B)3^rS(p)+q2^m3^{r-1}\\
                &+2^{m+1}\bigl(BS(u')+qS(v')\bigr).
                                                               \tag{39}
\end{split}
\]

The other orientation replaces the constant's `q` by `B` and
interchanges the two tail weights. Conditional on `m,ell` and the
orientation, the prefix and tails are independent uniform fixed-weight
words before closure. Each orientation has probability

\[
 \frac{\binom m\ell\binom nr\binom n{r-1}}{\binom ak^2},
 \qquad
 \sum_{m,\ell}\frac{2\binom m\ell\binom nr\binom n{r-1}}
                         {\binom ak^2}
          =1-\frac1{\binom ak}.                         \tag{40}
\]

These are the exact weights of all unequal ordered pairs. The omitted
equal pairs are real repeated words, not an error term.

The intended gain was to average the shared prefix while using the
forced opposite bit to control the remaining signed correlation.
Let

\[
                       d=q-B,\qquad R=q+B.
\]

The odd integers `d,R` are coprime. The prefix character in (39)
depends only on `h3^r/d`, so it is identically one at every frequency
divisible by `d`. The other conductor component still requires

\[
                2\bigl(S(u')-S(v')\bigr)
                        =3^{r-1}\pmod R.              \tag{41}
\]

This is a forced nonzero offset, not an arbitrary target chosen after
seeing the supports. The prefix cannot smooth this channel.
Moreover, the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/crossing_slice|central
crossing reduction]] permits `m=0` throughout the non-square count
after rotation. In that slice there is no prefix average at all.
This makes the missing two-tail estimate explicit.

## A genuine restriction, and its limit

Suppose an unequal central pair closes at integer endpoints `x,y`.
Then

\[
 qy=Bx+S(u),\qquad qx=By+S(v),\qquad
 S(u)-S(v)=(q+B)(y-x).                                 \tag{42}
\]

Equation (38) shows that `v_2(S(u)-S(v))=m`: after removing
`2^m`, the difference of suffix carries is odd. Since `q+B` is
odd, `v_2(y-x)=m`. The carry range for length `a-m`, weight `r`
gives

\[
 |S(u)-S(v)|<2^m2^{a-m-r}3^r=q(3/2)^r.
\]

Consequently

\[
                 2^m\le |y-x|<(3/2)^r,
                 \qquad 2^{m+r}<3^r.                 \tag{43}
\]

In particular `m<(1-log_3(2))a`. This excludes sufficiently long
common prefixes without discarding their probability. It supplies no
exclusion at the crossing slice `m=0`, where (43) merely requires
`r>=1`. The restriction is useful for the original decomposition,
but does not give the missing signed estimate.

## The attempted two-component estimate

The full central closure is equivalent to the pair of predicates

\[
 E_+ : S(u)-S(v)=0\pmod R,\qquad
 E_- : S(u)+S(v)=0\pmod d.                             \tag{44}
\]

This follows by reducing `B S(u)+q S(v)` modulo each factor;
`B` is a unit in both, and their product is `D`. Keep the
`m=0` orientation: `u` begins with zero and `v` with one.
The remaining two tails are independent, of weights `k,k-1`.

A possible composition with coarse convolution estimates was to prove
negative dependence of the two located channels. For the actual
near-zero band

\[
 E_-(L): 0\le (S(u)+S(v))\bmod d<L,
\]

the proposed assertion was

\[
 \Pr(E_+\cap E_-(L))\le\Pr(E_+)\Pr(E_-(L)).             \tag{45}
\]

With this comparison through refinement, suitably strong bounds on the
two one-dimensional convolutions could be multiplied at `L=1`,
retaining their literal targets and the full modulus. Those marginal
bounds would still have to be proved. The first comparison already
fails; coprime conductors and independent input words do not make their
two output coordinates negatively dependent.

## Exact counterexample in the deep positive strip

Take

\[
 a=15,\quad k=9,\quad q=32768,\quad B=19683,\quad
 d=13085,\quad R=52451,\quad D=686321335.
\]

Thus `K/A=3/5` and `D>=2^29`, within the positive deep strip.
There are `binom(14,9)=2002` possible `u` and
`binom(14,8)=3003` possible `v`. Every pair has its actual first
disagreement at zero, and the product law has `6012006` equally
weighted pairs. Exact enumeration gives

| Predicate | Number of pairs |
| --- | ---: |
| `E_+` | 61 |
| `E_-(3271)` | 1503090 |
| Both | 18 |

Here `3271=floor(d/4)`, so this is an initial near-zero band in a
dyadic refinement, with no translated target. The covariance numerator
is

\[
 18\cdot6012006-61\cdot1503090=16527618>0.              \tag{46}
\]

Equivalently the joint probability divided by the product of its
marginals is `2004002/1697935>1`.
One of the eighteen pairs has its one positions at

\[
\begin{split}
 u &: (1,2,3,4,5,6,7,9,13),\\
 v &: (0,3,4,5,6,7,11,12,14).
\end{split}
\]

The literal carries are `46790,99241`. Their difference is `-R`,
and their sum has residue `2096` modulo `d`, inside the band.
All carries, counts and comparisons in (46) use exact integers. The
route's evidence reconstructs the entire specified product law, not
only this one pair. No pair in this finite product has both exact
zero residues; that observation is not a phase theorem.

## Post-mortem and revised obligation

The first-disagreement construction preserves the offset, both
dilations and both conductor components. Its failure is not a lost
constant in the factorization. The attempted gain breaks at (45):
the sum and difference of the same two carries retain a positive
correlation even at their actual near-zero bands. An inverse theorem
or a coarse norm for either marginal cannot justify multiplying those
probabilities.

The prefix-length bound (43) remains valid, but rotation moves the
whole non-square task to `m=0`, where it provides no quantitative
gain. Retrying prefix averaging cannot resolve that slice. A bound
only at the final zero mask would require a new argument; simply
dropping the intermediate bands after their failure supplies none.

The counterexample refutes the zero-loss, all-band comparison (45).
It does not refute an estimate with controlled positive errors, a
multiscale signed aggregate, or a separate arithmetic treatment of
structured pairs. Any such repair must derive its complete loss,
and show that it meets the integer-count consumer. A single positive
covariance is not a proof that every possible loss is too large.

The near-balanced cut in
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/crossing_slice|equations
(31)-(37)]] keeps the preferred total-count consumer and uniform tail
entropy. It also displays the repeated-word graph that a phase estimate
must retain. Thus the revised interface is one actual translated
two-factor law with a known correlated subset, rather than a product
of two marginal congruence bounds. No contraction or bound for that
joint law is established here; L526 remains open.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/_index|finite
evidence]] checks (38)-(43) on its stated domain, reconstructs (46),
and retains the trivial positive cycle, translated `{1,2,4}` and
negative `-139` conductor controls. The proofs of the identities and
the counterexample's scope are separate from the open signed estimate.
