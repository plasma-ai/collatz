---
name: theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers/_proof
desc: |
  Sum the increase of a power of visitor density on inverse trees.
  At each parent cut the path at its first tilted minimum. Short
  prefixes have negligible total weight. The remaining products
  have a summable bound even on undetected cycles. Remove a
  prescribed initial segment to compare two contact deadlines.
tags: []
sources: []
created: 2026-12-24T03:50:03Z
updated: 2026-12-24T05:33:35Z
---

# theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers/_proof

***

Use the [notation of L14524](_index.md). We first compute the
mass of different odd parents directly from visitor densities.
The strict arrival estimates of L13814, L14003 and L14423 then
let us impose both counts on each path. Write $\log=\log_2$,
$\theta=\log 3$ and $\sigma=1/128$. A unit here is a positive
odd integer prime to three.

## 1. Visitor densities at a cut

Call a path to odd $z$ strict if
$$
             T^h x=z,\qquad T^r x>2^{\sigma(h-r)}z
                                \quad(0\le r<h).
$$
Include the empty path. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
with both digit lengths zero, the strict odd starts through
$X$ number $(b_z+o(1))X/z$ as $X/z\to\infty$. Here $b_z\asymp1$
on units and $b_z=0$ otherwise. The count is $O(X/z)$ uniformly.
Indeed for bounded $X/z\ge1$ strictness bounds $h$, with at
most $2^h$ inverse paths of length $h$. Adjoining initial
halvings preserves strictness in both directions. Summing the
odd counts at $X/2^j$, $j\ge0$, by geometric domination gives
the all-start strict density
$$
                           \mu_z=2b_z/z.                         \tag{5}
$$

For a nonperiodic odd $u$ let $Z_u$ consist of the odd $z$
reaching $u$ at some shortcut date $d\ge0$ with
$$
               2^{\sigma r}T^r z\ge z\qquad(0\le r\le d).
$$
The date is unique. We use
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, §§2 and 3]]
in the form
$$
 \lambda_u=\sum_{z\in Z_u}\mu_z,\qquad
 \sum_{\substack{z\in Z_u\\z\ge D}}\frac1z\ll D^{-\eta_0},
 \qquad
 \lambda_u=\sum_{Sv=u}\lambda_v                                \tag{6}
$$
for some absolute $\eta_0>0$, uniformly in $u$ and $D\ge1$.
For clarity, cut a visit at the first minimum of $2^{\sigma r}T^r x$
through arrival. A halving decreases this quantity, so the cut
is odd. The prefix is strict. Every strict prefix to a site
of $Z_u$ works because an earlier visit to $u$ would make $u$
periodic. Equality later in the suffix leaves the first cut
unchanged.

Here is the counting bound behind (6), also used below.
For $2^m\le z<2^{m+1}$, take $t=\min(m,d)$. The first $t$
steps have at least $\beta_0 t-O(1)$ odd departures, with
$\beta_0=(1-\sigma)/\theta>1/2$. Indeed the step product gives
$$
 2^{-\sigma t}\le T^t z/z
  =2^{-t}3^{J_t(z)}
    \prod_{\substack{0\le r<t\\T^r z\ {\rm odd}}}
                     \left(1+\frac1{3T^r z}\right),
$$
where $J_t$ counts odd departures. The product is bounded
since $T^r z\ge 2^{m-r}$. Under independent bits with mean
$\beta_0$, each such parity word has probability $\gg 2^{-H_0t}$
where $H_0=-\beta_0\log\beta_0-(1-\beta_0)\log(1-\beta_0)<1$. Hence
there are $O(2^{H_0t})$ words. A word fixes a residue modulo
$2^t$, since input differences are multiplied by $3^{J_t}2^{-t}$.
For $t=m$ it gives at most one $z$ in the interval. For $t<m$
the terminal $u$ fixes $z$ by inversion. Summing over $t$
gives $O(2^{H_0m})$ cuts and the reciprocal tail in (6).
It also justifies the density sum by the uniform count above.

