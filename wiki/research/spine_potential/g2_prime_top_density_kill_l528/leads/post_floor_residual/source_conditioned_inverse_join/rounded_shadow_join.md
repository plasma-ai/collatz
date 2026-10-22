---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/rounded_shadow_join
desc: |
  A failed construction of efficient positive joins from forced
  rounded-shadow resets. An actual negative-anchor splice has exact
  endpoint guards, but both its negative initial and terminal heights
  must grow superlinearly. The small rounded terminal shadow cannot
  supply cofinal efficient joins, regardless of the initial anchor.
tags: []
sources: []
created: 2026-10-21T15:12:42Z
updated: 2026-10-21T15:12:42Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/rounded_shadow_join

This author-recorded attempt by Plasma AI tries to turn the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/real_completion_payment|forced
rounding events]] into actual inverse words with a strict efficiency gain
on one fixed positive source. The construction changes the whole head,
so it goes beyond a literal-prefix repair. Its failure below is a height
theorem for that construction, not an exclusion of all inverse words or
of the full PF-H2-minus residual.

## Source and rounded companion

Let `x_t=T^t(n)` be one fixed positive integer orbit satisfying Div and
`(F)`. In the notation of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/inverse_efficiency|efficiency
calculus]],

\[
 A_t=3^{O_t}/2^t,\quad L_t=x_t/A_t\uparrow L<\infty,
 \quad e_t=L A_t-x_t\geq1,\quad e_t/x_t\longrightarrow0.
\]

Put `q_t=floor(e_t)>=1`, `eta_t=e_t-q_t`, and `s_t=-q_t`.
For the actual source symbol `w_t`,

\[
 c_t=2q_{t+1}-3^{w_t}q_t+w_t\in\{-1,0,1,2\}.
\]

The real-completion argument forces a nonzero `c_t` in every sufficiently
late fixed-horizon bounded-depth certificate. It does not make `s_t` an
actual negative orbit. Direct substitution into `T(s_t)` gives the four
nonzero corrections `Delta_t=s_(t+1)-T(s_t)`:

| `(w_t,c_t)` | Parity of `q_t` | `Delta_t` |
| --- | --- | --- |
| `(1,2)` | odd | `-1` |
| `(0,-1)` | odd | `q_t` |
| `(1,-1)` | even | `1-q_t` |
| `(1,1)` | even | `-q_t` |

Every listed correction satisfies `0<abs(Delta_t)<=q_t`.

## Pullback through an unchanged prefix

The most direct transplant adds `Delta_t` to the endpoint of the actual
first `t+1` source symbols, retaining that whole prefix. If its count is
`Q=O_(t+1)`, the proposed original source is

\[
 n'=n+2^{t+1}\Delta_t/3^Q.
\]

Its full integrality condition is `3^Q | Delta_t`. But

\[
 \frac{q_t}{3^Q}
 =\frac{q_t}{x_t}\frac{L_t}{2^t3^{w_t}}\longrightarrow0.
\]

Eventually none of the four nonzero corrections passes that guard. The
positive correction would also increase the source. More generally,
the binary-cylinder argument on the efficiency page rules out a smaller
positive source sharing any sufficiently long initial parity prefix.

Splitting a fixed correction into signed binary digits does not change its
value or its divisibility by `3^Q`. A sum of corrections transported from
different times could cancel in its cleared numerator; that different
construction is not excluded. It must retain the transport weights and
produce an actual ordered word, rather than only a signed scalar.

One proposed way to realize those scalar translations also fails a branch
guard. With `D(x)=2x` and `H(x)=3x+1`, the rational-affine identity

\[
 H D H^{-1}D^{-1}(x)=x-1
\]

holds, reading composition from right to left. Here `D` is a genuine
inverse-even branch; realizing `H` as an odd step followed by `D`
requires its input to be odd. The first two operations would require
`x` even and `x/2=4 (mod 6)` for `H^{-1}` to undo a legal odd step.
The next `D` then makes the input of the final `H` even. Thus this
unit-translation itinerary has no legal integer realization. This rejects
that commutator, not all affine-group rewrites.

## A genuine head-changing splice

Choose an actual negative orbit word `beta` sending `-Q` to `-R`, with
`Q,R>=1`, length `M>=0` and odd count `0<=P<=M`. Its carry is

\[
 C_\beta=3^P Q-2^M R.
\]

At a positive endpoint `x_N`, the same word has predecessor

\[
 y=\frac{2^M(x_N+R)}{3^P}-Q.                              \tag{1}
\]

It is an actual positive integer join exactly when

\[
 3^P\mid x_N+R.                                          \tag{2}
\]

Indeed (2) is equivalent to integrality of (1), and substitution gives
the complete endpoint equation `2^M x_N=3^P y+C_beta`. This forces
every intermediate parity and integer, and positivity follows from the
positive endpoint. No original prefix is copied and no partial conductor
is substituted for the denominator.

For example, the word `1` takes `-1` to `-1` and takes `3` to `5`.
The positive source `13` reaches `5` along `100`. This splice has
`Q=R=1`, `M=P=1`, original length three and count one, so its
efficiency is four and its new seed is `3<13`. Small anchors can give
an isolated finite success; the obstruction below concerns late endpoints
of a Div+F source.

