---
name: theory/g2_divergence/L14394_first_hits_from_larger_generating_sets/_proof
desc: |
  Transfer the duration tail for strict arrivals past the
  last scan. Bound losses to earlier exits by a short
  inverse count and a long count in ternary classes.
tags: []
sources: []
created: 2026-12-23T02:41:19Z
updated: 2026-12-23T02:44:16Z
---

# theory/g2_divergence/L14394_first_hits_from_larger_generating_sets/_proof

***

Use the notation of the [statement](_index.md). Write $\log$
for the binary logarithm, $\sigma=1/128$, $\theta=\log 3$
and $\beta=\theta-1$. A unit here is a positive integer
prime to three. We use the integer strict arrival estimates
and first-visit decomposition below. The bound on confined
segments enters only in Section 5.

## 1. The time error

Let $G_z(h)$ be the strict sum defining $\kappa(z)$ before
taking the limit, zero for $h<0$. From
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 1]]
we have uniformly for all positive $z$ and $h\ge0$
$$
 |G_z(h)-\kappa(z)|+\sum_{j>h}|G_z(j)-G_z(j-1)|
        \ll (1+h)^{-8},\qquad \kappa(z)\asymp1\quad(3\nmid z).
                                                               \tag{4}
$$
Indeed summing its integer row $K_z(h,k)$ over $k$ sums each
shifted binomial law to one. Thus $G_z(h)$ is the sum of the
signed errors $E_{z,i}(a)$ through $a=h$. Their absolute
duration tail gives both terms in (4). These are actual
integer paths, including even and periodic terminals. In
particular each whole row has bounded supremum and variation.

Call $z$ a head if $2^{\sigma i}T^i z\ge z$ for all $i\ge0$.
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
the law $\pi$ exists and is supported on the unit heads.
By [[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, (6) and (7)]],
$\kappa(z)/z=c\pi(z)$ at every head. With both costs one,
the same proof expresses $F_n$ as a sum of signed translates
$$
               \pm \frac{G_z(n-t)}z\,\delta_{T^t z}.             \tag{5}
$$
Here $\delta_y$ is unit mass at $y$. Keep the first visit
from $z$ to $A$ if the head inequality holds through that
visit, with positive sign. Only for these retained $z$, if
the inequality ever fails, subtract the first visit from
the first failure onward when one exists. The two labels can
differ. The identity applies at fixed $X$ since $A$ is
finite. We estimate the translates directly to obtain
uniformity in $X$.

For any $u\in U$ the first label it sees is its recorded
outcome, with no hit in the omitted case. A cycle contained
in the box precludes exit and has only its own minimum
eligible. Write $d(u)\le H$ for this first date when it
exists. A positive term at a cycle minimum forces the head
inequality forever since all subsequent sites are at least
that minimum. For $z\le B$ an exit by date $128\log z$ is
impossible for large $X$, since
$$
 T^i z+1\le (3/2)^i(z+1),\qquad 0.01(1+128\beta)<1 .
$$
Beyond that date positivity guarantees the head inequality.
Hence the retained $z\le B$ are precisely the heads with a
label, each giving only the positive translate at $d(z)$.
By (4) the error from replacing that translate by
$c\pi(z)\delta_{b(z)}$ for $n\ge N$ and its variation after
$N$ are both $O(D^{-8}/z)$.

## 2. Counting exit labels and large origins

We use two elementary word bounds. The first $j$ parities
run once through all words on any $2^j$ consecutive starts.
Indeed adding $2^i$ preserves the first $i$ bits and adds
$3^k$ to the state at date $i$ for their odd count $k$,
toggling the next bit. Also, the number of $j$-bit words
with at least $0.626j$ ones is at most
$$
              (8/3)^j(3/5)^{313j/500}\le 2^{0.954j}.           \tag{6}
$$
Weight each one by $5/3$. The last inequality is
$2^{1023}\le3^{187}5^{313}$. We also use
$(1-\sigma)/\theta>0.626$, since $3^{971}<2^{1539}$ and
$127\cdot971\cdot500-128\cdot313\cdot1539=4$.
Both integer comparisons follow by repeated squaring.

Let $E$ be the number of exit labels. For each one take the
last site $v\le\sqrt X$ before exit on one generating path.
Different labels give different $v$. At
$j=\lfloor\log\sqrt X\rfloor$ steps from $v$ the path has
yet to exit by the growth bound, and $T^j v>\sqrt X$.
With $k$ odd departures the affine formula gives
$T^j v\le3^k(2^{-j}v+1)$, by summing the additive terms
after division by $3^k$. Thus $k\ge j/\theta-O(1)>0.626j$
eventually. Two parity periods suffice, so
$$
                       E\ll X^{0.477}.                          \tag{7}
