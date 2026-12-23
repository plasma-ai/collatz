---
name: theory/models_computation/tao_power_rate/L14390_late_integer_mergers/_proof
desc: |
  Draw a uniform sibling. A short block gives few choices of the
  integer displacement. Test each on a longer suffix. A bound on
  agreement lengths suffices for one constant. The Subspace Theorem
  rules out bounded logarithmic cost per window for every constant.
tags: []
sources: []
created: 2026-12-23T02:36:00Z
updated: 2026-12-23T02:36:00Z
---

# theory/models_computation/tao_power_rate/L14390_late_integer_mergers/_proof

***

Use the words, displacements and $F(n)$ of
[[theory/models_computation/tao_power_rate/L14390_late_integer_mergers/_index|the statement]].
Write $\log$ for $\log_2$. Constants are uniform in the indicated
bias $q$. The positive constants $c,C$ may change between bounds.

## 1. Sampling a sibling

Iterating the shortcut gives the affine law on the card.
Each word selects one source residue modulo $2^l$. Adding $2^t$
to a source keeps its first $t$ letters and adds the odd integer
$3^{J_t}$ to the state at $t$, so each next letter selects one
lift. Adding $2^l$ advances the terminal by $3^j$. Thus all
siblings can use the same sufficiently large positive terminal
$z$ with $2^l z\equiv C_w\pmod{3^j}$. Subtraction gives the
signed source differences in $S_l$. Distinct siblings give
distinct differences since a source determines its word.
For a suffix $u$ of count $a$,
$$
                    C_{wu}=3^a C_w+2^l C_u.
$$
Appending or cancelling the same suffix preserves both the
sibling relation and the difference. This proves nesting.

Draw $X$ of length $2n$ with the product law and $Y$ uniformly
among its siblings, including $X$. Each marginal has the product
law since words in one class have equal probability. Fix one
sufficiently large terminal for each class before sampling and
realize both words at that terminal. Write $X_t,Y_t$ for the
states and put
$$
 D_t=J_t(Y)-J_t(X),\qquad B_t=Y_t-X_t .
$$
A meeting means $D_t=B_t=0$ and persists. Hence meeting by $n$
requires identical suffixes from $n$. Conversely, if the suffixes
agree, their affine law is injective and their terminal is the
same, so the states at $n$ agree. The counts there also agree.
By cancellation the choices of $Y$ meeting by $n$ are exactly
the $K_n$ siblings of the first $n$ letters of $X$ followed by
its own suffix. Thus for the event $E$ of a first meeting in
$(n,2n]$,
$$
            \Pr(E)=\mathbb E_q[1-K_n/K_{2n}].                  \tag{1}
$$

Consider a fixed block $[t,t+l)$ of the pair and a fixed value
$b$ of $B_t$. Its left source residue $x\bmod 2^l$ forces the
right residue $x+b$. Put $\mu_l(x)=q^j(1-q)^{l-j}$ for the
probability of the word from $x$. The probability of this pair
of block words is at most either marginal, hence at most
$$
                   \sqrt{\mu_l(x)\mu_l(x+b)}.                  \tag{2}
$$
Thus the sum of (2) over any collection of such pairs bounds
their probability with $B_t=b$. The estimate uses the original
marginals throughout, even when the event also requires $D_t=0$.

## 2. Displacements before the meeting