The natural rounded-shadow proposal takes `R=q_N`, perhaps with a fixed
or moving initial negative anchor. If `Q=q_0` and the required negative
path exists, (1) becomes

\[
 y=\frac{L-\eta_N/A_N}{\Theta}-q_0,
 \qquad \Theta=2^{N-M}3^{P-O_N}.                           \tag{3}
\]

This is an exact possible source comparison, not a construction of the
path or guard (2).

### Local reset connectivity already fails

Replacing each reset by a genuine negative path cannot be justified
from its local rounding data:

- `(w,c,q)=(1,2,1)` asks for `-1` to reach `-2`, but `-1` is fixed.
- `(0,-1,5)` asks for `-5` to reach `-2`, but its cycle is
  `-5,-7,-10`.
- `(1,-1,2)` asks for a nonempty return from `-2` to itself, but
  `-2` goes to the fixed point `-1`. The empty word is available if
  permitted, but replacing one odd step by it has clock ratio `2/3`,
  an efficiency loss.
- `(1,1,2)` asks for `-2` to reach `-3`, excluded by the same orbit.

These states are consistent with real rounding. The formal period `1110`
has remainders `19/11,23/11,29/11,38/11` and supplies the first,
third and fourth examples. Prepending a zero to the phase `29/11`
gives `58/11`, supplying the second. These are formal local controls,
not positive integer realizers of the residual hypotheses.

## Both negative heights must be large

The following bound allows **any** actual word `beta`, not just a
local reset replacement. Assume it joins a positive integer `y` to
`x_N`, also sends `-Q` to `-R`, and has efficiency `Theta>=1`.
Then, with

\[
 \mu=\log_{3/2}2>1,\qquad \nu=\log_{3/2}3=\mu+1>1,
\]

one necessarily has

\[
 Q\geq A_N^\mu-L,\qquad R\geq A_N^\nu-x_N.                \tag{4}
\]

Here is an exact integer form, avoiding any numerical logarithm. Define

\[
 h_N=\min\{h\geq0:3^h2^N\geq2^h3^{O_N}\}.
\]

Then

\[
 M\geq P\geq h_N,\qquad
 Q\geq2^{h_N}-\lfloor L\rfloor,\qquad
 R\geq3^{h_N}-x_N.                                       \tag{5}
\]

**Proof.** Subtracting the positive and negative endpoint equations yields

\[
 2^M(x_N+R)=3^P(y+Q).
\]

Coprimality gives one positive integer

\[
 k=\frac{x_N+R}{3^P}=\frac{y+Q}{2^M}\geq1.                \tag{6}
\]

Efficiency and `P<=M` give

\[
 A_N\leq3^P/2^M\leq(3/2)^P,
\]

so `P>=h_N` and `M>=h_N`. The positive-source bound on the efficiency
page gives `1<=y<=L`. Equation (6) now gives
`Q=2^M k-y>=2^{h_N}-floor(L)` and
`R=3^P k-x_N>=3^{h_N}-x_N`, proving (5). Finally
`h_N>=log_(3/2) A_N`, which implies (4).

Under Div+F, `A_N` tends to infinity while `x_N=A_N L_N<=L A_N`.
Consequently neither `Q_N=O(x_N)` nor `R_N=O(x_N)` can furnish
efficient joins cofinally. The two restrictions are independent:

- A fixed or contemporaneous rounded initial anchor is too small even if
  the negative terminal value is unrestricted.
- A terminal shadow `R=q_N=o(x_N)` is too small **regardless of the
  size or time of the chosen initial negative anchor**.

The second restriction rules out the natural whole-head rounded-shadow
splice even after its initial-anchor restriction is removed. A larger
search for negative paths to that same small terminal shadow cannot repair
the construction.

There is no obstruction here to arbitrary efficient inverse words. For
any such word, a negative representative of its parity cylinder can be
chosen by replacing `y` with `y-k2^M` for a sufficiently large integer
`k`. Its endpoint becomes `x_N-k3^P`. Both negative magnitudes can be
large, exactly as (4) requires. Constructing an efficient word in that
unrestricted setting is still the missing supplier, not a consequence
of this representation.

## Post-mortem and reopening condition

The attempt started from an actual integer rounding event, so it did not
mistake a formal H2 word for a fixed positive source. Pullback through the
unchanged prefix failed the full ternary guard. Signed binary scalar
translations failed to supply a legal branch itinerary. The negative
splice repaired both defects by using a genuine word and its complete
endpoint equation, but (4)--(5) show that a small terminal companion cannot
carry a late efficient join. Thus the forced event has not been converted
into a gain or a positive fixed payment.

Retrying that small-shadow attachment, even with an unbounded initial
anchor, is not justified. A different construction would need an actual
signed carry return with a large negative terminal representative, or a
positive-word operation that does not use the rounded shadow as its
negative endpoint. It must force the full source guard and efficiency,
not merely name the required return. No such supplier is proved here.
The whole H2 cone, fixed positive origin and bounded real completion remain
in the open problem; no result above replaces them by local data.

All arguments are author-recorded and unreviewed. The
[exact evidence](evidence/_index.md) replays the finite splice, actual
negative cycles, rounded states, and rejected guard controls. The
unbounded height theorem is the proof above; finite checks certify no
divergent source or whole-target exclusion.
