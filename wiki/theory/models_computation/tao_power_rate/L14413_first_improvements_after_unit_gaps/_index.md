---
name: theory/models_computation/tao_power_rate/L14413_first_improvements_after_unit_gaps
desc: |
  After m consecutive gaps of one and a gap of two, a five
  or six gives both units their first improvement at that
  return exactly for m at most five or six, depending on the
  run family. A six works one return later for longer runs.
  The test does not decide permanent optimality.
tags: []
sources: []
id: L14413
statement: |
  On positive odd integers let g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x),
  H_j(x)=sum_(0<=i<j) g(S^i x). A unit is coprime to six.
  Write t(v) for the least j>=0 with a unit u satisfying
  S^j u=S^j v and u/2^(H_j(u))<v/2^(H_j(v)), or infinity if none.
  For positive n=2^a d with d odd and 3 not dividing n, set
  q=12n+1 and p=16n+1 or 64n+5 for n=1 or 2 mod 3 respectively.
  Put r=ceil(a/2), c=2+a-2r, y=1+2^c 3^(r+1) d, G=g(y), H=g(Sy).
  Use L=r for v=q and L=r+1 for v=p. Then S^L v=y.
  For each member t(v)-L is 1 if G>=5, is 2 if G in {1,3}
  and H>=3 or G=4 and H>=5, and exceeds 2 otherwise.
  Let x=y if c=1 or x=Sy if c=2 and G in {3,4}.
  Whenever the gap list from such x begins with m>=1 ones
  followed by h, put D=L+[c=2]+m+1. Then t(v)=D for h>=3
  and t(v)>D for h<=2. For h=2 put J=g(S^(m+1)x).
  If J<=4 then t(v)>D+1. For J=5,6 we have t(v)=D+1
  exactly when m<=4+c. For m>4+c we have t(v)>D+1 at J=5
  and t(v)=D+2 at J=6. More generally t(v)>D+1 if
  m>=7 floor((J-1)/2)+3, and t(v)=D+1 if
  J>=7+(m+1)log_2(3/2). Among eligible n the relative natural
  density with t(v)<=L+2 is 11/32. Extending that test through
  the first non-one gap after the indicated run gives 53/96.
  Testing one more return only for h=2 and J in {5,6} adds
  437/32768. [map: odd returns of positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:03:14Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14413_first_improvements_after_unit_gaps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14413_first_improvements_after_unit_gaps/_proof|_proof]]: Translate the common site to one to compare all inverse
prefixes. After an exit by two, translate the run start to
minus one. A recurrence for reverse magnitudes bounds the
possible saving, with two explicit words attaining the cutoffs.

***

**A five or six immediately after a run ending in two can improve
both members of a pair. The exact cutoff for doing so at that
return differs by one between the two run families.**

## Statement

For positive odd $x$ put
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)/2^{g(x)},\qquad
 H_j(x)=\sum_{i=0}^{j-1}g(S^i x).
$$
A unit is a positive integer coprime to six. For a unit $v$ let
$t(v)$ be the least number of odd returns $j\ge0$ for which
some unit $u$ has
$$
 S^j u=S^j v,\qquad 2^{-H_j(u)}u<2^{-H_j(v)}v .
$$
Use $t(v)=\infty$ if there is no improvement. Allow earlier visits
to the endpoint and arbitrary initial halvings to align the paths.

Let $n=2^a d>0$ with $d$ odd and $3\nmid n$. Take
$$
 q=12n+1,\qquad
 p=\begin{cases}16n+1& n\equiv1\pmod3,\\
                 64n+5& n\equiv2\pmod3.\end{cases}
$$
Put $r=\lceil a/2\rceil$, $c=2+a-2r$, $M=3^{r+1}d$ and
$y=1+2^cM$. All conclusions hold for **each** $v=q,p$, using
$L=r$ for $q$ and $L=r+1$ for $p$. Then $S^L v=y$.

**First two returns from the common site.** Write $G=g(y)$,
$H=g(Sy)$. Then
$$
 t(v)-L=\begin{cases}
 1 & G\ge5,\\
 2 & G\in\{1,3\},\ H\ge3,\ \text{or }G=4,\ H\ge5,
 \end{cases}
$$
and $t(v)>L+2$ in all other cases.

