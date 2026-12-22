---
name: theory/models_computation/tao_power_rate/L14101_relative_error_at_first_entrance/_proof
desc: |
  Compare the likelihood at a cut with a Gaussian ratio.
  Restart the integer walk to force a change of count.
  A minimum up to the next cut gives the entrance test.
tags: []
sources: []
created: 2026-12-18T06:32:46Z
updated: 2026-12-18T06:37:44Z
---

# theory/models_computation/tao_power_rate/L14101_relative_error_at_first_entrance/_proof

[[theory/models_computation/tao_power_rate/L14101_relative_error_at_first_entrance/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14101_relative_error_at_first_entrance/_index|statement]] and binary logs except for $\ln$.
All constants are uniform in the initial unit. Write
$\theta=\log 3$, $\gamma=1-\theta/2$ and $\sigma=1/128$.
We first work at any positive unit $z$ modulo three, even
or odd. This allows restarts at cuts.

## 1. Stopping at a complete block

Use the integer construction in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031 §1]].
Let $k_i$ count ones among the first $i$ inverse bits. Put
$$
 W_i=i-2k_i,\quad w_i=3^{k_i}2^{-i},\qquad
 e_i=\log(v_i/z)-\sigma i .
$$
A cut has $e_i<e_j$ at all later dates. Strict words
factor uniquely into blocks between successive cuts. Appending
a strict suffix preserves these cuts and noncuts. At a cut
of length $b$ with endpoint $v$ the specified block list has
walk probability $(z/v)\kappa_v/\kappa_z$, with $\kappa$
bounded above and bounded away from zero on units, zero
elsewhere. In particular the walk restarts at a unit there.

Adapt the exponential block argument of
[[theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_proof|L14095 §1]]
in its integer version. Here are the details including nonunit
ends. At every strict prefix,
$$
 \log(v_i/z)=\gamma i+\theta W_i/2+O(1),\qquad
 v_i=(z-Y_i)/w_i,\qquad Y_i=\tfrac13\sum_{1\le a\le i,\ v_a\ {\rm odd}}w_a .
                                                                    \tag{3}
$$
Indeed $z/v_i$ is $w_i$ times the product correction, bounded
above and at least one. Thus $w_i<2^{-\sigma i}$ for $i>0$
and $Y_i$ is bounded. For a first block of large length $s$
and $m=\lfloor\sigma s\rfloor$, $e_{s-m}\ge e_s$ by the last
minimum rule. Hence the last $m$ bits contain at least
$((1-\sigma)m-O(1))/\theta$ ones, more than half by a fixed
fraction. For fixed count at $s$, the endpoints lie in an
interval of length $O(1/w_s)$ by (3) and determine the paths.
Their first $m$ forward bits are those last bits in reverse.
On every $2^m$ consecutive positive integers the forward
words run through all possibilities by parity coding.
Cover by such intervals, using $2^m\le 1/w_s$. The binomial
tail gives $O(e^{-c s}/w_s)$ choices. Multiply by $z/v_s\ll w_s$
and sum over counts. Thus the total first block weight at
length $s$ is $O(e^{-c s})$ for some $c>0$, which may decrease.

Write $G_z(N,k)$ for the sum of weights $z/v_N$ on strict
paths of duration $N$ with $k$ ones and $G_z(N)$ for the sum
over counts. From L14031 §1,
$$
 \begin{aligned}
 G_z(N,k)&=\sum_{a\le N,\ 0\le i\le a}
            E_{z,i}(a)p_{N-a}(k-i),\qquad
 p_n(k)=2^{-n}\binom nk,\\
 \sum_{a\ge m,i}|E_{z,i}(a)|&\ll(1+m)^{-8},\qquad
 G_z(N)=\kappa_z+O((1+N)^{-8}),
 \end{aligned}                                                     \tag{4}
