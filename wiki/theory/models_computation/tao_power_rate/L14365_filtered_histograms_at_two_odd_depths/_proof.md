---
name: theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_proof
desc: |
  Select one total per terminal in the signed source expansion.
  The return test keeps the retained sites distinct and permits
  convolution at two widths. A sampled Gaussian gives the finite
  error and the limiting cubic integral.
tags: []
sources: []
created: 2026-12-23T00:44:59Z
updated: 2026-12-23T00:44:59Z
---

# theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_index|L14365]].
We first approximate each histogram by transporting one fixed
signed measure. This uses the source estimates of L13783 and
L13784. Composing two transports then gives the positive
approximation. Only the last positivity assertion uses L13782.

## 1. The window and the return test

Multiplying the step identities gives
$$
 L_j(x)=2^{G_j(x)}3^{-j} S^j x
       =x\prod_{i<j}\left(1+\frac1{3S^i x}\right)\ge x.
$$
Thus the cutoff $y\le2^{b+1}$ in computing (1) is automatic.
At terminal $z$ the window is equivalent to requiring total
$$
                  t_b(z)=\lfloor b+\theta h-\log_2 z\rfloor+1.    \tag{4}
$$
The strict lower and inclusive upper endpoints give this formula
even when the floor argument is integral.

Suppose $0\le j\le h$ and $F_b(S^j x)=1$. The sites through $j$
are distinct and avoid one. Otherwise the terminal lies on a
cycle of period at most $h$. In particular each retained site
occurs at most once along the segment of length $h$. Also
$$
                    x\le L_j(x)\le C_0 x                         \tag{5}
$$
for an absolute constant $C_0$. Here is the extension of the
argument for (5) in the
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_proof|proof of L13784]]
to these paths. For large $X$ put $k=\lfloor(\log_2 X)/3\rfloor$.
Among odd $u\le X$ at most $O(Xe^{-\eta k})$ have $G_k(u)<7k/4$
for some $\eta>0$. Indeed the event is read from the first
$\lceil7k/4\rceil$ shortcut parities. A list of $k$ gaps of
total $t$ specifies one odd class modulo $2^{t+1}$, of relative
mass $2^{-t}$ among odds, by binary lifting. Thus on full periods
the bound follows by exponential Markov for independent gaps of
mean two. The period is at most $X$, so covering by full periods
costs a bounded factor. Discard the last $k$ departures on the
segment. All remaining nonexceptional sites $u\le X$ have distinct
images after $k$ steps bounded by $X((10/3)2^{-7/4})^k$, since
$3v+1\le(10/3)v$ at every departure $v\ge3$. The base is below
one, so the number of visits through $X$ is $O(X^{1-\epsilon})$
for some $\epsilon>0$. Summing reciprocals on dyadic shells
bounds the logarithm of the product uniformly.

## 2. A common signed measure

On pairs of an odd site $x$ and nonnegative total $v$, let $P$
send mass to $(Sx,v+g(x))$. Let $A$ do the same with a weight
$3x/(3x+1)$ on departure. Let $C$ add an independent gap to
$v$ without moving the site. It commutes with $P$ and $A$.
Set $U_0(x,v)=[v=0]/x$, $U_i=A^i U_0$, $B_0=U_0$ and
$$
 B_i(x,v)=[x>3^{i-1}]\,(U_i-CU_{i-1})(x,v)\quad(i\ge1),
 \qquad \sigma_i=PB_i-B_{i+1}-[i=0]CU_0\quad(i\ge0).
$$
We use the shell bound and invariant mass formula in Sections
2 and 3 of the
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|proof of L13783]]
and the moment estimate (4) in the proof of L13784. Specifically,
for $X\ge1$ and $D=1+i+v+\log_2 x$,
$$
 \sum_{X\le x<2X,v}|B_i(x,v)|\ll(1+i)^{-3},\qquad
 \sum_{i,x,v} D^3|\sigma_i(x,v)|<\infty.                         \tag{6}
$$
The absolutely summable vector $a_x=\sum_{i,v}\sigma_i(x,v)$
satisfies $\sum_{x\in E}a_x=c\rho_E$ for every component $E$,
since its indicator is invariant. This includes existence of the
natural density among odd integers.

Telescope $P^h-C^h$ by commutation and insert (3) of L13783 for
$(P-C)P^j U_0$. With nonnegative indices this yields
$$
 P^h U_0=\sum_{i=0}^h C^{h-i}B_i+
               \sum_{i+j+n=h-1} C^n P^j\sigma_i.                \tag{7}
$$
At a fixed site and total only finitely many gap histories enter.
Select total (4), using zero for negative totals, and multiply
by $F_b(z)$. The left side becomes $W_b(z)$.

