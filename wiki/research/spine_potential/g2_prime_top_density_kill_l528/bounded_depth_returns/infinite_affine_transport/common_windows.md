---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/common_windows
title: "Renewed common windows with the full original price"
desc: "Finite common windows certify full output depth; their exact precision price and fixed-prefix law leave cofinal supply open."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T19:08:25Z
---

# Renewed common windows with the full original price

***

Keep one positive ordinary pair $x_t=T^t(n)$, $y_t=T^t(m)$,
$m<n$, and write $k=q_x-q_y$, $R=3^k(y+1)-x$.
For $x_t\ne y_t$, set $L=v_2(|x_t-y_t|)$.
[[theory/g2_divergence/L9401_finite_agreement_depth_certificate/_index|The finite-window consumer]]
proves $D_y(t)\le V$ whenever $D_x(t)\le V$ and some $0\le s<L$
satisfies

$$
y_{t+s}\text{ even},\qquad
(y_{t+s}+1)^3\le2^{V+2s}.                         \tag{F}
$$

Cofinal clocks satisfying these depth conditions transfer H2. A bound
$F_y/F_x\le C$ on another cofinal set transfers divergence of the same
fixed output. The sets need not intersect. The endpoint in (F) is an
even output value, not an even offset; offset eleven in the following
witness is intentional. The common-window and eventual insertion
consumers are not proved equivalent to or weaker than each other.
The [direct run audit](paid_returns.md) removes the common-window
requirement and has its own full-price witness.

## A paid finite renewal

For $n=37531,m=37530$, clock 17 gives

$$
(x,y,k,R)=(456536,1880,5,547),\quad
\frac{F_y}{F_x}=\frac{152361}{152179}<2,\quad
x-y=4096\cdot111.
$$

The original has 16 bits, but there are twelve new common parities
starting at clock 17. At offset eleven the state is $(162512,674)$,
both even, and $675^3=307546875<2^{31}=2^{9+22}$.
The source stays above its original through this endpoint and first
descends at clock 31. Complete eventual-cycle envelopes give
$D_x(17)=D_y(17)=0$, so (F) in particular certifies the bound nine.
No output changes at the return.

The smaller pair $(559,558)$ gives, at clock eleven,
$(x,y,k,R)=(1795,67,3,41)$ and $L=6$.
At offset four it is $(1010,38)$ and $39^3<2^{17}$.
The original has ten bits and first descends at clock sixteen.
These exact successes are finite. They do not establish recurrence.

## Exact failed suppliers

At $R=1$ and $k\ne0$, $x+1=3^k(y+1)$ and

$$
L=d_y+\begin{cases}
1,&k\text{ odd},\\
2+v_2(|k|),&k\text{ even}.
\end{cases}                                      \tag{1}
$$

For positive odd $k$, $v_2(3^k-1)=1$; for $k=2h$,
$v_2(9^h-1)=3+v_2(h)$ by factorization. Negative $k$ has the same
valuation because its denominator is odd. The case $k=0$ is merger.

A unit carry need not pay (F) with $V=D_x(t)$.
At $n=2^{29}-5,m=n-1,t=41$, the state is
$(620572711,1357192521143)$, $k=-7$, $L=4$, $D_x=D_y=9$.
Its sole common even endpoint has offset three and output
$4580524758860$, which fails (F). The separate payment $m=n-2$
at clock thirty has $k=2,L=5,D_x=D_y=6$ and also fails at both
common even endpoints. This does not refute a larger per-original $V$.

Nor is the successful $C=2,V=9$ region forward invariant.
The pair $(703,702)$ pays a certificate at clock 48:
$(x,y,k)=(125252,20,8)$, $L=4$, $F_y/F_x=5103/4639$;
at offset one, $11^3<2^{11}$. Clock 53 gives another certificate
with offset zero and ratio $19683/11743$. At clock 54 the ratio is
$39366/17615>2$, and every clock through 80 stays above two.
The source first descends at clock 81. This refutes that fixed-budget
return rule, without refuting a larger constant or unbounded excursions.

## The GE_bin precision debt

On a hypothetical infinite GE_bin source, after the first macro
$v_3(x_t+1)\le3$ and $d_x(t)\le3$. Each isolated even step resets
the ternary valuation to zero; subsequent odd steps increase it by
one. At a unit carry, $k\le3$, $d_y=d_x$ and (1) gives
$L=O(\log(t+2))$, since $|k|\le t+|k_0|$.
But $y_t+1=(x_t+1)/3^k\ge(x_t+1)/27$ grows exponentially.
Even $y_{t+s}+1\ge(y_t+1)/2^s$ makes (F) imply
$y_t+1\le2^{(V+5s)/3}$, only polynomial for $s<L$.
Thus this consumer cannot cover GE_bin cofinally at unit carries.
This is not GE_bin exclusion or an obstruction to every use of unit carries.

More generally the within-macro discrepancy $q(j)-5j/7$ lies in
$[-1/7,6/7]$. Any common substring of length $s$ therefore gives

$$
y_{t+s}+1\ge\frac13\,2^{\beta s}(y_t+1),\qquad
\beta=\frac57\log_2 3-1>0.
$$

Condition (F) requires

