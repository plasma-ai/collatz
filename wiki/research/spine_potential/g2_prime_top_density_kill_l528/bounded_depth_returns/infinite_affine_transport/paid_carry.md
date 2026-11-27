---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_carry
title: "One paid output through signed carries and renewed divisibility"
desc: "One paid adjacent output has finite depth consumers and an integer amplitude trap; separate cofinal divergence and H2 suppliers remain open."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T20:56:13Z
---

# One paid output through signed carries and renewed divisibility

***

The target remains
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's exclusion of divergent H2 ordinary orbits]].
All results on this page have author standing only. The construction
does not yet supply a smaller divergent H2 output for a hypothetical
least source.

## Whole argument and the remaining supplier

1. If the target fails, choose its least positive integer $n$.
   Every positive integer in its eventual component is at least $n$,
   and $n\equiv3\pmod4$, $n\not\equiv2\pmod3$.
   The latter restriction follows from the smaller positive odd
   predecessor $(2n-1)/3$ when $n\equiv2\pmod3$.
   This minimum does not exclude smaller divergent H1 outputs.
2. Pay $m=n-1$ once.
   [[theory/g2_divergence/L9396_paid_entry_and_adjacent_reset/_index|L9396 gives a literal merger-or-reset on every eligible original]].
   A merger contradicts minimality. Otherwise the pair reaches
   $(x,y)=(9v+2,v)$ with level $k=2$ and carry $R=7$.
   Its original price is retained, not replaced by a freely chosen $v$.
3. **[GAP 1: amplitude supplier.]** On that same pair, prove
   $F_y(t)\le C F_x(t)$ cofinally for a finite $C$ depending on the
   original, or force a merger or original descent.
   Here $P_x(t)=3^{q_x(t)}/2^t$ and $F_x(t)=(x_t+1)/P_x(t)$.
   Capture coverage is unsupplied. The sufficient assertion that a
   negative capture bounds all later pre-descent $Q$ by two is false,
   and no universal replacement constant works. This does not exclude
   a larger original-dependent or H2-specific estimate.
4. **[GAP 2: full-depth supplier.]** For the same paid output,
   prove an eventual finite bound
   $\min(a_y(t)+1,d_y(t))\le H$ at every insertion $e_t=0,\delta_t=1$,
   or supply another proved full-envelope comparison.
   The allowance may depend on the one original, but not on the clock.
   Alternatively, supply cofinally many clocks with $D_x(t)\le V$,
   $L=v_2(|x_t-y_t|)>0$ and an even endpoint $0\le s<L$ satisfying
   $(y_{t+s}+1)^3\le2^{V+2s}$.
   Here even means the output value is even, not that the offset is even.
   The amplitude bound may hold on a different cofinal set for the same
   fixed output. Alternatively,
   [[theory/g2_divergence/L9407_direct_finite_depth_audit/_index|a direct run audit certifies the full output envelope without parity agreement]].
5. [[theory/g2_divergence/L9387_short_insertion_amplitude_transport/_index|L9387's amplitude implication transfers ordinary divergence]],
   and
   [[theory/g2_divergence/L9395_end_insertion_depth_transport/_index|L9395 transfers full H2 under the endpoint allowance]].
   For the alternative,
   [[theory/g2_divergence/L9401_finite_agreement_depth_certificate/_index|L9401 certifies the whole output envelope from the finite common window]].
   This contradicts the numerical minimum using the same smaller $m$.

The conjunction of the universal supplier at hypothetical minima is
equivalent to L528 by this implication and vacuity in the reverse
direction. It is not a strictly weaker keystone.
Amplitude alone has not been shown equivalent to L528.
[[theory/g2_divergence/L9404_subexponential_amplitude_criterion/_index|A cofinal subexponential relative amplitude is an exact relaxed divergence criterion]],
but it too leaves H2 unsupplied.
The route must also discharge
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|the open GE_bin ordinary block-family exclusion]].
Its [exact remaining supplier and cost](ge_bin.md) are retained separately.

An alternative proper entry is
$m=\lfloor7(n+1)/8\rfloor-1$, with input shifted by three.
L9396 covers both residues three and seven modulo eight, with budgets
$-8$ and zero. This closes entry coverage only. The budget already
becomes positive at comparison clock six for $(n,m)=(27,23)$.

## Carry and payment equations

For the actual synchronous pair set

$$
k=q_x-q_y,\qquad R=3^k(y+1)-x\in\mathbb Z[1/3].
$$

Then

$$
\frac{F_y}{F_x}=\frac{x+R}{x+1},\quad
k'=k+e-\delta,\quad
R'=\frac{3^eR-e+(1-\delta)3^{k+e}}2.
$$

