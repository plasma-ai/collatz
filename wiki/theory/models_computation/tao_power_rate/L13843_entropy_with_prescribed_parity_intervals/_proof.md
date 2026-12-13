---
name: theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals/_proof
desc: |
  Allocate entropy starting from the last
  parity. Exclude a minimal dependence among
  digit differences before using the final
  divisibility and the observed binary intervals.
tags: []
sources: []
created: 2026-12-13T14:27:23Z
updated: 2026-12-13T14:27:23Z
---

# theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals/_proof

[[theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals/_index|..]]

***

Use the notation of the statement. In this proof index
the input intervals **backwards** from the end of the word.
All heights and information costs are in bits.

## 1. Upper bounds

The word determines $X$ and conversely by the parity
bijection of [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_proof|L13840]] Section 1. The expected maximum
absolute deviation of a suffix count from $L_s/\theta$
is $o(N)$. Indeed a deviation above any fixed positive
fraction of $N$ has exponentially small product probability
by bounded independent increments and the union bound.
Binary data processing transfers this to probability
$o(1)$. For each suffix its entropy is $H_s+o(N)$
uniformly. The cross entropy has this value by the count
bound on each of the boundedly many intervals, and the
marginal relative entropy is $o(N)$.

Write $m=J_N(X)$. Reduce $B$ modulo $M2^N$, as that
changes $Y$ by a translation known given $m$. This costs
$O_k(\log(2N))$ bits in either direction, including at
most one carry per reading. Now $0\le Y<3\cdot3^m M$ and
$$
 Y\equiv 2^{-N}(3^m B+P)\pmod{3^m M},
