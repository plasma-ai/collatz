---
name: research/models_computation/ct_finite_orbits/five_generators
title: Finite orbits of five class transpositions
desc: |
  Five individual class transpositions suffice for Pi^0_2-completeness
  of finiteness of every integer orbit. Four swaps and the source of
  the fifth can be fixed.
tags: []
sources: []
created: 2026-12-16T17:05:37Z
updated: 2026-12-16T17:05:37Z
---

# Finite orbits of five class transpositions

[[research/models_computation/ct_finite_orbits/_index|..]]

[[research/models_computation/ct_finite_orbits/five_generators/charts|charts]]: One swap performs two different transfers in four affine charts.
Tests at 3 and 37 separate the unintended passages from the ones
implementing a block of counter moves.

[[research/models_computation/ct_finite_orbits/five_generators/coefficient|coefficient]]: A bounded simulation and a single programmable valuation reduce
uniform halting to a search with one varying coefficient.

[[research/models_computation/ct_finite_orbits/five_generators/counters|counters]]: Even carries force the first successful divisibility test. Terminal
labels bound entire components even when the projection merges
disconnected or infinite sets of signed representatives.

[[research/models_computation/ct_finite_orbits/five_generators/evidence/_index|evidence/]]: Construct the five pairs for a small example and follow 664
exchanges from the encoding of 12 to that of 204 and back.

[[research/models_computation/ct_finite_orbits/five_generators/fixed_target_family|fixed_target_family]]: Four swaps stay fixed while the target of the fifth ranges over
nested progressions. Removing any one swap leaves only finite orbits.

[[research/models_computation/ct_finite_orbits/five_generators/progressions|progressions]]: A common cut synchronizes the indices on both sides of each swap.
A reserve of prime factors keeps every intended source on its lattice.

***

**Theorem.** For every fixed $k\ge5$, deciding whether every integer
orbit of $k$ distinct canonical class transpositions is finite is
$\Pi^0_2$-complete under computable many-one reductions.

Each transposition exchanges $r+mt$ and $s+nt$ for all integer
indices $t$, fixing everything else. Here $m,n>0$, $0\le r<m$,
$0\le s<n$, and the progressions are disjoint. The group orbits
are precisely the components of the undirected graph of exchanged pairs.

This research proof uses five individual swaps $D,E,F,B',G'$.
The saving comes from **using E on two different pairs of charts**.
On one pair of charts E moves a carry. On a second pair it transfers
a counter. The same F that provides another transfer in the first pair
also connects the pairs. Labels modulo 4 and 5 specify the four
charts. A further comparison at 3 and 37 excludes the dangerous
extra passages through F. The other unwanted edges lead only to
finite pieces attached at most once.

A single pair of charts per generator would miss this reuse.
The construction also changes the logical table. It permits signed counters, normalizes the carry
in even blocks, and needs only whole passages through the transfer
charts to lift an infinite run.

The [[research/models_computation/ct_finite_orbits/five_generators/counters|counter lemma]], [[research/models_computation/ct_finite_orbits/five_generators/charts|chart lemma]]
and [[research/models_computation/ct_finite_orbits/five_generators/progressions|canonical realization]] are parts of this proof.

The [[research/models_computation/ct_finite_orbits/five_generators/fixed_target_family|one-parameter version]] fixes four swaps
and the source progression of the fifth. Deleting any single
swap then gives only finite orbits for every input.

## 1. Arithmetic and counters

Use Sections 1–3 of [[research/models_computation/ct_finite_orbits/six_generators|the geometric reduction]].
Let $T=4U,\ d\ge3$ odd, $J\ge1$, and set
$$
 r_j=(T^j-1)/(T-1),\qquad r=r_J,\qquad u=T^J .
$$
From $n>0$ take the least $1\le j\le J$ such that
$d\mid r_j n$, halting if none exists. The update is
$$
                   n\longmapsto T^j n+r_jn/d.
