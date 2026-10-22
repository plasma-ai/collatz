---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/mixed_unit_precision
desc: |
  Under a stated no-wrap width, two-sided unit observations force
  coprime binary and ternary precision. Folded prefix and suffix
  labels expose a conditional block interface; automatic one-digit
  contraction fails and the global bound remains open.
tags: []
sources: []
created: 2026-10-21T02:00:45Z
updated: 2026-10-21T02:00:45Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/mixed_unit_precision

***

**Standing.** Author arguments and exact finite checks by Plasma AI,
tier 0. This develops the unit-rotation replacement in
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/return_precision|return
precision]]. It gives a stronger necessary divisibility condition
and an explicit conditional interface. It proves no universal signed
estimate or cycle exclusion. Every counting statement includes
repeated words.

## Two directions give coprime information

For a current word `w=uv`, `|u|=a`, `|v|=b=A-a`,
`|u|_1=j` and `|w|_1=K`, retain the actual addresses

\[
 X=3^{K-j}S(u)\pmod D,\qquad Y=-2^aS(v)\pmod D,
 \qquad D=|2^A-3^K|>1.                                \tag{1}
\]

The representatives lie in `[0,D)`. Suppose the left and right
addresses lie in the same interval of a fixed partition at each
rotation time from `-r` through `t`. All intervals have width at
most `w_0`, and assume

\[
 5(w_0-1)<D.                                          \tag{2}
\]

Let `d_i=X_i-Y_i`, and let `epsilon_i` be the bit removed by the
forward rotation from time `i` to `i+1`. The exact common affine
map on the return-precision page and (2) give

\[
 2d_{i+1}=3^{\epsilon_i}d_i.                           \tag{3}
\]

If the removed past suffix has `h` ones, multiplying (3) separately
on the two sides of time zero gives

\[
 2^t\mid d_0,\qquad 3^h\mid d_0,
 \qquad 2^t3^h\mid d_0.                               \tag{4}
\]

For the backward part, `2^r d_0=3^h d_{-r}` and coprimality
implies the second divisibility. Thus there are at most

\[
 2\left\lfloor\frac{w_0-1}{2^t3^h}\right\rfloor+1       \tag{5}
\]

possible initial differences. If `2^t3^h>=w_0`, the difference
must be zero. This is a gain over using the forward bits alone;
it does not bound the multiplicity of zero.

The literal inverse map is available without a return-time search.
If `epsilon` is the last bit of the current right word and `c` the
last bit of its left word, then

\[
 \begin{aligned}
 j_-&=j+\epsilon-c,\\
 \psi_{j,\epsilon,c}(z)
   &=3^{-\epsilon}\left(2z-c2^a3^{K-j}
                             +\epsilon3^K\right)\pmod D.
 \end{aligned}                                        \tag{6}
\]

Both addresses undergo (6). Substituting `j_-` into the forward
map proves it. When `epsilon=1`, the full conductor is coprime
to three. The constant terms remain even on the branch with
`epsilon=0`; one may not replace (6) by its slope alone.

The observations here use actual rotations of the **same word**.
The number `h` in (4) is its actual past weight. It is neither
replaced by its mean nor sampled independently of the addresses.
Different rotations of a filtered set are correlated. A source
decomposition must keep the word labels needed to recover these bits.

## The initial folds expose a prefix and a suffix

Now assume the positive conductor `D=2^A-3^K>0`, as required
by the target strip. Keep the full integer folds

\[
 L(u)=\left\lfloor\frac{3^{K-j}S(u)}D\right\rfloor,
 \qquad
 M(v)=\left\lceil\frac{2^aS(v)}D\right\rceil.             \tag{7}
\]

For `0<=t<=a` and `0<=h<=K-j`, define the two pairs of labels

\[
 \begin{aligned}
 \ell_2(u)&=-3^{-j}S(u)-L(u)\pmod{2^t},
 & r_2(v)&=M(v)\pmod{2^t},\\
 \ell_3(u)&=-L(u)\pmod{3^h},
 & r_3(v)&=M(v)-2^{-b}S(v)\pmod{3^h}.
 \end{aligned}                                        \tag{8}
\]

An exponent zero denotes the trivial modulus one. Then

\[
 X\equiv Y\pmod{2^t3^h}
 \quad\Longleftrightarrow\quad
 \ell_2(u)=r_2(v),\quad\ell_3(u)=r_3(v).                \tag{9}
\]