$$
y_t+1\le3\,2^{V/3}|x_t-y_t|^\theta,\qquad
\theta=\frac53-\frac57\log_2 3\in(0,1).           \tag{2}
$$

A divergent output must consequently have $x_t>y_t$ eventually
along these certificates and $y_t+1=O(x_t^\theta)$ there.
The source amplitude is bounded, whereas $F_y\ge m+1$, so
$3^k(y+1)=(F_y/F_x)(x+1)$ forces $k\to+\infty$ at those clocks.

The literal digit prefix $001011010011$ has least positive source

$$
n=75124462347309904618683559,\qquad m=n-1.
$$

At clock 84 it gives

$$
x=164640631895868593233064208955,\quad
y=799648970894884,\quad k=30.
$$

Its amplitude is
$164640631895868901106049970365/
164640631895868593233064208956$.
The stronger exact inequality $(y+1)^2\le24^2|x-y|$ verifies
(2) for $V=9$, since $\theta>1/2$ follows from $3^{30}<2^{49}$.
Yet $x-y$ is odd: relative growth has not paid the dyadic debt.

On this unchanged pair, all pre-descent amplitudes are at most two,
the maximum level is 32 and first source descent is clock 140.
After clock 84, among shallow source clocks before descent, the
longest common window has length seven, at clock 123. No (F)
certificate with $V=9$ occurs before descent.

## Buying precision on a fixed prefix

[[theory/g2_divergence/L9402_fixed_prefix_certificate_price/_index|The fixed-prefix price bound]]
shows that only finitely many lifts of a fixed pair prefix can pay
(F) at fixed $V$ while preserving their own new original floor.
It does not constrain a variable-prefix infinite construction.

At clock 123 of the preceding pair,
$v_2(x-y)=7$ and $v_2(3^{q_x}-3^{q_y})=3$.
Solving for $n_z=n+2^{123}z$, $m_z=n_z-1$, buys:

| Requested agreement | $z$ | New original bits | Output bits at entry |
|---|---:|---:|---:|
| 8 or 12 | 16 | 128 | 84 |
| 20 | 98832 | 140 | 96 |
| 40 | 128626819600 | 160 | 117 |
| 80 | 9228762718194016289296 | 196 | 153 |

Each keeps the entire literal prefix, amplitude below two at entry
and the source floor through entry. Each loses its new original
floor six steps into the purchased window, before paying (F).
These are separate paid designs, not changes along one orbit.

## Exact nonmerged precision and fixed-prefix law

If a length-$s$ common segment contains $a$ source ones, shifted branch
inequalities give $y_{t+s}+1\ge3^a(y_t+1)/2^s$. Its terminal bound
therefore requires

$$
(y_t+1)^3 3^{3a}\le2^{V+5s}.
$$

Since $s<L$ and the difference is a nonzero integer,
$|x_t-y_t|\ge2^{s+1}>2(y_t^3/2^V)^{1/5}$.
This is a necessary price for this consumer. It is neither a probability
bound nor an obstruction to a direct audit without common agreement.

For one fixed length-$t$ pair prefix and the changing lifts
$n_z=n+2^tz,m_z=m+2^tz$, the exact difference is

$$
\Delta_t(z)=\Delta_t+(3^{q_x}-3^{q_y})z.
$$

For $k=q_x-q_y\ne0$, the slope valuation is $h=1$ when $k$ is odd
and $h=2+v_2(|k|)$ when $k$ is even. If $L=v_2(\Delta_t)<h$,
every lift still has valuation $L$. If $L\ge h$, obtaining valuation
at least $h+j$ requires exactly one residue class of $z$ modulo $2^j$.
This follows by dividing by $2^h$, leaving an odd slope. For odd $k$,
$3^k-1$ has valuation one; successive even doublings give the other
formula. Negative $k$ gives the same valuation after factoring out
the smaller ternary power. At $k=0$ the difference is unchanged by lifts.

For $(n,m)=(27,26)$ at clock seven, $(x,y)=(161,2)$, $k=4$,
and the lifted difference is $159+720z$, always odd although the slope
valuation is four. The source floor holds through that clock.
The same slope law holds for $3x-1$; for $5x+1$ its valuation is
$2+v_2(|k|)$. These are exact changing-lift statements, not fresh-bit
probabilities along one unchanged integer orbit.

## Remaining construction and controls

For this consumer the open link regenerates both $v_2(|x-y|)$ and a
low terminal height $(y_{t+s}+1)^3/2^{2s}$ at bounded full source
envelope, allowing variable prefixes and unbounded levels. Amplitude
may be supplied at different clocks on the same paid pair. Relative
growth alone and a fixed-ray precision purchase do not supply this
depth rule. The [direct audit and capture repair](paid_returns.md)
retain alternatives outside that precision requirement.

The control $n=3\cdot2^L+3,m=2\cdot2^L+3$ buys exactly $L$
common steps but first descends at clock four. The native signed
cycle multiplies the positive-three amplitude by $8/9$ per period,
and the quinary one-step height control fails as in L9401.
[The retained evidence](evidence/_index.md) replays these controls,
complete cycles and every named paid witness. All standing is author
standing; neither L528 nor GE_bin has been proved or refuted.
