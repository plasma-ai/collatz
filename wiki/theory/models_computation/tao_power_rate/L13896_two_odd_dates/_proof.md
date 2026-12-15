---
name: theory/models_computation/tao_power_rate/L13896_two_odd_dates/_proof
desc: |
  Split the square of the difference of two diagonal
  products between two integer factors. Compare their
  divisibility at two and three with their size. Count
  starts by the site and clocks at a tilted minimum.
tags: []
sources: []
created: 2026-12-15T14:48:03Z
updated: 2026-12-15T14:48:03Z
---

# theory/models_computation/tao_power_rate/L13896_two_odd_dates/_proof

[[theory/models_computation/tao_power_rate/L13896_two_odd_dates/_index|..]]

***

Use the notation of the [[theory/models_computation/tao_power_rate/L13896_two_odd_dates/_index|statement]].
Two positive rationals have the same class away from two and
three if their valuations agree modulo two at every larger prime.
For nonzero signed rationals use the valuations of their absolute
values.

## Comparing two products

Let $U,V$ be positive rationals with denominators powers of three.
Suppose
$$
 v_3(U)=-m,\quad v_3(V)=-n,\quad m,n>0,\qquad
 v_2(V)>l=v_2(U).
$$
Let $b,c$ be distinct positive integers. In this comparison only,
$b$ denotes an integer in the product. Put
$$
 r=v_2(4bc),\qquad e=v_2(2(b+c)),\qquad l>r+e,\qquad
 A=(U-b)(V-c),\quad B=(U-c)(V-b).
$$
Suppose $(U-b)(U-c)$ and $(V-b)(V-c)$ have the same class
away from two and three. We show that there are two nonzero
rationals $P,Q$ with odd denominators satisfying
$$
 \begin{aligned}
  3^{|m-n|}P&\in\mathbb Z,\\
  P+Q&=4bc-2(b+c)(U+V)+4UV,\\
  PQ&=(b-c)^2(U-V)^2,\\
  \max(|P|,|Q|)&\le4\max(|U-b|,|U-c|)\max(|V-b|,|V-c|).
 \end{aligned}                                                    \tag{3}
$$
One has valuation at two at least $2l-r$. The other differs from
$4bc$ by a nonzero number of valuation $l+e$ at two.

Indeed $A'=3^{m+n}A$ and $B'=3^{m+n}B$ are integers prime to
three and agree modulo $3^{\min(m,n)}$. They differ since
$(b-c)(U-V)\ne0$. Their binary valuations both equal $v_2(bc)$.
Thus $A'B'$ is a square up to sign. Its residue one modulo three
forces $A'B'=Y^2$ for an integer $Y$ prime to three. The two
integers $A'+B'\pm2Y$ have product $(A'-B')^2$ and difference
$4Y$. One therefore carries the entire power of three in that
product, at least $3^{2\min(m,n)}$. Divide both by $3^{m+n}$,
calling that one $P$ and the other $Q$. This gives (3).

The sum in (3) has binary valuation $r$, and the product has
valuation at least $2l>2r$. So the valuations are $r$ and at
least $2l-r$. Since $v_2(U+V)=l$, the sum minus $4bc$ has
valuation exactly $l+e<2l-r$. This proves the last assertion.

For any odd return path, as long as the sites exceed one, the
binary valuation of
$$
                         2^{G_i}(x_i-1)/3^i                     \tag{4}
$$
strictly increases at gaps other than two. Indeed $v_2(x_i-1)$
is one at a gap of one and two at a gap of at least three.
At a gap of two, $4(x_{i+1}-1)=3(x_i-1)$, so (4) is unchanged.

## Locating the two dates in the sample

Restore $b$ as the octave parameter. Put $\beta=2-\theta$.
Let $z$ be the first site minimizing $2^{h/128}T^h x$, with
minimizing time $h$ and $k$ odd departures to that time.
This is an odd site since halving decreases the tilted value.
The visit is the first hit of $z$.

Given any $\epsilon>0$, outside probability at most $\epsilon$
for all sufficiently large $b$, we can restrict to a fixed
finite set of $z$ and
$$
                  |h-2b/\beta|\le C_\epsilon\sqrt b .           \tag{5}
