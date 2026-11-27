---
name: research/spine_potential/g1_tower_kill_l527/coherent_carry/phase_repairs
desc: Exact failures of local and cumulative virtual binary-phase payments, and the delayed-shift repair that motivates actual continuations.
tags: []
sources: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T19:37:44Z
---

# research/spine_potential/g1_tower_kill_l527/coherent_carry/phase_repairs

***

The [depth-payment sketch](depth_payment.md) seeks a nonnegative
potential with one original-height-paid cumulative upper bound for
$D(N)=\sum_{n<N}v_2(x_n+1)$. The following failures concern specified
potentials and prices. None is a general no-potential theorem.

## Literal binary-run energy

For $z\ge0$, let $V(z)$ count nonempty all-one intervals in its finite
binary expansion: a maximal one-run of length $\ell$ contributes
$\operatorname{tri}(\ell)=\ell(\ell+1)/2$.
For odd $x=2^du-1$, with odd $u$,

$$
V(Tx)-V(x)=-d+V(3u-1)-V(u-1). \tag{1}
$$

An even step leaves $V$ unchanged. If $u=(4^m-1)/3$, the bits of
$u-1$ contain $m-1$ isolated ones, whereas $3u-1$ has a single run
of length $2m-1$. The refill in (1) is $2m^2-2m+1$. Thus a constant
local price fails, on literal positive integers. A fixed finite sum
of bounded local-pattern counts is only linear in bitlength and cannot
cancel this quadratic refill.

The virtual phases $V_j(x)=V(3^j(x+1)-1)$ have exact odd transport
$V_j(Tx)=V_{j+1}(x)-d(x)$.
[[theory/g1_tower/coherent_carry/L12615_linear_phase_obstruction/_index|L12615 excludes constant local depth payment for an absolutely summable signed linear combination of all phases with quadratic height correction]].
Its resonant sources are $x=2(2^b-1)/3^k-1$, with
$2\cdot3^{k-1}\mid b$. This obstruction leaves nonlinear and
source-paid cumulative estimates open.

## Nonlinear virtual phases and their full price

Set

$$
\Phi(x)=\max_{j\ge0}\{V_j(x)-16j^2\}.
$$

For $H=\operatorname{bitlength}(x+1)$, all phases $j\ge H$ have
negative objective by the bitlength bound, so the maximum is exactly
computable over $j<H$. Also $0\le\Phi(x)\le H(H+1)$.
Choose the earliest maximizing phase $j(x)$.
On an odd step put $q=j(Tx)+1$ and
$\sigma=V_q(x)-16q^2-\Phi(x)\le0$. Then

$$
\Phi(Tx)-\Phi(x)=-d(x)+16(2q-1)+\sigma. \tag{2}
$$

For even $x$, put $r=j(Tx)$,
$\sigma=V_r(x)-16r^2-\Phi(x)\le0$ and
$\eta=V_r(Tx)-V_r(x)$. Then the exact change is $\eta+\sigma$.
The addition in

$$
3^r(Tx+1)-1=\frac{3^r(x+1)-1+3^r-1}{2}
$$

means that even steps need not preserve a virtual phase. Neither
$\eta$ nor the switch loss may be omitted. For example $283\mapsto425$
has phases 0 and 1, both potential values 7, depth 2 and
$\sigma=-46$. The phase index need not decrease along an orbit.

For each fixed $k$ and sufficiently large eligible $b$, the resonant
sources above have global phases $k,k-1$ at $x,Tx$, so the odd-step
excess over $-d$ is $16(2k-1)$. To check globality, earlier phases have
only $O_k(b)$ energy. For phase $k+t$, put
$h=\operatorname{bitlength}(3^t)$. If $3^t<2^b$, splitting the high
and low blocks bounds its unpenalized energy by
$\operatorname{tri}(b-h)+h(h+1)$, with $t+1\le h\le2t+1$.
The extra quadratic penalty makes it smaller than phase $k$.
If $3^t\ge2^b$, use $b<2t$ and the bitlength bound instead.
The same estimates apply to the transported phase at $Tx$.
The retained exact tests use $k=1,\ldots,6$ and $b=16\cdot3^{k-1}$.
The nonlinear maximum converts the quadratic refill into a moving
phase price, but does not bound that price uniformly in $k$.

The cumulative triangular-budget claim is
[[theory/g1_tower/coherent_carry/L12611_virtual_phase_budget/_index|L12611, refuted by the complete source-103561 prefix]].
Its terminal energy matters: at $N=51$ the signed left side is 156
against budget 153, although this orbit's maximum depth-only excess
is 115. The depth-only rate-one variant also fails: source 27 has
$B=5$, $N=44$, $x_N=3077$ and $D(N)-N=34>15$.

Free local rate-two payment fails after source stabilization with
one, two and three complete pd blocks. The first three rows below use
original source 837799, $B=20$.

| Potential | Blocks | Clocks | Change in potential | Depth sum | Excess over twice elapsed time |
|---|---:|---|---:|---:|---:|
| Phi | 1 | 42 to 52 | 18 | 36 | 34 |
| Phi | 2 | 29 to 52 | 50 | 45 | 49 |
| Phi | 3 | 20 to 52 | 29 | 81 | 46 |
| Psi | 1 | 45 to 53, source 103561 | 35 | 3 | 22 |
| Psi | 2 | 29 to 52, source 837799 | 26 | 45 | 25 |
| Psi | 3 | 20 to 52, source 837799 | 6 | 81 | 23 |

