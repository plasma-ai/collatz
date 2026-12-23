---
name: theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_proof
desc: |
  Split the Fourier factors by parity of the index. A repeated
  residue modulo nine gives strict loss. Separate sparse
  corrections and concatenate paths with a prescribed profile.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients, Acta Arith. 31 (1976), p. 395, Theorem 4.1, (4.1), rational case"
  - "M. Cerdá Bennassar, Crecimiento del árbol inverso de Collatz y multiplicidad de las palabras de Grundy (2026), DOI 10.5281/zenodo.24904316, Hypothesis 3.8 and Problem 7.1 (questions)"
created: 2026-12-23T18:51:16Z
updated: 2026-12-23T18:51:16Z
---

# theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_proof

***

For [[theory/models_computation/tao_power_rate/L14505_prescribed_residues_with_bounded_gaps/_index|L14505]]
we work backwards from $y$ by the steps
$I_e(z)=(2^e z-1)/3$ for positive integers $e$. Each step must
produce an integer prime to three. Starting from a unit this
gives another unit. Fix $M$ an odd multiple of three and a
start class $a\bmod M$ prime to three.

## Positions of the odd steps

Use the parameters $n,H,h,J,A$ of the first assertion. Put
$m=n-1$ and $L=h-17$. We place the $n$ odd departures at
time zero and at a further $m$ positions. Each of the latter
can move by an even number of places. We first choose the space
available for each displacement.

Fix an odd $g\ge3$ so large that
$$
            J\subset(h-1+2/g,h+1-2/g).
$$
Call the multiples of $g$, including zero, special.
Put $w_i=18$ at special indices and $w_i=16$ elsewhere.
For $1\le i\le m$ let
$$
 D_i=L+w_{i-1}+\epsilon_i,\qquad
 A_i=\sum_{a=1}^i D_a .
$$
Take $\epsilon_i=0$ if $i-1$ or $i$ is special.
At the other indices take independent $\operatorname{Bin}(2,\alpha)$
variables. Thus
$$
  h-1\le D_i\le h+1,\qquad
  D_i-w_{i-1}\ge L,\qquad D_i+w_i\le L+34 .
$$
Pick $\Delta\in\{h+16,h+17\}$ so that $2^\Delta y\equiv1\bmod3$.
We can choose $\alpha$ bounded away from zero and one so that
$\mathbb{E} A_m=H-\Delta$. Indeed the extreme means divided by $m$ tend
to $h-1+2/g$ and $h+1-2/g$. Since $A_m$ is a translate of a
binomial variable with $\asymp m$ trials, Stirling's formula gives
$$
                     \Pr(A_m=H-\Delta)\gg m^{-1/2}.
\tag{1}
$$

Independently of the spacings choose independent $u_i$. At
ordinary indices take $u_i$ uniform on $\{0,\ldots,8\}$.
At special indices split the mass of zero equally between
$0$ and $9$, leaving all other masses unchanged. Put
$$
       X_u=\frac{4^u-1}3,\qquad
       V=\sum_{i=1}^m 3^{m-i}2^{A_i}X_{u_i}.
$$
The extra choice $9$ will provide a strict inequality in a
Fourier estimate. We use the following assertion.

**Displacement estimate.** For $c$ sufficiently small in
terms of $h,J,A$ there is a choice of
spacings with $A_m=H-\Delta$ such that, uniformly in $v$,
$$
      \Pr(V\equiv v\bmod M3^m\mid D_1,\ldots,D_m)
            =\frac{1+O(m^{-A})}{M3^m}
$$
with $c$ independent of $A$ for powers of three.

**Derivation of the bounded-gap assertion.**
Fix such spacings. The successive differences in
$$
              H>A_m+2u_m>\cdots>A_1+2u_1>0
$$
lie between $L$ and $L+34$ since $0\le2u_i\le w_i$.
Use these differences in descending order of position as the
inverse exponents. The last vertex is
$$
  \frac{2^H y-B-3V}{3^{m+1}},\qquad
             B=3^m+\sum_{i=1}^m3^{m-i}2^{A_i}.
$$
By the choice of $\Delta$, $2^H y-B$ is divisible by three.
Thus each desired residue for the last vertex prescribes
exactly one class for $V$ modulo $M3^m$, namely
$$
                 V\equiv (2^H y-B)/3-3^ma\bmod M3^m.
