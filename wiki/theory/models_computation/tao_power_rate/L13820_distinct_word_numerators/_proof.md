---
name: theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_proof
desc: |
  Compare starts differing by powers of three.
  Count the distinct images of an interval of exponents
  and of a grid. The gap between those comparisons also
  bounds the missing counts.
tags: []
sources: []
created: 2026-12-13T03:14:02Z
updated: 2026-12-13T03:22:51Z
---

# theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_proof

[[theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_index|..]]

***

## 1. A random partition

Use $T$ on the 2-adic integers, choosing the branch by parity.
Let $X$ have independent fair binary digits. Prescribing the
first $n$ parities is equivalent to prescribing
$X=-3^{-q}P\bmod2^n$. Indeed the divisibility of $3^qX+P$
by $2^n$ forces each branch in turn by reduction modulo two
and division by two. Thus each parity word has probability
$2^{-n}$. For fixed $q$ the integer $P$ determines the
positions of its ones by successively reading the least
power of two and subtracting the corresponding term.

For each integer $a$ follow $3^a X$. Write $J_i$ for the odd
count through $i$ departures, and mark this path at time $i$
by its state and its adjusted count $p_a(i)=a+J_i(3^a X)$.
Equal marks stay equal. At time $n$ they partition the
indices $a$ into classes. This partition is stationary since
multiplication by three preserves the law of $X$.

For a finite index set $I$ write $Q_n(I)$ for the number of
classes meeting $I$. A mark with adjusted count $p$ and
numerator $P$ occurs precisely if $p\in I+A(P)$ and
$X=-3^{-p}P\bmod2^n$. The state is $(3^pX+P)/2^n$,
so different such pairs give different marks. Hence
$$
       \mathbb E Q_n(I)=2^{-n}\sum_{P\in\mathcal P_n}|I+A(P)|.
                                                               \tag{4}
$$
If $X$ itself has word with count $q$ and numerator $P$,
the class of zero is $q-A(P)$. Every class has diameter
at most $n$ and
$$
 \rho_n:=\Pr(0\text{ is the maximum of its class})
                      =2^{-n}|\mathcal P_n| .                  \tag{5}
$$
In fact each numerator gives exactly one word with least count.

## 2. Two paths

Start paths at $3^d X+b,X$ with $b,d$ integers and $d\ge0$.
Add $d$ to the first count. Suppose $d/\sqrt n\to v\ge0$
and $|b|/3^d\le n^C$ for some fixed $C$. Write $\zeta$ for
the first time the two marks agree. We show
$$
          \Pr(\zeta>n)\longrightarrow
          \operatorname{erf}(v)=\frac{2}{\sqrt\pi}
                                  \int_0^v e^{-u^2}\,du .      \tag{6}
$$
Except with probability tending to zero, if they still
differ, the first adjusted count exceeds the second by
more than any prescribed $o(\sqrt n)$.

At time $i$ write $D_i$ for the signed difference of adjusted
counts and $g=|D_i|$. The path of larger adjusted count
has state $3^gY+B$ where $Y$ is the other state and $B$ is
an integer. Indeed the common input cancels and the rational
difference has denominator a power of two while being 2-adically
integral. Break a tie by the original order. Given the first
$i$ low bits of $X$, $Y$ has fresh fair bits since the slope
on the remaining bits is odd. The two parities differ precisely
for $B$ odd. Thus $D_i$ stays fixed or makes a fair unit step,
with the choice to move known before the fresh bit. By
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
the conditional probability of remaining distinct after $m$
more steps is
$$
             \ll(1+g+\sqrt{|B|/3^g})/\sqrt m.                  \tag{7}
$$

