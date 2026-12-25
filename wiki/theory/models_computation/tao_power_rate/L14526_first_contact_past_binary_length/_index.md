---
name: theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length
desc: |
  Past the binary length, a comparison with fair bits and a
  ternary integer has relative error tending to zero for two
  samples avoiding smaller visitors. Keeping the full parity
  word fails at a fixed linear excess. With two deadlines
  the logarithmic count and concentration hold through
  (142/95) log_2 X. Visiting time is unrestricted. Testing
  the minima of exiting components recovers powers of the
  densities of escaping components.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L14526
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use positive shortcut T(2u)=u, T(2u+1)=3u+2, binary logs,
  theta=log 3, a=1/theta, eta=1+a log a+(1-a)log(1-a),
  w_n=2^(-eta n)n^(-3/2). Under P_X draw a uniform positive
  integer x<=X. A site is shared if reached by any positive
  integer below x at any date. Let H be the first shared date,
  B the index of the first shared odd site among odd sites
  indexed from zero, D the first date below x, using infinity
  for absence. Put S={x>1,H>n}. Let E be its subset where
  the first shared odd site exists and is the first odd site
  below x. Under Q use L14450 (1) with independent fair bits
  and one independent Haar ternary integer z, no prescriptions.
  Use S={H>n} and the same extra condition for E, reading odd
  from the departure bit and below from theta J_i<i with J_i
  the number of ones before i.
  Observe all first n departure bits except that consecutive
  disjoint pairs from floor(n/3) up to but excluding floor(n/2)
  give only their sums. Keep any unpaired bit, the next l bits
  and x mod 3^e (z under Q). Call this O. For some epsilon>0,
  as n tends to infinity uniformly for L=log X>=(1-epsilon)n
  and integers l,e>=0 with l+theta e<=epsilon n, for A=S,E,
  sum_o |P_X(A,O=o)-Q(A,O=o)|=o(w_n) and Q(A) is comparable
  to w_n. Under P_X given A the interpolated log(T^i x/x)
  divided by sqrt((theta-1)n) at i/n, 0<=i<=n, converges
  weakly in C[0,1] to standard Brownian excursion.
  Instead erase only the order of k predetermined disjoint
  pairs in the first n bits, retaining the l bits and e trits.
  For fixed delta>0, n<=(142/95)L, l,e>=0 and
  n+l+theta e-L-2a(1-a)k>=delta n, the conditional observation
  laws given A have total variation distance tending to one
  as n tends to infinity whenever the integer sample is nonempty.
  For nonnegative integers u,v put N=max(u,theta v). Uniformly
  for L<=N<=(142/95)L as X tends to infinity, the log count
  of 1<x<=X with H>u and B>v is L-eta N+o(L). For each fixed
  delta>0 all but a fraction O_delta(X^(-c_delta)) of those
  starts, c_delta>0, have H,theta B,D finite and within delta L
  of N.
  Separately, without the Subspace Theorem, take integer X>=3
  and n=floor(L). Among weak components G of the graph induced
  on [1,X] whose paths exit above X, select all with H(min G)>n
  and optionally any others with D(min G)>n. Put
  u_G=(sum_(x in G) 1/x)/ln X. For fixed 1-eta<p<1 with
  p/(2-p)>=1-eta, the vector with u_G^p at min G for selected G
  and zero elsewhere converges in absolute sum as X tends to
  infinity to the vector with d_F^p at min F for full escaping
  components F of natural density d_F and zero elsewhere.
  In particular the sum of u_G^2 over selected G tends to the
  sum of d_F^2 over escaping F. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14061, L14064, L14142, L14186, L14187, L14450, L14501, L14504]
created: 2026-12-24T03:50:02Z
updated: 2026-12-24T03:50:15Z
---

# theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_proof|_proof]]: Count a prescribed suffix by exchanging pairs in its prefix.
For short prefixes interchange the two paths and count the
visitors in a ternary progression. For longer deadlines,
increase the ternary width in the estimate for inserted zeros
and pass to least ancestors.

***

**Avoiding all smaller visitors has a relative estimate past the
binary length and a logarithmic estimate over a longer range.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Write
$\log=\log_2$ and put
$$
 \theta=\log 3,\quad a=1/\theta,\quad
 h=-a\log a-(1-a)\log(1-a),\quad \eta=1-h,\quad
 w_n=2^{-\eta n}n^{-3/2}.
$$
Under $P_X$ sample an integer uniformly in $[1,X]$, $X\ge1$ real.
Put $L=\log X$. At date $i$ the departure bit is the parity of
$T^i x$, and $J_i$ counts the ones strictly before $i$.

