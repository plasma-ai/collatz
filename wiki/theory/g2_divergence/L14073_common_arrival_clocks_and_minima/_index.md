---
name: theory/g2_divergence/L14073_common_arrival_clocks_and_minima
desc: |
  Find many starts with the same arrival time and odd count
  but different prescribed minima. Bound the number whose
  minimum stays large. For larger moduli the proof allows
  an exceptional set of durations.
tags: []
sources: []
id: L14073
statement: |
  Use positive shortcut T and binary logs. Put theta=log 3,
  g=1-theta/2, sigma=theta/(2g^(3/2)), a=.90679804.
  For fixed positive x let y_k=T^k x and J_k count odd steps.
  Take f>=epsilon k, N=theta J_k+f and U=y_k+3^J_k s
  for s uniform in 1..2^f, optionally restricted to odd U.
  As k tends to infinity the probability of hitting y_k
  tends to the density of x's component. Given a hit let
  l,j be the first time and odd count. With e=1 on escape,
  e=0 on eventual cycles, (l-ek-N/g,j-eJ_k-N/(2g))/sqrt(N)
  tends in law to (sigma G,sigma G/theta), G standard normal.
  On escape prescribe finitely many fixed odd unit tail minima z.
  For all but o(sqrt(N)) times l within C sqrt(N) of k+N/g
  a single j works simultaneously for all z. Each z is the
  all-time minimum for at least c_C 2^f/(z sqrt(N)) odd units
  with these clocks. Every such time works if theta J_k<=delta N
  for sufficiently small absolute delta>0.
  For Y>=V>=1 the number of positive u admitting some distinct
  segment through b with minimum at least V and normalized
  endpoint 2^b T^b u/3^J_b(u)=Y is O_eta(Y^(1+eta)V^(a^2-1)).
  For infinite escapes allow limiting values in [Y,Y+Y^a].
  With u itself minimal the count is O_eta(Y^(a^2+eta)).
  Separately at fixed endpoint, duration b and odd count j,
  put Q=1+b-j. At most O_(C,eta)(D Q^(a+eta)) starts u
  stay at least u/D through b for 1<=D<=Q^C, repeats allowed.
  All slacks eta and constants C are fixed and positive.
  Use L13794 and L14043 including the rational Subspace Theorem
  and the integer bounds of L13886.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13794, L13814, L13897, L14003, L14043]
created: 2026-12-17T19:32:00Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14073_common_arrival_clocks_and_minima

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14073_common_arrival_clocks_and_minima/_proof|_proof]]: Transfer the clock law through a fixed low set. Count strict
arrivals at prescribed times and bound sources in short intervals.

***

**A common time and odd count can accommodate several different minima.**

## Arrivals

Let $T(2v)=v$, $T(2v+1)=3v+2$ and let $J_t(u)$ count odd
departures before $t$ from $u$. Use binary logs. Put
$$
 \theta=\log 3,\quad g=1-\theta/2,\quad
 \sigma=\theta/(2g^{3/2}),\quad F_t(u)=2^t T^t u/3^{J_t(u)}.
$$
Fix a positive integer $x$, write $y_k=T^k x$, $J_k=J_k(x)$ and
let $d$ be the natural density of starts having a common forward
state with $x$, allowing different times. Write $e=1$ on escape
and $e=0$ for eventual periodicity. Fix $\epsilon>0$.
For integers $k\to\infty$, $f\ge\epsilon k$, set
$$
 q=3^{J_k},\qquad N=\log q+f,\qquad X=2^N,\qquad U=y_k+qs.
$$
Sample $s$ uniformly in $1,\ldots,2^f$, optionally restricted to
odd $U$. Let $\ell$ be the first date at $y_k$, infinite on a miss.
Then $\Pr(\ell<\infty)\to d>0$. Given a hit put $j=J_\ell(U)$.
With $G$ standard normal, conditionally on a hit,
$$
 \left(\frac{\ell-ek-N/g}{\sqrt N},
       \frac{j-eJ_k-N/(2g)}{\sqrt N}\right)
 \ \Longrightarrow\ (\sigma G,\sigma G/\theta).
$$
In fact $\ell-\theta j=N-\log y_k+O_P(1)$ with a tight error.

## One pair of counts for several minima

Suppose $x$ escapes. Fix a finite list of sites $z=y_t$ prime to
six with $y_r\ge z$ for every $r\ge t$. Fix $C>0$. Among integers
$|\ell-k-N/g|\le C\sqrt N$, all but $o(\sqrt N)$ have the following
property. Use **one** odd count for all listed minima,
$$
 j=\left\lceil
 \frac{\ell-k+\theta J_k-N+\log F_\infty(x)}{\theta}
 \right\rceil,\qquad F_\infty(x)=\lim_t F_t(x).
$$
For each $z$ at least $c_C 2^f/(z\sqrt N)$ distinct $U$ prime to six
have these first arrival counts and all-time minimum exactly $z$,
with $c_C>0$. The threshold can depend on $x,\epsilon,C$ and
the list. If $\log q\le\delta N$ for a sufficiently small fixed
absolute $\delta>0$, every duration in this range works eventually.

## Sources above a floor

Put $a=0.90679804$. For real $1\le V\le Y$ count the positive
integers $u$ having some $b\ge0$ with $F_b(u)=Y$ and pairwise
distinct states at least $V$ from date zero through $b$. Include
infinite witnesses with this limiting value. For any $\eta>0$
the count is
$$
                     O_\eta(Y^{1+\eta}V^{a^2-1}).
$$
It is $O_\eta(Y^{a^2+\eta})$ if each $u$ is itself the minimum
through its witness. The bound with general $V$ also holds for
infinite witnesses with $Y\le F_\infty(u)\le Y+Y^a$.

Separately fix the endpoint, duration $b$ and odd count $j$.
Put $Q=1+b-j$. For $1\le D\le Q^C$, fixed $C>0$, at most
$O_{C,\eta}(D Q^{a+\eta})$ sources stay at least $u/D$ through
arrival. This last assertion allows repeats.

## Comparison and scope

[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
gives local clock estimates with harmonic weights on a multiplicative
interval. Here the inputs have equal weights on a single progression,
and the list of prescribed minima shares a single pair of counts.
The proof uses the arrival rows of L14003 and L13814 and the
comparison of L13794 for the exceptional set. L13897 gives the
smaller modulus conclusion. L13778 supplies the head law and
component density. L14043 controls occupation and multiplier
moments in the source bounds.

The common arrival counts imply one corrected value because
the future after arrival is fixed. The upper bound with exponent
$a^2$ requires a minimum at the source. A path reaching a small
fixed minimum can start far above it. Moving the start to the
minimum changes the counts.

## How to verify

Check that the progressions still have a linear margin on both
sides of the comparison date. For the common count, compare the
actual remaining odd count at each listed site and sum the losses
over disjoint events before discarding exceptional durations.
For the upper bounds use the interval width
in the multiplier moment. The estimates use the finite-place
rational Subspace Theorem through L13794 and L14043 and the
integer estimates of L13886 through L14043.

## Roadmap

The bounds on large minima still allow exceptional starts.
