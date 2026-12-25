---
name: theory/models_computation/L14516_finite_partitions_for_restricted_slopes/_proof
desc: |
  Compare the forward and inverse branches on coordinate
  lines. A maximum of the potential over a box controls
  enlargement. Equal residues at two suffix minima force
  contraction on each fiber. The remaining invariant set
  admits an affine partition of bounded depth.
tags: []
sources: []
created: 2026-12-24T02:22:50Z
updated: 2026-12-24T02:22:50Z
---

# theory/models_computation/L14516_finite_partitions_for_restricted_slopes/_proof

***

The [[theory/models_computation/L14516_finite_partitions_for_restricted_slopes/_index|finite partition tests]]
use only affine tables, congruences and finite trees.

## 1. Tables and outside primes

Each letter preserves the nonnegative integers in both
directions, by the sign of the common quotient. Compute a
common affine modulus $M$ for $g,g^{-1}$ supported on $S$,
including every prime in $S$. Refine any modulus given in
the statement. Such tables follow by composition, subdividing
each class by the residue of its image at the next letter.
Each subdivision uses only factors in $S$, as do the
numerators and denominators of slopes in reduced form.
On the $M$ input classes write
$$
 g(r+Mt)=s_r+n_rt,\qquad 0\le s_r<n_r.
$$
Indeed $n_r$ is the positive integral step, and the signs
at $t=0,-1$ give the bounds. The classes $s_r(n_r)$ partition
$\mathbb Z$. All $n_r$ are supported on $S$.

Identify classes of $S$-smooth modulus with boxes in
$X=\prod_{p\in S}\mathbb Z_p$. The factor at $p$ of a class
of modulus $m$ is the ball of depth $a_p=v_p(m)$ at its
representative. The integers are dense by the Chinese
remainder theorem. The tables act by the same rational
affine formula in every coordinate of a branch, giving
inverse homeomorphisms by density. Each branch sends
a box inside it to a box, adding the valuation of the
slope to each corresponding depth. Finite box partitions
and their exact images can be checked on integers by
reducing to common moduli.

We extend the argument of
[[theory/models_computation/L14476_one_prime_class_transposition_orbits/_proof|L14476, Section 6]].
Project every block of a proposed finite partition to $X$
by dropping the factors outside $S$. This is its closure,
so the projected family is permuted. If a projection is
proper, fix a residue modulo the least common multiple of
the dropped factors meeting that original block. The
projections of just the blocks meeting this residue form
a partition by the Chinese remainder theorem. It is
nontrivial. Its images under all powers of $g$ are drawn
from the finite projected family. Since $g$ is invertible,
these images form a cycle. Their common refinement
is permuted, with each nonempty intersection a single box.

Otherwise all moduli are coprime to every prime in $S$.
For any block of modulus $b$ going to one of modulus $b'$,
every branch formula carries the first congruence into
the second. In fact the block meets every branch, and
shifting an input by $bM$ changes its image by $bn_r$.
Thus $b'\mid b$ and the inverse gives equality.

Take an outside prime $\ell$ dividing a block modulus, and
a block $c(b)$ with maximal $\ell$-exponent $e>0$. The
block containing $c+b/\ell$ has the same exponent. A
smaller one would make its modulus have gcd with $b$
dividing $b/\ell$, so the two blocks would intersect.
Modulo $\ell^e$ every branch formula takes the same
prescribed value at $c$, and likewise at $c+b/\ell$,
since each input congruence meets every branch. Subtract
at the two points. The slopes $n_r/M$ are all congruent
modulo $\ell$ to one unit $\lambda$. As $\sum_r1/n_r=1$,
reduction gives $1=\lambda^{-1}$ modulo $\ell$.
Thus $s_r-r$ is constant modulo $\ell$.

In fact the constant vanishes. Sum all integers from $0$
through $L-1$ by the image classes, where $L$ is a common
multiple of the $n_r$. Dividing by $L$ gives
$$
 (L-1)/2=\sum_r s_r/n_r+(L-M)/2,\qquad
 \sum_r(s_r/n_r-r/M)=0.
$$
Reduce the last identity modulo $\ell$, also valid for
$\ell=2$. We obtain the common constant equal to zero.
Conversely an outside prime dividing every $n_r-M$ and
$s_r-r$ gives the partition modulo that prime fixed
blockwise. Factor the gcd of these differences. If all
vanish the map is the identity. This handles the case
without a proper projection for the test on sets.