A site $T^i x$ is shared if $T^i x=T^t y$ for some integers
$1\le y<x$, $t\ge0$. Let $H$ be the first shared date and $B$
the index of the first shared odd site in the list of odd sites,
starting with index zero. Let $D$ be the first date with $T^D x<x$.
Use infinity for missing dates and indices. For integers $n\ge1$
put
$$
 S=\{x>1:H>n\},\qquad
 E=\{x\in S:\text{the first shared odd site is the first odd drop}\}.
$$
Here the first odd drop is the first odd site below $x$.
Both sites must exist.

**Comparison law.** Under $Q$ use an infinite stream of independent
fair bits and one independent Haar integer $z\in\mathbb Z_3$.
Use the same $z$ at every date. The bit at $i$ records oddness.
Read a drop below the start as $Z_i=\theta J_i-i<0$.
Compose the indicated branches on the first $i$ bits to obtain
$g_i u+C_i$. For an incoming word of length $t$ with $j$ ones
write the corresponding map as $Gu+C$. Declare $i$ shared when
some such word, possibly empty, satisfies
$$
 2^t(g_i z+C_i-C)\equiv0\pmod{3^j},\qquad
 G>g_i\quad\text{or}\quad (G=g_i\ \text{and}\ C>C_i).
$$
Sharing persists under either law. In the comparison, append
the same bit to both words. The congruence numerator is
multiplied by three for an odd bit and unchanged for an even
bit, preserving the test with its new modulus. Both affine
comparisons are preserved. Use $S=\{H>n\}$ and the same extra
condition for $E$ under this law.

**Relative estimate.** In $[\lfloor n/3\rfloor,\lfloor n/2\rfloor)$
pair consecutive bits disjointly from the left. Record each pair
sum and every unpaired bit among the first $n$ bits. Include also
the next $l$ bits and $x\bmod3^e$ (use $z$ under $Q$). Denote the
result by $O$. There exists an absolute $\epsilon>0$ such that
as $n\to\infty$, uniformly for
$$
 L\ge(1-\epsilon)n,\qquad l+\theta e\le\epsilon n,\qquad
 l,e\in\mathbb Z_{\ge0},
$$
both $A=S$ and $A=E$ satisfy
$$
 \sum_o |P_X(A,O=o)-Q(A,O=o)|=o(w_n),\qquad Q(A)\asymp w_n.       \tag{1}
$$
Under $P_X$ given either event, the linear interpolation of
$$
                \frac{\log(T^i x/x)}{\sqrt{(\theta-1)n}}
                \quad\text{at } i/n,\quad 0\le i\le n,
$$
converges weakly in $C[0,1]$ to standard Brownian excursion.

**Loss of information.** Now choose any $k$ predetermined disjoint
pairs among the first $n$ positions. Keep their sums, all other
bits of the first $n$, and the $l$ extra bits and $e$ trits, for
any nonnegative integers $l,e$. With this observation, if
$$
 n\le(142/95)L,\qquad n+l+\theta e-L-2a(1-a)k\ge\delta n           \tag{2}
$$
for fixed $\delta>0$, the total variation distance of the two
conditional laws of the observation given $A$ tends to one as
$n\to\infty$ on nonempty integer samples. This holds separately
for $S$ and $E$.

**Two deadlines.** For nonnegative integers $u,v$ set
$$
 N=\max(u,\theta v),\qquad
 \mathcal C=\{1<x\le X:H(x)>u,\ B(x)>v\}.
$$
As $X\to\infty$, uniformly for $L\le N\le(142/95)L$,
$$
                      \log\#\mathcal C=L-\eta N+o(L).             \tag{3}
$$
For each fixed $\delta>0$ there exists $c_\delta>0$ such that
outside a fraction $O_\delta(X^{-c_\delta})$ of $\mathcal C$,
all three quantities are finite and
$$
            \max(|H-N|,|\theta B-N|,|D-N|)\le\delta L .           \tag{4}
$$

**Corollary for exiting components.** This part needs no Subspace
Theorem. For integer $X\ge3$ put $n=\lfloor L\rfloor$. Keep the
edges $x\to Tx$ with both ends in $[1,X]$. Among weak components
$G$ whose paths exit above $X$, select all those with $H(\min G)>n$
and any subset of the remaining ones with $D(\min G)>n$. Let
$F$ run over the weak components of the full graph whose paths
tend to infinity. Write $d_F$ for their natural densities.
For fixed $1-\eta<p<1$ with $p/(2-p)\ge1-\eta$, set
$$
 u_G=\frac1{\ln X}\sum_{x\in G}\frac1x,\qquad
 V_X=\sum_{G\ {\rm selected}}u_G^p\,\delta_{\min G},\qquad
 V=\sum_F d_F^p\,\delta_{\min F},
$$
where $\delta_j$ is the unit mass at $j$. Then
$$
          \|V_X-V\|_1\longrightarrow0,\qquad
          \sum_{G\ {\rm selected}}u_G^2\longrightarrow\sum_F d_F^2 .