$$
with $P$ the numerator of the word as in [[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_index|L13839]].
Given the suffix with count $m'$ the last $s$ steps
specify $Y$ modulo $3^{m'}$, by the affine equation on
that suffix. Thus giving $m$ and the suffix leaves at
most $R+\theta(m-m')+O(1)$ bits. Together with $H(X)$
this gives the upper bound $C_N+o(N)$. The other
bounds in (2) follow from the same range and carries
as in [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_proof|L13840]] Section 1. For example at $\ell_i\ge0$
the integer $\lfloor Y/2^{\lfloor\ell_i\rfloor}\rfloor$
specifies each reading from $i$ onward up to one carry.

## 2. Allocation with slack

Along a subsequence where the minimum for the readings,
divided by $N$, has positive limit, take $0<q<q'$ strictly
below this limit. In particular for some fixed $\delta>0$,
eventually
$$
 H_N>q'N,\qquad C_N>q'N,\qquad
 \min\left\{\sum_i t_i,\
    \min_i\left(\sum_{v<i}t_v+(D_N-\ell_i)_+\right)\right\}
    \ge(q+\delta)N.                                           \tag{3}
$$
Allocate the first $q'N$ units of reference entropy in
reverse order, allowing a partial last letter. At each
cut $s$ the amount left is
$(q'N-H_s)_+\le D_N-L_s$ by (1). Keep only a fraction
$1-\epsilon$ for some small fixed $\epsilon>0$.
Remove all allocations within $\xi N$ letters of either
end, an interval boundary or the allocation cutoff.
Choose $\epsilon$ and then $\xi>0$ so that more than $qN$
remain, possible since the number of cuts is bounded.
Scale down to total $qN$. Denote the resulting measure
on positions by $Q$. Its density is at most $1-\epsilon$
times the reference entropy density, hence at most
$1-\epsilon$ per letter.

Split the word at these cuts and buffer boundaries and
also at a mesh of size at most $N/K+1$. Use integer cuts
with bounded rounding errors and keep $K$ fixed until
the last limit. Denote by $d_l,m_l$ the lengths and
actual counts of these blocks, by $s_l,n_l$ their
cumulative lengths and counts from the end, and set
$$
 s_0=n_0=0,\quad
 \Lambda_l=\theta n_l,\quad A_l=\max(d_l,\theta m_l).
$$
Use $Q_l$ for the allocated amount in block $l$.

## 3. Independent digits

We explain the use of [[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_proof|L13839]] with different
biases. Translate out the prescribed blocks after
giving counts. As in Section 1 of [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_proof|L13840]], replacing
$Y$ by $[2^{-N}P]_{3^mM}$ in the observations costs
$O_k(\log(2N))$ bits. The observation of the numerator
has bounded ambiguity under translations, with one wrap
and one carry per reading sufficient.

On a free block of bias $p_l$ write $a_l=\theta p_l$.
Independently activate it with probability
$Q_l/(d_l\max(1,a_l))$, within the permitted range in
[[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_index|L13839]] (2). An active block supplies an independent
uniform integer $B_l$ with range size $3^{m_l}$ if
$a_l\ge1$ and $2^{d_l}$ otherwise. Give all other blocks
digit zero. For a lower bound up to $o_K(N)$ we may use
the mean entropy, conditional on the counts and these
choices, of the observations of
$$
 y=\left[\sum_l 2^{-s_l}3^{n_{l-1}}B_l\right]_{3^m M}.          \tag{4}
$$
Denominators inside the brackets are inverted modulo
the displayed odd modulus.

Indeed condition on the small piece counts in Section 3
of [[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_proof|L13839]]. On the free pieces the reference
conditional law is still the product of uniform words
at those counts, regardless of the biases. The mean
relative entropy for the coupling there is bounded by
the original $o(N)$ by the chain rule. The same mismatch
description gives the exact change of numerator since
all piece counts agree. For the resulting independent
pieces use Section 4 there one block at a time, with
its own bias and activation probability. All other
blocks supply the independent summand at that step.
There are only finitely many possible biases. Along
subsequences with converging block proportions, blocks
of length $o(N)$ can instead be given in full and
omitted at cost $o_K(N)$, including their contribution
to the allocation. Here $o_K(N)$ denotes an error
negligible relative to $N$ at fixed $K$.

Let $F$ denote the active indices. For fixed small $\eta>0$,
except with probability $o_K(1)+O(1/(K\eta^2))$ we have
at all cuts
$$
 \Lambda_l=L_{s_l}+o_K(N),\qquad
 \left|\sum_{v\le l,\ v\in F} A_v-\sum_{v\le l}Q_v\right|
                         \le\eta N+o_K(N).                   \tag{5}
$$
Use Section 1 and the maximal inequality for the independent
centered activation variables. With nominal weights
$d_v\max(1,a_v)$ the sum of variances is $O(N^2/K+N)$,
and replacing those weights by $A_v$ costs $o_K(N)$
outside a set of probability $o_K(1)$. The exact log
range $b_l$ of any active digit is at most $A_l$ and
differs by $o_K(N)$ there.

For sufficiently small $\eta$ the following inequalities
hold on (5) with a common fixed $\zeta>0$.

- The sum of active $A_l$ in a prefix containing an
  active block is at most its length minus $\zeta N$.
  The same holds on the interval from the start of one
  active block to the end of another in a different
  free interval. Use the length slack $\epsilon$ and
  the buffers, so each length here is at least
  $\xi N-O(1)$.
- From the start of any active block $l$ through
  the end in reverse order the sum of active $A_v$
  is at most $D_N-\Lambda_{l-1}-\zeta N$. Before
  scaling the remaining allocation was at most
  $D_N-L_{s_{l-1}}$. This last quantity is at least
  $\theta p_l(\xi N-O(1))$ since the free interval
  still has its end buffer. Use the scaling factor
  and the positive minimum bias.

Partition each active digit range into intervals of integer
length $\lfloor 2^{b_l-\sqrt N}\rfloor$, shortening the last
interval. Give their indices. Give the digit itself if
$b_l<\sqrt N$. This costs $O_K(\sqrt N)$ bits altogether.
We show that the readings at (4) now identify the digit
list whenever (5) holds.

## 4. Excluding a minimal dependence

Suppose two different lists with the same interval
indices give the same readings. Put $D=y-y'$ and
include all nonzero differences
$$
             x_l=2^{-s_l}3^{n_{l-1}}(B_l-B'_l).
$$
Use the $x_l$ as coordinates, also $D$ when nonzero.
In this last case set $b=\log|D|$,
$J=\{i:\ell_i\le b-\eta N\}$ and include
$$
 Z_i=D-u_i^{-1}([u_i y]_{2^{j_i}}-[u_i y']_{2^{j_i}})
           \in 2^{j_i+t_i}u_i^{-1}\mathbb Z\qquad (i\in J).
$$
These are nonzero since $|Z_i-D|<2^{\ell_i}$.

Assume counterexamples along an infinite sequence. Pass
to fixed indices and orderings and then to a rational
subspace of least dimension containing infinitely many
of these vectors. Work there with the coordinate forms.
As in [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_proof|L13840]] Section 2, a basis at each of
infinity, two and the fixed odd primes with product
$2^{-\Omega(N)}$ of absolute values is impossible.
All denominators clear by $2^N\prod_i u_i$ with resulting
coordinates of log size $O(N)$. The forms are fixed.
The same reasoning applies to the image under any fixed
selection of forms, since a proper subspace of that image
pulls back to a proper subspace. Use the product formula
in dimension one.

We claim that the $x_l$ and $D$ if present are independent
forms. Otherwise take a minimal dependent subcollection.
Omitting any member gives a basis of its span. Put $D$
first if included and order the other members by increasing
block index. Write $I$ for the digit members, $h=\min I$,
$r=\max I$. The log bounds for $x_l$ at infinity, two
and all odd places together are respectively
$$
 f_l=A_l+\Lambda_{l-1}-s_l,\qquad s_l,\qquad -\Lambda_{l-1}.
$$
For $D$ the finite bounds are zero. Omit the last member
at two and the first at every other place, including infinity.
The log product is at most
$$
 \sum_{l\in I} A_l-s_r+
 \begin{cases}
   0 & D\text{ included},\\
   \Lambda_{h-1}-f_h & D\text{ absent}.
 \end{cases}                                                  \tag{6}
$$
In particular $D$ has no real cost in (6). In the second
case $\Lambda_{h-1}-f_h\le s_{h-1}$ since $A_h\ge d_h$.
The first inequality after (5) excludes every dependence
here containing $D$ or meeting different free intervals.

In a single free interval clear the coefficients of
the relation to fixed nonzero integers $c_l$. If
$a_l\ge1$, multiply the relation by $2^N/3^{n_{h-1}}$.
Then $3^{m_h}$ divides $c_h(B_h-B'_h)$, impossible
because its nonzero absolute value is at most
$|c_h|3^{m_h}2^{-\sqrt N}$. When $a_l<1$ multiply by
$2^{s_r}$ instead. Now $2^{d_r}$ divides
$c_r(B_r-B'_r)$ and the same contradiction follows.
This proves independence.

## 5. The final divisibility and the observed intervals

If $D=0$, take the basis of all $x_l$ at two and infinity.
At the odd places replace the first member, say $x_h$,
by $\sum_l x_l$. By (4) it is divisible there by $3^mM$.
The log product is at most
$$
       \sum_{x_l\ne0}A_l+\Lambda_{h-1}-D_N+o_K(N).
$$
This contradicts the second inequality after (5).

For $D\ne0$ take the following bases of the whole span,
using greedy selection, which retains a form precisely
when it increases rank.

- At odd places take all the $x_l$ and $D-\sum_l x_l$,
  then the $Z_i$ in increasing order of $j_i$. Write
  $P_Z$ for the selected indices of $Z_i$.
- At two take the $Z_i$ in decreasing order of $j_i+t_i$,
  then $D$, then the $x_l$. Write $Q_Z,Q_x$ for the
  selected indices of the two families.
- At infinity take $D$, then $Z_i-D$ in increasing order
  of $j_i$, with selected indices $E$. Finish with the
  $x_l$ for $l\in Q_x$. This is a basis since the initial
  span before the $x_l$ agrees with that at two.

We have $P_Z\subseteq E$ by inclusion of preceding spans.
As in [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_proof|L13840]] (7), using disjointness,
$$
 \sum_{i\in Q_Z}(j_i+t_i)-\sum_{i\in E}j_i
                        \ge T_J=\sum_{i\in J}t_i.
$$
Indeed apply the two rank orders there just on the span
of $D$ and the $Z_i$. The early order starts with $D$
and uses $Z_i$ in increasing order of $j_i$. The late
order is that at two. Zero length windows may be discarded
at the outset.

The odd places give $-\theta m-R$ from $D-\sum_l x_l$
by (4). Their cost $\sum_{i\in P_Z}\log u_i$ combines
with the real cost $\sum_{i\in E}\ell_i$ to give at
most $\sum_{i\in E}j_i$. Therefore the total log product
is at most
$$
 \begin{aligned}
 b+\sum_{l\in Q_x}(A_l+\Lambda_{l-1})
    -\sum_{x_l\ne0}\Lambda_{l-1}-D_N-T_J+o_K(N)
   &\le b+qN-D_N-T_J+\eta N+o_K(N).
 \end{aligned}
$$
If all indices qualify, $T_J\ge(q+\delta)N$ while
$b\le D_N+o_K(N)$. Otherwise the first omitted index
$i$ in threshold order has $\ell_i>b-\eta N$ and
$T_J+(D_N-\ell_i)_+\ge(q+\delta)N$ by (3).
In both cases we have an exponential saving for
$2\eta<\delta$, a contradiction.

Thus the readings recover the restricted list. The list
entropy given counts and choices before giving interval
indices averages to $qN+o_K(N)$ by the activation
probabilities and the mean count estimates. It is
$O(N)$ even on bad choices. Giving the indices costs
$o_K(N)$ and the probability lost in (5) tends to zero
as $N$ and then $K$ tend to infinity at fixed $\eta$.
Together with Section 3 this proves the lower bound
at rate $q$. Let $q$ approach the limiting target.
The zero target case follows from the upper bound.
For $H(Y)$ take one sufficiently long reading with
$u=1,j=0$ to determine the site on its finite support.
