---
name: theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/_proof
desc: |
  Entropy gives access to every binary class. Counting predecessors
  gives positive upper density, and a comparison of reciprocal sums
  rules out a missed target. A finite table controls return times.
tags: []
sources:
  - "A. V. Doumas and V. G. Papanicolaou, A randomized version of the Collatz 3x+1 problem, Statistics & Probability Letters 109 (2016), 39–44, arXiv:1503.03658v1, Remark 2 (questions on two and three increments)"
created: 2026-12-23T22:00:39Z
updated: 2026-12-23T22:00:39Z
---

# theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/_proof

***

For [[theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/_index|L14509]]
write $\mathcal O$ for the odd positive integers. We use
$v_a(x)=\nu_2(3x+a)$ and $S_a(x)=(3x+a)/2^{v_a(x)}$.
The chain chooses $a$ independently at each step with common
law $p$. Use $\theta=\log_2 3$ and entropy $\mathcal H$
in bits. Write $H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)$, with
$0\log_2 0=0$, for binary entropy.

Let $R$ consist of the odd integers reachable from $1$ using
$S_1,S_3$. We first show that $R$ meets every odd class modulo
every power of two. A set with this property can have density
zero. We use a particular choice of predecessor to count integers
reached from one member of $R$ and obtain positive upper density.
Finally, if a single target were missing, a comparison of reciprocal
sums would force $R$ to have density zero.

## Separating two paths of the same duration

On $\mathbb Z_2$ take one shortcut step at a time. Halve an even input
and replace an odd input $x$ by $(3x+a)/2$ with $a=1$ or $3$.
A path of $t$ steps with $k$ odd departures acts on its starting
class by

$$
z\longmapsto\frac{3^k z+A}{2^t}.
$$

Compare paths by the real number $W=A/3^k$. The empty path
has $W=0$. Prepending a halving replaces $W$ by $2W$.
Prepending an entire move $S_a$ with divisor $q=2^{v_a(x)}$
acts on the offset by

$$
w\longmapsto\frac{a+qw}{3}.
$$

**Distinct affine maps.**
There is a closed and open subset $D_*$ of $\mathbb Z_2$ containing $1$
and a fixed length $B$ with the following property. From each
$z\in D_*$ a bit chooses between two blocks of $B$ shortcut steps
ending in $D_*$. The bit and the low $B+10$ bits of $z$ determine
the steps. For each fixed $z$, the $2^n$ choices of $n$ consecutive
blocks give distinct affine maps.

### Allowed moves

The odd states $-1,-3$ remain fixed if we always take the
move with divisor two. Start with all odd residues modulo $1024$
except these two. For a representative $0<r<1024$ and $a=1,3$,
use a move only if $q=2^{v_a(r)}\le16$. The divisor is then the
same on every lift. The possible successor residues are

$$
\mathcal S(r,a)=
 \left\{\frac{3r+a}{q}+\frac{3\cdot1024}q i\bmod1024:
                      0\le i<q\right\}.
$$

Allow the move if all these residues remain. Delete any residue
with no allowed move and repeat until the set stops changing.
Call the result $D$. The [finite calculation](evidence/_index.md)
gives $505$ classes. The omitted odd residues are

$$
149,\ 225,\ 339,\ 453,\ 681,\ 1021,\ 1023.
$$

In the following two calculations $a$ ranges over the moves
allowed in $D$.

### A small offset for the continuation

Starting at $V_0=0$, compute

$$
V_{i+1}(r)=\min_a
   \left\lceil\frac{a+q\max_{s\in\mathcal S(r,a)}V_i(s)}3
   \right\rceil .
$$

The check gives $V_{27}=V_{28}=V$ with $3\le V\le27$.
Choose a minimizing move, preferring the smaller increment in a tie.
For this move and every successor $s$ we have

$$
\frac{a+qV(s)}3\le V(r),\qquad
 \frac q3\le\left(1-\frac1{81}\right)\frac{V(r)}{V(s)}.
$$

The second bound follows from $a\ge1$ and $3V(r)\le81$.
A string of $b$ minimizing moves therefore sends an offset
$w\ge0$ to one at most

$$
27+9(80/81)^b w .
$$

Indeed its value at zero is at most $V(r)$ and the ratios of
successive values of $V$ telescope in the bound on the slope.

### Two disjoint intervals

