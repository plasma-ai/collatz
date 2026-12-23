---
name: theory/models_computation/tao_power_rate/L14377_rank_after_permuting_departure_bits/_proof
desc: |
  A product of permutation groups forces large eigenspaces on
  the part with mean zero in every block. Two progression
  estimates remove each block mean even after conditioning
  on an event of inverse polynomial probability.
tags: []
sources: []
created: 2026-12-23T00:41:48Z
updated: 2026-12-23T00:46:00Z
---

# theory/models_computation/tao_power_rate/L14377_rank_after_permuting_departure_bits/_proof

***

For [[theory/models_computation/tao_power_rate/L14377_rank_after_permuting_departure_bits/_index|L14377]]
we first prove the finite estimate. The only arithmetic inputs
enter in Sections 3 to 5. Logs with subscript two are binary.

## 1. Dimension on a fixed count slice

Use the product $H$ of the permutation groups of the chosen
blocks. Each $P_i$ is an orthogonal projection, since the event
and the uniform law on it are invariant under $H$. The projections
commute. Thus $P$ projects onto the common kernel of the $P_i$,
and $I-P\le\sum_i P_i$ by simultaneous diagonalization.

Every nonzero $H$-invariant subspace of the range of $P$ has
dimension at least $D$. To see this, restrict it to fixed bits
outside the blocks and fixed counts in all blocks where the image
is nonzero. This slice lies entirely in $E$. Restriction commutes
with $H$ and each $P_i$. It suffices to bound the dimension of
the image, even when the same representation occurs on many
different slices.

For one block of length $n$ complement the bits if necessary so
its count $l$ is at most $n/2$. Identify the words with $l$-subsets
of an $n$-element set. With counting measure at each level, let
$U_j$ take a function on $j$-subsets to its sum over the $j$-subsets
of each $(j+1)$-subset. Then
$$
 U_j^*U_j-U_{j-1}U_{j-1}^*=(n-2j)I
$$
with the second term zero at $j=0$. On the diagonal the two counts
are $n-j$ and $j$. Off the diagonal both entries are one if the
two sets differ by a single exchange and zero otherwise.
Thus $U_j$ is injective for $j<n/2$.

Lifting from levels $0,\ldots,l$ to level $l$ by successive $U_j$
gives nested invariant spaces, ending with the whole space.
Their successive orthogonal differences, starting with the
constants, have dimensions
$$
 b(n,j)=\binom nj-\binom n{j-1},\qquad 0\le j\le l,
$$
where $\binom n{-1}=0$. The orthogonal projections onto them
span the matrices commuting with all permutations. Indeed these
$l+1$ projections are linearly independent. Such a matrix is
constant on each orbit of ordered pairs of $l$-subsets, and
intersection sizes $0,\ldots,l$ give exactly $l+1$ orbits.

For several blocks the orbit counts multiply, and the tensor
products of the projections give the same number of independent
commuting matrices. The orthogonal projector onto the invariant
image commutes with $H$, so it is a sum of some of these tensor
projections. Its coefficients are zero or one by idempotence.
Every chosen tensor has $j\ge1$ in every block since each $P_i$
annihilates the image.

For $n\ge5$ and $1\le j\le n/2$, $b(n,j)\ge n-1$.
There is equality at $j=1$. At the even middle $n=2j$,
$b(2j,j)=\binom{2j}j/(j+1)$ starts at $5$ for $j=3$ and
increases by a factor $2(2j+1)/(j+2)\ge2$. For the other
indices use $b(n,j)=b(n-1,j)+b(n-1,j-1)$ inductively,
starting with $b(5,2)=5$. This proves the product lower bound.

## 2. Trace captured by a subspace

First take rows indexed by $H$. Their second moment operator
$K_H$ commutes with the group action by uniformity. In particular
it commutes with $P$. Since $P$ also commutes with the group, the
traces on the ranges of $I-P$ and $P$ are $L$ and $V-L$.
Each nonzero eigenspace in the latter range is invariant.
Section 1 bounds its eigenvalue by $(V-L)/D$. Thus the trace
captured by any orthogonal projection of rank at most $h$ is
at most
$$
 L+\min(1,h/D)(V-L).
