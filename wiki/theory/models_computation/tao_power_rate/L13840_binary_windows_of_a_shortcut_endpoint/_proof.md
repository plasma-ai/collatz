---
name: theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_proof
desc: |
  Use independent block digits, then bound
  the number of lists giving the same readings.
  Compare displacements by two rank inequalities
  and a second height argument for exact ties.
tags: []
sources: []
created: 2026-12-13T13:32:59Z
updated: 2026-12-13T13:32:59Z
---

# theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_proof

[[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|..]]

***

Use the notation of the statement. We work with the fixed
finite set of odd primes there. All costs in the proof
are in bits.

## 1. Reduction to uniform digits

Changing $X$ by $2^N$ preserves $W_N$ and changes $Y$ by
$3^m$ with $m=J_N(X)$. It toggles the next parity.
Induction gives the bijection between $W_N$ and $X$ modulo
$2^N$, hence also $V$ since $M$ is odd. Binary data processing
and binomial tails give
$$
 E\max_{i\le N}|J_i(X)-pi|=o(N),\qquad H(X)=hN+o(N),
$$
the latter by expanding the relative entropy.

Reduce $B$ modulo $M2^N$. This preserves the word and
changes the terminal by $3^m M\lfloor B/(M2^N)\rfloor$.
Given $m$, such a translation requires at most one
carry per observation. Therefore it costs $O_k(\log(2N))$
bits in either direction.

Take $B<M2^N$. With $P$ the numerator of $W_N$ as in
[[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_index|L13839]], we have
$$
 0\le Y=2^{-N}(3^m X+P)<3\cdot3^m M,\qquad
 [Y]_{3^m M}=[2^{-N}(3^m B+P)]_{3^m M}.
$$
Indeed $P/2^N\le\frac12\sum_{i=1}^m3^{m-i}$.
The range given $m$ and the initial entropy give the
upper bound $C_N+o(N)$. Intervals from $i$ onward in $L$
order require at most a carry each once given
$\lfloor Y/2^{\max(0,\lfloor L_i\rfloor)}\rfloor$. The
entropy of this integer is at most $(D_N-L_i)_++o(N)$
when $L_i\ge0$ by the range given $m$. For $L_i<0$ use
the bound on $Y$ itself. Together with the individual
lengths these give all upper bounds.

For a lower bound pass to any subsequence on which the
normalized target in (1) has a limit. If it is positive,
fix $q>0$ strictly less than that limit. Use $\delta>0$
such that eventually
$$
 q<h,\qquad
 \min\left\{D_N,\sum_i t_i,
      \min_i\left(\sum_{\ell<i}t_\ell+(D_N-L_i)_+\right)\right\}
       \ge(q+\delta)N.                                      \tag{2}
$$
In particular $q<1$. Replace $Y$ by $[2^{-N}P]_{3^m M}$
in the observations at cost $O_k(\log(2N))$ by giving
$m$, two lift bits, one wrap and the carries. This observation
of $P$ has bounded ambiguity under translation, since the
change modulo $3^mM$ is known and the same wrap and carry
bounds apply.

Use [[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_proof|L13839]] (2) with
$A=\max(1,a)$ and $\lambda=q/A$. Index $K$ nearly equal
blocks in reverse order. Use lengths $d_l$, counts $m_l$,
partial sums $s_l,n_l$ of these lengths and counts,
$s_0=n_0=0$. Write $F$ for the blocks replaced by zero,
each independently with probability $\gamma=1-q/A$.
For $l\notin F$ use independent uniform integers $B_l$
in $[0,3^{m_l})$ if $a\ge1$, or $[0,2^{d_l})$ otherwise.
Set $B_l=0$ on $F$. The integer under observation becomes
$$
 y=\left[\sum_{l=1}^K 2^{-s_l}3^{n_{l-1}} B_l\right]_{3^m M}.
                                                               \tag{3}
$$
Interpret denominators as modular inverses within brackets.
The expected entropy of the digit list given counts and
$F$ is $qN+o_K(N)$, where $o_K$ takes $N$ to infinity
for fixed $K$.