$$
Integrality at the last vertex forces integrality at all earlier
ones. Indeed the only denominators are powers of three and a
negative three-adic valuation would drop by one at every further
step. Every vertex except the last must be a unit to allow the
next step. The last is a unit by prescription. Each choice of
the displacements has mass at most $9^{-m}$ and the exponents
recover the displacements. Thus the number of words is at least
$$
                    (1-O(m^{-A}))\,\frac{9^m}{M3^m}.
$$

From a positive odd root all vertices are positive and odd.
For the sum $R_d$ of the first $d$ exponents we have
$$
                R_d\ge h-2+(d-1)(h-1)\ge d(h-2)
                \qquad(1\le d\le n),
$$
by subtracting the corresponding position from $H$.
The first move has exponent at least $h-2$. Whenever $2^ez>4$,
$$
                       I_e(z)>2^{e-2}z .
$$
Inductively the vertex after $d$ moves exceeds $2^{R_d-2d}y$,
which also ensures the hypothesis for the next move.
The intervening reverse shortcut steps double the current vertex.
This proves strict arrival. Forward iteration from each start
recovers all the gaps between successive odd sites.

## Two groups of Fourier factors

We split the Fourier factors into two groups. The first
contains the odd indices and the second the even ones.
For $Q=9$ write
$$
         F_i(t)=\mathbb{E}\exp(2\pi\mathrm i X_{u_i}t),
              \qquad a=X_9/Q .
$$
Since $\nu_3(4^r-1)=1+\nu_3(r)$ for positive $r$, the integers
$X_0,\ldots,X_8$ represent the nine classes modulo $Q$ and
$3\nmid a$. The valuation follows by cubing, starting with
$\nu_3(4^r-1)=1$ when $3\nmid r$. Both types of $F_i$ vanish at
the nonintegral ninths. Also $|F_i(t)|=1$ only at integers,
since $X_0=0$ and $X_1=1$ occur with positive probability.

On the circle consider the $Q$ solutions $u$ of $Qu=x$.
Summing the squares over these solutions gives
$$
 \sum_{Qu=x}|F_i(u)|^2=
 \begin{cases}
    1,& i\ \text{ordinary},\\
    1-\tfrac19\sin^2(\pi a x),& i\ \text{special}.
 \end{cases}
\tag{2}
$$
Indeed only equal residues of $X_{u_i}$ survive in the square.
At a special index the contribution from the zero residue
changes from $1/9$ to $|1+\exp(2\pi\mathrm i a x)|^2/36$.

Conditional on the spacings, the Fourier coefficient of $V$
at $\xi\bmod M3^m$ is
$$
              \prod_{i=1}^m F_i(2^{A_i}\xi/(M3^i)).
$$
A nonzero multiple of $M$ gives zero at
$i=1+\nu_3(\xi/M)$. For the other frequencies apply Cauchy's
inequality to the odd and even indices, on the product of
counting measure in $\xi$ and probability in the spacings.
It suffices to prove for $j=1,2$ that
$$
  \mathbb{E}\sum_{M\nmid\xi}
       \prod_{\substack{1\le i\le m\\i\equiv j\bmod 2}}
           |F_i(2^{A_i}\xi/(M3^i))|^2
          \ll m^{-A-1}
\tag{3}
$$
for the prescribed $A$. Indeed the expected sum of the absolute
nonconstant Fourier coefficients then has the same bound.
Conditioning further on (1) costs only
$O(\sqrt m)$. Choose spacings minimizing that sum subject to
the prescribed total, and apply Fourier inversion.

Fix $j$, set $M_0=M3^j$ and $N=\lfloor(m-j)/2\rfloor$.
Omit the first factor, at $j$. Its argument modulo one is
$t_0=b/M_0$ for some nonzero residue $b\bmod M_0$.
Throughout, take representatives in $[-1/2,1/2)$. At step $r$
use
$$
      S_r=D_{j+2r-1}+D_{j+2r},\qquad
      Q t_r=2^{S_r}t_{r-1}+d_r,\qquad d_r\in\mathbb{Z} .
