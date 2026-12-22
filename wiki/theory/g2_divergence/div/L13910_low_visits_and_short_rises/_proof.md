---
name: theory/g2_divergence/div/L13910_low_visits_and_short_rises/_proof
desc: |
  Mark the short rises. Count unmarked words by cutting
  at the first deficit from a rational slope and sum the
  description lengths using the heights at both ends.
tags: []
sources: []
created: 2026-12-16T08:16:57Z
updated: 2026-12-16T08:16:57Z
---

# theory/g2_divergence/div/L13910_low_visits_and_short_rises/_proof

***

Use the notation of [[theory/g2_divergence/div/L13910_low_visits_and_short_rises/_index|the statement]].
Write $A_h=\lceil\alpha h\rceil$ and $A_0=0$.
If $J>A_h$ counts the odd departures of a block from $v$, then
$T^h v\ge3^J v/2^h>3v$. Minimality always refers to the word
alone, with no height restriction on a proper subblock.

## Minimal words

The possible lengths are precisely the $h\ge3$ at which
$\{h\alpha\}$ is larger than all $\{i\alpha\}$ for $0<i<h$.
At such a length the minimal word is a palindrome. Its prefix
counts are $A_i$ for $0<i<h$, with final total $A_h+1$.

Indeed lengths one and two cannot violate. At every cut of a
minimal word the two parts must attain their ceilings, since
$A_i+A_{h-i}\le A_h+1$. Equality here is equivalent to
$\{i\alpha\}<\{h\alpha\}$ by irrationality. Prefix and suffix
counts agree at every length. Conversely, at a record we have
$A_h=A_{h-1}$ since $\{h\alpha\}>\alpha$. Thus the prescribed
word ends with a one. Its proper suffix counts attain the ceilings
by the cut equalities. Every subword of its proper prefix obeys
the ceiling by $A_{i+j}-A_i\le A_j$. This proves minimality.

## Marking the departures

On a segment, select an eligible minimal violation ending first.
Mark its last departure and restart after it. The selected intervals
are disjoint and every eligible minimal violation contains a mark.
Indeed a block still under consideration either contains the
selected last departure or begins later. On $Y$ simply mark all
the starting sites counted by $B_q(Z)$. In both cases there are
at most $P$ marks, all ones.

Call a word capped if every subword of length $j$ has at most
$\lceil pj/q\rceil$ ones. Every unmarked block with all its
departure states at most $Z$ is capped. At lengths up to $q$
a violation of the original ceiling would contain an eligible
minimal one. At greater lengths tile by blocks of length $q$
and one remainder, using $\alpha<p/q$.

## Weights for capped words

Let $J_j$ denote the prefix count within the current word.
Cut a capped word at the first $j$ with $qJ_j<pj$, then restart
on the remainder. For each completed piece put
$d=pj-qJ_j$ and $v=\lfloor j/q\rfloor$. The last bit is zero
and $1\le d\le p$. The pair $(d,v)$ determines $j$ by
$d\equiv pj\bmod q$. All earlier prefix counts are
$\lceil pi/q\rceil$ at length $i$. Thus the pair specifies the
whole piece. The unfinished piece is determined by its length
$l\ge0$.

Give each completed piece weight $2^{-2d-v}$. The sum over
$d\ge1,v\ge0$ is $2/3$, so all ordered lists including the
empty list have total weight at most three. The final piece
has weight $2^{-\lfloor l/q\rfloor}$, summing to $2q$ over
lengths. Taking products gives total weight at most $6q$ for
capped words of all lengths.

If $r$ marked ones separate $r+1$ capped words, allow empty
parts and multiply the product weight by $(12q)^{-(r+1)}$.
The sum over all such descriptions is at most
$\sum_{r\ge0}2^{-r-1}=1$. For words of length $k$, allow also
a description by the raw bits with weight $2^{-k}$. Halve
both families of weights so their combined sum is at most one.

## A bound for each window

For each site at most $X$ having $k$ further departures, take
the word of those departures. Write $u_i$ for its states,
$0\le i\le k$, and let $r$ count marked departures, with
multiplicity. Set
$$
 f_i=\min(\log_3 u_i,\log_3 Z),\quad D=f_k-f_0,\qquad
 C=\sum_{i<k,\ u_i\ {\rm odd}}\log_3(1+1/(3u_i)).
$$
The negative binary logarithm $L$ of the chosen weight satisfies
$$
            L\le 1+3k/q+4q+6qr-2qD+4qC.                     \tag{3}
$$

If every site including the endpoint is at most $Z$, use the
marked description. On a capped part of length $j$ with $J$
ones, the sum of the $d$ values is at most $pj-qJ+q$ since
the unfinished part has excess less than one over its rational
slope. Summing gives at most $pk-qJ_k+(2q-p)r+q$.
The exact height change is $D=J_k-\alpha k+C$. Hence
$$
 L\le 1+2(pk-qJ_k+(2q-p)r+q)+k/q+(r+1)\log_2(12q),
$$
which gives (3) by $p-q\alpha<1/q$ and $\log_2(12q)\le2q$.

Otherwise use the raw bits. At the first $j$ with $u_j>Z$ all
preceding departures were within the cutoff. There are at most
$r+1$ capped parts there and at most $r$ marks. With $A=1+2r+C$,
$$
 k/q<\log_3 u_j-f_0\le k/q^2+A,\qquad
 D\le\log_3 Z-f_0<k/q^2+A.
$$
Thus $k(1-1/q)<qA$. The right side of (3) is at least
$1+k/q+2q+2qr+2qC\ge1+k/q+qA>1+k$, covering the raw cost
even if the path returns below the cutoff.

## Summation over low sites

There are $m=M-e$ windows, where $0\le e\le k$ on a segment
and $e=0$ on $Y$. Their words differ. In fact equal parities
give $2^k(u_k-u'_k)=3^{J_k}(u_0-u'_0)$, forcing equality of
starts in $[1,2^k]$. Each description gives just one word.
For $m>0$ the arithmetic-geometric mean inequality therefore
gives $m\log_2 m\le\sum L$.

At any fixed offset the states are distinct by the hypotheses,
so $\sum r\le kP$ and $\sum C\le k(1+\ln m)/(3\ln 3)$.
The endpoints are distinct sites of the original segment or set.
Their capped logarithms sum to at least the sum of the $m$
smallest such logarithms, all among the $M$ low sites.
It follows that $-\sum D\le e\log_3 X$. Since $m\le X\le2^k$,
(3) gives
$$
 m\log_2 m\le m(1+3k/q+4q)+6qkP+6qk^2.
$$
If $\log_2 m>4k/q+5q$, subtraction gives
$m\le6q^2P+6q^2 k$. Otherwise $m\le2^{4k/q+5q}$, including
$m=0$. Since $6q^2 k+e\le7q^3(k/q)\le2^{4k/q+5q}$, using
$q^3\le2^{2q}$ and $v\le2^{4v}$ for $v>0$, this proves (1).

## Taking exponents

Upper continued fraction convergents to the irrational $\alpha$
give arbitrarily large admissible $q$. Fix one and let $X$
grow. Since $\ln Z/\ln X\to1+(\log_2 3)/q$, (1) gives
$$
 s(M)\le\max\{4/q,(1+(\log_2 3)/q)s(B_q)\}.
$$
Let $q$ tend to infinity and use $B_q(X)\le M(X)$ to get (2).
The counts for tripling lie between these two counts. On the
specified escape each $B_q$ is bounded for fixed $q$, so $s(M)=0$.
Summing on dyadic intervals proves the assertion on inverse powers.