Fix an odd $x\in\mathbb Z_2$ with $x\bmod1024\in D$. Apply the offset
map of each path of $21$ allowed moves from $x$ to $[0,32]$.
Two of the resulting closed intervals are disjoint.
To check this for all lifts of $r$ at once, start with
$I_0(r)=[0,32]$ and set

$$
I_{i+1}(r)=\bigcap_a
  \left(\frac a3+\frac q3
    \operatorname{conv}\bigcup_{s\in\mathcal S(r,a)} I_i(s)\right).
$$

Here the convex hull of the empty set is empty. If an offset
belongs to every path interval of length $i+1$ from a given input,
then after undoing any first move it belongs to every interval
for the remaining $i$ moves from the actual successor. Induction
puts the original offset in $I_{i+1}(r)$. Scaling endpoints by
$3^i$ gives an integer calculation. Just one $I_{20}(r)$ is
nonempty and all $I_{21}(r)$ are empty. The largest left endpoint
of the path intervals thus exceeds their smallest right endpoint.

### Blocks

Take

$$
D_*=\{2^j x:0\le j\le3,\ x\in\mathbb Z_2,\ x\bmod1024\in D\}.
$$

Use the initial $j$ halvings. Take the first disjoint pair of
paths in lexicographic order and let the bit select one path.
Continue with minimizing moves until time $B$. If time runs out
partway through a move, at most three halvings remain until the
next odd state. The endpoint is therefore in $D_*$. Each candidate
path takes at most $84$ shortcut steps in addition to the initial
$j\le3$ halvings. For $B\ge87$ the low $B+10$ bits suffice, since
each shortcut consumes one bit of precision and each decision
uses at most ten.

We choose $B$ so that the offset after the selected path lies
in $[0,32]$ even when further blocks follow. The initial halvings
and the selected path send $w\ge0$ to a value at most $C(1+w)$
for an absolute $C$. Put $H=33C$. A final incomplete move sends
$w$ to at most $1+16w$. There are at least
$\lfloor(B-87)/4\rfloor$ complete minimizing moves after the
selected path. Choose $B$ large enough that

$$
27+9(80/81)^{\lfloor(B-87)/4\rfloor}(1+16H)\le32.
$$

Working backwards from the empty continuation now bounds the
offset at each block start by $H$ and the offset after each
selected path by $32$.

At the first different bit the two offsets lie in disjoint
intervals after we prepend the selected paths. All preceding
moves act by the same injective maps. Thus the final values
of $A/3^k$ differ.

## Reaching each odd binary class

**Access to binary residues.**
For every $d\ge1$, the set $R$ meets every odd class modulo $2^d$.

Let $K$ be the closure in $\mathbb Z_2$ of the states reachable from $1$
by shortcut steps with increments $1,3$, including the intermediate
even states. Each shortcut map is continuous and preserves $K$.
Suppose for a contradiction that $R$ misses an odd residue modulo
$2^d$. Then $K$ misses it too, since every reachable odd state
belongs to $R$.

Use a fresh fair bit at each block in the preceding construction. Both
choices preserve the compact set $K\cap D_*$ and are continuous
on it. Take the arithmetic means of the laws at the first $m$
block starts, starting at $1$. A subsequence converges weakly by
compactness. Applying one more block changes the mean by at most
$2/m$ on functions bounded by one, so the limit is stationary.

Let $X$ have this law. Write $L_h$ for its low $h$ bits and $V_h$
for the following $d$ bits. Put

$$
e_h=\mathcal H(V_h\mid L_h).
$$

For each possible $L_h$ the conditional law of $V_h$ omits a value.
Indeed, apply $h$ ordinary shortcut steps with increment one.
The low $h$ bits determine all the formulas. Modulo $2^d$ the
output is a permutation of $V_h$ with odd slope, and the output
lies in $K$.

After $n$ blocks we have

$$
t=nB,\qquad Y=\frac{3^kX+A}{2^t}.
$$

By stationarity $Y$ has the law of $X$. Given $L_{t+10}$, the
$n$ bits determine distinct pairs $(k,A)$, so

$$
\mathcal H(k,A\mid L_{t+10})=n.\tag{1}
$$

We estimate the same entropy by reading the digits of $A$.

For $h\ge t+10$ condition on

$$
L_h,\quad k,\quad A\bmod2^h.
$$