For the binary part, reduce
`X-Y=3^(K-j)S(u)+2^aS(v)-D(L+M)` modulo `2^t` and use
`D=-3^K` there. For the ternary part, `3^h` divides the left
coefficient and `D=2^A` modulo `3^h`, so

\[
 L+M\equiv 2^{-b}S(v)\pmod{3^h}.
\]

The Chinese remainder theorem proves (9). These small moduli label
the representatives **after** reduction modulo `D`; they never
replace the closing modulus. The folds still consume its entire
value.

The residue `-3^(-j)S(u) mod 2^t` is determined by the first
`t` bits of `u`. Indeed, writing `u=pq` with `|p|=t`,
the carry merge reduces it to `-3^(-|p|_1)S(p)`.
Similarly, `S(v) mod 3^h` is determined by the last `h` one
positions of `v`: every earlier summand has a factor `3^h`.
These are distinct pieces of word information. The folds `L,M`
couple them to the actual coarse locations and prevent an inference
of independent digits from this observation alone.

The range restrictions in (8) matter. If `t>a` or `h>K-j`,
the corresponding carry term no longer vanishes. The generic
address labels `X mod 2^t3^h,Y mod 2^t3^h` are still defined,
but the simplified formulas in (8) may not be used.

## A quantitative interface before terminal resolution

Start from a common padded dyadic partition of `[0,2^A)` into
intervals of width `w_0=2^(A-s)`. For an original conditional
product law, let `B_(t,h)` be the probability of a common coarse
interval and the congruence in (9), and set

\[
 Q_{t,h}=\frac{D2^t3^h}{w_0}B_{t,h}.                    \tag{10}
\]

Here `h` is a chosen ternary resolution. Relating it to observations
of a fixed past length requires stratifying by the actual past
weight in (4), or proving a lower bound for that weight. Replacing
the weight by its average is not valid.

For the complete balanced law, sum (10) over all first weights
with their original hypergeometric weights. For a full product
decomposition, sum over its original component coefficients.
Those coefficients must total one; a selected fraction of the
measure is not a full cover. In fibers outside the simplifying
ranges of (8), use the original congruence `X=Y mod 2^t3^h`
in (10), retaining the carry terms that no longer vanish.

Let `q=2^t3^h`. On each coarse interval, the residue classes
modulo `q` partition the address pairs. Refining by
`B=2^e3^f`, with nonnegative integer `e,f`, splits each class
into `B` children. If its current
normalized overlap weight is `omega` and the conditional left
and right child probabilities are `a_i,b_i`, the exact change is

\[
 \omega\left(B\sum_i a_i b_i-1\right)
   =\omega B\sum_i(a_i-1/B)(b_i-1/B).                  \tag{11}
\]

This is the packet inequality's signed covariance in the mixed
labels (8). It does not assert a new automatic sign. In particular,
a sufficient noncircular supplier is an aggregate bound on (11)
over a proper intermediate family of classes, with every exceptional
overlap charged. A bound on branch counts in the original spatial
grid supplies no bound on these mixed child probabilities.

For precision, write such an input at refinement `i` as

\[
 Q_{i+1}\le\gamma_i Q_i+e_i,\qquad \gamma_i,e_i\ge0.     \tag{12}
\]

It may be supplied by conditional maximum-mass or quadratic
flatness, separated mixed supports, and the weighted exception term
of the existing packet inequality. These conditions are formulated
on the intermediate located child laws, rather than on the terminal
closing count. Their actual verification is still open. Iteration gives

\[
 Q_n\le Q_0\prod_{i<n}\gamma_i
          +\sum_{i<n} e_i\prod_{i<j<n}\gamma_j.         \tag{13}
\]

Once `q>=w_0`, each residue class in a coarse interval has at
most one point, and

\[
 Q_{t,h}=\frac{q}{w_0}Q_{\rm atom},\qquad
 Q_{\rm atom}=D\Pr(X=Y).                              \tag{14}
\]

Thus `Q_atom<=Q_(t,h)`. The terminal identity alone is only the
exact counting problem, not an estimate. Its useful role is to
fix the loss budget in (13). For example, if `Q_0<=C_0(A+K)^d
2^(eta_0 A)` with `C_0>0`, integer `d>=0`, `eta_0>=0`, all `e_i=0`,
`gamma_i<=B_i^epsilon` with `epsilon>=0`, and the last refinement
has overshoot `q/w_0<=B_max`, then

