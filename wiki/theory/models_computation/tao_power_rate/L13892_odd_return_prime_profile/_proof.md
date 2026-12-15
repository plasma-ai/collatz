---
name: theory/models_computation/tao_power_rate/L13892_odd_return_prime_profile/_proof
desc: |
  Count local parity patterns up to a stopping time.
  Remove small primes and repeated powers at each
  interior date. Compare the remaining primes at pairs
  of dates and sum the weights of runs of gaps two.
tags: []
sources: []
created: 2026-12-15T13:31:47Z
updated: 2026-12-15T13:31:47Z
---

# theory/models_computation/tao_power_rate/L13892_odd_return_prime_profile/_proof

[[theory/models_computation/tao_power_rate/L13892_odd_return_prime_profile/_index|..]]

***

Use the notation of the [[theory/models_computation/tao_power_rate/L13892_odd_return_prime_profile/_index|statement]].
The arithmetic input is the progression estimate in L13891.
Only the final section needs its first arrival estimate.
For every $i\ge1$, $D_i$ is odd, and $D_0=-1$.

## A stopped count of short parity patterns

Let $T$ be the positive shortcut map.
For $e_j=T^j x\bmod2$ and $t_j=\sum_{s<j} e_s$ put
$$
 \theta=\log 3,\qquad \gamma=1-\theta/2,\qquad
 U_j=2^j/3^{t_j},\quad V_j=X/U_j,\quad F_j=T^j x-x/U_j .
$$
Through all $0\le j\le b/\gamma-b^{.8}$, except for $o(X)$
starts, simultaneously
$$
 0\le F_j\le b^{64},\qquad
 t_j=j/2+O(b^{2/3}\sqrt{\log b}),\qquad U_j\ge b^{-12}.        \tag{3}
$$
On each length $L=\lfloor b^{2/3}\rfloor$ block starting in this
range the frequency of any fixed binary pattern, counted within the
block, differs from its fair frequency by
$O_{\rm pattern}(\sqrt{\log b/L})$. This includes overlapping tests.
Each assertion for finitely many fixed patterns is simultaneous.

### Counting the possible continuations

Let $\sigma$ be the first date with $U_j<b^{-12}$ or
$V_j<2^{2L}$ or $F_j>b^{64}$. Only dates through $6b$ are needed.
For a deterministic $j<\sigma$ and given $t_j$, $V_j\le T^j x\le3V_j$.
If in addition $F_j\le W$ with $16\le W\le b^{64}$, then each fixed
integer $y=T^j x$ has at most $1+WU_j$ possible starts, by the
interval $U_j(y-W)\le x\le U_j y$.

If an event of the next $l\le L$ parity bits holds for a fraction
$p$ of all words of length $l$, the number of such starts at these
fixed $j,t_j$ with $F_j\le W$ is
$$
                     O\big(X(b^{12}+W)p\big).                 \tag{4}
$$
Each word selects one residue modulo $2^l$, since adding $2^h$
preserves the first $h$ bits and flips the next by the odd multiplier
$3^{t_h}$. Each residue accounts for $O(V_j/2^l)$ possible $y$.
This count does not condition the word law on earlier success.
It counts an arbitrary subset by bounding the whole interval.

### Controlling the affine intercept

One has $F_0=0$ and $F_{j+1}=(3^{e_j}F_j+e_j)/2$. Above 16 the
multiplier is at most $M(e_j)$ with $M(0)=1/2$,
$M(1)=(3+1/16)/2$. For fair bits the mean square root multiplier
is $\rho=(1+7/4)/(2\sqrt2)<1$.

If $F_\sigma>b^{64}$ and $1\le\sigma\le 6b$, consider the preceding
$L$ positions or all preceding positions if fewer. If any has
$F_j\le16$ use the last such $j$. Then $F_{j+1}\le25$ and all
following multipliers through the crossing satisfy the bound above.
Thus the product of the last $\sigma-j-1$ values of $M$ must exceed
$b^{64}/25$. Under the fair word law on the $\sigma-j$ positions
starting at $j$, the fraction satisfying this necessary condition is
at most $5b^{-32}\rho^{\sigma-j-1}$ by the square root moment.
Use (4) with $W=16$. Summing over $j,t_j$ and the possible durations
costs $O(X b^{2+12-32})$.

Otherwise the last $L$ positions exist, since $F_0=0$. Their product
of multipliers must exceed one. The fair fraction is at most $\rho^L$.
Use (4) with $W=b^{64}$ at $j=\sigma-L$. The total cost is
$O(X b^{66}\rho^L)$. These bounds include simultaneous crossings.

### Controlling the two scales

