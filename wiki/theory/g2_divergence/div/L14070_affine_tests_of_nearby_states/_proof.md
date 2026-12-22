---
name: theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_proof
desc: |
  Partition by maximum height and absorb the local changes
  of scale into two nested spaces of monomials.
tags: []
sources: []
created: 2026-12-17T18:26:38Z
updated: 2026-12-17T18:26:38Z
---

# theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_proof

***

Use the notation and hypotheses of [[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|the affine bound]].

## Common blocks

For each path use the short intervals from
[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_proof|L14034, Section 1]].
Start all partitions on the same fixed date after which all bit
heights are at least eight. For path $b$ each interval starting
at $s$ has $\lfloor m_{b,s}/4\rfloor$ departures, truncated at
the end. The sum of its log ranges over the intervals is $o(N)$,
including both endpoint states in each range. Also
$\max_{i\le N}m_i=o(N)$ since the list is fixed.

Fix a large integer $L$. Partition from that date into long
blocks of $Lm_r$ departures at their left endpoint $r$. A short
interval on any path meets at most two blocks in departures.
Indeed at a block start inside the interval the maximum height
is at least half the starting height of that interval, so the
block covers its rest. Split each block at the short boundaries
of path $b$. Its range on that path is at most the sum of the
ranges on the pieces. Hence the sum of the ranges over all
blocks and paths is $o(N)$.

Discard the final incomplete block and blocks starting before
$\sqrt N$, at a cost of $o(N)$ dates. Discard also blocks with
a range greater than $\lambda_N m_r$ on some path, where
$\lambda_N\to0$ sufficiently slowly that the total range is
$o(\lambda_N N)$. These cost $o(N)$ more dates for fixed $L$.

On a retained block set $m=m_r$, $X_{b,t}=x_{b,r+t}$ and
$g_{b,t}=2^t3^{-J_{b,t}}$ where $J_{b,t}$ counts the first
$t$ odd departures of that block on path $b$. Uniformly on
the block,
$$
 m_{r+t}=m+o(m),\qquad \log g_{b,t}=o(m),\qquad
 |g_{b,t}X_{b,t}-X_{b,0}|\le 2^{o(m)}.                  \tag{3}
$$
Indeed $m$ tends to infinity uniformly and each path has log
range $o(m)$. Its minimum tends to infinity, so the sum of the
odd-step logarithmic corrections $\log(1+1/(3X_{b,t}))$ is
$o(m)$ in $Lm$ steps. This gives the middle estimate. The
increments of $g_{b,t}X_{b,t}$ are zero or $g_{b,t}/3$, giving
the last one. We use only the upper bound $2^{m+o(m)}$ on
the sizes of individual states.

## Choosing separated violations

Put $\eta=\min(\epsilon/2,1/2)$. Choose an integer $n>4\ell/\eta$,
set $p=n(d+1)$, take an integer $s>0$ with $2^s>(s+1)^p$ and put
$$
 \delta=1/(8snd),\quad
 C=(4A+2)s(1+\log 3)+3,\quad H>2C+5.
$$
Take $L$ arbitrarily large after these choices. Remove centers
within $2Am$ of either end of each retained block. For a violation
at a remaining center the states are all in that block, their
dates have diameter at most $4Am$, all coefficients are bounded
by $2^{2\delta m}$, and the nonzero residual has $S$-part at least
$2^{\eta m}$.

Suppose along a sequence of retained blocks there are $n$ such
violations with earliest dates separated by more than $Hm$.
Index them by $i=1,\ldots,n$ and order each tuple by date.
Write $X_{ih},g_{ih}$ for the state and local multiplier of
its $h$th entry and $t_i$ for the first entry's local date.
Write $c_{ih}$ for its coefficients, $z_i$ for its residual.
Fix the finitely many path labels on a subsequence.

## The coefficient spaces

Use the $p$ generators
$$
 \gamma_{i0}=c_{i0},\qquad \gamma_{ih}=c_{ih}g_{i1}/g_{ih}
 \quad(1\le h\le d).
