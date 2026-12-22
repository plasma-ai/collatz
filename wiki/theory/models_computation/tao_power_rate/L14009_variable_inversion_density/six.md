---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/six
title: "One entropy comparison on the six units modulo nine"
desc: |
  A mean over six prescribed output classes and a geometric sum over
  mark counts give the conditional exponents 48938 and 49132.
tags: []
sources: []
created: 2026-12-20T19:24:20Z
updated: 2026-12-20T19:24:20Z
---

# One entropy comparison on the six units modulo nine

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

## Failure and the lift

Take the [six receiver sets and starting hypotheses](receivers.md)
at threshold $4.755$. For natural density assume the [central mass
and shape](inputs.md). For the all-scale count assume the
[shorter visit pack](deadline.md). Each applies to every 2400-trit
extension of an accepted residue. The two conclusions are separate.
All logs are binary.

A shortcut halves even integers and sends odd $x$ to $(3x+1)/2$.
Use its inverse branches $x\mapsto 2x$ and $x\mapsto(2x-1)/3$,
calling the latter a mark. Require all states to be units modulo three.
Success at $(n,C)$ means a path of exactly $C$ inverse shortcuts with
$n-q$ marks to the receiver set $F_q$ for some
$q\in\{2230,2260,2280,2300,2340,2400\}$ with $q\le n$.
The path works on every positive integer lifting the successful residue.
Write $X(n,C)$ for a certified lower bound on the negative log of the
fraction failing, separately on either unit digit. Zero is always valid,
and is used below the table, also at nonpositive precisions. Every
legal prefix from a failure leaves a failure at the remaining precision
and clock, as long as these suffice for a success.

For $2500\le n\le4500$ consider ticks $C$ large enough that
$C_0$ below is nonnegative. Set
$$
 M=3^{n-1},\quad T=\lceil317(n-1)/200\rceil+15,\qquad
 C_0=C-31\lceil(5+T)/31\rceil\ge0 .
$$
Start with five doublings. Reserve the $s=C-C_0-5-T$ spare
doublings for **after** the $T$ positions and before the continuation
of duration $C_0$. This leaves the full clock for the separate
opening tests on the same failure set. After the five write the
state as $I=i+3Z$. Use a uniform law on a subset of failures on one
digit, specified below. Let $\delta=\log M-H(Z)$. For opening length
$b$ put $d=T-b$, and define the opening cost
$$
 P_b=H(2^b Z+U_{2^b}\bmod M)-H(Z)
$$
with independent uniform noise on $[0,2^b)$. Use the
[integer lift](lift.md) with $W$ independent uniform on
$[0,2^T)$ and
$$
 O=2^T Z-W\bmod M,\qquad J=W\bmod 2^d,\qquad
 \delta_O=\log M-H(O).
$$
On each positive label $O=o$, the law of $(J,Z)$ is uniform on a
support $S_o$. Indeed $W$ determines $Z$ given the label, and the
high part of $W$ is unique given $(J,Z,o)$ since $2^b<M$. Hence
$\log |S_o|=H(W\mid O=o)$. The entropy identities are
$$
 T-H(W\mid O)=\delta-\delta_O,\qquad
 d-H(J\mid O)=\delta-P_b-\delta_O .
$$
For the second use that $H(O\mid J)$ equals $H(Z)+P_b$, by scaling
and translating the independent high part of $W$.

## The entropy inequality

Use parameters $(\lambda,g,a,\sigma)$ from [the vertex table](evidence/assets/vertices.txt).
The four leading fields in each block header have denominators $1000,100,10^8,10^8$. Put
$t=2^{-\lambda}$. Start the reference experiment at a uniform
3-adic unit $U=y+3V'$, and generate a copy of the binary word $J$
with a mask, from low bits to high. This is a reference measure,
distinct from the true law given the label. At bit $h$ update the
ternary state by $x\mapsto(3^{u_h}x+u_h)/2$, where $u_h$ is the
mask bit. Require $J_h\mathbin{\mathrm{xor}}u_h$ to be fair given
$U$ and all earlier bit pairs. Discount the mass of a trajectory
with $q$ marks by $t^q$.

