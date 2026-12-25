---
name: theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_proof
desc: |
  Choose the blocks to change from base three to base two by
  their excess of ones. Use the resulting bound both to exclude
  early arrivals and to optimize the deadline for survival.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
created: 2026-12-24T06:23:03Z
updated: 2026-12-24T06:58:40Z
---

# theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_proof

***

For [[theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_index|L14538]]
use the notation of the statement. We use the block estimates
and binary matching argument of
`paper/parts/p03_long_parity_words/stopping_times_rates.tex`.
These are the inputs to
[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index|L14501]].
We give the changes of base and the construction of contacts in
detail. The paper states the three results under `thm_rate_contact`,
`prop_rate_upper` and `cor_rate_infinite`, respectively.
All logarithms are binary. Only nonempty sets require a log count.

## A bounded number of free intervals

Take small $\epsilon>0$ and large $L_0$. If $M<\epsilon m$, use
probability at most one and $\ell<M$. Otherwise concatenate the
free letters. We have $M\le m+\ell<2m$ since $\ell\le2M/5$. By `lem_rate_partition` choose $L$ between $L_0$
and a bound depending only on $L_0,\epsilon$. The partition at
$\lfloor iM/L\rfloor$ gives lengths $d_i$ differing by at most
one. The sum of the largest deviations of the running counts from
the chord in each block is at most $\epsilon M$. Sum over the
polynomially many choices of $L$, counts $k_i$ and rounded up
deviations with sum at most $\epsilon M+L$. For each list the
constraints factor over blocks.

Temporarily fix the last two blocks and any block split across
two free intervals in the original word. At most $s+1$ blocks
are fixed and their original weights sum to at most one. Form
two groups by index parity, retaining the old indices. The
index formula of `lem_rate_blocks` gives the coefficient
$-2^{s_i}3^{-K-J_{t_i}}$ for a retained block from position $s_i$
through $t_i-1$ in the original word. Here $J_j$ counts ones
before position $j$. Prescribed and temporarily fixed bits give
a fixed translate. The order of each coefficient is at least
$\max(2^{d_i},3^{k_i})$ since $n-s_i\ge d_i+2\lfloor M/L\rfloor$.

For clarity, `prop_rate_group` bounds the log of the counting
two-norm after projection to consecutive cells of width $2^m$.
For group $j$ it gives

$$
 -\tfrac12\min(\ell,W_j)+\sum_{i\in j}E_i+
 O((\epsilon+L_0^{-1/2})m)+O_{\epsilon,L_0}(1),
 \qquad W_j=\sum_{i\in j}\alpha_i h_i.
$$

Here a block of nonnegative weights on its numerator is dominated
modulo $\Omega_i$ by the digit law in `lem_rate_block_laws`, and
supported below $2^{E_i}\Omega_i$. The replacement exponent is
$\alpha_i$ and the logarithmic width for separation is $h_i$.
Ignore choices giving zero mass. For each sublist use the total
width condition $\sum_i\log H_i\le\ell-\epsilon m$, in addition to
the individual bounds $\log H_i\le h_i-\epsilon d_i$. Here $H_i$
is the number of consecutive integers in a test interval. We
check separation for all such intervals.

Start with modulus $3^{k_i}$ and bias $\lambda$ when
$\theta k_i>d_i$, otherwise modulus $2^{d_i}$ and the bias
among $\alpha,1/3$ giving the larger weight to words with
$k_i$ ones. The exponents are $2d_*$ in base three and at least
$4/5$ in base two. By `lem_rate_blocks` the support costs
initially sum to $O(\epsilon m+L\log(m+1))$.
In base two use $h_i=\min(d_i,\theta(k_{i-1}+k_i))$ with $k_0=0$.
In base three use $h_i=\theta k_i$. In `lem_rate_separation`
the increment in the ternary denominator includes the current
and preceding block. The binary exponent gap to the next
coefficient in the group or the end is at least
$d_i+d_{i+1}\ge\theta d_i$. This holds on every sublist,
with the required margin available upon subtracting $\epsilon d_i$
from $h_i$, since $d_i$ is at least a fixed multiple of $m$.

