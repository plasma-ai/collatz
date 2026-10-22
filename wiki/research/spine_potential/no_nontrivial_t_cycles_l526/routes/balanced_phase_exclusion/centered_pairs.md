---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/centered_pairs
desc: |
  Exact conditional pair law for the literal carry, centered at x=3/2.
  The signed cosine product keeps the ordered profile, both balanced
  dilations and the global conductor. A profile-count sign rule fails;
  a signed correlation estimate for the full mixture remains open.
tags: []
sources: []
created: 2026-10-20T21:43:11Z
updated: 2026-10-20T21:43:11Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/centered_pairs

***

The identities here refine the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
carry convolution]] without imposing closure conditioning. They are
author-recorded. Neither the identities nor their finite checks prove
a signed phase estimate. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/phase_arc_tests|phase
tests]] distinguish two failed local estimates from the open full sum.

## An exact coordinate retaining the offset

Set `y=2x-3`. The shortcut branches become

\[
 G_0(y)=(y-3)/2,\qquad G_1(y)=(3y+5)/2.
\]

For a word of length `A` and weight `K`, put

\[
 T(w)=2S(w)-3\Delta,\qquad \Delta=2^A-3^K.
\]

Then `G_w(y)=(3^K y+T(w))/2^A`. Since `Delta` is odd, its
divisibility into `T` and `S` is equivalent. The pair data are

| Pair | Weight | Original carry S | Centered carry T |
| --- | ---: | ---: | ---: |
| 00 | 0 | 0 | -9 |
| 10 | 1 | 1 | -1 |
| 01 | 1 | 2 | 1 |
| 11 | 2 | 5 | 25 |

These offsets come from the literal `+1`. They cannot be replaced by
unlocated symmetric mass.

For `A=2m`, condition on the ordered pair-weight profile
`kappa=(kappa_0,...,kappa_(m-1))`, with entries in `{0,1,2}` and
sum `K`. Define

\[
 d_i=4^i3^{\sum_{t>i}\kappa_t},\quad
 I=\{i:\kappa_i=1\},\quad
 E_\kappa=25\sum_{\kappa_i=2}d_i-9\sum_{\kappa_i=0}d_i.
\]

Conditional on this profile the mixed-pair orientations are independent
fair signs, and

\[
 T=E_\kappa+\sum_{i\in I}\sigma_i d_i,
       \qquad \sigma_i\in\{-1,1\}.                     \tag{12}
\]

The profile has probability `2^|I|/binom(A,K)`. The profiles partition
the fixed-weight words, so these probabilities sum to one. No
independence after conditioning on closure is asserted.

An equivalent integer subset-sum description is

\[
 B_\kappa=\sum_{\kappa_i=1}d_i+5\sum_{\kappa_i=2}d_i,
 \qquad S=B_\kappa+\sum_{i\in I}\epsilon_i d_i,
 \quad \epsilon_i\in\{0,1\}.
\]

Telescoping the block conductors gives

\[
 \Delta=\sum_i(4-3^{\kappa_i})d_i,\qquad
 2B_\kappa+\sum_{i\in I}d_i-3\Delta=E_\kappa.           \tag{13}
\]

For `D=abs(Delta)>1`, let `gamma=2^(-1) mod D` and
`e_D(z)=exp(2 pi i z/D)`. Equations (12)-(13) give the exact
conditional characteristic function

\[
 \Phi_\kappa(h)
 =\mathbb E[e_D(hS)\mid\kappa]
 =e_D(h\gamma E_\kappa)
    \prod_{i\in I}\cos(2\pi h\gamma d_i/D).              \tag{14}
\]

The cosines are signed. At `D=1` the characteristic function is simply
one. For odd length `2m+1` with final bit `c`, replace `d_i` by
`4^i 3^(c+sum_(t>i) kappa_t)` and add `4^m*(-3)` or `4^m*5`
to `E`, according as `c=0` or `c=1`. Add `4^m*c` to `B`.
The profile probability is still `2^|I|/binom(A,K)`, now with
`sum kappa_i+c=K`. These formulas follow by composing the last branch;
they also keep (12)-(14) valid.