The same count works for the disjoint union of $Z_v$ over
$Sv=u$. Indeed a trajectory cannot approach the nonperiodic
$u$ through two different parents. When $t<m$ a fixed word
maps the interval to one of ratio at most two by its nonnegative
affine intercept. Distinct possible $v=(2^g u-1)/3$ differ
by a factor greater than four since admissible $g$ have one
parity. Thus there is still at most one $z$ per word. This
permits summation of the densities over all parents, with only
the zero-density set $2^j u$ left over. This proves (6).

## 2. Summing over inverse trees

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
the law of the site of the first global tilted minimum converges
in total variation for uniform starts through $X\to\infty$.
Write $\rho$ for its limit. Each component $C$ is invariant,
so $d_C=\rho(C)$ and $\sum_C d_C=1$. At a periodic odd site
the visitor density is the density of its component.

For $p>1$ and nonperiodic odd $y$ put
$$
               D_p(y)=\lambda_y^p-\sum_{Su=y}\lambda_u^p .
$$
Equation (6) gives $D_p(y)\ge0$. Sum these differences over
the inverse levels $0$ through $r-1$ at $y$. Each level has
total density $\lambda_y$ by (6), so the result is
$$
             \lambda_y^p-\sum_{S^r u=y}\lambda_u^p .
$$
The subtracted term is at most $\lambda_y$ times the supremum
of $\lambda_u^{p-1}$ on that level, taken as zero on an empty
level. This supremum tends to zero. For fixed $D$ each $z<D$
can occur in $Z_u$ on only boundedly many levels. Otherwise
it reaches $y$ arbitrarily late, impossible at a nonperiodic
site. Now use (5) and the uniform tail in (6), then let $D$
grow. Different levels are disjoint. The entire tree thus has
sum $\lambda_y^p$.

Follow successive odd sites $y$ on one escaping path in $E$.
Their inverse trees increase to all odd sites of $E$. A common
even site can always be followed to a common odd site.
Moreover $\lambda_y\uparrow d_E$. Every finite set of minimum
sites in $E$ reaches all sufficiently late $y$ on this path.
All starts with one of those minima therefore visit $y$.
Exhaust $\rho$ on $E$ and use $\lambda_y\le d_E$. Monotone
convergence gives (1).

For $p=2$, (6) expands $D_2(y)$ as the sum of
$\lambda_u\lambda_v$ over ordered different odd parents of $y$.
We also need the bound
$$
               \sum_{u\ne v,\ Su=Sv}\lambda_u\lambda_v\le4 .   \tag{7}
$$
In a cyclic component $C$ let $B$ be the odd parents outside
the cycle that map into it. Their visitor sets are disjoint,
so $\sum_{u\in B}\lambda_u\le d_C$ by finite subsums.
All nonperiodic odd sites in $C$ partition into inverse trees
at $B$. Their total $D_2$ is $\sum_{u\in B}\lambda_u^2\le d_C^2$.
Each cyclic odd site has one periodic parent of density $d_C$.
Products with this parent cost at most $2d_C\sum_{u\in B}\lambda_u$
over the cycle. All other distinct-parent products there cost
at most $(\sum_{u\in B}\lambda_u)^2$. Thus $C$ contributes at
most $4d_C^2$. Together with (1) this gives (7) for any number
of components.

## 3. Fixing the two counts on a strict prefix

Let $K_{z,i}(h)$ sum $z/x$ over strict paths of duration $h$
to odd $z$ from odd $x$ with $i$ odd departures. In particular
$K_{z,0}=\delta_0$. Put $P(g)=2^{-g}$ for $g\ge1$, zero otherwise.
With convolution in duration put
$E_{z,0}=\delta_0$ and $E_{z,i}=K_{z,i}-K_{z,i-1}*P$ for $i\ge1$.
By [[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|L14423, (6)]]
at tilt $1/128$, uniformly even at periodic terminals,
$$
 K_{z,i}=\sum_{l=0}^i E_{z,l}*P^{*(i-l)},\qquad
 \sum_{l\ge0,\ h\ge r}|E_{z,l}(h)|\ll(1+r)^{-8}\quad(r\ge0).
                                                                    \tag{8}