$$
In particular selecting all exiting components with $D(\min G)>n$
uses only the finite graph and $n$ steps from each minimum, continuing
past the cut if necessary.

## What it says

The estimate (1) retains the factor $n^{-3/2}$ in the probability.
For either event it gives $P_X(A)/P_{2^n n^{512}}(A)\to1$ and
convergence of the two conditional observation laws to one another
in total variation. For $S$ the next $l$ bits can therefore be
replaced by independent fair bits at a cost tending to zero in
total variation. Under $Q$, $H>n$ uses only the first $n$ bits
and the ternary integer. In contrast, keeping every bit in the
first $n$ gives (2) whenever $n-L$ exceeds a fixed positive
fraction of $n$ in the indicated range.

The two deadlines in (3) refer to the same path. The visiting
path may take arbitrarily long. Equation (4) includes the first
strict descent of the reference path.

## What it does not give

The error in (1) is summed over observations. It gives no relative
guarantee in every individual class. The proof gives no sharp
threshold for how much order to erase, no prefactor throughout
the range of (3) and no bound on the visitor's time in (4).
The starts vary. These estimates allow a fixed escaping orbit
or an additional cycle.

## What was on file and what is new

L14061 and L14064 treat $X=2^n n^{512}$. L14450 controls the
entire first contact record in prescribed classes with absolute
error. On the octave of exponent $n$ its unconditioned error
bound is of order $n w_n$. Here (1) compares the two rare events
after erasing the order within selected pairs.

L14186 (1) gives the logarithmic count on the shortcut clock
through $(87/59)L$. Its construction (2) reaches farther with
a different lower bound. L14501 (a) counts absence of descent
through $(142/95)L$. Here (3) excludes all smaller visitors
through both thresholds, and (4) controls fluctuations on
the two clocks. L14180 gives an exact odd count at first
descent. Only the elementary upper inequality is needed here.

L14187 (2) imposes a lower cutoff on component mass to recover
the powers of all full component densities except the basin
of one. The corollary tests only the minimum of each exiting
component and recovers the powers for escapes alone.

**The search behind "new".** The comparison on 2026-12-24 covered
the ledger, theory and research pages and library cards for
“first contact”, “first shared odd”, “smaller visitor”,
“unrestricted visitor”, “two clocks at first”, “142/95”,
“47/142”, “87/59”, “2^n n^512”, “L14187”, “exit component”
and “component densities”. No literature search was made.

## Standing

Proved at tier 0 on the stated inputs. The estimates (1) to (4) come from
working notes on unrestricted first contact. A separate GPT-family
reader checked the argument against the earlier proofs. Independence
from the writers of the notes and the author of this card is
unverified. The card author derived the progression estimates,
the visitor bounds, the support obstruction and the two-clock
estimates in the [proof](_proof.md). The author also derived
the corollary from the proposed selection by component minima.
The inputs below are taken at tier 0 without repeating their
proofs or computations.

**Dependency roles.**
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_index|L14061]]
gives the two sample sizes at $2^n n^{512}$ and the ballot bound
in its proof (2a).
[[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_index|L14064]]
supplies the excursion law at that cutoff, including its bridge
input. Its localization of visitors is adapted below.
[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_index|L14450 (1) and (2)]]
identify the comparison law at a fixed deadline.
[[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504 (1)]]
controls continuations after adjacent pair sums, and
[[theory/models_computation/tao_power_rate/L14142_relative_counts_past_the_free_parities/_index|L14142, proof]]
gives the change of bias and the separation of the size tests.
[[theory/g2_divergence/L14186_delayed_first_contact/_index|L14186, proof (3) to (15)]]
supplies the insertion, matching lower estimate and block
argument, including its inputs from the chapter on stopping
times and continuation rates.
[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index|L14501 (a) and (d)]]
give the upper survival count and the ternary convolution estimate
with its depth-sixteen integer bound. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at $\infty,2,3$ enters the continuation and size estimates
and the fixed-dimensional block separations. The library checks
the statement on page 741 and imports the proof. The resulting
thresholds are ineffective.
[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_index|L14187, proof (8) and (9)]]
gives convergence at each fixed minimum and the tail bound
for the corollary, using the natural densities from L13778.

## How to verify

Check the prescribed suffix before the change of measure in
Section 1 of the [proof](_proof.md). In Section 3 count visitors
in the ternary progression when the reference prefix is short.
In Section 4 apply the two mismatch tests separately. In
Section 6 check the ternary width and the cost of replacing
a fraction of the positive pieces. In Section 7 check both
thresholds after restarting and after taking least ancestors.
In Section 8 retain the ballot factor at equality in the
condition on $p$.

## Roadmap

Extending the relative estimate farther requires control of rare
suffixes in the middle-duration count, or a different count that
avoids that loss.
