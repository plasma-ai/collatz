---
name: theory/g2_divergence/L14042_ternary_displacements_at_short_clocks/_proof
desc: |
  Reverse the common suffix at the original target and retain the
  input displacement. The zero class has an exact minimum over
  starting values.
tags: []
sources: []
created: 2026-12-17T08:05:20Z
updated: 2026-12-17T08:05:20Z
---

# theory/g2_divergence/L14042_ternary_displacements_at_short_clocks/_proof

[[theory/g2_divergence/L14042_ternary_displacements_at_short_clocks/_index|..]]

***

## A count independent of the target date

Use the notation of the statement. Drop any initial even steps of
the visiting path, reducing its duration. Read the remaining path
backwards in gaps. One gap of length $a\ge1$ undoes an odd departure
followed by $a-1$ halvings, so its inverse at $v$ is
$I_a(v)=(2^a v-1)/3$. The endpoint can be even.

Let $h$ be the duration of the last $J$ gaps and put $e=h-t$.
These gaps can be undone at $y$ itself. The two terminals agree
modulo $3^J$. Each division is integral at both current values and
leaves one fewer trit of agreement. An integral inverse at a
positive integer is positive and odd. If $z$ is the result at $y$,
the result at $y+3^Jm$ is $z+2^h m$. For $J=0$ take $h=0$ and $z=y$.
In every case
$$
 1\le z\le2^h y/3^J\le F2^e.
$$

Write $R=2^t m\bmod3^d$. In reverse order let $f_i$ be the cumulative
length through the $i$th of the remaining $d$ gaps, with $f=f_d$.
Then $1\le f_1<\cdots<f_d\le\lfloor D\rfloor-e$. Clearing their
inverse divisions gives
$$
 2^f(z+2^eR)\equiv\sum_{i=1}^d 3^{i-1}2^{f-f_i}\pmod{3^d}.
$$
All powers of two are units, including those with negative exponents.
Thus $e,z,f_1,\ldots,f_d$ alone determine $R$. This is why the union
costs no factor for the possible $y,t,J$ or the paths to $y$.

Set $c=\lfloor\log_2 F\rfloor$. Since $e\ge-c$,
$$
 \#E_d(F,D)\le
 \sum_{e=-c}^{\lfloor D\rfloor-d}
 \lfloor F2^e\rfloor\binom{\lfloor D\rfloor-e}{d}.
$$
This sum is empty for $M<d$. On replacing the floor in the summand
by $F2^e$, successive terms have ratio at most $2(1-d/M)$.
For $d\le M<2d$ sum the geometric series, using $F2^{-c}<2$.

