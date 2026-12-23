---
name: theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/_proof
desc: |
  Bound the sum over first arrivals on each signed rational lattice.
  Only negative laps expand. Shifting the first gap handles factors
  of two in either the numerator or the denominator.
tags: []
sources: []
created: 2026-12-22T23:04:28Z
updated: 2026-12-22T23:07:47Z
---

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/_index|L14202]].
The proof uses elementary arithmetic. First we identify the
codings that guarantee divergence. For the converse we bound
all first arrivals, including ones that change sign.

## The gap word and its terminal value

For $w=(g_1,\ldots,g_n)$ write $G_j=\sum_{i=1}^j g_i$, $G_0=0$.
Expanding the composition with $F_{g_1}$ outermost gives
$$
 F_w(y)=\frac{H_w+3^ny}{2^{G_n}},\qquad
 H_w=\sum_{j=1}^n3^{j-1}2^{G_n-G_j},\qquad M(w)=3^n2^{-G_n}.
 \tag{1}
$$
Thus $F_w(\mathbb Z_3)=F_w(0)+3^n\mathbb Z_3$. Membership is
equivalent to legality of all the successive $B_{g_i}$ starting
at $a$. Indeed these operations undo the composition in order,
and each $F_g$ takes $\mathbb Z_3$ into itself. The terminal
value $y$ may be divisible by three, including $y=0$. Such
a word counts even though it cannot be prolonged. At each
fixed length $n$ even the sum without the legality condition
is finite, equal to $(3^\sigma/(2^\sigma-1))^n$.

An infinite coding determines the unique common point of its
nested cylinders, of radii $3^{-n}$. For a nonempty word $v$
of length $l$, the address coded by repetitions of $v$ is the
fixed point
$$
 z_v=\frac{H_v}{2^{G_l}-3^l}.
 \tag{2}
