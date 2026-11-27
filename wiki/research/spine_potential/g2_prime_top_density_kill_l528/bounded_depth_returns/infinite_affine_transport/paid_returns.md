---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_returns
title: "Direct depth audits and paid amplitude returns"
desc: "Separate cofinal consumers and an integer trap survive exact original-paid capture failures, including an unbounded family; ordinary amplitude and full-depth supply remain open."
tags: []
sources: []
created: 2026-10-28T19:08:25Z
updated: 2026-10-28T20:56:13Z
---

# Direct depth audits and paid amplitude returns

***

The [whole paid-carry sketch](paid_carry.md) keeps one positive original
$n$ and one fixed $m=n-1$. Its two obligations can be supplied at different
cofinal sets of clocks: bounded $Q=F_y/F_x$ on one set implies whole-orbit
divergence by
[[theory/g2_divergence/L9387_short_insertion_amplitude_transport/_index|the ordinary amplitude consumer]],
while bounded $D_y$ on another set implies H2 by
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|the full-envelope characterization]].
The integer $m$ must be the same. An intersection of the sets is unnecessary.
No smaller divergent H1 output is excluded by minimality in L528.

## A direct consumer with its whole original price

[[theory/g2_divergence/L9407_direct_finite_depth_audit/_index|The direct finite audit]]
checks the actual scores through $h$ and the terminal cube bound:

$$
\max_{0\le j\le h}\{3v_2(y_{t+j}+1)-2j\}\le V,\qquad
(y_{t+h}+1)^3\le2^{V+2h}.
$$

It proves $D_y(t)\le V$ without a source envelope or shared parities.
The endpoint can be odd: its actual integer value already determines
$v_2(y+1)$. The proof uses $\log_2(32/27)>0$ to bound the unseen tail.
Stopping at the first terminal cube bound gives a finite decision for
this one envelope. It does not prove repeated success.

One fixed paid witness is

$$
n=75124462347309904618683559,\qquad m=n-1.
$$

At clock $87$, beyond the original 86 bits,

$$
x=185220710882852167387197235075,\quad
y=299868364085582,\quad k=31,\quad v_2(x-y)=0.
$$

Here

$$
Q=\frac{185220710882853208626877036101}
        {185220710882852167387197235076}<2.
$$

For $V=18$, the first terminal offset is $h=50$; the largest checked
run score is $7$ and $y_{137}=676991927111$ satisfies
$676991927112^3\le2^{118}$. The complete envelopes at 87 are
$D_x=6,D_y=7$. Every source state through 137 is at least the original;
the first descent is 140. This is a full-price certificate with no
initial parity agreement. At clock 84, the $V=9$ audit instead ends
at 141, after source descent, so that earlier clock is not a
full-price certificate.

A success is not a regeneration rule for a prescribed amplitude bound.
For $(n,m)=(703,702)$ at clock 53, $x=35228,y=2$,
$Q=19683/11743<2$, and $D_x=5,D_y=1$. With $V=18$, the direct audit
has $h=0$ and score zero. Nevertheless
$Q_{54}=39366/17615>2$, and all clocks 54 through 80 have $Q>2$;
their minimum is $6561/2936$. Original descent is 81. This refutes
that finite return rule, not separate cofinal consumers or a different
per-original constant on a hypothetical divergent source.

## Capture and positive-level exits

Write $R=3^k(y+1)-x$. Then $Q=(x+R)/(x+1)$ and

$$
k'=k+e-\delta,\qquad
R'=\frac{3^eR-e+(1-\delta)3^{k+e}}2.
$$

[[theory/g2_divergence/L9406_nonpositive_level_amplitude_trap/_index|Integer parity gives a one-step trap when $k\le0,Q\le1$]].
Starting at a negative capture, $Q\le1$ persists through the first positive
exit. If no positive exit ever occurs, the fixed output inherits divergence
from a divergent source. Neither existence of a capture nor control after
the exit is supplied.

The same pair $(31743,31742)$ has

| Clock | $x$ | $y$ | $k$ | $R$ |
|---|---:|---:|---:|---:|
| 20 | 144797 | 434393 | -1 | 1 |
| 27 | 91631 | 91630 | 0 | 0 |
| 28 | 137447 | 45815 | 1 | 1 |

The source first descends at 46. Thus capture does not prevent positive
exit, and an adjacent return need not lower the original source.
At clock 32 the ratio is $231945/231944>1$, and at 44 it is $1458/1457$.

The literal length-27 words are

$$
U=111111111101101100001001101,\qquad
V=011111111100111110011011000.
$$

Both have 18 ones. For every $z\ge0$, the original
$n_z=31743+2^{27}z$ and its once-paid output $m_z=n_z-1$ follow them.
They reach $x_{27}=91631+3^{18}z$, $y_{27}=x_{27}-1$.
Every prefix source multiplier $3^{q_x(j)}/2^j$ is at least one,
and every base source value is at least 31743; these 27 explicit
inequalities preserve the original floor for every lift.
The clock-20 carry stays $R=1,k=-1$ since lifted terms cancel.
For even $z=2w$, clock 28 exits to $k=1$ at
$x=137447+3^{19}w$, $y=45815+3^{18}w$, still above
$n_z=31743+2^{28}w$. This is an infinite family of finite paid paths.
No repeated choice of $z$, or infinite repetition of its word, is allowed.

## The original-paid capture bound is false

