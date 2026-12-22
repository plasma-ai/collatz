---
name: theory/models_computation/tao_power_rate/L14100_relative_avoidance_of_a_height_band/_proof
desc: |
  Count arrivals in short intervals. Keep the actual
  correction in the rotation sum. Integrating over one octave
  of thresholds detects a surviving frequency.
tags: []
sources: []
created: 2026-12-18T06:02:40Z
updated: 2026-12-18T06:02:40Z
---

# theory/models_computation/tao_power_rate/L14100_relative_avoidance_of_a_height_band/_proof

[[theory/models_computation/tao_power_rate/L14100_relative_avoidance_of_a_height_band/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14100_relative_avoidance_of_a_height_band/_index|statement]].
Write $F=F_*$, $\lambda=1/128$. All probabilities on
arrival paths use the whole strict row as denominator.
For gaps bounded below the comparison follows from
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof|L14099 §§4 and 5]]
by a finite grid. Indeed each numerator is monotone in
the gap since the last site above $X$ is independent of
the width. The three integrals are continuous. We take
$g\to0$ below.

Sections 1 to 3 give a sufficient scale uniformly in the
terminal. Sections 4 and 5 keep a logarithmic correction
which improves this at a fixed terminal. Section 6 treats
the other direction by varying the threshold on a single
row. Section 7 deduces the two criteria.

## 1. The height law on short intervals

Use binary logs and put $h=2-\theta=2\gamma$. Suppose a
convergent denominator $Q$ of $\theta$ satisfies
$1/g=o(Q)$ and $Q=o(\sqrt H)$. In particular $g\sqrt H$
tends to infinity.

As in L14099 §1, let $\mathcal V_u$ consist of all strict
starts $v$ to $u$ over all durations. Each $v$ has a unique
duration $m$ and odd count $k$. Put
$$
            t=\log(v/X),\qquad Z=(k-H/h)h^{3/2}/\sqrt{2H}.
$$
Let $I$ be any interval of length $O(g)$ in $|t|\le C\log H$.
Let $\mathcal D$ prescribe $a\le C\log H$ initial departure
bits and one residue of $v$ modulo $3^e$ for fixed $e\ge0$.
For fixed $z\in\mathbb R\cup\{+\infty\}$ the narrow interval
version of L14099 (6) is
$$
 \sum_{\substack{v\in\mathcal V_u\cap\mathcal D\\
                  t\in I,\ Z\le z}}\frac{u}{b_u v}
     =2^{-a}3^{-e}\big(2\ln(2)|I|\Phi(z)+o(g)\big).           \tag{4}
$$
Here $\Phi$ is the standard normal distribution function
and $b_u\asymp1$ is from L13814 (1). The error is uniform
in the odd terminal prime to three, interval and digits,
for any fixed $C$. Either endpoint convention is allowed.

### The free renewal sum

Write $\nu$ for the law of $G-\theta$ with
$\Pr(G=j)=2^{-j}$ for $j\ge1$, and put
$U_N=\sum_{i=0}^N\nu^{*i}$. Use the count cutoff
$$
         N=\left\lfloor H/h+z\sqrt{2H}/h^{3/2}\right\rfloor
$$
or $N=\infty$ for the full sum. For an interval $J$ of
length $O(g)$ within $O(H^{1/4})$ of $H$, we have
$$
                   U_N(J)=|J|\Phi(z)/h+o(g).
$$
This holds also with an integer shift of $O(H^{1/4})$ in
the finite cutoff.

Indeed row $i\ge1$ has atoms at $n-\theta i$ for integers
$n\ge i$. In any $Q$ consecutive positive rows there are
$Q|J|+O(1)$ such atoms in $J$. The lower bound on $n$ is
automatic here. Replacing the rotation step by the convergent
with denominator $Q$ moves the points of a translated grid
by at most $1/Q$ on the circle, so only boundedly many
can cross the endpoints. A partial block contains at most
$O(Qg+1)$ atoms by extending it to a full block. Thus any
$O(\sqrt H)$ consecutive rows contain $O(\sqrt H g)$ atoms.

For $w=(i-H/h)/\sqrt H$ in a fixed bounded interval, the
weight of each such atom is
$$
 2^{-n}\binom{n-1}{i-1}
   =H^{-1/2}f(w)+o(H^{-1/2}),\qquad
 f(w)=\sqrt{h/(4\pi)}\exp(-h^3w^2/4).
$$
This follows by Stirling as in L13814 proof (9), since
$n-2i=-hw\sqrt H+O(H^{1/4})$. The errors sum to $o(g)$
by the atom count. The oscillation of $f$ on each block
is $o(1)$ as $Q=o(\sqrt H)$. Replacing the block counts
by $Q|J|$ costs $O(1/Q)=o(g)$ in total. A partial block
costs $O((Qg+1)/\sqrt H)=o(g)$. Riemann summation therefore
gives $|J|$ times the integral of $f$ over the retained
range up to $z\sqrt2/h^{3/2}$, with error $o(g)$.
The allowed shift moves this endpoint by $o(1)$.

For $H/(2h)\le i\le2H/h$, the bound in L13814 proof (9)
gives weight $O(H^{-1/2}\exp(-c w^2))$ per atom for some
$c>0$. Each unit interval of $w$ contains $O(\sqrt H g)$
atoms as above. Outside this range the total is exponentially
small in $H$ by the same bound. We may thus let the retained
range grow after dividing by $g$. The integral through the
cutoff is $\Phi(z)/h$, proving the free estimate.

### The strict odd rows

