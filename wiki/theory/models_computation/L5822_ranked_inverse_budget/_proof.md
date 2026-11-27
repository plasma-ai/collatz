---
name: theory/models_computation/L5822_ranked_inverse_budget/_proof
desc: A lower bound on inverse shrinkage yields a complete finite query and identifies its exact remaining global coverage gap.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T10:24:30Z
---

# theory/models_computation/L5822_ranked_inverse_budget/_proof

[[theory/models_computation/L5822_ranked_inverse_budget/_index|..]]

***

## A necessary threshold bound

Fix the unchanged original $n>0$. Write $h=y+1$ at an inverse-search
state $y\geq0$. The literal inverse branches transform $h$ by

$$
P:h\mapsto4h-1,\qquad
U:h\mapsto\frac{4h-1}{3},\qquad
V:h\mapsto\frac{2h}{3}.
$$

The $U,V$ guards are respectively $3\mid y$ and $y=2\pmod3$.
Each such division can shrink $h$ by at most $2/3$, while $P$ never
decreases it. A word using at most $K$ such divisions therefore has

$$
m+1\geq\left(\frac23\right)^K(y+1).
$$

The target $m<n$ requires $m+1\leq n$. Consequently

$$
(y+1)2^K>n3^K
$$

is an exact rejection condition. No approximation to a logarithm is needed.

## Recursion and rank

Accept if $y<n$. Reject if the displayed inequality holds. At every
remaining state define

$$
D=n3^K-(y+1)2^K\geq0.
$$

Explore $P$ with budget $K$, and each guard-valid $U,V$ with budget
$K-1$ when $K>0$. The first component of the lexicographic rank
$(K,D)\in\mathbb N^2$ decreases on $U,V$. On $P$ it is unchanged,
and the second component becomes

$$
n3^K-(4y+3)2^K=D-(3y+2)2^K<D.
$$

A child with negative second component is rejected immediately. Thus
every recursive branch terminates. There are at most two children:
$P$ and at most one of $U,V$. Finitely many finitely branching calls
are explored by the well-founded recursion.

The answer is complete for the stated budget. A first letter of a
successful nonempty word must be one of the explored legal branches;
the threshold rejection cannot remove it by the previous inequality.
Induction on the rank proves equivalence with existence of such a word.
All actual states are nonnegative integers. In particular, the rank
does not certify rational endpoints or merely formal inverse words.

For a second finite bound useful for independent testing, on an
unaccepted state $h\geq2$, a $P$ letter multiplies $h$ by at least
$3$. If a successful word uses $p$ letters $P$ and at most $K$
divisions, then

$$
2\cdot3^p\left(\frac23\right)^K\leq n.
$$

This bounds $p$ and hence the total word length in terms of $n,K$.
It is a derived bound, not an extra parameter limiting the theorem.

## Calibration by the complete smaller-orbit union

Suppose every $m<n$ has already been certified to reach $0$. Let
$A(m)$ count its $o,u$ letters before its first zero, and put

$$
K_n=\max_{0\leq m<n}A(m).
$$

These are finite, justified trajectories. If $y$ belongs to their
complete union, choose a first occurrence of $y$ in one of them.
Reversing that prefix gives a guarded inverse word from $y$ to $m$
with at most $A(m)\leq K_n$ divisions. Hence the query accepts.
Conversely every accepting word replays forward from a smaller $m$
to $y$, placing $y$ in that same union.

Thus a query at $K_n$ is an exact membership decision for the complete
smaller-orbit union. This does not assume convergence of the original
$n$, or assign a basin to an unknown trajectory. The oracle becomes
available only through the stated smaller-start induction hypothesis.

## Repairs tested by literal certificates

The unrestricted inverse $P$ chain has no decreasing rank without a
budget and threshold. The present query prunes it as soon as the exact
threshold bound fails. It retains, among others,

$$
6\xleftarrow{S}8\xleftarrow{S}5,
$$

the $135$ and $1215$ reflections, and

$$
S^{117}(135135)=142961=S^3(84717).
$$

The inverse word in the last certificate is $VUV$; the endpoint is
accepted without waiting for any formal center. The first endpoint
below the threshold along that word is $95307$, after its initial $V$.
A query may return that endpoint without claiming it is the least owner.

The elementary odd-run production is also uniform: for $k\geq1$,
positive odd $w$, $n=2^k w-1$, and $3^k w=3\pmod4$, the forward
word $o^k p$ followed by $UV^{k-1}$ gives

$$
n\longmapsto\frac{n-1}{2}<n.
$$

The identities are

$$
o^k(n)=3^k w-1,\quad
p(o^k(n))=\frac{3^k w-3}{4},\quad
U\left(\frac{3^k w-3}{4}\right)=3^{k-1}w-1.
$$

The remaining $V$ letters have their exact integer guards. The
production's growing inverse length is covered by the query at budget
$k$. The packet-reset words and their growing tails in
[[theory/models_computation/L5820_packet_shadow_reset/_proof|L5820]]
are likewise successful branches of the ranked query at their actual
$U/V$ cost. Its rank does not reject those unbounded recursive families.

Literal threshold acceptance also gives the following finite certificates
for $n=q8^r-3$, with $q=12$ for odd $r$ and $q=60$ for even $r$.
The displayed time starts after the $2r$-step packet; the inverse word
then ends below the unchanged original. These are individual certificates,
not a uniform bound on the inverse budget or on capture time.

| $r$ | Post-packet forward steps | Inverse word |
| --- | ---: | --- |
| 66 | 85 | empty |
| 127 | 80 | empty |
| 255 | 193 | empty |
| 511 | 363 | empty |
| 1023 | 573 | $UVV$ |
| 2047 | 1034 | empty |
| 4095 | 2132 | empty |

The evidence checks each certificate and the budget-$3$ query at its
merge. The optional reset at $r=1023$ in
[[theory/models_computation/L5823_dyadic_reset_spectrum/_proof|the dyadic spectrum proof]]
already pays at post-packet time $26$, illustrating why both forms of
acceptance remain useful.

## A division-priority shortcut is incomplete

The $P$ alternative cannot be discarded whenever $U$ or $V$ is legal.
For original threshold $n=14$ and query state $y=303$, the word

```text
PVVVVVUVUVVVPUVVVUVVUVUUVVVVUV
```

uses $28$ divisions by $3$ and ends at $13<14$. The competing immediate
$U$ goes to $404$. Complete forward trajectories of $0,\ldots,13$
contain $303$ and $1214=P(303)$, but do not contain $404$. Consequently
the $U$ child has no smaller-owner certificate at any inverse budget.
Increasing the budget cannot repair a policy that always takes that
child and discards $P$. Both branches of the ranked query are necessary.

## The remaining global gap and controls

A forward prefix and any finite inverse certificate belong to some
budget query. Dovetailing forward depth and inverse budget therefore
enumerates every genuine smaller-owner certificate. Under the smaller
orbit hypothesis the single budget $K_n$ already suffices for this
enumeration. Neither observation proves that some forward prefix of
every original $n$ is accepted. That is the exact remaining capture
statement.

The local rank can decrease inside every query while the outer
sequence starts infinitely many new queries. It supplies no rank for
that outer sequence. Exhaustion of a computational allowance is also
neither a rejected mathematical query nor a counterexample.

Finite inverse search and induction consumers are generic mechanisms:
they do not eliminate the separate native $3x-1$ and $5x+1$ basins.
The inverse formulas and threshold inequality here use the literal
plus-section coefficients. Complete native trajectories check the
specified conflicting control basins in the evidence; no unknown
native trajectory receives a terminal label or a capture assumption.