For a path write its state as $3^p2^{-i}X+w$ with the
appropriate adjusted count $p$. Its offset $w$ takes the
affine update of its next bit, so
$$
 \mathbb E(\sqrt{|w'|}\mid\text{past})\le
          \alpha\sqrt{|w|}+1,\qquad
          \alpha=(1+\sqrt3)/(2\sqrt2)<1.
$$
By time $i_0=\lceil n^{3/4}\rceil$ the expected square
roots are bounded, since $\ln(2+|b|)=O(\sqrt n+\ln n)$.
As $|B|/3^g$ is at most the sum of both absolute offsets,
the expected square root of this ratio is also bounded.
For $v=0$ apply (7) at $i_0$ using
$\mathbb E|D_{i_0}|\le d+\sqrt{i_0}=o(\sqrt n)$.

### Counting the moves

Now let $v>0$. Stop at the first time $\sigma$ with
$D_i\le\lfloor n^{1/8}\rfloor$. Before that stop and
through time $n$, the number of moves up to $i$ is
$i/2+o_{\Pr}(n)$ uniformly in $i$. We give the details.

With probability tending to one, at every time
$i_0\le i\le n$ one has $g\le n^{2/3}$, each path has
made at least $g$ odd departures, and $|B|/3^g\le n^{10}$.
This uses the individual binomial tails, the square root
bounds and a union bound. Consider such a time before
$\sigma$, so $g>n^{1/8}$. Fix the value of $g$, the
identity of the larger path and $z=\lfloor B/3^g\rfloor$.
For $0\le u<3^g$ the probability of this configuration
with $B=3^g z+u$ is at most
$$
       \mu_g(u)=\Pr\left(\sum_{a=1}^g 3^{a-1}2^{-H_a}
                                      \equiv u\bmod 3^g\right),
$$
where $H_a$ are partial sums of independent positive gaps
of probabilities $2^{-j}$ at $j\ge1$. Indeed read the
larger path's parities backwards, extending by independent
bits if necessary. Its actual odd count $J_i$ is at least
$g$ on this event. Its last $g$ ones have reverse positions
$i-H_a$ in the original word. Their contributions give
$w_{\rm large}\equiv\sum_{a=1}^g3^{a-1}2^{-H_a}\bmod 3^g$.
The earlier contributions and the initial offset multiplied
by $3^{J_i}2^{-i}$ vanish modulo $3^g$. The offset
of the smaller path has denominator a power of two and is
multiplied by $3^g$. The claimed bound is unconditional.
No conditional independence of the reversed bits is needed.

Set $k=\lceil(\ln n)^2\rceil$. Under the comparison law
$u\sim\mu_g$, the integer $3^gz+u$ modulo $2^k$ is uniform
up to total variation $O_A(n^{-A})$ for every fixed $A$.
Indeed [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756(E3)]]
allows replacement of the ternary digits above the first
$\lfloor\sqrt g\rfloor$ by independent fair trits to this
accuracy. For each lower residue the remaining progression
costs at most $2^k3^{\lfloor\sqrt g\rfloor-g}$ by coprimality.

For uniform $B\bmod2^k$ independent of the fresh bits
of $Y$, the two states modulo $2^k$ are independent
uniform residues, so the next two parity words are
independent and fair. Let $E_u$ be the event at time $i$
of the fixed configuration above with $B=3^gz+u$. Write
$F$ for the event that the number of disagreements in the
next $k$ steps falls outside $k(1/2\pm\epsilon)$, and $r(B)$
for its probability with fresh $Y$. Then
$$
 \sum_u\Pr(E_u\cap F)=\sum_u\Pr(E_u)r(3^gz+u)
 \le\sum_u\mu_g(u)r(3^gz+u)
 \le 2e^{-2\epsilon^2 k}+O_A(n^{-A}).
$$
Sum over the polynomially
many times and configurations. Tile up to $\min(n,\sigma)$
by such blocks, discarding at most $i_0+k$ positions.
Taking any fixed $\epsilon>0$ proves the assertion about moves.

### Reaching the boundary

The successive moving signs are independent and fair,
continuing by fresh signs after stopping. This follows by
revealing each next sign only when a step is called for.
The probability of a threshold hit before $i_0$ tends to
zero by the martingale maximal inequality. At a hit between
$i_0$ and $n$ we may discard the event $|B|/3^g>n^{10}$
at cost $o(1)$. Restart with the smaller state as variable,
the other as $3^gY+B$. Here $g=\lfloor n^{1/8}\rfloor$.
After $\lceil n^{1/4}\rceil$ steps the offset square root
expectations are bounded by the contraction, since now
$\ln(2+|B|)=O(n^{1/8}+\ln n)$. The gap is at most
$g+\lceil n^{1/4}\rceil$. Thus by (7) the probability of
surviving another $\lceil n^{3/4}\rceil$ steps is $o(1)$.

For a fixed $0<t\le1$, the probability of avoiding the
threshold through $\lfloor nt\rfloor$ shortcuts is squeezed,
up to $o(1)$, between the corresponding simple symmetric walk
probabilities for $\lfloor n(t/2\pm\epsilon)\rfloor$ moves,
for any $0<\epsilon<t/2$. Indeed at a hit the walk has used
at most the larger number of moves, and on survival at least
the smaller number, except on the move count error event.
By reflection and the binomial central limit theorem, the
survival probability for $\lfloor un\rfloor$ moves tends to
$2\Phi(v/\sqrt u)-1$, with $\Phi$ the standard normal
distribution function. Let $\epsilon\downarrow0$. The limit
is continuous in $t$, so the last $o(n)$ steps carry
vanishing probability of a first hit. The preceding restart
now proves (6). On survival the difference is positive
except with vanishing probability. Its chance of lying
within $o(\sqrt n)$ of zero tends to zero too. Compare the
moving walk at its actual number of steps with its value
at $\lfloor n/2\rfloor$. On survival the difference is
$o_{\Pr}(\sqrt n)$ by the maximal inequality on the two
adjacent intervals of length $\epsilon n$ and then
$\epsilon\downarrow0$. The fixed-time binomial limit has no
atom at zero. Throughout, statements on survival bound
joint probabilities.

## 3. Many paths

Let $I=[0,L]\cap\mathbb Z$ with $L=\lfloor A\sqrt n\rfloor$
for fixed $A>0$. Write $Q_i=Q_i(I)$, $S_i$ for the sum of
$\sqrt{|w|}$ over one representative per class and $D_i^*$
for the range of adjusted counts. We show
$$
                \limsup_n\mathbb E Q_n\le1+2A/\sqrt\pi.        \tag{8}
$$

By [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_proof|L13804 proof (4)]],
over $m$ further steps the conditional expectations satisfy
$$
 \begin{aligned}
   \mathbb E(S_{i+m}\mid\text{past})&\le\alpha^m S_i+O(Q_i),\\
   \mathbb E(Q_{i+m}\mid\text{past})&\le
                        1+O((Q_i+S_i+D_i^*)/\sqrt m).
 \end{aligned}