Use [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814 proof §§3 to 5]].
For odd $v\in\mathcal V_u$
of odd count $i$, put mass $u/v$ at $\log(v/u)$ in $K_i$.
Set $M_i=K_i-K_{i-1}*\nu$ for $i\ge1$ and
$R=\lfloor H^{1/4}\rfloor$. Iterating from $K_R$ gives,
for $N\ge R$ finite,
$$
 \sum_{i=0}^N K_i
   =\sum_{i<R}K_i+K_R*U_{N-R}
                 +\sum_{i=R+1}^N M_i*U_{N-i}.                \tag{5}
$$
For $H+I$ the middle term satisfies
$$
          (K_R*U_{N-R})(H+I)
                 =b_u\ln(2)|I|\Phi(z)+o(g).
$$
Indeed $K_R$ has mass $h\ln(2)b_u+o(1)$ and exponentially
small tails beyond $20R$ by L13814 proof §§4 and 5.
Apply the free estimate at each remaining translate, using
the uniform unit interval bound of L13814 proof (9) on
the tails. The same conclusion holds with $O(\log H)$
shifts of the height interval and count cutoff.

From here on it suffices to have this **averaged** estimate
for the middle term, with these logarithmic shifts, and
$g\gg H^{-1/2}$. In particular this part of the argument
applies also for $g\ge c/Q$ and $Q=O(\sqrt H)$ whenever
the averaged estimate holds there.

Sandwich the interval indicator between linear envelopes
of transition width $\delta=H^{-3/5}$. Each is an average
of interval indicators with endpoints moved by at most
$\delta$, allowing an empty inner interval. Their integrals
differ by $O(\delta)=o(g)$, so the middle term has the
same estimate on the envelopes. The rows below $R$ cost
exponentially little by the geometric gap moment in L13814
proof §5. Convolving either envelope against any partial
free sum gives a bounded function of the translation with
Lipschitz constant $O(1/\delta)$ by the unit interval bound.
By L13814 proof (8) the last sum in (5) therefore costs
$$
  O\left(\delta^{-1}\sum_{i>R}i^{-6}\right)
                           =O(H^{-13/20})=o(g).
$$
For $N=\infty$ first pass to the limit at each fixed $i$
by domination using the uniform bound on the free
convolutions. The displayed majorant permits summation.
Thus the odd starts without digit tests give half the
unrestricted main term in (4), with error $o(g)$.

## 2. Prescribing digits

First prescribe a word of length $a\ge1$ starting with
one and containing $\ell$ ones. This fixes an odd class
modulo $2^a$ by parity lifting. Restrict each odd row
to this class and the given trits, and multiply it by
$2^{a-1}3^e$. Use the same envelopes as in §1.

For $i=n+\ell\ge c_0 H$ with $c_0>0$ sufficiently small
and fixed, we have $n\ge c_0 H/2$ and $\ell+e=o(n)$.
By L13814 proof (7) with $d=a-1$, the normalized row
can be replaced by $K_n$ translated by
$$
                         a-1+G-\theta\ell
$$
and averaged over $G$. The errors on either envelope sum to
$O(\delta^{-1}H^{-6})=o(g)$. Smaller rows can be removed
on the original side and restored on the comparison side
at exponentially small cost. Indeed a position near $H$
requires a gap total at least $H/2$, including the extra
gap on the comparison side, since $a=O(\log H)$. As in
L13814 proof §5 the geometric moment bounds the cost per
row by $O(2^a3^e6^i(3/4)^{H/2})$.

The resulting unrestricted odd sum has cutoff $N-\ell$
and its test interval is shifted by $-a+1-G+\theta\ell$.
Discard $G>2\log H$ at cost $O(H^{-2})$ by the uniform
octave bound from L13814 (2), since a truncated positive
sum is bounded by the full one. The remaining shifts are
logarithmic. Section 1 now gives the odd main term with
error $o(g)$ on the normalized class. Removing the factor
$2^{a-1}3^e$ gives (4) for this word.

Finally write $v=2^r w$ with $w$ odd. Since $u$ is odd,
$v\in\mathcal V_u$ exactly when $w\in\mathcal V_u$.
The initial halvings preserve strictness, leave $k$
unchanged, shift the interval for $w$ by $-r$, permute
the trit classes and contribute weight $2^{-r}$.
If the word begins with $r<a$ zeros before its first one,
the remaining word has length $a-r$ and starts with one.
Its binary factor relative to the odd sum, including the
initial halvings, is $2^{-r}2^{1-a+r}=2^{1-a}$.

For a word of $a$ zeros, including $a=0$, sum over
$r\ge a$. The binary factor is again $2^{1-a}$. The
tail $r>a+2\log H$ costs $O(2^{-a}H^{-2})$ before
normalization by the unrestricted odd octave bound.
This is $o(2^{-a}3^{-e}g)$ since $e$ is fixed.
For the remaining shifts apply the odd estimate with just
the initial one and the permuted trits. Summing its errors
with the same weights proves (4).

## 3. Visits in a narrow interval

Suppose $g\to0$, $g\gg H^{-1/2}$ and (4) holds. Put $d=1-g$.
Take $\lambda=1/128$ and use the notation of
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof|L14099 §§1 to 4]].
At a cut $v\in\mathcal V_u$ multiply the weight $u/(b_u v)$ by
$$
           G_v(l-m,j-k)/p_l(j)
      \quad\text{or}\quad \sum_b G_v(l-m,b)
$$
according as the count is prescribed or free. For an interval
$I$ of length $O(g)$ at $|t|=O(\log H)$ and any prescribed
word of $a=O(\log H)$ forward bits, the resulting mass is
$$
           2^{-a}\bigl(2\ln(2)\bar\kappa |I|+o(g)\bigr).
