---
name: theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources
desc: |
  At a fixed shortcut time the reciprocal endpoint weights split
  into a periodic numerator cut off by height and a sum of paths
  from signed masses with all logarithmic moments. Through input
  exp(cn) the normalized endpoint law approaches the mixture of
  the first n sites on one path per component in total variation.
  One signed difference bounds exit and cycle masses at
  every exit cutoff B>=2^n. Decay of its positive maximum is open.
tags: []
sources: []
id: L13901
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2. Let A push
  masses along T, h(y)=1/y, mu_n=A^n h and c=ln(4/3)/2.
  Components C under intersection of forward orbits have
  positive natural densities p_C summing to one. For any fixed
  z_C in each C the sum over y of absolute differences between
  (cn)^(-1) sum_(x<=exp(cn), T^n x=y) 1/x and
  sum_C (p_C/n) sum_(0<=j<n) [T^j z_C=y] tends to zero.
  For integers i,j,n>=0 define K_0=1 and
  K_(j+1)(y)=K_j(2y)/2+(3/2)[y=2 mod 3]K_j((2y-1)/3),
  omitting the second term unless integral. K_j has period
  3^j, mean one and values in [2^(-j),2^j]. The mean of
  abs(K_(j+1)-K_j) over 3^(j+1) consecutive sites is
  O_D((1+j)^(-D)) for every D>0. Set B_0=h and, for j>=1,
  B_j(y)=[y>3^(j-1)](K_j(y)-K_(j-1)(y))/y. Uniformly in X>=1
  the sum of abs(B_i) on [X,2X) is O_D((1+i)^(-D)).
  Put U_n=sum_(i=0)^n B_i, sigma_i=A B_i-B_(i+1)-[i=0]h,
  w_ix=abs(sigma_i(x)). Then mu_n=U_n+G_n, where
  G_n=sum_(0<=i<n) sum_(0<=j<n-i) A^j sigma_i.
  U_n(y)=K_min(n,ceil(log_3 y))(y)/y lies between
  y^(-1-a)/2 and 2 y^(-1+a), a=log_3 2. For each integer
  m>=0 both sum_(i,x) w_ix (1+i+ln x)^m and
  sum_(i,x with w_ix>0) w_ix (1+abs(ln w_ix))^m are finite.
  For every C, sum_(i>=0) sum_(x in C) sigma_i(x)=c p_C.
  For n>=1 put D_n(y)=[y<=2^n](mu_n(y)-mu_(n-1)(y)).
  For n>=3 this equals [y<=2^n] sum_(0<=i<n)
  (A^(n-1-i) sigma_i)(y). Let P_n,J_n be the sum and maximum
  over y>2 of max(D_n(y),0). For integer B>=3 stop at the
  first visit to {1,2}, first exit above B or first repeat,
  giving F_B(x)=*, the exit landing or the cycle minimum,
  respectively. Include time zero. Let M(B),W(B) be the
  maximum and sum over labels z other than * of
  sum_(3<=x<=B,F_B(x)=z) 1/x, with empty maxima zero.
  Let pi be the limiting law for uniform starts through X,
  X tending to infinity, of the site at the first global
  minimum of 2^(i/128) T^i x over i>=0. Let tau(x) be the
  first date at one, infinite on a miss, and put
  R_t=c pi{v:tau(v)>t}. With theta=log_2 3 fix
  0<lambda<1/(4 ln(2/(2-theta))) and E(t)=exp(-lambda (ln t)^2).
  For fixed H_2(1/theta)<p<1 with binary entropy H_2, or
  p=0.906311 using L14098 with the finite-place rational
  Subspace Theorem and three integer vector bounds, uniformly
  for large n and integers s>=n, B>=2^n, 2<=u<=n,
  norm_1(D_s-A^(s-n)D_n)+norm_1((F_B)_*(D_n-c pi))=O(E(n)),
  using pushforward and the sum of absolute masses,
  M(B)/ln B=O(P_n+E(n)), W(B)/ln B<=P_n/c+O(E(n)+1/ln B),
  P_n=O(J_n^(1-p)+E(n)), R_(n+u)<=P_n+O(E(u)) and
  P_n=O(R_(n-u)+E(u)). If any positive x<=X, X>=1, has
  tau(x)>n+u+129 log_2(2X), then 1/X=O(P_n+E(u)),
  hence 1/X=O(J_n^(1-p)+E(u)), uniformly in X.
  All positive starts reach one iff liminf_n J_n=0,
  in which case J_n tends to zero.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13790, L13814, L14003, L14005, L14006, L14098]