$$
where $p_n$ is zero outside its support. Take the first
cut $b\ge r$ with $1\le r\le l$ and write $D=b-r$. Under
both $Q$ and $P_0$ at terminal $u$,
$$
                   \Pr(D\ge t)\ll e^{-c t}.                      \tag{5}
$$
Sum over preceding cuts $s<r$ using bounded total weight
through $s$, the block tail from length $r+t-s$ and bounded
continuation weight from (4) or the walk formula. A nonunit
end through $b\le L$ costs $O(2^{L-l})$ in $P_0$, by summing
$G_u(b)2^{b-l}$ and normalizing. Only doublings can follow.

## 2. Likelihood at the cut

Take $r=o(l)$ and retain unit lists through $b\le l/2$.
The omitted mass under $Q$ and $P_0$ is exponentially small.
On retained lists $P_0/Q=1+O(l^{-8})$ by (4), since the
suffix must be strict. The corresponding ratio for $P$ is
$$
 \begin{aligned}
 \frac{G_v(l-b,j-k_b)\kappa_u}{G_u(l,j)\kappa_v}
    &=R_b+O_A((1+|d|+|W_b|)/l),\\
 R_b&=(1-b/l)^{-1/2}
       \exp\left(\frac{d^2}{2l}
              -\frac{(d+W_b)^2}{2(l-b)}\right).                \tag{6}
 \end{aligned}
$$
To see this, on the parity lattice $s\equiv n\bmod2$ use
$$
 p_n((n+s)/2)=\sqrt{2/(\pi n)}\,e^{-s^2/(2n)}+O(n^{-3/2})
$$
uniformly in $s$. Fourier inversion integrates
$e^{-isx}\cos^n x$ on $[-\pi/2,\pi/2]$ with factor $1/\pi$.
Replacing the cosine power by $e^{-nx^2/2}$ costs $O(n^{-3/2})$
by the fourth order log expansion near zero and exponential
tails elsewhere, even for counts outside the support.

In the numerator of (6) a shift $(a,i)$ in (4) replaces
$(l-b,d+W_b)$ by $(l-b-a,d+W_b+a-2i)$. Normalize the
Gaussian by $\sqrt{2/(\pi l)}\,e^{-d^2/(2l)}$. For $a\le l/4$
the duration derivative is $O_A(1/l)$ and the displacement
derivative at $s$ is $O_A(|s|/l)$. The shift therefore costs
$O_A((a+a|d+W_b|+a^2)/l)$. Sum by (4), with larger shifts
costing $O_A(l^{-15/2})$ after normalization. At $b=0$
this gives a normalized denominator $\kappa_u+O_A((1+|d|)/l)$.
It is bounded below for large $l$, proving (6). In particular
$P$ costs at most $O_A(\sqrt l)$ times $P_0$ on arbitrary
events, so discarded mass is still exponentially small.
On retained lists the ratio is bounded by a constant and
$$
       |R_b-1|\ll_A (b+W_b^2+|d|\,|W_b|)/l.                     \tag{7}
$$
Indeed the log of $R_b$ is bounded above and its absolute
value satisfies this estimate.

## 3. A normal limit and the upper estimate

Under $Q$ the excess $W$ plus a bounded correction at cuts
is a martingale by L14031 §1. Its increments have conditional
exponential moments near zero by the block bound. By centering,
the conditional moment generating function is at most
$\exp(C\lambda^2)$ for small signed $\lambda$. Stop in at most
$r$ blocks and optimize the exponential bound. Thus
$$
       Q(|W_b|\ge y)\ll\exp(-c\min(y^2/r,y)).                     \tag{8}
$$
This also holds at $r$ by (5).

Both $W_r/\sqrt r$ and $W_b/\sqrt r$ tend to a standard normal
under $Q$ uniformly in the starting unit. Compare with a free
row of duration $r+\lceil r^{1/3}\rceil$. Stop at the same cut
with overshoot at most half the spare duration. By (5) and
the nonunit bound the discarded mass tends to zero. On
retained lists (4) gives relative error $O(r^{-8/3})$.
The spare bits change the scaled excess by $o(1)$.
The free row has the normal limit by summing its count
estimate from (6) at $b=0$ on compact normal windows and
then increasing those windows. Here the count estimate is
the denominator calculation, valid at every unit.

