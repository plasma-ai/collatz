---
name: theory/models_computation/tao_power_rate/L14371_five_and_six_equal_date_tests/_proof
desc: |
  Cover unit targets by five-step preimages with an odd parent.
  At four steps exchange whole triples over the missing residue.
  Choose the successive heights by strict arrivals on opposite
  sides of a prescribed value to cancel the reciprocal error.
tags: []
sources: []
created: 2026-12-23T00:39:53Z
updated: 2026-12-23T00:39:53Z
---

# theory/models_computation/tao_power_rate/L14371_five_and_six_equal_date_tests/_proof

***

Use the [definitions of the two tests](_index.md). A unit
means a positive integer prime to three. The first part
uses only the two branches. The construction uses L13814 for
strict arrivals, L13817 and L14132 for densities and L13902
for the interpretation at exponent zero.

## 1. What the sixth partition forces

An odd step of $T$ gives a unit, and a unit stays a unit.
Thus $3\mid T^6y$ exactly when the first six steps halve
and $3\mid y$, equivalently $192\mid y$.

Every unit $r$ has a five-step preimage $x\equiv2\bmod3$.
For $r\equiv1\bmod3$ use $x=32r$. Otherwise choose
$i\in\{0,2,4\}$ so that $2^{i+1}r\equiv7\bmod9$. Indeed
multiplication by four permutes $1,4,7$ cyclically. Take
$$
               x=2^{4-i}\frac{2^{i+1}r-1}{3}.
$$
The odd factor is $2\bmod3$ and $4-i$ is even. After
$4-i$ halvings, one odd step gives $2^ir$.

For $y\in U$ apply this to $r=T^6y$. The odd integer
$v=(2x-1)/3$ satisfies $Fv=Tv=x$. Test 6 gives
$$
            F^6y=F^6v=F^5x .
$$
Advance one step and apply test 6 in reverse to $Fy,x$.
It follows that $T^6(Fy)=T^6x=T^7y$. This is a unit, so
$Fy,Ty\in U$. Iteration gives $T^6(F^i y)=T^{6+i}y$
for all $i\ge0$. Test 6 on $F^i a,F^j b$ now proves (1).

Advance any earlier meeting by six steps on both paths.
For one eventually periodic path, equal values at dates
separated by a given positive gap occur arbitrarily late
exactly when the least period divides that gap. A path without
repetitions escapes since every finite interval is visited
only finitely often. This proves the component and period
claims on $U$. Outside $U$ both rules strictly decrease,
so every component meets $U$.

Any change of component under the correspondence requires
an edit before entry to $U$. Such a first edit at $w$ has
$3\mid w$, and all ordinary predecessors of $w$ are
$2^j w$, $j\ge0$. The portion of either path outside
$U$ decreases. Thus from inputs through $X$ one needs
only $w\le X$, at a cost of at most $1+\log_2 X$ starts
per edit. This proves the density comparison, since the
ordinary component densities exist by L13902.

If test 5 holds too, $F^5(Fy)=F^5x$ yields
$T^5(Fy)=T^5x=T^5(Ty)$. The first five $T$ bits at $Fy$
agree with its first five $F$ bits, which by the six-bit
hypothesis at $y$ agree with the first five $T$ bits at
$Ty$. The same affine map of positive slope sends both
inputs to the same point, proving $Fy=Ty$.

## 2. The fourth preimages

For $r\equiv2\bmod3$, $16r$ is a fourth preimage in
$2\bmod3$. For $r\equiv1,4\bmod9$ use
$2^{3-i}(2^{i+1}r-1)/3$ with $i=3,1$, respectively.
This leaves $r\equiv7\bmod9$. Put $a=(4r-1)/3$,
a multiple of three. The four successive inverse levels are
$$
 \{2r\},\qquad\{4r,a\},\qquad\{8r,2a\},\qquad
 \{16r,(16r-1)/3,4a\}.
$$
Indeed every site $b$ has parent $2b$, with the additional
parent $(2b-1)/3$ exactly when $b\equiv2\bmod3$.
Writing $u=(16r-1)/3$, the fourth level in a convenient
order is
$$
                   H(u)=(u,3u+1,u-1).                         \tag{3}
$$
The entries are $1,1,0\bmod3$, respectively. None has
an odd parent. The first two coincide after one step,
the third joins them at step three. Conversely, if $u$
starts with bits $1000$ and $u\equiv1\bmod3$, then
$r=T^4u=(3u+1)/16\equiv7\bmod9$ and (3) applies.

## 3. Disjoint paths to one

Increase $D$ to at least four. Fix $p\ge\max(D,7)$ and
the block $1000\,1^p0$ of length $L=p+5$. On its binary
class $T^L z=\lambda z+d$ with
$\lambda=3^{p+1}/2^L>1$ since $3^8>2^{12}$. The offset
$d\ge\lambda/3$ includes the contribution from the first
odd step. The proof also allows inserting either $110110$
or $101110$ just after $1000$, making this insertion in
every block with arbitrary choices. Then $L$ increases by
six and $\lambda$ gains a factor $3^4/2^6$ throughout.
Write $d_i$ for the offset of block $i$ in either version.