created: 2026-12-15T20:30:02Z
updated: 2026-12-22T21:35:42Z
---

# theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_proof|_proof]]: Compare a shortcut step with a fair choice of height on a
full binary and ternary period. Cut the resulting differences
at their ternary scale. The component masses follow from
the change of a site cutoff. A finite set of restart paths
then suffices to remove the upper input tail.

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/evidence/_index|evidence/]]: Compare reciprocal arrivals by direct enumeration, the
signed source sum and cuts at two tilted minima. Check the
contribution at the ordinary cycle separately.

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/signed_row|signed_row]]: At the first tilted minimum, keep the suffix fixed while
subtracting consecutive dates. Summable errors in the
prefix give one estimate for every larger box. Comparing
the mass at the ordinary cycle with delayed arrivals gives
a deadline in terms of the positive part of the difference.

***

**Weight each start by its reciprocal. At time $n$, the
starts through $e^{cn}$ give a mixture of the first $n$
sites of ordinary orbits, with an error tending to zero
after normalization. One difference of full endpoint
weights controls the mass at every exit cutoff $B\ge 2^n$.**

## Statement

On the positive integers take $T(2x)=x$, $T(2x+1)=3x+2$.
Write $Af(y)=\sum_{Tx=y}f(x)$, $h(y)=1/y$,
$\mu_n=A^n h$ and $c=\tfrac12\ln(4/3)$. Use brackets for
indicators, $\Delta_y$ for unit mass at $y$ and $\|\cdot\|_1$
for the sum of absolute masses. Two sites belong to the
same component if their forward orbits intersect, allowing
unequal times.

Every component $C$ has positive natural density $p_C$,
and $\sum_C p_C=1$. Fix a representative $z_C\in C$ for
each component. As the positive integer $n$ tends to infinity,
$$
 \left\|\frac1{cn}\sum_{x\le e^{cn}}\frac{\Delta_{T^n x}}x
       -\sum_C\frac{p_C}n\sum_{j=0}^{n-1}\Delta_{T^j z_C}
 \right\|_1\longrightarrow0.                                  \tag{1}
$$

The following decomposition holds for the full weights
$\mu_n$, with indices $i,j,n$ nonnegative integers.
Define
$$
 K_0=1,\qquad K_{j+1}(y)=\tfrac12 K_j(2y)
       +\tfrac32[y\equiv2\bmod3]K_j((2y-1)/3),                \tag{2}
$$
omitting the last term unless the argument is integral.
Put $B_0=h$ and define
$$
 \begin{aligned}
 B_j(y)&=[y>3^{j-1}]\frac{K_j(y)-K_{j-1}(y)}{y}
                                                  &&(j\ge1),\\
 U_n&=\sum_{i=0}^n B_i,\qquad
 \sigma_i=A B_i-B_{i+1}-[i=0]h,\qquad
 w_{ix}=|\sigma_i(x)|.
 \end{aligned}
$$
The signed masses have the component totals
$$
                \sum_{i\ge0}\sum_{x\in C}\sigma_i(x)=cp_C .
                                                                  \tag{3}
$$

Each $K_j$ has period $3^j$, mean one and bounds
$2^{-j}\le K_j\le2^j$. Write $\operatorname{av}$ for the
arithmetic mean on any common period of the functions
in the average, here $3^{j+1}$ consecutive positive
integers for the first estimate. For every $D>0$,
$$
 \operatorname{av}|K_{j+1}-K_j|\ll_D(1+j)^{-D},\qquad
 \sup_{X\ge1}\sum_{X\le y<2X}|B_i(y)|\ll_D(1+i)^{-D}.         \tag{4}
$$
With $a=\log_3 2$ one has
$$
 \begin{aligned}
 \mu_n&=U_n+G_n,\qquad
 G_n=\sum_{0\le i<n}\ \sum_{0\le j<n-i} A^j\sigma_i,\\
 \tfrac12 y^{-1-a}
 &\le U_n(y)=\frac{K_{\min(n,\lceil\log_3 y\rceil)}(y)}y
       \le 2y^{-1+a}.
 \end{aligned}                                                  \tag{5}
$$
For every integer $m\ge0$,
$$
 \sum_{i\ge0,\,x\ge1} w_{ix}(1+i+\ln x)^m<\infty,\qquad
 \sum_{\substack{i\ge0,\,x\ge1\\w_{ix}>0}}
       w_{ix}(1+|\ln w_{ix}|)^m<\infty.                      \tag{6}
