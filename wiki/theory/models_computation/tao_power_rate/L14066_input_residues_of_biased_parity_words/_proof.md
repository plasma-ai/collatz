---
name: theory/models_computation/tao_power_rate/L14066_input_residues_of_biased_parity_words/_proof
desc: |
  Select separated blocks before reading their bits. Use adjacent swaps for fixed moduli.
tags: []
sources: []
created: 2026-12-17T17:32:18Z
updated: 2026-12-17T17:32:18Z
---

# theory/models_computation/tao_power_rate/L14066_input_residues_of_biased_parity_words/_proof

[[theory/models_computation/tao_power_rate/L14066_input_residues_of_biased_parity_words/_index|..]]

***

Let $J_i$ count the ones before date $i$. For a word of length
$n$ with ones at $s_1<\cdots<s_l$, its numerator is
$P=\sum_{i=1}^l 2^{s_i}3^{l-i}$. Iterating gives
$2^n T^n x=3^l x+P$. Each word occurs in exactly one residue
class modulo $2^n$. Indeed adding $2^i$ preserves the first $i$
bits and changes the next parity by the odd factor $3^{J_i}$.
Thus $x=[-3^{-l}P]_{2^n}$.

The two small-set formulations agree. An entropy deficit proportional to $g$ gives
a positive conditional mass on atoms each of size at least
$2^{-(1-\delta)g}$ for some fixed $\delta>0$, by Markov's inequality
on the self information. Conversely an event supported on such a
small set has restricted entropy.

## Normalizations

Use the [[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|ballot bounds in L14061 through (2a)]].
Put $p=\alpha$ and use product probabilities until dividing by the
conditioning probability. Let $S_0=0,S_i=Y_i$ and $B$ denote survival
through $m$. For an attainable $0\le z\le C\sqrt m$,
$$
 \Pr(B,S_m=z)\gg_C (1+z)m^{-3/2},\qquad
 \Pr(B)\gg m^{-1/2}.
$$
Indeed the binomial mass at $S_m=z$ is $\gg_C m^{-1/2}$ by Stirling.
Fix any word at this endpoint and write $s=\min_{0\le i\le m}S_i$.
For $z>0$ and $s\le u<s+z$, take the last $i$ with $S_i\le u$.
Then $i<m$, and cutting at $i$ gives a good rotation. Before wrapping
the later heights exceed $S_i$, and after wrapping the increments
from the cut are at least $z+s-S_i>0$. Each index accounts for at
most $\theta-1$ length of thresholds since $S_i\le u<S_{i+1}$.
There are at least $z/(\theta-1)$ good cut indices and always at
least one by cutting at a minimum. Uniform random rotation preserves
the conditional law at fixed count, even for words with coincident rotations.
Averaging over cuts gives the first estimate. Summing it for
$\sqrt m\le z\le 2\sqrt m$ gives the second.

## A deterministic choice of blocks

Fix $0<\epsilon<1/4$, an integer $K\ge1$, $a=\max(1,p\theta)$,
and $d=\lfloor g/a\rfloor$. Use $K$ disjoint ranges $[j_0,j_1]$ for the distance $j$ from
the beginning of a block to the right end of the entire word.
Take $j_1$ a fixed positive fraction of $m$, $j_0=\lfloor j_1/3\rfloor$,
with the largest $j_1\le pm/4$, and successive upper endpoints
smaller by a factor of five. All gaps between ranges exceed $2d$
eventually. In each range test $j=j_1,j_1-D,\ldots\ge j_0$ for
$D=\lfloor\epsilon g/4\rfloor$. Increase $j_0$ by less than $D$ to the last grid point. Read from left to right.
Test the block $[n-j,n-j+d)$ just before observing it.
At that time $J_{n-j}$ is known. Stop in each range at the
first $j$ **without** a solution for any integer
$b\in[0,d]$ with $|b-pd|\le\epsilon g/8$, with $E_j=J_{n-j}+b$, to
$$
 0<t_j\le2^{(1-\epsilon)g},\quad
 0<|c_j|\le2^{j-(1+\epsilon)g},\quad
 t_j\equiv M c_j 3^{E_j}\pmod{2^j}.                       \tag{1}
$$

For every sufficiently long word with total count at least $pm/2$,
each range has a stop. Otherwise on a whole range take one relation
per test. With $|E_j-E_{j+D}|\le D+\epsilon g/4$, write $b_*=E_j-E_{j+D}$. The two integers
$$
 t_j c_{j+D}3^{(-b_*)_+},\qquad t_{j+D}c_j3^{(b_*)_+}