The following $d$ bits of $A$ have some conditional law $s$.
They are conditionally independent of $V_h$, since the block
choices are independent of $X$ and use no further input digits.
Let $p$ be the conditional law of $3^kV_h\bmod2^d$. This is a
permutation of the law of $V_h$ given $L_h$ alone. The data give
the low $h-t$ bits of $Y$. The following $d$ bits have law
$p*s$ up to translation, where the convolution is modulo $2^d$.
By concavity and the conditioning inequality,

$$
0\le \mathbb E\bigl[\mathcal H(p*s)-\mathcal H(p)\bigr]\le e_{h-t}-e_h .
$$

Taking $n=1$ shows that $e_h$ decreases weakly in each class
modulo $B$ from $h=10$ on. Thus the upper bound tends to zero
uniformly in $n$ as $h-t$ tends to infinity.

If the entropy gain vanishes, strict concavity makes all translates
of $p$ by elements of the support of $s$ identical. If that support
meets both parities, an odd difference generates the whole group,
forcing $p$ to be uniform. Yet $p$ has a zero entry. By compactness,
for every $\epsilon>0$ the gain has a positive minimum on pairs
with a zero entry in $p$ and parity entropy of $s$ at least
$\epsilon$, whenever this set is nonempty. The expected parity
entropy is at most $\epsilon$ plus the probability of this event,
which tends to zero for fixed $\epsilon$. We have proved

$$
\mathcal H\bigl(\text{bit }h\text{ of } A\mid
             L_{t+10},k,A\bmod2^h\bigr)=o(1)
                  \qquad(h-t\to\infty),
$$

numbering bits from zero. We may replace $L_h$ by $L_{t+10}$
because the conditional law of $(k,A)$ given the input uses
only $L_{t+10}$.

The affine recursion gives $0\le A\le3(3^t-2^t)<2^{2t}$ for large
$t$. The first $t$ bits of $A$ are fixed by $k,L_t$ since $Y\in\mathbb Z_2$.
Recording $k$ costs at most $\log_2(t+1)$ bits. Allow ten more bits
and sum the last estimate through bit $2t-1$. The chain rule gives
$\mathcal H(k,A\mid L_{t+10})=o(t)$, contrary to
(1) since $n=t/B$.

## A predecessor with three branches

Index the odd state $2z+1$ by $z\ge0$. Choose one predecessor
by the rule

$$
F(3u)=4u,\qquad F(3u+1)=2u,\qquad F(3u+2)=2u+1 .
$$

The state indexed by $F(z)$ reaches that indexed by $z$ in
one move. The respective increments are $1,3,1$ and the divisors
are $4,2,2$. In the index coordinate these three branches read

$$
F(z)=\frac{2^g z-b}3,\qquad
           (g,b)=(2,0),\ (1,2),\ (1,1).
$$

An itinerary of $\ell$ branches acts by

$$
z\longmapsto 2^G3^{-\ell}z-U,\qquad
              G=\sum g,\quad U=N/3^\ell
$$

with $N$ a nonnegative integer. Each branch maps its class in
$\mathbb Z_3$ bijectively onto $\mathbb Z_3$. Thus the itinerary specifies
one input class modulo $3^\ell$, given by $2^Gz\equiv N\bmod3^\ell$.
In particular $G,N$ determine the itinerary. For a desired final
index $x\ge0$ the itinerary occurs precisely when

$$
U\equiv-x\bmod2^G.
$$

Indeed $z=(3^\ell x+N)/2^G$ is then a nonnegative integer in
the required class, and $F$ preserves nonnegativity.

Choose the branches independently and uniformly, and read them
in reverse order. The first $j$ letters in this order give the
decomposition

$$
U=U_j+2^{G_j}3^{-j}U',\tag{2}
$$

where $U_j,G_j$ refer to those letters and $U'$ to the independent
remainder. The mean exponent per letter is $\alpha=4/3$. The
entropy per letter is $\theta=\log_2 3>\alpha$. We use this
strict inequality to control two digits beyond the congruence
that specifies the final index.

**Two further bits.**
In the joint law of $G$ and $U\bmod2^{G+2}$, replace the bits in
positions $G,G+1$ by independent fair bits, independent also of
the retained data. For each $A>0$ the total variation distance
between the two laws is $O_A(\ell^{-A})$.

Write $U[h]$ for bit $h$ of $U$ in $\mathbb Z_2$, starting at zero.
For a fixed position define

$$
J_h(\ell)=
        \mathbb E\left[\mathbb E\left((-1)^{U[h]}\mid G,U\bmod2^h\right)^2\right].