$$
For the finite set use
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a)]]
on the uniform sample through $2X$. Restriction to the odd
octave costs at most a factor of four in an upper bound.
For each retained $z$, apply
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817 (1)]]
to the singleton target. In its approximation to the first-hit
mass the shifts of the Gaussian are fixed nonnegative integers
with weights of total mass at most one. Truncate the shifts
first, then take a sufficiently wide window of order $\sqrt b$
about $2b/\beta$. The total error tends to zero. Restricting
the weights $1/(x\ln3)$ on $(X,3X]$ to the uniform odd octave
costs at most $4\ln3$ in an upper bound. Sum over the finite set.

Minimality gives $T^l x>2^{(h-l)/128}z$ for $l<h$. Hence
$$
 h-\theta k=\log(x/z)+
    \sum_{\substack{0\le l<h\\T^l x\ {\rm odd}}}
                 \log(1+1/(3T^l x))=b-\log z+O(1),
$$
since the sum is bounded by a convergent geometric series.
Thus $k=b/\beta+O_\epsilon(\sqrt b)$, and for each $h,z$
there are only boundedly many $k$. There are $O_\epsilon(\sqrt b)$
retained triples $(z,h,k)$.

## Injectivity at a fixed triple

All starts in a triple share their future from $z$. Since
$t-k=a+O_\epsilon(\sqrt b)$ tends to infinity, at converging
retained sites the first observation is already at one for
large $b$. Now fix a missed site. Write $y=x_t,y'=x_s,p=G_t,q=G_s$.
These quantities are common to the triple. Every odd return
increases the site plus one by a factor at most $3/2$. Hence
$$
 \log(y+1)\le\log(z+1)+(\theta-1)(t-k)<2a,\qquad
 \log(y'+1)=O_\epsilon(a).
$$
Also $p,q=2b/\beta+o(b)$ since the halvings after the visit
to $z$ number at most $\log z+2(s-k)$ by multiplying the
odd return equations. All errors here are uniform on (5) at
the fixed cutoff.

Use (4) at $t,s$ for $U,V$ respectively. A run of $a$ gaps
of two would force $4^a\mid y-1$, impossible by the height
bound. Hence $v_2(V)>l=v_2(U)\ge p$. We have
$$
    m=t-v_3(y-1),\qquad n=s-v_3(y'-1),\qquad
    m,n=b/\beta+o(b),\qquad U,V\le2^{b+o(b)}.
$$
For two distinct starts in this triple take them as the two
positive integers in (3). Then $r=2$, $e\le b+3$, so $l>r+e$.
Equality of their observations would give the class equality
in (3) since the factors $3^t,3^s$ do not matter above three.
In the notation of (3) one of $P,P-4bc$ is nonzero and has
binary valuation at least $p$. Multiplication by $3^{|m-n|}$
gives a nonzero integer divisible by $2^p$ of size at most
$2^{2b+o(b)}$. This contradicts $p=2b/\beta+o(b)$.

## Entropy and sets of values

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(b)]]
the invariant set missing one has natural density $\delta$.
Its fraction in the odd octave also tends to $\delta$, by
subtracting even starts whose membership agrees with that of
their halves. Each value occurs at most $O_\epsilon(\sqrt b)$
times on retained misses. Thus only $o(X)$ such starts give
values in $A_b$. Retained converging starts all give one.
Let $\epsilon$ decrease to zero to obtain the probability
limit in (1).

In particular $\Pr(Y=1)\to1-\delta$. Separating this atom gives
$H(Y)\le1+\Pr(Y\ne1)(b-1)$ by the sample size. For $\delta>0$
take $\epsilon<\delta/2$. On conditioning on a retained miss,
the largest atom has mass $O_{\epsilon,\delta}(\sqrt b/X)$.
The entropy is therefore at least $b-O_{\epsilon,\delta}(\log b)$.
Conditioning cannot increase entropy on average. This event has
probability at least $\delta-\epsilon-o(1)$, giving the lower
bound in (1) as $\epsilon$ tends to zero. Within the missed
sample the same conditioning gives the asserted conditional
entropy.