Fix $D>0$ and put $R=\lceil D n^{2/3}(\log n)^{1/3}\rceil$.
On each track require that every block of length $l$ and count
$j$ have $j\log 3-l\ge-R/3$. The mean of this difference is
nonnegative since $q\ge\kappa$. A failure needs a downward
deviation of at least $a=R/(3\log 3)$ in $j$, of probability
at most $\exp(-2a^2/l)$. Indeed for one letter $e$ the function
$\ln\mathbb E\exp(\lambda(q-e))$ vanishes with its first
derivative at zero. Its second derivative is a Bernoulli
variance, at most $1/4$. Thus the exponential moment for the
sum is at most $\exp(l\lambda^2/8)$. Take $\lambda=4a/l$.
Summing over both tracks and $O(n^2)$ blocks costs
$O(\exp(-c' D^2 F(n)))$ for large $n$ at each fixed $D$,
with $c'>0$ independent of $D$.

At any $t$ with $D_t=0$ the remaining words $u,u'$ have equal
counts and the same terminal. Hence $B_t=h_u-h_{u'}$. Each
summand of $h_u$ is at most $2^{R/3}$ by the multiplier bound
on the prefix preceding that letter, and likewise for $u'$.
Thus $|B_t|\le 4n2^{R/3}\le2^R$ for large $n$. On $E$ this
integer is nonzero through $n$ whenever $D_t=0$. A run of $g$
matching letters from such a cut requires $2^g\mid B_t$ by the
source residue property, so $g\le R$.

## 3. The cost on a block

On any interval $I$ in the first $n$ letters charge one for each
position $t$ with $D_t\ne0$ or with different letters. Group
the remaining positions into maximal runs within $I$. Charge
$\log(1+g)$ for a run of length $g$. Denote the total by $W(I)$.
Keep the original $D_t$ when cutting an interval. Each cut raises
the sum of costs by between zero and $\log(1+n)$, since splitting
a run into lengths $a,b$ adds
$$
                      \log\frac{(1+a)(1+b)}{1+a+b}.
$$
In particular a subinterval never costs more than the whole,
by monotonicity of the charge for each run it meets.

If $D_t=0$ at the start of $I=[t,t+l)$, the gap within $I$ is
the difference of the two local counts. We use
[[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_proof|the description estimate (4) in the proof of L14389]]
at initial exponent zero and bias $q$. Let $M$ count mismatches
and $N$ departures at nonzero gap. For each run let $r$ be the
number of letters left in $I$ after it. The cost in L14389 is
$$
 U=M+N+\sum_{\text{runs}}\min\{r,\lceil 2\log(1+g)\rceil\}.
$$
For fixed $l$, pairs with $U\le u$ determine at most $2^{C(1+u)}$
different translations modulo $2^l$. At a fixed translation the
sum of (2) over pairs with $U\ge u$ is at most $C e^{-cu}$.
These estimates are uniform since the bias interval is compact
inside $(1/2,1)$.

We have $U\le3W(I)$ since each charged letter enters $M+N$
at most twice and $\log(1+g)\ge1$ on positive runs. The
zero-length runs allowed in L14389 add nothing.
Conversely, before the first run with
$r<\log(1+g)$, the summands of $U$ pay for the runs in full.
That first run and the remaining $r$ letters together cost at
most $2\log(1+n)$ in $W$. Therefore $W(I)\le U+2\log(1+n)$.
For $w\ge 8\log n$ we have $2\log(1+n)\le w/2$, so $W(I)\ge w$
requires $U\ge w/2$. With $C_0=8$ and a smaller $c$ we obtain
for $w\ge C_0\log n$
$$
 \Pr(D_t=0,\ B_t=b,\ W(I)\ge w)\le C e^{-cw}                 \tag{3}
$$
for each fixed $t,l,b$. This step drops the endpoint conditions
on the words after applying (2).

## 4. Recovering the displacement from a short block

At $t=0$ take $I=[0,n)$ in (3) and sum over the at most
$2^{R+1}+1$ integers with $|B_0|\le 2^R$. Apart from the
exception in section 2 and a further probability $O(e^{-cR})$,
$$
                         W([0,n))\le C_1 R
$$
for $C_1$ large enough in terms of the bias interval. Cut off
consecutive full blocks of length $4R$ in the first half of
this interval.
There are $\lfloor n/(8R)\rfloor$ of them. Splitting adds
$O((n/R)\log n)=o(R)$ to the sum of costs. Hence some block
costs at most $C_2 R^2/n=o(R)$. In its first $R$ positions
there is a cut $t$ with $D_t=0$, since each nonzero gap costs
one. The block $[t,t+2R)$ costs at most $C_2 R^2/n$.

For this length the description bound therefore leaves at most
$2^{C_3 R^2/n}$ possible residues of $B_t$ modulo $2^{2R}$.
Each has at most one lift to $[-2^R,2^R]$ for $R>1$. The list
of integers depends only on the length and the cost bound.
In particular we need not know which cut or which pair gave the
description. The constants $C_i$ are independent of $D$, with
$n$ sufficiently large for each fixed $D$.

Suppose that on $E$, outside the exceptions above, the suffix
$[t,n)$ from such a cut always costs at least $w\ge C_0\log n$.
Sum (3) on this longer block over the list and all $t\le n/2$.
Then
$$
 \Pr(E)\le C e^{-cD^2 F(n)}+C e^{-cR}
             +Cn\,2^{C_3 R^2/n} e^{-cw}.                     \tag{4}
$$
This is a union bound on fixed intervals and fixed translations.
Conditioning on the short description could change the law on
the very letters being tested.

## 5. One positive constant

Every run in the suffix has length at most $R$ by section 2.
The ratio $\log(1+g)/g$ decreases in $g$, and all letters
outside runs cost one. We can take
$$
                        w=\frac{n\log(1+R)}{2R}.
$$
At fixed $D$,
$$
 \frac{R^2}{n}\sim D^2 F(n),\qquad
 \frac{n\log R}{R}\sim\frac{2}{3D}F(n),\qquad
 \log n=o(F(n)),\qquad F(n)=o(R).
$$
Take $D$ sufficiently small that $c/(3D)>C_3 D^2\ln 2$ in
the last term of (4). This proves $\Pr(E)\ll e^{-aF(n)}$
for some $a>0$. Section 8 transfers the estimate to all siblings.

## 6. The cost of a long interval without a meeting

Here we use the finite-place rational Subspace Theorem. The
following estimate is deterministic. Take any two positive
integer paths on an interval of $L$ steps, with an integer
initial gap in their counts. Update the gap by the second
letter minus the first. Assume there is no meeting at any cut,
including both endpoints. Fix $0<\epsilon<1$. Suppose either

- the initial counts agree and the initial displacement $b$
  satisfies $|b|\le 2^{(1-\epsilon)L}$, or
- the displacement at the start of every run counted in $W$
  satisfies this bound, with the gap inherited at the left cut.

Runs are maximal within the interval. A run cut by the left
edge starts at that edge. The first hypothesis serves for two
prescribed starts, and section 7 uses the second.
Then, uniformly over these paths,
$$
                        W/\log L\longrightarrow\infty.         \tag{5}
$$
There is no condition on the final counts or on the density
of ones.

Suppose $W=O(\log L)$ along a sequence with $L\to\infty$.
There are $O(\log L)$ letters outside runs, hence $O(\log L)$
runs in all. Those of length below $\sqrt L$ cover $o(L)$
letters. The others are bounded in number since each costs
at least $(\log L)/2$. Pass to a subsequence with their number
fixed and each of their lengths divided by $L$ converging.
Retain the runs of positive limiting fraction. They cover
$L-o(L)$ letters.

Trim to the interval from the start of the first retained run
to the end of the last. Its length $m$ is $L-o(L)$. The counts
agree at both ends. The displacements $B_*,B^*$ at those ends
are nonzero integers. We have
$$
                   |B_*|\le2^{(1-\epsilon)L+o(L)}.             \tag{6}
$$
Under the second hypothesis this follows at once. Under the first,
the discarded prefix has length $t=o(L)$ and a common count $j$.
Its two numerators $C,C'$ give $2^t B_*=3^j b+C'-C$.
A length-$t$ numerator is at most $3^t-2^t$ by induction, since
appending a bit $e$ sends $C$ to $3^e C+e2^t$. This gives (6).
If only one run remains, $2^m\mid B_*$ contradicts (6).

Let $k\ge1$ be the fixed number of intervening blocks between
successive retained runs. For block $i$, let $u_i$ be its
starting date relative to the trimmed interval, $v_i$ the common
count since that interval began and $j_i$ the common count in
the block. Write $J$ for the common count on the whole interval.
All the gaps between consecutive entries of
$$
                      0,u_1,\ldots,u_k,m
$$
are $\gg L$ along the subsequence. Each intervening block has
length $o(L)$ and contains a mismatch, by maximality of the
retained runs. Its numerators $C_i,C'_i$ have
$$
              1\le |C'_i-C_i|\le 2^{o(L)}.
$$
Indeed for a block of length $a$ the residue of the starting
integer is $-3^{-j_i}C_i\bmod 2^a$, which determines the word.

Subtract the two affine laws. The contributions within each
retained run cancel. The integer coordinates
$$
 \begin{aligned}
 z_0&=3^J B_*,\\
 z_i&=2^{u_i}3^{J-v_i-j_i}(C'_i-C_i)\qquad(1\le i\le k),\\
 z_{k+1}&=-2^m B^*
 \end{aligned}                                                 \tag{7}
$$
sum to zero. Use $x=(z_0,\ldots,z_k)$ as the integer vector and
$z_{k+1}=-\sum_{i=0}^k z_i$ as a linear form. At infinity and
at three take the coordinate forms of $x$. At two replace $z_0$
by $z_{k+1}$. These are fixed independent rational forms at each
place. The dimension $k+1$ is fixed and at least two because
the single retained run was excluded above. Normalize $|p|_p=p^{-1}$.

The product of their absolute values over the three places is
at most
$$
 |B_*|\,2^{-m}\prod_{i=1}^k |C'_i-C_i|
                \le 2^{-\epsilon L+o(L)}.                     \tag{8}
$$
For $z_0$ the factor $3^J$ cancels at infinity and three.
For $z_{k+1}$ only the factor at two is used. For each interior
coordinate both powers cancel. By (6) and (7),
$1\le\|x\|_\infty\le2^{C L}$ for some fixed $C$, so (8) is
at most $\|x\|_\infty^{-\epsilon/(2C)}$ for large $L$.
The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
puts these vectors in finitely many proper rational subspaces.
It applies to nonprimitive integer vectors. In particular one
nonzero fixed rational linear relation among $z_0,\ldots,z_k$
holds on a further infinite subsequence.

For each interior coordinate,
$\nu_2(z_i)=u_i+o(L)$ by the numerator bound. In any fixed
rational combination of the interior coordinates with some
nonzero coefficient, the earliest participating term has
strictly smallest two-adic valuation for large $L$. Its valuation
is that of the combination and is strictly below $m$. Thus the
relation must involve $z_0$. Solve for $z_0$ and use the zero
sum to express $z_{k+1}$ as a fixed combination of the interior
coordinates. Some coefficient is nonzero since $B^*\ne0$.
But $\nu_2(z_{k+1})\ge m$. This contradiction proves (5).

## 7. Every positive constant

On $E$ outside the exception in section 2, every window of
$10R$ letters before $n$ satisfies the second hypothesis of
section 6 with $\epsilon=9/10$. Even a run cut by the left
edge starts in this window at gap zero with $|B_t|\le 2^R$.
Use the original gap throughout. For every $K>0$, once $n$ is
large enough in terms of $K,D$, (5) gives a cost of at least
$K\log(10R)$ on every such window.

The suffix from section 4 contains at least $\lfloor n/(20R)\rfloor$
consecutive full windows of this length. Splitting at the end of
each adds at most $\log(1+R)$ per cut since every run has length
at most $R$. As $K$ is arbitrary, the suffix itself costs
$\omega(n\log R/R)$. At any fixed $D$ this permits $w/F(n)$
tending to infinity in (4). Given any $a>0$, first fix $D$
large enough that $cD^2>a$ in the first term of (4). Then the
other two terms are $o(e^{-aF(n)})$, and
$\Pr(E)\ll_a e^{-aF(n)}$.

## 8. From one sampled sibling to all of them

We use the positive moment of
[[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_index|L14108 (1)]].
Its $C_l$ equals $S_l$ here, and its bias interval contains
$[\kappa,0.631]$. Its bound is on $\mathbb E_q|C_\infty|^\delta$
for some $\delta>0$, uniformly in $q$. Since $S_l\subset C_\infty$,
we have $\sup_{q,l}\mathbb E_q K_l^\delta<\infty$.
For $s\ge1$, on $K_n<K_{2n}\le s$ the integrand in (1) is at
least $1/s$. Markov's inequality on $K_{2n}>s$ gives
$$
            \Pr_q(K_n<K_{2n})\le s\Pr(E)+C s^{-\delta}.
$$
For a bound $\Pr(E)\ll_a e^{-a F(n)}$ take
$s=\exp(a F(n)/(1+\delta))$. This gives the same form of
bound with exponent constant $A=a\delta/(1+\delta)$.

By nesting, any new displacement after $n$ forces an increase
in size across at least one interval $(2^i n,2^{i+1}n]$,
$i\ge0$. Sum the last bound at these scales, using
$F(2^i n)\ge2^{i/3}F(n)$. The sum is $O_A(e^{-A F(n)})$
for $n\ge2$, enlarging the constant for finitely many small $n$.
Section 5 gives one positive $A$ and section 7 gives every
fixed positive $A$.
