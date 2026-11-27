---
name: theory/g0_cycles/L8631_paired_first_one_division_budget/_proof
desc: "A first-left-one division budget confines native paired carry, with an extension retaining the actual entrance height."
created: 2026-10-29T10:40:00Z
updated: 2026-10-29T10:40:00Z
---

# theory/g0_cycles/L8631_paired_first_one_division_budget/_proof

***

## Native recurrence and count bounds

Write $z=M/2^d$. For actual native exponents $a,b\in\{1,2\}$,

$$
d'=d+a-b,\qquad M'=\frac{3M+2^d-1}{2^b},\qquad
z'=\frac{3z+1-2^{-d}}{2^a}.
$$

While the left takes twos, debt does not decrease. If $z<1$, then
$z'<(3z+1)/4<1$. For the general entrance, $z'<\max(1,z)$,
which preserves $z<2^d$ because $d'\ge d\ge1$. Iteration gives

$$z_j\le1+(3/4)^j\max(z_0-1,0).$$

Suppose the first left one follows $j$ twos and consider $r\ge1$
further accepted rows. Every paired fragment of length $r$ has division
sum at least $3r/2-1$. With $A_t$ and $B_t$ the actual left and right
sums, $A_t\ge2j+3r/2-1$, $B_t\le2(j+r)$, and
$B_t=e+2j+Q_t$. Consequently

$$d_t\ge e-r/2-1,\qquad d_t\ge3r/2-Q_t-1.\tag{1}$$

For $Q_t\le2$, weighting these bounds by $3/4,1/4$ gives
$d_t\ge3e/4-3/2>0$. The same conclusion applies to every earlier
post-one cut because $Q$ increases with the right division sum. Thus
using the positive-debt recurrence does not assume the desired result.

Starting the formal positive-forcing left map at one bounds the carry:
$z_t<F_{\alpha}(1)\le2(3/2)^r-1$. If $r\le4$, (1) gives
$d_t\ge4$ and $z_t<81/8<16$. If $r\ge5$, then

$$\log_2 z_t<1+2r/3\le3r/2-3\le d_t,$$

using $(3/2)^3<4$. This proves the $Q\le2$ assertion.

## The larger division allowance

Every four-letter window in the paired grammar contains at most two
ones. A suffix of length $4n+s$, $0\le s<4$, has division sum at least
$6n+(0,1,2,4)_s$. The reversed suffix beginning $11221122\ldots$
attains all these minima simultaneously. Hence the exact maximum of
the affine forcing sum is the increasing function $G$ with

$$G(4n)=\frac{143}{17}\left((81/64)^n-1\right).$$

Here each summand at suffix length $i$ is $3^{i-1}/2^{A_i}$.
The four-term sum is $143/64$, so the displayed formula follows by
summing the geometric series with ratio $81/64$. Monotonicity also
follows by prepending a legal edge to a maximizing finite word.

Set $\gamma=\log_2 3-3/2<1/8$, since $3^8<2^{13}$. For a paired
tail of $r$ rows and division sum $A$, its affine slope satisfies
$3^r/2^A\le2\,2^{\gamma r}$. Its forcing sum is at most
$G(4\lceil r/4\rceil)<(143/17)2^{(r+3)/8}$. The elementary bound
$2+(143/17)2^{3/8}<16$ yields

$$z_t<F_{\alpha}(1)<2^{4+r/8}.\tag{2}$$

For example, $2^{3/8}<4/3$ proves the last constant inequality
using rational arithmetic. Weight the two inequalities (1) by
$11/16,5/16$ to obtain

$$d_t-r/8\ge(11e-5Q_t)/16-1.$$

If $11e-5Q_t>80$, this exceeds four, and (2) gives
$M_t<4^{d_t}$. The same inequality at every earlier post-one cut also
gives positive debt there. The initial all-two cuts were already handled.

## Retaining entrance height

At an arbitrary inside-cone entrance, put $C=\max(1,z_j)$. The affine
map has positive forcing, so

$$z_t<F_{\alpha}(z_j)\le C F_{\alpha}(1)<C2^{4+r/8}.$$

The same weighted count bound therefore proves the sufficient condition
$11e-5Q_t>80+16\log_2 C$. In particular
$H=\max(0,\lceil\log_2(M_0/2^e)\rceil)$ gives the conservative
price $80+16H$ without crediting the initial twos. This is a consumer
of an actual price, not a theorem that successive restarts can pay it.

For a crossing seed with positive odd $L$ and $3L+1<2^d$, its first
negative row has new debt $e=d+a-b$ and

$$\frac{M_0}{2^e}=\frac{2^d-3L-1}{2^{d+a}}<2^{-a}\le\frac12.$$

Thus every such entrance of debt at least seven has the first allowance.
Low entrance debts are not covered by that hypothesis.

## Scope and controls

The estimates use multiplier three, the paired grammar and the positive
unit forcing in the carry recurrence. The inequalities also apply to
rational paths satisfying those local hypotheses. Ordinary full-source
integrality belongs to the separate cycle consumer, not to a hidden step
in this local estimate. Changing the multiplier or forcing changes the
recurrence; positivity excludes the negative ordinary controls.
No arbitrary mixed continuation is asserted to satisfy the budget.

The exact replay checks 10101 ordinary rows, including 9954 with $Q\le2$,
and the suffix formula against the exact grammar dynamic program through
length 210. Nine actual release states test the height-priced repair.
These finite checks supplement the inequalities above.