$$
agree modulo $2^j$ by cancellation of odd factors. They have size
at most $2^{j-2\epsilon g+\theta(D+\epsilon g/4)}$ and hence are equal. Thus
$t_j/(M c_j3^{E_j})$ is constant on the grid. At the smallest grid point set
$u=t_{j_0}$, $v=M c_{j_0}3^{E_{j_0}}$. Cross multiplication at
the largest grid point shows $2^{j_1-O(g)}\mid u-v$, because its $t_j$ has
at most $g$ factors of two. Use the rational Subspace Theorem at
infinity and three with the two coordinates and at two with the
first coordinate and the difference. On $(u,v)$ the product of the
six absolute values is at most
$$
 |u|\, M |c_{j_0}| 2^{-j_1+O(g)}
 \le 2^{j_0-j_1+O(g)} .
$$
The height is at most $2^{O(n)}$ and $j_1-j_0\gg n$ for each
fixed range. If primitive coordinates are needed, dividing by the
gcd does not increase this product. The ratios $|v/u|$ diverge
since $E_{j_0}\ge pm/4-O(g)$. Finitely many rational lines cannot
contain such a sequence. This proves the assertion.

## The two sampling points that need care

The selected blocks must have typical counts. Also, giving their
locations, counts and other bits must leave enough randomness
inside. The following arguments avoid a union over $n$ positions.

In each range use the last test as a fallback if necessary.
This is a bounded forward stopping time before the chosen block.
For product bits the next $d$ bits have product law. A fallback
without a successful test costs $2^{-\Omega(m)}$ by the total
count bound. For either positive walk the prefix condition gives
the required total count automatically.

For the positive walk, an event of fresh block probability $q$
under product bits has conditional probability at most $O_C((1+d)q)$
at the stop under either conditioned law. Work first with the
unconditioned walk, killed when negative. From height $y$ at
the stop, the remaining continuation after a successful fresh
block test costs at most $O((1+y+d)/\sqrt m)$ for survival,
or $O((1+y+d)(1+z)m^{-3/2})$ for pinned survival, since at
least a fixed fraction of $m$ steps remains. These are the ballot
upper bounds used in L14061. The weight $1+y$, set to zero on
killing, is a nonnegative supermartingale. A downward step has
size one and the unrestricted mean increment is zero. Its expected
weight at the stop is at most one. Multiply by $q$, average and
divide by the survival lower bound $\gg1/\sqrt m$ or the pinned
lower bound $\gg_C(1+z)m^{-3/2}$.

Binomial tails now give the desired proportions within any fixed
tolerance except at probability $2^{-\Omega(g)}$. In particular,
with this exception the actual $E_j=J_{n-j+d}$ at each selected
block admits no relation (1).

For every law, condition on the chosen positions, all outside
bits and the counts of the chosen blocks. Changing the interiors
while retaining these counts cannot change any of the stops.
Earlier tests in the same scan only used bits outside the current
block, even for overlapping tested positions. Other ranges see each
chosen block entirely through its count or do not see it at all.
Thus within this fiber we have uniform strings with their given
counts, restricted only by nonnegativity where required.
For a block with fixed nonnegative starting and ending heights,
at least $1/d$ of these strings stay nonnegative. Rotate each
string at a minimum partial sum, allowing the terminal sum.
The new partial sums are at least the smaller of zero and the
total increment, and there are at most $d$ preimages. Restrictions
in different blocks are independent at these counts.

## Entropy

On any chosen event of probability $2^{-o(g)}$ the counts are
$pd+o(g)$ with conditional probability tending to one by the
exponential tails above. The conditional probability of the event
within the fiber is $2^{-o(g)}$ with high conditional probability
as well, by discarding fibers of much smaller probability.
Hence in typical fibers, after imposing the event, the concatenated
$K$ blocks have relative entropy $o(g)$ from independent bits
of bias $p$. This follows from the rotation bound and the
$2^{-o(g)}$ binomial probability of each such count.

Apply [[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_proof|L13839, proof sections 3 and 4]] to these blocks.
Given the outside bits and counts, the least binary residue of the
input equals a fixed shift plus the sum of the block numerators
with coefficients $-2^{n-j}3^{-E_j}$ modulo $2^n$.
After taking the least residue, observe its residue modulo $M$.
A translation permits two wrap choices. The separated coefficients cause no change. In section 3 the
coupling records the counts in the short pieces, the differing
pieces and their locations. This determines the shift of every
selected numerator, and hence of their linear combination at known
coefficients, at entropy cost $o(g)$. Section 4 works one numerator
at a time with an arbitrary fixed integer coefficient, using the
bounded ambiguity of a shift. Take integer representatives of our
coefficients. Replace each numerator independently by a uniform
digit on $[0,3^b)$ at block count $b$ if $p\theta\ge1$, and
$[0,2^d)$ otherwise. This gives size $2^{g+o(g)}$. Use it with probability
$\lambda=H_2(p)/a$, otherwise zero. The original entropy is at least
the mean output entropy given the selection, up to $o(g)$.

