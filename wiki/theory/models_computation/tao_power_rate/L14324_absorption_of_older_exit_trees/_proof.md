---
name: theory/models_computation/tao_power_rate/L14324_absorption_of_older_exit_trees/_proof
desc: |
  Count incoming paths by ternary classes. After a fixed binary
  prefix, compare the continuation from half the insertion height
  with an unrestricted interval. Bound early exits separately on
  the forward orbits of the selected minima.
tags: []
sources: []
created: 2026-12-23T00:38:38Z
updated: 2026-12-23T00:41:11Z
---

# theory/models_computation/tao_power_rate/L14324_absorption_of_older_exit_trees/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14324_absorption_of_older_exit_trees/_index|L14324]].
The incoming count uses elementary inverse word estimates.
For the allocation we use progression and occupation estimates
under the finite-place rational Subspace Theorem and compare
two distributions of the first tilted minimum.

Write $\log=\log_2$, $D=\log X$, $\theta=\log 3$ and
$\nu=1-\theta/2$. For a word of departure bits put
$g_i=3^{J_i}2^{-i}$, with $g_0=1$. For a start $x$ with this
word, induction gives
$$
 0\le T^i x-g_i x\le (3/2)^i-1 .
                                                               \tag{2}
$$
Each word of length $i$ specifies one class modulo $2^i$.
Indeed adding $2^i$ preserves those bits and adds the odd
integer $3^{J_i}$ to the endpoint, separating the next two
lifts. On fair bits $g_i$ is a nonnegative martingale of mean
one. The maximal inequality gives $\kappa\ge1/2$.

## 1. The incoming tree

In a finite interval $[1,n]$ every weak component ends at
one internal cycle or one exit. Following an internal edge
preserves that outcome. An external site has at most one
parent inside, since its even parent is outside. Thus a common
exit also implies connection inside.

For an even $u$ the edge to $v=u/2$ joins $u$ to the component
of $v$ in $[1,u-1]$. The only other possible addition is the
old component exiting at $u$. Call this tree $E_u$ when it
exists. For $b<u$ and $v\in G_b(u-1)$, the insertion counts
for $N_b$ exactly when $E_u$ exists, is disjoint from
$G_b(u-1)$ and has minimum $m\le u/R$. Indeed $u$ alone is
too large. The tree cannot contain $1$ or $2$ for $u>2$,
so its minimum contributes $1/m\ge R/X$ to the added mass.

These minima $m$ are distinct over all counted pairs $(u,b)$.
Once included they stay connected to $b$, and different final
components are disjoint. Also each $u$ counts for at most one
$b$, since $v$ determines its final component.

All but $o(X/R^2)$ of the counted pairs pass the incoming test
defining $A$. To see this, discard $m\le X^{0.6}$ at cost
$O(X^{0.6})$. The path of $m$ stays at least $m$ until it
exits at $u$. If it takes more than $I$ steps, (2) gives
$g_I\ge1/2$ for large $X$, since $\theta<1.6$ and
$(3/2)^I=o(X^{0.6})$. If arrival by date $I$ exceeds the
odd count cap, then also $J_I(m)>K$ by monotonicity of the
count. In either case $J_I(m)\ge I/\theta-O(1)$.

Put $\alpha=1/\theta$ and $\eta=1-H_2(\alpha)$ for binary
entropy in bits. The bound $\eta>1/20$ is given in
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_proof|L14150, the explicit constant]].
The fair probability of this upper tail is $O(2^{-\eta I})$,
by weighting each one by $\alpha/(1-\alpha)>1$ and applying
Markov's inequality. Completing the last binary period among
$m\le X/R$ costs at most
$$
 O\big((X/R+2^I)2^{-\eta I}\big)=o(X/R^2).
$$
Indeed after division the bound is
$O((R+R^2 X^{-0.09})X^{-0.91\eta})$ and $0.91\eta>0.045$.
This argument uses no restriction on the choice of components.

## 2. Count the insertion heights passing the incoming test

