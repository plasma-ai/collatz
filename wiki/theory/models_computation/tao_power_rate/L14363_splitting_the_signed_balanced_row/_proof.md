---
name: theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_proof
desc: |
  Split at the first visit to a sparse set. Telescope a
  Gaussian primitive on the remaining path. Remove the
  initial departure on paths still waiting, keeping both
  cutoffs. Exchange mixed endings for the translated signs.
tags: []
sources: []
created: 2026-12-23T00:42:14Z
updated: 2026-12-23T00:42:14Z
---

# theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_proof

***

For the [[theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_index|two limits of L14363]]
use the first visits of L13807, the residue estimate of L13897
and the positivity result of L14132. Keep $L,m,R,\gamma,c$ as
on the card. Write $\log=\log_2$, $\theta=\log 3$,
$Z_h=2J_h-h$ and $p_k(i)=2^{-k}\binom ki$, zero outside
$0\le i\le k$. We use
$$
 p_k(i)\ll(1+k)^{-1/2}\exp\big(-c_0(2i-k)^2/(1+k)\big)
$$
with an absolute $c_0>0$, by Stirling's formula in the central
half and the exponential binomial tail outside it. The first
$k$ parity bits run once through all words on every full period
modulo $2^k$. Indeed adding $2^k$ preserves them and adds
$3^{J_k}$ at date $k$, toggling the next bit.

## 1. A set met by every path

Fix $0<e<1/64$ and a large integer $Y$ with
$(1+e)\log(3+1/Y)<2$. Put
$$
 d(v)=\max(1,\lfloor(\log v)^{1/3}\rfloor),\qquad
 B=[1,Y]\cup\{v\ge1\mid |Z_{d(v)}(v)|>e d(v)\}
$$
on the integers. On $[2^l,2^{l+1})$ the fraction in $B$ is
$O_e(\exp(-c_e l^{1/3}))$ for large $l$, by parity coding and
the binomial tail at the at most two possible lengths. Thus
the square roots of these fractions times $1+l$ are summable.

Before first entry to $B$, take consecutive blocks of $d(v)$
steps from each new block start $v$. If all their departures
avoid $B$, each block multiplies its start by at most
$$
 2^{-d(v)}(3+1/Y)^{(1+e)d(v)/2}\le 2^{-\kappa d(v)}
$$
for fixed $\kappa>0$. Complete blocks have total length at most
$\log x/\kappa$ from start $x$. Any final partial block has
length $O((1+\log x)^{1/3})$ and each step at most doubles its
input. Thus entry always occurs, and
$$
 h+\log y\ll 1+\log x,\qquad y=T^h x,                         \tag{3}
$$
up to and including that entry.

By [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807 (1),(2)]]
the first site $y$ in $B$ has limiting masses $d_y$ summing
to one, in total variation. Grouping by the outcome from $y$
therefore gives the three natural densities. A path with no
repeat tends to infinity since it has only finitely many sites
below each bound. Every nonempty outcome contains a site prime
to three, by taking the image of an odd departure. Its visitors
have the same outcome and have positive density by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].

## 2. A bound for all long suffixes

Write $F_y(h,j)$ for the sum of $1/x$ at first entry to $B$
at $y$ with time $h$ and odd count $j$, zero on impossible
indices. Put $b=\log y+h-\theta j$. By
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807 proof (1),(2),(4)]],
each such start satisfies $x\le2^b\ll x$. Moreover, with
$$
 E_y(a,i)=F_y(a,i)-\tfrac12 F_y(a-1,i)-\tfrac12 F_y(a-1,i-1),
 \qquad b'=\log y+a-\theta i,