For the test requiring affinity we may start directly with
proper $S$-smooth blocks. Indeed a finite permuted affine
partition implies finite order. Each return maps a class
affinely onto itself with positive slope, hence by an
integral translation in units of the modulus. Preservation
of signs forces translation zero. Conversely, if $g^l=1$,
partition by the itinerary modulo $M$ at times $0$ through
$l-1$. Each step on a fixed itinerary is affine and each
added condition cuts out a single congruence if nonempty.
All factors are in $S$. These proper blocks are permuted
by cyclic shift and $g$ is affine on them.

## 2. One deep coordinate

Write $f$ for either direction. This section works for
any common $S$-smooth modulus $M$, even if it omits
some primes of $S$. For $p\in S$ let
$A_p=v_p(M)$, let $C_p$ be the largest absolute valuation
of slopes of both directions at $p$, and let $D_p$ be
the maximum of zero and the valuations of nonzero
differences of intercepts of parallel branches of the
same map, considering both maps. Use the threshold
$$
 H_p=1+C_p+\max(A_p,D_p).
$$
For any box image $f(B)=B'$ set $a=a_p(B)$ and $a'=a_p(B')$.
At any point of $B$, let $k$ be the valuation at $p$ of
its branch slope. Hold the other coordinates fixed and
restrict the $p$ ball to depth $\max(a,A_p)$ at that point.
Do the same for the inverse at the image. Containment gives
$$
 a'\le\max(a,A_p)+k,\qquad a\le\max(a',A_p)-k.
 \tag{1}
$$
If $a\ge H_p$, the second inequality forces $a'>A_p$.
Together they give $a'=a+k$ at every point. In particular
$k$ is constant on $B$, and $a'\ge a-C_p>D_p$.

For fixed other input coordinates the entire $p$ ball maps
onto $B'_p$. The other output coordinates thus depend
bijectively on the other input coordinates, by bijectivity
of $f:B\to B'$. Enlarge $B_p$ to its ancestor of any
depth $w$ with $A_p\le w\le a$. Each fiber keeps its branch.
Its enlarged image has depth $w+k$ and contains $B'_p$,
so all such images coincide. The enlarged box maps exactly
onto the box obtained by replacing $B'_p$ by that ancestor
of depth $w+k$. If $f$ was affine on $B$ it stays affine
on the enlargement, since no new branch meets it.

Two distinct parallel formulas cannot occur on $B$ when
$a\ge H_p$. Since $B$ is a product and $a\ge A_p$, both
branches admit the same $p$ input. Their outputs differ by
the intercept difference, of valuation at least $a'>D_p$.
In particular if the valuation at $p$ determines the slope,
$f$ is affine on $B$.

**When several slopes occur.** One can increase $H_p$
effectively so that the lines on $B$ meet at one rational
point $(u,v)$. Let $V$ bound the valuations of nonzero
slope differences, and $E$ those of nonzero differences
between first coordinates of intersections of nonparallel
lines. Take nonnegative bounds from the two finite tables.
Require $H_p>C_p+V+E$. For any pair of formulas occurring
on $B$, with distinct slopes $\alpha_i,\alpha_j$ and
intersection abscissa $u_{ij}$, a common input $z\in B_p$
gives
$$
 v_p(z-u_{ij})\ge a'-v_p(\alpha_i-\alpha_j)>E .
$$
Thus all $u_{ij}$ agree. Either $u\in B_p$, or the
constant $b=v_p(z-u)<a$ satisfies
$$
 1\le a-b\le \min_{i\ne j}v_p(\alpha_i-\alpha_j)-k .
$$

For example, swap $1(3)$ with $9(27)$, then $0(4)$ with
$1(8)$. On $0(4)$ the first swap multiplies by $9,1/9$
or $1$ according to the ternary coordinate and the second
takes $x$ to $2x+1$. The ternary map there is bijective
on $\mathbb Z_3$. For $K\ge2$, the class
$2^K(2^{K+3})$ maps to $(1+2^{K+1})(2^{K+4})$ because
the three multipliers agree modulo eight. Replacing the
input exponent $K+3$ by $K+4$ gives different binary
balls on different ternary fibers, since $9$ and $1$
differ modulo sixteen. The image cannot be a residue
class. Here $a-b=3$ attains the bound for the first
input. The algorithms need only the original $H_p$.

## 3. Heights on the two families

In case (i) take $f=g$. Every block with at least one
$a_p\ge H_p$ is affine by Section 2, since $e_p=v_p(N)>0$
for all $p\in S$. A step of slope $N^j$ adds $e_p j$
to every depth.