When $M=vd+o(d)$ with $1<v<2$, Stirling's estimate and concavity
give
$$
 \#E_d(F,D)/3^d\ll_v
 d^{-1/2}2^{(g(v)-\theta)d+g'(v)(M-vd)}.
$$
At $v=\theta$ the exponent has negative linear term since
$g(v)=vH_2(1/v)<v$ for $1<v<2$, with $H_2$ binary entropy.
The function $g$ increases continuously from zero to two on $[1,2]$
and $g'(v)=\log_2(v/(v-1))$.

## The delay for a positive fraction

Write $v=v_*$, $\lambda=g'(v)>1$ and $A=3/(2\lambda)$.
Consider first just the $d$ inverse gaps at a single terminal.
Each prefix of $j$ gaps determines its terminal modulo $3^j$,
by the congruence above with $j$ in place of $d$. Whatever
the remaining gaps, this prefix can cover at most fraction
$3^{-j}$ of the terminal classes modulo $3^d$.

Give these gaps independent geometric laws on the positive
integers with parameter $p=1/v$. Put $S_j=f_j-vj$, $S_0=0$.
The probability of any particular prefix of length $j$ is
$$
 p^j(1-p)^{f_j-j}=3^{-j}2^{-\lambda S_j},
$$
since $\log_2 v+(v-1)\lambda=g(v)=\theta$.

### A walk estimate

For $W=S$ or $-S$, $u\ge0$ and $b(i)$ either zero or
$A\log_2(i+1)$, write $\sigma$ for the first $i\ge1$ with
$W_i+u+b(i)\le0$. Then
$$
 q_n:=\Pr(\sigma>n)\ll (1+u)/\sqrt{n+1}.
$$
Indeed, the probability that a sum of $n\ge1$ increments
lies in an interval of length $L$ is $O((1+L)/\sqrt n)$.
For $f_n=m\ge n$ the point mass is
$p\Pr(\mathrm{Bin}(m-1,p)=n-1)$, so this follows from Stirling's
estimate. Conditional on the past and crossing at the next step,
the mean overshoot is bounded. The negative step is bounded for
$S$, and for $-S$ this follows from the geometric tail.

Stop the centered walk at $\min(\sigma,n)$ and add the boundary
increments up to the same time. This gives
$$
 \mathbb E[(W_n+u+b(n))\mathbf1_{\sigma>n}]\ll H_n,\qquad
 H_n=1+u+\sum_{i=1}^n(b(i)-b(i-1))q_{i-1}.
$$
For fixed $\epsilon>0$ the probability of survival with final
shifted value above $\epsilon\sqrt n$ is $O(H_n/(\epsilon\sqrt n))$.
For the remaining survivors, condition on the first
$\lfloor n/2\rfloor$ steps and impose only the final interval
on the rest. Thus
$$
 q_n\le C H_n/(\epsilon\sqrt n)
        +C'(\epsilon+n^{-1/2})q_{\lfloor n/2\rfloor}.
$$
Choose $\epsilon$ small and then $n$ large so the second
coefficient is at most $1/4$. Since $H_n$ is nondecreasing,
induction gives $q_n\le C_1H_n/\sqrt{n+1}$, increasing $C_1$
for small $n$. Consequently
$$
 H_n\le H_{n-1}\left(1+C_1(b(n)-b(n-1))/\sqrt n\right).
$$
The factors have summable excess over one, proving the estimate.

### Charging a prefix at its first crossing

For $x\ge0$ set
$$
 B_j=-x+A\log_2\frac{d+1}{d-j+1}.
$$
Every gap list with $f_d\le vd+A\log_2(d+1)-x$ has a first
$j\ge1$ with $S_j\le B_j$. Call it $\tau$, taking $\tau=\infty$
if there is no crossing through $d$. We claim
$$
 \Pr(\tau=j)\ll (1+x)j^{-3/2}.
$$
On this event $B_j-(v-1)-A\le S_j\le B_j$ by the bounded
negative step and the bound $A$ on each boundary increment.
For $j=1$ use $S_0\ge B_0$. The first $\lfloor j/3\rfloor$
increments stay above $-x$. Reading the last $\lfloor j/3\rfloor$
increments in reverse order with signs changed gives
$$
 S_{j-i}-S_j>B_{j-i}-B_j\ge-A\log_2(i+1)
 \quad (1\le i\le\lfloor j/3\rfloor).
$$
The two events on the end blocks are independent and cost
$O((1+x)/\sqrt j)$ and $O(1/\sqrt j)$ by the walk estimate.
Given those blocks, the middle sum has to fall in an interval
of bounded length, at cost $O(1/\sqrt j)$. This proves the claim.

Counting the full terminal class at each first crossing bounds
the fraction covered by
$$
 \sum_{j=1}^d\mathbb E[2^{\lambda S_j}\mathbf1_{\tau=j}]
 \ll (1+x)2^{-\lambda x}
 \sum_{j=1}^d\left(\frac{d+1}{j(d-j+1)}\right)^{3/2}
 \ll (1+x)2^{-\lambda x}.
$$
The last sum is bounded by splitting at $d/2$.

Finally set $k=e+c\ge0$. At most $2^{k+1}$ positive $z$ are
possible. For each $(k,z)$ the map $R\mapsto z+2^eR$ permutes
the residue classes, and the remaining gap budget is $M-k$.
Use the last estimate with $x+k$ in place of $x$. Summing
$2^{k+1}(1+x+k)2^{-\lambda(x+k)}$ gives the claimed bound
since $\lambda>1$.

## When zero is allowed

Now take $D=\lfloor\theta d\rfloor$. Each $C_s(b)$ starts at $b$,
is unchanged by an even departure, and is multiplied by
$1+1/(3T^s b)\le4/3$ at an odd one. Every positive orbit has
infinitely many odd departures, so every $\tau_d(b)$ is finite.

A witness for zero has $3^d\mid m$, so the full $s$ steps can be
undone at $y$ itself. Indeed agreement modulo $3^{J+d}$ suffices
as above, and any initial halvings reverse by doubling. The new
positive start $b'$ has $T^s b'=y$ and $J_s(b')=J+d$. In particular
$$
 C_s(b')\le F2^{s-t-\theta d}.
$$
If $s\ge D$, then $\max(D,\tau_d(b'))\le s$ and $s-t\le D$.
If $s<D$, extend to $D$ using $C_D(b')\le2^{D-s}C_s(b')$.
In both cases
$$
 C_{\max(D,\tau_d(b'))}(b')\le F2^{D-\theta d}.
$$
Conversely, for any positive $b$ take $s=\max(D,\tau_d(b))$,
$t=s-D$, $y=T^s b$, $J=J_s(b)-d$ and $m=0$. This attains zero
with $F=2^{\theta d-D}C_s(b)\ge1$. Since the cost is at least $b$,
the finite value at one bounds the search for the minimum.

The normalized minimum increases weakly since each individual cost
does. If it stays bounded, a minimizing start recurs infinitely often
and its limiting cost equals the limit of the minima. If it diverges,
every individual limit is infinite. This proves the asserted limit.
With $\rho_d=\theta d-D$, the exact test is
$$
 \rho_d\le\log_2 F-\log_2(2^{-\rho_d} M_d).
$$
For a finite limit, sandwich the threshold between constants
arbitrarily close to its limit. Equidistribution of the fractional
parts of multiples of the irrational $\theta$ gives the claimed
density, including limiting thresholds zero and one. For infinite
limit the test eventually fails.

Each eventually periodic path has unbounded $C_s$, since every lap
contains an odd departure. Every other positive path escapes since
its states are distinct. It never visits one, so
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
gives $C_s(b)\le(29/20)b$ for every $s$. This proves the equivalence
with existence of an escape.

## One fixed escaping path

For $y=T^t a$, $J=J_t(a)$ with $a$ escaping, the lifted start $b'$
meets $a$ and also escapes. The identical continuation gives
$$
 \frac{C_\infty(b')}{C_\infty(a)}=2^{s-t}/3^d<1.
$$
The strict inequality follows from $s-t\le D<\theta d$.
There are finitely many possible $b'$ since $b'\le C_\infty(b')$,
and each supplies at most one $d$ by unique factorization. If $a$
minimizes $C_\infty$ among the positive starts meeting it, the strict
inequality is impossible.