$$
The first equality follows by iteration with $P^{*0}=\delta_0$.
The errors vanish for $h<l$. Thus $\sum_h K_{z,i}(h)\ll1$
and its limit as $i\to\infty$ is $k_z=\sum_{l,h}E_{z,l}(h)$.
Summing over $h$ gives exactly the mass at odd depth $i$ in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, §3]].
There §§4 and 5 identify the limit as $(2-\theta)\ln(2)b_z$.
By (5),
$$
                          k_z=2c b_z=c z\mu_z .                  \tag{9}
$$

For $j\ge1$ the mass at $h\ge j$ of $P^{*j}$ is
$2^{-h}\binom{h-1}{j-1}$. The consecutive ratios and Stirling's
formula bound its maximum by $O(j^{-1/2})$ and give asymptotic
mass $1/\sqrt{4\pi j}$ at $2j$ plus any fixed integer.
In (8) terms with $l>i/2$ cost $O((1+i)^{-8})$. For $l\le i/2$
and error duration $t$, the kernel $P^{*(i-l)}(2i+a-t)$
is at displacement $2l+a-t$ from its mean. After multiplying by
$\sqrt{4\pi i}$ it is uniformly bounded and tends to one at
fixed $l,t,a$. Thus (8) gives, for fixed $z$ and integer $a$,
$$
 \sup_h K_{z,i}(h)\ll(1+i)^{-1/2},\qquad
       \sqrt{4\pi i}\,K_{z,i}(2i+a)\longrightarrow k_z .         \tag{10}
$$
The bound is uniform in $z$.

We also use, uniformly in $z$ and $0\le i<n/10$,
$$
                 \sum_{h\ge 3n/10} K_{z,i}(h)\ll n^{-8}.        \tag{11}
$$
Discard error durations $\ge n/20$ by (8). The remaining
geometric sum must be at least $n/4$. For a small fixed
$s>0$, $\ln\mathbb E_P\exp(sg)=2s+O(s^2)$. With at most
$n/10$ gaps the tail is at most
$\exp(-sn/4+(2s+O(s^2))n/10)$, exponentially small.
The absolute sum of the errors is bounded.

## 4. Removing short strict prefixes

Call a path from odd $x\le2^n$ eligible at parent $u$ if
$S^{n-1}x=u$, $G_n(x)=2n$ and the distinctness test from
$y=Su$ holds. A repetition among the odd sites through $y$
would put $y$ on a cycle of odd period at most $n$, contrary
to the test. Multiplying the $n$ odd returns gives
$$
 x=(4/3)^n y
          \prod_{j<n}\left(1+\frac1{3S^j x}\right)^{-1},
 \qquad
             (4/3)^n n^{-1/3}\ll x\le (4/3)^n y .              \tag{12}
$$
Indeed distinctness bounds the natural logarithm of the
product before inversion by $\sum_{j=1}^n1/(3j)$.

Cut at the first tilted minimum through $u$, excluding the
last gap to $y$. Let $z$ be the cut, $i,h$ the odd count and
duration through $z$. Thus $z\le x\le2^n$. We discard the
paths with $i<n/10$. For $h\ge3n/10$ their total reciprocal
mass is $O(n^{-6})$ by (11) after summing over $i$ and over
$z$ with weight $1/z$. Each prefix has a unique continuation
to depth $n$, so this already sums over all parents.

For $h<3n/10$, (12) gives $z\ge2^{-h}x>2^{n/10}$ for large
$n$, since $(4/3)^5>4$. The tilt inequality from $z$ holds
for at least $n-1-i$ more shortcut steps. In the interval
$[2^m,2^{m+1})$ of $z$, this includes $t=\lfloor m/2\rfloor$
steps. The count in §1 gives $O(2^{H_0t})$ words, each occurring
at most $2^{m-t}$ times there. These $z$ have reciprocal sum
$O(2^{-(1-H_0)t})$ in the interval. By (8) each $z,i$ costs
$O(1/z)$, so summing over $m\ge n/10-1$ and $i$ gives
exponentially small mass.