Any missed start gives a missed odd site prime to three by
taking an odd return of its odd part. Its first tilted minimum
is also odd and prime to three and minimizes its own tilted
trajectory at time zero. L13778(a) gives that site positive
mass, so L13778(b) gives $\delta>0$. This proves the equivalence.

## Two arrivals on a fixed path

We now prove the second assertion without distribution inputs.
For the odd path from $z$ write $H_i$ for its halving totals.
With the chosen visits put
$$
 b=2^{G-h_u}3^{n_u}u,\qquad c=2^{G-h_v}3^{n_v}v,\qquad
 E_i=2^{H_i}z_i/3^i,\qquad W_i=2^G E_i(1-1/z_i).
$$
Here $b,c$ again denote the integers in (3). They are distinct
by unique factorization at two and three, and at most $2^G z$
by the nonnegative affine corrections. Each $W_i-b$ equals
$D_{n_u+i}(u)$ times a power of two divided by $3^i$,
and similarly for $v$.

The product formula gives
$$
                  E_i=z\prod_{l<i}(1+1/(3z_l)).
$$
For all large $i$, $W_i>2^G z$ uniformly in the visits.
Indeed on escape $z_i\to\infty$ and $E_i\ge z+1/3$ for $i>0$.
On an eventual cycle $E_i\to\infty$ and $z_i\ge7$, since one,
three and five reach one. These cases exhaust the possibilities.

Suppose (2) holds and some intervening gap differs from two.
Put $d=j-i$, $U=W_i,V=W_j$. Then $d\le i-2$ and $G<i/3$ for
large $i$ by (2). By (4),
$v_2(V)>l=v_2(U)\ge G+H_i$. We have $r=2+|h_u-h_v|\le G+2$,
$e\le G+\log(4z)$, so $l>r+e$. Also
$$
 m=i-v_3(z_i-1),\qquad n=j-v_3(z_j-1)
$$
are positive for large $i$ since $z_k+1\le(3/2)^k(z+1)$.
Equality of $R_i,R_j$ would give (3).

Set $D=|m-n|$ and $S=8\cdot2^G E_iE_j$. We claim
$$
       2^{H_i}\le S3^D,\qquad
       2^{H_i+d}\le S\max(3^D,3^m).                             \tag{6}
$$
Both roots are positive. Their binary valuations are $r$
and at least $2l-r\ge G+H_i+d$. If $P$ has the higher
valuation, use $3^D P\in\mathbb Z$ and $P\le 2^G S$.
Otherwise $P-4bc$ is nonzero of valuation at least $G+H_i$.
For the second inequality use
$$
 P-4bc+2(b+c)U=-Q-2(b+c)V+4UV.
$$
The left side is positive since $U>\max(b,c)$, and the right
side has valuation at least $G+H_i+d$ since $H_j\ge H_i+d$.
The two expressions $P-4bc$ and $P-4bc+2(b+c)U$ have absolute
value at most $2^G S$ by (3) and $b,c\le2^G z$. Clear their
denominators by $3^D$ and $\max(3^D,3^m)$ respectively to get (6).

If $n\ge m$, then $3^D\le3^d z_i=3^j E_i/2^{H_i}$ and
$3^m\le3^j/3^D\le3^j S/2^{H_i}$. Apply the second bound
in (6). If $n<m$, use $3^D\le3^{-d} z_j\le3^i E_j/2^{H_i+d}$
in the first bound. In either case
$$
 1\le S^2 3^j 2^{-2H_i-d}
   =64\cdot2^{2G+(\theta-1)j-i}
          \big(E_iE_j2^{-(H_i-i)}\big)^2.                       \tag{7}
$$
The power of two outside parentheses is at most $2^{-\epsilon i}$.
On escape $\log E_k=o(k)$ by averaging the logarithms in the
product formula. Thus (7) is impossible since $j\le2i$.
On an eventual cycle $z_i$ is bounded and the parenthesis is
$z_i(2/3)^i E_j\le z_i z(2/3)^i(22/21)^{2i}$, tending to zero.
This also contradicts (7). Conversely every gap of two triples
both corrections. This proves the second assertion.