$$
Uniform halting is $\Pi^0_2$-complete. We may insist that every
prime of $d$ exceeds 100, since Section 2 can choose the
prime realizing each prescribed order above any given bound. The extra condition $4\mid T$ is free by CRT after
the odd prime powers have been fixed. Only this arithmetic result
from the six-swap proof is used.

Put $\ell=d-1,\ b=\ell/2$.
The [[research/models_computation/ct_finite_orbits/five_generators/counters|counter lemma]] uses the following displacements
in $X,Y,Z,V,Q$, with $K=V+bX$,
$N=2UX+2Y+Z,\ W=V+dQ$,
$P=2d-1+\ell(X+Z)-V+\pi$, and energy
$L=rN-uW+\sigma$. The offsets $\pi,\sigma$ are constant on
each component.
$$
\begin{array}{c|rrrrr|l}
 &X&Y&Z&V&Q&\text{source tests}\\\hline
 A&-1&U&0&0&0& Z=0\\
 B&0&-1&2&0&0& X=0,\ Q,K,P,L\ge0\\
 C&2&0&-1&1&0& Y=Q=0\\
 H&0&0&0&d&-1& K\ge1,\ P\ge0\\
 G&0&1&0&0&-2& X=Z=K=0,\ P=2d-1,\ L\ge0,\ Q\ge2
\end{array}
$$
Require $X,Y,Z\ge0$ at both ends. An auxiliary marker is
$-1$ modulo 37 at all endpoints of moves other than H. H negates it.
C may be traversed in blocks with the marker tested only at the ends.
H is oriented toward restoring the sum.

If the arithmetic rule halts uniformly all these components are
finite by the counter lemma. Conversely, we need only lift the runs
in the last section of the lemma. On these $\pi=\sigma=0$.
The even number of carries makes the test interval of width $2d$
work. At a successful test G must consume the entire quotient before
the next transfer can start.

## 2. The five maps

Choose positive rational numbers $a>h$ and $B,G$. Write
$$
 C=a/h,\quad H=ah,\quad f=(1+h)/(a-h),\quad A=h/f,\quad
 R=(1-H)/(h-a)=h+f(h-1).
$$
The five forward affine maps on their respective domains are
$$
 D(z)=hz,\quad E(z)=az+1-H,\quad F(z)=f(z-1)+h,\quad
 B'(z)=hB(z-1)+h,\quad G'(z)=hG(z-1)+h .
$$
Thus $A,B,C,H,G$ also denote the multipliers on the local variable
$x$, called the payload. The four charts of this rational line are
$$
 O(x)=1+x,\quad I(x)=h+hx,\quad S(x)=R+fhx,\quad L(x)=hR+fh^2x .
$$
The chart $L(x)$ is distinguished from the energy $L$ by its argument.

Use all the tests of the [[research/models_computation/ct_finite_orbits/five_generators/charts|chart lemma]] with $w=U$.
At 37 take $h\equiv8,\ C\equiv26$, hence
$f\equiv8,\ A\equiv1,\ H\equiv-1$.
Require every source and target integral at 37. Require $B,G$
to be 1 there and $B',G'$ to have source $z\equiv0\bmod37$.
At 2 take $v_2(1+h)=3,\ v_2(C-1)=1$, and at 5 take
$h\equiv2,\ a\equiv-1$. Take $B,G$ to be 1 modulo 5.

The chart lemma allows us to discard finite components and finite
pieces attached at most once. For soundness we may then identify
the representations O and I of the same $x$ and replace each
passage through S and L by a power of C. Identifying additional
representations can only enlarge the graph used to prove finiteness.
In travel order the following words realize the moves whenever all
their edges are available, starting and ending at O.
$$
\begin{array}{c|l}
 A&D F^{-1}\\
 B&B'D^{-1}\\
 C^j&D F (E D^{-1})^j F^{-1}D^{-1}\\
 H&D E\\
 G&G'D^{-1}
