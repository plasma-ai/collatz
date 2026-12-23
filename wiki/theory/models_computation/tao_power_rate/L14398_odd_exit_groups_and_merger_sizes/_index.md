---
name: theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes
desc: |
  The inverse square tail for odd exit groups has an explicit
  constant. One branch carries almost all of a typical large
  group. The same inverse count gives the summability threshold
  for the smaller side of a merger in the shortcut graph. The
  estimates allow individual exceptional components.
tags: []
sources: []
id: L14398
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. For independent
  positive gaps with probabilities 2^(-g) under P and 3/4^g under
  P2, set H_i=sum of the first i gaps, w_i=3^i/2^H_i, w_0=1,
  Y_j=sum_(i=1..j) w_i/3, s(a)=P2(inf_(i>=0) w_i>=a),
  K=E_P[1/sup_(i>=0) w_i]/ln(4/3). For ternary Haar probability
  nu let R be the L1 limit of 3^j P(Y_j=v mod 3^j) and put
  B=K^2 lim_(t to infinity) t^2 nu(R>t) as in L13779.
  Let C_a(v) count finite gap words, including the empty word,
  with Y_j=v mod 3^j at their length j and w_i>=a for 0<=i<=j.
  Then a C_a tends to K R in L1 as a decreases to zero, and
  t^2 nu(a C_a>t)=B s(a)+o(1) uniformly for 0<a<=1 as t grows.
  For fixed a, conditional on a C_a>t, at any fixed depth a
  largest prefix class has fraction tending to one in probability
  and its law tends to P2 conditioned on staying above or at a.
  Start all odds through N and iterate the odd part of 3x+1 to
  one, an odd exit above N or a repeat. Omit hits at one. Group
  exits by last odd site y inside and repeats by cycle minimum.
  Write B_N(l) for group sizes, d=1-H_2(log_3 2) with entropy
  in bits, A=(B/4) integral_(2/3)^1 s(a) da/a^2. For fixed
  0<e<d/(1+d), m tending to infinity with m<=N^e, the number
  of sizes >=m is asymptotic to A N/m^2 and the sum over labels
  of min(B_N(l),m)^2 to 2 A N ln m, also for exits alone. Among
  uniformly sampled qualifying exits y/N tends in law to density
  B s(a)/(4 A a^2) on [2/3,1]. At every fixed depth the largest
  class by last gaps read backwards has fraction tending to one
  in probability, with joint limiting law given ratio a as in
  the Haar assertion. In the shortcut graph induced through n-1
  let L_n and ell_n be the smaller counts of all and of odd
  vertices respectively of two distinct old weak components joined
  by inserting n, both zero otherwise. Then ell_n<=L_n<=7 ell_n.
  For fair independent bits with partial sums J_j let rho be
  the probability of 3^J_j/2^j<2 for all j, K0=rho B s(1)/6.
  A,B,K0 are positive and finite. For some tau>0, for m tending
  to infinity with m<=X^tau the number of X<n<=2X with ell_n>=m
  is asymptotic to K0 X/m^2, and for L_n is comparable to X/m^2.
  For either D_n=L_n or ell_n and every fixed epsilon>0 the sum
  of (D_n/n)^p over D_n>=n^epsilon converges for some 0<p<1.
  For all sufficiently small fixed epsilon>0 and p>0 it converges
  iff p>p_*=(1-2epsilon)/(1-epsilon). At equality the partial
  sums through X have order ln X, with equivalent 2 K0 ln X/(2-p_*)
  for ell_n. [map: shortcut T and odd return]
status: proved
tier: 0
depends_on: [L13756, L13779, L13814, L14115]
created: 2026-12-23T02:48:11Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_proof|_proof]]: Compare the stopped inverse count to a ternary density by
renewal, controlling the different branches by record
moments. Cut at a tilted minimum for odd exits. At a
merger the competing early exits give two large branches
in one tree and hence a negligible term.

***

**The same inverse count determines how many odd starts leave
through one site and how often an insertion joins two large
components.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. An odd
return from $x$ goes to the odd part of $3x+1$. Its gap is
the number of shortcut steps, including the odd departure.
Use $\ln$ for natural logs and set $\theta=\log_2 3$.