\[
 Q_{\rm atom}\le
 C_0 B_{\max}^{\epsilon}(A+K)^d
 2^{\eta_0 A+\epsilon(A-s)}.                           \tag{15}
\]

Fixed `B_max` and `eta_0+epsilon<1/100` would fit the
total-count consumer. Neither the initial coarse bound nor the
aggregate supplier in (12) is established here. Nonzero exceptions
must satisfy the full propagated budget in (13); an unweighted
exception probability is insufficient.

For the crossing law, the consumer still multiplies its product-law
bound once by `A p_a`. Repetitions are retained by (1)-(15).
If a source construction stops at a coarse mesh and no further
address estimate controls its finer atoms, its terminal charge
remains the `4w` from the two-grid page. A proof of (12) on the
original weighted word laws through (14) would instead reach an
actual atom endpoint. Every mass comparison used to bound `Q_0`
and every unresolved remainder still pays its stated loss. Merely
naming a finer mixed endpoint supplies no such proof.

## Exact tests distinguish the available information

Use the crossing product law `0u1v`, with `A=2m,K=2k`,
and the initial length-`m` left word `P=0u1`. Addresses are (1)
with `a=m,j=k`; the dyadic grid is padded to `2^A`, not
rescaled to `D`.

At `(A,K)=(24,14)`, `s=12`, `w_0=4096`, the 166320
original words give 61 initial coarse pairs. Three forward unit
observations leave six of them; adding the immediately preceding
backward observation leaves zero. Two forward observations and
three backward observations also leave zero. These are complete
finite joins, not a hypothesis about independent observations.

The mixed congruence majorant is different from actual unit survival.
Its first three counts in binary depth at ternary depth zero are
`61,29,19`; its count at `(t,h)=(1,1)` is eleven. Consequently,
at `(t,h)=(1,0)` **both** single-digit normalized changes are
positive:

\[
 2\cdot19>29,\qquad 3\cdot11>29.                        \tag{16}
\]

Even choosing the more favorable radix does not give a universal
nonincreasing one-digit majorant. A packet or a bounded positive
increment budget is essential. This counterexample concerns the
mixed congruence majorant; it does not rule out stronger estimates
that retain all intervening unit locations.

The two kinds of precision are demonstrably different at `(40,24)`.
The retained word

\[
 0111010010001111011110010111001111100011
\]

has actual initial addresses `230771479001,230771061209`
in one width-`2^20` cell, with difference

\[
 417792=2^{13}\,3\,17.                                 \tag{17}
\]

It passes thirteen binary congruence tests, but fails the second
ternary test. Its last two bits are `11`. The backward pair
remains in one cell at time `-1` and separates at time `-2`,
as (4) requires. This is a nonclosing word. Across the complete
`(40,24)` crossing product law, six forward and four backward
unit observations leave zero, whereas six forward observations
alone leave 24 pairs.

The positive trivial control at `(12,6)` retains the repeated word
`010101010101` under every observation; its two addresses are
equal. Both unit maps also preserve every rotation of the actual
negative cycle at `(11,7)`, with conductor `-139` and carry 2363.
The simplified positive-fold formula (8) is not asserted with
`D=abs(Delta)` for a negative conductor. The inherited translated
mod-five and phase-profile controls remain in the evidence suite.

## What this changes in the sketch

The return-length moment cannot pay for long unobserved excursions.
Unit observations replace that false supplier with the proved
divisibility credits (4). Using both directions accesses a right
suffix as well as a left prefix and can prune binary plateaus before
all binary address bits have been resolved. Treating either kind of
credit as a fair digit, or assuming an automatically favorable choice
between the two, fails by (16).

The quantitative obligation is a **weighted block estimate for the
paired folded prefix and suffix labels**, conditional on their actual
coarse locations. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/adaptive_radix_packets|adaptive
radix argument]] compares global block choices with choices made separately
in each located class. It proves an exact variation credit and a strict
finite gain, while refuting automatic four-digit contraction for both
versions. Any remaining proposal must pay its positive increments under
(13). A selected regular piece or an endpoint condition equivalent to
zero closures does not answer that obligation.

The conditional-flattening contribution could supply a complete
weighted family of original word pieces, with their source shifts
and translations. Those word labels permit evaluation of (7)-(8).
The source theorem does not provide flatness of these new labels:
that is an additional arithmetic obligation, not a strengthened
reading of a provisional sibling result. The source standing stays
claims-checked and proof-unverified, and no source proof step is
used in the elementary arguments on this page.