$$
The first bound sums the offset contraction. The second
sorts by adjusted count and sums (7) for successive pairs.
Since $S_0=0$, $\mathbb E Q_i\le1+O_A(\sqrt{n/i})$ for
$i\ge1$. At $h=\lfloor\eta n\rfloor$, $0<\eta<1/2$,
we get $\mathbb E(S_h+Q_h)=O_{A,\eta}(1)$ by restarting
the first inequality halfway to $h$.

To bound the largest absolute deviation of any odd count
from $h/2$, pay one for the first step. Over
$[i,\min(2i,h)]$ for dyadic $i<h$, take the largest absolute
centered increment among the $Q_i$ representatives. Given the
past, the individual binomial tails and a union bound give
expected maximum $O(\sqrt{i\ln(2Q_i)})$. Thus
$$
         \mathbb E D_h^*\le L+O_A(\sqrt h+n^{1/4}h^{1/4})
$$
by summing over the dyadic intervals using $\ln(2Q_i)\ll Q_i$.

Sort at time $h$ by adjusted count. For each successive
pair at gap $d$ with offsets $w,w'$, the new intercept
is $B=w'-3^dw$. When $|B|/3^d\le n^2$, (6) bounds the
conditional probability of remaining distinct by
$$
                 \frac{2d}{\sqrt{\pi(n-h)}}+\epsilon