The first sum contributes $O(b^{-1/2})$ in $\|\cdot\|_{*,b}$.
Indeed $t_b(z)\ge0$ allows only $O(b)$ dyadic shells. For $i>b/4$
use (6) and bound the maximum norm by the first norm to get
$O(b^{3/2}\sum_{i>b/4}(1+i)^{-3})$. For $i\le b/4$ the independent
total alone must fall below its mean by at least
$$
                 2(h-i)-(b+\theta h+1)
                   \ge (5q-3/2)b-1.
$$
Since $5q>3/2$, a fixed exponential tilt gives an exponentially
small contribution even after summing shells and indices.

## 3. Uniform error for a single width

Write $H_b=K_{b,b}$. We claim
$$
                    \|W_b-H_b a\|_{*,b}\ll b^{-1/2}.             \tag{8}
$$
In the second sum of (7) take one unit atom at $(i,x,v)$ before
multiplication by its signed mass. Let $d=h-j$. At a retained
$S^j x$ its coefficient is
$$
      p_{d-i-1}(\lfloor b+\theta d-\log_2 L_j(x)\rfloor+1-v)
                                                              \tag{9}
$$
if $d\ge i+1$, zero otherwise. This follows by subtracting
$v+G_j(x)$ from (4). We compare it to $r_b(d)$ for $0\le d\le h$.

Suppose first $D\le\sqrt b$. By (5) both indices $(n,t)$ of
$p_n(t)$ change by $O(D)$. For $|b-qd|\le b/4$ and sufficiently
large $b$ we can connect the two pairs by $O(D)$ unit steps,
decreasing $n$ and $t$. Throughout, $n,t-n\asymp b$ and
$t-2n=b-qd+O(D)$. Stirling's bounds on
$(n/t)2^{-t}\binom tn$ give
$$
       p_n(t)\ll b^{-1/2}\exp(-c_1(t-2n)^2/b).
$$
Indeed the binary entropy in natural logs has second derivative
at most $-4$ and maximum $\ln 2$ at $1/2$. The ratios
$$
 \frac{p_n(t+1)}{p_n(t)}=\frac{t}{2(t-n+1)},\qquad
 \frac{p_{n-1}(t)}{p_n(t)}=\frac{n-1}{t-n+1}
$$
differ from one by $O((1+|t-2n|)/b)$. Bound each adjacent
difference using the probability in its denominator. Absorbing
the linear factor into a wider Gaussian and using $D\le\sqrt b$
gives the following bound for the total difference at $d$,
with some $c_2>0$,
$$
                  O\left(\frac{D}{b}
                        e^{-c_2(b-qd)^2/b}\right).             \tag{10}
$$
Outside the central range every nonzero term has
$|t-2n|\ge b/8$ for large $b$. Since $n\le5b$, a fixed small tilt
in the appropriate direction gives exponential decay. The centered
gap has log moment generating function $O(s^2)$ near zero.
Missing indices cause no contribution from (9), and the mass
at $n=0$ vanishes at the requested total there. Thus (10) holds
throughout on decreasing $c_2$ if necessary.

The Gaussian sum costs $O(\sqrt b)$ and retained sites are
distinct. The error per atom in combined norm is therefore
$O(D/\sqrt b)$. For $D>\sqrt b$ it is $O(b)$, since there are
at most $5b+1$ terms with bounded coefficients at distinct sites.
Their total absolute source mass is $O(b^{-3/2})$ by (6).
Summation proves (8).

## 4. Combining two widths

For $s\ge1$ use the Gaussian on the real line
$$
 g_s(t)=\sqrt{\frac{q}{4\pi s}}\,
              \exp\left(-\frac{q^3(t-s/q)^2}{4s}\right).
$$
On the integer lattice it satisfies
$$
 \|r_s-g_s\|_1\ll s^{-1/2},\qquad
 \|r_s-g_s\|_\infty\ll s^{-1},\qquad
 R_s=1/q+O(s^{-1/2}).                                          \tag{11}
$$
To check the rounding, put $u=(n-s/q)/\sqrt s$ and
$t=\lfloor s+\theta n\rfloor+1$. On $|u|\le s^{1/12}$ we have
$t-2n=-q\sqrt s\,u+O(1)$. Stirling's formula for
$(n/t)2^{-t}\binom tn$ gives a prefactor
$(4\pi n)^{-1/2}(1+O((1+|u|)/\sqrt s))$. Taylor expansion of
the entropy about $1/2$ gives exponent
$-(t-2n)^2/(4n)+O((1+|u|^3)/\sqrt s)$. Replacing $n$ by $s/q$
in the leading terms costs at most the same relative order.
The pointwise error is $O(s^{-1}(1+|u|^3)e^{-c_3u^2})$.
The other indices have negligible tails by the Gaussian and
tilt bounds of Section 3, since $0<1/q<5$. This proves both norm
bounds. The integral of $g_s$ is $1/q$ and its lattice sum
differs by at most its total variation $O(s^{-1/2})$. Also
$r_s(1)>0$, so $R_s$ is bounded away from zero.

