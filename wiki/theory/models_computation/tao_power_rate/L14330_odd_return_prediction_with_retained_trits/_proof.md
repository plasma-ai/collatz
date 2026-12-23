---
name: theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits/_proof
desc: |
  Sample the signed duration corrections on shifted meshes.
  Recover the retained residue by inversion. Cancel at that
  residue, then compare two paths with equal counts on each
  real interval of constant shift.
tags: []
sources: []
created: 2026-12-23T00:40:27Z
updated: 2026-12-23T00:40:27Z
---

# theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits/_index|L14330]].
We first estimate the change from applying one more odd return
to counting an independent gap in the date alone. We use the
real density estimate in L13810 before sampling on the prescribed
class. We then use L13744 (b1) to compare the two actual paths
attached to one retained residue.

## 1. Time and numerator

For a density $V$ on the positive ray use zero extension and set
$$
 Q_k V(y)=2\cdot3^{-k} V(y/3^k),\qquad
 L_g V(x)=\tfrac13 V((2^g x-1)/3).
$$
The grid variable $y$ ranges over positive odd integers. The
operator $L_g$ includes the probability $2^{-g}$ of the affine
map $x\mapsto(3x+1)/2^g$. Starting with
$G=\tfrac12{\bf1}_{(0,2]}$, write $G_{i,t}$ for the real
density after $i$ independent gaps, including the mass of total
duration $t$. In particular $G_{0,0}=G$. Use zero at impossible
indices. Write $p(g)=2^{-g}$ on positive integers, and put
$$
 E_{i,t}=G_{i+1,t}-\sum_{g\ge1}p(g)G_{i,t-g}.
$$

At displayed denominator $3^{k+1}$ the only possible inverse
numerator for a given $y$ at denominator $3^k$ and gap $g$ is
$2^g y-3^k$. It is odd, and positivity suffices since $y$ is
odd. Thus $Q_kG_{i,t}(y)$ is exactly the joint mass at time
$t$ and numerator $y$ after $i$ actual returns from the uniform
odd grid at denominator $3^{k+i}$. This calculation holds also
for fractions that reduce. The initial numerator modulo $3^k$
is $2^t y$, since each inverse step subtracts a multiple of $3^k$.

We need the following real estimate, derived before passage to
the grid in [[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_proof|L13810, Section 2, proof of (5)]].
For every $A>0$,
$$
             \sum_t\int |E_{m,t}(x)|\,dx\ll_A (1+m)^{-A}.
                                                               \tag{5}
$$
The two real laws there use the same last $m$ gaps. The extra
gap is included in both totals and applied to only the first
input. In the smoothing argument the total is kept through
the estimate in first norm, as needed in (5).

## 2. Sampling after fixing low digits

For $0\le h\le k$ let $d=k-h$ and define
$$
 M_i(t,a)=3^h\!
 \sum_{\substack{y>0\ {\rm odd}\\2^t y\equiv a\bmod 3^h}}
                     |Q_k E_{i,t}(y)|.
$$
We prove for each $A>0$
$$
           \sup_{a\bmod 3^h}\sum_t M_i(t,a)\ll_A(1+i)^{-A},
                                                               \tag{6}
$$
uniformly even for $d=0$. For bounded $i$ the two positive
arrays defining the difference each have normalized mass one
in every class. In the second array condition on the independent
gap $g$, which replaces the class by $2^{-g}a$.

Take $m=\lfloor i/2\rfloor$ and $K=k+i-m$. The signed array
at denominator $3^k$ is the image of $Q_K E_{m,t}$ under
$i-m$ actual returns, adding their time. The independent gap
can be counted at the earlier cut because it leaves the site
unchanged. Each actual return preserves the condition
$2^t y\equiv a\bmod3^h$ with time and numerator updated.
The norm summed over times and numerators in that class can
only decrease. At the cut, for each time $t$ the class is a
translate of the mesh
$$
                \Delta=2\cdot3^{-(d+i-m)}
$$
in $y/3^K$, with point weight exactly $\Delta$.

We detail the quadrature estimate since an unrestricted bound
multiplied by $3^h$ would lose uniformity. For each of the two
terms use $j=m+1$ or $j=m$ actual gaps. In the latter case
condition on the independent gap and rotate the class as above.
First keep actual durations $s$ with $|s-2j|\le\eta j$, for
small fixed $\eta>0$ with $2+\eta<2\log_2 3$. Each gap list
of total $s$ contributes an affine change of $G$ with factor
$3^{-j}$, and there are at most $2^s$ lists. Thus the sum of
variations in the central range is $O(2^{(2+\eta)j}3^{-j})$.
Convolution with the independent gap preserves this bound.
A function on the line of bounded variation has mesh sum
within $\Delta$ times its variation of its integral, by
comparison on each mesh interval. Apply this to the absolute
difference of the central parts at each time. The error is
$$
           O\big(3^{-(d+i-m+j)}2^{(2+\eta)j}\big)
$$
for each term, exponentially small in $i$ since $i-m\ge m$.

