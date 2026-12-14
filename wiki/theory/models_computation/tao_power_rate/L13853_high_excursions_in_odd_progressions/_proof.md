---
name: theory/models_computation/tao_power_rate/L13853_high_excursions_in_odd_progressions/_proof
desc: |
  Separate frequencies by ternary digits. A window
  with little cancellation restricts the preceding
  digits. Sumset growth gives two large sets of
  binary indices. Couple their bits to request the
  last parities.
tags: []
sources: []
created: 2026-12-13T23:53:34Z
updated: 2026-12-13T23:53:34Z
---

# theory/models_computation/tao_power_rate/L13853_high_excursions_in_odd_progressions/_proof

[[theory/models_computation/tao_power_rate/L13853_high_excursions_in_odd_progressions/_index|..]]

***

Use the notation of the statement and binary logs
except for $\ln$. Brackets give least nonnegative
residues, inverting denominators prime to the modulus.
We first make two lists of even departures vary
independently. The sumset estimate needed to pass from
several copies of a list to one is proved in Section 4.

## 1. The progression index

Adding $2^h z$ to a start preserves its first $h$
parities and adds $3^{h-m}z$ to its image at time $h$,
where $m$ is the number of even departures. This follows
by induction on the steps. The two lifts of a residue
modulo $2^h$ thus give opposite next parities. Induction
from $h=0$ gives a bijection between residues and words.

Let $j_i$ count the odds before even departure number
$i$, numbering from zero. At an odd step the shifted
variable $x+1$ is multiplied by $3/2$. At an even step
it is halved and $1/2$ is added. Rescaling each addition
at position $i+j_i$ gives
$$
 \frac{2^h(T^h x+1)}{3^{h-m}}
     =x+1+\sum_{i<m}2^i(2/3)^{j_i}.                          \tag{5}
$$
For $x=b+Wq_*$ a prescribed word determines a unique
$0\le q_*<2^h$ since $W$ is odd. On $\mathbb R/\mathbb Z$,
reducing (5) modulo $2^h$ gives
$$
 \frac{q_*}{2^h}
   =\frac{[-(b+1)/W]_{2^h}}{2^h}+\sum_{i<m}2^i u_{j_i},
 \qquad u_j=\frac{[-2^j/(3^jW)]_{2^h}}{2^h}.                 \tag{6}
$$

Put $Q=2^L$. Let $F(A)$ count the cells $[a/Q,(a+1)/Q)$
meeting a set $A$ on the circle. When $h=N+L$, the cell
of $q_*/2^h$ gives the $L$ bits discarded on reducing
$q_*$ modulo $2^N$.

**Two lists.** Fix $0<\eta,\delta<1$. For large $L$,
$h\ge C L$ with $C$ sufficiently large in terms of
$\eta,\delta$, and every positive odd $W$, there are
two families of lists on $I_1=[0,\ell)$ and
$I_2=[\ell,2\ell)$ with $2\ell\le\eta L$. Every pair
concatenates to give
$$
                 0\le j_0<\cdots<j_{2\ell-1}<h-2L .
$$
For each family the set of sums $\sum_{i\in I_g}2^i u_{j_i}$
meets at least $2^{(1-\delta)L}$ cells. We prove this
in Sections 2 through 5.

## 2. Distinguishing frequencies

Suppose $i_0$ even departures precede a stage. We seek
an interval $[R,R+M)$ of possible counts of earlier
odds, with $M\ge2L$. For $1\le k<Q$ put
$$
 D=h-R-i_0,\qquad x_k=[-k/(3^RW)]_{2^D}.
$$
Start at $R_*\ge0$ with $D_*=h-R_*-i_0\ge100L$.
For some $R_*\le R\le R_*+\lceil2D_*/3\rceil$ the
$x_k$ are distinct modulo $3^M$.

Indeed at each failure choose a colliding pair. Its
differences $k_R,n_R$ of frequencies and representatives
in the same order satisfy
$$
 0<|k_R|<Q,\quad 0<|n_R|<2^D,\quad
 3^M\mid n_R,\quad 3^RW n_R\equiv-k_R\pmod{2^D}.