$$

First we bound the sum over positions. By (2) for
$j=1$, the real mean of $U$ is at most three, since
$\mathbb E(b/3)=1/3$ and $\mathbb E(2^g/3)=8/9$. Put $m=\lceil\theta\ell\rceil$.
Multiplication by $3^\ell$ recovers $N\bmod2^m$ from $U\bmod2^m$.
The quotient $\lfloor N/2^m\rfloor$ is at most $U$, so its entropy
is at most four by comparison with the probabilities $2^{-j-1}$
on $j\ge0$ by the entropy comparison inequality. Since $G$ costs at
most $\log_2(\ell+1)$ bits and the itinerary has entropy
$\theta\ell$, we get

$$
\mathcal H(U\bmod2^m\mid G)\ge m-5-\log_2(\ell+1).
$$

By the chain rule and $(2p-1)^2\le 2(\ln2)(1-H_2(p))$, which
follows by differentiating twice,

$$
\sum_{h<m}J_h(\ell)\ll\ln(2\ell).\tag{3}
$$

### A fixed position

For all fixed $K,R>0$ we claim

$$
J_h(\ell)\ll_{K,R} h^{-R}
        \qquad(h\ge1,\ \alpha\ell\ge h-Kh^{2/3}).\tag{4}
$$

The bound for $R=0$ is immediate. We increase $R$ by $1/2$
at a time, proving each estimate for every fixed $K$.

Choose $\alpha<c_0<c_1<c_2<c_3<\theta$ and put
$m=\lfloor h/(2c_2)\rfloor$. Split the reversed word into
three pieces of lengths $p,m,q=\ell-p-m$. We average over the
$\asymp h$ integers $p$ satisfying

$$
c_1 m\le h-\alpha p\le c_2m .
$$

Here $p\asymp h$ and
$\alpha q\ge(c_1-\alpha)m-Kh^{2/3}>0$ for large $h$.

Reveal the first piece and all three exponent totals. Call the
first two totals $G_p,G'_m$ and write

$$
t=h-G_p,\qquad u=t-G'_m.
$$

Apply Hoeffding's inequality to the counts
of letters with $g=2$ in the first two pieces. We obtain

