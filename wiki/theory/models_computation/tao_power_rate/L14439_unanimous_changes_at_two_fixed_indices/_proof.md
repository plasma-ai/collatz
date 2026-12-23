---
name: theory/models_computation/tao_power_rate/L14439_unanimous_changes_at_two_fixed_indices/_proof
desc: |
  Contract the square roots of the offsets and sort by odd
  count. Two translated negative cycles turn the count gap
  between successive levels into a fixed pair of indices.
  The probability of any error on the selected progression
  is summable over levels.
tags: []
sources: []
created: 2026-12-23T03:07:35Z
updated: 2026-12-23T03:07:35Z
---

# theory/models_computation/tao_power_rate/L14439_unanimous_changes_at_two_fixed_indices/_proof

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L14439_unanimous_changes_at_two_fixed_indices/_index|statement of L14439]].
Write $J_k(v)$ for the number of odd $T^i v$ with $0\le i<k$.
All counts and forward comparisons use $T$, even in the example
with a change at five. In that example $f(Tv)=f(v)$ for $v>5$.

## 1. Comparing two inputs

For $d\ge0$ integral and $I\in\mathbb Z$, let $v'=3^d v+I$
with both inputs positive. For $k\ge1$ let $p_k$ be the probability
that at least one of the equalities
$$
       T^k v=T^k v',\qquad J_k(v)=d+J_k(v')
$$
fails for $v$ uniform on any $2^k$ consecutive values. Then
$$
 p_k\ll \frac{1+d+\sqrt{\ln(2+|I|/(1+3^d))}}{\sqrt k}            \tag{3}