At every $j<\sigma$ through $6b$ apply (4) with $W=b^{64}$
to the length $L$ block starting there. For the single bit count
and any fixed pattern the exceptional fraction of words is
$O(b^{-80})$ on choosing the error constant large enough. For a
pattern of length $h$, separate starting positions modulo $h$
and use a binomial tail within each independent group. The
$O(b^2)$ choices of $j,t_j$ and (4) cost $o(X)$ altogether.
Consequently through $\min(\sigma,\lfloor6b\rfloor)$ the discrepancy
in (3) holds by using consecutive full blocks and one remainder
of length less than $L$.

In particular $\log U_j=\gamma j+O(b^{2/3}\sqrt{\log b})$.
The $V_j$ boundary cannot be crossed through $b/\gamma-b^{.8}$.
The $U_j$ boundary cannot be crossed between $b$ and this same
end date. Through $b$ the bits are exactly fair after the initial
one, by the full odd sample. Thus
$\mathbb E U_j^{-1/2}\le 2\rho^j$ for $1\le j\le b$.
Summing the bound for $U_j<b^{-12}$ costs $O(X b^{-6})$.
This excludes any first crossing through the asserted range and
proves (3). No coupling or convergence hypothesis was used.

## The interior of the path

Write $T$ for the shortcut, $t_j$ for odd departures before shortcut
date $j$ and $\theta=\log3$. Following the stopped count above,
put $U=2^j/3^{t_j}$, $V=X/U$, $y=T^j x$ and $F=y-x/U$.
Consider integer dates
$$
 b/(\log b)^{1/4}\le j\le 2B-b^{.8}.                            \tag{5}
$$
Outside $o(X)$ starts, $F\in[0,b^{64}]$, $V\le y\le3V$ and
$t=t_j=j/2+O(b^{2/3}\sqrt{\log b})$. In particular
$\log U\gg b/(\log b)^{1/4}$, $\log V\gg b^{.8}$ and
$\log U=(1-\theta/2+o(1))j$. The count below uses the larger
lower bound on $U$ only. For fixed $j,t,y$ the starts are confined
to one real interval of length $U b^{64}$. All the subsequent
states are fixed by $y$. If $y$ is odd then $j=G_t$, and
$$
     D_t=2^j(y-1)-3^t x=2^j(F-1).
$$
For any positive $d$ prime to three the condition $d\mid D_t$
selects at most $1+U b^{64}/d$ starts in the interval. We need
no uniformity of the actual starts inside it.

## Large primes at a single date

Set $\ell=\log b$, $P_0=2^{b/\ell^2}$ and $H=2^{b/\sqrt\ell}$.
For all odd observations in (5) simultaneously, apart from $o(X)$
starts, we show that
$$
 \log|D_t|=j+O(\log H),\qquad
 \sum_{p>P_0,\ v_p(D_t)=1}\log p=j+O(\log H),                  \tag{6}
$$
and no prime above $P_0$ occurs twice in one factor.

We count exceptions for fixed $j,t$ and divide by $X$. The
following errors decay faster than any fixed negative power of
$b$, so summing over $O(b^2)$ choices is permitted.

* The upper bound on $|D_t|$ is $2^j(1+b^{64})$. Values below
  $2^j/H$ give at most $1+2U/H$ starts for each $y$ by spacing.
  If $3^{v_3(y-1)}>H$, then $y-1$ is a positive multiple of the
  least power of three exceeding $H$. There are at most $3V/H$
  such $y$. Otherwise $a=v_3(y-1)<t$ and $v_3(D_t)=a$.
  The total relative cost is $O(1/U+(1+b^{64})/H)$.
* If the part of $|D_t|$ from primes up to $P_0$ other than three
  exceeds $H$, multiply those factors with repetitions to get a
  divisor $H<d\le HP_0$. With $\sigma=1/\log P_0$ the sum of
  reciprocals of possible divisors is at most
  $$
   H^{-\sigma}\prod_{p\le P_0}(1-p^{-1+\sigma})^{-1}
                    \le 2^{-\ell^{3/2}} b^{O(1)} .
  $$
  Indeed $p^\sigma\le2$, and for large $b$ the factors
  $p^{-1+\sigma}$ stay bounded away from one. Use
  $\sum_{p\le P_0}1/p\le2\ln\zeta(1+\sigma)\le2\ln(1+1/\sigma)$.
  Applying the interval count above for each $d$ gives a relative
  cost $O(HP_0/U)+2^{-\ell^{3/2}} b^{O(1)}$.