**Inverse words.** Read gaps backwards. Under $P$ they are
independent with probabilities $2^{-g}$ for $g\ge1$. Under
$P_2$ they are independent with probabilities $3/4^g$. Put
$$
 H_j=\sum_{i=1}^j g_i,\qquad
 w_j=3^j2^{-H_j},\qquad Y_j=\sum_{i=1}^j w_i/3,\qquad
 H_0=Y_0=0,\quad w_0=1 .
$$
For Haar probability $\nu$ on the ternary integers put
$R_j(v)=3^jP(Y_j\equiv v\bmod 3^j)$ and $R=\lim R_j$ in
$L^1(\nu)$. For $g\ge1$ write
$$
 u_g=3/2^g,\qquad
 \mathcal L_g f(v)=u_g\,1_{\{2^g v\equiv1\bmod3\}} f((2^g v-1)/3)
$$
with value zero off the indicated cylinder. Define
$$
 \begin{aligned}
 C&=\int\sum_{g\ne l}(\mathcal L_g R)(\mathcal L_l R)\,d\nu,\qquad
 \gamma=\ln 3-\tfrac43\ln 2,\\
 K&=\frac{E_P[1/\sup_{j\ge0} w_j]}{\ln(4/3)},\qquad
 B=\frac{K^2 C}{2\gamma},\qquad
 s(a)=P_2(\inf_{j\ge0} w_j\ge a).
 \end{aligned}
$$
The pairs in $C$ are ordered. Count every finite word of length
$j\ge0$ with $Y_j\equiv v\bmod 3^j$ and $w_i\ge a$ at **every**
$i=0,\ldots,j$. Denote the count by $C_a(v)$. Then
$$
 a C_a\longrightarrow KR\quad\text{in }L^1(\nu)
       \quad(a\downarrow0),\qquad
 \sup_{0<a\le1}|t^2\nu(a C_a>t)-B s(a)|\longrightarrow0
       \quad(t\to\infty).                                      \tag{1}
$$
At each fixed $a\in(0,1]$, conditional on $a C_a>t$, choose a
length $d$ prefix with the most extensions, counting the prefix
itself. For fixed $d$ its share of the full count tends to one
in probability. Its law tends in total variation to the first
$d$ gaps under $P_2$ conditioned on $\inf_i w_i\ge a$. Ties
can be broken arbitrarily.

**Odd exits.** From all odd starts through integer $N$ take
odd returns until hitting one, first exceeding $N$ or repeating.
Omit hits at one. Label exits by the last odd site $y$ inside
and repeats separately by the least site on their odd cycle.
Let $B_N(l)$ count the starts with label $l$. With $H_2$ the
binary entropy in bits, put
$$
 d_*=1-H_2(1/\theta),\qquad A=\frac B4\int_{2/3}^1s(a)\frac{da}{a^2}.
$$
For fixed $0<e<d_* /(1+d_*)$, along every $m\to\infty$ with
$m\le N^e$,
$$
 \#\{l:B_N(l)\ge m\}\sim A N/m^2,\qquad
 \sum_l\min(B_N(l),m)^2\sim 2 A N\ln m .                       \tag{2}
$$
Both hold for exits alone. Choose an exit label uniformly among
those with at least $m$ starts. Group its starts by the last $d$
returns to $y$ read backwards, excluding the exit step. Leave
shorter paths out of the classes but include them in the total.
For each fixed $d$ the largest class has share tending to one in
probability. For a word $b$ of length $d$ the joint limiting law
of this selected word and $y/N\in da$ is
$$
 \frac{B}{4A a^2}1_{\{\min_{0\le i\le d}w_i(b)\ge a\}}
           P_2(b)s(a/w_d(b))\,da,\qquad 2/3\le a\le1 .          \tag{3}
$$
Thus the limiting ratio has density $B s(a)/(4A a^2)$ and
the conditional prefix law is the one in (1).