Write $Q=3^K$, so $\log Q=0.91D+O(1)$. For a word $w$ of
length $s\le I$ and odd count $j\le K$, the source at target
$u$ is
$$
 x=u/g_s-S(w),\qquad
 S(w)=\sum_{\substack{0\le i<s\\w_i=1}}\frac{2^i}{3^{J_{i+1}}}.
                                                               \tag{3}
$$
Divide each affine step by its new multiplier and sum.
Integrality specifies one class of $u$ modulo $3^j$, since
$3^j S(w)$ is an integer. One realization exists by binary
coding, and changing $u$ by $3^j$ changes the source by $2^s$.
Thus every positive integral solution has the required bits.

For the word and each nonempty suffix with its own length and
count, $0\le g_s S(w)<3^j\le Q=o(X)$ by summing the powers of
two in (3). Hence positivity is automatic in the octave. The
earlier sites are given by (3) for the suffixes. The tests
that each be below $u$ and that $x\le u/R$ are automatic or
upper bounds on $u$, since $S\ge0$. On each class modulo $Q$
the union over all admissible words therefore gives a single
initial interval in $(X/2,X]$, possibly empty. Take the union
before imposing evenness.

For an occupied class we need $g_s\ge R(1-Q/u)\ge R/2$
for large $X$. By
[[theory/g1_tower/L3903_word_conditioned_conductor_measure/_index|L3903]]
the fraction of such classes is at most $4/R^2$. Indeed
each whole class satisfies an inverse integrality condition
of that multiplier. Translation by one to the coordinates
of L3903 preserves uniform ternary measure. The bound uses
the unconditional measure.

Conversely, the sections on targets with a small source and
the second moment in
[[theory/g2_divergence/L14059_moving_heights_before_first_contact/_proof|the proof of L14059]]
give a fraction $\gg R^{-2}$ of ternary residues admitting
a word by integrality with
$$
 g_i<R\quad(0\le i<s),\qquad R\le g_s<3R/2,\qquad
 s\le6\log R+O(1),\qquad 3^j\ll R^7 .
$$
Here the words stop at the first multiplier crossing. The
second moment is taken on residues modulo the largest $3^j$
in this family. Both caps hold uniformly since $6\log R\le
0.27D$ and $7\log R\le0.315D$, so lifting to $Q$ preserves
the fraction. Every nonempty suffix has multiplier $g_s/g_i>1$.
All earlier sites are therefore below $u$ and the source is
at most $u/R$. The whole octave qualifies on these classes.

Since $Q$ is odd, a full class has $X/(4Q)+O(1)$ even
members in the octave. This proves $A\asymp X/R^2$. For
$0<\epsilon<1/4$, discarding the initial intervals shorter
than $\epsilon X$ loses at most
$$
 O\big((Q/R^2)(\epsilon X/Q+1)\big)
                      =O\big((\epsilon+Q/X)A\big).             \tag{4}
$$

## 3. Heights on the continuation