$$
\Pr\!\left(\max\{|G_p-\alpha p|,|G'_m-\alpha m|\}>h^{2/3}\right)
     \ll\exp(-c h^{1/3}).
$$

Outside this exceptional event,

$$
c_0m\le t\le c_3m,\qquad u\asymp h,\qquad
       \alpha q\ge u-(K+2)h^{2/3}.
$$

Reveal the bits below $t$ in the middle offset and those below
$u$ in the last offset. In the exceptional case reveal everything.

These data determine the bits below $h$ in $U$. Outside the
exceptional case, (2) expresses bit $h$ as the sum
modulo two of a known carry and the next bit of each remaining
piece. The factors involving powers of three are odd units.
The two bits are conditionally independent, so their squared
biases multiply. Revealing extra data can only increase the
mean squared conditional bias, by convexity.

With the first two pieces fixed, the mean last factor is
$J_u(q)\ll h^{-R}$ by induction, with a larger fixed $K$ since
$u\asymp h$. Drop the restriction on the deviation of $G'_m$
when bounding the remaining nonnegative factor. Its mean given
the first piece is $J_t(m)$. Thus apart from the exponential
error we have bounded $J_h(\ell)$ by a constant times $h^{-R}$
times the average over $p$ of

$$
\mathbb E\left[\mathbf 1_{\{c_0m\le h-G_p\le c_3m\}}J_{h-G_p}(m)\right].
$$

Use one infinite sequence of letters for all the prefixes.
The totals $G_p$ increase strictly. Each index in the sum
(3) for length $m$ occurs at most once, so the
average is $O((\ln h)/h)$. This proves the induction step.

### The two random positions

Except with probability $O(\exp(-c\ell^{1/3}))$ we have
$|G-\alpha\ell|\le\ell^{2/3}$. For each such total $g_0$ and
$h=g_0+i$, $i=0,1$, Cauchy--Schwarz gives

$$
\mathbb E\!\left[\mathbf 1_{\{G=g_0\}}
   \left|\mathbb E\!\left((-1)^{U[h]}\mid G,U\bmod2^h\right)\right|\right]
   \le\sqrt{J_h(\ell)}.
$$

Replace the higher bit first, so the conditioning bits are still
unchanged at each replacement. The contribution from $G=g_0$ to
the total variation distance at that step is half the left side.
Sum over the possible totals and use
(4) with $R$ arbitrarily large.

## Counting the reachable integers

**Many reachable states.**
The set $R$ has positive upper density.

The congruence $U\equiv-x\bmod2^G$ selects the itineraries for
which $F^\ell(z)=x$ has an integer solution. Each gives a state
$2z+1$ reachable from $2x+1$. To control the weight $2^G$, we
bound partial sums of the exponents before replacing digits.

Fix $\alpha<\beta<\theta$. Call a reversed itinerary
*guarded* if

$$
G_i\le\beta i+C\qquad(1\le i\le\ell).
$$

Choose $C$ large enough that the guard holds with probability
at least $1/2$ at every length. This is possible since
Hoeffding's inequality bounds the probability
of failure by

$$
\sum_{i\ge1}\exp\bigl(-2((\beta-\alpha)i+C)^2/i\bigr),
$$

which tends to zero as $C\to\infty$. On a guarded word,

$$
U=\sum_{i=1}^{\ell}\frac{2^{G_{i-1}}b_i}{3^i}
        \le \frac{2^{C+1}}{3-2^\beta}=M,\qquad G_0=0 .
$$

For $x\in\mathbb Z_2$ put

$$
P_\ell(x)=
       \mathbb E\left[2^G\mathbf 1_{\rm guarded}
                    \mathbf 1_{\{U\equiv-x\bmod2^G\}}\right].
$$

### The cost of two more bits

For $j=1,2$ and any $c_G\in\mathbb Z_2$ depending on the total, the
change in $P_\ell(x)$ is $O(\ell^{-2})$, uniformly in $x,c_G$,
if we replace the congruence and weight by

$$
U\equiv -x+2^G c_G\bmod2^{G+j},\qquad 2^{G+j}.
$$

To see this, choose $0<\sigma'<\sigma<1$ close enough to one that

$$
\beta\sigma'+2(1-\sigma')<\theta\sigma'.
$$

Set $p=\lfloor\sigma\ell\rfloor$, $p'=\lfloor\sigma'\ell\rfloor$.
First impose the guard only through $p$. Fix the last $\ell-p$
letters and the first total $G_p$. By (2),

$$
3^p U=N_p+2^{G_p}U'.
$$

Thus the test prescribes one class for $N_p$ modulo $2^{G+j}$,
also for $j=0$. At a fixed $G_p$ the integers $N_p$ are distinct
and in $[0,M3^p]$. Sum over prefixes with this value of $G_p$,
retaining mass $3^{-p}$ per prefix. Their weighted contribution
is at most

$$
2^{G+j}3^{-p}\left(1+\frac{M3^p}{2^{G+j}}\right)
                    = M+2^{G+j}3^{-p}=O(1).\tag{5}
$$

Indeed $G\le\beta p+C+2(\ell-p)$. The same estimate holds with
$p'$ in place of $p$.

Now apply the two-bit estimate to the last $\ell-p$ letters.
For each value of the last total and of the bits through the
two additional positions, the test summed over the first piece
is $O(\ell)$ by (5), since there are $p+1$ possible
totals $G_p$. Replacing the two bits costs $O(\ell^{-3})$,
say, in this weighted expectation. It leaves the test for $j=0$
unchanged. Given the first piece, the two totals and the lower
bits, each lift of a successful congruence has probability $2^{-j}$
after replacement. This cancels the factor $2^j$.

Restoring the full guard costs exponentially little. A failure
at $i>p$ after passing the guard through $p$ requires

$$
G_i-G_{p'}>\beta(i-p').
$$

This event concerns only the last $\ell-p'$ letters. Since
$i-p'\gg\ell$, the probability of any such event is exponentially
small. Apply (5) with $p'$ and sum over the first
total to obtain the same conclusion for the weighted cost.
This proves the asserted estimate.

### A positive limit

Appending a letter $(g,b)$ in reversed order adds $g$ to $G$
and $2^G b/3^{\ell+1}$ to $U$. Keeping the old guard gives
precisely the preceding test with

$$
j=g,\qquad c_G=-b/3^{\ell+1}.
$$

The extra guard condition at $\ell+1$ again costs exponentially
little by the estimate with $p'$. Averaging over the letter gives

$$
\|P_{\ell+1}-P_\ell\|_\infty\ll\ell^{-2}.
$$

The functions $P_\ell$ are locally constant. Their uniform
limit is continuous and has integral at least $1/2$ against
Haar probability on $\mathbb Z_2$, since the integral of $P_\ell$ is
the probability of the guard. The limit is positive on some
binary class. Refine that class to exclude zero. By
the access to binary residues there is an integer $x>0$ in the class with
$2x+1\in R$. Fix this $x$. Then $P_\ell(x)\gg1$ for large $\ell$.

### From weights to integers

Each contributing word gives a distinct positive index at that
length, with

$$
z=3^\ell 2^{-G}(x+U),\qquad F^\ell(z)=x,\qquad
       \frac1z\ge\frac{2^G3^{-\ell}}{x+M}.
$$

Reversing the moves shows that $2z+1\in R$. The reciprocal
sum at each large length is therefore bounded below by a
positive constant. A given $z$ occurs at only boundedly many
lengths. Indeed, at distance $i$ back from the endpoint its
index is at least

$$
3^i2^{-G_i}x\ge 2^{-C}(3/2^\beta)^i x,
$$

which exceeds $x$ for all sufficiently large $i$. If $z$ occurs
at two lengths, the longer trajectory already equals $x$ at
the shorter length because $F$ is deterministic. The difference
of the lengths is therefore bounded.

Summing through length $L$ gives a reciprocal sum $\gg L$ over
distinct indices at most $(x+M)3^L$. A set of density zero has
reciprocal sum $o(\ln X)$ through $X$ by partial summation.
This proves the lemma.

## A comparison of reciprocal sums

We compare the weighted sums of absolute differences along the
two moves with the corresponding sum over neighboring odd
integers.

**Differences at neighboring odd sites.**
Let $f$ be bounded on the positive odd integers. Suppose

$$
\sum_{x\ {\rm odd}}\frac{|f(x)-f(S_1x)|}{x}
 +\sum_{x\equiv3\bmod4}\frac{|f(x)-f(S_3x)|}{x}<\infty .\tag{6}
$$

Then

$$
\sum_{x\ {\rm odd}}\frac{|f(x)-f(x+2)|}{x}<\infty .
$$

If $f$ takes values in $\{0,1\}$, its support has relative
density zero or one among the odd integers.

Put $u(n)=f(2n+1)$ for $n\ge0$. For affine expressions $P,Q$
with positive integer slopes and nonnegative integer constant
terms, write $P\sim Q$ in this proof if

$$
\sum_{n\ge0}\frac{|u(P(n))-u(Q(n))|}{n+1}<\infty.
$$

This relation is transitive. We can substitute any such progression
for $n$, since the new and old weights are comparable on the
progression. We can also check a relation on finitely many classes
covering the indices.

On the progressions $8n+1,8n+3,4n+3$ apply $S_1,S_3,S_1$,
respectively. The hypothesis gives

$$
3n\sim4n,\qquad 3n+1\sim4n+1,\qquad 3n+2\sim2n+1.
$$

The first and third relations use $F$. For the second,
$S_3(8n+3)=6n+3$. We also have

$$
2n+1\sim4n+3,\qquad n\sim4n+2.
$$

Indeed $4n+3$ and $8n+7$ have the same $S_3$ image, and
$2n+1$ and $8n+5$ have the same $S_1$ image.

We claim that $n\sim2n+1$. For odd $n$ this follows from
$2m+1\sim4m+3$. For $n=3m,4m,3m+2$ the claim follows by
transitivity from the chains

$$
\begin{gathered}
    6m+1\sim8m+1\sim12m+2\sim3m\sim4m,\\
    3m+2\sim4m+3\sim6m+5 .
 \end{gathered}
$$

It remains to check $n=6m+4$. In the following two lines a star
marks an application of a case already proved. The smaller inputs
are respectively divisible by three, divisible by four and
congruent to two modulo three.

$$
\begin{aligned}
   6m+4 &\sim24m+18\overset{*}{\sim}48m+37\sim36m+28
                  \overset{*}{\sim}72m+57\sim54m+43,\\
  12m+9 &\sim48m+38\overset{*}{\sim}96m+77\sim144m+116
                  \sim108m+87\sim54m+43 .
 \end{aligned}
$$

Thus four consecutive indices reduce to three. Entry by entry,

$$
(4n,4n+1,4n+2,4n+3)\sim(3n,3n+1,3n+2,3n+2).
$$

For $D(N)=\sum_{j<N}|u(j+1)-u(j)|/(j+1)$ group the differences
in fours. In each group the new indices give three successive
differences and one zero. Replacing the three weights by $3/4$
times the corresponding weights at the new indices costs
$O((n+1)^{-2})$ since $u$ is bounded. Hence

$$
D(4N)\le\tfrac34D(3N)+O(1).
$$

Monotonicity gives $D(4N)=O(1)$, proving the first assertion.

In particular $4n\sim4n+2\sim n$, and $3n\sim4n$. Thus
$u(\lfloor4^k t\rfloor)$ converges for almost every $t>0$.
Indeed, integrate the absolute differences of successive terms
on a compact interval in $(0,\infty)$. At scale $k$ an index
$n=\lfloor4^k t\rfloor$ occupies length at most $4^{-k}\ll1/(n+1)$
and occurs at only boundedly many scales. Passing to the next
scale costs the difference between $u(n)$ and $u(4n)$ and at most
three adjacent differences. Their integrated sum over $k$ is finite.

Write $H(t)$ for the limit. Then $H(4t)=H(t)$ almost everywhere.
The same calculation with $3n\sim n$ gives $H(3t)=H(t)$ almost
everywhere. The function $s\mapsto H(4^s)$ on the unit circle
is invariant under translation by $\log_4 3$. Since this number
is irrational, each nonconstant Fourier coefficient vanishes.
Thus $H$ is constant almost everywhere. For binary $u$ this
constant is zero or one. Integrating over $[1,4]$ gives, by
dominated convergence, $o(4^k)$ exceptions on $[4^k,4^{k+1})$.
Summing these bounds, including the last partial interval, gives
the asserted relative density.

### Excluding missed sites

Suppose that the complement $S$ of $R$ among the odd positive
integers contains $y_0$. Every predecessor of a site in $S$ lies
in $S$. For this proof use the following auxiliary transition
probabilities $P$, adding the probabilities if the images agree.

$$
\begin{array}{c|cc}
        & S_1&S_3\\ \hline
    x\equiv1\bmod4 & 1&0\\
    x\equiv3\bmod4 & 1/3&2/3
\end{array}
$$

For every positive odd $y$,

$$
\sum_{x\ {\rm odd}}\frac{P(x,y)}x>\frac1y .
$$

Indeed, substitute $x=(2^v y-a)/3$ and replace $1/x$ by the
strictly smaller $3/(2^v y)$. The following table lists all
contributions with positive weight. For each residue class of
$y$ modulo three the sum of the weights times $3/2^v$ is one.

$$
\begin{array}{c|c|c|c}
 y\bmod 3 & a & v & \text{weight}\\ \hline
 1 & 1 & 2,4,6,\ldots & 1\\
 2 & 1 & 1 & 1/3\\
 2 & 1 & 3,5,7,\ldots & 1\\
 0 & 3 & 2,3,4,\ldots & 2/3
\end{array}
$$

Let $\epsilon>0$ be the surplus at $y_0$. Sum over $y\in S$
through $N\ge y_0$ and cancel the weights from $S\cap[1,N]$.
This gives

$$
\epsilon+\sum_{\substack{x\le N\\x\in S}}\frac{P(x,R)}x
    \le \sum_{\substack{x>N\\x\in S}}\frac{P(x,[1,N])}x .
$$

The contribution from $x>KN$ is $O(1/K)$ for $K\ge1$. Indeed,
on $B<x\le2B$ with $B=2^jKN$, a contributing $3x+a$ must be
divisible by the smallest power of two greater than $3B/N$.
There are at most $N/3+1$ such $x$ for each $a$. Sum over $j\ge0$.

With $K=1$ the right side is bounded. Since $R$ is closed under
both moves, the sum on the left now implies (6) for
$f=\mathbf 1_S$. Next fix $K$ so large that the contribution beyond
$KN$ is at most $\epsilon/2$. There must be at least
$\epsilon N/2$ members of $S$ in $(N,KN]$. Hence $S$ has
positive lower density. By the preceding comparison at neighboring sites its relative
density among the odds is one, contrary to the positive upper density proved above.

It remains to return to $1$. For $x>3$ one of $3x+1,3x+3$
is divisible by four. The corresponding move reaches a site at
most $(3x+3)/4<x$. From $3$ take $S_1$ twice to reach $1$.
Each finite path has positive probability when both increments
have positive probability.

## An exponential moment for the first return

Let $(X_n)$ be the chain with independent increments of law $p$.
For an odd target $y$ put $\tau_y^+=\inf\{n\ge1:X_n=y\}$. Write
$\mathbb E_x$ for expectation with $X_0=x$.

**Hitting and return times.**
Let $\mathcal A=\{1,3\}$ or $\{1,3,5\}$. For $p$ uniform on
$\mathcal A$, and for all laws on $\mathcal A$ sufficiently close
to uniform, each odd positive target $y$ admits a $z>1$ such that

$$
\mathbb E_x z^{\tau_y^+}<\infty
                  \qquad\text{for every positive odd }x .
$$

In particular every state has finite mean return time.

The number of divisions by two at one step depends on the low
bits of $x$. We correct it by the change of a bounded function
of those bits. Use the following values of $V$ on the odd
residues $1,3,\ldots,2^b-1$, in that order.

$$
\begin{array}{c|cc|l}
 \mathcal A & b & s & V \\ \hline
 \{1,3\} & 5 & 10 & (1,3,9,4,6,0,9,11,3,5,14,6,1,3,8,19)\\
 \{1,3,5\} & 4 & 5 & (3,0,5,1,4,0,3,3)
\end{array}
$$

For a representative $r$, put $w=\min(b,v_a(r))$ and set

$$
D_a(r)=s w-V(r)+
     \min_{\substack{u\ {\rm odd}\\ 2^wu\equiv3r+a\bmod 2^b}}V(u).
$$

For $x\equiv r\bmod2^b$ we have

$$
s v_a(x)+V(S_a x)-V(x)\ge D_a(r).
$$

Indeed, for $w<b$ the valuation is exact, and for $w=b$ every
odd successor residue is allowed. Direct substitution, also
checked in the [evidence](evidence/_index.md), gives

$$
\min_r\sum_{a\in\mathcal A}D_a(r)=
      \begin{cases}32&(\mathcal A=\{1,3\}),\\
                    24&(\mathcal A=\{1,3,5\}).\end{cases}
$$

Dividing by $s|\mathcal A|$ gives $8/5>\log_2 3$ in both cases.

We prove the result for any positive probabilities with

$$
\min_r\sum_a p_aD_a(r)>s\log_2 3 .
$$

This strict inequality persists in a neighborhood of each uniform
law. Put $H(x)=\log_2 x-V(x)/s$. Then

$$
H(S_a x)-H(x)\le\log_2(3+a/x)-D_a(r)/s .
$$

For every residue $r$ the function

$$
t\longmapsto
          \sum_a p_a 2^{t(\log_2 3-D_a(r)/s)}
$$

has value one and negative derivative at zero. Choose a common
$\delta>0$ at which all these finitely many functions are less
than one. Thus $W(x)=C2^{\delta H(x)}$, scaled so that $W\ge1$,
satisfies

$$
\mathbb E_x W(X_1)\le\lambda W(x)\qquad (x\notin K)
$$

for some $0<\lambda<1$ and a nonempty finite set $K$. For
$\tau_K=\inf\{n\ge0:X_n\in K\}$, stop $\lambda^{-n}W(X_n)$ at
$\tau_K$. Its expectation does not increase, so by monotone
convergence applied to $\lambda^{-\min(n,\tau_K)}$,

$$
\mathbb E_x\lambda^{-\tau_K}\le W(x).
$$

From each site of $K$ there is a path of positive length to $y$
by the reachability just proved. For $x=y$ take a move and then a path back.
Since $K$ is finite, the probability of a visit at times $1$
through $m$ is at least some $\eta>0$ throughout $K$, for one
fixed $m$. After these $m$ steps, wait for the first time $D\ge m$
with $X_D\in K$. The possible sites at time $m$ form a finite set,
so the entrance estimate gives $\sup_{x\in K}\mathbb E_x\lambda^{-D}<\infty$.
For some $1<z<1/\lambda$ sufficiently close to one,

$$
\max_{x\in K}\mathbb E_x[z^D\mathbf 1_{\{\tau_y^+>m\}}]
                              \le1-\eta/2 .
$$

Repeat the trial from $X_D$ after a failure, ignoring visits
during the waits. By independence of the future choices the
expected exponential weight of success on trial $j+1$ is at
most $z^m(1-\eta/2)^j$. The probability of perpetual failure
is zero. Summing and allowing the initial wait $\tau_K$ proves
the claim.