\end{array}
$$
The occurrences of F in the C word use the second role of that
same physical swap. Both endpoints of a C passage in chart I have
payloads congruent to $-1\bmod37$, as do the endpoints of A, B
and G in their respective coordinates. This is the required marker.
In the final coordinates every physical vertex lies in a lattice
$t+D_0^{-1}\mathbb Z$, including vertices representing negative integers.
This is the fixed lattice used in the chart argument.
Payload zero stays zero in the reduced graph and has only finitely
many physical representatives and attachments.

## 3. Local valuations

Use distinct primes $p_X,p_Y,p_Z,p_K,p_P,p_L,p_Q,p_+,p_-$
chosen, in that order, as $7,11,13,17,19,23,29,31,41$.
They are also distinct from $2,3,5,37$. These thirteen primes
are the designated primes. For a nonzero payload take the following
seven readings. Subscripts indicate valuations at the named primes.
$$
 X=v_X(x),\quad Y=v_Y(x),\quad Z=\lfloor v_Z(x)/2\rfloor,\quad
 K=v_K(x),\quad P=v_P(x),\quad
 L=\lfloor v_L(x)/2\rfloor,\quad Q=\lfloor v_Q(x)/2\rfloor .
$$
At these primes prescribe the following valuations, including an
extra row at 3. The last two columns are free choices.
$$
\begin{array}{c|rr|rrr|rr}
 &h&C&H&f&A&B&G\\\hline
 X&-1&2&0&0&-1&0&0\\
 Y&0&0&0&-U&U&-1&1\\
 Z&1&-2&0&1&0&4&0\\
 K&0&d&d&b&-b&0&0\\
 P&-\ell&d-2&-d&0&-\ell&2\ell&0\\
 L&1&-2&0&1&0&0&4r+4du\\
 Q&-1&0&-2&-1&0&0&-4\\
 3&-U&0&-2U&-2U&U&-1&1-4U
\end{array}
$$
At X and Z choose $H\equiv1$ modulo the respective prime.
At Y require $v(1+h)=U+1,\ v(C-1)=2U+1$, at K require
$v(1+h)=b$, at Q require $v(C-1)=1$, and at 3 require
$v_3(C-1)=2U$. At Z one has $A=(H-h^2)/(1+h)\equiv1$.
For B and G choose the normalized unit 1 modulo the named prime
in each row. A normalized unit at $p$ means $p^{-v_p(y)}y$.

These conditions are consistent. For example take $h=p^{-1},C=p^2$
locally at X, interchange their valuation signs at Z, take
$h=-1+p^{U+1}, C=1+p^{2U+1}$ at Y, and $h=-1+p^b,C=p^d$
at K. At Q and 3 take $h=p^{-1},C=1+p$ and
$h=3^{-U},C=1+3^{2U}$ respectively. The remaining rows follow
by using the indicated powers for $h,C$. Only finite precision is
required. The formulas in Section 2 give the columns H, f and A.
In particular all changes of the readings are precisely those of
Section 1, by direct substitution. The offsets in P and L are
therefore invariant. The floor operations commute with all changes,
since the corresponding valuations change by even integers.

## 4. Physical source conditions

In addition to the chart tests impose the following. Each entry
is a single congruence or valuation lower bound on the physical
coordinate at the indicated prime.
$$
\begin{array}{c|l|l}
 &E\text{ source}&F\text{ source}\\\hline
 X&v(z)\ge-1&v(z)\ge-1\\
 Y&z\equiv1\bmod p_Y&z\equiv1\bmod p_Y^U\\
 Z&v(z)\ge1&v(z)\ge1\\
 K&v(z-h)\ge1&\\
 P&v(z)\ge-\ell&\\
 Q&&v(z)\ge0
\end{array}
$$
Blank entries impose no further test. For $B',G'$ use $x=z-1$
and impose their full source tests in Section 1 together with
$Y\ge1,\ Z\ge0$ on B and $Y\ge0$ on G. For the equality
$X=0$ test $x\equiv1\bmod p_X$. On G test $x\equiv-1\bmod p_Z$
for $Z=0$ and $x\equiv1\bmod p_K$ for $K=0$. For $P=2d-1$
test $x\equiv p_P^{2d-1}\bmod p_P^{2d}$.
Every lower bound is imposed on the corresponding raw valuation.
The target conditions at 2 and 5 in the chart lemma can be imposed
on the source by affine substitution.