The other start in a pair costs at most $\sum_{x'\le2^n}1/x'=O(n)$
even with all restrictions dropped. Hence after scaling by
$4\pi n/c^2$, discarding either short prefix changes the
array in (2) by $o(1)$ in absolute sum.

## 5. Domination and passage to the limit

Let $A_n(u)$ sum $1/x$ on eligible paths with $i\ge n/10$.
We claim
$$
 \sqrt n\,A_n(u)\ll\lambda_u,\qquad
 \sqrt{4\pi n}\, A_n(u)\longrightarrow c\lambda_u
                       \quad\text{for fixed escaping }u .       \tag{13}
$$
Every retained cut $z$ is a unit since $i>0$. For a fixed $u$
and $z$ there is only one possible suffix from $z$ to $u$,
as the path reaches $u$ for the first time. Let $k,d$ be the
odd count and duration of this suffix. Necessarily
$$
                    i=n-1-k,\qquad h=2n-g(u)-d .
$$
Its contribution is at most $K_{z,i}(h)/z\ll 1/(z\sqrt n)$
by (10). For nonperiodic $u$, (5) and (6) bound the sum of
$1/z$ over retained cuts by $O(\lambda_u)$.

Suppose $u$ is periodic with a retained path. Its odd period
exceeds $256n$ by the test at $Su$. For each retained $z$
attach **every** strict prefix to $z$, allowing all starts,
without the size or clock restrictions. If one had already
visited $u$ strictly before $z$, the visit at the end of the
suffix would be at least one period later. Since $k\le n-1$,
the earlier $u$ would precede $z$ by more than $255n$ odd
departures, hence by more than $255n$ shortcuts. Strictness
would give $u>2^{255n/128}z$. But the original retained path
has
$$
 u+1\le(3/2)^{n-1}(2^n+1)\le 3^n < 2^{255n/128}
$$
since $Sx+1\le(3/2)(x+1)$ and $3^3<2^5$.
Thus every attachment reaches $u$ for the first time there.
Its first tilted minimum through arrival is still at $z$.
The all-start strict sets for these different $z$ are therefore
disjoint subsets of the visitors to $u$. By (5) even their
finite subsums give $\sum_z 1/z\ll\lambda_u$. This proves the
uniform bound in (13).

Now fix escaping $u$. Every $z\in Z_u$ has fixed $k,d$, so
$h-2i=2+2k-g(u)-d$ is fixed. For large $n$ each strict prefix
with the indicated counts qualifies. The size bound is automatic
by (12) at fixed $y=Su$, and $i\ge n/10$ eventually. Thus
(10) gives limiting scaled weight $k_z/z$ for this cut.
The bounds in (10) and (6) permit summation over $Z_u$.
Equations (9) and (6) give the second assertion of (13).
The same argument works at a fixed nonperiodic $u$ when its
fixed $Su$ passes a weaker test, since nonperiodicity of $u$
ensures first arrival there and the upper bound in (12) holds
without distinctness.

For distinct parents of the same $y$, the retained pair sum
before scaling is exactly $A_n(u)A_n(v)$. Indeed equality
of odd sites at equal dates before $n$ would force $u=v$.
At dates $i<j\le n$ an equality would send the first path to
$y$ by date $i+n-j<n$, impossible. Interchange the paths for
the opposite order.

For any fixed eventually periodic $y$ the distinctness test
eventually fails. For escaping $y$ both parents escape. Thus
(13) gives pointwise convergence after scaling, and (7) gives
a summable bound for the products. This proves the first limit
in (2), including the earlier $o(1)$ deletion. The second
follows by (1) at $p=2$. Both optional restrictions preserve
all terms at every fixed pair for large $n$, by the upper
bound in (12), so the same argument applies.

## 6. Two final gaps

For the specified $y,u,v$ we have $3u+1=4y$ and $3v+1=16y$.
At date $2n-2$ the two shortcut sites are $u$ and $4y$,
which differ by parity. At date $2n-1$ both are $2y$.
Determinism excludes earlier simultaneous agreement. Restrict
the absolutely converging array in (2) to these ordered parents.
Every fixed $a$ is included eventually, so (3) follows.

An escaping component contains an odd unit $w$, by taking
one odd return if necessary. The order of two modulo $27$
is $18$, since $2^9\equiv-1$ and $2^6\not\equiv1$ modulo $27$.
Thus some $1\le g\le18$ has $2^g w\equiv4\bmod27$. The number
$y=(2^g w-1)/3$ is positive odd, is $1\bmod9$ and has $Sy=w$.
It equals $18a+1$ with $a\ge0$. Both specified parents are
units, so (5) gives positive visitor densities for both.
An escape therefore contributes a strictly positive term to (3).
With no escape the sum is empty. This proves (4).

## 7. The two contact deadlines

We prove (14) and (15). Write $Q$ for the experiment in
[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_index|L14450 (1)]]
with fair bits and one independent uniform ternary integer,
without prescriptions. In this model also take $B=J_H$.
At any date with prefix slope below one the empty incoming
word is a visitor. In particular $A$ forces an initial one.
For fixed deadlines, L14450 (2) gives $p=Q(A)$ by summing
over octaves. For a partial octave this also follows by
first truncating both dates at a fixed large bound. The
truncated event is periodic in the start by §2 there on
large octaves, and its error on any part is at most the
error count on the whole octave by §3 there.