$$
For fixed spacings the $Q$ lifts of the frequency by two trits
give exactly the $Q$ children $t_r$, since two is a unit.
The initial $b$ determines $\xi\bmod M_0$ and the final
step leaves at most one trit unspecified. We may allow all
nonzero $b$ since multiplication by $2^{A_j}$ permutes the
residues modulo the odd integer $M_0$.

Give each child the weight $|F_{j+2r}(t_r)|^2$. By
(2) these weights have sum at most one.
For each $b$ start at $t_0=b/M_0$ and let $\nu_b$ be the
measure on paths obtained by sampling successive independent
$S_r$ and multiplying these weights. Thus the left side of
(3) is at most
$$
                 3\sum_{b\ne0\bmod M_0}\int 1\,d\nu_b .
$$
We use the same convention for paths starting at any intermediate
time. Once a path has been followed to a stopping time, integration
over its continuations has total mass at most one.

## Loss at special indices

In a window of consecutive steps let $B'$ count the nonzero
corrections $d_r$. There exist $\beta>0$ and $K<\infty$ such that
even with **all** the spacings fixed, the path measure $\nu$
in the window satisfies
$$
                       \int 2^{\beta B'}\,d\nu\le K
\tag{4}
$$
uniformly in the entering phase and the length of the window.

Choose $\delta>0$ with $(Q+2^{2h+2})\delta<1$. A correction
requires an adjacent phase of absolute value at least $\delta$,
so $B'$ is at most one plus twice the number of such children.
Since $g$ is odd, each group meets special indices at intervals
of $g$ steps. Divide the window into blocks of $g$ steps ending
at a special index, apart from fewer than $2g$ boundary steps.

For one full block restart the indices at one. Let
$x=2^{S_1}t_0\bmod1$ and let $Z(x)$ be the total mass of
the block. We claim
$$
 \nu\{\max_{1\le r\le g}|t_r|\ge\delta\}
                         \ll 1-Z(x).
$$
First, $Z(x)=1$ forces $x=0$. In fact every penultimate phase
$u$ of positive weight must then satisfy
$a2^{S_g}u\in\mathbb{Z}$. Among the nine children of a fixed parent
there is at most one such $u$, since $a$ is prime to three.
The preceding step must therefore put weight one on a single
child, necessarily zero. Working backwards, the same argument
with $2^{S_r}$ in place of $a2^{S_g}$ forces every positive
path to take only zero children.

The function $Z$ is continuous, since the children can be
labeled continuously in a neighborhood of each point on the
circle. There are just finitely many block patterns, so it
remains to consider $x$ near zero. Along the path starting with
$t_1=x/Q$ and taking zero corrections thereafter, the phases
are fixed nonzero multiples of $x$. Its weight up to the last
step tends to one. The loss at that step is $\gg x^2$ by
(2). Any path reaching a child of absolute
value at least $\delta$ must first deviate from this path.
At that deviation the factor $F_i$ is $O(|x|)$ by its zeros
at the nonintegral ninths, so the total mass of these paths
is $O(x^2)$. This proves the claim.

If $m_*$ counts the children of absolute value at least $\delta$
in the block, we obtain
$$
            \int 2^{2\beta m_*}\,d\nu
             \le Z+C(2^{2\beta g}-1)(1-Z)\le1
$$
for sufficiently small $\beta>0$. Multiplication over blocks,
with a constant for the boundary steps, gives (4).

## Recording the corrections

The remaining problem is to sum over the initial residues $b$.
A short description of the corrections on one window restricts
$b$ to a short list. In the other windows a long description
will cost mass. We give the details, since a long string of
zero corrections can end at a single nonzero entry.

We take $c$ small enough that $M_0\le 2^N$ for large $N$.
The phases are nonzero with denominators dividing $M_0 Q^r$
at time $r$. Thus
$v(t)=-\log_2|t|=O(N)$. Starting at the left end of a window,
partition the steps into pieces by the following stopping rules.
Restart the indices at each piece and let $v=v(t_0)$ be its
entering value. Fix a sufficiently large $v_0$.

If $v\le v_0$, stop at the first nonzero correction and charge
one. The length is bounded, since a zero correction multiplies
the absolute phase by at least $2^{2(h-1)}/Q$.

If $v>v_0$, put
$$
 D=2h+12,\qquad L_v=\lceil\log_2 v\rceil,\qquad
 P_s=\sum_{r=1}^s(S_r-\log_2 Q),\qquad
 \tau=\min\{s:P_s\ge v-D\}.
$$
Stop early at the first nonzero correction with
$P_s<v-D-2D L_v$. In the absence of such a correction stop at
$\tau+L_v$, which we call a regular stop. In either case charge
$1+\log_2 v$. For both rules, if the window ends before the
prescribed stop, charge zero and finish. Write $C$ for the
total charge on the window.

Two deterministic facts will be useful. For some constant $a_1$,
$$
  \#\{(d_r)\text{ in the window}: C<s+1\}
                         \le N^{O(1)}2^{a_1s}\qquad(s\ge0).
\tag{5}
$$
Also, if $C\le R\log_2 N$ for a fixed $R$, the nonzero entries
lie in $O_R(1)$ intervals of length $o(N)$. To see both facts,
note that $P_s$ increases by at least $30$ per step.
A piece with $v>v_0$ has length $O(v)$ and all its nonzero
corrections occur in its last $O(L_v)$ steps, even if the piece
is incomplete. Record the length of each complete piece and
the length and contents of the suffix starting at its first
nonzero entry, allowing the empty suffix. The alphabet of the
$d_r$ is finite. Encoding each integer by its bit length in
unary followed by its bits costs $O(1+\log_2 v)$ bits per
complete piece, with $O(\log N)$ bits for the terminal piece.
This gives (5). At the stated cost, only
$O_R(1)$ complete pieces have $v\ge\sqrt N$. Keep their short
suffixes and the terminal suffix separately. The intervening
runs of pieces have total length $O_R(\sqrt N\log N)$.

## Spreading the exit phase

We show that with the spacings now random there are $a_0>0$
and $K_0<\infty$ such that
$$
                         \int 2^{a_0 C}\,d\nu\le K_0
\tag{6}
$$
uniformly over windows and over the nonzero entering phases
arising from $b\ne0\bmod M_0$. For a piece
starting at $v>v_0$ consider the phase it would have at time
$\tau$ with all corrections set to zero,
$$
             w=2^{P_\tau}t_0,\qquad
             2^{-D}\le |w|\le2^{-D+2h+2}.
$$
Extend the spacings independently with the same periodic laws
if necessary. Under their law alone, for every interval $I$ of
length at most $v^{-2}$ we have
$$
                        \Pr(w\in I)\ll v^{-\eta}
\tag{7}
$$
for some $\eta>0$.

Indeed $\mathbb{E} P_s=\rho s+O(1)$ by periodicity, with
$30\le\rho\le2h+2$. By Hoeffding's inequality at the two ends
of an interval of radius $\sqrt v\log v$ about $(v-D)/\rho$,
the probability that $\tau$ lies outside it is smaller than
every fixed inverse power of $v$. Inside this interval
$$
          \log_2|w|=-v+\sum_{r=1}^\tau S_r-\tau\log_2 Q
$$
must lie in an interval of length $O(v^{-2})$ for $w\in I$.
Consequently two possible times at distance $d\ge1$ require
$\lVert d\log_2 Q\rVert_{\mathbb{R}/\mathbb{Z}}\ll v^{-2}$. By
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
if $a$ is the nearest integer to $d\log_2 Q$, then
$$
 |d\log_2 Q-a|=|2d\log_2 3-a|>\frac1{360(2d)^{13.3}} .
$$
Hence possible times are separated by $\gg v^{2/13.3}$.
At each time $s$ in the interval, the sum of the $S_r$ must
take a single prescribed integer value. This sum is a translate
of a binomial variable with $\asymp v$ trials, by periodicity
and $g\ge3$. Its largest atom is $O(v^{-1/2})$.
Multiplying by the number of possible times proves
(7).

On a regular stop, iteration of the phase relation through
$\tau+L_v$ gives
$$
  \left|w+\sum_{d_r\ne0}\frac{d_r}{Q}2^{P_\tau-P_r}\right|
                      \le 2^{-30 L_v}.
$$
If at most $\gamma\log_2 v$ corrections are nonzero, the number
of possible sums is at most $v^{\epsilon(\gamma)}$ for large $v$,
where $\epsilon(\gamma)\to0$ as $\gamma\downarrow0$. Indeed,
for $u\ge1$ entries, choose their offsets from $\tau$ in an
interval of $O(L_v)$ integers and their values from the finite
alphabet. Insert offset zero. On each intervening gap of length
$p$ there are at most $4p+1$ possibilities for the sum of the
integer spacings $S_r$. These sums determine every $P_\tau-P_r$
needed, without specifying $\tau$. By the arithmetic-geometric
mean inequality the product of the numbers of choices is at most
$(1+O(L_v/u))^u$, padding with zero lengths to give $u$ gaps.
The binomial bound for the choice of offsets gives the assertion,
including the empty sum separately.

Taking $\gamma$ sufficiently small, (7)
bounds the mass of these regular stops by $O(v^{-\eta/2})$.
For each choice of spacings the mass of all paths is at most one,
so it suffices to bound the probability of the resulting union
of intervals for $w$.

On an early stop at $s$ the preceding corrections all vanish.
Thus
$$
        t_s=d_s/Q+2^{P_s}t_0,\qquad
             |2^{P_s}t_0|<2^{-D-2D L_v}.
$$
The first term is a nonintegral ninth since $d_s\ne0$ and $t_s$
is centered. Its child weight is $O(2^{-4D L_v})$ by the zeros
of the Fourier factors. There are $O(v)$ possible times and at
most $Q$ choices at each time after the unique uncorrected prefix.

Write $B'_1$ for the number of nonzero corrections in one
completed piece. For $v>v_0$ the integral of $2^{-\beta B'_1}$
over completions is $O(v^{-\eta'})$ for some $\eta'>0$. Indeed
the preceding bounds treat early stops and sparse regular stops,
and on all remaining stops this factor is at most
$v^{-\beta\gamma}$. Choose $0<\sigma<\min(\beta,\eta')$ and
increase $v_0$ so that multiplication by $2^{\sigma(1+\log_2 v)}$
still leaves the integral at most $1/2$. For $v\le v_0$ a
completed piece costs one and contains a nonzero correction,
giving the bound $2^{\sigma-\beta}$.

The integration rule at each stop uses the original product
law for the remaining spacings before any further child weights
are applied. By successive integration, the contribution of paths with exactly
$s$ completed pieces to the integral of $2^{\sigma C-\beta B'}$
is at most $\max(1/2,2^{\sigma-\beta})^s$. An incomplete piece
contributes at most one. Sum over $s$ and use Cauchy's inequality
with (4). This proves (6)
with $a_0=\sigma/2$.

## Separation and summation

Choose a fixed integer $l$ with $a_0(l-1)>a_1+1$. Take the
$l$ disjoint windows $(p,q]$ given by
$$
        p=\lfloor 2^{-j'}N\rfloor,\qquad
        q=\lfloor 2^{1-j'}N\rfloor,\qquad 1\le j'\le l .
$$
Write $S(i,q)=\sum_{i<r\le q} S_r$. For some $\epsilon>0$,
if $c$ in the theorem is sufficiently small, every window
satisfies
$$
                2^{S(p,q)}>M_0 Q^q 2^{\epsilon N}
\tag{8}
$$
for large $N$. Indeed $S(p,q)\ge34(q-p)\ge17q$ and
$\log_2 M_0\le cn+\log_2 9$.

Put $T_r=M_0 Q^r t_r$. These integers have absolute value
at most $M_0 Q^r/2$ and satisfy
$T_r\equiv2^{S(0,r)}b\bmod M_0$. On any window we have
$$
 T_q=2^{S(p,q)}T_p+
         \sum_{r=p+1}^q 2^{S(r,q)}M_0 Q^{r-1}d_r .
\tag{9}
$$
Given the window spacings and the corrections, the size bound
on $T_q$ and (8) allow at most one
integer $T_p$. The entering sum $S(0,p)$ then determines $b$.

Fix $R>0$. Decreasing $c$ further in terms of $R$ if necessary,
we claim that for all sufficiently large $N$, every such
window on every path has $C>R\log_2 N$. Otherwise pass to a
sequence with $N\to\infty$ and one fixed choice of $j'$.
The nonzero corrections lie in boundedly many intervals of
length $o(N)$. Pass to limits of their positions divided by
$N$ and merge intervals with equal limits. A resulting cluster
$[u,v]$ contributes to (9) a term
$$
                      2^{S(v,q)}M_0 Q^{u-1}z,
                  \qquad z\in\mathbb{Z},\quad |z|\le2^{o(N)},
$$
by factoring out the indicated powers. If a cluster has the
same limit as $p$, merge its term with the initial one.
This leaves an integer divisible by $2^{S(p,q)-o(N)}$
and nonzero modulo $M_0$. Discard zero cluster terms.

Use the remaining terms, including the initial one, as coordinates
of an integer vector of fixed dimension along a subsequence.
Their sizes are at most $2^{O(N)}$. Their number is at most some $d_R$,
independent of $c$. The two-adic valuations of
any two coordinates differ by $\gg N$ since the cluster positions
are separated on the scale of $N$. Indeed $\nu_2(z)=o(N)$ for
each nonzero cluster coefficient, and the initial coordinate
has valuation at least $S(p,q)-o(N)$. It follows that no fixed
nonzero rational linear relation can recur. The least valuation
among the terms of such a relation would eventually be unique,
since the coefficients change the valuations by bounded amounts.

Use the coordinate forms at two and three. At infinity replace
the first coordinate by the sum, retaining the other coordinates.
Write $M'=M/3^{\nu_3(M)}$. Each noninitial coordinate contributes
at most $M'2^{o(N)}$ to the product of absolute values over the
three places. Indeed its displayed powers of two and three
contribute one and $M_0$ contributes $M'$. The sum is $T_q$.
Thus by (8) the product is at most
$$
     M_0 Q^q\,2^{-S(p,q)+o(N)} (M')^{d_R}
                    \le 2^{-\epsilon N+cn d_R+o(N)} .
$$
Choose $c$ so small that $cn d_R\le\epsilon N/2$ for large $N$.
When $M'=1$ this extra restriction is unnecessary.
With a single coordinate the bound is impossible by the
product formula. Otherwise apply Schlickewei's Subspace
Theorem at infinity, two and three. For fixed independent
rational linear forms at each place, integer vectors whose
product of absolute values of the forms is smaller than
their maximum norm raised to a fixed negative power lie
in finitely many proper rational subspaces. Here the norm
is $2^{O(N)}$, so the exponential decay suffices. On an
infinite subsequence a fixed rational relation must recur.
This contradiction proves the cost bound.

Finally, partition paths according to a window of least cost
and the integer part $s$ of that cost, breaking ties by the
first index. For a candidate window and $s$, fix only the
spacings in that window under their original law, before
imposing the minimum condition. By (5) and
uniqueness of $T_p$, at most
$N^{O(1)}2^{a_1s}$ initial residues $b$ are possible, including
all $O(N)$ choices for $S(0,p)$. For each listed $b$ drop all
conditions except that the other $l-1$ windows cost at least $s$
each. These windows still have independent fresh spacings, as
we fixed only the spacings in the chosen window. Its transition
weights have total mass at most one. By (6)
and successive integration, the mass for this $b$ is at most
$$
                        K_0^{l-1}2^{-a_0(l-1)s}.
$$
This bound is uniform in the fixed spacings. Summing over
the $l$ choices and $s>R\log_2 N-1$ gives $O(N^{-A-1})$ for
$R$ sufficiently large in terms of $A$, since
$a_0(l-1)>a_1+1$. Only the restriction involving $d_R$
can make $c$ depend on $A$. This proves (3) and hence the
displacement estimate.

## Upper bound for the number of strict arrivals

Fix $a$ and average over one positive odd representative of
each class prime to three modulo $3^nM$. For each parity word
of length $H$ with $n$ ones, iteration gives
$$
             2^H y = 3^n x+\sum_{j=1}^n 3^{n-j}2^{i_{j-1}},
$$
where $i_0,\ldots,i_{n-1}$ are the positions of the ones,
counting from zero. Thus $x\equiv a\bmod M$ fixes the class
of $y$ modulo $3^nM$. A word and a target determine at most
one start. There are $(2/3)3^nM$ target classes and at most
$\binom Hn$ words.

For fixed $B$, a counted word has no run of $B$ zeros. For
independent Bernoulli letters of parameter $p=n/H$, the
probability is bounded by
$$
                    (1-(1-p)^B)^{\lfloor H/B\rfloor}
$$
by considering disjoint blocks. Conditioning on $n$ ones costs
at most $O(\sqrt H)$ by Stirling's formula and gives the uniform
law on words with $n$ ones. Thus on every subsequence with a
fixed gap bound the upper bound saves a factor exponential in
$H$, uniformly on the prescribed compact interval. This proves
necessity in the rate criterion.

## Lower bound for the number of strict arrivals

We use the zero-exponent assertion of
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]].
For $p_i=n_i/H_i$ on a compact subinterval of $(0,p_*)$, its
constant profile gives at each unit at least
$2^{H_i(f(p_i)-o(1))}$ arrivals of time $H_i$, count $n_i$
and exponent zero. The error tends to zero uniformly as
$H_i\to\infty$. To impose the height exponent $s$ we first
choose a single large gap.

Fix $h\ge18$ with $1-2/(h-2)\ge s$. Reserve $r=\lfloor\delta H\rfloor$
moves of total time $hr$ at the end of the inverse path, for
a small fixed $\delta>0$. Begin at $y$ with a step of large
exponent $E$, bounded independently of $H$ as specified below.
The remaining parameters for the middle part are
$$
 H'=H-hr-E,\qquad n'=n-r-1,\qquad p'=n'/H'.
$$
By choosing $\delta$ sufficiently small, for large $H$ we have
$$
        H'f(p')\ge H(f(p)-\epsilon/3)
$$
and $p'$ stays on a compact subinterval of
$(0,\min(p_*,(1-s)/\log_2 3))$. These choices use continuity
and $E/H=o(1)$.

Choose a sufficiently large fixed $D$. Split $H'$ into lengths
$D\le H_i\le 2D$ and round the $p'H_i$ up or down to get counts
$n_i$ summing to $n'$. Since $|p_i-p'|\le1/D$, we can require
$$
         H_i(1-p_i\log_2 3)-1 \ge sH_i
$$
and obtain at least $2^{H_i(f(p')-\epsilon/3)}$ arrivals
of exponent zero per block, at every unit, by the preceding
profile bound.

Take $E_0$ so large that
$$
        (1-s)E_0-2>2Ds,\qquad
        2^{E_0-2}>2(3/2)^{2D}.
$$
Among the six integers $E_0,\ldots,E_0+5$ choose $E$ with
$2^Ey\equiv4\bmod9$, since two generates the units modulo
nine. The first inverse step is legal, and
$$
            I_E(y)>2^{E-2}y>2^{s(E+2D)}y.
$$
The intervening reverse shortcut steps double $y$.

Now concatenate the middle blocks backwards from this vertex.
For a block from $z$ back to $x$ the direct formula gives
$$
                 x=\frac{2^{H_i}}{3^{n_i}}(z-U),
                    \qquad 0\le U<(3/2)^{2D}.
$$
Indeed replacing all the one positions by the last $n_i$ slots
gives $U\le(3/2)^{n_i}-1$. Since $z>2(3/2)^{2D}$, the block
endpoint satisfies
$$
             x>2^{H_i(1-p_i\log_2 3)-1} z\ge 2^{sH_i}z.
$$
Thus $z>2^{s(t+2D)}y$ still holds at every boundary after $t$
reverse steps. The interior vertices exceed the entering
vertex by exponent-zero strictness, which suffices for at most
$2D$ steps. This gives the required height throughout.

Apply the bounded-gap assertion from the last unit with
$r$ moves, time $hr$ and
$A=1$. Taking $c$ sufficiently small in terms of $\delta$ allows
every $M\le2^{cH}$. Each middle path has at least one continuation
to the prescribed start class, and strictness persists by
multiplication of height factors. All joins are odd. Thus every
gap is at most $\max(E_0+5,2D,h+17)$. Distinct choices of the
middle blocks give distinct starts because the forward orbit
recovers the path at the prescribed times. Multiplication gives
at least $2^{H(f(p)-2\epsilon/3)}$ starts, proving the lower
bound. When $\log M=o(H)$ and the bound on the gaps tends to
infinity, any fixed $\epsilon$ is admissible for all sufficiently
large $H$. The upper bound and Stirling's formula give the rate.