We first prove the following density estimate.
For any true conditional law $P$ of $J$ given $o$, the discounted
joint measure at word $j$ and final ternary state $A$ dominates
$$
          m(j)c_j(A)/C_*
$$
times uniform unit measure, with
$$
 m(j)=2^{-d(a+1-g)} P(j)^g,\qquad
 K_o=\mathbb E_P\log(P(J)/m(J))=ad+(1-g)(d-H(P)).
$$
Each $c_j$ is constant on the six unit classes modulo nine and
$C_*/\operatorname{mean}c_j\le 2^\sigma$.

### Flows on six unit classes

Order the classes $1,4,7,2,5,8$. Each positive vertex $c_i$
is a density on these six classes. Its mean can differ from one.
The [proposal program](evidence/util/propose.cpp) searches for
moves. Only the [exact comparisons](evidence/util/rates.py) are
used to accept them. For each vertex and branch $h=0,1$ take
nonnegative marked masses $\kappa_h(x)$ depending only on $x\bmod3$
and bounded by $c_i(x)/2$. Use skip mass
$c_i(x)/2-\kappa_{1-h}(x)$ on branch $h$. Dividing by $c_i(x)$
gives the fair XOR. The mark map takes a class modulo three to a
class modulo nine, multiplying density by three. Skipping permutes
the six classes. Thus for each unit $x$ and each branch the
outgoing combination with coefficients $v_{h,j}\ge0$ is valid if
$$
 \sum_j v_{h,j}c_j(x/2)\le c_i(x)/2-\kappa_{1-h}(x)
  +3t\,\mathbf1_{x\equiv4,7\bmod9}\kappa_h((x-1)/3).
$$
The last term is zero off the indicated classes. We check this
with a lower approximation to $t$. Each move yields a pair
$(\sum_j v_{0,j},\sum_j v_{1,j})$, and the pair can be swapped.
The downward closure of their convex hull is feasible since moves
can be mixed and outgoing coefficients reduced. Any excess input
density may be carried by skipping with a fair bit.

