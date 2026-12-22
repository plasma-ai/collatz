---
name: theory/g2_divergence/L14061_residue_coverage_in_height_intervals
desc: |
  For a sample before first contact, count the unit classes
  visited in each interval of logarithmic height.
tags: []
sources: []
id: L14061
statement: |
  Let H(x) be the first shortcut date reached by any smaller
  positive start at any date. Sample uniformly from starts
  1<x<=2^n n^512 with H(x)>n, or the subset whose first shared
  odd site exists and is the first odd site below x. Both sample
  sizes have order n^510.5 times 2^(n H_2(log_3 2)). In each
  real interval I of width at least one count visits V by
  log_2(T^i x/x) at i<n. Let K be the largest k for which the
  sites at these visits cover all units modulo 6^k, or zero
  by default. For any fixed 0<delta<1, K/log_2 V converges
  in probability to a common c_* uniformly over I with V at
  least n^delta. For width n^u with 0<=u<=1/2 the maximum K
  divided by log_2 n tends in probability to (1/2+u)c_*.
  L13848 gives c_*=0.3305345569888... under the finite-place
  rational Subspace Theorem. Separately upward variation per
  date tends in probability to 0.08222668549533862... with
  the series and deviation bound below. With L13841, disclose
  the first floor(cn) parities, 0<=c<1. At deadline n+floor(dn)
  for d>=0 the threshold for contact with a list of 2^(b0 n)
  visitors chosen from this information is
  b0=min((1-c)H_2(log_3 2),max(1-d(1-log_2(3)/2),0)).
  Below it every list gives exponentially small probability.
  Above it some list reaches all but an exponentially small
  fraction. Visitor dates are unrestricted. At the original
  deadline with t disclosed bits, delta n<=t<=(1-delta)n
  for fixed 0<delta<1/2, the elementary formula below gives
  the optimum probability within O_delta(n^(-1/2)) uniformly
  over list sizes. For a prescribed tape, the information of
  its longest prefix occurring at least R times wholly inside
  a prescribed r-bit interval of the first n bits, overlaps
  allowed, differs from log_2(r/R) by a tight error as r tends
  to infinity, uniformly for 1<=R<=r. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13841, L13848]
created: 2026-12-17T15:10:16Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14061_residue_coverage_in_height_intervals

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|_proof]]: Count survivors and test visits at stopping times.

***

Use the shortcut map $T(2x)=x$, $T(2x+1)=3x+2$. Say a site of
the trajectory from $x$ is shared if some smaller positive start
reaches it at any date. Let $H(x)$ be the first date of a shared
site, possibly infinite. Choose uniformly from either
$$
 S_n=\{1<x\le2^n n^{512}:H(x)>n\}
$$
or its subset $E_n$ where the first shared odd site exists and
is the first odd site below $x$.

Put $h=H_2(\log_3 2)$ for the binary entropy at $\log_3 2$.
Then $|E_n|\asymp |S_n|\asymp n^{510.5}2^{hn}$.
The terminal log height $\log_2(T^n x/x)$ is tight. For
$M=\max_{0\le i\le n}\log_2(T^i x/x)$ and an absolute $c_0>0$,
$$
 \limsup_n\Pr(M>K\sqrt n)\ll 1/K,\qquad
 \limsup_n\Pr(M\le\epsilon\sqrt n)\ll \exp(-c_0/\epsilon^2)
$$
for $K\ge1$ and $0<\epsilon\le1$.

For a real interval $I$, count the dates $0\le i<n$ with
$\log_2(T^ix/x)\in I$, writing $V(I)$ for this count.
Let $K(I)$ be the greatest integer $k\ge1$ such that the values
$T^ix$ at those dates cover every unit modulo $6^k$. Set it to zero
if no such $k$ exists.

For an absolute $c_*>0$ and every fixed $0<\delta<1$,
$$
 \sup_{|I|\ge1,\ V(I)\ge n^\delta}
 \left|\frac{K(I)}{\log_2 V(I)}-c_*\right|\longrightarrow0
$$
in probability. In particular, for fixed $0\le u\le1/2$,
$$
 \frac{\max_{|I|=n^u}K(I)}{\log_2 n}
 \longrightarrow(1/2+u)c_*
$$
in probability. This holds also for the maximum over the cells
of a fixed grid of this width. The dates in a cell need not be
consecutive.

## Occurrences of a prescribed tape

Write $a=\log_3 2$ and let $\Pr_a$ be the independent bit law
of bias $a$. For each fixed $0<\delta<1/2$ and every event $D$
on bits at dates in $[\delta n,(1-\delta)n)$,
$$
          \Pr_{\rm sample}(D,x>n^2)\ll_\delta\Pr_a(D).
$$
The omitted starts have exponentially small probability.