The potential $\Psi$ in the last rows is defined next. The complete
words for the Phi rows are 1111111100, 11100000011001111111100,
and 11111111011100000011001111111100. Their respective odd counts
and carries are $(8,6305)$, $(13,69568651)$ and $(21,45671355827)$.
The first Psi row has word 10100100 and $(S,A)=(3,53)$; its other
two words coincide with the matching Phi rows. All cells retain
$2^Kx_{\rm end}=3^Sx_{\rm start}+A$ and full-future pd flags.

## Charging the ordinary shifts first

Define the delayed energy

$$
U(z)=\max_{h\ge0}\left\{\sum_{i<h}d(\lfloor z/2^i\rfloor)-2h\right\}.
$$

These are binary shifts of a fixed integer, not Collatz steps.
Only $h\le\operatorname{bitlength}(z)$ need testing, and
$U(z)=\max(0,d(z)-2+U(\lfloor z/2\rfloor))$, with $0\le U\le V$.
Put $U_j(x)=U(3^j(x+1)-1)$ and
$\Psi(x)=\max_j(U_j(x)-16j^2)$. The same phase cutoff and source
bound apply. On the source-103561 counterexample,
$\Psi(M)=0$, $\Psi(x_{51})=31$, and the cumulative left side is
122; its maximum on that whole orbit is 124 at clock 17, below 153.

This correction has its own exact boundary. Let $r$ be the first
maximizer at $Tx$, $q=r+1$, and
$\sigma=U_q(x)-16q^2-\Psi(x)\le0$. For odd $x$,

$$
\Psi(Tx)-\Psi(x)=2-d(x)+16(2q-1)+\sigma-\zeta,
$$

where $\zeta=U_q(x)-(d(x)-2+U_r(Tx))\in\{0,1\}$.
For even $x$, let $Z=3^r(x+1)-1$ and $c=(3^r-1)/2$.
With the same-phase loss $\sigma=U_r(x)-16r^2-\Psi(x)$,

$$
\Psi(Tx)-\Psi(x)=\alpha+\eta+\sigma,
\quad \alpha=U(Z/2)-U(Z)\le2,
\quad \eta=U(Z/2+c)-U(Z/2).
$$

The ordinary shift price is bounded; the addition price is not.

## An unbounded even refill with exact full repayment

For $b\ge60$, $b\equiv6\pmod{18}$, set

$$
Q=(2^b-1)/9,\quad M=(8Q-5)/3=(2^{b+3}-53)/27,
\quad x=4Q-2=T(M),\quad y=2Q-1=T(x).
$$

$M$ is a positive odd integer of bitlength $b-1$. The maximizing
phases at $M,x,y$ are $3,2,2$, and

$$
\Psi(M)=\operatorname{tri}(b-4)-152,\quad
\Psi(x)=\operatorname{tri}(b-4)-71,\quad
\Psi(y)=\operatorname{tri}(b-3)-67. \tag{3}
$$

Thus the first price is 81, the even price is $b+1$, and the
two-step rate-two excess is $b+79$. A bounded phase index does not
pay the even refill.

For completeness, the winning virtual integers are
$2^{b+3}-27$, $2^{b+2}-14$, $2^{b+1}-3$. Their low block lengths
are $5,4,2$, shift costs $8,7,3$, and leading one-run lengths
$b-2,b-2,b-1$. This gives (3). Earlier phases are binary truncations
of $1/3^r$ for $r\le3$, with a subtraction of at most 9. Periodic
one- and zero-runs have length at most 4; that subtraction changes
at most nine low bits. Hence one-runs have length at most 13 and
$V\le7(b+3)$, below (3) for $b\ge60$.

At a later phase $k+t$, $t\ge1$, write the virtual integer as
$3^t2^L-C$, with $C=(c-1)3^t+1$ and
$(k,L,c)=(3,b+3,27),(2,b+2,14),(2,b+1,3)$ respectively.
Put $h_0=\lceil\log_2c\rceil$ and $c_0=8,7,3$ respectively.
When $C<2^L$, the split at $h=\lceil\log_2C\rceil$ has
$h_0+t\le h\le h_0+2t$. Dropping negative shift prices bounds
the energy by
$\operatorname{tri}((L-h-2)_+)+\operatorname{tri}(h)+\operatorname{tri}(2t)$.
After subtracting the phase penalty and proposed winning value, its
upper difference is

$$
-\frac{23}{2}t^2+(-L+3h_0+7/2-32k)t
+\operatorname{tri}(h_0)+c_0<0.
$$

At triangular arguments -1 or -2 the polynomial remains an upper
bound for the positive-part version. If $C\ge2^L$, use
$L\le h_0+2t$ and the bitlength bound instead; the upper difference
is at most
$-8t^2+(4h_0+2-32k)t+\operatorname{tri}(h_0)+c_0<0$.
This establishes globality for the whole family, separately from
the finite checks at six values of $b$.

The refill does **not** give a cumulative counterexample. The first
six letters are 101001, their depth sum is 3, and

$$
T^6M=2^{b-3},\qquad64T^6M=27M+53.
$$

Thereafter the source halves to 1 and follows the $1,2$ cycle. All
odd depths on this entire orbit are 1. At every power of two,
$\Psi=0$: phase zero has $U=0$; at phase $j\ge1$, the virtual
integer has at most $4j$ occupied bit positions in separated blocks,
or an overlapping block of length at most $4j$, so
$U\le V\le\operatorname{tri}(4j)<16j^2$.
The full six-step excess is therefore $-\Psi(M)-9$.

The virtual reserve is refunded by the actual continuation. This is
why [the replacement potential](depth_payment.md) uses actual complete
words: its $W$ is identically zero on this family and its even price
is exact. The cumulative delayed-energy variant remains unproved;
the local defects above do not refute it.