Put $\ell=b-m$ with $1\le m\le b/2$. If $F_m$ vanishes at the
intermediate site, all its successors fail $F_b$. We therefore
have the exact identity
$$
 K_{\ell,b}H_m\delta_x
    =\sum_{j=0}^{5b}(r_\ell*r_m)(5b-j)F_b(S^j x)\delta_{S^j x}.
                                                                    \tag{12}
$$
Here convolution is on the integers. For a fixed integer $j$,
divide $g_\ell(j-i)g_m(i)$ by $g_b(j)/q$. Completing the square
leaves a probability density in $i$ with mean $mj/b$ and variance
$2\ell m/(q^3 b)$. Its lattice sum differs from one by
$O(m^{-1/2})$ uniformly in the mean, again by total variation.
Since $\|g_b\|_{*,b}\ll1$, the convolution differs from $g_b/q$
by $O(m^{-1/2})$ in this norm.

Replacing $g_\ell$ by $r_\ell$ costs $O(\ell^{-1/2})$ in the
combined norm by (11), bounded first norms and $\ell\ge b/2$.
Replacing $g_m$ by $r_m$ costs $O(m^{-1/2})$ by its first norm
error and the $O(b^{-1/2})$ maximum of $r_\ell$. By (11) again,
$$
                  \|(r_\ell*r_m)/R_m-r_b\|_{*,b}\ll m^{-1/2}.
$$
For a unit atom, nonrepetition transfers this bound to (12).
The same argument gives $\|K_{\ell,b}u\|_{*,b}\ll\|u\|_1$
and $\|H_b u\|_{*,b}\ll\|u\|_1$. Apply (8) at $m$, then (12)
to $a$, then (8) at $b$. This proves the norm comparison in (2).
Both outputs have bounded combined norm. The bound
$$
 b\sum_z |U(z)^3-V(z)^3|\le
     3b\max(\|U\|_\infty,\|V\|_\infty)^2\|U-V\|_1
$$
gives the last part of (2) with $U=W_b$.

## 5. Component masses

For each fixed eventually periodic $x$, $\|H_b\delta_x\|_{*,b}$
tends to zero. Once $b$ exceeds the entry time and $5b$ exceeds
the period, all terms at $j\ge b$ vanish. The earlier terms have
exponentially small mass by the bounds of Section 3, since
$5-1/q>1$. More precisely, let $B$ be the eventually periodic
basin, $\tau(x)$ the time of entry to the cycle and $p(x)$ its
period there. Restricting (8) to this invariant set gives
$$
 \|W_b\mathbf 1_B\|_{*,b}
 \ll b^{-1/2}+
      \sum_{\substack{x\in B\\\tau(x)>b\ \mathrm{or}\ p(x)>5b}} |a_x|.
$$
The tail vanishes by absolute summability. The estimate gives no
rate for this tail.

For fixed $x,y$ in one escaping component, their paths agree
after fixed, possibly different delays. The initial terms tend
to zero in combined norm. The weights on the common path differ
only by a fixed translation of the zero-extended $r_b$. This
costs $o(1)$ in combined norm by (11), since for $g_b$ a unit
translation costs $O(b^{-1/2})$ in first norm by total variation
and $O(b^{-1})$ in maximum norm by differentiation. Choose one
representative $x_E$ per escaping component. Absolute summability
of $a$ and the uniform operator bound now give
$$
 \left\|W_b-\sum_E c\rho_E H_b\delta_{x_E}\right\|_{*,b}\to0 .
$$
Indeed one may first truncate $a$ to finite support, perform the
replacements there and bound both discarded tails by a constant
times their absolute mass. This imposes no common entry date
or meeting time.

The representative paths are disjoint and have no repetitions.
The cube estimate of Section 4 reduces (3) to
$$
 b\sum_n r_b(n)^3=b\int_{\mathbb R}g_b(t)^3\,dt+o(1)
                  \longrightarrow\frac1{4\pi\sqrt3}.
$$
The replacement uses (11) and the lattice error for $g_b^3$
is at most twice its peak, $O(b^{-3/2})$, before scaling.
By (5), each retained start contributes at most $C_0 2^{-b}$.
Triples with repeated entries therefore cost at most
$3b C_0 2^{-b}\sum_z W_b(z)^2=O(\sqrt b\,2^{-b})$.
Finally every escaping component contains an odd successor prime
to three. Apply
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
there with no ternary digits prescribed to obtain $\rho_E>0$.
Removing initial powers of two covers arbitrary positive starts.

## 6. A finite triple in the basin of one

For $193,195,199$ the first ten gaps, written as single digits,
are respectively $2232111122$, $1411311122$, $1122311114$.
Each list has total 17 and leads to 91. The next 25 gaps are
$1211211123112121111131114$ of total 37 and lead to 577.
Each step can be checked by $2^g z=3x+1$ with $z$ odd.
Now $128\cdot3^{35}<2^{54}\cdot577\le256\cdot3^{35}$.
The next eight gaps $22431154$ lead to one, which is fixed,
so 577 cannot return to itself. Thus all three starts pass (1)
at $b=7$ and all reach one.
