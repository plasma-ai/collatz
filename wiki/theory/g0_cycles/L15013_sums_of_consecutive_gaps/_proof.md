---
name: theory/g0_cycles/L15013_sums_of_consecutive_gaps/_proof
desc: |
  Compare two odd sites h positions apart after rescaling
  by their displacements. The difference satisfies a recurrence
  whose added terms vanish exactly at the specified window sums.
tags: []
sources:
  - "G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), p. 160, Proposition, (7)"
created: 2026-12-24T11:34:59Z
updated: 2026-12-24T11:34:59Z
---

# theory/g0_cycles/L15013_sums_of_consecutive_gaps/_proof

***

For [[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013]]
## 1. The rational states

Keep the notation of the statement. The integer sequence
$e_t-E_{t+1}+E_t$ has sum zero over one lap, so its partial
sums give the required periodic $d_t$. Iterating
$2^{e_t}x_{t+1}=3x_t+1$ yields the unique return

$$
 Dx_t=\sum_{i=0}^{k-1}3^{k-1-i}2^{E_{t+i}-E_t+d_{t+i}-d_t},
 \qquad D=2^\ell-3^k .
$$

Indeed the affine map of one lap has slope $3^k/2^\ell\ne1$.
Since $D$ is prime to six, the odd denominator divides $|D|$.
Each prime power in that denominator survives the next step.
The odd part $q$ is therefore common.

If all gaps are positive, only the first summand is odd.
In that case the states are odd rationals of odd denominator and
$e_t=\nu_2(3x_t+1)$. Thus $x_t$ determines $e_t$ and $x_{t+1}$.
If the gap word is primitive, no two states at different indices
modulo $k$ can agree. Otherwise the difference of the indices
would be a period of the gaps.

## 2. The difference equation

Put $a_t=E_{t+1}-E_t$, $p_t=t\ell\bmod k$ in $[0,k)$,
$\chi_t=[p_t<\nu]$, $u_t=2^{d_t}x_t$ and

$$
 v_t=c(u_t-2^{-\chi_t}u_{t-h}),\qquad
 B_t=c(2^{d_t}-2^{d_{t-h}-\chi_t}).
$$

Take $c$ a power of two making each $B_t$ integral. We have

$$
 E_{t-h}=E_t-b-\chi_t,\qquad a_{t-h}=a_t+\chi_t-\chi_{t+1}.
$$

Now $2^{a_t}u_{t+1}=3u_t+2^{d_t}$. Subtract the equation at
$t-h$ multiplied by $2^{-\chi_t}$ and multiply by $c$. This gives

$$
 2^{a_t}v_{t+1}=3v_t+B_t.
$$

Moreover $\sum_{i=t-h}^{t-1}e_i=b+\chi_t+d_t-d_{t-h}$, so $B_t$
vanishes exactly when the preceding $h$ gaps sum to $b$.
For positive primitive lists all $v_t$ are nonzero, since the
distinct odd states cannot agree up to a power of two.

## 3. The denominator

For marks as in the statement, take consecutive marks at
$s-G$ and $s$ in increasing time, so $B_{s-i}=0$ for $1\le i<G$.
For one mark take $G=k$. Start the difference equation at $s$
and iterate through $k$ steps. With $m=k-G$ the last $G-1$
added terms vanish, leaving

$$
 Dv_s=3^{G-1}M,\qquad
 M=\sum_{i=0}^m B_{s+i}3^{m-i}2^{E_{s+i}-E_s}\in\mathbb Z.
$$

The odd denominator $Q$ of $v_s$ is therefore $|D|/\gcd(|D|,M)$.
Modulo $\mathbb Z[1/2]$, iterating the equation for $u$ through
$h$ steps shows that

$$
  3^h u_{s-h}\equiv2^{b+\chi_s}u_s,\qquad
  3^h v_s\equiv c(3^h-2^b)u_s.
$$

The odd part of a denominator is unchanged by adding a dyadic
rational or multiplying by a power of two. Neither $Q$ nor $q$
is divisible by three. Thus $Q=q/\gcd(q,2^b-3^h)$.
Modulo the last gcd, $2^{kb}\equiv3^{kh}\equiv2^{h\ell}$.
For $\nu=1$ this gives $2\equiv1$, forcing the gcd to equal one.

For $U=\max(2^\ell,3^k)$ the weights satisfy

$$
 3^{m-i}2^{E_{s+i}-E_s}
 <2\cdot3^{-G}(3^k)^{1-i/k}(2^\ell)^{i/k}
 \le 2U/3^G .
$$

The positive mass $W=\sum_t\max(B_t,0)$ dominates the negative
mass, since $\sum_t B_t=c\sum_{\chi_t=1}2^{d_{t-h}-1}\ge0$
over one lap. Hence for $M\ne0$ we have
$|D|\le Q|M|<2QWU/3^G$.

## 4. Counting the exceptions

Assume now that the gaps are positive and primitive. If $J_h=0$
then consecutive sums agree, so $e_t=e_{t-h}$ throughout, which
is impossible. Mark only the $J_h$ exceptions and take a largest
distance $G$, so $G\ge k/J_h$. With $c=2^{1-\min d_t}$ we have
$W\le J_h2^{R+1}$.

The [[../library/rhin_1987_pade_effective_measures/proposition|printed inequality (7) of Rhin, p. 160]]
gives $z=|\ell\ln2-k\ln3|\ge\ell^{-13.3}$ by taking the
integer coefficients $(0,\ell,-k)$. Therefore

$$
 \frac{|D|}U=1-e^{-z}\ge\frac z{1+z}>\frac1{2(2k)^{13.3}}.
$$

Together with the preceding bound this gives the stated
inequality for $\log_2 q$.

On a cycle of length $j$ of addition by $h$ modulo $k$, the
sum of the $\chi_t$ equals $j\nu/k$, by telescoping $E_t-E_{t-h}$.
Cut just before each wrap $\chi_t=1$ and each exceptional time.
Every remaining piece has constant $d$. If $\nu>0$, each cycle
has a wrap and there are at most $J_h+\nu$ pieces, since the
total number of wraps is $\nu$. Otherwise at most $\gcd(h,k)-1$
cycles remain uncut because $J_h>0$. Count each uncut cycle as
one piece. In the original time order $d_{t+1}\ge d_t-1$, since
$e_t\ge1$ and $a_t\le2$. All $R+1$ values occur, proving both
range estimates.

At $\nu=1$ and $q=1$ these inequalities give
$k\log_2 3<J_h^2+O(J_h\log k)$. Solving the quadratic gives the
square root bound. With $R=O(\log k)$ and $q=1$, the inequality
for $\log_2 q$ gives $J_h\gg k/\log k$ for all $h$ directly.