The omitted continuous mass is exponentially small by the gap
law. To estimate it on the grid, invert the $j$ returns.
The initial odd numerators in the prescribed class form a
progression of step $2\cdot3^h$ and length $3^{d+i-m+j}$.
With $D=\lceil(2+\eta)j\rceil+2$, the progression has more
than $2^D$ terms for large $i$. Its law modulo $2^D$ has bounded
density relative to the uniform odd law, also after division
by the displayed denominator. Each length-$D$ parity word
corresponds to one residue modulo $2^D$. Indeed adding $2^v$
preserves the first $v$ bits and toggles the next by the odd
numerator of the slope. Thus the initial one is followed by
bits of bounded density relative to fair bits. These bits
decide both tails of the date of the odd site with $j$ earlier
odd departures. Binomial tails give exponentially small mass.
This holds for every rotated class. Combining the two tail
bounds, the mesh estimate and (5) proves (6).

## 3. Keeping the date in the cancellation

Fix $1\le b\le d$ from now on. Use unrestricted uniform inputs
at first. Let $D_i$ be the law of $(R,F_{k+i,i+b}(N))$ with
$N$ uniform modulo $3^{k+i}$. Put $q=3^k$. Let $L$ act on
laws by averaging
$$
               (r,v,z)\longmapsto(2^g r\bmod q,v+g,z)
$$
with probabilities $p(g)$. By Section 1,
$$
 D_{i+1}-LD_i=\Phi_*\big(Q_k E_{i,t}(y)\big),\qquad
 \Phi(t,y)=(2^t y\bmod q,U_t F_b(y/q)).                       \tag{7}
$$
The first marginal of each probability on the left is uniform.
Consequently, **after summing over times**, the pushforward
of the same signed masses by
$$
           (t,y)\longmapsto (r,F_{k,b}(r)),\qquad r=2^t y\bmod q
$$
vanishes. Subtract it in (7). In each residue class, the first
norm is now at most twice the absolute mass on pairs where
$U_t F_b(y/q)\ne F_{k,b}(r)$. This keeps tests of the date.

For a signed array $\sigma$ on the output triples use
$$
 \|\sigma\|_*=\max_{a\bmod3^h}3^h
                   \|\sigma|_{r\equiv a\bmod3^h}\|_1 .
$$
Each fixed $g$ permutes the classes and translates the time.
The mixture satisfies $\|L\sigma\|_*\le\|\sigma\|_*$ by the
triangle inequality.

## 4. Duration tails

Take $b$ large, since bounded $b$ in (1) and (2) is immediate.
For $i\ge b/1000$ use (6) with $A=3$ and sum over $i$, at
cost $O(b^{-2})$. For $i<b/1000$ we use
$$
 \sup_a\sum_{t\ge u} M_i(t,a)\ll \exp(-cu)
             \qquad (10(i+1)\le u\le b/10)                   \tag{8}
$$
with an absolute $c>0$. Dominate the absolute difference by the
two positive laws. For the law with a free gap, discard a gap
at least $u/2$ at exponentially small cost. In either law the
remaining actual duration must be at least $u/2$. Hence at most
$i+1$ departures among the first $\lfloor u/2\rfloor$ are odd.
The initial progression has at least $3^d$ terms, giving the
bounded density of Section 2 at this shorter binary length.
A binomial lower tail proves (8).

In particular $t>b/10$ costs exponentially little over all
these $i$ by (8) at $u=b/10$. Also
$$
 \sum_{i<b/1000}\sup_a\sum_{t\le b/10}(1+t)M_i(t,a)\ll1.       \tag{9}
$$
For $t\le10(i+1)$ this follows from (6) with $A=3$. Above
that range use (8) at $u=t$ and sum first over $i<t$.

## 5. Comparing the paths for a fixed shift

Fix $t\le b/10$ and consider the inputs
$$
                 w=2^t y/q,\qquad x=u_k(2^t y)/q .
$$
Since $w$ starts with $t$ halvings, $F_b(w)=U_tF_b(y/q)$.
If the paths agree at some common shortcut date by $b$ with
the same odd count, then $F_b(w)=F_b(x)$. At that date there
have been at most $b$ odd departures. Even if the count is
already $b$, the common state specifies the odd site and its
date by removing any remaining twos.

On the support of $E_{i,t}$ we have $0<y/q\le3(3/2)^t$, by
iterating the largest branch. Split this interval at multiples
of $2^{-t}$, giving endpoints separate cells. There are
$O(3^t)$ cells. On each, $I=w-x$ is a fixed integer of size
$O(3^t)$, determined by $w-2<I<w$ and by its parity.

Fix that shift **before** restricting to a cell. On the full
progression of odd $y$ with $2^t y\equiv a\bmod3^h$, the step
of $w$ is $2^{t+1}/3^d$. Over a period of $2^{b-t-1}$ indices
its residues modulo $2^b$ run through all those of valuation
$t$. The left parity word therefore has prefix $0^t1$ followed
by fair bits.