For $i\ge0$ prescribe at $z_i$ the current block and the
next $D$ bits of the chosen concatenation. A word of $b$
departure bits specifies one class modulo $2^b$. Inductively
the two lifts differing by $2^b$ have endpoints differing
by a power of three, hence opposite next bits.
Also prescribe $z_i\equiv-1/2\bmod3^D$. For
$v_i=T^Lz_i=\lambda z_i+d_i$ this gives
$$
                   v_i\equiv z_{i+1}\pmod{6^D}.
$$
Indeed the final $p$ odd steps send $u$ to
$(3/2)^p(u+1)-1$, followed by a halving. Both $z_i,v_i$
start with $1000$ and are $1\bmod3$.

To separate the paths, enumerate positive pairs $(j,k)$
in order of increasing $j+k$, breaking ties by $j$, starting
at index zero. Use the targets
$$
       q_j=(4^{9j+1}-1)/3,\qquad y_i=(4^{3k+1}q_j-1)/3 .
$$
Since $4^9\equiv1\bmod27$ and $4^3\equiv1\bmod9$,
$q_j\equiv1\bmod9$ and $y_i\equiv1\bmod3$. Both are odd.
The last two odd departures before one on the path from
$y_i$ are at $y_i,q_j$, with gaps $6k+2,18j+2$. Thus
$y_i$ determines its pair, and $\ln y_i=O(\sqrt{i+1})$.

Require $z_i>2^{L+5}y_i$ to be a strict arrival to $y_i$.
This means $T^t z_i=y_i$ and
$T^a z_i>2^{(t-a)/128}y_i$ for $0\le a<t$.
The first $L+5$ steps finish before the target since each
step retains at least half the input. For each fixed
relative width and large $H/y_i$ there are permitted
$z_i$ on either side of $H$ within that width, uniformly
in $i$. Indeed subtract the two counts in L13814 (1) at
the interval endpoints. The main coefficient for each
unit target is bounded below, and the finitely many
binary and ternary prescriptions have fixed moduli.
Hence the nearest choices on either side have relative
error $o(1)$ as $H/y_i\to\infty$.

All paths from sites at or before their respective markers
$y_i$ have the indicated last two odd departures. In
particular the fourth images of $z_i,v_i$ in one list
cannot equal those of another. Within a list they are
$L$ steps apart before entry to the ordinary cycle, so
they are distinct. All triples (3) for these labels are
therefore disjoint.

## 4. Choosing the heights

The weight of a triple is
$$
     w(H)=\frac1H+\frac1{3H+1}+\frac1{H-1}
          =\frac7{3H}+O(H^{-2})\qquad(H>1).
$$
For each allowed $d_i$ the function
$g_i(H)=w(H)-w(\lambda H+d_i)$ decreases strictly from
infinity to zero. For each reciprocal term the derivative
has the required sign because the second denominator
exceeds $\sqrt\lambda$ times the first. For the middle
term use $3d_i+1>\sqrt\lambda$, and for the last term
$\lambda H+d_i-1>\sqrt\lambda(H-1)$.

Choose $z_0$ sufficiently large as in Section 3. Put
$R_1=w(v_0)$ and for $i\ge1$ set
$$
 P_i=\lambda^i R_i,\qquad
 g_i(H_i)=(1-1/\lambda)R_i,\qquad
 R_{i+1}=R_i-g_i(z_i).
$$
For positive small $R_i$, $H_i=7/(3R_i)+O(1)$ uniformly.
Take the nearest permitted $z_i$ below $H_i$ if $P_i>P_1$
and above it otherwise. Then
$$
 P_{i+1}-P_i=\lambda^{i+1}\big(g_i(H_i)-g_i(z_i)\big)
$$
points toward $P_1$ or starts there.

While $P_1/2\le P_i\le2P_1$, the ratio
$H_i/y_i\gg\lambda^i/(P_1y_i)$ tends to infinity uniformly
in $i$ as $P_1\downarrow0$, and with $i$ at fixed small
$P_1$. This uses the growth of $y_i$ in Section 3.
The relative selection error tends to zero in both limits.
As $g_i(H)\sim(7/3)(1-1/\lambda)/H$ uniformly in the
offsets, the displayed increment is $o(P_1)$ in both
limits. Induction now keeps all $P_i$ in the indicated
interval. Indeed their distances to $P_1$ cannot increase
without crossing it, and each overshoot is bounded by the
step size. This also gives $P_i/P_1=1+o(1)$ uniformly as
$z_0\to\infty$. At fixed sufficiently large $z_0$, eventual
monotonicity or repeated crossings with vanishing overshoot
give a positive limit for $P_i$.