$$

In $V=2^j\le z<2V$, survival of the head inequality through
$j$ gives $T^j z\ge 2^{-\sigma j}z$. The same affine bound
forces at least $(1-\sigma)j/\theta-O(1)$ odd steps. By
(6) the reciprocal cost of these $z$ is $O(V^{-0.046})$.
This proves $\sum_{z\ {\rm head}}1/z\ll1$, so the total error
and variation from $z\le B$ in Section 1 are $O(D^{-8})$.
For $z>B$ this count costs $O(B^{-0.046})$ over all octaves.

Every other retained $z>B$ has a positive term at an exit
$a$ at some $t<j$. Thus $X<a\le2^t z<2V^2$. Through $t$
every input is at least $V^{1-\sigma}$, so for $k$ odd steps
$$
                2^t3^{-k}a=z\exp(O(jV^{\sigma-1})).
$$
This follows by multiplying $1+1/(3T^i z)$ at odd departures.
At fixed $a,t,k$ all such $z$ lie in an interval of length
$O(j V^\sigma)$. Counting integers, including rounding,
and using (7) bounds the reciprocal cost per octave by
$$
       O\big((1+j)^3 V^{0.954+\sigma-1}\big).
$$
Summing from $V>\sqrt{X/2}$ gives $O(X^{-0.00046})$. The
same bound holds for $B^{-0.046}$. Each retained origin
pays for at most two translates, each costing $O(1/z)$ in
supremum and full variation by (4). This proves the terms
of (1) involving $F$ with $P_B$ as allocation. To extend to
$P$ use the same octave bound on heads and (4) to get
$$
 \|P-P_B\|_1\le\sum_{z>B}\pi(z)\ll B^{-0.046}.
$$
By
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
at offset one, for each fixed finite nonempty $A$ the
densities exist and $F_n(y)\to c r(y)$. Taking that limit
proves the remaining term. The empty set gives zero.

## 3. Short paths to an earlier exit

Fix $n\ge N$ and a unit $u\in U$ with $b(u)=y$. Count
strict arrivals to $u$ at time $n-d(u)$ followed by the
path from $u$ to $y$. Their reciprocal mass is
$$
             \frac{\kappa(u)+O(D^{-8})}{u}.                    \tag{8}
$$
A lost path has an earlier label on its strict prefix.
A cycle minimum would be at most $u$, contrary to strictness.
Thus the earliest such label is an exit $X<a\le2X$. The
time $r$ from $a$ to $u$ is fixed by $a,u$, since strictness
precludes an earlier $u$. Halving is the fastest possible
descent and strictness holds at $a$, giving
$$
 \tfrac12\log X\le\log(a/u)\le r<128\log(2X).                  \tag{9}
$$

Cut at the earliest tilted minimum through the hit at $a$.
Call the site $v$, the remaining time to $a$ $s$, and put
$m=s+r$. Thus the head inequality holds at $v$ through
$s$, and the whole $m$-step path from $v$ arrives strictly
at $u$. For fixed $v,m$ the initial prefix costs $O(1/v)$
by (4) at time $n-d(u)-m$.

Use an integer cutoff $W\ge0.007\log X$. Split the lost
reciprocal mass at $s=W$ into $R_{<W}$ and $R_{\ge W}$.
For the short paths we have
$$
 u R_{<W} \ll E\min\left\{4^W u/X,\ (1+W)^3(u/X)^\rho\right\},
 \qquad \rho=\frac{1+\beta}{1+128\beta}.                        \tag{10}
$$
Indeed at fixed $a,s$ there are at most $2^s$ possible
$v$, each above $X2^{-s}$. Summing proves the first bound.

For the second, any site $p$ with $k$ steps left to $a$
on the path from $v$ satisfies
$$
 \frac pu\ge\max\left\{2^{k/128}(a/u)^{1/128},
                       \tfrac12\,2^{-\beta k}a/u\right\}
             \gg (X/u)^\rho .
$$
Use strictness, (9) and $a+1\le2^{\beta k}(p+1)$, then
take the geometric mean with weights proportional to
$128\beta,1$. Write $Z=u(X/u)^\rho$. For $J$ odd steps
from $v$ to $a$, the correction product has logarithm
$O(s/Z)$ by this bound and also $O(1/u)$ by summing
$1/p$ geometrically backwards from the strict arrival at
$u$. Thus $v$ is comparable to $2^s3^{-J}a$ and lies within
relative distance $O(s/Z)$ of it. Since $v\gg Z$, the
reciprocal mass at fixed $a,s,J$ is $O((1+s)/Z)$ including
integer rounding. Sum over $0\le J\le s<W$ to obtain (10).