$$
by [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
The identical pair has zero failure probability.

Success depends only on $v\bmod 2^k$. Adding $2^k a$ to $v$
preserves both parity words and changes the two terminal states
by $3^{J_k(v)}a$ and $3^{d+J_k(v')}a$, respectively. When the
counts agree after adjustment, these changes are equal. Thus
one can measure the bad residues on a block of large positive
lifts. If $v$ has odd slope in a parameter with at least $2^k$
consecutive values, each full block permutes the residues and
the last partial block contributes at most another full block's
number of failures. The bound (3) still holds up to an absolute
factor. Success forces equal labels. For the changed arrow the
same implication holds if both inputs exceed $5\cdot2^k$, since
$Tv\ge v/2$.

## 2. Comparing many shifts

We prove (2) using the ordering argument of
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_proof|L13804, proof of (4)]].
First take uniform low bits of $v$, with large positive lifts.
At step $i$ retain the distinct affine expressions
$$
              T^i(v+a)=3^J 2^{-i}v+Z,\qquad a\in A .
$$
Here $J=J_i(v+a)$, $Z\ge0$, and identical expressions stay
identical. Let $N_i$ be their number, $S_i$ the sum of $\sqrt Z$
over them and $W_i$ one plus the range of $J$. At a fixed $J$
the offsets differ by integers since the images are integers.
For any fixed $B>0$, counting offsets up to $B$ separately gives
$$
 N_i\le(1+B)W_i+B^{-1/2} S_i .                                 \tag{4}
$$

Given $v\bmod2^i$, each next parity is fair because the slope
in the remaining quotient is odd. The parities need not be
independent across shifts. The offset becomes $Z/2$ or
$(3Z+1)/2$. Mergers can only decrease the sum, so
$$
 \mathbb E(S_{i+1}\mid v\bmod2^i)\le\alpha S_i+N_i,\qquad
             \alpha=\frac{1+\sqrt3}{2\sqrt2}<1 .
$$
For each original shift the odd count is binomial with parameters
$i,1/2$. For $i\ge1$ and $u\ge0$ the probability that any count
differs from $i/2$ by at least $u$ is at most
$\min(1,2m\exp(-2u^2/i))$ by the binomial tail bound. Integration
gives $\mathbb E W_i\ll1+\sqrt{i\ln(2m)}$.

Choose $B$ so $\beta=\alpha+B^{-1/2}<1$. Substituting (4) and
iterating gives
$$
 \mathbb E S_i\ll\beta^i m\sqrt E+1+\sqrt{i\ln(2m)} .
$$
Since $m\le E+1$, at $\ell=\lceil C\ln(2+E)\rceil$ with a large
enough absolute $C$ this yields
$$
 \mathbb E(N_\ell+S_\ell+W_\ell)\ll1+\sqrt{\ell\ln(2m)} .         \tag{5}
$$
If $\ell>K/2$ the claimed bound (2) follows by increasing its
constant. Otherwise (5) still holds on the given progression.
The mass of each low residue is at most a constant times
$2^{-\ell}$ since each full block of $2^\ell$ parameters visits
each residue at most twice, as does any last partial block.

Fix $v\bmod2^\ell$. For an odd slope this fixes $\ell$ bits
of the parameter, and for a slope twice odd it fixes $\ell-1$.
The remaining quotient in both cases runs over at least
$2^{K-\ell}$ consecutive values and every image has odd slope
in it. Sort the images by $J$. Consecutive images $u,u'$ have
$$
 u'=3^d u+I,\qquad d=J'-J\ge0,\qquad I=Z'-3^d Z\in\mathbb Z .
$$
Since $|I|/(1+3^d)\le Z+Z'$, (3) at $k=K-\ell$ bounds their
failure probability by
$O((1+d+\sqrt Z+\sqrt{Z'})/\sqrt K)$. Summing over adjacent
pairs counts each offset at most twice and the gaps sum to
$W_\ell-1$. Averaging with (5) proves (2). The same proof
works for the changed arrow when the original shifted inputs
are all above $5\cdot2^K$, since the two stages use $K$ steps
in total.

## 3. Two fixed indices

At a given grid point write $u=8^{q+1}z$. Then
$Y=512u-19$, $x=128u-5$ and $2(6x+1)=3Y-1=1536u-58$.
The coefficient of $z$ in $Y$ is a unit modulo nine, so its
congruence picks one class of $z$. Also $4x+1=Y$ gives
$x\equiv2\bmod9$. Halving $Y-1$ twice and $3Y-1$ once proves
the identity with $g_2,g_3$ in (1).

For the arithmetic comparison we use the fact that translating
a start by $2^a v$ preserves the first $a$ parities and translates
the endpoint by $3^{J_a}v$. The same algebra works at signed
integer starts. On the cycle
$-5\to-7\to-10\to-5$ each turn uses two odd departures. Since
$128u=2\cdot8^{q+3}z$, after $q+3$ turns the positive translate
$x$ reaches $2\cdot3^b z-5$. In the path
$$
 -58\to-29\to-43\to-64\to-32\to-16\to-8\to-4\to-2\to-1
$$
there are two odd departures. The translation by $3\cdot2^9 u$
therefore gives $27u-1$ after nine steps. Following the fixed
point $-1$ for $3(q+1)$ more steps takes this positive translate
to $3^{b+q}z-1$. Thus
$$
      f(x)=f(2\cdot3^b z-5),\qquad
      f(6x+1)=f(3^{b+q}z-1).                                  \tag{6}
$$
These computations also preserve the changed label at large $s$.
Indeed $q,b=O(L)=o(s)$, $z\ge2^{s-o(s)}$ and each computation
uses $O(1+L)$ steps. All inputs along them exceed five.

## 4. Selecting the progression

Put $F_s(t)=f(y)$ and write
$$
 2^{s'}t=2^h w+r+v,\qquad N=2^h w+r,\qquad
 0\le r<2^h,\quad 0\le v<1 ,
$$
where $w,r$ are integers. For uniform $t$ discard at most two
incomplete blocks of $w$ at cost $O(2^{\theta j-s})$ in
probability. On the remainder $w,r,v$ are independent and
uniform on their ranges. The high part $w$ runs over
$\gg2^{s-\theta j}$ consecutive integers. This exceeds $2^K$
for $K=\lfloor s/3\rfloor$ at large $s$, since $j\le s/4$.

The low bits $r$ determine $J=J_h(N)$, a fair binomial count
by the same parity argument as in Section 2. Write
$$
        T^h N=3^J N/2^h+B_r .
$$
The nonnegative intercept starts at zero and has the same
one-step update as $Z$ in Section 2, so
$\mathbb E\sqrt{B_r}=O(1)$. Put $d=J-j$. Outside a set of
probability $O(s^{-1/2})$, we have $L/2\le d\le2L$.
Indeed failure requires $|J-h/2|\ge L/2-1$, and
$\exp(-2(L/2-1)^2/h)=O(s^{-1/2})$.

On this range take $q=\Delta\lfloor d/\Delta\rfloor$. Since
$\Delta=o(L)$, this belongs to $[L/3,2L]$ at large $s$. Fix
$r,v$ before varying $w$, so $q,b$ are fixed. We have
$$
 2^s t=3^j\left(w+\frac{r+v}{2^h}\right),\qquad
 y=3^j w+\left\lfloor3^j(r+v)/2^h\right\rfloor .
$$
As $j\ge b+2$ eventually, $\lfloor y/3^b\rfloor$ has slope
$3^{j-b}$ divisible by nine. The adjustment to the first
permitted $z$ is constant in $w$, and each later position adds
another nine. In particular
$$
                |3^b z-y|\le(9R+1)3^b .
$$

Compare $2\cdot3^b z-5$ with $2y$ and $3^{b+q}z-1$ with
$3^q y$ in (6), including the reference input in each list.
In each list all arguments have the same slope, respectively
$2\cdot3^j$ and $3^{q+j}$. Subtracting the least argument leaves
fixed nonnegative shifts including zero, with diameter $E$
satisfying $\ln(2+E)\ll1+L+\ln R$. Apply (2) to each list of
at most $R+1$ distinct arguments. The probability $p$ of
disagreement within either list satisfies
$$
 p\ll \sqrt{\frac{(1+L+\ln R)\ln(2R)}s}
 \ll s^{-1/200}(\ln s)^{1/4}.                                 \tag{7}
$$
The first reference label is $f(2y)=F_s(t)$. For the second
one, compare $3^q y$ with $3^d y$ by (3) once with count offset
$d-q<\Delta$, intercept zero and $k=K$. This costs
$O((1+\Delta)/\sqrt s)$ for the whole list.

Finally, writing $\epsilon=2^s t-y$, we have
$$
 T^h N-3^d y=B_r+3^d\epsilon-3^Jv/2^h .
$$
This is a fixed integer given $r,v$ and has modulus at most
$B_r+2\cdot3^d$ since $3^j\le2^h$. Both inputs have slope $3^J$.
Equation (3) with zero count offset costs $O(\sqrt{(1+L)/s})$
after averaging, by $\ln(1+B_r)\ll\sqrt{B_r}$ and concavity
of the square root. The inputs to all these comparisons exceed
$5\cdot2^K$ for large $s$. In particular
$T^i N\ge N/2^h\gg2^{s-\theta j}$ through $i=h$, so that
$f(T^h N)=F_{s'}(t)$ also for the changed arrow.

The levels grow geometrically since
$s'/s\to1+(2-\theta)/4>1$. All exceptional probabilities above
are summable, including (7) and the $O((\ln s)^{-2})$ rounding
cost. No union over grid points is needed. By the first
Borel-Cantelli lemma, for almost every $t$ the selected $q$
eventually gives
$$
                 (f(x),f(6x+1))=(F_s(t),F_{s'}(t))
$$
throughout its progression at every level.

## 5. Both changes recur

For a nonconstant invariant binary label, both classes have
positive natural density by
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]].
For the changed arrow, $5,6,3,5$ is a cycle. Thus the modified
label equals one exactly when the first visit under $T$ to
$\{1,5\}$ is at $1$, counting no visit as a zero. The finite-set
law of
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives existence of its density. All visitors under $T$ to $5$
have label zero since the cycle through $1$ avoids $5$. All
visitors to $85$ have label one since $85$ goes to $128$ and
then down to $1$, while $5$ goes to $8$ and never visits $85$.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
with no residue prescribed gives positive lower densities of
visitors to both odd targets.

In either case the density $\rho$ of label one lies strictly
between zero and one. For every fixed measurable $D\subset[1,2)$,
$$
             \int_D F_s(t)\,dt\longrightarrow\rho |D| .
$$
Subtract counts at the ends for intervals, then approximate
$D$ by finite unions of intervals using $0\le F_s\le1$.
Take $D$ to be the event of eventual zero along the levels.
Dominated convergence gives limit zero, so $|D|=0$. The same
argument excludes eventual one. Every remaining binary sequence
changes infinitely often in each direction. Section 4 transfers
each sufficiently late change to the whole progression, proving
(1).