[[theory/g2_divergence/L9408_paid_capture_amplitude_bound/_index|The proposed capture bound is refuted on its original domain]].
For $n=32927743,m=n-1$, the first negative capture is at 23,
with $(x,y,k)=(506912974,4562216774,-2)$ and $Q=1$. At 114,
$Q=4782969/1984268>2$, before the first original descent at 119.
The same payment is retained throughout. For $n=59362239,m=n-1$,
capture is at 19 and the first escape at 99, before descent 183;
the maximum in that post-capture pre-descent window is
$5083731656658/15914129>319447$ at 181.

[[theory/g2_divergence/L9409_unbounded_paid_capture_leakage/_index|An explicit infinite family refutes every universal replacement constant]].
It consists of ordinary $n=7\pmod{12}$ paying one fixed $m=n-1$ per
member. Each captures at 23 and has $Q>n^{1/3388}$ before its own first
descent. A rational inverse image of zero and an expanding negative
11-cycle give an integer exponent progression. The proof retains every
original-floor inequality and the height needed after the output reaches
its native cycle. The changing originals do not define one infinite
ordinary source, nor are their source H2 or divergence proved.

The separate fixed payments $(3062779,3062777)$ and $(27,23)$ also
exceed two after capture and before source descent. These failures do
not exclude every rule selecting a useful payment once. The
[[theory/g2_divergence/L9408_paid_capture_amplitude_bound/_refutation|exact refutation records their clocks and fractions]].

The local replacement that forgets the original history is false.
Start at $x=31,y=287,k=-2$, so $R=1,Q=1$. At local clock 29,
$x=638,y=1,k=6$ and $Q=162/71>2$. Source descent below 31 occurs
only at 56. This state has a larger output and a preassigned negative
level, so it is not a paid counterexample to L9408.

The retained first tests include the upward-return original 31743,
its lift 96502578175, and $2^j-5$ for
$j=17,23,29,37,61,101$, each with one fixed adjacent output and a
literal first original descent. The lift has ratio
$174339220050/167671727987$ at clock 126 and first descent 127.
Those finite examples satisfy the bound; they do not contradict the
original-paid counterexamples above. The local-state failure does not
need to be promoted into a stronger free-future assertion.

In particular, copying a joint word of length $L$ to
$n_z=n+2^Lz,m_z=n_z-1$ gives exactly

$$
Q_s(z)=1+\frac{R_s-1}{x_s+1+3^{q_x(s)}2^{L-s}z}
\quad(0\le s\le L).
$$

For each of the two adjacent counterexamples, take $L$ to be its first
descent. The finite prefix multipliers are at least one before $L$ and
less than one at $L$, so every nonnegative lift has that same first
descent. Checking $z=1$ and the displayed dependence on $z$ shows that
every $z\ge1$ has $Q\le2$ between capture and descent; multiples of
three preserve the original residue modulo three. Thus source-word
lifting gives no free output continuation or amplitude failure; its
original-floor inequalities must also be checked explicitly.

## What a replacement amplitude estimate must supply

The exact level-independent increment is

$$
\frac{Q_{t+1}}{Q_t}
=\frac{((y_t+2)/(y_t+1))^{[y_t\text{ even}]}}
       {((x_t+2)/(x_t+1))^{[x_t\text{ even}]}}.
$$

Changing coefficient level does not by itself change this mass balance.
For a divergent ordinary source,
[[theory/g2_divergence/L9404_subexponential_amplitude_criterion/_index|the amplitude criterion identifies output divergence with $\liminf_t\log Q_t/t\le0$]].
This equivalence is not an impossibility theorem for amplitude-based
proofs. A source-specific construction could still prove the criterion.

The failed ceilings remove one proposed sufficient estimate. A larger
original-dependent bound, a cofinal estimate, or an estimate using the
whole divergent-H2 hypothesis remains open. Capture coverage is also
unsupplied. Bounding amplitude only until output cycle entry would not
force output divergence: the retained failures already reach one while
their sources remain above the original floor. The unbounded family has
full output depth at most three thereafter, so the full-depth consumer
does not repair the missing divergence supplier.

## Ternary repayment does not yet amortize to descent

[[theory/g2_divergence/L9398_signed_carry_repayment/_index|The exact deposit equation]]
starts with integral $r$ and level $-K$, uses source/output words
with $a,b$ ones and $z=l-b>0$ output zeros, and returns at integral
negative level $-K_l=-K+a-b$. Divisibility and deposit size imply

$$
3^{K-a+b}\le E_V\le3^b(2^z-1),\qquad
3^K\le3^a(2^z-1).
$$

The missing input is a bound correlating source ones with the ternary
debt and original height. H2 does not cap the total source ones in
a variable segment. For $n=2^{29}-5,m=n-1$, the paid length-12 segment
from clock 29 to 41 has $K=a=6$, $b=7$, $z=5$,
$E_V=50301=23\cdot3^7$, and returns to $k=-7,R=1$.
Its source contracts from 3486784391 to 620572711 but stays above
the original 536870907; descent is 50. Repayment is real, but that
contraction is not the original descent required by the sketch.

## Scope of the surviving attempt

All proofs and exact failures here have author standing. The local
trap also holds for positive five; only the direct full-depth audit
uses the positive-three inequality $27<32$. The signed and quinary
native cycles remain controls. No formal 2-adic completion, changing
lift, or convergent sample supplies an ordinary infinite path.

The missing link is a useful original-dependent amplitude estimate on
one actual hypothetical divergent H2 source. No candidate invariant
establishing it is supplied here. Capture coverage, cofinally successful
depth audits, and
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|GE_bin ordinary exclusion]]
remain explicit open obligations. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|shared replay]]
retains the integers, words, complete-envelope checks and failed return
rules without depending on exploratory scans.
