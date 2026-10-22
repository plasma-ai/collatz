---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/unit_rotation_balance
desc: |
  Unit rotations turn a short real residue interval into a finite filter
  for the literal closing phase. An exact valuation charge contracts but
  contains the unpaid closing mass. Adjacent exchanges cancel paired
  survivors; their fixed and boundary terms can have positive surplus.
tags: []
sources: []
created: 2026-10-21T02:25:41Z
updated: 2026-10-21T02:25:41Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/unit_rotation_balance

***

This author-recorded attempt by Plasma AI concerns the signed estimate in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced
phase sketch]]. The finite filter, compensation identities and exchange
cancellation below are proved here. Neither tested compensation supplies an
affordable bound for the whole measure. The signed phase estimate and L526
remain open.

## The original probability space

Keep the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/crossing_slice|near-balanced
crossing product]], including its repeated words. Thus

\[
 A=2m,\quad 4/7<K/A<\log_3 2,\quad
 D=2^A-3^K\ge2^{A-1},\quad A\ge20,
\]

\[
 a=m-1,\quad j=\lfloor K/2\rfloor-1,\quad k_2=K-j,
 \qquad w=0u1v.
\]

The two independent uniform tails have lengths `m-2,m` and weights
`j,k_2-1`. Write `Omega` for their original product and
`N_a=binom(m-2,j)binom(m,k_2-1)` for its size. Its exact divided carry is

\[
 Z=\frac{S(w)}2
   =3^{k_2}S(u)+2^aS(v)+2^{a-1}3^{k_2-1}.             \tag{47}
\]

All probabilities below use this same measure. Conditioning on survival
does not leave the tails independent. The closing probability `c` and its
normalization are

\[
 c=\Pr(D\mid S(w)),\qquad Q_a=Dc.
\]

The crossing reduction gives `Q_all<=A p_a Q_a`, where
`p_a=N_a/binom(A,K)`. Apply this multiplier once, outside any weighted
decomposition of `Omega`. A bound for `Q_a` with specified constants and
exponent below `1/100` would compose with the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|explicit
repetition consumer]], without a separate finite remainder. No such bound
is obtained below.

## Unit rotations have a finite terminal horizon

Let `w_t` be the left rotation of `w` by `t` places, and let `b_t` be its
first bit. Define

\[
 z_t=\operatorname{bal}_D(2^{-1}S(w_t)),\quad
 h=\lfloor(D-1)/8\rfloor,\quad R=\operatorname{bitlength}(h),
\]

where `bal_D` takes the representative in `[-(D-1)/2,(D-1)/2]` and
`2^{-1}` is the inverse modulo `D`. Put

\[
 E_t=\{|z_i|\le h\text{ for }0\le i\le t\},
 \qquad p_t=\Pr(E_t).
\]

The literal rotation identity, with its `+1` branch offset, is

\[
 2S(w_{t+1})=3^{b_t}S(w_t)+b_tD.
\]

Consequently `2z_(t+1)=3^b_t z_t mod D`. If both residues lie in
`[-h,h]`, the difference has absolute value at most `5h<D`. Thus it is
zero as an integer:

\[
             2z_{t+1}=3^{b_t}z_t.                     \tag{48}
\]

After `t` surviving edges, `2^t z_t=3^(b_0+...+b_(t-1))z_0`.
The multiplier on the right is odd, so `2^t` divides `z_0`.
Since `2^R>h`, this proves

\[
             E_R=\{z_0=0\},\qquad p_R=c.             \tag{49}
\]

The converse in (49) holds because a zero residue stays zero. Also
`R<=A-3` and `D<=8*2^R`: write `D=8h+r` with
`r in {1,3,5,7}` and use `h<2^R`. These are deterministic filter facts,
not a decay estimate for `p_t`.

Testing only selected returns can miss the necessary intermediate exit.
For the word `010010110111111010011010` at `(A,K)=(24,14)`, the
first three unit residues are `14438,7219,-5986295`. The radius is
`1499280`, so the word leaves at time two. Any return test that skips
that excursion cannot invoke (48). For a jump of length `r` and weight
`k`, the sufficient no-winding condition instead is
`2^r h_next+3^k h_previous<D`.

The proof of (48)-(49) also works with `abs(Delta)` for a negative
conductor. The true negative cycle at `(11,7)`, conductor `-139`, and
the trivial positive cycles stay at zero. Positivity must enter a
quantitative supplier; it cannot be inferred from this filter.

## The positive integer shadow and the dependence it retains

On `E_t` define

\[
                    x_t=\frac{S(w_t)-2z_t}{D}.        \tag{50}
\]

This is an integer. Since `S(w_t)>0` and `|2z_t|<D/4`, it is
nonnegative. As `D` is odd, its parity is `b_t`. Combining the literal
rotation with (48) gives, on every surviving edge,

\[
                  x_{t+1}=\frac{3^{b_t}x_t+b_t}{2}.  \tag{51}
\]