## Composition through a balanced cut

For `A=a+b`, first-block weight `j`, set

\[
 \alpha=3^{K-j},\quad\beta=2^a,\quad
 \Delta_u=2^a-3^j,\quad\Delta_v=2^b-3^{K-j}.
\]

The two identities to use together are

\[
 \Delta=\alpha\Delta_u+\beta\Delta_v,\qquad
 T(uv)=\alpha T(u)+\beta T(v).                            \tag{15}
\]

Pairing separately inside each half, with its final bit when needed,
therefore gives center `alpha E_u+beta E_v` and increments
`alpha d_(u,i)`, `beta d_(v,i)`. The two half profiles are independent
conditional on `j`, before closure. Average with the unchanged weights

\[
 p_j=\binom aj\binom b{K-j}/\binom AK.
\]

For the `3+3` cut at `(A,K)=(6,3)` they are
`(1,9,9,1)/20`. The outer singleton factors remain present and
the original carries `37,74` still close modulo `37`.

One must evaluate both half laws at the global conductor. A local
multiple of `Delta_u` is generally nonzero modulo `Delta`. Writing a
half's original carry via `2B+sum d` and deleting its `3Delta_u`
term alone is invalid. The two deletions together are legitimate
because (15) makes their total `3Delta`. Deriving the merged law in
the `T` coordinate avoids this trap.

## A count-only sign rule is false

Surplus `11` pairs and `Delta>0` do not determine the sign of `E`.
At `(A,K)=(24,14)`, `Delta=11994247>=2^23`, the ordered profiles

\[
 (2^7,0^5),\qquad(0^5,2^7)
\]

give respectively `E=-26449571` and `E=9725983339`. Powers in these
tuples mean repetitions of entries. The type counts agree; only the
addresses differ. For even `K`, the first ordering in general gives
`E=5*3^K-2^(K+1)-3*2^A`, which is negative in the deep-conductor
region. The ordered suffix powers are essential data.

Singleton profiles also require actual treatment. For even `K`, their
total probability is `binom(A/2,K/2)/binom(A,K)`. Discarding any set
of profiles of mass `q` by the bound one on conditional probabilities
costs `Dq` in `1+R`. Even one profile costs at least `D/N`, which
is exponentially large in the sparse regime. A small probability is
not a sufficient error bound at this normalization.

## A remaining exact recurrence

Keep a global odd modulus `D`, and define the unnormalized centered
kernel for a length `L`, weight `k` subword by

\[
 F_{L,k}(h)=\sum_{|w|=L,\ |w|_1=k}e_D(hT(w)).
\]

The first-pair decomposition gives, for `L>=2`,

\[
\begin{split}
 F_{L,k}(h)={}&e_D(-9h3^k)F_{L-2,k}(4h)\\
 &+2\cos(2\pi h3^{k-1}/D)F_{L-2,k-1}(4h)\\
 &+e_D(25h3^{k-2})F_{L-2,k-2}(4h).                       \tag{16}
\end{split}
\]

Omit a term if its remaining weight is invalid; its negative power
then need not be defined. The boundary kernels are `F_(0,0)=1`,
`F_(1,0)=e_D(-3h)` and `F_(1,1)=e_D(5h)`. Dividing by
`binom(L,k)` gives the exact hypergeometric weights, including the
factor two on the mixed pair. This is a recurrence with both dilation
channels and the literal center, not an upper bound. Its coefficients
cannot be replaced by their magnitudes for the signed consumer.

The full closing functional is obtained by setting `D=Delta_(A,K)`,
using `F_(A,K)(gamma h)/N`, and summing over all frequencies. A useful
next estimate must control that signed functional, or a specified
weighted subset of it with a proved bound on its complement. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/phase_arc_tests|positive
resonances and relaxed-center counterexample]] show why neither a
uniform sign rule at individual frequencies nor a single interval
certificate per profile supplies the required bound.