In case (ii) test the potential on the given modulus.
Draw an edge from each residue to every residue reached
from it, with weight $\epsilon v_q(g')$ at its source.
The inequalities say the weight plus the target potential
minus the source potential is nonnegative. They hold
for some integral potential exactly when there is no
negative cycle. Necessity follows by addition. For
sufficiency use shortest distances to a new sink reached
from each vertex at cost zero. Test both signs.

For positive sign use $f=g$ and $\psi=\phi$. For negative
sign use $f=g^{-1}$ and $\psi=-\phi$, evaluating the
original inequality at $g^{-1}x$. In either case,
after shifting the minimum to zero, we have
$$
 k_q(x)+\psi(fx)-\psi(x)\ge0,\quad
 k_q(x)=v_q(f'(x)),\quad 0\le\psi\le D.
 \tag{2}
$$
The inequalities persist on the common refined modulus
and on $X$. In particular every forward sum of $k_q$
is at least $-D$. Both types of partition are unchanged
by reversing the permutation.

**An example requiring both coordinates at $q=2$.** Apply the three
swaps below from left to right.

$$
 0(6)\leftrightarrow4(12),\qquad
 1(4)\leftrightarrow3(4),\qquad
 3(4)\leftrightarrow5(12).
$$

The first swap acts on evens. On $0(6)$ and $4(12)$
the maps are $2x+4$ and $(x-4)/2$. The other swaps
act on odds. Their product takes $1(4)$ by $3x+2$ into
itself, so has infinite order, and takes $7(12)$ by
$(x+2)/3$. The other odd branches translate by $-2$.
Modulo twelve the indicator of $0(6)$ gives (2) with
equality for $q=2$ and $f=g$.

For each $d\ge1$, take inputs congruent
to $-4$ modulo $2^{d+1}$ in each of the two even
branches displayed above. Both exist by the Chinese
remainder theorem. Both preserve the input residue modulo
$2^d$ while their valuations are opposite and nonzero.
No potential depending just on that residue works for
either sign. For the prime three do the same on $1(4)$
at $-1$ modulo $3^{d+1}$ and on $7(12)$ at $1$ modulo
$3^{d+1}$, using the fixed points of the two odd formulas.

For $q=2$ even a potential using only the ternary
coordinate fails. Fix $d\ge1$ and consider the inequalities
for $g$ modulo $3^d$. With positive sign, start at residue
$-6$ in $3(12)$, reaching $-8$, then use residue $-8$ in
$4(12)$, reaching $-6$. The two signed valuations sum to
$0-1$. With negative sign, use residue $6$ in $0(6)$,
reaching $16$, then $16$ modulo $3^{d+1}$ in $7(12)$,
reaching $6$ modulo $3^d$. The signed sum is $-1+0$.
Each input lift exists by the Chinese remainder theorem.
The lifts need only match in the ternary residue, since
that suffices to cancel the potential around either loop.
Each sum contradicts the required nonnegativity.

## 4. Bounding the second depth in case (ii)

Start with any witness on $X$. For each block put
$$
 P(B)=\max_{x\in B}\psi(x),\qquad c(B)=a_q(B)+P(B),
 \qquad Q=H_q+D .
$$
Whenever $a_q(B)\ge H_q$, (1) and (2) at a maximizer
give $c(fB)\ge c(B)$. If $c(B)>Q$, the whole cycle
therefore has $q$ depth above $H_q$ and constant $c$.
Enlarge just these blocks, decreasing their $q$ depth to
$Q-P(B)$ and keeping the $p$ factor. This subtracts the
same amount around each affected cycle, and every new
depth there is at least $H_q$. Section 2 shows that $f$
permutes the resulting family. All boxes are still proper.
The resulting $q$ depth is $\min(a_q(B),Q-P(B))\le Q$.

To check overlaps let two resulting boxes meet, with
distinct originals $B_1,B_2$. The unchanged $p$ balls
are nested, say $B_{1,p}\subseteq B_{2,p}$.
Their original $q$ balls were disjoint. At least one has
been enlarged. Both resulting $q$ depths must be at least
$H_q$, since an unchanged shallower ball meeting an
enlarged one would contain its original. Hence the
originals have the same $q$ residue modulo $q^{A_q}$.
The residues modulo $M$ on $B_1$ form a subset of those
on $B_2$, so $P(B_1)\le P(B_2)$. If the first resulting
$q$ depth were smaller than the second it would be
strictly less than $Q-P(B_2)\le Q-P(B_1)$. Thus the
first ball would be unchanged and contain the second
original, impossible. So the first resulting box lies
in the second.

The distinct maximal boxes therefore partition $X$.
They are permuted because $f$ preserves inclusion in both
directions. Affinity, when required, survives by Section 2.

## 5. Bounding gains on stretches of deep blocks

Use the given witness in (i) and the partition of Section 4
in (ii). In (i) call a block deep when some depth reaches
its $H_p$. Label it by its ancestor with all depths capped
at $H_p$. In (ii) call a block deep when $a_p\ge H_p$.
Label it by its ancestor of $p$ depth $H_p$ with unchanged
$q$ factor. Bounds on the numbers of labels are respectively
$$
 R=\prod_{p\in S}\sum_{i=0}^{H_p}p^i,\qquad
 R=p^{H_p}\sum_{i=0}^Q q^i.
$$

On a consecutive stretch of deep blocks take the height
increments to be $j$ in (i) and the change of $p$ depth
in (ii), starting at height zero. Consider two dates
of the same label such that height never goes below
its first value between them and ends strictly higher.
We show this is impossible.

In (i) enlarge the first block to its label one coordinate
at a time by Section 2. In fact every initial depth is
at least $H_p$ for its prime $p$. A smaller depth would
increase by a positive amount and change its capped value,
contrary to equality of the labels. Every
intermediate enlarged image has the depths of the
corresponding original block minus the amounts removed
at the first date. Indeed, every enlarged factor stays
at least at its threshold by the height condition, so
all branch formulas on the enlarged box are unchanged.
The resulting affine map of the segment carries the first
label into itself, strictly increasing every depth by
$e_p$ times the positive gain. Repetition keeps increasing
the depths. The original block would have images of
unbounded depth in the same finite partition.

In (ii) enlarge the first block to its label in $p$.
Again the enlarged $p$ depth stays at least $H_p$ by
the height condition. By Section 2 the segment maps the
label inside itself and permutes its $q$ coordinates
bijectively. On each fiber over one $q$ coordinate it
increases $p$ depth by the same positive gain $\delta$.
Each final $q$ coordinate has a single initial $q$
coordinate. By induction after $m$ repetitions each fiber
of the image of the original block has its original $p$
depth plus $m\delta$. These unbounded depths contradict
finiteness of the partition.

For a finite stretch take the minimum height at its last
occurrence, then the minimum on the remaining suffix at
its last occurrence, and continue through the endpoint.
These heights strictly increase by at most the largest
positive step, since the next suffix starts just after
the preceding minimum. All labels are distinct by the
preceding argument. In particular every stretch gains
at most $C_p R$ in each depth in (i), or in $p$ depth
in (ii).

## 6. A bounded witness

Set $L_p=H_p+C_p(R+1)$ for every coordinate in (i) and
for $p$ in (ii), with $L_q=Q$ in (ii). Retain all cycles
having a block that is not deep. On these cycles every
depth is at most the corresponding $L_p$. Indeed the
first deep block after a shallow one has each controlled
depth at most $H_p+C_p$ by (1), and Section 5 bounds
the gain from there. The $q$ bound in (ii) holds already.

The complement $Y$ of the retained cycles is invariant
and a union of grid cells of modulus
$F=\prod_{p\in S}p^{L_p}$. On cycles in $Y$, the depth
change in each controlled coordinate equals the sum of
the slope valuations on any segment. It is at least
$-C_p R$, by applying Section 5 to the rest of a whole
number of laps. In (ii) use (2) for $q$ instead.

Induct on the date $n$. Through date $n-1$ all points
of a grid cell in $Y$ share one itinerary, empty for
$n=0$. At date $n$ its image is a box of depths
$L_p$ plus the valuation sums along one point of that
cell. The lower bounds keep these depths at least $A_p$,
so all points take the same branch at date $n$. This
proves the induction even if the grid cell crosses
several original blocks.

At any date the images of the grid cells in $Y$, together
with the retained blocks, partition $X$ into at most $F$
boxes. Any coordinate depth $d$ in such a partition
satisfies $1+(p-1)d\le F$. Fix the other coordinates
through that box. At each level on the way to its ball
the other $p-1$ children require distinct covering balls
on the line. Hence only finitely many image partitions
of $Y$ occur. Since $f$ is bijective their sequence
returns to its initial partition. Their common refinement
is permuted, consists of boxes with the same depth bounds
and refines the original grid on $Y$. In particular all
its blocks are proper and affine. Adjoin the retained
blocks.

One may sharpen the final depth bound. On $Y$ the new
partition is affine and permuted, so a common power of
$f$ is the identity there by Section 1. In (ii) this
gives the upper bound $D$ on every sum of $k_q$ on $Y$,
by (2) on the rest of a whole number of periods. In
the controlled coordinates the upper bound $C_pR$ was
already proved in Section 5. Thus in every coordinate
the grid images have depth at most $2L_p$. Intersections
take coordinatewise maxima and preserve these bounds.

It now suffices to enumerate proper boxes of depths at
most $2L_p$ at each $p$ and test finite subsets
for disjoint cover and exact permutation, checking
affinity as well in the version that requires it.
The outside-prime test of Section 1 completes the test
on sets. All these procedures terminate.