$$
for any fixed $\epsilon>0$ and all large $n$. This is
uniform for $d\le\sqrt{n-h}$ by passing to subsequences
on which $d/\sqrt{n-h}$ converges, using $n^2\le(n-h)^3$
and $\operatorname{erf}(v)\le2v/\sqrt\pi$. For larger
gaps the bound is trivial. The expected number
of pairs violating the intercept condition is
$O(\mathbb E S_h/n)$. The final number of classes is at most
one plus the number of successive pairs remaining distinct.
Sum the gaps to $D_h^*$ and let $n\to\infty$, then
$\epsilon\downarrow0$, then $\eta\downarrow0$. This gives (8).

## 4. Recovering the distinct count

Equation (4) gives $\mathbb E Q_n\ge1+L\rho_n$ since
$|I+A(P)|\ge L+M$ and $\sum_P M=2^n$. Thus (8) gives
$\limsup\sqrt n\,\rho_n\le2/\sqrt\pi$.

Take $d=\lfloor a\sqrt n\rfloor$ for fixed $a>0$.
The chance that zero is the maximum of its class on
$d\mathbb Z$ tends to $\operatorname{erf}(a)$. Indeed
by (6) this holds against the next grid point alone. On
any fixed finite list of subsequent grid points, adjusted
counts preserve order except with probability $o(1)$,
and a tie there implies agreement up to the same error.
Thus meeting any of these points forces agreement with
the first, apart from that error. For the farther points
$jd$ the chance of meeting zero is at most
$\exp(-(jd)^2/(2n))$ by the martingale bound on the signed
difference. This tail is summable uniformly for large $n$.

Each class maximum on the grid from zero through $H$
maps injectively to a full class maximum from zero through
$H+n$. Take expectations using stationarity and let
$H\to\infty$ with $n$ fixed. It follows that
$\liminf\sqrt n\,\rho_n\ge\operatorname{erf}(a)/a$.
Let $a\downarrow0$ to prove (1).

## 5. Holes and multiplicities

For consecutive elements of $A(P)$ let $g$ denote the
number of omitted integers between them. Put
$H_P(d)=\sum_g\min(d,g)$ over all such gaps. For integral
$L\ge0$,
$$
              |[0,L]+A(P)|=M+L+H_P(L)
$$
with integer intervals. By (1), (4) and (8) we get
$2^{-n}\sum_P H_P(L)\to0$ when $L=\lfloor A\sqrt n\rfloor$
for any fixed $A>0$. As $H_P(L)\ge\min(L,\sum_g g)$,
this proves (3).

For $d=\lfloor a\sqrt n\rfloor$, the number of pairs in
$A(P)$ differing by $d$ in increasing order differs from
$(M-d)_+$ by at most $H_P(d)$. For the lower bound, each
of the first $(M-d)_+$ elements can move up by $d$ without
passing the maximum. If it lands in a gap it lands among
its first $d$ places. For the upper bound, in the last $d$
integer positions through the maximum there are at least
$\min(M,d)-H_P(d)$ elements unable to move up by $d$.
Indeed these positions either contain all $M$ elements
or intersect each gap in at most $\min(d,g)$ places and
never pass below the minimum. The case $d=0$ counts every
element.

By the class formula at zero, this pair count summed over
$P$ and divided by $2^n$ is the probability of agreement
between zero and $d$. Hence by (6) and the hole bound,
for uniform distinct $P$,
$$
    \mathbb E (M/\sqrt n-a)_+
         \ \longrightarrow\ \frac{\sqrt\pi}{2}
                                  (1-\operatorname{erf}(a)).
$$
The rounding error in $a$ is at most $1/\sqrt n$.
Take difference quotients from the left and right at
$a>0$ to squeeze the tail probability between the
negatives of the two limiting slopes as the spacing
decreases to zero. This gives (2), immediate also at zero.