Here is the soundness check for the shared maps.

* At an H step the E source is $h(1+x)$. The X and Z bounds
  imply $X,Z\ge0$, the Y condition gives $Y=0$, the K bound
  gives $K\ge1$ and the P bound gives $P\ge0$.
* At an F connector from I the source is also $h(1+x)$.
  The X and Z bounds give $X,Z\ge0$, the Y test implies $Y=0$
  since $h\equiv-1\bmod p_Y$, and at Q the condition
  $v(1+x)\ge1$ gives $Q=0$. Thus the ends of each C passage
  have the required tests. Intermediate coordinates on that passage
  vary linearly, so it may be subdivided as in the counter lemma.
* In the other use of F its source is $O(x)$ and its target is
  $I(x/A)$. Its Z test gives $Z=0$ and its Y test gives
  $Y\ge U$ at the source, so the forward A move from $x/A$
  has nonnegative Y. At X we have $X(x)\ge-1$. The sole possible
  overrun, to $X(x)=-1$, is a leaf after identifying D pairs.
  Indeed H, B, G and the C connector all require nonnegative X,
  and another forward A step would need an F source with X equal
  to $-2$. There is at most one incoming A at this payload.
  Discard these leaves. Any remaining points on which only D acts
  give finite components.

Hence the counter lemma applies whenever the arithmetic process
halts uniformly. A finite set of counter values in a component
also bounds the number of distinct payloads there. In fact the
five displacement vectors are linearly independent. If the net
counts $a_0,b_0,c_0,h_0,g_0$ have zero displacement, the X, Z, Y
and Q equations give
$$
 a_0=2c_0,\qquad b_0=c_0/2,\qquad
 g_0=(1-T)c_0/2,\qquad h_0=(T-1)c_0 .
$$
The V equation then gives $(1+d(T-1))c_0=0$.
Thus two paths to the same readings have the same net counts and
the same payload multiplier, even at primes absent from the table.
There are at most two main representatives per payload and only
finitely many incident finite strips per representative. This
proves finiteness for arbitrary starts, including negative integers.

## 5. Lifting the computation

Suppose the arithmetic rule has an infinite run. Choose an integer
$M$ divisible by 6 and by the orders of the unit groups modulo the
designated primes to the precisions used below. For example take
the lcm of 6 and the numbers $(p-1)p^{2U+1}$ for the designated
primes. It is coprime to d. Multiply the original input by a sufficiently
large multiple of $2M$ coprime to d. Divisibility outcomes are
unchanged and each successive input scales by the same factor.
Every input is now divisible by $2M$ and greater than $2d$.

Use the runs of the counter lemma. Set the initial readings at
$Z=n,\ X=Y=K=Q=0,\ P=2d-1+\ell n,\ L=rn$. Use the exact even
raw values for Z, Q and L. At 3 take initial valuation zero.
All through the computation the 3-adic valuation equals $2UQ+Y$,
by the table. Choose the following initial normalized units for
$x$, writing $\beta=1/h-1$.
$$
\begin{array}{c|l}
 X,K,P&1\bmod p\\
 Z&-1\bmod p_Z\\
 Y&\beta+\beta/f\bmod p_Y^{U+1}\\
 Q&\beta\bmod p_Q\\
 3&\beta\bmod 3^{2U+1}\\
 37&-1\bmod37\quad\text{with valuation zero}
\end{array}
$$
All these are units at the indicated primes.

At the beginning of every C block the specified normalized units
have been restored. To see this, write $m$ for the current amount
of Z, a multiple of M. The C and A lengths are $m,2m$.
On failure the two H counts cancel and the B length is $Tm/2$.
On success the total quotient $Q=r_j n/d$ is a multiple of
$2M$ because $2M\mid n$ and $(2M,d)=1$. Thus the H count
$Q$, the G count $Q/2$ and the B length $(Tm+Q)/2$ are
all multiples of M. All normalized units return by the choice of M.
They are unchanged after the full C block as well.