At the initial reset $R=7$. During an output odd run it follows the
native signed cycle $7,10,5$. The
[[theory/g2_divergence/L9397_native_carry_reset_bursts/_index|paid family $n=2^{L+4}s-5,\ m=n-1$ has arbitrarily long such bursts]],
with the full original floor maintained. It refutes a bound independent
of the source on all pre-descent bursts, not a per-original eventual
bound. It does not give infinitely many long bursts on one integer.

At negative levels, output even steps can introduce ternary denominators.
[[theory/g2_divergence/L9398_signed_carry_repayment/_index|L9398 gives the exact divisibility condition for repaying them]].
For a segment starting with integral $r$ and level $-K$, its literal
words $U,V$ give

$$
R_l=\frac{3^a r-C_U+3^{k_l}E_V}{2^l},\quad
k_l=-K+a-b.
$$

At a negative final level $-K_l$, integrality is equivalent to
$3^{K_l}\mid E_V$. If the output word contains a zero, the length
cost is $l\ge K_l+1$. The same fixed words and carries cannot serve
arbitrarily many levels. Variable word lengths and exact deposits
remain a possible construction; a fixed finite-word census does not
supply it.

For the unchanged pair $n=2^{29}-5,m=n-1$, the actual words
$111010000110/000100111111$ repay a level-seven denominator and
reach $R=1$ at clock 41. Every source value through 41 is at least
the original, whose bit length is 29. This is a positive first test
of genuine arithmetic replenishment. It is not cofinal recurrence:
this particular original first descends at clock 50 and converges.

The construction tests include the
[return of divisibility and terminal height](common_windows.md), and
[direct run audits with a negative-level amplitude trap](paid_returns.md)
on the actual paid pair. They allow variable words, carry and unbounded
level. Original history alone does not enforce the proposed ceiling:
[[theory/g2_divergence/L9408_paid_capture_amplitude_bound/_index|the paid capture bound is false on literal original pairs]],
and
[[theory/g2_divergence/L9409_unbounded_paid_capture_leakage/_index|an ordinary family defeats every universal ceiling and every subpolynomial function of the original]].
The useful original-dependent or cofinal amplitude supplier remains open.
Denominator clearing inside an
odd run is proved, but the actual run may be too short and its
cleared carry may be too large. The paid $(24571,24570)$ control
clears $11/3$ to five above the original floor. Thus automatic
unit-amplitude repayment is false; bounded amplitude at selected
returns remains open.

## A complementary fixed phase

[[theory/g2_divergence/L9399_fixed_payment_phase_replenishment/_index|The payment $m=n-2$ aligns the initial signed shadow and has a genuine finite renewal]].
Its phase state $(h-5,h-7)$ reads $110/101$ while $8\mid h$,
returning to $h'=9h/8$. The exact exits have carries zero, minus
one, or one. An initial supply of binary divisibility is finite.

The guarded bridge $1001110/1101100$ applies at
$h\equiv66\pmod{128}$ and returns
$h'=(81h+414)/128$. For the single original $n=2^{37}-5$, with
the same $m=n-2$ throughout, clock 43 restores nine binary
divisibility bits after twelve phase repetitions and that bridge.
Its next three returns spend them, and it descends at clock 54.
The separate pair with $n=2^{29}-5,m=n-2$ merges at clock 42
before original descent.