**Shortcut mergers.** Keep the shortcut arrows with both ends
in $[1,n-1]$. If inserting $n$ joins two distinct old weak
components, write $L_n$ for the smaller of their vertex counts
and $\ell_n$ for the smaller of their odd vertex counts. The
two minima may use different sides. Include mergers into the
component containing one. Set both counts to zero otherwise.
Then $\ell_n\le L_n\le7\ell_n$. For independent fair bits with
partial sums $J_j$ put
$$
 \rho=\Pr(3^{J_j}2^{-j}<2\text{ for every }j\ge1),\qquad
 K_0=\rho B s(1)/6 .
$$
The constants $A,B,K_0$ are positive and finite. For some
$\tau>0$, as $m\to\infty$ with $m\le X^\tau$,
$$
 \#\{X<n\le2X:\ell_n\ge m\}\sim K_0 X/m^2,\qquad
 \#\{X<n\le2X:L_n\ge m\}\asymp X/m^2 .                         \tag{4}
$$
For either choice $D_n=\ell_n,L_n$ and each $\epsilon>0$, the sum
$$
             \sum_{D_n\ge n^\epsilon}(D_n/n)^p                  \tag{5}
$$
converges for some $0<p<1$. For all sufficiently small fixed
$\epsilon>0$ it converges among $p>0$ exactly when
$$
                 p>p_*=\frac{1-2\epsilon}{1-\epsilon}.
$$
At $p=p_*$ the partial sums through $X$ have order $\ln X$.
For odd counts the equivalent is $2 K_0\ln X/(2-p_*)$.

## What it says

A large odd exit group usually has nearly all its starts on
one branch at every fixed depth. This explains why the binary
survival probability $\rho$ enters (4). If the other old
component exits quickly too, two large disjoint parts would
have to occur in a single inverse tree with a prescribed split.

## What it does not give

The two cutoffs differ. Odd exits test only odd sites, while
the graph at insertion tests intermediate even sites as well.
The estimates allow a single persistent group of positive
proportion. They give neither an asymptotic constant for $L_n$
in (4) nor a proof that different components eventually meet.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_index|L14187]]
counts shortcut components by reciprocal mass up to constant
factors. Here (2) counts unweighted odd starts with no deadline.
The exact constant and branch law require an absorbing boundary
in the density calculation of L13779.
[[theory/models_computation/pair_trace/L7845_first_exit_pair_activation_bank/_index|L7845]]
counts pairs activated at insertions. In (4) the smaller old
side determines the statistic, including insertions joining a
closed component.
[[theory/models_computation/tao_power_rate/L14326_component_sizes_at_the_prefix_peak/_index|L14326]]
already gives (14) for every cutoff containing the start. The proof
here repeats the depth argument to apply it to both old sides.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, claim cards, research and library pages for odd exit
groups, merger sizes, dominant inverse branches, stopped components,
clipped second moments and the smaller side of a merger. The ledger
comparison included $N/m^2$ and the threshold numerator
$1-2\epsilon$. No outside literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The two applications
come from working arguments on inverse branches and the sizes
of merging components. A separate reader (Astra) examined both
arguments and the common inverse count before this derivation.
The card's author derived (1) to (5) from the inputs below,
including the estimates on tilted paths and the comparison of
component sizes across cutoffs. The cited inputs are taken at
tier 0. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), E2]]
replaces upper ternary digits while keeping the total gap.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
gives the limiting density, its tail constant and the conditional
record estimate used to control different branches.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
counts strict arrivals. Its proof supplies the one-step comparison
and the renewal measure. Equations (1) and (2) in the proof of
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]]
control large values of the tilted minimum and late excursions
before it.

## How to verify

In the [proof](_proof.md) check the order of conditioning in
the digit replacement and the sign at the first failed prefix.
For the two integer transfers check the ternary periods, the
odd count versus duration and the exceptional sets for the
two old components. Integrate the tail only after summing the
largest sizes separately. All constants used in inequalities
can be checked by elementary arithmetic.

## Roadmap

The tail laws and summability threshold are proved. They do
not determine the size of a group selected by one fixed start.