Put $\eta=1-H_2(\alpha)$, with $H_2$ binary entropy. We need
$$
 p\asymp 2^{-\eta l}(1+l)^{-3/2},\qquad
 J_l\ge\alpha l-O(1)\text{ on } A\text{ under }Q,\qquad
 \mathbb E_Q(|J_l-\alpha l|\mid A)\ll1 .                       \tag{16}
$$
Indeed $H>l$ implies $J_l\ge\alpha l>V$ in the model.
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|L14061, end of “From a retained mark to a member of the smaller sample”]]
counts $\gg X2^{-\eta l}l^{-3/2}$ starts with $H>l$
through $X=2^l l^{512}$. Cover to the next power of two.
Summing L14450 (2) costs $O(X^{1-\eta}/\sqrt l)$, smaller
since $512\eta>1$. This gives the lower bound for large $l$,
then for bounded $l$ by monotonicity of $Q(H>l)$.

On $A$ take $m=\min(l,H-1)$. Then $J_m\ge\alpha l-O(1)$,
since $J_m\ge\alpha m$, $m\ge U$ and, if $m<l$, $J_m\ge V$.
For $d=\lfloor\theta J_m-m\rfloor\ge0$ one has $d\ge l-m-O(1)$.
By [[theory/g2_divergence/L14450_unrestricted_first_contact_records/_proof|L14450, proof (3)]]
the fair mass at these $m,d$ with every prefix slope at
least one through $m$ is
$$
 \ll 2^{-\eta m}(1+m)^{-3/2}(1+d)2^{-\chi d},
 \qquad \chi=\alpha\log(\alpha/(1-\alpha))>\eta .
$$
Sum over $m,d$, using $(1+l)/(1+m)\le1+l-m$ and
$|J_l-\alpha l|\ll1+d+l-m$. This proves (16).