$$
The top $h$ eigenvalues give the maximum captured trace, as
seen in an orthonormal eigenbasis. For the full prefix group,
partition the permutations into cosets $Hg$. Each coset gives
a conjugate of $K_H$ by a permutation of the columns. Every
conjugate satisfies the same bound against each fixed projection,
so averaging proves (1).

For a matrix of rank at most $h$, all rows lie in a single
subspace of dimension at most $h$. Projecting each true row
onto that subspace minimizes the error there. Thus (1) gives
squared error at least $(1-h/D)_+(V-L)$ for the centered rows.
For the product group on the fair cube with at least one block,
take $F$ to be the product over blocks of first bit minus
second bit. Each factor has mean zero and its translates lie
in the $(n_i-1)$-dimensional space of linear contrasts. Thus
$L=0$ and the row span has dimension at most $D$. The eigenvalue
bound forces exactly $D$ equal positive eigenvalues, giving
equality in (1).

## 3. Removing the congruence from an initial word

Use the finite-place rational Subspace Theorem as in L13794.
Write $J_a$ for the number of odd departures before date $a$,
$\theta=\log_2 3$ and $\gamma=1-\theta/2$.
The first $a$ departure bits specify one class modulo $2^a$.
In fact adding $2^a$ preserves those bits and adds $3^{J_a}$
to the site at date $a$, flipping the next bit. This proves
the assertion by induction starting at $a=0$.

For the representative in $[1,2^a]$, the site at $a$ lies in
$[1,3^{J_a}]$. To extend a word, choosing either lift places
the site at $a$ in $[1,2\cdot3^{J_a}]$. An even site then
halves to at most $3^{J_a}$ and an odd one goes to at most
$3^{J_a+1}$. The induction starts at the representative one.

Fix an integer $k>A$ and a real $M>B+2$. Choose $k$ disjoint
blocks $[d,b)$ from right to left. Start with $v'=v$, take
$b=\lfloor v'r\rfloor$, $d=\lfloor ur\rfloor$ for a small
fixed $0<u<v'/2$, then use $u$ for the next $v'$. For each
choice put $c=v'/4$. With $\delta=\delta(M,c)$ from
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]],
require $\theta u<\delta(1-u)$. All block lengths are thus
positive fixed fractions of $r$ up to rounding.

For one such block, first work under the unconditioned fair
word law. Observe $O$ consisting of the bits before $d$, the
count in $[d,b)$ and all bits from $b$ on. Given the first
$d$ bits with count $j$, the state $Y$ at $d$ is uniform in
one class modulo $q=3^j$ in $[1,X]$, where $X=q2^{r-d}$.
This follows from the representative bound and the spacing
$3^j$ just proved. Set aside $j<d/3$ at total probability
at most $(2^{1/3}3/4)^d$ by averaging $2^{-j}$.

Replace $Y$ by a uniform integer through $X$ with no
congruence. We have $q\le X^\delta$ and $b-d\ge c\log_2 X$
for large $r$, since $r-d\le\log_2 X\le\theta r<2r$.
Thus L13897 (1) for step one and duration $b-d$ changes the
joint law of the block count and the state at $b$ by
$O(r^{-M})$ in summed absolute mass. These data and the
initial bits give $O$ and the whole future from $b$. Both
experiments have exactly the same law of $O$ since the
remaining $r-d$ bits are fair in each.

For a component union the label can be read from date $r$.
For the target test use just dates $r$ through $256r$ in
the comparison. The cost of ignoring early visits in the
original sample is exponentially small before conditioning.
A visit by $d$ requires $x(w)\le z2^d$. A visit from $d$
through $r$ requires $Y\le z2^{r-d}$ since $T y\ge y/2$.
This has probability at most
$z/q+2^{-(r-d)}$ on the original class and at most $z/q$
after replacement. Here $j\ge d/3$. This accounts also
for visits strictly between the end of the block and $r$.

## 4. A uniform estimate after the block