For $b'=1-g$ the support function of the feasible mass pairs in
direction $(1,w)$ is at least
$$
     2^{-a}\big((1+w^{1/b'})/2\big)^{b'}\qquad (0\le w\le1).
$$
Each affine piece of the certified upper envelope is compared with
the convex right side at both ends, by integer powers. More explicitly, write $b'=p/q$ and
$B=10^{12}$. At each breakpoint $(x,y)$, including the endpoints,
use integers $V,X$ with $V/B\ge2^{-a}$ and $X/B\ge x^{q/p}$.
The checker requires $(yB/V)^q\ge((B+X)/(2B))^p$ and verifies
the two rounding directions. The scale inequality uses integer
powers with upward rounding after every multiplication.
Symmetry and
positive homogeneity suffice for every nonnegative direction.
Separation and downward closure therefore put
$2^{-a-b'}(s^g,(1-s)^g)$ in the region at every vertex for every
$s\in[0,1]$, by Hölder duality. Indeed the displayed support function is
that of the positive part of the $\ell^{1/g}$ ball of radius
$2^{-a-b'}$. Negative components of a separating functional
can be set to zero by downward closure. Taking the same pair at all vertices
also works at every convex mixture. After dividing each branch's
outgoing combination by its mass, it is again such a mixture whenever that branch has positive mass.
Use the true next-bit probabilities at each prefix. Multiplication
gives $m(j)$ above. Uniform units dominate the starting vertex
divided by $C_*=\min_i\max_x c_i(x)$, taking that minimizing vertex.
The scale check uses the minimum of the six-coordinate **means**
over vertices. The next step explains why this is sufficient.

## Opening words and displacement

Use any one line of this table. Here $F$ denotes the number of words per class. The first four lines
allow a small deletion
from the original failures and have a cap on the deficit to be proved.
The last one applies at any deficit used by the replay.

| $b$ | mark range $r_0,\ldots,R$ | slack $L$ | words per class $F$ | cap | total error $e$ before restoring deleted inputs |
|---:|:---:|---:|---:|---:|---:|
| 88 | 1–24 | 13 | 1 | 40 | .002 |
| 110 | 1–33 | 13 | 1 | 56 | .002 |
| 125 | 1–39 | 13 | 1 | 67 | .002 |
| 155 | 1–51 | 13 | 1 | 89 | .002 |
| 88 | 8–22 | 11 | 339000 | 900 | .15 |

At time $l$ let $k_l$ count all marks through that position, with
$h_l=3^{k_l}/2^l$. The normalized numerator is
$$
 S_l=\sum_{\nu\le l,\ \nu\text{ marked}} h_\nu/3 .
$$
The integer reached is $(I-S_l)/h_l$. For each allowed $r$ and
each unit class $x$ modulo nine, choose $F$ distinct words of length
$b$ with $r$ marks, ending in $x$ and satisfying
$l\ge L+1.585 k_l$ at every marked opening position.
Thus $S_b\le R2^{-L}/3$. The list can depend on $Z\bmod 3^{r+1}$
since that determines validity and the final two trits.

[The opening check](evidence/util/openings.cpp) proves existence by backward induction.
For every current residue modulo $243$ it keeps a lower count valid on
every lift. The terminal indicator tests the desired class and number
of marks. Add the count for a doubling and, where allowed, the minimum
of the marked counts on the three lifts of $(2x-1)/3\bmod81$ for
the current residue $x$. Nonunits have count zero. Distinct first
steps give disjoint sets of words. Counts may be clipped at 339000.

### Small deficits

For the first four lines remove any input where any assigned opening
has a legal continuation with $h_{b+l}>2^{-22}$ for some $0\le l\le d$.
The first-crossing argument with this
threshold gives a deleted fraction on the whole digit of at most
$$
 E_b=(27/4)9^R\,2^{-2(b-22)} .
$$
Indeed at time zero of the continuation $1.585R<b-22$. At a first
violation $3^{r+m}\le 3\cdot2^{T-23}<M$ for $m$ active marks, so
the needed trits exist. Given a fixed initial slice and prescribed
class, the free trits above the class are uniform under uniform
input on that slice. For each mask with $m$ marks and either terminal
digit the required active input is fixed modulo $3^{m+1}$. Only one
class modulo nine can work for that digit, so the whole mask costs
at most $6\cdot3^{-m}$ over all classes. For each $r$ the first
violations are prefix-free. Their probabilities $3^m/4^l$ for
independent mark probability $3/4$ sum to at most one.
At a violation $3^{-m}<(3^m/4^l)9^r 2^{-2(b-22)}$.
Summing over $r$ gives the claim.

Use the surviving failures. For a deficit cap $D$ in the table,
$-\log(1-2^D E_b)<40/65536$. On these inputs all assigned words
are retained. The normalized numerator of the complete path satisfies
$S_T\le R2^{-13}/3+d2^{-22}/3$.

### Arbitrary deficits

For the fifth line keep **all** failures. Count bad openings
separately for each input, $r$ and $x$. Work on a common positive
integer representative of sufficiently many trits to decide every
word of length $T$. Call an opening bad if some legal continuation
gives $S_l\ge B=1/32$. For each bad opening choose one such continuation,
stopping at the first crossing. We have $S_b\le22/(3\cdot2^{11})<B/8$.

At each active mark on a chosen continuation, including the crossing,
write $h=h_l$. The previous normalized numerator is below $B$. There
are at least eight preceding marks, whose $h$ values looking back are
at least $(2/3)^j h$ for the $j$th one back. Hence
$2(1-(2/3)^8)h<3B$, so $h<1.6B$.
Sum $h$ over active marks on the chosen path. The sum is greater
than $3(7/8)B$. Dropping terms below $B/(4d)$ leaves more than
$19B/8$.

At a given position $l$ there are at most ten remaining values of $h$,
since their ratio is at most $6.4d<3^{10}$. At each fixed $l,h$ the
endpoints of the prefixes are distinct odd integers. Indeed the
forward orbit for $l$ steps determines the opening. Since
$S_l=S_{l-1}+h/3$ with $0\le S_{l-1}<B$, they lie in an interval
of length $B/h$. Thus they contribute at most $h+B/2$ in total.
The possible $h$ form part of a geometric progression of ratio three.
At one position the weight is at most $(1.5\cdot1.6+5)B$.
Double counting shows there are fewer than $4d$ bad openings.
At every input, on every lift and for every prescribed class and
count, a fraction at least $\eta=1-4d/339000$ is retained.
For the other four lines use $\eta=1$ on surviving inputs.

## One comparison for the whole sweep

Fix $o$ and run the reference experiment once with the true
conditional binary law. For each $r$ let $E_r$ denote the event
that $(J,A)$ is consistent with some $(j,Z)\in S_o$ and a retained
opening with $r$ marks. For the fifth line, test this on high trits
as well. Equivalently, work modulo $3^K$ at $A$ with $K>n+T+2$,
and modulo $3^{K+r}$ at $I$. All high input extensions of $Z$
are available when forming the event. The 3-adic units are just a
convenient way of using compatible uniform measures at these precisions.

Write $\mu$ for discounted mass. For fixed $j,Z,r,x$ and an assigned
word, the image at $A$ before discarding is a cylinder modulo
$3^{n-r}$ of uniform unit measure $3^r/(2M)$. The higher trits
are carried bijectively to this cylinder, as the affine numerator
has multiplier $2^b$ and the denominator is $3^r$. Averaged over
the $F$ words, at least fraction $\eta$ of the cylinder measure
survives, by counting first on each input extension. At each $(j,A)$
the multiplicity is at most $3^{r+1}F$. Indeed $A$ specifies $x$,
there are $3^{r+1}$ possible initial slices, and each assigned
word on a slice determines at most one input for this $A$.
The sum over the six choices of $x$ contributes
$6\operatorname{mean}c_j$. The factor
$6F\cdot3^r/(2M)$ divided by the multiplicity is $1/M$.
Combining with the lower density bound gives
$$
 \mu(E_r)\ \ge\
 \frac{\eta}{M C_*}\sum_{(j,Z)\in S_o}m(j)\operatorname{mean} c_j
 \ \ge\ \frac{\eta\,2^{-\sigma}}{M}
  2^{H(W\mid O=o)-H(P)-K_o}.
$$
The last step is Jensen on the uniform support. This is the point
where prescribing all six classes pays for the mean.

Sum these inequalities with weights $t^r$. For the upper bound
regroup the reference histories by **total** mark count $k=r+q$.
For given $k$ a history determines $r$, even if several input words
work. Thus the weight is $t^k$ and there is no factor counting
possible splits. The reference trajectory read backwards is a legal
continuation from $A$. When $k<n$, $2^s U$ belongs to the failure set for
$(n-k,C_0)$, since otherwise the original path would succeed.
Multiplication by $2^s$ permutes the two unit digits and preserves
uniform measure on each corresponding fiber. Thus the proportion
of possible $U$ is at most $2^{-X(n-k,C_0)}$. For $k\ge n$ use $X=0$.

Write $N_T=2^T S_T$. For a compatible input put
$$
 W'=W+(2^T i-3^k y-N_T)/3 .
$$
Indeed $2^T I-N_T=3^k U$ on compatible paths in the
3-adic integers. Substituting $I=i+3Z$ and $U=y+3V'$ proves
integrality and $O+W'\equiv 3^k V'\pmod M$. With $k,U$ fixed
the term $3^k y$ is fixed. Thus $W'$ lies in an interval of length
$2^T(1+\epsilon)$ where $\epsilon$ is the bound for $S_T/3$ on
the relevant line. For the fifth line this is $B/3$.
The congruence leaves at most $2^T(1+\epsilon)/M+1$ choices.

At fixed $U,k$ the residue of $W'$ modulo $2^d$ on compatible paths
is
$$
 J-3^{k-1}\left(y+\sum_{\nu=1}^q 3^{-\nu}2^{h_\nu'}\right)
 \pmod{2^d},
$$
where $h_1'<\cdots<h_q'$ are the mask positions numbered from
zero in reference order. The opening contributes a multiple of $2^d$
to the numerator. Compute this expression with the fixed parameter
$k$ on **all** masks, using modular inverses. Its next bit is the
fair XOR plus a bit determined by previous pairs and $U$. Therefore
before discounting each residue has probability $2^{-d}$, and
restriction to compatible paths can only reduce this bound.
Integrating over $U$ and enlarging the sum gives
$$
 \sum_{r=r_0}^R t^r\mu(E_r)
 \le\frac{2^b}{M}(1+\epsilon+M/2^T)
       \sum_{k\ge r_0}t^k2^{-X(n-k,C_0)} .
$$
In particular the upper bound remains valid when the actual number
of marks exceeds the original precision.

Put $Z_t(l)=(1-t)\sum_{j\ge0}t^j2^{-X(l-j,C_0)}$. The opening
constants obey $\log((1+\epsilon+M/2^T)/\eta)\le e$, checked in
[the rational check](evidence/util/whole.py). Taking logs, averaging over $o$, and using
the two entropy identities gives
$$
 (1-g)(\delta-\delta_O)\ \ge\
 -\log Z_t(n-r_0)+\log(1-t^{R-r_0+1})-\sigma-ad-e-gP_b .
$$
Indeed the average exponent on the lower bound is
$b-ad-gP_b-(1-g)(\delta-\delta_O)$, and the geometric
prefactor $t^{r_0}/(1-t)$ cancels. The nonnegative $\delta_O$
can be dropped. This normalized geometric
sum is why there is no separate logarithmic penalty for the mark count.

## From the comparison to the integer replay

Start with the [two variance tables](variance.md) and the
[tilted table](tilted.md). Use the same padding rule of up to twelve additional marks per tick
of 31 shortcuts. Clock arguments can be rounded down to a tick by
padding the beginning of the continuation with doublings. Each
opening test is a separate comparison, so these pads can differ.
Use the [opening tests](variance.md)
on the same uniform subset as in the comparison. The first controls
the initial 26 positions after the five doublings. The next two use
the tests ending at clocks $62$ and $b+5$. Write $D_0$ for the smaller
of 900 and $\lfloor X(n,C-31)\rfloor+3$. For each of the latter two
tests let $d_i$ be that ending clock and let
$$
 W_i=-\log\sum_q A_{i,q}2^{-X(n-q,C-31\lceil d_i/31\rceil)}.
$$
With $\delta<D_0$ their bound is
$$
 P_b\le4.124(\delta-X(n-5,C-31))+.0018+
 \sum_i\left((\delta-W_i)/\beta_i+.532\,2^{D_0-K_i}\right).
$$
Use $K_i\ge D_0$ or the uncapped version omitting the last term.
The branch weights include the carry costs. Each difference multiplied
by a coefficient rounded upward is nonnegative. For each allowed count
one fixed word per slice sends uniform input to uniform output on a
prescribed digit and preserves failure. This upper bounds the fraction
of the input subset by the corresponding continuation bound.
The opening weights sum to at least one.

Write the resulting line as $P_b\le s\delta-p$ and let $H_*$ denote
the terms preceding $-gP_b$ in the sweep inequality. Then
$$
       \delta\ge(H_*+gp)/(1-g+gs).
$$
Take the minimum of this number, $D_0$ and the applicable cap,
and round down. Subtract $40/65536$ for deletion. Indeed if the
original deficit were less than the proposed result, the surviving
set would be nonempty and its deficit strictly below all three bounds.
This contradicts the displayed inequality. This argument works on
each digit independently.

[The integer recurrence](evidence/util/whole.cpp) uses $1/65536$ bit units. The geometric
sum for each price is computed by
$Z_t(l)=(1-t)2^{-X(l,C_0)}+t Z_t(l-1)$ with initial value one
below $l=2344$. [The rate check](evidence/util/rates.py) rounds both coefficients
up in units of $2^{-30}$ and checks them by integer powers.
It charges the finite range by using the **upper** approximation
to $t$ in $-\log(1-t^{R-r_0+1})$, with upper rounding in the
repeated squaring for the log. Products, shift alignment and sums
round masses upward, and the lower exponential table is used for
converting back to lower bounds on deficits. The initial root is
bracketed by integer powers as in the [earlier implementation](sweep.md).
The search can skip any cells, prices or openings. It uses only
earlier ticks to prove each new entry.

## Crossing and counting

The [replayed entry](evidence/main.py) gives $n=4149$, $C=51212$ and
$$
 X(n,C)\ \ge\ 27767429/65536
       =423.6973419189453125
       >62+.055\cdot1.585n=423.689075 .
$$
Set $Q=3^n$ and $H=\log(24Q)$. Since $319<H<9000$, the
[paired tree with the shorter height bound](segments.md)
gives incomparable digit-two crossings $24Q\le u<1536Q$. On a
subset of mass greater than $.16$ they have visiting probabilities
$m_u\le2^{60}u^{-.945}$ and at most $6000+8H/3$ secondary edges.
The [residue sum](paired.md)
limits the mass at all failed residues on that digit to
$$
 (Q/3)2^{-X(n,C)}2^{60}Q^{-.945}\cdot .873<.873/12 .
$$
More than $1/12$ remains.

Choose one successful receiver $v$ above each retained $u$.
The [fixed clock](opening.md) keeps them nonperiodic and incomparable. Their mark counts satisfy
$1749\le R'\le1919$, whence $2^{C-2R'}u\le v\le2^C3^{-R'}u$.
Since $1/u\ge m_u2^{-60}(1536Q)^{-.055}$ and $1536^{.055}<3/2$,
$$
            \sum_v1/v>2^{-C}3^{1749}Q^{-.055}2^{-60}/18 .
$$
The total number $r$ of odd departures through one is bounded by
$1919+6001+8H/3<25500$. The [shorter pack and deadline test](deadline.md) apply since
$$
 26121+.41504r<36705<53953<C-2\cdot1919+4+1.58496n<\log v .
$$
Also $\log v<C+3815$. For $\log N\ge C+3815+399922=454949$,
the [visit-pack count](deadline.md)
applies to each lift. The counted paths for distinct lifts are
disjoint by incomparability. This gives $A(N)\ge N2^{-266}\sum_v1/v$ with both deadlines.
The exponent cost is strictly below
$$
 51212-1.58496\cdot1749+.055\cdot1.585\cdot4149+60+4.17+266
 =49131.764035 .
$$
For $2000\le\log N<454949$ the [direct count](band.md)
costs at most $.0852\log N+14<38776$ bits. Below that range the
claimed floor is zero. The [limiting argument](limit.md)
uses 72 in place of 266, saving 194 bits.

Thus $A(N)\ge\lfloor N/2^{49132}\rfloor$ for every positive integer
$N$ under the shorter pack hypothesis. Under the central mass and
shape assumptions the limiting cost is below $48937.764035$, giving
$\rho>2^{-48938}$.