Take $r=\lfloor h\rfloor$ for bits or $r=\lceil128(h+1)\rceil$
for visits. All tests are decided by $r$, hence on retained
lists. Condition under $Q$ on $E$ of probability at least
$e^{-B}$. Integrating (5) and (8) after multiplying by $e^B$
and truncating at one gives
$$
 \mathbb E[b\mid E]\ll r+B,\qquad
 \mathbb E[W_b^2\mid E]\ll rB+B^2\ll hB.
$$
Now (6), (7) and Cauchy give the upper bound in (1), capped
by boundedness of the ratio. All discarded costs divided by
$Q(E)$ remain exponentially small since $B\le h=o(l)$.
The free ratio gives the stated $O(l^{-8})$ error.

Every supported bit prefix has probability $\gg2^{-\lfloor h\rfloor}$
by requiring a cut at its end. This refactors its bits into
a specified list with unit endpoint $v\le 2^{\lfloor h\rfloor}u$.
For a supported visit record, take the next step after the
last recorded site. It doubles that site to a unit $v$ with
$2X<v\le4X$. Refactor through this step and require a cut
there. Every continuation stays above $v$, preserving the
record. This gives probability $\gg u/v\gg2^{-h}$.
The same lower bound holds for every supported test of the
entrance date. It exceeds $e^{-h}$ for large $h$.

## 4. Tests attaining the order

Choose $\xi=1$ for $d\ge0$ and $-1$ otherwise, so excess
with sign $\xi$ makes the squared displacement in (6) larger.
We first prove that for $B$ above a sufficiently large
absolute constant and $B\le n+1$,
$$
 Q(\xi W_n\ge a\sqrt{nB})\ge\tfrac12 e^{-C B/K},
               \qquad a=c_*/\sqrt K,                            \tag{9}
$$
with absolute $C,c_*>0$ for a large fixed $K$. The lower
cutoff for $B$ may depend on $K$.

Put $m=\lceil Kn/B\rceil$. At the first cut after at least
$m$ fresh bits require duration at most $2m$ and signed
excess at least $\sqrt m$ on this group. The probability
is at least an absolute $p>0$ by the uniform normal limit
and (5), taking $K$ large. Restart at that cut. Repeat
$\lfloor n/(4m)\rfloor$ times. This uses at most $n/2$ bits.
The signed gain is at least $n/(8\sqrt m)\gg\sqrt{nB/K}$
once $B$ is large compared with $K$. Conditional on these
lists the remaining bits up to $n$ lose less than half
the gain with probability at least $1/2$ by (8) and (5).
Multiplying the probability bounds proves (9).

For the bits take $n=\lfloor h\rfloor$ and test $W_n$.
For entrance use
$$
 Z_n=\frac2\theta\left(\log\frac{\min_{i\ge n}v_i}{u}
                                  -\gamma n\right).
$$
In a finite row stop the minimum at $l$. Let $b$ be the first
cut at or after $n$. In either law the minimum occurs somewhere
in $[n,b]$ since later sites exceed $v_b$. Thus the test is decided on
the stopped list even when $b$ is hidden. By (3),
$$
           |Z_n-W_n|\le C+(2/\theta)(b-n),                      \tag{10}
$$
as each inverse step loses at most one bit of height.
Use $Z_n>(2/\theta)(h-\gamma n)$ for $\xi=1$, and
$Z_n\le(2/\theta)(h-\gamma n)$ for $\xi=-1$. These are
exactly $L_X<n$ and $L_X\ge n$, respectively.

### Large $B$

Take as bit test $\xi W_n\ge a\sqrt{nB}/2$. For entrance take
$$
       n=\left\lfloor (h-\xi c_0\sqrt{hB})/\gamma\right\rfloor,
       \qquad c_0=\theta a/(4\sqrt\gamma).