These results do not permit changing payment from $n-1$ to $n-2$
mid-path. They are separate fixed pairs. The finite phase palette,
even with arbitrary waits, remains subject to
[[theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_index|L4539's finite nonvertical-cover obstruction on word-complete tapes]].
A successful word-complete continuation must leave that palette.

That rigidity theorem assumes the full binary source language. It does
not apply merely because a restricted block language offers two blocks.
For the adjacent coefficient recurrence, repeated $110$ gives
$(k,R)=(3-L,5)$ after $L\ge3$ blocks, while repeated $101$ gives
$(3-L,7)$. These follow by applying the three branch updates and
inducting; they lie on the normalized lines $B=5A-1$ and $B=7A-1$.
Thus bounded coefficient levels already fail on these E3 controls.
For $110$, the positive finite lifts $n_L=2^{3L}-5,m_L=n_L-1$ have

$$
x_{3L}=3^{2L}-5,\qquad y_{3L}=3^{3L-3}-1.
$$

Every source prefix stays above its own original. The original varies
with $L$, and $R=5$ is not a negative capture. These finite controls
neither establish nor exclude an ordinary infinite source in E3, GE_bin
or E11. Their ordinary stopping or paid transport suppliers remain open.

## Variable vertical returns and exact failures

At a return to net level zero, $A=1$ and $B=y-x$ is integral.
For equal-ones words $U,V$ of length $l$, with $a$ ones each,

$$
B'=\frac{3^aB+C_V-C_U}{2^l},\qquad
C_{we}=3^eC_w+e2^{|w|}.
$$

The two literal parity cylinders are the guard. On a primitive
positive-level excursion, the source's $i$th one occurs no later
than the output's $i$th one. In
$C_w=\sum_i2^{p_i}3^{a-i}$ this gives $C_V\ge C_U$.
On a negative excursion the inequality reverses. This signed
structure does not prove enough returns exist.

The one paid parameter of
[[theory/g2_divergence/L9390_expanding_pole_grammar/_index|L9390's nineteen-return witness]]
has genuine vertical returns after its grammar guard fails:

| Comparison clocks | Words $U/V$ | Returned $B$ |
|---|---|---|
| 372 to 376 | $0111/1110$ | $(27B-19)/16$ |
| 376 to 403 | $111001101101010100100101000/000110010101110000010111101$ | $(1594323B+634354061)/134217728$ |

Original descent is comparison clock 405. The first return expands
the magnitude of negative $B$ and refutes universal contraction.
The smaller paid parameter $s=605702$ has returns $10/01$ at
22 to 24 and 26 to 28, then $001/100$ at 31 to 34, with maps
$(3B+1)/4$ and $(3B-3)/8$. The second return includes insertion
forward depth five, beyond the old grammar bound four.

Other exact failures distinguish the remaining supplier:

| Proposed input | Counterexample and scope | What remains open |
|---|---|---|
| First adjacent zero-level return is capture or adjacent | $(111,110)$ first returns at clock 23 to $(577,593)$; original descent is 31 | A variable-intercept return rule |
| Level is nonnegative before descent | The same pair has level $-1$ at clock 30 | Negative-level repayment |
| Numerical order survives equal odd counts | $(507,504)$ gives $(724,728)$ at clock nine, both counts six and both full envelopes zero, before descent ten | A different potential or whole-minimum input |
| Shallow source checkpoint supplies unit amplitude | At $n=27,t=45$, $D_x=0$, but all $m<27$ have level at least ten and $F_m/F_n\ge729/19$; descent is 59 | A cofinal rule, a larger constant, or a different fixed shift |
| A carry-one phase pole is permanent | $(27,25)$ has $R=5$ at clock nine | Actual later recurrence |
| Bounded levels or few insertions per run imply H2 | L9386's formal word-complete construction has cofinally zero source envelope and diverging output envelope | The endpoint guard or another full-future comparison |
| A certified smaller merger also pays the pre-descent original floor | $(1023,767)$ merges at clock 41, at value two, but the source first descends at 18 | Merger coverage with its original-floor condition retained |

The full ordinary witness checks retain the following quantities,
computed using complete eventual cycles, not truncated futures:

| Paid pair | Endpoint allowance | Largest remaining inserted run | Maximum $D_y-D_x$ |
|---|---:|---:|---:|
| L9390 nineteen-return pair, shifted by three | 6 | 12 | 35 |
| Its $s=605702$ pair | 5 | 10 | 26 |
| L9393 code-$111$ pair | 4 | 6 | 18 |
| $(27,23)$, source shifted by three | 1 | 1 | 3 |
| $n=2^{37}-5,m=n-2$ | 3 | 6 | 15 |

These convergent examples test the consumer and full cost. Their
finite allowances are not evidence that an unknown divergent pair
has one eventual allowance.

## Integrality and controls

One paid positive $m$ fixes every future output branch. The equations
encode that path, but the supplier must prove its extra properties.
At common parity, $\Delta=x-y\ne0$ obeys
$\Delta'=3^e\Delta/2$; therefore agreement lasts exactly $v_2(\Delta)$
clocks. At a mismatch the next differences are
$(3x-y+1)/2$ or $(x-3y-1)/2$. A zero numerator is a merger and
must not be discarded. The lower-output control $B=-2^L$ buys
$L$ agreements only when its positive original can pay it.
The control $B=+2^L$ has a larger output.

These difference identities also hold, with changed coefficients,
on the native $3x-1$ and $5x+1$ cycles, so they imply no universal
descent. Positive-three arithmetic enters the exact guards, signed
carry equation, positive-cycle amplitude deficit and full-depth
identity. Ordinary positive integrality enters actual payment,
the original floor, harmonic input estimates and the eventual-cycle
alternative. Formal tapes, rational cycles and changing finite lifts
do not discharge either open supplier.
