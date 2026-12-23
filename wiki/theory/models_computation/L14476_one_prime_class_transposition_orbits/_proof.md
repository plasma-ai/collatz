---
name: theory/models_computation/L14476_one_prime_class_transposition_orbits/_proof
desc: |
  A path with large net digit gain repeats a prefix at two
  suffix minima. Otherwise the group acts by a bounded table.
  A saturated prefix tree recognizes the exact integer orbit.
  Fourier coefficients distinguish two canonical supports.
tags: []
sources: []
created: 2026-12-23T04:42:04Z
updated: 2026-12-23T04:42:04Z
---

# theory/models_computation/L14476_one_prime_class_transposition_orbits/_proof

***

Use the [statement's notation](_index.md). Each generator
preserves the two half-lines since the sign test for both
entries of a swapped pair is $t\ge0$. The empty list gives
the trivial group and empty support. Otherwise all exponents
in the one-prime case are positive by disjointness.

## 1. Finite tables or an expanding substitution

Write base-$p$ words with the least significant digit first.
For a word $w$ and any signed integer $t$ put
$$
 [w]_t=\sum_{i=0}^{|w|-1}w_i p^i+p^{|w|}t.
$$
Use each generator as a pair of inverse prefix rules.
For a class $a(p^e)$ the prefix is the length-$e$ word
for $a$, padded with zeros. Each rule carries every suffix
unchanged and works for all $t$. For now allow all finite
digit words, with no end marker. Let $A$ be the maximum
exponent and $B=A p^A$.

An expansion is a derivation $u\to^*uv$ with $|u|=A$
and $|v|>0$. Its generator product $g$ sends $[u]_t$ to
$[u]_{[v]_t}$. Thus iterating $g$ iterates the affine map
$t\mapsto [v]_0+p^{|v|}t$ on the quotient. Starting at
$1$ it grows strictly, and starting at $-2$ it decreases
strictly since $[v]_0\le p^{|v|}-1$. This proves the two
infinite orbit assertions with the same $g$.

Any derivation staying at length at least $A$, starting
at length $l$ and ending at length at least $l+B$ contains an expansion after
discarding a common suffix on a subpath. Mark the initial
time if its length is a minimum over the entire path,
or otherwise start at a time attaining that minimum.
From a marked time of length $s$ below the final length,
take the position immediately following the last occurrence
of length $s$. Then take a minimum on the remaining path
including that position. The new mark is a suffix minimum
of length strictly larger than $s$ and at most $s+A$,
since one step increases length by at most $A-1$.

On such paths the marks include at least $p^A+1$ distinct
lengths. Two have the same first $A$ digits $u$.
Between them no rule touches the suffix after those $A$
digits at the earlier mark. Delete it to obtain the
expansion. In particular this argument applies to any
path gaining $B$ digits after its minimum, provided the
minimum is at least $A$.

Suppose no expansion exists. A generator word acting on
an input with $A+B$ exposed digits never drops the exposed
length to $A$. Otherwise reverse the path ending at its
first length at most $A$, padding all intermediate words
on the right with $A$ extra digits if necessary. This
would give a gain of at least $B$ with minimum at least
$A$. Likewise its exposed length never gains $B$.
Every step can therefore inspect a full prefix and an
inapplicable generator just acts as the identity. Each
group element is determined by a finite table sending
every length-$(A+B)$ input word to a word of length
less than $A+2B$, carrying the signed quotient unchanged.
There are only finitely many such tables, so $G$ is finite.

Decide between these alternatives by searching for an
expansion and enumerating group elements in parallel.
For two products equality is decidable by comparing their
tables at common input depth $A(1+\max(l_1,l_2))$, where
$l_1,l_2$ are their numbers of letters. At this depth
all intermediate prefixes suffice. Equality for every
quotient on a given input prefix means equality of the
two affine functions, tested at $t=0,1$. Close the
identity under right multiplication by the generators,
keeping only distinct products. This terminates for a
finite group. Otherwise the expansion search terminates.
The equivalences now follow since a finite group is
torsion and has finite orbits everywhere.

## 2. Exact orbit language

For $n\ge0$ use its shortest digit word $w(n)$, empty
at zero, followed by a marker $\#$. For the generator
with padded words $u,v$ representing $a,b$, use the rules
$$
 uc\longleftrightarrow vc\quad(0\le c<p),\qquad
 w(a)\#\longleftrightarrow w(b)\# .
$$
The first pair requires a nonempty quotient word, which
represents a positive quotient by shortest spelling.
The last pair handles quotient zero including any loss of
padding. All rules preserve valid spelling when applied
to valid words. By symmetry, no rule can carry an invalid
word into a valid one either.

Choose any supported $x\ge0$. Make a rooted prefix tree
of $w(x)\#$ and all rule sides. Accept at the node for
$w(x)\#$ only. Whenever a path from the root reads a
left side and ends at a node $q$, add an empty edge from
the tree node of the corresponding right side to $q$.
Allow empty edges anywhere on paths. Iterate to closure,
which takes finitely many insertions.

Every path from the root to a node reads a word equivalent
by prefix rules to its original tree label. Indeed every
empty edge joins equivalent tree labels. This holds at
insertion by the existing path invariant and the rule,
and implies the invariant by induction on paths because
equivalence permits appending a common suffix. Conversely
any accepted word beginning with a rule side remains
accepted after replacement, by the added edge to the node
after that prefix. The recognized language is therefore
exactly the orbit. Compare it with all valid words in
the support, a regular language given by the finitely
many padded prefix and zero-quotient tests above.
Determinizing by subsets and checking reachable pairs
for a disagreement in acceptance decides equality.

## 3. The unrestricted lower bound

Two canonical transpositions with the same support are
identical. To see this, write the support as the union
of two disjoint classes of moduli $m\ge n$. If it is
one class modulo $k$, both constituent classes are
contained in it. Thus $k$ divides both moduli and
$k/m+k/n=1$ forces $m=n=2k$, determining both halves.

Otherwise average the indicator times
$\exp(-2\pi i x/d)$ over a common period divisible by
$d,m,n$. A class contributes only when $d$ divides
its modulus, then its contribution is the phase of its
residue divided by its modulus. The largest $d$ with
nonzero average is $m$. Indeed at $d=m$ cancellation
could only come from equal moduli with opposite phases,
which would give a single class. Density now determines
$n$. For $n<m$ the phase at $m$ determines its residue
and the remaining class follows by subtraction. For
$n=m$ the nonzero sum of two unit vectors determines
their unordered pair since it gives their chord midpoint.

Distinct generators therefore have an infinite periodic
set of nonnegative points moved by exactly one of them.
These are degree-one vertices in the undirected orbit
graph with loops omitted. Its maximum degree is two,
so a component contains at most two such vertices.
One generator alone has infinitely many two-point orbits.
Finally use the three generators
$$
 \tau_{0(2),1(2)},\qquad \tau_{0(4),1(2)},\qquad
 \tau_{2(4),1(2)}.
$$
Contract the first generator's pairs to their indices.
The others connect $2t$ and $2t+1$ to $t$ for every
$t\ge0$, giving transitivity by repeated halving.

## 4. Finite digit words for a single permutation

Write $C(w)=\{[w]_t:t\in\mathbb Z\}$ for a cone.
A product $g$ has a finite table of prefix replacements,
with source and target lists each partitioning the digit
space. Use a positive common input depth large enough to perform
all substitutions as in Section 1. The output words form
a prefix partition because the map is bijective on integers.
Take $A$ to be the maximum of the two table depths and
set $B=A p^A$ for this value of $A$. A table with only
the empty word on either side acts identically. Otherwise
both sides have minimum depth at least one, so the gain
in either direction is at most $A-1$.

On finite words the table defines a partial bijection $P$.
It replaces a source leaf with the target leaf, leaving
the entire remaining suffix. It is undefined only at
proper prefixes of source leaves, and the inverse has the
same description using target leaves. The graph consists
of cycles, doubly infinite paths, finite paths and rays.
There are only finitely many paths with endpoints since
there are finitely many undefined words in each direction.

Follow a path from each endpoint in its available direction.
If it never stops, the words are distinct and their lengths
tend to infinity. Far enough along it, all lengths are at
least $A$. The argument of Section 1, using just this
oriented table, gives a segment
$$
 us\longmapsto uvs,\quad |u|=A,\quad |v|>0,
$$
during which $s$ is untouched. Such a segment is detectable
by finite search along the path. It repeats forever by
determinism. At each phase of the segment the words on
successive repeats are $u_i v^k s$ for a fixed $u_i$.
Thus the individual phases converge digit by digit to
$u_i v^\infty$. These sequences are periodic points of
the oriented table on infinite digits. The return replaces
$u_i$ by $u_i v$ with the rest untouched, so its affine
slope is $p^{|v|}$. The inverse has reciprocal slope.
The same description holds if the available direction was
backward. This finds all ray limits effectively.

Call a word regular here if $P$ can be followed indefinitely
in both directions. Its extensions are regular. The cones
of the shortest regular words, meaning those with no
regular proper prefix, are disjoint and permuted by $g$.
Indeed a shorter regular prefix at the image would pull
back to a shorter regular prefix by the inverse table.
Their union misses only ray limits. A digit sequence
outside the union has arbitrarily long prefixes among
the finitely many paths with endpoints, hence infinitely
many on some ray at a single phase. Conversely a ray limit
cannot belong to a regular cone since its long approximating
words would then be regular.

## 5. Arbitrarily many blocks

From the finitely many ray limits keep just those
representing integers. Nonnegative integers end in zeros
and negative integers in digits $p-1$, a necessary and
sufficient test for these eventually periodic sequences.
For each such $x$ we have a positive $L$ with $F=g^L$
fixing $x$ at local slope different from one.

A block $D=x+p^e b\mathbb Z$, with $p\nmid b$, in any
solution must satisfy $F(D)=D$. The projection
$U=x+p^e\mathbb Z$ then satisfies $F(U)=U$. Indeed on
each table leaf meeting $U$, $D$ is dense in $U$ in the
sense of matching every finite digit prefix there, by the
Chinese remainder theorem. This transfers to the image
and both cones and their images are finite unions of
cones, hence determined at finite depth.

Use a table for $F$ with common input depth $H$. Then
$e<H$ because at greater or equal depth a single branch
changes the depth of the projected cone. For each eligible
$e$ test invariance of $U$. For each affine branch
$f_i(y)=p^{d_i}y+\mu_i$ there, $b$ must divide the
numerator of $f_i(x)-x$. Every branch meets $D$ and the
denominators are powers of $p$.

At least one such numerator is nonzero. Otherwise
$F(y)-x=p^{d_i}(y-x)$ on $U$. For any fixed signed
integer $u$ prime to $p$, the ray $x+p^j u$ for $j\ge e$
would be permuted bijectively, since the signed part
prime to $p$ is preserved in both directions. On $j\ge H$
this permutation is a translation by one fixed nonzero
integer $d$. This tail maps onto the tail starting at $H+d$,
so bijectivity requires $H-e=H+d-e$, impossible for either
sign of $d$. Thus there are only finitely many
possible $b$, obtained by factoring a nonzero numerator.

For each candidate proper class compute its images through
$L$ steps, using the $L$ and $H$ for the particular $x$.
A table maps a class to a finite union of classes
by intersecting with the leaves. Whether that union is
one class is decidable by taking a common period and testing
its divisors. Keep only cycles of single classes closing at
the original class, with repetitions removed and all distinct
classes within a cycle pairwise disjoint. Test if a
pairwise disjoint collection of these cycles covers all
exceptional integers. Necessity follows from the preceding
bounds, including when different blocks have overlapping
projections.

For sufficiency take one representative cone in each orbit
of shortest regular words. Remove the chosen exceptional
blocks from it and subdivide the remainder into classes
using a common multiple of all moduli involved, including
the cone modulus. Transport those pieces in both directions.
Each step maps a whole cone by one affine replacement,
so each piece stays a class. A finite cone cycle returns
by the identity on the entire cone because it restores
the original prefix and preserves the suffix. The selected
exceptional union is invariant, so the transported pieces
cover exactly its complement without overlaps. If the
only block would be the whole space, the root is a regular
word and the table acts identically, allowing any proper
congruence partition. This proves the unrestricted test.

## 6. Finitely many blocks

Suppose first a finite solution contains some class with
$p$ dividing its modulus. Project each block to a cone by
removing the factor prime to $p$. The projections form a
finite family permuted by $g$, by the same density argument
as in Section 5. They need not form a partition. Fix a
single residue modulo the least common multiple of the
coprime factors, chosen to meet the specified block.
The projections of the blocks meeting that residue form a
nontrivial cone partition, by the Chinese remainder theorem.
All its images under powers of $g$ are partitions from the same finite
family. Their common refinement is permuted and consists of
cones since intersecting cones are nested.

To decide existence of a proper cone partition, trace every
cone of depth $1$ through $A$ until it repeats, its image
fails to be a cone or its depth exceeds $A(p^A+2)$.
One step increasing the depth gains at most $A$ even for
a cone above the table leaves, since its image then contains
an entire target leaf. A trace reaching beyond the cutoff
has a final stretch starting at depth between $A$ and
$2A$, staying at least $A$, and gaining at least $A p^A$.
The expansion of Section 4 prevents closure. In a cycle
with minimum depth greater than $A$ the suffix beyond
the first $A$ digits at minimum depth is never touched.
Deleting it around the cycle gives a coarser cycle through
depth $A$. Hence the maximal cones from all the closing
traces cover the integers whenever a solution by cones
exists. Those maximal cones are disjoint and permuted, so
testing their union suffices.

It remains to decide whether a partition using only moduli
coprime to $p$ exists. Write the branches of $g$ at common
input modulus $M=p^a$ as $r+Mt\mapsto s_r+n_r t$,
$0\le r<M$, and denote the affine formulas by $f_r$.
On residues prime in modulus to $p$ each formula is
bijective. If a block of modulus $b$ maps to a block of
modulus $b'$ coprime to $p$, each formula sends the
source congruence into the target congruence by the
Chinese remainder theorem. Thus $b'\mid b$, and the
inverse gives equality.

Take a prime $q$ of a block modulus and a block of
maximum $q$-exponent $h>0$, with representative $c$
and modulus $b$. The block containing $c+b/q$ is
distinct and has the same exponent, since otherwise
the two classes intersect by the gcd test. All relative
maps $f_s^{-1} f_r$ fix both congruences, hence fix
$c$ and $c+b/q$ modulo $q^h$. Subtraction shows that
their slopes are one modulo $q$, and then their
intercepts are zero modulo $q$. All branch formulas
therefore agree modulo $q$. Writing their common slope
as $\lambda$, the image density equation
$\sum_r 1/n_r=1$ gives $\lambda=1$ modulo $q$, since
$n_r\equiv M\lambda\bmod q$.

Consequently $q$ divides all $n_r-M$ and $s_r-r-s_0$.
Conversely any such prime different from $p$ makes the
partition modulo $q$ work by translation. If all the
differences are zero the test succeeds immediately.
Otherwise factor their gcd. Together these two finite
tests decide the finite reading.