We verify the tests within the blocks.

* At a C entrance and exit the payload has $Y=Q=0$.
  The specified units give $v_Y(I(x)-1)\ge U$,
  $v_Q(I(x))\ge0$, and $v_3(I(x)-1)\ge U+1$.
  At every E source on S one has
  $$
             S(x)=h+fh(x-\beta).
  $$
  Thus $S(x)\equiv1\bmod p_Y$ by the choice of the Y unit,
  preserved through each C step since $v_Y(C-1)=2U+1$.
  The X, Z, K and P conditions on S follow from the table and
  nonnegativity on these runs. In detail, $v_X(R)\ge1$,
  $v_Z(R)\ge1$, $v_K(R-h)\ge b$, $v_P(R)=-1$, and
  $v(fh)$ at the four primes is $-1,2,b,-\ell$ respectively.
* H and its inverse are used only when $Y=0$. At that prime
  $H\equiv1\bmod p_Y$, so $I(x)\equiv1\bmod p_Y$
  during either block. For restoration after a failed trial, the
  normalized Y unit of B is one modulo $p_Y$, and the preceding
  whole A block restores units. All other E tests on I follow from
  $K\ge1,\ P,X,Z\ge0$ at the smaller V endpoint.
* Each A uses F backwards with physical source $O(x)$
  at the **end** of the forward A move. There $Y\ge U$.
  At Z the unit is still $-1$ since H and A are 1 there.
  The tests at X and Q follow from nonnegativity. At 3,
  $2UQ+Y\ge U+1$, since the even normalization has deposited
  at least two units of Q before A starts. At 37 that normalization
  negated the marker an even number of times and A preserves it.
* The B and G sources pass the prescribed inequalities. The X
  unit is 1 after the whole A block because H is 1 at X, and it
  stays so through G and B. The Z unit for G is $-1$.
  At success the H count is a multiple of M, hence the K and P
  units are 1 before G and remain so through G. The marker at
  37 stays $-1$ throughout A, B and G, and is restored by
  the even H blocks and the C blocks of length divisible by three.

At 5 keep $v_5(x)\ge1$. All payload multipliers are units there.
At 2 maintain $v_2(x)\ge2$, which gives the required chart labels
since $v_2(f)=2$. At $p_+,p_-$ maintain nonnegative valuation
of $x$, sufficient for their F tests. At these last three primes
choose $v_p(B)\ge20D_p,\ v_p(G)=0$, where
$D_p=\max(|v_p(C)|,|v_p(A)|,|v_p(H)|)$.
Use the reserve calculation in the [[research/models_computation/ct_finite_orbits/five_generators/progressions|canonical realization]]
with thresholds 2 at 2 and zero at $p_+,p_-$.
This funds every intermediate move. Thus all the local tests are met.

## 6. Single canonical progressions

We detail the order of choices to make effectivity clear. First fix
the indicated local neighborhoods of $h,C$, and hence $a=hC$.
Shrink them if needed to fix the valuations of the nonzero expressions
$h-1,f,1+f$. This is possible by perturbing within open conditions.
Use the additional rational source lattices and common cut in
[[research/models_computation/ct_finite_orbits/five_generators/progressions|the canonical realization]]. At the designated
primes all genuine source valuations have fixed lower bounds independent
of the computation. Indeed the payload readings there are nonnegative
on genuine paths and the four charts are fixed affine expressions.
One may explicitly add these lower bounds on $z$ at any otherwise
unrestricted prime. They require only the fixed valuations of the
chart coefficients and constants, which can also be fixed locally.
Choose the lattice denominator $M_0$ in that lemma accordingly.