Here are the pair estimates used from
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744 (b1), Steps 1 to 3]].
For left and right states $X,Y$ and odd count difference $j$
(left minus right), the pair coordinate is
$I'=3^{(-j)_+}X-3^{j_+}Y$. It starts at $I$. For left bit
$u$ the right bit is $v=(u+I')\bmod2$. Put $j'=j+u-v$ and
$c=(-j')_++u-(-j)_+=j'_++v-j_+\in\{0,1\}$. The next coordinate
is
$$
            (3^c I'+3^{(-j')_+}u-3^{j'_+}v)/2 .
$$
It is integral by the parity relation. Thus the transition
uses only $j,I'$ and the left bit. The same kernel applies to
rational inputs and defines the test
on the full binary period. Meeting with equal counts is
absorption at $(0,0)$.

With $G'=\sqrt{|I'|/(1+3^{|j|})}$, a fair step has conditional
mean of the next $G'$ at most $\kappa G'+1/\sqrt2$ for an
absolute $\kappa<1$. Failure to absorb in $m$ fair steps has
probability $O((1+|j|+G')/\sqrt{1+m})$. During the forced
prefix $|j|\le t+1$ and $G'\le\exp(O(t+1))$, since the slopes
of the normalized difference are at most $3/2$ and the
translations at most $1/2$. Spend $C(t+1)$ further fair steps,
rounded up, to make the expected $G'$ bounded. The count
difference still has size $O(1+t)$. Apply the absorption
estimate on the remaining steps. If the prefix and these
extra steps exceed $b/2$, the bound below follows from one
by enlarging the constant. In all cases the periodic indicator
of failure has mean $O((1+t)/\sqrt b)$.

The progression weights $W(y)=3^h|Q_k E_{i,t}(y)|$ have
supremum and variation $O(2^t3^{-d})$, by the word count of
Section 2 without the central restriction. Partial sums of a
centered periodic indicator have magnitude at most its period.
Thus summation by parts on each cell costs at most
$2^b(\operatorname{Var}W+2\sup W)$. Adding the mean term,
the weighted disagreement at $i,t,a$ is at most
$$
          O\left(\frac{1+t}{\sqrt b} M_i(t,a)+
                         2^b3^{-d}6^t\right).
$$
Only $i<t$ contribute and $(2/3)^{10}6<1$. Hence the second
term sums to exponentially little. By (9), the other term
sums to $O(b^{-1/2})$. Including the discarded ranges gives
$$
                 \sum_{i\ge0}\|D_{i+1}-LD_i\|_*\ll b^{-1/2}.
$$

Telescope (7) to compare $D_\ell$ with $L^\ell D_0$. The
contraction in Section 3 preserves this error bound for every
$\ell$. Under $L^\ell D_0$, conditional on every gap list, the
output residue is uniform, so it is independent of the list.
Given $R$ and this list, the initial residue was $2^{-H_\ell}R$
and the date has increased by $H_\ell$. Restricting the laws to
$R\equiv a\bmod3^h$ and multiplying by $3^h$ proves (1).

## 6. A deterministic prediction

For $r$ uniform on any one of the prescribed classes, compare
$2u_k(r)/q$ with $u_k(2r)/q$. Their difference is an odd
integer in $(-2,4)$, hence one of $-1,1,3$. The first input
runs in steps of $4/3^d$ over $3^d$ terms. Its residues modulo
$2^b$ have bounded density relative to uniform since each has
mass at most $4\cdot2^{-b}+3^{-d}$.

Test each of the three fixed shifts on the full period using
L13744 (b1), then bound their union before selecting the shift.
The first input has one extra leading halving. Therefore
$$
         \Pr(F_{k,b}(2r)\ne U_1 F_{k,b}(r))\ll b^{-1/2}.
$$
Multiplication by two permutes the classes, so for any integer
$j$ the corresponding failure probability with $2^j,U_j$ is
$O(|j|/\sqrt b)$ by a union bound in either direction.
Condition on $H_\ell=m$, start at $2^{-m}R$ and use $j=m-2\ell$.
The two predicted pairs, with time shifts $m$ and $2\ell$
respectively, agree except with probability $O(|m-2\ell|/\sqrt b)$.
Average using $\mathbb E|H_\ell-2\ell|\le\sqrt{2\ell}$.
Testing the graph of the deterministic prediction in (1)
proves (2). Continuing a common pair is deterministic, proving
the continuation assertion and (3).

## 7. The zero residue

For $0\le v\le j$, scaling the odd lift gives exactly
$$
              Z_j(3^v r)=S^v Z_{j-v}(r).
$$
In particular $Z_k(0)=1$. Given $R=0$, write $N=3^k V_\ell$
with $V_\ell$ uniform modulo $3^\ell$. The actual integer
site is $S^k Z_\ell(V_\ell)$. By
[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_proof|L13810, Section 3]],
the law of $Z_\ell(V_\ell)$ tends in first norm to $\nu$ with
$\nu(z)\asymp z^{-2}$ on positive odd integers. Replacing it by
$\nu$ costs $o(1)$ uniformly in $k$ by contraction under $S^k$.
Since $S(1)=1$, the events $S^k z\ne1$ decrease to $M$.
This proves (4).