It follows that $z_iR_i\to7/3$ and $z_i/\lambda^i\to C$
for some $C>0$. In particular $z_{i+1}/v_i\to1$. Since
$P_1=\lambda w(v_0)\sim7/(3z_0)$, one also has
$z_i/(\lambda^i z_0)=1+o(1)$ uniformly in $i$ as $z_0$
increases. The same uniform approximation holds for
$v_i/(\lambda^{i+1}z_0)$. Finally $R_i\to0$ gives
$$
                 \sum_{i\ge0}(w(v_i)-w(z_{i+1}))=0             \tag{4}
$$
by telescoping. The series converges absolutely.

## 5. The altered rule

Let $\sigma$ exchange $H(v_i)$ with $H(z_{i+1})$ in
the indicated order for each $i\ge0$, fixing everything
else. Set $F=\sigma\circ T$. By (3) only inputs twice
a moved label change. These are even and the paired
ratios are uniformly close enough to one to give
$Fx<x$ on all evens. The counts by parental parity
agree. The growth in Section 4 gives $O(\ln(2X))$ edits
through $X$, all beyond $V$ on increasing $z_0$, and
$Fx/Tx\to1$. Each pair agrees modulo $6^D$, so the
new outputs retain this precision. Along matching parity
branches each ordinary step loses at most one bit of
binary agreement. Thus $F^j x\equiv T^j x\bmod 2^{D+1-j}$
for $1\le j\le D$, giving the asserted departure bits.

Under $T$ any moved label has a path with at
least the two final odd departures through its marker.
A later visit to a moved label on that path must have
the same marker, since once the marker has been passed
there is only one odd departure left before one. Comparing
fourth images then forces the separation $L$ and the
order from the triple of $z_i$ to that of $v_i$.
Since $L>4$, the three entries of each triple still meet under
$F$. No intervening switch occurs on the block from
$z_i$, and after $v_i$ the ordinary continuation to one
is unaltered.

In particular $F^L z_i=z_{i+1}$, giving an escaping
path since the bounded number of intermediate steps
retains at least $2^{-L}z_i$. If $J_n$ counts odd
departures on this path then $2^nF^n z_0/3^{J_n}\to C$.
At block ends this is the limit in Section 4, and the
bounded offsets within each block contribute $O(\lambda^{-i})$.
A switch into $H(z_{i+1})$ joins this path, and one into
$H(v_i)$ reaches one. All altered inputs belonged to the
ordinary basin. Thus no new cycle arises and no old one
changes. Every predecessor of $z_0$ reaches it unedited.
An earlier moved label would have marker $y_0$ and hence
fourth image $T^4v_0$, a site strictly later than $T^4z_0$
on this path without repeats before one. No moved label
visits five, since its last odd departure before one is
at $q_j>5$. Thus every predecessor
of five still reaches one. Both predecessor sets have
positive density by L14132, the first at least a constant
times $1/z_0$. To get the split densities themselves use
L13817 on the sparse set of edited inputs. Stop $T$ at
the first such input or the first $u$ with
$2^{j/128}T^j u\ge u$ for every $j\ge0$. Until that site
the paths agree, and the site determines the $F$-component.
Its law converges in total variation on uniform starts.

## 6. Exact tests and component sums

Each exchanged set is a whole fourth fiber. No outside
point can meet any member by date four at equal times.
The internal coincidences at dates one and three are
the same on both sides. Thus for $0\le j\le4$, $\sigma$
preserves the partition by $T^j$ images and induces a
permutation $\pi_j$ with $T^j\sigma=\pi_j T^j$. Here
$T$ is onto and $\pi_0=\sigma$. Induction gives
$$
          F^l=\pi_0\pi_1\cdots\pi_{l-1}T^l
                                   \qquad(1\le l\le5).
$$
This proves the five tests. All moved images are transient,
so each permutation preserves every $L_m$. The output
vectors are permuted, proving (2). Take $f=h$ and $m=l$,
subtract $\zeta(1+s)$ and divide by $l$ to get equality
of the functions in L13902, including their extensions
at zero by that result.

For an explicit failure, put $y=2v_i$ and construct $x,v$
as in Section 1 from $r=T^6y$. Then $T^6v=T^6y$ while
$Fy=z_{i+1}$ and $Fv=x$. The two fifth images under $T$
are $T^5z_{i+1}$ and $T^5x=T^5v_i$. They precede
different markers and are distinct. Test 5 therefore
gives $F^6y\ne F^6v$.

Finally, for each exchanged pair $u,u'$ in that order
from $H(v_i),H(z_{i+1})$, the signed difference on
$h$ is
$$
          \tfrac12(1/u-1/u')(\delta_{u'}-\delta_u).
$$
All first labels are in the retained basin and all
second labels in $C_*$. Equation (4) gives zero sum
in both. The absolute sum is at most a constant times
$\sup |1-u/u'|\sum_i 1/v_i=o(1/z_0)$ as $z_0\to\infty$,
by the uniform ratio estimates of Section 4. The lower
density bound for the predecessors of $z_0$ proves the
claimed relative estimate.