Thus the small residue error shadows a genuine nonnegative integer
trajectory with the prescribed bits for as long as it survives. In
particular an integer shadow at zero cannot survive a future prescribed
one bit. This conclusion retains the sign of the conductor. For a negative
conductor use `Delta` in the denominator of (50) and `abs(Delta)` in
the balanced representative; the corresponding integer shadow is nonpositive.

The shadow does not supply independent random parity tests. At the initial
crossing write `Z=z_0+DQ`. Then `x_0=2Q`. For `r<=m-2`, survival implies

\[
                    S(u)=-3^j Q\pmod{2^r}.           \tag{52}
\]

Indeed the last two terms of (47) vanish modulo `2^r`, and
`D=-3^K mod 2^r`. For a fixed `Q`, the triangular carry formula determines
the first `r` bits of `u` from (52). But `Q` is determined by both tails
through the folded real address. Counting these bits as independent savings
after revealing `Q` would assume the parity compatibility that needs proof.
The integer-shadow identity exposes that dependence; it does not bound it.

## The exact signed balance and its required budget

On `E_t`, an odd `z_t` cannot survive the next step. An even `z_t`
survives exactly when `b_t=0` or `3|z_t|<=2h`. Define

\[
 \delta_t=\tfrac12\mathbb E[\mathbf1_{E_t}(-1)^{z_t}],
 \qquad
 \ell_t=\Pr(E_t,\ z_t\text{ even},\ b_t=1,\ 3|z_t|>2h).
\]

Then the exact recurrence and its telescoping form are

\[
 p_{t+1}=\tfrac12p_t+\delta_t-\ell_t,\qquad
 2^R c=p_0+\sum_{t<R}2^{t+1}(\delta_t-\ell_t).          \tag{53}
\]

Neither formula is an estimate. An explicit possible supplier would be
nonnegative charges `Phi_t` and errors `epsilon_t` satisfying, for
`q=401/800`,

\[
 p_{t+1}+\Phi_{t+1}\le q(p_t+\Phi_t)+\epsilon_t.        \tag{54}
\]

It would give

\[
 Q_a\le8(1+\Phi_0)2^{A/200}
       +D\sum_{t<R}q^{R-1-t}\epsilon_t.               \tag{55}
\]

Here `p_0<=1`, `D<=8*2^R`, and
`log_2(401/400)<1/200`, using `ln(1+x)<x` and `ln 2>1/2`.
To compose with the consumer, the initial charge and the entire weighted
error sum must have explicit bounds yielding an exponent below `1/100`.
An abandoned class costs its terminal mass times `D`; placing that mass
in an early error and assuming later contraction for it is invalid.

Even the zero-charge form of (54) is false. The complete `(24,14)`
crossing product has `N_a=166320` and survivor counts

\[
 41569,19464,10360,4940,2142,1041,450,183,77,1,1,0,\ldots,0.
                                                               \tag{56}
\]

At `t=1` the even and odd counts are `10360,9104`, and there is no
real escape. Thus `delta_1=628/N_a`, and
`10360>(401/800)19464`. At `t=2` the counts are `5209,5151`
with `269` real escapes. The positive and negative defects occur at
different times; a useful compensation must account for their actual
later multipliers, including the last surviving atoms.

## A contracting valuation charge contains the unpaid answer

Set `v_2(0)=infinity`, and define present-state weights

\[
 W_t(z)=q^{-\min(v_2(z),R-t)},\quad
 M_t=\mathbb E[\mathbf1_{E_t}W_t(z_t)],\quad
 \Phi_t=M_t-p_t\ge0.                                  \tag{57}
\]

On a surviving nonzero edge the valuation drops by one; for zero the
remaining horizon drops by one. In both cases
`W_(t+1)(z_(t+1))=q W_t(z_t)`. Removing killed states proves
`M_(t+1)<=q M_t`, so (54) holds with zero error and `M_R=c`.
This is an exact construction of the local inequality. Its initial
budget is the broken link.

For `T_r=Pr(|z_0|<=h, 2^r divides z_0)`, a finite geometric sum gives

\[
 M_0=p_0+(q^{-1}-1)\sum_{r=1}^R q^{-(r-1)}T_r,
 \qquad T_R=c,\qquad M_0\ge q^{-R}c.                  \tag{58}
\]

For example, the unproved family `T_r<=B2^(-r)` would imply
`M_0<=1+(399/2)B`. Its last member already gives `Dc<=8B`.
Assuming these dyadic tails therefore supplies the missing phase bound
rather than deriving it. A polynomial bound on the weighted sum in (58)
is also open.

One can omit zero and use `q^(-v_2(z))` on the nonzero survivors. The
whole-measure recurrence then has the error `(1-q)c` at every step.
Its exact terminal bill is

\[
 D\sum_{t<R}q^{R-1-t}(1-q)c=Dc(1-q^R).                \tag{59}
\]