$$

Both choices are bounded there. For the first, $k>j$
gives zero and otherwise $m\le H+\theta j+O(\log H)$ gives
$l-m\gg_\epsilon l$. Divide (4) by $g2^{-a}$. Along any
sequence take a subsequence where $|I|/g$, $H/(\gamma l)$
and, if prescribed, $(2j-l)/\sqrt l$ converge. The fixed
cutoffs and total mass give tightness in $Z$. On bounded
$Z$ ranges the first factor equals $\kappa_v$ times the
binomial ratio of L14099 §2 up to $O_{\epsilon,A}(l^{-1/2})$.
The ratio has the same limit of normal mean one, since the
shift $O(\log H)$ in $m$ is $o(\sqrt l)$. For the free
count use $l-m\gg_\epsilon l$ on these ranges and the
second estimate of L14099 (4).
In both cases approximate $\kappa_v$ by the row at a fixed
large duration as in L14099 §2. This uses only fixed trits
up to vanishing error. Letting that duration grow gives
the mean $\bar\kappa$. The divided mass is bounded throughout,
so the comparison is uniform, also when $|I|/g\to0$.

### Counting with a window

Write $R_i=\log(T^i x/X)$. Count each visit separately.
Take $J=\lceil D\log H\rceil$ with $D$ sufficiently large.
At a visit in $(d,1]$ test the preceding and following
$J$ departure bits. Allow a different subinterval of $(d,1]$
for each such word. In fractions of the whole row the visit
weight is the fair mean of the interval lengths divided by
$\gamma$, up to $o(g)$.

To prove this, the future is available since at least $H$
steps remain. A missing past requires $x\le2^{J+1}X$,
impossible at the prescribed counts by L14099 (5). With
free count this size forces $j-l/2\gg_\epsilon l$. In the
convolution of L14099 §1 the terms of duration above a small
fixed fraction of $l$ cost $O(1/l)$ by the absolute first
moment. The rest cost exponentially little by the binomial
tail. Thus the first $J$ dates cost $O(J/l)=o(g)$.

Count instead at the date $J$ steps before the visit.
Cut at the first tilted minimum through that date, with lag
$s$ from the cut to that date. As in L14099 §3 the prefix
is strict, the suffix fixes $m,k$, and the cut condition
is $2^{\lambda i}T^i v\ge v$ through $s$. These tests recover
the cut on concatenation. The lag tail from $s\ge S$ costs
$O(e^{-cS})$ per octave even at log heights $O(J)$.
Indeed L14099 (9) uses only $O(s+1)$ octaves and
$v/u>2^{\lambda s}$. With prescribed count,
$m-s\le H+\theta j+O(J+1)$ on contributing terms, so the
factor at the cut stays bounded up to a small fraction of
$l$. Beyond that the exponential absorbs even $O_A(\sqrt l)$.
With free count it is always bounded. Discard $s>J$ once
on the union of $O(J+1)$ octaves, at cost $o(g)$.

For $s\le J$ prescribe $s+2J$ bits from the cut. Translating
the interval back by $S_{s+J}$ on this word costs endpoint
errors at most $2^{-H+O(J)}$, since all sites are at least
$X2^{-O(J)}$. Enlarge and shrink the interval by this error.
The first $s$ bits have at least $(1-\lambda)s/\theta-O(1)$
ones by the tilt test and L14099 (5). Their fair mass is
$O(e^{-cs})$, so the comparison at the cut bounds the weight
at this lag by $O(g e^{-cs})$. For each fixed $s$ the tilt
tests agree eventually with $S_i+\lambda i\ge0$ through $s$,
since equality is impossible at positive times. These bits
are disjoint from the tested window. Summing the comparison
first at bounded lags and then letting the bound grow gives
the same constant $C$ as L14099 (10). The whole row has
weight $\kappa_u/b_u+o(1)=C\gamma+o(1)$ by L14099 (4)
and §4, giving $1/\gamma$ for either choice of count.

### Distant visits and the last trit

Pairs of visits to $(0,1]$ more than $J$ steps apart cost
$o(g)$ even with multiplicity. Cut through the later visit
with lag $s'$. The cut site exceeds $X2^{-s'}$. If the earlier
visit precedes the cut, strictness to the cut puts it at most
$128(s'+1)$ steps before the cut. Thus the separation is at
most $129s'+128$ in every case. This also bounds the number
of earlier partners. The exponential lag tail proves the
claim on taking $D$ large enough.

At a visit to $(d,1]$ require the preceding $J$ heights
above $d$ and the next $J$ nonpositive. A later failure
gives a distant partner at the last positive height. For
an earlier failure take the last preceding height at most
$d$. It must be positive since a step from $[1,X]$ cannot
pass above $2^d X$ for large $H$. This too gives a distant
partner. On paths exceeding $X$ the full tests count each
avoiding path once at its last positive height. Paths never
above $X$ cost $o(g)$ by the initial size bound and
contribute to neither trit.

The tests on the walk leave one interval per word. Move
each bound inwards or outwards by $2^{-H+O(J)}$ before
intersecting with $(d,1]$. The lengths change by at most
twice this amount, so the visit law covers the actual
tests with error $o(g)$. Read the past backwards.
At height $z$ the past test has limiting probability $F(z-d)$.
The next step must halve and the remaining test gives $F(1-z)$.
Boundary equalities have zero integral. Extending the fair
tests to infinity costs $O(g e^{-cJ})$ by the exponential
tail of $\Pr(S_i\ge0)$. Thus the avoidance fraction is
$$
           \frac1{2\gamma}\int_d^1 F(z-d)F(1-z)\,dz+o(g).
$$
For trit one or two replace $F(z-d)$ respectively by
$$
             \sum_k 2^{-k-1}F(z-d+k-\beta)
$$
over odd or even $k\ge1$, as in
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof|L14099 §5]].
Indeed $k$ halvings follow the most recent odd departure,
and a past of $J$ zeros costs $O(g2^{-J})+o(g)$.
Since $F(0)>0$ and the terms $k=1,2$ are positive, each
main term is bounded below by a positive multiple of $g$.