Fix small $\eta>0$. Outside probability
$o_K(1)+O(1/(K\eta^2))$ we have $\theta n_l=a s_l+o_K(N)$
at every cut and the total length of zero blocks differs
from $\gamma$ times length by at most $\eta N$ at every
cut from either end. Use the prefix estimate above with
a slowly decreasing tolerance and the maximal inequality
for the centered independent choices weighted by $d_l$.
We bound the number of lists giving one observation vector
on these good counts and choices.

## 2. Two tools for comparing lists

Attach a rational coordinate to each of a fixed number of
intervals $[l_i,r_i]$, allowing length zero. In a rational
subspace on which each coordinate form is nonzero, choose
a basis $Q$ greedily by increasing left endpoint and a
basis $P$ by decreasing right endpoint. Include a form just
when it increases the span. With arbitrary tie orders,
$$
 \sum_{i\in P} r_i-\sum_{i\in Q} l_i
      \ge \left|\bigcup_i[l_i,r_i]\right|.                    \tag{4}
$$
Indeed for almost every $t$ take the forms with $l_i<t$ and
those with $r_i>t$. The two spans together generate the
dual, and inside the union they share a nonzero form.
Their ranks count the respective selected forms. Integrate
the sum of the ranks less the dimension over an interval
containing all endpoints.

We will bound the product of absolute values of a basis of
forms at each of infinity, two and the fixed odd primes.
Use $|p|_p=p^{-1}$. Whenever a claimed inequality fails on
an infinite sequence, pass to a subsequence with the same
coordinate indices and orderings. Choose a rational subspace
of least dimension containing infinitely many of these vectors
and restrict to it. The coordinates used will be nonzero at
each vector. All bases are fixed there. Our vectors are rational
with denominators cleared by a common integer supported on
these primes and two, with the resulting integer coordinates
bounded by $2^{O(N)}$. Use a fixed selection of coordinate
forms as parameters on the subspace. Clearing denominators
does not change the product, by cancellation across the places.
An upper bound $2^{-cN}$ for fixed $c>0$ contradicts minimality
by the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Indeed the product is at most a fixed negative power of the
integer sup norm. In dimension one the product formula suffices.
We always keep $K,k$ fixed during this argument.

## 3. Distinct full residues