$$
Now $0.9h\le\gamma n\le1.1h$ for large $K,h$ and $B\le n$.
The threshold for $\xi Z_n$ lies between $a\sqrt{nB}/3$
and $2a\sqrt{nB}/3$. In both cases $n\asymp h$.
Call the test event $E$. Outside the exception
$D=b-n>a\sqrt{nB}/16$, it includes the event in (9)
and implies
$$
                   \xi W_b\ge a\sqrt{nB}/8
$$
by (10) and $|W_b-W_n|\le D$.
In particular $b\le 2n$ there.

Choose $K$ large initially. By (5) the exception has
probability at most $C_1\exp(-c_1\sqrt{nB/K})$. Since
$B\le n+1$, division by the lower bound in (9) still gives
$O(\exp(-c_2\sqrt{nB}))$ for some fixed $c_2>0$. Thus
$Q(E)\ge e^{-B}$ on taking the lower cutoff for $B$
large enough. Off this exception,
$$
 \ln R_b\le O(n/l)
      -\big(a^2 n B/128+a|d|\sqrt{nB}/8\big)/l.
$$
Increase the lower cutoff once more to absorb the first term.
This gives a loss in $R_b$ at least a fixed multiple of the
right side of (1).

To see that it persists on averaging, the conditional mean
error in (6) is $O_A((1+|d|+\sqrt{nB})/l)$ by (8), negligible
on the scale of (1) since $h\to\infty$ and $h=o(l)$.
On exceptional retained lists bound (7) using $|W_b|\le b$.
Integrating (5) from the exceptional threshold and dividing by
$Q(E)\ge\tfrac14 e^{-C B/K}$ costs
$$
     O_A\left((n^2+|d|n)e^{-c_3\sqrt{nB}}/l\right).
$$
This is negligible even if $l$ grows arbitrarily fast relative
to $h$. Discarded lists cost exponentially little as before.
Thus $P(E)/Q(E)$ is smaller than one by the required order.

### Bounded $B$

For $1\le B$ below that fixed cutoff, take
$\xi W_n\ge4\sqrt n$ for the bits. For entrance take
$$
 n=\left\lfloor
       (h-\xi(2\theta/\sqrt\gamma)\sqrt h)/\gamma
     \right\rfloor.
$$
The threshold for $\xi Z_n$ is $(4+o(1))\sqrt n$.
The selected tail has probability bounded away from zero
and less than $1/2$ for large $h$, by the normal limit, (5) and (10).
Off $D>\sqrt n/4$ it forces $\xi W_b\ge3\sqrt n$ and
$b\le 2n$. In (6) the log prefactor is at most $2n/l$
for large $l$, while the negative square contributes at
most $-(9n/2+3|d|\sqrt n)/l$ after canceling the term
$d^2/(2l)$. The same tail and error bounds give a loss
of order $(n+|d|\sqrt n)/l$. Use the complementary event
to meet the probability cutoff. The absolute change is
identical and the relative changes are comparable. This
proves (1).

## 5. The limiting error

Assume the hypotheses of (2). Then $\sqrt l=o(h)$ and
$B=o(\sqrt l)$. For $n/h\to c'>0$ write $U=W_n/\sqrt l$.
For each fixed real $\lambda$,
$$
        B^{-1}\ln\mathbb E_Q\exp(B\lambda U)
                         \longrightarrow c't\lambda^2/2.        \tag{11}