## 4. The logarithmic mark

Use the integer walk on complete blocks of
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031 §1]]
before testing the critical excess. From a positive integer
$u$ prime to three write $Y$ for its limiting strict offset
and $A_u=u-Y$. Put $e(t)=\exp(2\pi i t)$. We prove, uniformly
over positive odd $u$ prime to three,
$$
          \mathbb E\,e(\xi\log_2 A_u)=o(1)
               \qquad (|\xi|/u\to\infty).                    \tag{6}
$$

Write $\lambda=1/128$. At inverse date $i$ let $k_i$ count
ones so far, $w_i=3^{k_i}2^{-i}$ and $Y_i$ be the sum of
$w_j/3$ over the ones through date $i$. The site is
$(u-Y_i)/w_i>2^{\lambda i}u$ for $i>0$. Thus
$$
      w_i<2^{-\lambda i},\qquad
      0\le Y-Y_i\le C_0 2^{-\lambda i},\qquad
      C_0=1/[3(2^\lambda-1)]<62.
$$
Also $A_u\asymp u$ by the bounded correction product in
L14031. A specified list of complete blocks ending at $v$
at date $i$ has probability $(u/v)\kappa_v/\kappa_u$.
Here $\kappa_v\asymp1$ at units. Given the list, $A_u$
has the law of $w_i A_v$ with a fresh walk from $v$.
The conditional probability of a block of length $l$ is
$O((1+l)^{-8})$, summed over all blocks of that length.

### The offset at a ternary address

There is a weakly continuous family of laws $\mu_a$ on
$[0,C_0]$ for $a\in\mathbb Z_3^\times$ such that at integer
units $v\to\infty$ the law of $Y$ from $v$ differs from
$\mu_v$ by $o(1)$ on every continuous test. The error is
uniform on compact families of tests by a finite net.

Indeed the total strict row of duration $r$, with weights
$v/x$ on starts $x$, gives $\kappa_v+O((1+r)^{-1})$ by
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof|L14099 (4)]],
including even and periodic terminals. At fixed $r$ and
large $v$ this row equals a function of $v\bmod 3^r$ up
to $O_r(1/v)$. The congruences test integrality. On each
word the tilted log heights relative to $v$ tend to
$(1-\lambda)i-k_i\log_2 3$. The comparisons at distinct
dates stabilize since these limiting heights are distinct.
The weights tend to $w_r$ with the stated error.

The resulting locally constant functions are uniformly
Cauchy as $r$ grows. Compare any two at arbitrarily large
integer representatives of the same joint residue class
using the uniform row errors. Thus the limits of $\kappa_v$
in the ternary construction of L14031 §1 are unique and
continuous in the address. The same holds at the end of
any fixed admissible list with unit endpoint, by the formula
$(v-Y_i)/w_i$. Its first $r$ trits use at most $k_i+r$
initial trits. This determines the probabilities of all
fixed complete lists in the limit. For the offset, expose
$J$ blocks and discard any length above $H$ among them at
cost $O(JH^{-7})$. The remaining lists are finite in number
and their offset tails are at most $C_0 2^{-\lambda J}$.
Choosing $J$ large and then $H$ large proves the assertion.

Each $\mu_a$ is atomless. At every unit choose $4\le l\le9$
with $2^l a\equiv4\bmod9$. The word $0^{l-1}1$ is strict,
ends at a unit and forces offset at least $2^{-9}$. Request
its factorization into complete blocks. On the other hand
sixteen singleton zero blocks force offset at most
$C_0 2^{-16}<2^{-9}$. By the list probabilities both events
have probability bounded below absolutely after every
completed list, in the coordinates of its continuation.
The affine change back preserves disjointness. Thus the
conditional probability of any specified point is at most
$1-\delta$ for some absolute $\delta>0$. Conditioning on
successive complete blocks gives convergence to the
indicator of that point, so its probability is zero.

Write $\widehat\mu_a(s)=\int e(sy)\,d\mu_a(y)$. In particular
as integer units $u\to\infty$, uniformly for $|\xi|/u$
bounded by any fixed constant,
$$
 \mathbb E\,e(\xi\log_2(A_u/u))
      =\widehat\mu_u\big(-\xi/(u\ln 2)\big)+o(1).
$$
Indeed the phase is $-\xi Y/(u\ln 2)+O(|\xi|/u^2)$,
and the linear tests form a compact family.

### Stopping at a large endpoint

Take $\xi>0$ by conjugation. Fix $R>1$ and $M\ge1$, set
$V=\xi/R$ and suppose $V>u$. Stop at the first complete
block endpoint $v\ge V$. Endpoints increase by a factor
greater than $2^\lambda$ per block, so this stop is finite.
The chance of $v>2^M V$ is $O((1+M)^{-6})$. Indeed each
octave $[2^{-j-1}V,2^{-j}V)$ for $j\ge0$ contains at most
129 possible departure dates along a walk. From there a
jump beyond $2^M V$ needs length at least $M+j$, since
each inverse step increases size by at most a factor two.
Sum the conditional tails $O((1+M+j)^{-7})$.