The log gain $A_i$ under the reference bias is nonnegative and
at least $d_i\log(4/3)-k_i$. Indeed below frequency $1/2$,
bias $1/3$ gives this gain over fair bits, which themselves
dominate the original bias there. For frequency above $\lambda$
increasing the bias to $\lambda$ increases the weight.
Take $d_*\le b\le 2/5$ as in (2). For a retained binary block
with retained predecessor we have

$$
 A_{i-1}+A_i+\alpha_i h_i\ge b(d_{i-1}+d_i)-1.
$$

For full width this follows from $4/5\ge2b$ and
$|d_i-d_{i-1}|\le1$. Otherwise use $\log(4/3)>2/5\ge b$
and $4\theta/5>1$, since $2^8>3^5$ and $3^4>2^5$.

In each group take all its retained ternary blocks including any
with a fixed predecessor. If their total length $R$ is positive,
put

$$
 z_i=\theta k_i/d_i-1,\quad
 \bar z=R^{-1}\sum d_i z_i,\quad a=d_*(1+\bar z).
$$

They contribute $2aR$ to $W_j$. If $a\ge b$ make no change.
Otherwise switch the fraction $f=(b-a)/(d_{\rm bin}-a)$ of the
length to binary, choosing smallest $z_i$ first. The choice is
possible since $d_{\rm bin}=a_2(\lambda)/2>3/7>2/5$ by
`lem_rate_block_laws`. Use the binary law at the same bias
$\lambda$ with $h_i=d_i$. Indeed $\theta k_i>d_i$ and the order
and separation conditions still hold. Increase each switched
$E_i$ by $d_i z_i$ to preserve the support bound.

For the calculation allow a fraction of one block. The selected
mean is at most $\bar z$, so we lose at most $2afR$ and gain
$2d_{\rm bin} fR$. The resulting contribution is at least $2bR$.
The extra support cost is at most $f\bar zR$. Put
$U=d_{\rm bin}-d_*$, $V=d_{\rm bin}-b$, $Z=d_{\rm bin}-a$.
The arithmetic and geometric mean inequality gives

$$
 f\bar z=\frac{(b-a)(a-d_*)}{d_*(d_{\rm bin}-a)}
     =\frac{U+V-Z-UV/Z}{d_*}\le\Phi_*(b).
$$

Keep the partial block in base three. This loses at most
$O(M/L)$ in the contribution and cannot increase the cost.
In both groups together the increase in the sum of support costs
is at most $M\Phi_*(b)$.

Put $A=\sum A_i$ over retained blocks. For each group the adjacent
pairs ending in that group are disjoint. They miss only $O_s(M/L)$
letters after we omit pairs meeting a fixed block. The pairs
ending at originally ternary blocks have total length at most
$2R+L$, since adjacent lengths differ by at most one. Thus
$A+W_j\ge bM-O_s(M/L+L)$ for either group. Cauchy--Schwarz on
the two cell laws, allowing a carry of zero or one, and restoring
original weights give the log bound

$$
 -A-\tfrac12\sum_{j=1}^2\min(\ell,W_j)+M\Phi_*(b)
    +O_s((\epsilon+L_0^{-1/2})m)+o_{\epsilon,L_0,s}(m).
$$

The polynomial count of lists is absorbed in the last term.
Use $A\ge0$, $\ell\le bM$, then take $m$ to infinity, $\epsilon$
to zero and $L_0$ to infinity. This proves (2).

## The two deadlines

Write $\mathcal C$ for the set in (1). Sharing persists, so
$B=J_H$ for finite $H$, where $J_j$ counts odd visits through
time $j-1$. Indeed after at most finitely many halvings from
the contact value the first shared odd visit occurs.
At a finite descent $D$, $H\le D$ and $\theta J_D<D$.
Thus $\mathcal C$ requires $D>N$, giving the upper bound by
L14501(a). Write