Conditional on the other active digits, one active digit $U$
gives entropy at least $(1-2\epsilon)g-o(g)$. Up to a binary
wrap and fixed units this follows from
$$
        [3^{-E_j}U]_{2^j}\bmod M .
$$
A fiber of size at least $2^{2\epsilon g}$ would give points
$(u,([3^{-E_j}u]_{2^j}-c)/M)$ in a rectangle with sides
$2^{g+o(g)}$ and $2^{j-g}$, with differences in a lattice of
determinant $2^j$. A triangulation of noncollinear points using
every point has at least their number minus two triangles of
area at least $2^{j-1}$ each. The area bound forces collinearity.
A smallest horizontal gap, by monotonicity along this line,
then satisfies both bounds in (1), and the vertical gap is nonzero
since the horizontal gap is smaller than $2^j$. This contradicts
the stopping rule. The maximum atom therefore gives entropy
at least $(1-2\epsilon)g-o(g)$.

The resulting lower bound on output entropy divided by $g$ is
$(1-2\epsilon)(1-(1-\lambda)^K)-o(1)$. Conditioning on the fiber
only lowers entropy. Send $K$ to infinity and $\epsilon$ to zero.
The exponential assertion follows by contradiction along sequences.

## Characters and fixed residues

Use $s$ as zero-based date in the entire word. Switching 01 and
10 at $s,s+1$ changes the phase in turns up to sign by
$$
 \xi_s=2^{-j}[a/(M3^{J_s+1})]_{2^j},\qquad j=n-s,
$$
with a centered residue here. Indeed the affine numerator changes
by $2^s$ times the power of three from the later ones. Thus the
phase difference is known before reading the pair. It satisfies
$3^{w_s}\xi_{s+1}=2\xi_s\bmod1$, where $w_s$ is the bit at $s$.

In any fixed macroscopic subinterval of the middle quarter of
appended letters from $m/4$ to $m/2$, some $|\xi_s|\ge1/6$
whenever the first quarter has at least $pm/8$ ones, for large $m$.
Otherwise the recurrence holds over the reals across that interval.
Hence $D=M3^{J_s+1}2^j\xi_s$ is a constant integer, nonzero since
$2^j>|a|$ there. At the earliest date, $D-a$ is divisible by
$2^{j_{\max}}$. At the latest, $D$ is a multiple of $3^{J_s+1}$
of absolute value at most $M3^{J_s+1}2^{j_{\min}}$.
Apply the same three-place Subspace Theorem as in the grid argument to $(a,D)$. The product is at most
$|a|M2^{j_{\min}-j_{\max}}=2^{-\Omega(n)}$. The height is at most
$2^{O(n)}$, and $|D/a|$ diverges. Thus no infinite sequence exists.

Choose a fixed number $K$ of such intervals with macroscopic gaps
and stop at the first qualifying pair in each, falling back to
the last pair wholly inside if needed. All pairs lie in the
middle quarter. Under product bits these fresh pairs are independent
with mixed probability $2p(1-p)$. Conditional on the initial
quarter the chance of fewer than $p(1-p)K$ mixed pairs is
$\le e^{-c_p K}$, uniformly. For the unpinned positive walk require
first-quarter survival and divide by full survival, at bounded
cost. For the pinned walk require in addition reversed survival
from $z$ on the last quarter. Use the third quarter to supply
a required count at cost $O(m^{-1/2})$. The overall upper bound
before dividing is $O((1+z)m^{-3/2}e^{-c_p K})$, so division
costs a bounded factor. For positive walks the first-quarter
count bound is automatic. For product bits its failure has
exponentially small probability.

For either positive walk, reaching height below two anywhere
in the middle quarter has probability $O_C(m^{-1/2})$. At each
such date use the one-height ballot upper bound from zero and
the remaining survival or pinned upper bound from that height.
There are boundedly many possible heights per date in $[0,2)$.
Divide by the conditioning probability and sum over the dates.

Give all pair positions and counts and all other bits.
The positions are stable under flips preserving the counts.
A test just before a selected pair uses no letters of that pair.
Even if candidate pairs overlap, the rule for choosing a position
only uses the prefix before it. Later intervals see the same counts.
If all selected starting heights are at least two, every mixed pair
can be flipped freely while retaining admissibility. This condition
on selected heights is determined by the given data. Thus flips are
independently fair. Outside the discarded fibers the conditional
character average has modulus at most
$(\cos(\pi/6))^{p(1-p)K}$. Take the word length to infinity
then $K$ to infinity.

For fixed $M$, Weyl's criterion gives the uniform limit of $V$.
The wrap boundaries have measure zero. Apply the maps in the
statement on each subsequence with fixed $2^n\bmod M$ to get
the asserted joint limit.