$$
The numerator is positive and odd by its last term, and prime to
three by its first term. The denominator is odd and prime to three.
The same holds for each cyclic shift. If $v$ starts with $k$ and
$v'$ shifts this letter to the end then $z_v=F_k(z_{v'})$.
As $z_v$ has 2-adic valuation zero, $v_2(3z_{v'}+1)=k$.
Hence $U(z_{v'})=z_v$ and all these points are periodic.
Their sign is negative exactly for $M(v)>1$.

Conversely a negative periodic point of $U$ gives a word $v$
by reading its incoming gaps around the cycle backwards. The
point satisfies (2), so $M(v)>1$. Adding a finite prefix $w$
to the periodic coding sends its address to $F_w(z_v)$ by (1).
This proves the equivalence of the two coding descriptions.
At $a=F_w(z_v)$ the words $wv^j$, $j\ge0$, contribute
$M(w)^\sigma M(v)^{j\sigma}$ each. They already give divergence.

## First arrivals with odd numerator and denominator

Let $z=m/d$, with $m$ a signed odd integer, $d>0$ odd and
$3\nmid d$. Keep $d$ fixed. An inverse step at $m/d$ is legal
precisely when
$$
 x=(2^k m-d)/3
$$
is integral. Then $x$ is odd and nonzero. On signed integers use
the shortcut $T_d(u)=u/2$ for even $u$, $(3u+d)/2$ for odd $u$.
Since $3\nmid d$, $3u+d$ never vanishes. The next odd site
from $x$ is exactly $m$, after $k$ shortcuts. Indeed
$3x+d=2^k m$ and $m$ is odd, so $U(x/d)=m/d$ as well.
Thus each legal word at $z$ describes a forward path ending at
$m$, with the gaps read in reverse. Conversely each such path
from an odd source gives a legal word. A positive target can have
negative sources, for instance $B_1(1/5)=-1/5$.

Count first arrivals at $m$, including the empty path from $m$.
Each signed odd source contributes at most once by determinism.
Every shortcut site up to and including the first hit is distinct.
Indeed a repeat would shift the terminal hit back by the duration
of the repeat, and $m$ is odd so this would also be an earlier
hit at an odd site.

We show that on any such segment $u_0,\ldots,u_L$,
$$
 \sum_{i=0}^L\frac1{|u_i|}\le C_d.                              \tag{3}
$$
All sites are nonzero. In the two intervals
$2^b\le |u|<2^{b+1}$, $b\ge1$, each sign gives a complete
residue system modulo $2^b$. The $b$ departure parities for
$T_d$ biject with these residues. Two starts differing by an
odd multiple of $2^j$ have the same first $j$ parities. Each
common step halves the difference and on odd inputs multiplies
it also by three. At date $j$ their difference is odd. The two lifts
of any residue modulo $2^j$ therefore give the two choices for
the next bit.

Give a word with $J$ odd departures weight $(3/2)^J$. The total
weight for each sign is $(5/2)^b$, so at most
$$
  2\left(\frac{5/2}{(3/2)^{3/5}}\right)^b
$$
sites in the two intervals have $J>3b/5$. Of the remaining
sites, put aside at most the last $b$ dates of the segment.
The others have distinct images $u_{i+b}$ on the segment.
The homogeneous part of each image has magnitude at most
$2\cdot 3^J$. Each odd step adds $d/2$, so ignoring subsequent
even halvings bounds the total addition by
$$
 \frac d2\sum_{j=0}^{J-1}(3/2)^j=d((3/2)^J-1).
$$
The images are therefore nonzero integers of magnitude at most
$(2+d)3^{3b/5}$, giving at most $2(2+d)3^{3b/5}$ such sites.
The two exponential bases in the site count
are below two, by $5^5<2^7\cdot 3^3$ and $3^3<2^5$.
Divide the counts, including the last $b$ dates, by $2^b$ and
sum in $b$. The two sites of magnitude one cost at most two.
This proves (3) uniformly in the segment.

If the source is $x$ and the path corresponds to $w$, telescope
the ratios of absolute values to get
$$
 M(w)=\frac{|m|}{|x|}
       \prod_{\substack{i<L\\u_i\ \mathrm{odd}}}
              \left|\frac{3u_i}{3u_i+d}\right|
 \le K_d\frac{|m|}{|x|}.                                      \tag{4}
$$
For $|u_i|\le d$ take the product of the larger of one and
each possible factor, using distinctness. For $|u_i|>d$ the
logarithm of a factor is at most
$-\ln(1-d/(3|u_i|))\le d/(2|u_i|)$, so (3) bounds the rest.
The first arrivals contribute at most
$$
  (K_d |m|)^\sigma\sum_{x\in\mathbb Z\setminus\{0\}} |x|^{-\sigma}
  <\infty
$$
since $\sigma>1$.

Further visits occur only if $m$ is periodic. In that case
append any number of full laps to the forward first arrival.
Each lap multiplies the weight by the $\sigma$ power of the
lap multiplier. Positive sites remain positive, so no cycle
mixes signs. On a positive lap each factor in (4) is less
than one. On a negative lap $3u_i+d<0$ at every odd departure
and each factor exceeds one. The ratio $|m|/|x|$ is one for a
lap. Thus the geometric sum converges in the positive case
and diverges in the negative case. This proves the converse
at $z=m/d$.

## Shifting the first inverse gap

Every nonzero rational address has the form $a=2^e z$ with
$z$ as above and $e\in\mathbb Z$. For $e\ge0$ we have
$B_g(a)=B_{g+e}(z)$. The nonempty words at $a$ therefore
correspond exactly to nonempty words at $z$ whose first gap
exceeds $e$. Reduce that gap by $e$ and multiply the weight
by $2^{e\sigma}$. First arrivals still give a finite sum.

If $z$ is periodic, the inverse words for visits after the
first all begin with the gap from the unique cycle predecessor
of $z$. Hence they survive the restriction exactly when that
gap exceeds $e$. Divergence requires a negative cycle and this
strict inequality. In that case reduce the first letter of
the repeated inverse lap just once, leaving the expanding
periodic tail. In particular $-1$ has incoming gap one, so
$V_\sigma(-1)=\infty$ and $V_\sigma(-2)<\infty$.

Now let $e=-h<0$. Splitting by the first letter gives
$$
 \begin{aligned}
 V_\sigma(a)={}&1+2^{-h\sigma}(V_\sigma(z)-1)\\
 &+\sum_{\substack{1\le g\le h\\ B_g(a)\in\mathbb Z_3}}
           (3/2^g)^\sigma V_\sigma(B_g(a)).
 \end{aligned}                                                \tag{5}
$$
Indeed $g>h$ corresponds to $g-h$ at $z$. If this part diverges,
increase the first gap of the coding at $z$ by $h$. For the
finite list $g\le h$ the new address is
$$
 B_g(a)=\frac{m-2^{h-g}d}{3\cdot2^{h-g}d}.
$$
On a legal step the factor three cancels. The result is zero
or has denominator with exponent of two at most $h-g<h$.
At zero no first step is legal and $V_\sigma(0)=1$. Thus if
the sum over $g\le h$ in (5) is infinite, induction on $h$ gives
an expanding periodic tail at one of the nonzero successors.
Prepend the corresponding $g$ to obtain the coding at $a$.
This finishes the converse.

## Examples and the probability identity

The case $e\ge0$ shows finiteness at every positive rational
address with odd denominator. The address $1/8$ is a pole since
$$
 B_1(1/8)=-1/4,\qquad B_3(-1/4)=-1,\qquad B_1(-1)=-1.
$$
Each ternary unit admits legal prefixes of any length ending at
a unit. Since $2$ generates the units modulo nine, at each
current unit $u$ choose $g$ with $2^g u\equiv4\bmod 9$.
Then $B_g(u)\equiv1\bmod 3$. For
such a prefix $w$ of length $n$, $F_w(1/8)$ is a positive
dyadic pole in the same residue class modulo $3^n$, by (1)
and the displayed coding. This proves the density assertion.

By (1), the event defining $\mu_n(a)$ is the disjoint union
of the events specifying a legal first word of length $n$ at
$a$. Under the stated law each word has probability
$2^n3^{-G_n}$. For $s=\log_2 3$,
$$
  C^n 2^n3^{-G_n}=(3^n2^{-G_n})^s .
$$
Summing proves the probability identity, including the empty
word. Since $A_n(a)\ge1$, finiteness after division follows
at positive odd integers from finiteness before division.

For all other rational addresses write $a=p/q$ in lowest terms,
$q>0$. We have $q A_n(a)=p+k3^n$ with integral $k$. Equality
with $k=0$ would make $a$ a positive odd integer, and $k<0$
is impossible for large $n$. Thus $A_n(a)\ge 3^n/(2q)$
eventually. Since $3^5<2^8$, we have $1<s<8/5$ and
$s^2-s-1<0$. Hence $C=2^{s^2-1}<3$. The remaining terms
are at most $2q(C/3)^n$, proving summability at this fixed
address even when $V_s(a)$ diverges.