$$
we have
$$
 F_y(h,j)=\sum_{a=0}^h\sum_i E_y(a,i)p_{h-a}(j-i),\qquad
 \sum_{y,a,i}\sqrt{1+|b'|}\,|E_y(a,i)|<\infty .               \tag{4}
$$
At any nonzero term $a+\log y\ll1+|b'|$ by (3) and the size
bound, since a shift of one step changes $b'$ by a bounded amount.

Consider any length $n$ with prescribed total count $j_0$,
$|2j_0-n|\le2$, and no departure from one before $n$.
Suppose entry occurs at $h\le n$ and put $u=n-h$.
The suffix satisfies
$$
 r=Z_u(y)\ge\lambda u-(1+\lambda)\log y,\qquad
 \lambda=\frac{2}{\log(10/3)}-1>0,                            \tag{5}
$$
because $1\le T^u y\le y(10/3)^{J_u(y)}2^{-u}$.
Use $j=j_0-J_u(y)$ in (4). For a fixed term $(y,a,i)$ and
$k=n-u-a\ge0$ the kernel imbalance is
$$
 2(j-i)-k=2j_0-n+a-2i-r .
$$
For $u\le C(1+a+\log y)$ the sum over these distinct lengths
$k$ of the kernel maxima is $O(\sqrt{1+|b'|})$. Beyond this,
with $C$ sufficiently large, the absolute imbalance is at least
$\lambda u/2$. The kernels there sum to $O(1)$. Indeed for
$u\le k$ use $1+k\asymp1+n-a$ and sum a Gaussian of width
$\sqrt{1+n-a}$ times its inverse width. For $u>k$ use
exponential decay in $u$. For each fixed term the sum over
$u>K\sqrt n$ tends to zero in the iterated limit of upper
limits as $n\to\infty$, then $K\to\infty$.

These estimates apply before any restriction on $x$ within
a cell, by bounding the mass by the whole $F_y(h,j)$ first.
Thus (4) gives an absolute $O(1)$ mass bound, for fixed $B$,
for all such paths with entry by $n$. The part with
$u>K\sqrt n$ vanishes in the stated iterated limit.

## 3. The split on paths with entry

A nonzero sign excludes departures from one before $2N$.
An earlier visit forces alternation, and a first visit exactly
at the last departure has preceding site two. Use Section 2
with $n=2N$ and $j_0=N$. Count first entries at $h<2N$ here,
leaving $h\ge2N$ to Section 4. Put $s=\sqrt N$. It suffices
to treat $1\le u\le Ks$ for fixed $K$, then let $K$ grow.

For $j=N-J_u(y)$,
$$
 b=2\gamma N+\log y-\gamma u+\tfrac12\theta r\gg N .
$$
In L13807 (2) the normal argument is
$(-r-2\log y/\theta)/\sqrt{b/\gamma}$. Its error after
division by $\sqrt{b/\gamma}$ sums to $o_K(1)$ over labels
and $u$, since that theorem sums the suprema over both
indices and there are $O_K(s)$ suffix lengths. The main
term per cell is $O(d_y/s)$, so we may exhaust the labels
by finite sets at fixed $K$. For each fixed $y$ the whole
cell lies below $4^N$ eventually and, uniformly in this range,
$$
 F_y(h,j)=\frac{c d_y}{\sqrt\pi\,s}
             \exp(-r^2/(4N))+o_{K,y}(1/s).                     \tag{6}
$$

Bounded $u$, including $u=1$, cost $o(1)$ for a fixed label.
A label reaching one can contribute only for bounded $u$.
For each missed label, every start in the cell satisfies
$$
 x/R\asymp y\,3^{J_u(y)}2^{-u}.
$$
On an eventual cycle this tends to zero, since a complete
lap has positive additive term and multiplier strictly below
one. On escape it tends to infinity. Indeed the distinct-path
product bound in L13807 proof Section 1 gives
$T^u y\ll y\,3^{J_u(y)}2^{-u}$. Thus all sufficiently long
suffixes for this label belong on the same side of the cutoff.

For $u\ge2$ the last-pair sign on the cell is
$(Z_u(y)-Z_{u-2}(y))/2$. Put $G(v)=\int_0^v e^{-w^2/4}\,dw$.
After removing $c d_y/\sqrt\pi$, the signed main term of (6) is
$$
 \tfrac12\big(G(Z_u(y)/s)-G(Z_{u-2}(y)/s)\big)+O(s^{-2}),
$$
since $G''$ is bounded. The sum telescopes separately on each
parity. Its two lower endpoints vanish in the limit. By (5)
the two upper values of $G$ approach $\sqrt\pi$ as $N$ and
then $K$ grow. Thus a fixed missed label contributes $c d_y$.
For fixed $K$ the telescoped expressions are bounded uniformly
by a constant times $d_y$ after taking the limit superior in
$N$. Hence one may first use (6) at fixed $K$, then pass to
large $K$ by summability of $d_y$ and the tail in Section 2.
This gives (1) for paths with entry.

## 4. The paths still waiting

For $h\ge2$ use either of two tests. Prescribe a last pair
$ab$, or prescribe $T^h x\bmod4$ to be a fixed residue.
For $U\ge0$ let $G_U(h,j)$ sum $1/x$ on this test with
$$
 x\le 2^{U+h-\theta j},\qquad J_h(x)=j,\qquad
 T^i x\notin B\quad(0\le i<h).
$$
Use zero for impossible counts. Uniformly in $U,j$, for $h\ge3$
and every $A>0$,
$$
 G_U(h,j)-\tfrac12G_U(h-1,j)-\tfrac12G_U(h-1,j-1)
                       =O_A((1+h)^{-A}).                      \tag{7}
$$

Delete the initial exclusion $x\notin B$ and write $v=Tx$.
The remaining exclusions force $\log v\gg h-O(1)$ by (3).
Thus the deleted test costs a rapidly decreasing tail of the
octave fractions of $B$, since $x\ge v/2$. The even inverse
is exact. The odd inverse has weight $3[v\equiv2\bmod3]/(2v-1)$
and upper cutoff $2^{U+h-1-\theta(j-1)}+1/2$ for $v$.
Removing this extra half unit and replacing $2v-1$ by $2v$
cost exponentially little, by the same lower bound on $v$.

It remains to sum $(3[v\equiv2\bmod3]-1)/(2v)$ on the
remaining test. In $[2^l,2^{l+1})$ we can erase the exclusions
on the first $\min(h-1,\lfloor l/4\rfloor)$ departures at
cost $O_A((1+l)^{-A})$. Indeed their heights lie between
$l/2$ and $2l$ for large $l$. At each date the bad blocks
have one of $O(l^{1/3})$ lengths comparable to $l^{1/3}$,
all inside the first $l$ fair bits. Use a union bound and
the exponential binomial tail on the whole octave, which
bounds the cost on every subinterval as well.

If $h-1\le\lfloor l/4\rfloor$, the test left after erasure
has period dividing $2^{h-1+2}$, including the terminal
residue if used. Complete periods with the factor three
cancel. Otherwise erase just $r_0=\lfloor l/8\rfloor$
exclusions. At least two steps remain for large $l$, so
the test is a function of $(J_{r_0}(v),T^{r_0}v)$. For
subintervals of length $D\ge2^{l/2}$ use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
with step one, modulus three and $r_0\ge(\log D)/9$.
The unsmoothed sum of the numerator on this test is
$O_A(D(1+l)^{-A})$. For shorter subintervals use the
trivial $O(2^{l/2})$ bound. Partial summation gives rapid
decay for the weighted sum in both cases. Summing over
$l\gg h-O(1)$ proves (7).

At $h=2$ the last-pair test gives
$[j=a+b]U\ln2/4+O(1)$ and the residue test gives
$p_2(j)U\ln2/4+O(1)$. Use periods four and sixteen,
respectively, since a fixed two-bit word permits each
terminal residue once modulo sixteen. The two exclusions
cost $O(1)$ by summing over $B$ and its one-step preimage.
Convolve (7) with $p_{n-h}$ up to $(n,j_0)$. The error is
$o(1)$ uniformly in $U,j_0$, since after summing over $j$
the errors are summable in $h$ and every fixed row receives
a vanishing maximum kernel. The respective main terms are
$$
 \frac{U\ln2}{4}p_{n-2}(j_0-a-b),\qquad
 \frac{U\ln2}{4}p_n(j_0).                                     \tag{8}
$$
At $(2N,N)$ the first expression agrees for $11$ and $00$
by symmetry. Use $U=0$ for $x\le R$ and $U=\theta N$ for
$x\le L$. Subtraction completes (1). On the full row the
two canceled terms each have order $\sqrt N$.

## 5. The translated tests

Write $\tau(x)$ for the first visit to one, infinite on a miss.
For $j_\pm=m/2\pm1$ the mass of starts with $\tau\ge m$,
$J_m=j_\pm$, any one prescribed terminal residue modulo four,
and $x\le2^{U+m-\theta j_\pm}$ is
$$
                   p_m(j_\pm)U\ln2/4+O(1) .                   \tag{9}
$$
Indeed (8) gives the part avoiding $B$ at all departures.
The additional paths enter $B$ before $m$ without departing
from one, so Section 2 bounds them by $O(1)$ uniformly in $U$.

Put $Y_m=T^m x$. The shift $t(-1)^N2^m$ keeps the first $m$
bits. It adds $t$ modulo four to $Y_m$ at either candidate
count $j_-=N-2$ or $j_+=N$, since $3^{J_m}\equiv(-1)^N\bmod4$.
The positive terms require $(J_m,Y_m\bmod4)=(j_-,3-t)$
and the negative ones $(j_+,-t\bmod4)$. At $\tau\ge m$,
use (9) with $U=2+\theta j_\pm$. The difference of the main
terms is $O(m^{-1/2})$ by symmetry.

At $\tau=h<m$, $Y_m$ equals two at odd $h$ and one at even
$h$, with $\lceil(m-h)/2\rceil$ odd departures after arrival.
Let $F(h,j)$ sum reciprocals of first arrivals to one at
$(h,j)$, and set
$$
 H_1=\sum_{\substack{0\le h<m\\h\ {\rm odd}}} F(h,(h-3)/2),
 \qquad H_{-1}=\sum_{\substack{0\le h<m\\h\ {\rm even}}} F(h,h/2+1).
$$
These cells lie below $L$ since $x\le2^{h-\theta j}$.
The residue test gives $S_t(\mathrm{id})=t H_t+O(1)$.
By L13807 (2) on the singleton $\{1\}$, along either list
$F(h,j)=\sqrt{2/\pi}\,c\rho/\sqrt h+o(h^{-1/2})$ as
$h\to\infty$. The sum of $h^{-1/2}$ on either parity from
one to $m-1$ is $\sqrt m+O(1)$. This proves the first limit
in (2).

## 6. One permutation for both shifts

For $2^{m^{1/3}}<x\le2^{\beta m}$ select
$$
 (J_m,Y_m\bmod4)=(j_-,2)\quad\text{for }E_1,\qquad
 (J_m,Y_m\bmod4)=(j_+,1)\quad\text{for }E_{-1}.
$$
For each $x\in E_t$ exchange it with the representative of
$x-t(-1)^N2^m$ modulo $L$. Fix everything else. The chosen
starts are distinct modulo $2^m$, and the partners all exceed
$2^m$. Thus these swaps are disjoint and move at most
$2^{1+\beta m}$ starts. They exchange residues one and two,
so only the mixed endings change and the total counts are
$N-1$ or $N+1$. On the selected start the shifted sign is
$t$ for its assigned shift and zero for the other. On its
partner both shifted signs are zero by the same residue test.

Every early arrival counted by $H_t$ has
$\log x\le\gamma m+O(1)$. The excluded small starts cost at
most $O(m^{1/3})$ by harmonic summation. Apply (9) at the
upper cutoff with $U=(\beta-\gamma)m+O(1)$ to get
$$
 \sum_{x\in E_t}\frac1x
   =H_t+p_m(j_-)(\beta-\gamma)m\ln2/4+o(\sqrt m).
$$
The partner reciprocals sum to $O(2^{-(1-\beta)m})$.
Subtracting $t$ times the reciprocal differences from
$S_t(\mathrm{id})$ cancels $t H_t$. Since
$p_m(j_-)\sim1/\sqrt{\pi N}$ this gives the second limit
in (2).