$$
 h=1-\eta,\qquad \chi=\lambda\log\frac{\lambda}{1-\lambda},
 \qquad \sigma_i(x)=\theta J_i(x)-i.
$$

Here $\chi-\eta=-\log(2(1-\lambda))>0$. For $n$ bits
prescribed outside at most two free intervals, let $M$ be
the free length ($M\ge1$), $k$ the free count and $\ell=n-m$. In an interval
of $2^m$ starts the log count is at most

$$
 hM-\ell-\chi(\theta k-M)+O(\rho^2m)+o_\rho(m)                 \tag{1}
$$

if $\ell/M\le d_*+O(\rho)$ for sufficiently small $\rho>0$.
For $\ell>0$ take $K=0$, $b=\max(d_*,\ell/M)$ in (2). We have
$M\Phi_*(b)=O(\rho^2m)$. Divide by the single word weight
at bias $\lambda$. For $\ell\le0$ use the $2^{-\ell}$ lifts
per word and total probability one. This also applies to intervals
read modulo $2^n$, counting repetitions.

### Many endpoints

Fix sufficiently small $\rho>0$. Take

$$
 m=\lfloor L\rfloor-1,\quad q=\lfloor\rho m\rfloor,\quad
 n=\lceil N\rceil+2q,\quad r=16q,\quad W=2^{m-2q}.
$$

There are at least $2^{E-o_\rho(m)}$ starts in $[2^m,2^{m+1})$
with $E=m-q-\eta(n-q)$, the first $q$ letters one, and uniformly

$$
 \begin{aligned}
 \sigma_i(x)&=(\theta-1)q+o_\rho(m) &&(q\le i\le n),\\
 J_{n+j}(x)-J_n(x)&=j/2+o_\rho(m) &&(0\le j\le r).
 \end{aligned}
$$

Give the next $n-q$ letters bias $\lambda$, the last $r$
letters bias $1/2$. The weight after fixing the run is
$2^{-h(n-q)-r+o_\rho(m)}$ per qualifying word. For $N\le m/2$
use $n+r\le m$ and the parity bijection. Prefix errors at most
$m^{2/3}$ have total probability tending to one by a union of
binomial tail bounds.

For $N>m/2$ divide the starts into intervals of length $2^b$,
$b=\min(m,\lfloor N\rfloor)$. As in the proof of
`prop_rate_barrier` apply `lem_rate_match` with base free length
$b-q$, first addition length $s=\lfloor(n-b)/2\rfloor$ and
last addition length $n+r-b-s$. All are comparable to $m$
at fixed $\rho$. The groups in `stopping_times_rates_groups`
give main weights $a_2(\lambda)(b-q)/2$ and
$a_2(\lambda)(b-q+s)/2$. After subtracting $s$ and $n+r-b$
respectively and dividing by $b$, the margins are at least

$$
 3/7-w/2-O(\rho),\qquad 3(1+w/2)/7-w-O(\rho)-O(1/m),
 \qquad w=(n-b)/b\le47/95+O(\rho)+O(1/m),
$$

since $a_2(\lambda)>6/7$. Both are positive for small $\rho$.
Write the two contributions as $2^b U$ and $2^{b+s}U'$.
At fixed preceding counts, read the low $s$ bits of $U$ and the
low $n+r-b-s$ bits of $U'$. Given the lower bits, each of these
bits is the corresponding parity letter or its complement. Each
value has probability at least $1/4$ even in the fair suffix. Original
weights are the sampling weights. At any fixed linear tolerance,
exceptions in each part of the last addition have exponentially
small probability by binomial tails. Choose the losses and then
the numbers of blocks and first addition tolerance as in
`stopping_times_rates_groups`, so the enlarged prefix errors
are within the desired tolerance. Letting the tolerance and
losses tend to zero after the length limit gives mass at least
$2^{-(n+r-b)-o_\rho(m)}$ in cell zero. Dividing by the word
weight and summing over $2^{m-b}$ intervals proves the count.