$$
Indeed use $J=\lceil B\rceil$ successive groups ending at
the first cut after at least $m=\lfloor n/J\rfloor\to\infty$
fresh bits. Write $D_i,V_i$ for the overshoot and increment
of $W$ in group $i$. Then
$|W_n-\sum_i V_i|\le J+\sum_i D_i$ by the duration difference.
Put $s=B\lambda/\sqrt l$, so $s\sqrt m\to\lambda\sqrt{c't}$.
Uniformly at each restart,
$$
 \mathbb E_Q[\exp(sV_i\pm|s|(1+D_i))\mid\text{earlier groups}]
                   \longrightarrow \exp(c't\lambda^2/2).
$$
Use the stopped normal limit and $s\to0$. For uniform
integrability, (8) bounds all fixed exponential moments
of $|V_i|/\sqrt m$ for sufficiently large $m$. Apply Cauchy
with (5) to bound second moments of the displayed variables.
Iterate the upper and lower bounds to get (11).

For a fixed $q\ne0$ take the outward tail of $U$ at $q$,
upper for positive $q$, lower for negative $q$. Its log
probability divided by $B$ tends to $-q^2/(2c't)$.
The exponential bound gives one direction. For the other
tilt by $\exp(B\lambda U)$ with $\lambda=q'/(c't)$ for $q'$
just beyond $q$ in that direction. Under the tilt $U$
concentrates at $q'$ by applying (11) at $\lambda$ and at
$\lambda\pm\epsilon$ for small fixed $\epsilon$. Undo the tilt
on a small neighborhood of $q'$ inside the tail, then shrink
that neighborhood and let $q'\to q$. This works for strict or
weak inequalities at thresholds $q+o(1)$. Conditional on the
tail, $U$ concentrates at $q$ by strict increase of the rate
farther out. Both conclusions persist for tests of
$U+O((1+D)/\sqrt l)$ with $D$ the overshoot at $n$, by
sandwiching between nearby thresholds. By (5) an error of
any fixed positive size costs $o(e^{-C B})$ for every fixed $C$.

### Upper bound

Take $n=\lfloor h\rfloor$ for bits. For visits use
$n=\lceil(1+\epsilon)h/\gamma\rceil$ for small fixed
$\epsilon>0$. A visit at or below $2X$ after $n$ costs
$O_\epsilon(e^{-c_\epsilon h})$ under $Q$ by (3), since
it requires $W_i\le-c'_\epsilon i$ for some $i>n$.
Sum (8) at those dates using (5). Under $P$ transfer this
exception by (6) at the full record cutoff
$\lceil128(h+1)\rceil$, with exponentially small discarded
mass. Thus truncating the record at $n$ changes any test by
$o(e^{-B})$ in both laws.

Stop at the first cut $b\ge n$. For any fixed $\eta>0$,
$|U|>\sqrt{2c't}+\eta$ costs $o(e^{-B})$ by (11).
The same holds for $D>\eta\sqrt l$ by (5). The bounded
likelihood on retained lists transfers both errors to $P$.
Elsewhere (6) differs from $\exp(-aU-U^2/2)$ by
$O_{a,t,c'}(\eta)+o(1)$ for $0<\eta<1$, using $n=o(l)$.
Divide by the original event probability and let $\eta$
decrease to zero, then $\epsilon$ to zero. This proves the
upper bound in (2).

### Lower bound with the same level $X$

For the bits use any $0<|q|<\sqrt{2t}$ and take the
outward tail of $U$ at $q$. For entrance choose any
$0<|q|<\sqrt{2t/\gamma}$ and set
$$
              n=\left\lfloor
                 (h-\theta q\sqrt l/2)/\gamma
                \right\rfloor .
$$
Then $n/h\to1/\gamma$. Use $L_X<n$ for $q>0$ and
$L_X\ge n$ for $q<0$. By (10) this is an outward tail
of $Z_n/\sqrt l=U+O((1+D)/\sqrt l)$ at $q+O(1/\sqrt l)$.

In both cases the event has probability greater than
$e^{-B}$ eventually by the strict choice of $q$. Conditional
on it $W_b/\sqrt l$ tends in probability to $q$, and
$b/l$ to zero. By boundedness in (6) and the negligible
discarded mass the ratio tends to $\exp(-a q-q^2/2)$.
Approach the maximum in (2) by nonzero interior points.
This avoids requiring the probability cutoff at a boundary
point itself.