The stop uses only the completed list. Each $v$ determines
at most one such list since the strict path from $v$ first
hits $u$ at its end and the block factorization is unique.
Condition on the list and take absolute values. Enlarging
to all strict starts $\mathcal V_u$ to $u$, the modulus
in (6) is at most
$$
 O((1+M)^{-6})+
 C\sum_{\substack{v\in\mathcal V_u,\ 3\nmid v\\
                   V\le v\le 2^M V}}
       \frac uv\left|\mathbb E\,e(\xi\log_2(A_v/v))\right|.
$$
Put $t=\log_2(v/V)$. The absolute expectation equals
$|\widehat\mu_v(-R2^{-t}/\ln 2)|+o(1)$ uniformly by the
bounded ratio estimate. The weight sum is $O(1+M)$ by
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof|L14099 §1 (6)]]
and its octave bound. Since $V/u\to\infty$, the same
comparison applies to the continuous test in $t$ and the
ternary address by approximation on log intervals and
fixed trit classes. It includes even starts by stripping
initial halvings. With $da$ the restriction of Haar
probability on $\mathbb Z_3$ to units, the upper limit
is therefore at most
$$
 O((1+M)^{-6})+
 C'\int_{\mathbb Z_3^\times}\int_0^M
         |\widehat\mu_a(-R2^{-t}/\ln 2)|\,dt\,da ,
$$
where $C'$ is absolute since the normalization in L14099
is bounded uniformly in $u$.

At fixed $a,M$ apply Cauchy to the inner integral. Expand
the squared modulus against two independent samples from
$\mu_a$. For distinct samples the integral in $t$ tends
to zero as $R\to\infty$ by integration by parts after
substituting $2^{-t}$. The diagonal has measure zero.
Dominated convergence first over the samples and then
over $a$ makes the double integral tend to zero. Finally
let $M$ tend to infinity. This proves (6).

## 5. Averaging the translates at a fixed terminal

Fix $u$. Let $Q\to\infty$ through convergent denominators
of $\theta$, with $Q\le C\sqrt H$ and $g\ge c/Q$ for fixed
$c,C>0$. Again take $g\to0$ and $R=\lfloor H^{1/4}\rfloor$
as in §1. In (5) we evaluate the middle term with all
translates by $K_R$ kept together. For an interval $I$
of length $O(g)$ at $H+O(H^{1/4})$ we show
$$
 (K_R*U_{N-R})(I)
    =\frac{\kappa_u}{h}|I|\Phi(Bh^{3/2}/\sqrt2)+o(g)
$$
when $N=H/h+B\sqrt H+O(H^{1/4})$ for fixed $B$. At
$N=\infty$ replace the normal probability by one.

### The finite odd row

Each odd strict start $v$ to $u$ with $R$ odd departures
and duration $t$ contributes weight $u/v$ to $K_R$. Put
$$
 \delta_R=\log_2((u-Y_t)/u),\qquad
 \log_2(v/u)=t-\theta R+\delta_R .
$$
Write $\mathbb E_R$ for expectation after normalizing $K_R$
to probability. For each fixed $D>0$, uniformly for integers
$|n|\le DQ$,
$$
 \mathbb E_R e(n\delta_R)
    =\mathbb E\, e(n\log_2(A_u/u))+o(1).                      \tag{7}
$$

Indeed the total odd-start mass at odd count $p\ge1$ is
$\kappa_w+O(1/p)$ uniformly in the terminal $w$, including
even terminals. By
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006 §1 (5)]]
it equals the sum of the signed corrections through count
$p$, and the omitted terms have duration above $p$.

In the integer walk of
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031 §1]]
stop at the first complete block boundary of duration at
least $b=\lceil(\log_2 H)^2\rceil$. It occurs by $R/2$
except with probability $O(bR^{-7})$. At most $b$ blocks
are tested and a later stop requires a block of length
at least $R/2-b$.

Take any such stopped list ending by $R/2$ at $w$ with
$i$ ones. Its walk probability is $(u/w)\kappa_w/\kappa_u$.
To count paths in $K_R$ beginning with this list of blocks,
append every strict continuation to an odd start with
$R-i$ ones. These preserve the cuts up to the join, and
the join being a cut forces precisely this strictness on
the continuation. The mass is $(u/w)(\kappa_w+O(1/R))$.
At a multiple of three both masses vanish since $R-i>0$.
On units $\kappa_w\asymp1$, so after normalization the
probabilities agree to relative error $O(1/R)$. The lists
already account for $1-o(1)$ of both laws.

For paths sharing the stopped list, $Y_t$ and $Y$ differ
by $O(2^{-b/128})$ by strict geometric summation. Both
corrected coordinates are $\gg u$ by the product bound.
Since $Q2^{-b/128}=o(1)$ this proves (7).

### Heights at a given count

Discard $t>20R$ at exponentially small cost by the geometric
gap moment and the unit interval bound in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814 (9)]].
Fix a remaining path. Its position before any free gaps
is below $I$. At total count $k>R$ the positions are
$t+m-\theta k+\delta_R$, with $m$ the total duration of
$k-R$ free gaps. For $|k-H/h|\le L\sqrt H$ with $L$
fixed, a hit on $I$ occurs precisely when
$\delta_R-\theta k\bmod1$ belongs to $I\bmod1$. Indeed the
corresponding integer $m$ is unique and satisfies
$$
             m-2(k-R)=-h(k-H/h)+O(H^{1/4}).