Call these starts references. Each satisfies $T^ix>x$ for
$1\le i\le n$. Each endpoint $Y=T^nx$ falls below $W$ within
$r$ more steps. Indeed all states are at least $2^{m-r}$ up
to this date, so the log correction to the slope is $o(1)$.
Now use $16(1-\theta/2)>1+\theta$.

### Excluding short visits

If any smaller start than $x$ visits $Y$ within $n-\theta q-1$
steps, restart at its last value $w<x$ before arrival. Its
remaining duration $t$ satisfies the same bound. Write

$$
 R_i(u)=2^i3^{-J_i(u)}T^iu-u,\quad
 a=J_n(x)-J_t(w),\quad d=n-t .
$$

We have $w\ge(2x-1)/3$ and $R_i=O(m)$ up to arrival on each
path by the product formula, since all states are at least
$x/2$. Thus

$$
 \Gamma=3^a2^{-d}=(w+R_t(w))/(x+R_n(x))
          \in[1/2,1+O(m2^{-m})].
$$

Hence $d\le\theta a+1$, $a\ge q$. For the first $i$ with
$J_i(x)=a$ we have $q\le i\le n$ and

$$
 \Delta=d-i=\sigma_i(x)-\log\Gamma=(\theta-1)q+o_\rho(m)>0,\qquad
 P=T^i x-2^\Delta w=O(m2^\Delta),
$$

because $2^{-\Delta}P=\Gamma(R_i(x)-R_n(x))+R_t(w)$.
Translate $x$ by $-2^i3^{-a}P$ modulo $2^n$. The first $i$ bits
are unchanged. At date $i$ the residue is $2^\Delta w$ modulo
$2^{n-i}$, so the translated word has the old prefix, $\Delta$
zeros and the word from $w$. The total count is unchanged.

Prescribe the first $q$ ones and the inserted zeros.
For fixed indices and $P$ use the least nonnegative residue
of the shift as an integer translate, so distinct starts remain
distinct even if their words agree. Apply (1) to that interval
with $M=n-q-\Delta$, $k=J_n(x)-q$. Here
$M\ge(2-\theta)q+o_\rho(m)$, $\theta k-M=\Delta+o_\rho(m)$
and $(n-m)/M\le d_*+O(\rho)$ since $N\le(142/95)L$.
The choices of indices and counts cost $O(\log m)$ bits.
The choices of $P$ cost $\Delta+O(\log m)$. The log count
removed is therefore at most the largest of the bounds

$$
 E-(\chi-\eta)\Delta+O(\rho^2m)+o_\rho(m).
$$

This saves a fixed multiple of $m$ at small fixed $\rho$.

### Passing to least ancestors

Each endpoint has $O(m^2)$ references since
$x=2^{-\sigma_n(x)}Y-R_n(x)$ with $O(m)$ possible counts and
error $O(m)$. Keep the remaining endpoints except any that
are reachable from below $W$. On such a path start at the
last $w'<W$ before arrival. The duration exceeds $n-\theta q-1>N$
with no descent. At most $r+1$ endpoints arise per $w'$,
since all occur before the next return below $W$, which comes
within $r$ steps of the first candidate.
By L14501(a) at size $W$ and deadline $\lfloor(N/L)\log W\rfloor$
the log count lost is at most

$$
 (1-\eta N/L)(m-2q)+o_\rho(m)\le E-cq+o_\rho(m)
$$

for some absolute $c>0$, since $2(1-(142/95)\eta)>1+\eta$.