Compare two lists in (3) with $D=y-y'\ne0$. Put
$b=\log|D|\le D_N+o_K(N)$, $w=|a-1|$ and write
$\Delta_l=2^{-s_l}3^{n_{l-1}}(B_l-B'_l)$. For a subset
$I$ of the zero blocks consider the coordinates
$$
 D,\qquad
 z_l=D-\sum_{v<l}\Delta_v\in 2^{-s_{l-1}}3^{n_l}\mathbb Z
                 \quad(l\in I).                              \tag{5}
$$
The earlier terms give the denominator and the remaining
terms give divisibility, using $B_l=B_l'=0$. We may also
append
$$
 z_*=D-\sum_{v\le K}\Delta_v\in 2^{-N}3^m M\mathbb Z .
$$
Give $D$ the zero interval at zero, $z_l$ the interval
$[s_{l-1},s_l]$ and $z_*$ the zero interval at $N$.
Write $\ell=\sum_{l\in I}d_l$. Let $R_*=R$ when $z_*$
is included and zero otherwise.

If the two observations agree for indices in a set $J$
with $L_i\le b-\eta N$, adjoin initial coordinates
$$
 Z_i=D-u_i^{-1}([u_i y]_{2^{j_i}}-[u_i y']_{2^{j_i}})
           \in 2^{j_i+t_i}u_i^{-1}\mathbb Z,\qquad i\in J .
$$
They have $|Z_i-D|<2^{L_i}$, so are nonzero. Use intervals
of zero length at zero for them in (5). Put $T_J=\sum_{i\in J}t_i$.
We claim, whenever all included $z$ coordinates are nonzero,
$$
 A\ell+R_*+T_J
       \le b+(1-a)_+N+\eta N                                \tag{6}
$$
for sufficiently large $N$ at fixed $K,k,\eta$.
Here $J$ may be empty.

At two choose the early basis $Q$ of (4), starting with the
$Z_i$ in decreasing order of $j_i+t_i$, then $D$, then the
$z$ coordinates in forward order of their intervals. At all
odd primes choose the late basis $P$ starting with $z_*$ if
present, then the other $z$ coordinates in reverse order,
then $D$, then $Z_i$ in increasing order of $j_i$. Write
$Q_z,P_z$ for the selected $z$ coordinates and $Q_Z,P_Z$
for the selected $Z$ coordinates. With $l_v,r_v$ the endpoints
for each $z_v$, put
$$
 S_Q=\sum_{v\in Q_z}l_v,\qquad S_P=\sum_{v\in P_z}r_v .
$$
By (4), $S_P-S_Q\ge\ell$. For a second application of (4)
restrict to the span of $D$ and the $Z_i$ and now give $Z_i$
the intervals $[j_i,j_i+t_i]$. For the early basis take $D$
first, then the $Z_i$ in increasing order of $j_i$. Call the
selected indices $E$. Use the same tie order as for $P$, so
$P_Z\subseteq E$ by inclusion of preceding spans. The late
basis takes precisely $Q_Z$ and possibly $D$. Disjointness
gives
$$
 \sum_{i\in Q_Z}(j_i+t_i)-\sum_{i\in E}j_i\ge T_J.             \tag{7}
$$

The log product costs at two and at all odd primes together
are respectively at most
$$
 S_Q-\sum_{i\in Q_Z}(j_i+t_i),\qquad
 -a S_P-R_*+\sum_{i\in P_Z}\log u_i+o_K(N).
$$
In particular $z_*$ gives the full gain $R$ even when it
depends on other forms, since it is chosen first.

For $a\ge1$ each $|\Delta_l|\le 2^{-s_l}3^{n_l}$.
At infinity use $D$, the forms $Z_i-D$ for $i\in E$
and $z_v-D$ for $v\in Q_z$. They form a basis by the
initial span used by $Q$. The log cost is at most
$$
 b+\sum_{i\in E}L_i+w S_Q+o_K(N),
$$
since the last sum of differences for $z_v-D$ ends at
$l_v$. For $a<1$ each $|\Delta_l|\le 2^{-s_{l-1}}3^{n_{l-1}}$.
Use the members of $P$ among $D$ and the $z$ coordinates
in chronological order of their intervals. Take the first
and then successive differences. This nonempty list spans
$D$ since $P$ considers $D$ before the $Z_i$. Complete it
by $Z_i-D$ for $i\in P_Z$. The log cost is at most
$$
 b+\sum_{i\in P_Z} L_i-w S_P+wN+o_K(N).
$$
Indeed the first member is bounded by $2^{b+o_K(N)}$.
After any selected $z_v$, the next difference uses terms
starting no earlier than $r_v$ because its own block is zero.
This saves $w r_v$ except for the last member, for which
$wN$ covers the omission.

In both cases the real and odd costs from $Z_i$ total at
most $\sum_{i\in E}j_i$. Using (7), then (4), bounds the
log product by
$$
 b+(1-a)_+N-A\ell-R_*-T_J+o_K(N).
$$
A violation of (6) contradicts Section 2. Clearing by
$2^N\prod_{i\in J}u_i$ suffices. The real bounds, $b\le
D_N+o_K(N)$ and the fixed number of multipliers give the
required exponential height even if some $t_i$ are very large.
All varying powers occur in coordinates, never in the forms.

## 4. Diameter of full residues in one observation

Assume $b\ge2\eta N$. If $a>1$ and $b\le wN+\eta N$,
apply (6) without $z_*$ or any $Z_i$, retaining just the
zero blocks with $w s_{l-1}\le b-\eta N$. The real bound
in Section 3 makes these $z_l$ nonzero. The cut estimates
and (6) give
$$
 \gamma (b-\eta N)/w-\eta N\le\ell\le(b+\eta N)/a.
$$
Indeed the selected left endpoints cover every zero block
up to the indicated point, including a possible straddling
block. Since $a\gamma-w=1-q>0$, we have $b=O_{p,q}(\eta N)$.

In every other case all $z$ coordinates, including $z_*$,
are nonzero. This follows by the bounds on $\Delta_l$,
whose absolute sum is at most $2^{(a-1)_+N+o_K(N)}$.
Use all zero blocks, append $z_*$, and take precisely the
indices with $L_i\le b-\eta N$ for $J$. On one observation
fiber (6) and $\ell\ge\gamma N-\eta N$ give
$$
 b\ge D_N-qN+T_J-(A+1)\eta N .                                \tag{8}
$$
If all indices qualify, (2) contradicts $b\le D_N+o_K(N)$
for small $\eta$. Otherwise take the first omitted index
$i$ in $L$ order. Then $b<L_i+\eta N$ and
$T_J+(D_N-L_i)_+\ge(q+\delta)N$. For $L_i\le D_N$ this
contradicts (8), and for $L_i>D_N$ the contradiction is as
when all indices qualify. Thus the diameter within one
observation is at most $2^{O_{p,q}(\eta N)}$.

## 5. Lists giving exactly the same full residue

When $a\ge1$, read successive blocks of trits in (3).
Subtract the known contribution and divide out its power
of three after reading each digit block. The coefficients
left in that block are units at three, so this recovers
the whole list.

Suppose $a<1$, so $w=1-a>0$. Reindex in forward order.
Write $t_l',n_l'$ for the new partial lengths and counts
and $B_l'$ for the digit in that order, with initial partial
sums zero. Use
$$
 U=\sum_{l=1}^K 2^{t_{l-1}'}3^{-n_l'} B_l',
 \qquad v=[-U/M]_{2^N}.
$$
Thus $3^m U$ is the integer numerator before multiplication
by $2^{-N}$ in (3). Reading $v$ in successive binary blocks
determines the list, since the remaining coefficients are
odd units after division by the corresponding power of two.
Also $0\le U\le2^{wN+o_K(N)}$.

On a full tie the difference $\Delta U$ is a multiple of
$M$ in the ordinary integers. The residues $v$ therefore
lie in at most two intervals of length $2^{wN-R+o_K(N)}$,
by reducing a real interval of integer shifts modulo $2^N$.
For a distinct pair in one interval write $D'=\Delta v$,
$b'=\log|D'|\le wN-R+o_K(N)$. Assume $b'\ge2\eta N$.
Use $D'$ and at each zero block with
$w t_{l-1}'\le b'+R-\eta N$ use
$$
 z_l'=D'+\Delta U_l/M
       \in 2^{t_l'}(M3^{n_{l-1}'})^{-1}\mathbb Z ,
$$
where $U_l$ sums through block $l$. The congruence follows
from the tail of $U$ and the denominator from the prefix.
The real correction has size at most
$2^{w t_{l-1}'-R+o_K(N)}$, so these coordinates are nonzero.

Apply (4) on the retained intervals $[t_{l-1}',t_l']$,
with $D'$ at zero. Take the early basis at every odd prime
beginning with $D'$ and the late one at two. At infinity
use $D'$ and the differences from it of the remaining early
members. Each selected positive index costs at most
$R+a t_{l-1}'+o_K(N)$ at the odd primes and
$w t_{l-1}'-R+o_K(N)$ at infinity. These sum to
$t_{l-1}'+o_K(N)$. At two the late members save their
right endpoints. Clearing by $M3^N$, Section 2 thus bounds
the retained length by $b'+\eta N$. From the forward cut
condition,
$$
 \gamma \min\{N,(b'+R-\eta N)/w\}-\eta N\le b'+\eta N .
$$
If the minimum is $N$, this contradicts
$\gamma N-(wN-R)=D_N-qN\ge\delta N$ for small $\eta$.
Otherwise
$$
 (\gamma-w)b'+\gamma R\le(\gamma+2w)\eta N .
$$
If $\gamma>w$ this gives $b'=O_{p,q}(\eta N)$. If
$\gamma\le w$, its left side is at least
$(\gamma-w)(wN-R)+\gamma R-o_K(N)=w(D_N-qN)-o_K(N)$,
again impossible for small $\eta$. Thus the diameter in
each of the two intervals and the binary reading bound the
number of lists for each full tie by $2^{O_{p,q}(\eta N)+1}$.

## 6. Averaging

Combine the last two sections. At good counts and choices
the conditional entropy of the list given its observations
is $O_{p,q}(\eta N)+O(1)$. On the exceptional set use the
$O(N)$ capacity of the list. Applying the replacement
inequality from Section 1 gives
$$
 H((F_i(Y))_i)\ge qN-O_{p,q}(\eta N)
                     -O(N/(K\eta^2))-o_K(N).
$$
Send $N$ to infinity before $K$, then $\eta$ to zero
and $q$ up to the normalized target. This proves (1).