**Run of ones.** Start at $x=y$ if $c=1$, or at $x=Sy$ if
$c=2$ and $G\in\{3,4\}$. Suppose the gaps from $x$ begin with
$m\ge1$ ones followed by $h$. Set $D=L+\mathbf1_{c=2}+m+1$.
If $h\ge3$ then $t(v)=D$. If $h\le2$ then $t(v)>D$.
This allows $h=1$ when only part of the run has been read.

**After an exit by two.** For $h=2$ let $J=g(S^{m+1}x)$.
The following table gives the first depth or a strict lower bound.

| Next gap $J$ | $m\le4+c$ | $m>4+c$ |
|---|---|---|
| $1,2,3,4$ | $t(v)>D+1$ | $t(v)>D+1$ |
| $5$ | $t(v)=D+1$ | $t(v)>D+1$ |
| $6$ | $t(v)=D+1$ | $t(v)=D+2$ |

For general $J$ the following bounds hold.
$$
 \begin{aligned}
 m\ge7\lfloor(J-1)/2\rfloor+3 &\implies t(v)>D+1,\\
 J\ge7+(m+1)\log_2(3/2) &\implies t(v)=D+1 .
 \end{aligned}
$$

**Densities.** Among positive $n$ prime to three, the relative
natural density detected by $L+2$ is $11/32$. If $x$ is defined
and starts with a gap one, extend the test through its first gap
different from one. This gives $53/96$. Testing one additional
return only when $h=2$ and $J\in\{5,6\}$ adds $437/32768$.
These fractions count successes on both sides at the respective
deadlines.

## What it says

At $n=34382$ the gap list of $q=412585$ starts with
$2,1^5,2,5,4$, where $1^5$ denotes five consecutive ones.
The five suffices regardless of the next gap. Here
$p=2200453$. The first improvements are at depths eight and
nine. The rivals $4q-3$ and $4p-15$ both reach $165221$,
using two more shortcuts than their respective references.
The strict savings appear after aligning the times.

## What it does not give

For $J\ge7$ the two general bounds leave intermediate cases.
A negative test at any finite depth leaves open a later
improvement. In particular the densities concern specified
deadlines and do not decide convergence for a single component.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|L13888]]
selects a pair admitting no improvement in any component missing
one. The [[research/models_computation/tao_power_rate/paired_delay|paired delay construction]]
gives long waits in shortcut time on varying starts.
[[theory/g2_divergence/L14002_counts_at_one_fixed_start/_index|L14002]]
counts matches to one delayed start at prescribed dates.
[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
bounds the duration of a winning inverse path for a given depth.
Here the comparison with every competing unit determines the
first successful odd depth for the listed gap patterns.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory and research pages and library cards for
$12n+1$, $64n+5$, $53/96$, $437/32768$, L13888, “paired unit”,
“optimal unit” and “first improvement”. The comparison is internal
to the corpus. There was no external literature search.

## Standing

Proved at tier 0. The argument combines working results on the
first two returns, runs of ones and the following gap. Two
separate Astra readers checked the run and next-return arguments,
including the boundary case of six ones. The readings were
separate from this writeup. No independence from the original
writers is assumed. The card author derived the full proof. No independent verification record is filed.

**Dependency roles.** The proof derives the comparison and all
thresholds directly. The linked results give context only.

## How to verify

In the [proof](_proof.md), first check the normalization of the
prefix that begins with four. Then check the reverse recursion
for a shortening by four, especially the unit test one step
before the start and the case $m=6$, $c=1$. The two attaining
words and the density sums are given explicitly.

For a finite check at depth $j$ and terminal $b=S^j v$, a
rival needs an affine offset strictly above
$P=b-3^j v/2^{H_j(v)}$. With $i$ gaps left to reverse, the
largest possible offset is at most $(3/2)^i-1$ by setting
every gap to one. Reject at this bound. Otherwise reverse a
gap $k$ to a unit predecessor and replace $P$ by
$(2^kP-1)/3$. For $P>0$, stop increasing $k$ once this
reaches the bound for $i-1$. A negative threshold succeeds
immediately, and zero succeeds exactly for $i>0$.

## Roadmap

The stated thresholds are proved. The unresolved question for
the paired criterion is how to force an improvement on at least
one side of every pair.