For each surviving endpoint take the least positive start $y$
that ever reaches it. Then $W\le y\le x$. Use the reference
arrival for $y=x$ and any arrival otherwise. Its duration exceeds
$n-\theta q-1$, and all sites up to arrival are unshared and at
least $y$. Taking $j=\lceil N\rceil+1$ before arrival gives
$H(y)>j$ and $\theta B(y)\ge\theta J_j(y)\ge j-O(m/W)>N$
by the slope formula. Thus $y\in\mathcal C$. It gives at most
$r+1$ endpoints since after falling below $W$ it cannot reach
another retained endpoint. This gives log count at least
$E-o_\rho(m)$. Let $\rho$ tend to zero after the length limit.

### The three times

Choose $\rho$ sufficiently small compared with $\delta$.
We may omit $x\le\sqrt X$ at a power saving. For
$D>N+\delta L$, take $n=\lfloor N+\rho L\rfloor$.
Then $\sigma_n(x)\ge-o(1)$ from the slope correction. Cover by at most
four intervals of length $2^m$. Use (1) with $M=n$ and sum over
counts. The log bound is $L-\eta N-\eta\rho L+O(\rho^2 L)+o_\rho(L)$.
This controls all three upper tails.

If $H=i<N-\delta L$ on $\mathcal C$, then $N=\theta v$ and
$\theta J_i=\theta B>N$. For $i\le m$ use lifts, and for $i>m$
use (2) with $M=i$ and $b=\max(d_*,(i-m)/i)=d_*+O(1/m)$,
so $i\Phi_*(b)=O(1/m)$. Dividing by the minimum
bias weight gives log count at most
$L-\eta i-\chi(N-i)+o(L)$. This saves a fixed multiple of $L$
even after summing the dates, since $\chi>\eta$.
Finally $H>0$ on this set. Outside the upper tail,
$\theta B\ge H-1-o(1)$ since the states through $H-1$ are at
least $x$ and $x>\sqrt X$. Use the lower tail for $H$ with half the tolerance.
Since $D>N$, division by the count gives (1) of the statement.

## Optimizing the deadline

In (3) set aside the at most $2^{m/2}$ starts below $2^{m/2}$.
For each remaining survivor the product formula gives
$\theta J_n\ge n-o(1)$, since the log correction through time $n$
is $O(n2^{-m/2})$. Its word has weight at least $2^{-hn-o(1)}$
at bias $\lambda$. Take $M=n$ and $\ell=n-m\le bn$ in (2).
Each word giving cell zero yields exactly one index $u$ in the
progression. This follows from the parity bijection and the
invertibility of $3^K$ modulo $2^n$. Dividing the mass bound
by the weight bound gives log count at most

$$
 m-\eta n+n\Phi_*(b)+o(m)
     =\left(1-\frac{\eta-\Phi_*(b)}{1-b}\right)m+o(m).
$$

The coefficient is at least $1-5\eta/3>1/2$, so this covers the
omitted starts and the use of $\max(1,A)$.

Write $U=d_{\rm bin}-d_*$ and $w=\sqrt U-\sqrt{d_{\rm bin}-b}$.
With $\nu$ as in the claim, completing the square gives

$$
 \nu(1-b)+\Phi_*(b)-\eta
   =(\nu+1/d_*)\left(w-\frac{d_*\nu\sqrt U}{1+d_*\nu}\right)^2.
$$

Equality to zero occurs at
$b=d_{\rm bin}-U/(1+d_*\nu)^2$. To verify the range, the
rational enclosures used for Theorem E(2) give

$$
 0.435829776<d_{\rm bin}<0.435829777,\qquad
 0.050044472<\eta<0.050044473.
$$

For positive arguments the quadratic decreases in each parameter.
At $0.07508868$ using both lower endpoints, and at $0.07508869$
using both upper endpoints, its values multiplied by
$142\cdot10^{27}$ are respectively

$$
 -343822889633332812800,\qquad 476683071684605644100 .
$$

There is a unique positive root, so these tests enclose it.
The stated choice of $b$ lies between $0.335$ and $0.337$ by
substitution. Set $K=0$, $m=\lceil\log X\rceil$ and
$x_0=\lfloor z\rfloor+1$ to cover the given interval. Each start
that never descends survives this deadline. This proves (3).