Choose $1<h<2$ and $C>1$ with $C$ sufficiently close to 1 to
give $f>10M_0$, preserving every local condition. Now choose
$B,G>10M_0$ with the specified local data and the further
divisibilities of that lemma. Avoid finitely many equalities to make
all five physical slopes distinct, choosing $a<f$ as well.
All slopes exceed one. The extra divisibilities ensure a starting
payload meeting every requirement exists by CRT and continues to
satisfy every lattice constraint throughout the infinite computation.
This argument uses no bound on the size of the initial integer.

Each source is nonempty even for halting instances. The local conditions
at a given prime are congruences on one variable with compatible
values as above. For B and G use any nonnegative readings satisfying
the displayed tests, with their prescribed units, and sufficiently
large reserves at 2. For E and F the shared tests admit the I and O
values verified in Section 5 respectively. At the other primes the
additional lattice is the only restriction. As in the canonical
realization, CRT therefore gives a single progression per source.
D and E have disjoint ends by 5 and 4 respectively, F by 3, and
$B',G'$ by 5. The cut and common rescaling give exactly five
distinct canonical transpositions.

An infinite arithmetic run lifts to an infinite component since
the successive starting values of Z grow strictly. Conversely,
Sections 2–4 and the counter lemma force all components to be
finite in the uniform halting case. This proves hardness. For any
larger fixed count write the D pair as $(a_0+m_0 t,b_0+n_0 t)$.
With $q=k-4$, substitute $t=i+qj$ for each $0\le i<q$. These $q$
canonical swaps are distinct, retain all D edges and have the
original D slope, different from the other four. Finally, a point has finite orbit precisely when
some finite set containing it is closed under the generators.
This gives the $\Pi^0_2$ upper bound.

## A worked check

For $T=4,d=5,J=2$ the first trial at 12 fails. The second succeeds
since $r_2\cdot12=60$, and the new value is $16\cdot12+60/5=204$.
Here is the full trajectory at the ends of the logical blocks.

| Block | X | Y | Z | V | Q |
|---|---:|---:|---:|---:|---:|
| Start | 0 | 0 | 12 | 0 | 0 |
| $C^{12}$ | 24 | 0 | 0 | 12 | 0 |
| $H^{-2}$ | 24 | 0 | 0 | 2 | 2 |
| $A^{24}$ | 0 | 24 | 0 | 2 | 2 |
| $B^{24}$ | 0 | 0 | 48 | 2 | 2 |
| $H^2$ | 0 | 0 | 48 | 12 | 0 |
| $C^{48}$ | 96 | 0 | 0 | 60 | 0 |
| $H^{-12}$ | 96 | 0 | 0 | 0 | 12 |
| $A^{96}$ | 0 | 96 | 0 | 0 | 12 |
| $G^6$ | 0 | 102 | 0 | 0 | 0 |
| $B^{102}$ | 0 | 0 | 204 | 0 | 0 |

The [[research/models_computation/ct_finite_orbits/five_generators/evidence/_index|integer checker]] uses the cut from the
[[research/models_computation/ct_finite_orbits/five_generators/fixed_target_family|one-parameter version]] at coefficient 1. It constructs
the five canonical pairs, follows their integer indices for all
664 edges, checks the output readings and walks the same edges in
reverse. It also checks the nesting congruence for the fifth target.
The small d and input in this example work by direct residue checks.
The large-prime and scaling conditions in the reduction suffice to
handle unbounded computations.

## Source and scope

This proof adapts the working draft *Finite orbits of five class
transpositions* and its counter, chart and common-cut lemmas. The
stronger family comes from *Four fixed swaps and one varying target
progression* and *A fixed arithmetic program with one varying
coefficient*. The writers and their models are unspecified.
The report author (GPT-6) read all six texts and rederived the
reduction, including the fixed program and the signed component
bounds. Separate GPT-6 readers examined the counter quotient, the
chart separation, the canonical progressions and the fixed family.
Their independence from the source writers is unknown. These
readings have no verification record or tier. The worked check
adapts the supplied program, which was run in both forms.

The proof gives no decision or hardness result for three or four
individual transpositions. It does not decide transitivity or the
finite order of a specified product.
