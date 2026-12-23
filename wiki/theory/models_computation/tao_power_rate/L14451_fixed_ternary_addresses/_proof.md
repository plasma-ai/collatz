---
name: theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_proof
desc: |
  Cut a list at the largest multiplier to bound the count at
  fixed excess. Split at the first visit to minus one. The
  reduced denominator then fixes the duration, and the positions
  of the zeros bound the possible excesses.
tags: []
sources: []
created: 2026-12-23T03:39:25Z
updated: 2026-12-23T03:39:25Z
---

# theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_index|three assertions about fixed addresses]]
using the order-infinity estimate in L14046. Keep the notation
of the card. We use the ordinary real ordering on the rational
sums when estimating sizes, and modular inverses for congruences.

## 1. A uniform count at fixed excess

First use the auxiliary gap law $\pi(g)=(1/3)(2/3)^{g-1}$.
It has an exponential tail and largest mass $1/3$. By
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046, gap distributions]],
the min-entropy of $Y_l\bmod 3^l$ is $l\log_2 3+o(l)$. Thus
$$
 K_l=\sup_z\sum_{e\ge0}N_{l,e}(z)(2/3)^e
    =3^l\max_z\Pr_\pi(Y_l\equiv z\bmod 3^l)=\exp(o(l)).
$$
Set $K_0=1$. Applying this estimate to an entire list could
leave an error growing with its length at fixed excess.

**Cut at the largest multiplier.** Fix $h,v,E$ and count
the lists contributing to $N_{h,E}(v)$. Put
$E_i=H_i-i$, $w_i=3^i2^{-H_i}$, including $w_0=1$.
Take the first $j$ maximizing $w_i$ over $0\le i\le h$.
Write $l=h-j$, $e=E_j$ and $L=\log_2(3/2)$. Since
$w_h/w_j=(3/2)^l 2^{-(E-e)}\le1$, we have $lL\le E-e$.
For the prefix,
$$
  \frac{Y_j}{w_j}=\frac13\sum_{i=1}^j\frac{w_i}{w_j}
    \le\frac13\sum_{a\ge0}\min\{1,2^e(2/3)^a\}\ll 1+e .
$$
Indeed $w_i/w_j=(2/3)^{j-i}2^{e-E_i}$ and each ratio is
at most one. Split the last sum at $\lceil e/L\rceil$.

At fixed $j,e$ the duration $H_j=j+e$ is fixed. Put
$M_i=2^{H_i}Y_i$. For every possible prefix, $M_j$ is an
integer congruent to $2^{H_j}v$ modulo $3^j$, since all later
terms of $Y_h$ vanish there. Hence the values
$Y_j/w_j=M_j/3^j$ differ by integers. Each determines its
prefix. For $i\ge1$, $M_i$ is odd, and for $i\ge2$,
$$
                 M_i-3^{i-1}=2^{g_i}M_{i-1}.
$$
Taking the exponent of two recovers $g_i$ and division recovers
$M_{i-1}$. The duration gives $g_1$. There is only one empty
prefix when $j=0$. Thus there are $O(1+e)$ possible prefixes.

**Count the suffixes.** Writing $Y'_l$ for the sum on the
remaining list gives $Y_h=Y_j+w_jY'_l$. The prefix therefore
fixes the residue of $Y'_l$ modulo $3^l$, since $w_j$ is $3^j$
times a unit at three. The suffix excess is $E-e$, so there
are at most $(3/2)^{E-e}K_l$ choices. At fixed $h$ the length
$l$ fixes $j$. Summing gives
$$
 N_{h,E}(v)\ll (3/2)^E
    \left(\sum_{0\le l\le E/L}K_l\right)
    \left(\sum_{e\ge0}(1+e)(2/3)^e\right).
$$
The first factor in parentheses is $\exp(o(E))$. For any
$\epsilon>0$, bound $K_l$ by a constant depending on $\epsilon$
times $\exp(\epsilon l)$ and then let $\epsilon$ decrease to
zero. The second factor is finite. Neither bound depends on $h$.

**The reverse bound.** For $E\ge1$ take $h=\lceil E/2\rceil$.
Distributing $E$ extra units among the $h$ gaps and averaging
over the residues gives
$$
 \max_v N_{h,E}(v)\ge 3^{-h}\binom{E+h-1}{h-1}
    \ge \frac{(3/2)^E}{3(E+h)} .
$$
For the second inequality the middle expression is $(3/2)^E/3$
times the probability of $h-1$ successes in $E+h-1$ independent
trials of success probability $1/3$. This is a largest atom.
Indeed the ratio of atom $k+1$ to atom $k$ is
$(E+h-1-k)/(2(k+1))$, and $E$ equals $2h-1$ or $2h$.
The largest of $E+h$ atoms has probability at least $1/(E+h)$.
This proves (1).

For $0<\lambda<2/3$ choose $3\lambda/2<r<1$. By (1),
$N_{h,E}(v)\lambda^E\le C_r r^E$ uniformly in $h,v,E$, with
$\lambda$ fixed. The upper bound above covers bounded excess
too. Sum over $E\ge B$ and let $r$ decrease to $3\lambda/2$
after taking $B$th roots. Keeping just $E=B$ gives the matching
lower rate by (1). This proves the tail assertion and gives
a uniform bound on $D_h(v)$.