## 4. Long paths counted by a ternary residue

For $s\ge W$ put $q=\lfloor m/20000\rfloor$. Then $q\le s$
by (9) for large $X$. Drop the exit condition, keeping
$T^qv\ge 2^{-\sigma q}v$ and strict arrival at $u$ in $m$
steps. Write $w=T^q v$ and $h=m-q$.

For any fixed class modulo $3^k$ with $0\le k\le q$, let
$S$ consist of the $w$ in that class arriving strictly
at $u$ in $h$ steps. We have
$$
                  \sum_{w\in S}u/w\ll (h+1)3^{-k}.             \tag{11}
$$
In fact for $i$ odd departures the product
$P'=2^h u/(3^i w)$ has $\log P'\ll1/u$ by strictness.
Consequently
$$
 0\le2^h u-3^i w=2^h u(1-1/P')\ll2^h,\qquad
 u/w\ll 3^i2^{-h}.
$$
At fixed $i$ the integers on the left are spaced by at
least $3^{i+k}$. The possible extra endpoint costs at most
a constant times $3^{-k}$ since
$3^i2^{-h}\le 2^{-\sigma h}\le3^{-q}$ by strictness and
$h\ge19999q$. This proves (11) after summing over $i$.

A $q$-bit word from $v$ to $w$ with $k$ odd departures
fixes $w$ modulo $3^k$ by the affine formula and determines
$v$ from $w$. Again the strict path product is bounded, so
$$
              2^{-\sigma q}\le w/v\ll 3^k2^{-q}.
$$
Thus $k\ge0.626q$ for all sufficiently large $X$, since
$q\to\infty$ uniformly by (9). Multiply (11) by the upper
bound on $w/v$ and sum over words using (6). For this $m$
the lost mass times $u$ is $O((m+1)2^{-0.046q})$. No
count over $a,s$ remains. For fixed $v,m$ the prefix bound
in Section 3 already includes every start at the required
date. Summing from $m\ge W+\tfrac12\log X$ gives
$$
 u R_{\ge W}\ll (1+W+\log X)\,2^{-(0.046/20000)(W+\frac12\log X)}.
                                                               \tag{12}
$$

For general $U$ take $W=\lceil0.007\log X\rceil$. The first
bound in (10) gives $O(X^{-0.009})$ by (7), and (12) gives
$O(X^{-0.000001})$ since $0.046/40000>0.000001$.
For $U=[1,B]\cap\mathbb Z$ take $W=\lceil5000\log X\rceil$.
Here $E\le B$, $u\le B$ and $0.99\rho>0.0206$ by
$\theta<1539/971$. The second bound in (10) costs
$O((1+\log X)^3 X^{-0.0106})$, and (12) costs
$O((1+\log X)X^{-0.0115})$. Both are $O(X^{-0.0105})$.

Subtract these losses in (8) and use $\kappa(u)\asymp1$.
For the heads with positive $\pi$ mass anywhere in $U$ the
families counted in (8) are disjoint, since their earliest
global tilted minimum identifies the head. Sum over these
heads at $y$ to get (2), restricting to $z\le B$ for the
$P_B$ version. Use (8) individually for (3).
Pass to the fixed-set limit for $r(y)$ in both estimates.

## 5. Timing and peaks

The sites strictly before any generating path stops are
distinct and in $[1,X]$. They include the first lap if
the path stops on repetition. Thus any uniform bound on
the length of such a segment bounds $H$, with no factor
for the number of paths. By
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
the length is at most $10X^{1-\eta}$ with $10/\eta<200$,
giving $H=o(X^{0.95})$. The confined segment conclusion of
[[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_index|L14393]]
gives $H=o(X^{0.89926})$ on its stated inputs. Thus at
either corresponding $N$ the time error is $O(N^{-8})$.

Take $U=[1,\sqrt X]\cap\mathbb Z$. Suppose $M_X\ll X^{-\delta}$.
For a unit $v$ and any large attained height put $X$ one
less than that height. Either $v>\sqrt X$, or the first
exit from $v$ gives $M_X\gg1/v$ by (3). Hence the height is
$O(v^{\max(2,1/\delta)})$. For a multiple of three halve to
its odd part and take one more step to a unit at most $2v$.
Conversely if all peaks are bounded by $C'v^a$ with $a>0$,
a head giving an exit must exceed $(X/C')^{1/a}$. Its total
mass together with all such heads is $O(X^{-0.046/a})$ by
Section 2 and $\pi(z)\ll1/z$. Equation (1) gives power decay
even of the sum over exit labels, as required.