* For $P_0<p\le U^{3/4}$ use the interval count with $d=p^2$.
  The relative cost is $O(U^{-1/4}+b^{64}/P_0)$. For larger
  $p$ fix the sign of $D_t$. For each remaining $y$,
  $Z=|D_t|/3^a$ lies in one unit class modulo $q=3^{t-a}$.
  With $\lambda=\theta/(2-\theta)$,
  $
    q=U^{\lambda+o(1)},\qquad
    Z\le2^j(1+b^{64})=U^{1+\lambda+o(1)}.
  $
  Indeed $t/j=1/2+o(1)$, $\log H=o(\log U)$ and $a\log3\le\log H$.
  The errors have deterministic uniform bounds by (3) and (5).
  Also $3<\lambda<4$ since $2^3<3^2$ and $3^5<2^8$.
  Use [[theory/models_computation/tao_power_rate/L13891_simple_primes_at_a_common_odd_date/_proof|L13891, proof section 3, (10)]]
  at scale $U$, with square divisor $p^2$ and cofactor $Z/p^2$.
  There are $O(U^{1-\eta})$ pairs for a fixed $\eta>0$.
  Given $j,t,y$ and the sign, $Z$ determines $x$. Thus the
  relative cost is $O(U^{-\eta})$ after summing over $y$.

All costs remain negligible after summing over the $O(b^2)$
pairs $j,t$. This proves (6).

## Repetition at later dates

For $t<k\le K_b$, put $h=G_k-G_t$ and
$$
 P=2^h(x_k-1)-3^{k-t}(y-1).
$$
It depends only on $y,t,k$ and satisfies
$D_k-3^{k-t}D_t=2^{G_t}P$. A gap two scales the correction by
three. Conversely $P=0$ implies all intervening gaps are two.
For example, expand
$$
 P=\sum_{a=t}^{k-1} 3^{k-1-a}2^{G_a-G_t}(4-2^{g_a}).
$$
The first nonzero summand has valuation $G_a-G_t+\min(2,g_a)$
at two. All later ones have strictly higher valuation.

Any shared odd prime divides $P$. Nonzero $P$ has
$O(b+k)$ bits since $2^h x_k\le4^{k-t}y$. For one $j,t,y$ the
number of candidate primes from all nonzero $P$ together is
$O(K_b^2)$. The relative cost of any such prime above $P_0$
dividing $D_t$ is
$$
 O\left(K_b^2(1/U+b^{64}/P_0)\right).
$$
This is negligible even after summing in $j,t$ since
$K_b^2\le P_0^{1/2}$. Thus large primes in an interior factor
recur through (2) only along consecutive gaps two.

## The geometric coefficients

First multiply only odd observations with shortcut dates in (5).
These dates all have $t<\lfloor B\rfloor$ for large $b$.
Partition them into maximal stretches linked by gaps two.
Within one stretch the sets of primes above $P_0$ are identical,
and disjoint from all other stretches. At its final shortcut date
$j$ this stretch contributes $j+O(\log H)$ bits of primes above
$P_0$, each with valuation equal to the stretch length.
All smaller primes together cost $O(b\log H)=o(b^2)$ even with
multiplicity.

Except for a stretch cut at the right edge, the final observation
is an odd bit not followed by $01$. Its fair frequency is $3/8$.
For a stretch of exactly $r$ observations the frequency of this
final bit is
$$
             \frac12\,\frac34\,4^{1-r}\,\frac34.
$$
Indeed the preceding $r-1$ gaps must be two. The two bits just
before the first site cannot be $10$ and the two just after the
last cannot be $01$. These conditions involve disjoint bits.
A stretch cut by an end of (5) changes at most two counts.

For any of these fixed local patterns with frequency $p$ the sum
of the shortcut dates of its occurrences in (5) is
$2pB^2+o(b^2)$. Apply the block estimate above, replacing each weight
by its block's starting time with total error $O(bL)$ and dropping
the $O_r(1)$ crossing patterns per block. The omitted end ranges
themselves have total weight $o(b^2)$. This proves the last two
lines of (1) on the interior. For the first line count every odd
observation with frequency $1/2$ and use (6).

There are $o(b)$ omitted factors through $\lfloor B\rfloor$
by (3) at the two ends. Each has $O(b)$ bits by $2^{G_i}x_i\le4^i x$. Multiplying by omitted factors can
affect any of the three log sums by at most the sum of those
bit lengths. For (2) discard the first and last stretches as
well. Each costs only $O(b)$ bits of distinct primes. The
remaining large primes cannot be affected by later factors
through $K_b$ by the nonrepetition argument. The early factors
can still affect at most $o(b^2)$ bits.

## First arrival

Apply [[theory/models_computation/tao_power_rate/L13891_simple_primes_at_a_common_odd_date/_index|L13891's common date assertion]]
with $b+1$ in place of $b$. Its exceptional set among odd
starts up to $2X$ has size $o(X)$. Each remaining start
reaching one does so by odd date
$\lceil (b+1)/(2-\theta)+(b+1)^{2/3}\rceil=B+o(b)$.
First arrival cannot precede the last shortcut date of (5),
since the state there exceeds two and $\{1,2\}$ is forward
invariant. By (3) that date has odd count $B+o(b)$.
Thus changing from $\lfloor B\rfloor$ to first arrival
affects only $o(b)$ factors of $O(b)$ bits each.
Every subsequent factor is $3^i x$ in absolute value, so
the log radical over the whole trajectory gains at most
$\log(3x)$ bits.