$$
It is admissible for large $H$. Put $y_k=(k-H/h)/\sqrt H$.
By Stirling the atom has weight
$$
  2^{-m}\binom{m-1}{k-R-1}
     =H^{-1/2} f(y_k)+o_L(H^{-1/2}),\qquad
  f(w)=\sqrt{h/(4\pi)}\exp(-h^3w^2/4).
$$

In any $\lfloor\sqrt H\rfloor$ consecutive rows there are
at most $O((1+\sqrt H/Q)(Qg+1))=O(\sqrt H g)$ hits,
uniformly in $\delta_R$. Compare each block of $Q$ rows
with the translated rational grid, extending the last block
if necessary. Thus the central approximation costs $o_L(g)$.
On successive blocks of $\lfloor\sqrt H\rfloor$ rows outside
this range at counts comparable to $H$, use the same hit
bound with the Gaussian upper estimate of L13814 (9).
The remaining tails are exponentially small. The total
tail divided by $g$ tends to zero in upper limit as
$L\to\infty$.

### The circle intervals

For fixed smooth nonnegative $\psi$ of compact support put
$$
 \nu_H=\frac1{\sqrt H}\sum_{k\in\mathbb Z}\psi(y_k)
               \mathcal L_R(\delta_R-\theta k\bmod1),
$$
where $\mathcal L_R$ denotes law under $\mathbb E_R$.
For $n\ne0$ the integral of $e(nx)$ against $\nu_H$ is
$\mathbb E_R e(n\delta_R)$ times
$$
 \frac1{\sqrt H}\sum_k\psi(y_k)e(-n\theta k)
          \ll_\psi(1+\sqrt H\|n\theta\|)^{-3}.
$$
Indeed the third differences of the scaled weights have
absolute sum $O_\psi(H^{-3/2})$. On $1\le n\le DQ$ the
majorant has bounded sum for fixed $D$. In each block of
$Q$ frequencies the points $n\theta\bmod1$ have spacing
at least $1/(2Q)$ by best approximation, and $Q\le C\sqrt H$.
Each fixed frequency contributes $o(1)$. Above a sufficiently
large fixed frequency the mark factor is arbitrarily small
for large $H$ by (7) and (6). Thus the sum of the absolute
nonconstant coefficients through $DQ$ tends to zero.

Take $D\ge1$, $a=\lceil DQ\rceil$ and the probability kernel
proportional to $(\sin(\pi a x)/\sin(\pi x))^4$. Its degree
is at most $2a$. By the coefficient estimate through $3DQ$
and Riemann sums for the constant term, the convolved
density tends uniformly to $\int\psi$.
The kernel has mass $\gg1$ within $1/a$ of zero and first
absolute circular moment $O(1/a)$ by the sine bounds.
Integrating the density on the $1/a$ enlargement of any
arc $J$ therefore gives $\nu_H(J)\ll_\psi |J|+1/a$, with
constant independent of $D$ for $H$ sufficiently large
depending on $D$. Translating $J$ by $x$ changes its mass
by $O_\psi(\|x\|+1/a)$ by applying this bound at the two
endpoints. Average over the kernel. On arcs of length
$O(g)$ the error from $|J|\int\psi$ is consequently
$o_D(g)+O_\psi(1/a)$. Divide by $g$, let $H$ tend to
infinity and then let $D$ grow.

Apply this estimate to smooth upper and lower approximations
of $f$ on $[-L,L]$ cut off at $B$, with arbitrarily close
integrals. The same bounds allow the $O(H^{-1/4})$ shift of
the cutoff in $y_k$. Restore the mass $\kappa_u+o(1)$ of
$K_R$ and let $L$ grow. Integrating $f$ up to $B$ gives
$\Phi(Bh^{3/2}/\sqrt2)/h$. Omitting the cutoff gives $1/h$.
This proves the stated convolution estimate. Averaging
intervals gives the same conclusion for the linear envelopes.
Since $H^{-3/5}=o(g)$ and $H^{3/5}R^{-5}=o(g)$, the other
terms in (5) and the digit and visit arguments of §§2 and 3
apply unchanged.

The proof also works for varying $u$ if for every fixed
$D,L>0$ the frequencies $1\le n\le DQ$ with
$\sqrt H\|n\theta\|\le L$ satisfy $n/u\to\infty$ uniformly.
Use (6) and (7) on these frequencies. On the rest the
majorant sums to $O_{D,\psi}((1+L)^{-2})$ by the same spacing.

## 6. A harmonic of the avoidance fraction

Fix $b>0$. In this section $T$ denotes the left endpoint
of a log height interval. Take $T\to\infty$, integers
$q\to\infty$ and $p$, and odd terminals $u$ prime to three
such that
$$
 \sqrt T(q\theta-p)\to L,\qquad qT^{-b}\to\zeta,\qquad
 q/u\to s,\qquad u\to a\ \text{in }\mathbb Z_3 .
$$
Here $L$ is real and $s,\zeta\ge0$ are finite. In particular
$u\to\infty$ in the real place.

Keep one strict row throughout $T\le H\le T+1$, with
$l=2\lceil T^{b+2}\rceil$ and either $j=l/2$ or free count.
Set $X=u2^H$, $g=H^{-b}$ and $g_0=T^{-b}$. Let $P_H$ be
the fraction avoiding $(X,2^{1-g}X]$, optionally requiring
one specified nonzero trit at the last site above $X$.
Always divide by the whole row. Put $D=F(0)^2/(2\gamma)$
for avoidance. For a trit replace the first $F(0)$ by the
corresponding sum in §3 at $z-d=0$. In each case $D>0$.