$$

### A signed difference at one date

Use the full weights $\mu_j(y)=\sum_{T^j x=y}1/x$, including
repeat visits and starts divisible by three. Each sum is finite
since $x\le 2^j y$. Apply a common **output** cutoff at both
dates. For integers $n\ge1$ put
$$
 \begin{aligned}
 D_n(y)&=[y\le2^n]\big(\mu_n(y)-\mu_{n-1}(y)\big),\\
 P_n&=\sum_{y>2}(D_n(y))_+,\qquad J_n=\max_{y>2}(D_n(y))_+,
 \end{aligned}
$$
where $a_+=\max(a,0)$. For $n\ge3$ this is exactly the row
of signed masses at the last positions in (5),
$$
 D_n(y)=[y\le2^n]\sum_{0\le i<n}(A^{n-1-i}\sigma_i)(y).
$$

For integer $B\ge3$ stop at the first visit to $\{1,2\}$, the
first site above $B$, or the first repeated site. Let $F_B$ give
the label $*$, the actual landing above $B$, or the least site on
the resulting cycle, respectively. A start above $B$ is its own
landing. Write
$$
 w_B(z)=\sum_{\substack{3\le x\le B\\F_B(x)=z}}\frac1x,\qquad
 M(B)=\max_{z\ne *}w_B(z),\qquad W(B)=\sum_{z\ne *}w_B(z),
$$
taking an empty maximum to be zero. Write $f_*$ for summing masses
over the fibers of $f$, and $\|\cdot\|_1$ for the sum of absolute
masses. Let $\pi$ be the limiting law on uniform positive starts
through $X$, as $X\to\infty$, of the site at the **first** global
minimum of $2^{i/128}T^i x$ over $i\ge0$.

Set $\theta=\log_2 3$. Fix
$$
 0<\lambda<\lambda_*=\frac1{4\ln(2/(2-\theta))},\qquad
 E(t)=\exp\big(-\lambda(\ln t)^2\big)\quad(t\ge2).
$$
For all sufficiently large $n$, uniformly in integers $B\ge2^n$
and $s\ge n$,
$$
 \begin{aligned}
 \|D_s-(T^{s-n})_*D_n\|_1
       +\|(F_B)_*D_n-c(F_B)_*\pi\|_1 &\ll E(n),\\
 M(B)/\ln B &\ll P_n+E(n),\\
 W(B)/\ln B &\le P_n/c+O(E(n)+1/\ln B),\\
 P_n &\ll J_n^{\,1-p}+E(n).
 \end{aligned}                                                    \tag{A}
$$
The last line holds for every fixed $H_2(1/\theta)<p<1$, where
$H_2$ is binary entropy in bits. The common image estimate of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
gives the stronger choice $p=0.906311$, so $1-p=0.093689$.
Only this numerical choice needs that estimate, including its
finite-place rational Subspace Theorem input and three integer
vector bounds.

**Deadline corollary.** Let $\tau(x)$ be the first date at one,
with infinity on a miss, and $R_t=c\pi\{v:\tau(v)>t\}$. For
integers $2\le u\le n$, uniformly as above,
$$
 R_{n+u}\le P_n+O(E(u)),\qquad
 P_n\ll R_{n-u}+E(u).                                             \tag{B}
$$
In particular, for any real $X\ge1$, if some positive $x\le X$ has
$\tau(x)>n+u+129\log_2(2X)$, then
$$
                 1/X\ll P_n+E(u)\ll J_n^{\,1-p}+E(u).            \tag{C}
$$
The constants may depend on $\lambda$ and, where used, $p$.
Consequently every positive start reaches one if and only if
$\liminf_n J_n=0$, in which case $J_n\to0$.

## What it says

The test of the endpoint in (1) can be any function of
modulus at most one and can change with $n$. The same
formula counts all returns on a cycle and all the
distinct sites on a path that never repeats. In (5)
each atom of $\sigma_i$ contributes its successive
positions for $n-i$ steps, beginning at the atom itself.
The summability in (6) allows absolute truncation of
these sources even with fixed powers of the logarithms.

The qualitative test using $J_n$ already follows from (3),
(5) and (6). In a component $C$ missing one, retain finitely many
atoms with omitted absolute mass below $cp_C/4$. Their last
positions eventually lie in $[3,2^n]$ since
$T^j x+1\le(3/2)^j(x+1)$. Even after cancellations these sites
carry at least $cp_C/2$ in total, and their number is bounded.
Conversely, if every start hits one, any finite list of atoms
eventually contributes only at $1,2$, and the absolute tail
can be made arbitrarily small.