$$
Here $D>L$ throughout the search. At consecutive
failures $k_{R+1}n_R-3k_Rn_{R+1}$ is divisible by
$2^{D-1}3^M$ and smaller in magnitude than
$5Q\,2^{D-1}$. Thus it vanishes for $L\ge2$.
If every choice fails, with $d'=\lceil2D_*/3\rceil$,
$$
 2^{D_*}>\left|\frac{n_{R_*}}{k_{R_*}}\right|
   =3^{d'}\left|\frac{n_{R_*+d'}}{k_{R_*+d'}}\right|
   >3^{M+d'}/Q ,
$$
impossible since $3^{2/3}>2$.

## 3. A bad window restricts the preceding digits

Fix $0<\sigma,\rho<1$ and $\lambda=\sigma/(4\theta)$.
Choose $s$ sufficiently large, then fix integers $B\ge2$
and $P>0$ with $s\mid B$ and $2\cdot3^{2s-1}\mid P$.
Take $n=\lceil2L/B\rceil$, $M=nB$ and $R$ as in
Section 2. Partition $[0,M)$ into blocks of length
$B$ and each block into windows $V$ of length $s$.
Write $e(y)=\exp(2\pi\mathrm i y)$ and put
$$
 \begin{aligned}
 z_{j,t}&=k\,2^{i_0+\lfloor j/B\rfloor+t}u_{R+j},\\
 f_k(V,t)&=\left|s^{-1}\sum_{j\in V}e(z_{j,t})\right|
                          \qquad(0\le t<P).
 \end{aligned}
$$
Call $V$ good for $k$ if $\mathbb E_t f_k(V,t)\le\rho$
for uniform $t$. We claim that all but at most
$2^{\sigma L}$ frequencies have at least $\lambda M/s$
good windows for large $L$.

The $M$ trits of $c=[2^{-D}x_k]_{3^M}$ determine $k$.
With $a_j=j+\lfloor j/B\rfloor$ we have
$$
 z_{j,t}=\frac{2^{a_j+t}}{3^j}
                 \left(\frac{x_k}{2^D}-c\right)\pmod1.       \tag{7}
$$
Indeed $(x_k-2^D c)/3^j$ is an integer representing
$-k/(3^{R+j}W)$ modulo $2^D$. Dropping $x_k/2^D$
changes each character by at most
$2\pi\,2^P(2\sqrt 2/3)^j$, hence by at most $\rho/2$
outside a bounded initial set of windows.

For a later window $V=[p+s,p+2s)$, $p\ge0$, fix the low trits
$c_0=[c]_{3^p}$. For each choice of the next $s$ trits
admitting **any** completion making $V$ bad, choose one
such completion $c=c_0+3^pu$. The resulting $m$ values
of $u$ are distinct modulo $3^s$. Suppose $m>0$ and
average uniformly over them, independently of $t$.

For $i<j$ in $V$, after dropping the real term in (7),
the character of the phase difference at $j,i$ is a
unit complex factor independent of $u$ times
$$
 e(2^t A u/q),\qquad
 A=2^{a_i}3^{j-i}-2^{a_j},\quad q=3^{j-p}.
$$
Here $3\nmid A$ and $3^s\mid q\mid3^{2s}$. Successive
cubing gives $v_3(4^{3^v}-1)=v+1$ for $v\ge0$.
Thus two has order $2q/3$ modulo $q$ and $2^t A$
is uniform on the units. Orthogonality gives
$$
 \mathbb E_t|\mathbb E_u e(2^tAu/q)|^2
 \le\frac{3}{2q}\sum_{v\bmod q}|\mathbb E_u e(vu/q)|^2
 =\frac{3}{2m}.
$$
For each completion the truncated window average has
mean modulus over $t$ above $\rho/2$. Its mean square
over $u,t$ is therefore at least $\rho^2/4$ and at
most $1/s+\sqrt{3/(2m)}$ by Cauchy–Schwarz on each
off-diagonal term. For $s\ge8/\rho^2$ this gives
$m\le H=\lceil128/\rho^4\rceil$.

For a frequency with too few good windows record their
locations in $M/s$ bits. Count the trit strings from
low to high in groups of $s$. Whenever the **next**
window is bad and past the initial exceptions, the
current group has at most $H$ choices. Allow all $3^s$
otherwise, including for the last group. The log count
is at most
$$
       (1+\log H)M/s+\theta\lambda M+O_{s,P,\rho}(1).
$$
Choose $s$ with $(1+\log H)/s<\sigma/8$. Since
$M=2L+O(B)$ this is below $\sigma L$ for large $L$,
as claimed.

## 4. Sumsets of cells

For nonempty finite $A,G$ on the circle let $PG$
denote the sum of $P$ copies of $G$. Then
$$
 F(PG)\le P F(A)\left(\frac{2F(A+G)}{F(A)}\right)^P.         \tag{8}
$$
Indeed write $A',G'$ for the occupied indices modulo
$Q$. The sum of $P$ fractional parts has at most $P$
possible carries. Hence $F(PG)\le P|PG'|$. Each index
in $A'+G'$ lies in the indices of $A+G$ or one below,
so $|A'+G'|\le2F(A+G)$.

We give the abelian argument of G. Petridis,
[New proofs of Plünnecke-type estimates for product sets in groups](https://doi.org/10.1007/s00493-012-2818-5),
*Combinatorica* **32** (2012), 721–733. See Proposition 2.1
and Theorem 3.1 in [arXiv:1101.3507v3](https://arxiv.org/abs/1101.3507v3).
Choose nonempty $X\subseteq A'$
minimizing $\alpha=|X+G'|/|X|$. For any finite $Y$
add the translates $X+y$, $y\in Y$, one by one.
If $U\subseteq X$ gives the new points at $y$, then
$(X\setminus U)+G'+y$ is already covered by the earlier
translates of $X+G'$. The increase for these translates
is at most
$$
       |X+G'|-|(X\setminus U)+G'|\le\alpha|U|.
$$
Summing gives $|X+G'+Y|\le\alpha|X+Y|$. Iterating,
$|PG'|\le|X+PG'|\le\alpha^P|X|$. Now use
$\alpha\le|A'+G'|/|A'|$ to get (8).

## 5. Building the lists

Put $\sigma=\delta/4$, $\lambda=\sigma/(4\theta)$,
$u=\ln(4/\delta)$. Choose an integer $a>8(u+1)/\eta$
and $0<\rho<1$ with $\exp(1)\rho^\lambda\le2^{-a}$.
Choose $s$ as in Section 3 divisible by $a$, then $P$
divisible by both $s/a$ and $2\cdot3^{2s-1}$. Set
$$
 B=aP,\quad n=\lceil2L/B\rceil,\quad M=nB,\quad
 d=\lceil uP\rceil .
$$
Only $n,M$ vary with $L$. Each family uses $d$ stages.

**One stage.** With $i_0$ earlier evens, take $R$ as
in Section 2. Reserve $P$ counts immediately to each
side of $[R,R+M)$. For a shift $0\le t<P$ take the
first $t$ counts in the left reserve, one count $R+j$
with $j$ chosen freely in each successive block of
length $B$, then the first $P-1-t$ in the right reserve.
All lists have length $n+P-1$. Let $G$ be their set
of sums as in (6) with $i$ starting at $i_0$. The
weight at $R+j$ is $2^{i_0+t+\lfloor j/B\rfloor}$.

**All shifts.** Form a random sum $Z$ in $PG$ with
one list per shift. In each block give each window
$s/a$ slots, hence $P$ slots in all. Assign the shifts
to these by a uniform permutation independently for
each block. Given the assignments choose the count in
each slot independently and uniformly in its window.

The conditional Fourier coefficient at $k$ has modulus
equal to the product of the $J=nP=M/a$ factors
$f_k(V,t)$, since the reserves only translate the sum.
To average this product first assign shifts independently
and uniformly to slots. Outside the exceptional set in
Section 3 at least $\lambda J$ slots are in good windows,
giving expected product at most $\rho^{\lambda J}$.
Conditioning on permutations costs at most
$(P^P/P!)^n\le\exp(J)$ since the product is nonnegative.
Thus
$$
 |\mathbb E e(kZ)|\le\exp(J)\rho^{\lambda J}
                   \le 2^{-M}\le Q^{-2}.
$$

The Fejér kernel
$$
 Q^{-1}\left|\sum_{j=0}^{Q-1}e(jy)\right|^2
       =\sum_{|k|<Q}(1-|k|/Q)e(ky)
$$
is at least $4Q/\pi^2$ for $|y|\le1/(2Q)$ by the
sine formula. Center it on any cell. Its expectation
at $Z$ is at most $1+2\cdot2^{\sigma L}+2/Q$ by
including both signs of the exceptional frequencies.
Each cell therefore has mass $O(2^{-(1-\sigma)L})$,
giving $\log F(PG)\ge(1-\sigma)L-O(1)$.

**One list per stage.** Start each family with $A=\{0\}$
and replace $A$ by $A+G$ at each stage. For
$\Delta(A)=L-\log F(A)$, (8) now gives
$$
 \Delta(A+G)\le(1-1/P)\Delta(A)+\sigma L/P+O_P(1).
$$
After $d$ stages the deficit is at most
$(\exp(-u)+\sigma)L+O_{P,d}(1)<\delta L$ for large $L$.
Thus only one list per stage enters the word.

Start the first search at $R_*=P$, $i_0=0$. After
each stage put $R_*=R+M+2P$ and increase $i_0$ by
$n+P-1$, continuing across the two families. This keeps
the counts in order and preserves the powers of two
in the second family. When $D_*\ge100L$ the next
value is at least $D_*/3-M-3P-n\ge D_*/4$ for large
$L$. Taking $C=4^{2d+5}$ leaves $D_*\ge100L$ even
after all $2d$ stages, so the counts are below $h-2L$.
Finally
$$
 2\ell=2d(n+P-1)\le4(u+1)L/a+O_{P,d}(1)<\eta L.
$$
This proves the two-list assertion.

## 6. Coupling the last parities

Take $\eta=1/(8r)$, $\delta=1/(256r^2)$ and $h=N+L$.
Use the two families with $C,L_0$ sufficiently large.
For each pair form a reference word with even departures
at $j_i+i$ and odds elsewhere. All $m=2\ell$ evens
occur before $N$ since $j_i<h-2L$ and $m<L$.

Add the constant in (6) to the first family of sums.
This loses at most a factor two in $F$ since a cell
translates across at most two cells. Keep one list
per occupied cell in each family. Write the summands
as $(a+y)/Q,(d+z)/Q$ with cell indices $a,d$ and
$0\le y,z<1$. If the medians of $y,z$ sum to less
than one, keep both lower halves, including ties.
Otherwise keep both upper halves. Then
$\kappa=\lfloor y+z\rfloor$ is fixed, each index set
has size at least $2^{(1-\delta)L-2}$, and
$$
            \lfloor q_*/2^N\rfloor\equiv a+d+\kappa\pmod Q .
$$

Take $q=[q_*]_{2^N}$. The first $N$ parities persist.
The final $L$ odds of the reference word imply
$Q\mid T^N(b+Wq_*)+1$ by (5) on those steps. Thus
$$
 T^N(b+Wq)+1\equiv-3^{N-m}W(a+d+\kappa)\pmod Q.              \tag{9}
$$
Read the indices from the lowest bit up. Given the
lower $i$ bits of both, changing the parity of the sum
of the next two bits changes (9) by $2^i$ modulo
$2^{i+1}$. By Section 1 this flips the next departure.
Hence the letter $v_i$ requests equality or inequality
of these bits, even after earlier errors.

Give each index set its uniform law. For either index
write $p_i$ for the conditional probability of one at
bit $i$ given its own lower bits. With binary entropy
$H(p)=-p\log p-(1-p)\log(1-p)$ extended by continuity,
$$
 \sum_{i<L}\mathbb E(1-H(p_i))\le\delta L+2,\qquad
 1-H(p)\ge 2(p-1/2)^2/\ln 2.
$$
The first follows by factoring each string probability
into conditional probabilities and averaging its negative
log. The second follows by twice differentiating.

At each bit with conditional probabilities $p,p'$ draw
a fresh uniform $U$ on $[0,1]$. Use $[U<p]$ for the
first bit. For the second use $[U<p']$ for equality and
$[U\ge1-p']$ for inequality, with brackets here denoting
indicators. Given both pasts the two probabilities of
one are still $p,p'$, preserving both marginal laws.
The error probability is $|p-p'|$ or $|p+p'-1|$,
at most $|p-1/2|+|p'-1/2|$. Cauchy–Schwarz bounds the
expected late errors by
$$
         \sqrt{2L(\delta L+2)\ln2}\le L/(4r)
$$
for large $L$. At least half the mass has at most
$L/(2r)$ late errors. Including $m\le L/(8r)$ early
evens gives at most $\lfloor L/r\rfloor$ errors.
The first $N$ parities recover both ordered lists and
hence their indices. Distinct pairs thus give distinct
$q$. The first marginal alone gives at least
$2^{(1-\delta)L-3}\ge2^{L-\lceil L/r\rceil}$ successful
starts for large $L$, proving (1).

## 7. Counting short prescriptions

For $K=\lfloor L/r\rfloor$, the first $N$ parities give
$$
 A\le\sum_{j=0}^K\binom Nj\le(\exp(1)N/K)^K
$$
by the binomial theorem at $K/N$. Fix an integer $r'>r$
and put $p=\lfloor N/2\rfloor$, $k=K-\lfloor L/r'\rfloor$.
Each prefix of length $p$ with $k$ zeros selects one
class of indices modulo $2^p$. After $p$ steps its
$2^{N-p}$ terms form a progression of odd step
$3^{p-k}W$. Since $(N-p)/L\to\infty$, (1) at $r'$
gives a continuation within the remaining error budget
for every prefix. Thus $A\ge\binom pk\ge(p/k)^k$.
The lower limit of $\log A/(K\log(N/K))$ is at least
$1-r/r'$. Let $r'\to\infty$ to obtain (2) uniformly.

## 8. Heights at a common time

Take $r=4$, $v=1^L$, $L=\lfloor N/C\rfloor$.
By (1) at least $2^{\lfloor3L/4\rfloor}$ starts have
at least $N+3L/4$ odd departures. Put $\beta=\theta-1$
and $E=3\theta/4-1>0$. The branch multipliers give
$$
              \log(T^{N+L}x/x)\ge\beta N+EL .
$$
For $b=2^N$, $W=1$, we have $\log x<N+1$.
Any fixed $0<c<E/C$ gives both bounds in (3)
for large $N$ since $E<3/4$.

For (4) take $\gamma=E/(32C)$ and put
$$
 D=\log X,\quad H=\lfloor(1-3\gamma)D\rfloor,\quad
 N=\lfloor D/2\rfloor,\quad L=\lfloor N/C\rfloor,\quad h=H+L .
$$
Order the progression increasingly. Its step $2^uW$,
$W$ odd, is at most $X/(X^{1-3\gamma}-1)\le2X^{3\gamma}$,
so $u\le3\gamma D+1$. After $u$ steps its first $2^H$
terms have odd step $W'=3^jW$, where $j$ is the common
odd count. Put $w=H-u-N\ge D/4$ for large $X$. Keep
the one class of indices modulo $2^w$ giving $w$ odds.
After these steps there are $2^{H-w}=2^{N+u}$ terms
with step $3^wW'$.

Apply (1) to the first $2^N$ of these terms. Since
$u+w+N+L=h$ and $EL=16\gamma D+O(1)$, the
corresponding original starts satisfy
$$
 \begin{aligned}
 \log(T^h x/x)&\ge -u+\beta(w+N)+EL\\
 &\ge\beta D+\big(16-3(2\theta-1)\big)\gamma D-O(1).
 \end{aligned}
$$
The coefficient of $\gamma D$ exceeds one and
$\log x\le D+1$. Keep a most frequent number $m$ of
evens in the **last** $N+L$ steps. This leaves at least
$2^{\lfloor3L/4\rfloor}/(L+1)>X^\gamma$ starts since
$3/(8C)>\gamma$. In (5) on these steps the additive
sum lies in $[0,2^m)$ with $2^m\le2^{L/4}<3^w$.
The inputs differ by at least $3^w$, so equal outputs
are impossible. Finally the interval and class in
the statement give at least $X^{1-2\gamma}-1$ terms,
enough for (4).