For every fixed integer $m\ge1$, with
$\operatorname{sinc}(x)=\sin(\pi x)/(\pi x)$ and value one
at zero, we have
$$
 \lim\frac1{g_0}\left|\int_T^{T+1} P_H e(-mqH)\,dH\right|
 =D\,|\operatorname{sinc}(m\zeta)|
      \exp(-4\pi^2m^2L^2/h^3)
      \left|\int e(msY/\ln 2)\,d\mu_a(Y)\right|.             \tag{8}
$$
The same limit holds on rounding $X$ up to an integer and
using the gap at the rounded log height.

### Visits and the remaining odd count

At a visit to $y$ put $r=\log(y/u)$ and let $n,k$ be the
remaining duration and odd count to $u$. Count visits with
multiplicity on a fixed compact interval of $z=r-T$.
In fractions of the whole row their measure tends to
$dz/\gamma$ times independent fair bits in any fixed
window about the visit and a standard normal in
$$
                 Z=(k-T/h)h^{3/2}/\sqrt{2T}.
$$
Indeed retain a bounded continuous test of $Z$ through
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof|L14099 (6) to (10)]].
The binomial ratio there tends to one on bounded normal
windows since $T/l\to0$. For free count use the duration
marginal of L14099 (4). The bounded prefix factors on these
height intervals allow the normal tails to be discarded.
At bounded lag the count at the cut differs from $k$ by
a bounded amount. The same holds when moving back a fixed
number of dates to read the past. The lag tail is still
bounded by L14099 (9) with the prefix estimate there.
The limit holds uniformly under bounded shifts of $T,l$
and of the prescribed central count. Every visit has
arbitrarily many steps on both sides for large $T$ since
$2^{n/128}u<y\le2^n u$ and $l/T\to\infty$.

The number of these visits has bounded second moment.
For a pair, cut through the later visit at its first
tilted minimum with lag $v$. The cut site is at least
$2^{-v}$ times the later site. If the earlier visit
precedes the cut, strictness to the cut puts it at most
$128v+O(1)$ steps before it. Thus the separation is at
most $129v+O(1)$ in all cases. The extra $O(1+v)$ choices
of partner are absorbed by the exponential lag bound,
including the $O(\sqrt l)$ prefix bound for lags above
a small fixed fraction of $l$. In particular the mass
of pairs separated by more than $J$ tends to zero in
upper limit as $J\to\infty$.

### The offset at a visit

Write $\delta_y=\log(3^k2^{-n}y/u)$. In the preceding
visit limit insertion of the factor $e(-mq\delta_y)$
multiplies the answer by $\int e(msY/\ln 2)\,d\mu_a(Y)$.

To see this, in the integer walk of §4 stop at the first
complete block boundary of duration at least $B$ whose
site is odd. For fixed $B$ the stop has uniformly tight
duration. Indeed from any unit $z$, even or odd, choose
$4\le f\le9$ with $2^f z\equiv4\bmod9$. The strict word
$0^{f-1}1$ ends at the odd unit $(2^fz-1)/3$. Its complete
list has probability bounded below absolutely. Thus from
the first boundary at or beyond $B$, each further group
of nine blocks has a uniformly positive chance of
reaching an odd boundary. At most $B$ blocks are needed
to reach the first boundary at or beyond integer $B$.
Use the uniform block length tail of §4.

Keep stopped lists of duration $t\le M$ with $i$ ones
and unit endpoint $w$. In the finite row the fraction
beginning in inverse order with any such list is
$$
       \frac uw\frac{G_w(l-t,j-i)}{G_u(l,j)}
       =\frac uw\frac{\kappa_w}{\kappa_u}(1+o(1)).
$$
For free count use duration marginals in the ratio.
The cuts are preserved exactly as in §5, so these events
are disjoint and the remaining row is strict to $w$.
The estimate follows from L14099 (4) at fixed $M$.
The right side gives the walk probabilities up to relative
$o(1)$. They exhaust the mass as $M$ grows after $T$.
By the second moment bound the omitted visit mass is at
most a constant times the square root of the omitted
row fraction.

All listed sites are at most $2^M u$. Thus every relevant
visit with its fixed window lies on the remaining row
to the odd terminal $w$ for large $T$.
The reference height becomes $T-\log(w/u)=T+O_M(1)$
and the remaining odd count becomes $k-i$. Hence each
conditional visit law has the same limit. For the offset
$Y_t=u-3^i2^{-t}w$, the tail estimate of §4 gives
$$
 e(-mq\delta_y)=e\left(\frac{mqY_t}{u\ln 2}\right)
         +O_m\left((q/u)2^{-B/128}+q/u^2\right).
$$
Indeed $\delta_y=\log(1-Y_n/u)$ on this finite inverse
path. Multiply the common limiting visit integral by
the average of the displayed phase over the stopped
lists, using their walk probabilities. Replacing $Y_t$
there by the full walk offset costs $O_m((q/u)2^{-B/128})$.
Let $T$ tend to infinity, then $M$, then $B$. The convergence
to $\mu_a$ in §4 and $q/u\to s$ give the claimed factor.

### Integrating the last crossing

The start exceeds $4u2^T$ by strictness for large $T$.
By
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof|L14099 §5]]
an avoiding path is counted once at its last site $y>X$.
This site requires
$$
                    0\le H-(r-1)<H^{-b}.
