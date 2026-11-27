---
name: theory/g0_cycles/L2005_constant_height_normalized_return_ring/_proof
desc: "Positive swap coordinates, joint-conductor divisibility, and the exact inverse of the cyclic return ring."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2005_constant_height_normalized_return_ring/_proof

***

Use the conventions on the claim card. All cyclic subscripts refer to the
indicated word or run list. The original source is initially rational.
Set

$$
z=\frac{l+B\sigma}{B+1},\quad
w=\frac{l-B\sigma}{B-1},\quad
u=\frac{z+w}{2}=\frac{B(l-\sigma)}C,\quad
v=\frac{z-w}{2}=\frac{B^2\sigma-l}C.
$$

Direct substitution in the two source equations gives

$$
2^{\alpha_i}(u_{i+1},v_{i+1})=
\begin{cases}(3u_i,3v_i+1)&\text{normally},\\
(3v_i+1,3u_i)&\text{at a reversal}.
\end{cases}                                                    \tag{1}
$$

The half loop has an odd number of swaps. If $J(u,v)=(v,u)$, its fixed
point solves $(2^aI-3^tJ)(u,v)^T=N$, where $N$ is a nonzero vector of
nonnegative integers. The inverse matrix is $(2^aI+3^tJ)/(DM)$,
with strictly positive entries. Thus $u,v>0$, their reduced denominators
divide $DM$ and are prime to six, and

$$\sigma<l<B^2\sigma.                                           \tag{2}$$

The two odd integers $B-1,B+1$ are coprime. Reduction modulo them gives

$$G=\gcd(C,2^a+B3^t)=\gcd(C,2^{a+H}+3^t).                       \tag{3}$$

In particular $G\mid DM$ and $3\nmid G$.

Suppose first that the original source is integral. Modulo $C$, paired
exponents differ by $0$ or $2H$, so their powers of two agree. The
unoriented difference $d_i=x_i-x_{i+t}$ therefore satisfies the homogeneous
recurrence $d_{i+1}=3\,2^{-e_i}d_i$. After a half loop $d$ changes sign,
and its exponent total is $a+H$ or $a-H$. Equation (3) now gives
$F\mid d_i$, hence $F\mid l_i-\sigma_i$ at every phase.

At a run start the paired source values follow the same normal letters.
At its last step their valuations are $\alpha+H$ and $\alpha-H$.
Subtracting those two odd-output equations shows that the difference just
before that step has valuation exactly $\alpha-H$. Transport backwards
through the normal prefix gives

$$\nu_2(l_k-\sigma_k)=A_k-H=E_k.                                \tag{4}$$

The same calculation holds for the rational source, using the valuation
of a rational with odd denominator. Consequently $c_k$ is a positive
2-adic unit. At a reversal output (1) gives
$u_k=(3v+1)/2^\alpha$; since $v$ has denominator prime to three,
$u_k$ is a 3-adic unit. Since $u_k=2^{A_k}c_k/G$, so is $c_k$.
For an integral source, (3)--(4) prove $c_k\in\mathbb Z_{>0}$.

For a run of length $q_k$, total $A_k$, and numerator $R_k$, equation (1)
becomes

$$
2^{A_k}(u_{k+1},v_{k+1})=(3^{q_k}v_k+R_k,3^{q_k}u_k).
$$

Insert $u_k=2^{A_k}c_k/G$ and
$v_k=3^{q_{k-1}}c_{k-1}/G$. This proves the return ring and the inverse
formulas on the card.

Conversely suppose one $c_k$ is integral. The ring propagates integrality
from index $k-1$ to $k+1$: the only possible new denominator is a power of
two, and the 2-adic-unit property excludes it. Since $r$ is odd, all indices
are reached. Put

$$P_k=2^{A_k}c_k,\qquad Q_k=3^{q_{k-1}}c_{k-1}.$$

Both are integers. Reduce the block equations modulo $G$ and traverse
the half loop. Odd swap parity gives $2^aP_k=3^tQ_k\pmod G$.
Equation (3) says $2^a=-B3^t\pmod G$, so $Q_k=-BP_k\pmod G$.
The two inverse numerators are $P_k/B+Q_k$ and $BP_k+Q_k$.
Both vanish modulo $G$, because $B^2=1\pmod G$ and $B$ is a unit there.
They are odd: $A_k\ge H+1$, all $c_k$ are odd, and $G$ is odd.
Positivity follows from (2).

Interior phases are also integral. Forward transport from an integral run
start leaves only powers of two as possible denominators; backward
transport from its integral endpoint leaves only powers of three.
Their intersection is integral. Backward transport also gives oddness.
All these values belong to the same literal source, not separately chosen
local lifts.

For completeness the equivalence proves equality of denominators, not
only simultaneous integrality. Replace forcing $1$ by any positive odd
integer $d$ prime to three; all coordinates multiply by $d$, and the ring
has forcing $dGR_k$. The proof of the two integrality implications is
unchanged. The least denominator-clearing forcing for either the original
source or the return ring is prime to six. Applying the implications at
these two least forcings proves equality. The ring also shows that its
denominators agree at all indices: at an odd denominator prime the added
integer term cannot cancel a negative valuation, while the coefficients
are units. The original source has the same property under its literal
recurrence.

## Controls and limitation

At $H=2$, $\alpha=(1,1,3)$ with its last letter reversed, $G=5,F=3$ and
$c_0=19/59$. Multiplication by forcing 59 gives the positive integer cycle
$(133,229,373,589,913,1399)$ and $(l,\sigma)=(589,133)$ at the run start.
The normalization therefore does not falsely exclude general positive
forcing. A forcing-one exclusion would have to use $c_0\notin\mathbb Z$,
not merely its positivity.

The local pair $(213,35)\mapsto(5,53)$ at $H=3$ is a valid one-step lift,
but its differences are not divisible by 9, the 3-part of $C=63$.
For a closed integral source, $F$ includes the whole 3-part of $C$.
The local pair therefore fails a global hypothesis used above.

Negative forcing or negative sources do not supply the positive matrix
inverse used in (2). Replacing the multiplier by 5 changes both conductors
and the 3-adic-unit statements. The separate map controls are recorded in
the consuming research account.