## 2. The contribution of an exact visit

Write
$$
 f_g(u)=\frac{1+3u}{2^g},\qquad A_g(u)=\frac{2^g u-1}{3}.
$$
Apply $A_g$ only where its value belongs to $\mathbb Z_3$.
The image of $\mathbb Z_3$ under
$f_{g_1}\circ\cdots\circ f_{g_h}$ is
$Y_h+w_h\mathbb Z_3=Y_h+3^h\mathbb Z_3$. Thus the lists
counted at $v$ are exactly the paths starting there and
taking $A_{g_1},\ldots,A_{g_h}$ in that order. Each has
weight $\lambda^E$ in $D_h(v)$.

At $-1$, $A_1$ fixes the address. Prepending a unit gap keeps
the weight, so $C_h=D_h(-1)$ is nondecreasing from $C_0=1$.
It tends to some $C_p\in[1,\infty)$ by section 1.

Fix $v$. At any fixed bound on excess, the lists avoiding
$-1$ at every step, including time zero, have bounded length.
Otherwise one could choose successively a first gap, a second
gap and so on, each leaving arbitrarily long extensions. At
every step there are only finitely many choices because of the
excess bound. The infinite path so obtained eventually has only
unit gaps. At the start of that tail its address $u$ belongs
to $f_1^r(\mathbb Z_3)$ for every $r$. Since
$f_1^r(z)+1=(3/2)^r(z+1)$, this gives $u=-1$, a contradiction.
The uniform tail bound now shows that the total weight of lists
avoiding $-1$ tends to zero.

**Duration of a first visit.** Let a nonempty first visit
from $v$ use $l$ gaps. The last gap is at least two since
$f_1(-1)=-1$. Also $v=Y_l-w_l$, so
$$
 2^{H_l}v=\sum_{i=1}^l3^{i-1}2^{H_l-H_i}-3^l .
$$
The last summand combined with $-3^l$ is $-2\cdot3^{l-1}$.
All earlier summands are divisible by four. Thus $v$ is a
dyadic rational with reduced denominator $2^b$, $b=H_l-1\ge1$.
In particular no ordinary integer other than $-1$ has a first
visit. The fixed duration $b+1$ allows only finitely many
lists. For any given excess $E$, the length $l=b+1-E$ is
fixed and so is $M_l=2^{b+1}v+3^l$. The recovery in section 1
leaves at most one list for this excess.

For a first visit $\alpha$ of length $l\le h$, the total
weight of all its continuations to length $h$ is
$\lambda^{E(\alpha)}C_{h-l}$. These sets of continuations
are disjoint. Their complement has weight tending to zero.
Divide by $C_h$ and take the limit in this finite sum, using
$C_{h-l}/C_h\to1$ for each $l$. This proves (2).

## 3. The maximum away from minus one

Consider any nonempty first visit. Write each gap as $g_i-1$
zeros followed by a one. Number the zeros from $1$ to $E$
and write $k_i$ for the number of ones preceding zero $i$.
The last gap is at least two, so $E\ge1$ and
$k_E=l-1=b-E$. The running multiplier, starting at one,
changes by half its old value at a one and by minus half its
old value at a zero. The positive increments sum to $Y_l$,
and the final multiplier is $w_l$. Since $v=Y_l-w_l$,
$$
 v+1=\sum_{i=1}^E2^{-i}(3/2)^{k_i},\qquad
 2^{-E}(3/2)^{b-E}\le v+1<(3/2)^{b-E}.
$$
The lower bound uses just the last zero. The upper bound uses
$k_i\le k_E$ and $\sum_{i=1}^E2^{-i}<1$.

Let $e$ be the least excess of a first visit at this address.
Compare the lower bound for $e$ with the upper bound for any
$E$ at the same address. Then $(3/2)^{E-e}<2^e$.
For $e=1$ this forces $E\le2$, and for $e=2$ it forces $E\le5$.
By uniqueness at each excess, the ratio in (2) is at most
$\lambda+\lambda^2$ in the first case. In the second case it
is at most $\lambda^2+\lambda^3+\lambda^4+\lambda^5$, strictly
smaller because $\lambda^2+\lambda^3+\lambda^4\le76/81<1$.
For $e\ge3$ it is at most $\lambda^3/(1-\lambda)$, again
strictly smaller since $2\lambda^2<1$. An address with no
first visit has ratio zero.

Excess one requires $b-1$ initial unit gaps followed by a
gap of two. This gives
$$
 v=f_1^{b-1}(f_2(-1))=-1+3^{b-1}/2^b .
$$
At $b=1$ no visit of excess two is possible. For each $b\ge2$,
replace the final $(1,2)$ by $(3)$ using
$f_1(f_2(-1))=f_3(-1)=-1/4$. Both lists give first visits
because $f_2(-1)$ and $f_3(-1)$ differ from $-1$ and $f_1$
is injective with fixed point $-1$. Thus both weights occur
and (3) follows. Finally $\lambda+\lambda^2=1$ exactly
at $\lambda=(\sqrt5-1)/2$ in the stated range. The sum is
strictly increasing in $\lambda=1-p$, giving the three cases
on either side of and at $p_0$.