Prescribe a binary tape with prefixes $w_k$ and a deterministic
interval of $r\to\infty$ consecutive positions inside the first
$n$ bits. For $1\le R\le r$ let $K_R$ be the longest prefix
length occurring at least $R$ times wholly inside this interval,
allowing overlaps and defaulting to zero. Then
$$
             -\log_2\Pr_a(w_{K_R})=\log_2(r/R)+O_{\Pr}(1).
$$
The tightness is uniform in the prescribed tape, interval and
multiplicity. They must be chosen before seeing the sample.
These estimates use no arithmetic input beyond the elementary
sample argument.

## Explicit coefficient

Put $a=\log_3 2$ and $b=1-a$. Assuming the input of L13848 (2),
including the finite-place rational Subspace Theorem, the constant is
$$
 c_*=\frac1{-\log_2 a-s_*\log_2 b},\quad
 s_*\log_2 s_*-(s_*-1)\log_2(s_*-1)=\log_2 3,\quad s_*>1.
$$
In particular $0.3305345569888<c_*<0.3305345569889$.

## Corollary on upward variation

Let $P_n$ maximize the sum of $(J(D)-a|D|-1)_+$ over disjoint
intervals $D$ of dates in $[0,n)$, where $J(D)$ counts odd departures
and $|D|$ counts dates. In either sample
$$
 \Pr\{|P_n-n\mu|>20\sqrt{n\ln n}\}\longrightarrow0.
$$
To specify the constant, put $h_k=\lceil ak\rceil-ak$ and
$q_k=a^{\lceil ak\rceil-1}b^{k-\lceil ak\rceil}$ for $k\ge1$. Then
$$
 A=\sum_k q_k,\qquad B=\sum_{h_k>a}q_k,\qquad
 D_*=\sum_{h_k>a}h_k q_k,\qquad
 \mu=\frac{a^2D_*}{1+aA+(a-b)aB/b}.
$$
In particular $0.08222668549533862<\mu<0.08222668549533863$.
This corollary uses no input on ternary targets. Both samples
change with $n$. No claim is made for a prescribed surviving start.

## Meetings after the observation window

For fixed $0\le c<1$ and $d\ge0$ put
$$
 \gamma=1-\tfrac12\log_2 3,\quad h=-a\log_2 a-b\log_2 b,\quad
 A=\min\{(1-c)h,(1-\gamma d)_+\}.
$$
Before sampling, choose a list of at most $2^{b_0n}$ positive
integers for each possible prefix of $\lfloor cn\rfloor$ parities,
with $b_0\ge0$ fixed. Use the list for the observed prefix.
Contact means that $T^i x=T^j z$ for some listed $z$,
$0\le i\le n+\lfloor dn\rfloor$ and any $j\ge0$.
Under L13841, including its finite-place rational Subspace Theorem
input, the following hold in either sample.

* If $b_0<A$, every rule gives contact probability at most
  $2^{-\Omega(n)}$, uniformly over the rules.
* If $b_0>A$, some rule succeeds with probability at least
  $1-2^{-\Omega(n)}$, even using only sampled starts with the
  same prefix and requiring both clocks to equal $n+\lfloor dn\rfloor$.

Group starts by this prefix and by the endpoint at the deadline.
The binary logs of the group size and of the rank in increasing
order within the group both differ from $((1-c)h-A)n$ by at most
$\epsilon n$ except with exponentially small probability for each
fixed $\epsilon>0$. Thus for $A<(1-c)h$ the successful list can
also supply a strictly smaller start with this probability.

For $c=d=0$ and $b_0=h$ the optimum success probability lies
between a positive constant times $n^{-510.5}$ and a constant
times $n^{-509.5}$. For $0<c<1$, $d=0$ and $b_0=(1-c)h$
the upper bound is $O_c(n^{-511})$.
The probabilities average over prefixes. For a single prescribed
visitor the exponential exclusion applies for all $d<1/\gamma$.
This gives no conclusion about eventual contact.

## List size at the original deadline

For a deterministic $\delta n\le t\le(1-\delta)n$ with fixed
$0<\delta<1/2$, disclose $t$ bits from the beginning. Write
$Z_t=(\log_2 3)J_t-t$, with $J_t$ the number of ones among them,
and $\chi=-\log_2(1-a)-h$. Let $p_n(t,L)$ be the best probability
of contact by date $n$ with at most $L$ visitors per prefix.
Uniformly in such $t$ and integers $L\ge1$,
$$
 p_n(t,L)=\Pr_{\rm sample}\{\chi Z_t\le
          \log_2 L-h(n-t)-511\log_2 n\}+O_\delta(n^{-1/2}).
$$
The same estimate holds if both paths must meet at time $n$.
The list can include the sampled start. The proof is elementary
and does not use L13841. For any fixed success probability
strictly between zero and one the required log list size exceeds
$h(n-t)$ by order $\sqrt n$.

## Roadmap

The list estimate concerns a sampled path before first contact.
It supplies no bound on when every start makes contact.