Take $M=\lfloor\rho n\rfloor$ with $\rho$ small and
$0<\epsilon<\rho/10$. Test through reference date $l$ with
incoming durations at most $M$, accepting if the first
contact passes both thresholds or there is none by $l$.
Call this truncated event $A_M$. On octaves of index $b'\ge .3n$ this uses just $l$ bits
and $M$ trits with exactly the model rule by L14450 proof
§2. No contact by $l$ suffices for both deadlines since
no descent through $l$ gives $J_l\ge\alpha l$ there.
The error fraction, and the error probability in $Q$, are
$O(2^{-\eta M})$. Indeed the first bound of (7) in §3 there
holds with cutoff $M$ whenever $M\le b'-\lceil\log b'\rceil-6$.
The sum over multiplicities uses survival through
$\min(b',M+j)$ for the $j$th assignment, giving
$O(2^{-\eta M}M^{-3/2}+2^{-\eta b'}(b')^{-1/2})$.
The model bound follows by taking larger octaves as there.
The same argument works for any large fixed cutoff in the
density assertion above. Formula (16) holds for the truncated
test as well, by the empty visitor and the same word counts.

## 8. Removing the prescribed digits

For a passing $a$ in (3) consider one parent $w$ with last
gap $g=2$ or $4$. The argument of §5 on earlier meetings
applies unchanged since $j<2n$. Put $X=2^h3^{-j}y$.
Then $(4/3)^n y\le X\le3(4/3)^n y$, and
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
on the distinct odd departures above one gives
$20X/29\le x\le X$. The cap is automatic for large $n$.
Thus truncation costs $O(2^{-\eta M})$ in reciprocal mass
per parent by the bounded number of octaves.

Fix one accepted digital class with $r=J_l$. Put
$$
 W=3^r2^{-l}X,\qquad h'=h-g-l,\qquad j'=j-1-r .
$$
The class maps by $b=T^l x=3^r2^{-l}x+C$ to one progression
modulo $q=3^{r+M}$, since the original spacing is $2^l3^M$.
Here $0\le C\le(3/2)^l$ by iteration. Every positive $b$
reaching $w$ with counts $h',j'$ lies in $[20W/29,W]$ by
L13889 through $y$, including initial halvings. As
$W\ge2^{.39n}$ for small $\epsilon$, every such $b$ in the
progression lifts to a positive $x$ and
$1/x=2^{-l}3^{-M}q/b$ up to exponentially small relative error.

On $[W/2,W]$ replace this progression weighted by $q/b$
with all starts weighted by $1/b$. The absolute error is
$O(n^{-24})$, even summed over cuts at the first tilted
minimum through $w$. Indeed take time $\lfloor n/16\rfloor$
in [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with exponent 24 and time ratio $1/32$. Choose $\rho$ so
small that $q\le(\sqrt W)^\delta$ for its modulus exponent.
Every subinterval of length at least $\sqrt W$ qualifies
since $\log W<n$. Shorter intervals cost $O(W^{-1/2}+q/W)$,
also covering rounding of progression counts after normalization.
Partial summation gives the asserted error. The observed
state and count determine success and the cut, since the
initial $l+\lfloor n/16\rfloor$ sites from $x$, or the first
$\lfloor n/16\rfloor$ from $b$, exceed $2^{.25n}$ by halving
alone. The tilted value at $w$ is at most $2^{\sigma h}O(n)$.
Thus the same later cut serves for both starts.

The factor $2^{-l}3^{-M}$ is exactly the model probability
of the class. Summing the replacement errors therefore costs
$O(p n^{-24})$ per parent. By (16) the truncation error
divided by $p$ is exponentially small. In particular
$Q(A_M)/p=1+O(2^{-\eta M}/p)$, so the weights used in §9
below have total mass exponentially close to one.

## 9. Local comparison and summation

Extend $Z_w$ of §1 to periodic odd $w$, requiring the first
visit. The elementary octave bound there still gives
$\sum_{z\in Z_w}1/z\ll1$. Write $k,d$ for the odd count
and duration from $z$ to $w$, $D=2k-d$. By L13889 and the
suffix inequality,
$$
 d\le(\theta k+\log(29/20))/(1-\sigma),\qquad D\ge c_0 k-O(1)
$$
for some $c_0>0$. No odd departure before this visit is one.
The transferred mass at $z$ is the strict row at odd count
$I=j'-k$ and duration $t=h'-d$, divided by $z$. Every strict
prefix with those counts attaches since a repeat would force
a short cycle at $y$. The original unconditioned test uses
$j'=n-1,h'=2n-g$ and odd strict starts. Its displacement
$\Delta=t-2I$ is $2-g+D$. To this add $2r-l$ for $R_0$,
or $2r-2\lfloor\alpha l\rfloor$ for $R_1$.

Let $L$ be $k,k+r,k+|r-\lfloor\alpha l\rfloor|$ respectively.
Then $|I-n|\le L+1$ and $\Delta\ge c_1 L-O(1)$ for some
$c_1>0$, by (16). Multiply the strict row by $\sqrt{4\pi n}$
for odd starts or $\sqrt{\pi n}$ for all starts. For $k>n/2$
the result is $O(n^{-15/2})$. For $k\le n/2$ it is
$$
                  k_z e^{-\Delta^2/(4n)}+O(n^{-1/2}).           \tag{17}
$$
In $R_0$ the scaled row for either range of $k$ is also
$O(e^{-b l^2/n}+\sqrt n(1+l)^{-8})$ for some $b>0$.
Here $k_z$ is as in §3.

Indeed (8) writes the row as shifted geometric sums. For
all starts convolve the errors also with initial halvings
of weight $2^{-e}$ at duration $e$ and odd shift zero. This
doubles their total to $2k_z$ and preserves the tail order.
Discard shifts of duration $>c_2 n$ for sufficiently small
fixed $c_2>0$ at scaled cost $O(n^{-15/2})$. When $k>n/2$
the remaining displacement is positive of order at least $n$,
so the exponential moment as in (11) suffices. Impossible
indices contribute zero. Otherwise the remaining depth
$m\asymp n$. Uniformly in duration $s$,
$$
 P^{*m}(s)=(4\pi m)^{-1/2}e^{-(s-2m)^2/(4m)}+O(m^{-1}).
$$
Indeed in Fourier inversion the centered characteristic
function has logarithm $-u^2+O(|u|^3)$ near zero. The error
integrates to $O(m^{-1})$ by bounding the difference by
$O(m|u|^3e^{-c_3 m u^2})$ there and using aperiodicity elsewhere.
Undoing the shifts costs $O(n^{-1/2})$ after scaling by
the bounded first absolute moment. Replacing $I$ by $n$ in
the prefactor and variance costs
$O((1+L)n^{-1}(1+\Delta^2/n)e^{-c_4\Delta^2/n})=O(n^{-1/2})$
for some $c_4>0$. This proves (17). In $R_0$ with $k\le n/2$
discard instead
durations above $c_5(1+l)$ with $c_5>0$ small, at scaled cost
$O(\sqrt n(1+l)^{-8})$. The remaining displacement is at
least $\beta l/2-O(1)$. Stirling on
$(m/s)2^{-s}\binom{s}{m}$ for $m\le s\le 4n$ gives the
Gaussian upper bound, absorbing the polynomial prefactor
near $s=m$ by exponential decay. For $k>n/2$ use
$n^{-15/2}\ll\sqrt n(1+l)^{-8}$.

Only $k\le j'\le(1+\epsilon)n$ can contribute. If $3\mid z$
then $I=0$ is required and $t\ge .3n$ for small $\epsilon$
by the bound on $d$. Only initial halvings are possible,
so all such cuts together cost exponentially little by
the singleton bound above. Over unit cuts in this whole
range $\sum 1/z\ll\lambda_w$ by §5. Indeed for periodic $w$
an earlier visit in an unrestricted strict prefix would
imply $w>2^{254n/128}z$, impossible for $w=O(n)$. Since
every strict attachment works, this bound holds even over
the union of these cuts over all sufficiently large passing
$n$. The first visit and first cut are unique across $n$.

Multiply the two scaled rows, dividing each by $cz$. For
each delayed row average over the accepted classes with their
model weights divided by $p$. This gives the prescribed
normalizations. The errors from §8 and nonunit cuts cost
$O(n^{-18})$ after summing over $a$, since the other scaled
arm is bounded. By (7) the products of the two reciprocal
unit cut sums are summable over $a$. Squaring the sharper
row bound for $R_0$ proves the last estimate of (14).
For the remaining comparisons discarding either $k>n/2$
therefore costs $O(n^{-15/2})$ in absolute sum.

In (17) replace $\Delta$ by $D$ for the original test and
$R_1$, or by $D+\beta l$ for $R_0$. The derivative is
$O(n^{-1/2})$ so (16) pays this cost even before averaging
absolute errors. Products of the retained rows sum with
error $O(n^{-1/2})$ by (7) and the unit bound above. This
proves the first comparison. For the second, at fixed cuts
the mixed term in $(D+\beta l)^2$ changes the exponential
by $o(1)$ uniformly in $l$ after retaining the quadratic
decay. Use the summable bound over the union of cuts.
In (15) the scaled error tends to zero and
$n^\gamma e^{-\beta^2 l^2/(2n)}\to1$. The mixed factors
are uniformly bounded since $D$ is bounded below, and tend
to one at fixed cuts. The same domination proves (15).