Within one remaining interval and class take $u$ uniformly
among its even members. Then $v=u/2$ is uniform in a full
progression of step $Q$ on an interval of length at least
$\epsilon X/2$ in $(X/4,X/2]$. Put
$$
 t=\lfloor0.999D/\nu\rfloor,\qquad
 N=\lceil\log(\#\text{ progression members})\rceil
     =D-\log Q+O_\epsilon(1)=0.09D+O_\epsilon(1).
$$
The first $N$ departure bits have word probabilities at most
twice fair, since the members are distinct modulo $2^N$.
Every fixed length $L$ prefix has probability $2^{-L}+o(1)$
by counting full periods of the progression index.

Keep those length $L$ words with $g_i<2$ for $1\le i\le L$
and $g_L<1$. For fixed $L$ and large $X$, (2) shows that
$g_i<2$ is equivalent to $T^i v<2v$ through $L$, since no
$g_i$ equals two. With
$\lambda=(1+\sqrt3)/(2\sqrt2)<1$, the fair expectation of
$\sqrt{g_i}$ is $\lambda^i$. Thus the fair mass $p_L$ of
kept words tends to $\kappa$, the last restriction costing
at most $\lambda^L$. Through $N$, a crossing $T^i v\ge2v$
requires $g_i\ge1$ by (2). Its probability at any date from
$L$ through $N$ is at most $2\lambda^L/(1-\lambda)$ by the
word bound and summation.

For $N\le i\le t$ we have simultaneously
$$
 \log(1+T^i v)=D-\nu i+o_{\Pr}(D).                            \tag{5}
$$
Apply [[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_index|L13841 (2)]]
with bias $1/2$, step $Q$ and base the first progression member
$v_0$. The relative entropy of the first $N$ bits from fair
is at most one bit. The step is supported on three and
$\log Q=O(N)$, while $v_0/(Q2^N)=O_\epsilon(1)$. Its height
parameter is $\theta N/2+\log Q=D-\nu N+O_\epsilon(1)$,
which exceeds $\nu(t-N)$ for large $X$. This gives (5).
Since $\nu N$ is a positive fraction of $D$, the probability
of a crossing in this range is $o(1)$. Also $T^t v\le X^{0.002}$
with probability tending to one. The crossing estimates are
for the whole progression before restricting to kept words.

## 4. Transfer after a fixed prefix

Let $P(x)$ be the site at the first global minimum of
$2^{i/128}T^i x$ over $i\ge0$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
its law on uniform starts through $X$ tends in total variation
to a probability $\pi$. We claim that conditional on each
fixed kept word, $P(T^t v)$ has law $\pi+o(1)$ in the same
metric. No further survival event enters this conditioning.

The word fixes one class of $v$ modulo $2^L$. Thus $z=T^L v$
is uniform on one full progression of step $q=3^{J_L}Q$,
since consecutive allowed $v$ differ by $2^L Q$. Take the
interval from the first to the last image, inclusive. It
has length $W\asymp_{\epsilon,L}X$, and both endpoints are
comparable to $X$ with constants allowed to depend on $L$.
Compare with all integers in this interval. We have
$\log q\le0.91D+O_L(1)$, so $q\le W^{0.95}$ and
$$
 t-L\ge(\log q)/\nu+0.05\log W
$$
for large $X$. By
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]]
the two laws of $T^{t-L}z$ differ by $o(1)$ in total variation.