$$
Collect all monomials of total degree at most $s$ in these
generators, including one, as a rational vector. Each entry is
an integer of size at most $2^{2s\delta m}$ times $2^e3^f$ with
$|e|,|f|\le(4A+2)sm$ and $\log(2^e3^f)=o(m)$. For the exponent
of three, (3) gives $J_{b,t}=t/\log 3+o(m)$ even across paths.

Pass to a rational subspace of least dimension containing
the vectors at infinitely many indices, and keep that subsequence.
Every fixed rational form nonzero on the subspace is eventually
nonzero on the vectors, by intersecting with its kernel.
Let $D_j$ be the rank of the monomial coordinates through
degree $j$ on this subspace. Since $D_0=1$ and $D_s\le(s+1)^p$,
some $j<s$ has $D_{j+1}\le2D_j$. Choose a monomial basis $B$
through degree $j$ and extend it to $B^+$ through degree $j+1$.
In particular $u\gamma_{ih}$ for $u\in B$ is a fixed rational
combination of $B^+$.

Every nontrivial fixed rational combination $w$ of $B$ is
eventually nonzero and has $|v_2(w)|\le Cm$. Clear a fixed
coefficient denominator and multiply by $6^{\lceil(4A+2)sm\rceil}$.
The result is a nonzero integer of log size at most
$((4A+2)s(1+\log 3)+2s\delta)m+o(m)$, proving both bounds.

## The forms

Take the vector with coordinates
$$
         u g_{ih} X_{ih},\quad u g_{ih}
 \qquad (u\in B^+,\ 1\le i\le n,\ 1\le h\le d).
$$
Again restrict to a rational subspace $V$ of least dimension
containing the vectors at infinitely many indices. Its dimension $D$ is at
most $2nd|B^+|$. Use independent coordinate restrictions as
parameters on $V$.

At infinity retain all second coordinates. For each $u$ and
each path represented, retain one first coordinate and subtract
it from the other first coordinates on that path at the same
$u$. Extract a basis from this spanning list on $V$. By (3)
only $\ell |B^+|$ forms at most cost an extra $m$ bits, so the
log product is bounded above by
$$
 (\ell |B^+|+2s\delta D)m+o(m)\le(2\ell+1)|B|m+o(m).
$$

At every prime of $S\cup\{2,3\}$ start with the same forms
$$
 u g_{i1} z_i
 =(u\gamma_{i0})g_{i1}
       +\sum_{h=1}^d (u\gamma_{ih})g_{ih}X_{ih}
 \qquad (u\in B,\ 1\le i\le n).
$$
The expansions in $B^+$ make these fixed rational forms.
A dependence on $V$ would give a sum of terms $w_i g_{i1}z_i$
over active indices, with each $w_i$ a nontrivial fixed
combination of $B$. We have $|v_2(w_i)|\le Cm$ eventually,
$v_2(g_{i1})=t_i$ and $0\le v_2(z_i)\le 3m$ by size and
nonvanishing. The valuations are distinct by spacing, so their
sum cannot vanish. This proves independence.

Complete by coordinate restrictions to the same basis at all
these primes. The product of the finite norms of each multiplier
$u g_{ih}$ is at most $2^{o(m)}$. Indeed the integer factor costs
at most one and the powers of two and three have real log $o(m)$.
Thus each completion form costs at most $2^{o(m)}$, while each
residual form costs at most $2^{-\eta m+o(m)}$.

The combined log product is at most
$(2\ell+1-n\eta)|B|m+o(m)$, negative by a fixed linear margin.
Clearing a common denominator supported on two and three leaves
the product unchanged by homogeneity and the product formula.
The nonzero integer parameter vector has log norm $O_{L,A,n,d,s}(m)$
by the exponent bounds. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
puts these vectors in finitely many proper rational subspaces,
contradicting minimality of $V$. In dimension one the product
formula already gives this contradiction.

## Counting centers

For fixed $L$ every sufficiently late retained block therefore
has fewer than $n$ violations in a maximal separated selection.
Every violating first date lies within $Hm$ of a selected one,
and its center lies within $2Am$ of that date. Including the end
strips gives $O_{A,n,H}(m)$ centers per block with a constant
independent of $L$. Divide by $N$, take the upper limit along
the given horizons and let $L$ grow. This proves (2).