$$
All preceding sites must exceed $2^{1-g}X$, the next
step must halve and all subsequent sites must be at most
$X$. First test just $J$ steps on either side. On the
displayed interval these tests stabilize for each fixed
word. Indeed the past read backwards must have strictly
negative sums of the forward increments, and the same
holds forwards after the halving. Nonempty ideal sums
are nonzero by irrationality, and the actual errors tend
to zero. For a trit retain the last preceding odd departure.
A past of $J$ zeros costs $O(2^{-J})$ in upper limiting
visit mass. Thus the fair probabilities tend to $\gamma D$
as $J$ grows.

A later failure outside the test gives a distant visit
at the last site above $X$. For an earlier failure take
the last earlier site at or below $2^{1-g}X$. This site
must exceed $X$ since the next site exceeds $2^{1-g}X$
and $(3X+1)/2<2^{1-g}X$ for large $T$. Both partners
lie in a fixed compact interval of $r-T$. Each candidate covers
length at most $g_0$ in the integral. The pair bound
therefore makes these errors negligible even after
division by $g_0$ and then letting $J$ grow.

Throughout the integration interval $H^{-b}=g_0+O_b(g_0/T)$.
Replacing the candidate interval by $[r-1,r-1+g_0)$ costs
$O_b(g_0/T)$ per visit. The strips of width $O(g_0)$ about
$r=T+1,T+2$ have $o(1)$ visit mass by the continuous
height limit. For interior candidates the integral divided
by $g_0$ gives
$$
 e(-mq(r-1))\,e(-mqg_0/2)\operatorname{sinc}(mqg_0).
$$
Since $r=n-\theta k+\delta_y$, the first factor equals
$e(m(q\theta-p)k)e(-mq\delta_y)$. Remove the common phase
at $k=T/h$. The remaining count test tends on compact
$Z$ ranges to $e(mL\sqrt2 Z/h^{3/2})$. Tightness and the
normal characteristic function give the exponential in
(8). The offset factor, unit interval in $r$, intensity
$1/\gamma$ and limiting bit probability $\gamma D$ prove
the formula.

For integer $X$ retain $H$ as integration variable, take
$X=\lceil u2^H\rceil$ and use $g=(\log(X/u))^{-b}$.
Both log edges move by $O_b(2^{-T}/u)$. Before rounding
both have derivative at least one in $H$. Summing the
affected lengths over at most $l+1$ sites per path costs
$O_b((l+1)2^{-T}/u)=o(g_0)$.

Finally, for every $a,s$ some integer $m\ge1$ gives a
nonzero offset factor. The limit words of §4 obey the
prefix congruences at $a$ and $w_i<2^{-i/128}$ for
all $i>0$. Thus $\mu_a$ is supported on the section
$F(a)$ of
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031 §2 (3)]],
of Lebesgue measure zero. Its image under
$Y\mapsto sY/\ln 2\bmod1$ is still null. If all the
positive integer harmonics vanished, conjugation and
trigonometric approximation would make the image law
Haar probability. This is impossible. For such an $m$
the right side of (8) is positive whenever $m\zeta$ is
outside the positive integers.

## 7. The criteria

Whenever (1) holds uniformly through the octave in §6
at its prescribed gap, $P_H=(D+o(1))g_0$ throughout.
The left side of (8) must vanish by integration at a
nonzero integer frequency. This also holds for the rounded
boxes, since their log heights differ by $o(1)$.

### All terminals

Assume (2). For fixed $A'>1$ take the last convergent
denominator $q\le A'H^b$ and its successor $q'$. We have
$$
          q'<1/\|q\theta\|=o(q^{1/(2b)})=o_{A'}(\sqrt H).
$$
Taking $A'$ tending sufficiently slowly to infinity gives
$Q=q'$ as in §1 simultaneously for all $g\ge H^{-b}$.
Sections 1 to 3 prove (1).

If (2) fails take $q\to\infty$ with
$q^{1/(2b)}\|q\theta\|$ bounded and use §6 with
$T=(2q/3)^{1/b}$. Choose any odd units $u\asymp q^2$.
Taking nearest integers $p$ and passing to a subsequence
gives the limits there with $\zeta=3/2$ and $s=0$.
At $m=1$ the right side of (8) is positive. This contradicts
uniform comparison even at the single gap.

### Prescribed terminals

The assertion at fixed $u$ follows from §5. Now let $u=u_Q$
and $a_0Q^2\le H\le a_1Q^2$. For fixed $C\ge1$ write $Q'$
for the first convergent denominator above $Cu$. By best
approximation,
$$
        1/(2Q')<\min_{1\le q\le Cu}\|q\theta\|<1/Q'.
$$
If (3) holds, no $q$ with $\sqrt H\|q\theta\|$ bounded
can have $q/u$ bounded along a subsequence. Thus §5 proves
(1) at $g=H^{-1/2}$.

If (3) fails take a subsequence with $Q'\gg Q$. Let $q$
be the predecessor of $Q'$ if $Q'\le Q$ and put $q=Q$
otherwise. Then $q\le Cu$, $q\le Q$ and $Q\|q\theta\|$
is bounded. Along a further subsequence
$$
       q/Q\to r,\qquad Q(q\theta-p)\to L_0,\qquad
       q/u\to s,\qquad u\to a\text{ in }\mathbb Z_3
$$
for nearest integers $p$. Here $q\to\infty$ by irrationality.
Take an integer $m$ giving a nonzero offset factor in (8).
Choose $\tau\in(a_0,a_1)$ such that $mr/\sqrt\tau$ is
not a positive integer, possible also when $r=0$.
Use $T=\tau Q^2$, so $[T,T+1]$ lies inside the prescribed
band for large $Q$. Section 6 at $b=1/2$ gives
$L=\sqrt\tau L_0$ and $\zeta=r/\sqrt\tau$. Its right
side is positive, a contradiction as before.