In the replacement experiment fix all $r-d$ remaining bits
with count $l$. By the same representative argument the
state at $r$ is uniform in one class modulo $3^l$ through
$X'=q3^l$. Since $j\ge d/3$ and $j+l\le r$, we have
$3^l\le (X')^\beta$ for a fixed $\beta<1$ and
$\log_2 X'\gg r$. All comparisons below are uniform in
these words.

For a component union the density $p$ exists by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]].
For eventual visits to $z$ use
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817 for the singleton target]].
From a uniform integer through $X'$ the first site in
$\{z\}\cup D_0$, where
$$
 D_0=\{y:2^{a/128}T^a y\ge y\text{ for all }a\ge0\},
$$
has a limiting probability law in total variation. Eventual
visitation is read from that site, proving existence of $p$.
The eventual indicator is invariant except possibly at $z$.
Consequently the final mean comparison of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
on $(0,X']$ gives mean $p+o(1)$ on the class for either label.

It remains to bound finite first visits more than $255r$
steps after $r$. Such a visit requires that at date $11r$
the remaining first visit time be finite and greater than
$245r$. Apply L13794 (1) with prime set $\{3\}$ and margin
$\eta=1$ to the state after $10r$ more steps from date $r$.
Indeed
$$
 \frac{\log_2 3^l}{\gamma}+\log_2 X'
 \le (\theta/\gamma+\theta)r<10r
$$
by $3^5<2^8$. Thus we may bound the last event, up to
$o(1)$, starting the same $10r$ steps uniformly through $X'$.

That unrestricted path visits $\{z\}\cup D_0$ by
$128\log_2 X'<205r$. Indeed at a minimizing date $a$ of
$2^{a/128}T^a x$ the state lies in $D_0$ and $2^{a/128}\le x$.
By tightness the first site in $\{z\}\cup D_0$ lies in a fixed
finite set except for arbitrarily small probability. From a fixed site,
all finite waiting times to $z$ along its path are bounded.
Before a first visit they are bounded by its date, and if
there is a second visit then $z$ is periodic. Hence from
the state after $10r$ steps a finite wait is at most $205r$
plus a constant on that finite set, whether the first site
was reached before or after $10r$. This proves the required
$o(1)$ without assuming that visiting $z$ is permanent.

## 5. Conditioning and approximation

In the original fair law let $a(O)$ be the conditional mean
of $f$. In the replacement use the conditional mean $a'(O)$
of the test read from date $r$. Section 3 bounds
$\mathbb E|a(O)-a'(O)|$ by $O(r^{-M})$ because the observation
marginals coincide. Section 4 gives $a'(O)=p+o(1)$ uniformly
on $j\ge d/3$ by averaging over the remaining bits compatible
with $O$. The excluded prefixes have exponentially small mass.

Every allowed $E$ is read from $O$. Conditioning therefore gives
$$
 \mathbb E[|a(O)-p|\mid E]\le O(r^{B-M})+o(1).
$$
Only the integrated errors are divided by the probability
of $E$. Thus $\mathbb E_w f=p+o(1)$, and the block average
of $F=f-\mathbb E_w f$ is $a(O)-\mathbb E_w f$. Its squared
norm is $o(1)$ by boundedness. This holds for each of the
fixed $k$ blocks, so $L=o(1)$ and $D\gg r^k$. Applying (1)
at $h+1$ proves the eigenvalue conclusion in (2).

The centered squared norm tends to $p(1-p)$. Subtracting the
constant mean from any rank $h$ approximation to the raw
matrix increases rank by at most one. The centered lower
bound at $h+1$ and the constant approximation give (2).

Finally [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782 at precision zero]]
gives positive lower density of visitors to each fixed odd
target prime to three, since its odd return visits are
shortcut visits. The paths from $5$ and $85$ go first to
$8$ and $128$, respectively, then follow powers of two to
one. Neither visits the other, so their visitor sets are
disjoint. Both have positive density, giving $0<p<1$ at $5$.
For $z=1$ the visitor density is positive as well. Any path
missing one contains an odd site prime to three, obtained by
taking an odd return after the first odd site. Its visitors
also miss one and have positive lower density. Thus $p=1$
at target one exactly under full convergence.