On the full interval $P(z)$ has limiting law $\pi$ by
subtracting the two cumulative counts in L13778 (a). With
probability tending to one all sites through $t-L$ exceed
$X^{0.0005}$. Indeed repeat (5) with step one and
$N'=\lceil\log(\#\text{ integers in the interval})\rceil
=D+O_{\epsilon,L}(1)$ in place of $N$. The same height
parameter calculation applies after $N'$. Through $N'$ the
word law is at most twice fair. The maximal inequality for
the centered fair walk bounds the probability of
$\max_{i\le N'}|J_i-i/2|\ge aD$ under the interval law by
$2N'/(4a^2D^2)=o(1)$ for fixed $a>0$.
Use $T^i z\ge g_i z$ there. Throughout the
comparison $D-\nu i\ge0.001D$.

Tightness of $P(z)$ now puts its minimizing date after
$t-L$ with probability tending to one. On this event
$P(T^{t-L}z)=P(z)$ by removing the common tilt factor.
Applying $P$ to the endpoint comparison proves the claim.
For fixed $\epsilon,L$ all these errors are uniform in the
retained intervals and classes, since the arguments apply
along every sequence of them.

## 5. From continuations to counted mergers

Write $b(z)$ for the least member of the full component of
$z$. Fix a finite set $F$ with $\pi(F)\ge1-\epsilon$.
For each $z\in F$ choose a finite connection to $b(z)$.
For large $X$ these all lie below $X/2$. The date of $P(y)$
is at most $128\log y$ by comparison at time zero. Since
$Tx\le2x$, the path through that date stays below or at
$y^{129}$.

Consider a kept continuation with no crossing through $t$,
$y=T^t v\le X^{0.002}$ and $P(y)=z\in F$. Its path through
$z$ stays below $u$, since $X^{0.002\cdot129}<X/2$ eventually.
Hence $v\in G_{b(z)}(u-1)$ and $b(z)$ is a final minimum.
By the incoming test $E_u$ exists with minimum at most $u/R$.
If $E_u$ already contained $v$, the orbit from $v$ would
reach $u$ and return to $v$. This would put $u$ on a cycle
in one of the finitely many full components meeting $F$.
Each has at most one cycle, so this is impossible for all
large $X$. The insertion therefore counts for $b(z)$.

It remains to bound counted insertions with a crossing by
date $L$. If $v\in G_b(u-1)$ and its first exit is $e$ by
then, $e\le2X$ lies on the forward path of $b$. By
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
with $s=0.9085$ there are $O(X^{0.9085})$ distinct possibilities
for $e$ for each $b$. Apply the bound through the last site
before a repetition or to every finite prefix if none repeats.
For the strict margin in its threshold, use
$$
 \log_2(2307770049/625000000)<1.8846,\qquad
 \log_3(41/25)>0.45025,\qquad
 \frac{12}{13}(1.8846-2\cdot0.45025)<0.9085 .
$$
The first two comparisons follow by bounding each natural
logarithm of $a$ between $2\sum_{j=0}^{11}r^{2j+1}/(2j+1)$
and that sum plus $2r^{25}/(25(1-r^2))$, $r=(a-1)/(a+1)$.
Each $e$ has at most $\sum_{i=1}^L 2^i$ possible $v$.
Thus across the selected minima the cost is
$$
 O_L(X^{0.9095})=o(A),\qquad A\gg X/R^2\ge X^{0.91}.           \tag{6}
$$

Put $d_b^F=\sum_{z\in F:\ b(z)=b}\pi(z)$. On each retained
progression the mass of kept words assigned by $P(T^t v)$
to $F$, grouped by $b(z)$, differs from $p_L(d_b^F)_b$ by
$o(1)$ in the sum of absolute differences. This follows by
summing Section 4 over the finitely many kept words. Averaging
over progressions with weights proportional to their sizes
preserves the error. Omitting heads outside $F$ costs at most
$\epsilon+o(1)$. Crossings after the prefix and failures of the
height bound cost $O(\lambda^L)+o(1)$ by Section 3. A rejected
word either crosses early, handled by (6), or has $g_L\ge1$,
of probability at most $2\lambda^L$. Each exception changes
at most two unit masses. Including (4) and the exceptions
outside $A$ from Section 1 yields
$$
 \sum_{b\in\mathcal B}|N_b/A-p_L d_b^F|
                 \ll \epsilon+\lambda^L+o(1).                 \tag{7}
$$
Only (6) uses the size of $\mathcal B$.

## 6. Compare reciprocal masses

Use the label of the first exit above $X$, the internal
cycle minimum or the ordinary component, as in
[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_index|L14192 (3)]].
By Section 1 these labels correspond one to one to the
components for starts through $X$. Write $\Pi_X$ for grouping
by label, retaining $z>X$ as its own exit. That estimate
gives the vector of reciprocal masses for starts through $X$
staying in the interval for $\lfloor D/4\rfloor$ steps as
$(\ln X)\Pi_X\pi+O_{\ell^1}(1)$. Indeed the fixed signed
correction there has bounded norm under grouping.

The filtered mass sums to $\ln X+O(1)$, as does the
unfiltered mass. The discarded terms are nonnegative, so
restoring them costs $O(1)$ in the same norm. Removing $1,2$
also costs $O(1)$. For large $X$ the labels of all $z\in F$
correspond to components with minima $b(z)$ by the chosen
finite connections. The omitted $\pi$ mass is at most
$\epsilon$, giving
$$
 \sum_{b\in\mathcal M_X}|V_b/\ln X-d_b^F|
                       \le\epsilon+O(1/\ln X).
$$
Combine this with (7), taking $X$ to infinity first, then
$L$ to infinity and $\epsilon$ to zero. This proves (1).

For a fixed full component $C$ with minimum $b$ the last
comparison gives $V_b/\ln X\to\pi(C)$, its natural density
by L13778 (b). This is positive. Follow any member through
an odd departure. Its image and subsequent sites are prime
to three. The tilted minimum from the image is odd since
halving decreases the tilted value, and is its own first
minimum by comparison on the suffix. Thus it belongs to
the support in L13778 (a). Applying (1) to $\{b\}$ gives
the asserted lower bound for a fixed component missing one.