It pays essentially the unknown answer. Cancelling `c` in the iterated
inequality leaves only nonnegativity of the initial nonzero moment.

The available injectivity bound is far too weak to repair (58). Put
`M=max(binom(m-2,j),binom(m,k_2-1))`. Each individual residue of the
sum of the two injective tail laws has probability at most `1/M`. Hence

\[
 T_r\le\frac{2\lfloor h/2^r\rfloor+1}{M},\qquad
 M_0\le p_0+
 \frac{399h(1-(400/401)^R)+q^{-R}-1}{M}
 \le1+\frac{401h}{M}.                                \tag{60}
\]

For the last step use `q^(-R)<=2^R<=2h`. The proved tail entropy gives
`M>=2^(3A/8)/(m+1)`, so this available upper bound is only of order
`poly(A)2^(5A/8)`. That is not a lower bound on the actual moment; it
shows that this supplier has no useful estimate from marginal injectivity.

More generally, a time-independent pointwise weight `W(z)>=1` cannot
contract at an absorbing zero: it would require `W(0)<=qW(0)`.
A finite-horizon pointwise weight whose terminal value at zero is at least
one must assign initial value at least `q^(-R)` there. Grouping a bounded
number of unit steps does not remove this cost. These are restrictions on
pointwise certificates, not on transfers of charge between different
original labels.

## An exchange cancels paired survivors but leaves a signed boundary

There is a concrete cancellation using information discarded by (57).
At a time `t`, suppose the original positions `t+1,t+2`, read cyclically,
both lie in the same free tail. Let `tau_t` interchange those two bits.
It is a measure-preserving involution of `Omega`. On a mixed pair it
changes the divided carry of `w_t` by

\[
          2^{-1}\bigl(S((\tau_t w)_t)-S(w_t)\bigr)
                         =\pm3^s,                    \tag{61}
\]

where `s` is the number of ones after that pair in `w_t`. The equality
is over the integers: the exchanged positions are one and two of this
rotated word. Since `s<=K-1`, the deep-conductor condition gives
`3^s<=D/3`. If both labels are in `E_t`, their centered residues differ
by (61), with no extra multiple of `D`: such a multiple would have
absolute value at least `D-3^s>=2D/3>2h`. The difference is odd, so
their parity signs cancel.

Let `F_t` be the surviving labels with equal exchanged bits, and `B_t`
the surviving mixed labels whose exchanged partner is outside `E_t`.
The rest partition into cancelling pairs. Therefore

\[
 2N_a\delta_t=
       \sum_{w\in F_t}(-1)^{z_t(w)}
       +\sum_{w\in B_t}(-1)^{z_t(w)}.                 \tag{62}
\]

This is an exact boundary identity, not a bound for the two terms.
The same positive test cell gives at `t=1`, swapping original positions
two and three, the following complete partition:

| Class | Number of surviving labels | Even minus odd |
| --- | ---: | ---: |
| Fixed labels `F_1` | 9156 | 1172 |
| Boundary labels `B_1` | 6184 | 84 |
| Paired mixed survivors | 4124 | 0 |

Their signed total is `1256`, while `ell_1=0`. Thus this exchange does
not make positive surplus pay for a same-step real escape. A partner may
be outside `E_t` because of an earlier failed test even if its current
residue is small; replacing `E_t` by only its current interval deletes
the boundary information.

## Post-mortem and remaining construction

The attempted gain was to pay the parity surplus by a present-state
compensation, then apply (55) and the existing repetition consumer.
Unit rotations repair the missed-excursion issue and give an exact finite
horizon. The integer shadow shows what arithmetic the survivor restriction
really retains. Neither fact makes the surviving parity unbiased.

The valuation construction proves the requested local contraction but
fails at its initial bound. Omitting zero moves exactly the same cost into
the error sum. A scalar valuation or bounded-block version should not be
retried as though its local contraction were the missing estimate.

The adjacent exchange uses the original labelled product and cancels all
paired mixed survivors. It fails as a zero-charge supplier at its fixed
and historical boundary terms, which can both have positive signed mass
without a current real escape. This counterexample does not refute a
longer exchange, compensation across times, or an aggregate coupling.
It specifies the terms such a repair must pay. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/longer_exchange|balanced-prefix
construction]] supplies a longer involution and its exact history-boundary
identity, with the remaining payment stated there.

The remaining construction is a transfer between original labels that
controls the two sums in (62), retains both actual folded addresses and
the offset in (47), and proves an affordable initial and terminal budget
in (55). No such transfer is constructed here. Any analytic product cover
used for it must account for every pair with its original mass, including
singletons, repeated words and pieces with a small convolution norm.
The norm classification alone says nothing about their parity boundary.
The hard quantitative phase link has not advanced to a proved estimate.

The route's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/_index|evidence]]
reconstructs (56), the exchange partition, the valuation identities and
the literal positive, trivial, translated and negative controls. Finite
tests decide the specified local candidates; the all-length identities
rest on the proofs above.