The [quantitative estimates](signed_row.md) allow the cutoff
$B$ to vary with the date. The labels can separate starts
whose paths eventually meet. A single positive maximum
controls total positive change, and (C) gives a common
deadline for starts through $X$ if $J_n^{1-p}+E(u)$ is
sufficiently small compared with $1/X$.

## What it does not give

The mixture in (1) can depend on $n$. The formula gives
neither a bound on the time to meet the representative
of a component nor a determination of the density of
the component of one.
The constants in (A)–(C) are existential. The estimates
exclude $\lambda=\lambda_*$ and supply no cancellation
forcing $J_n$ to become small.

## Comparison

The
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|odd-return calculation in L13783, Sections 1–3]]
uses a periodic difference and signed masses, keeping
the sum of the gaps as a second coordinate. Here every
shortcut step counts as one unit of time. The
[proof](_proof.md) derives the corresponding difference,
its logarithmic moment bounds and the full endpoint
comparison in this convention.

[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]]
takes absolute norms at odd returns. Here (A) uses positive
differences at shortcut dates.
[[theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_index|L14029]]
prescribes both date and odd count after requiring a low visit
and labels an exit by its last interior site. The box in (A)
uses every start from $3$ through $B$ and records the landing.

## Standing

Proved, tier 0, recorded by Plasma AI. A working argument
by one writer (GPT-6) gave the reciprocal endpoint law.
A separate reader (GPT-6) checked that argument and
derived the signed source at shortcut times. A further
writer (GPT-6) derived the logarithmic moment estimates.
A second reader (GPT-6) checked the source and its
moments. Each reader was distinct from the writer of
the argument being checked and from the author of this
card. The card author (GPT-6) derived (1)–(6)
from the stated inputs, including the comparison on a
finite union of paths in the proof of (1). No step
relies on a reading of working notes alone. No independent
verification record is filed.

The statement and argument for (A)–(C) come from a working
text. Two readers (GPT-6), distinct from its writer and the
author of the [signed row proof](signed_row.md), checked the
argument. One checked strict arrivals, transport, grouping,
the power estimate and the projection in (12). The other
checked the box bounds, deadline and their inputs. Both
checked the finite cut identity. The proof author (GPT-6)
derived (A)–(C) from the stated inputs, taking the cited
results at their recorded standing. The three vector bounds
of L14098 are imported without a new computation. These
checks confer no independent verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the density of invariant sets and the support of
the law of the tilted minimum, used to obtain positivity
and total mass one for the component densities. Part (a)
also supplies $\pi$ and its atom bounds in (A)–(C).
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
supplies two comparisons from its proof. Section 1
compares one departure with a fair choice of scale
in (4). Section 2 gives exact agreement after a stop
and a bounded delay at fixed restart height in (1).
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
counts reciprocal mass at each strict arrival site up to
the box cutoff.
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_index|L14003, proof Section 1]]
supplies the comparison at fixed duration.
[[theory/g2_divergence/L14005_signed_crossing_rows/_index|L14005, proof (5)]]
bounds the error on the last ternary digit with that duration
retained.
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006, proof Section 1 and (6)]]
covers even and periodic terminals and identifies the limit
at tilt $1/128$. For $p=0.906311$ in (A) and (C) use the
zero schedule in
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098, proof Section 6]].
That estimate uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at read status **claims checked** and the
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|order-six four-point and order-ten and order-eleven pair bounds]].

## How to verify

Check the two integer interval lengths after the fair
choice in Section 1 of the proof. Both must give full
periods for the binary word and the ternary residue.
For (6) separate the first source and check the band
on which successive cutoffs disagree. For (3) take
the site bound to infinity at fixed averaging length.
For (1) check the positive part of the difference on
the restart paths and the order of the two limits.

In the [signed row proof](signed_row.md), keep the suffix
fixed in (6). Take $p$ powers only of the retained sum in
(7). Check the estimate per actual exit landing in Section 3
and the uniformity in both head and delay in (12). Run the
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/evidence/_index|finite comparisons of the two rows, signed sources and cuts]].

## Roadmap

The endpoint law, signed decomposition, moment bounds and
(A)–(C) are proved at tier 0. Independent verification remains.
To deduce convergence it would suffice to prove
$\liminf_n J_n=0$.
