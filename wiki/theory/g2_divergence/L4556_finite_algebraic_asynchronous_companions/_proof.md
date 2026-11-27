---
name: theory/g2_divergence/L4556_finite_algebraic_asynchronous_companions/_proof
title: "Proof of L4556"
desc: "Exact argument and scope of L4556."
tags: []
sources: []
created: 2026-10-26T21:05:28Z
updated: 2026-10-26T21:05:28Z
---

# Proof of L4556

***

Use the shortcut map $T(x)=(3x+1)/2$ for odd $x$ and $T(x)=x/2$ for even $x$. H2 has the convention in the statement.

Let x_t=T^t(n), y_r=T^r(m) be orbits of ordinary positive integers,
with x_t tending to infinity. Suppose there are:

* finitely many nonzero polynomials P_s in Q[X,Y];
* input cuts t_0<t_1<... tending to infinity and output cuts r_j tending
  to infinity, with r_(j+1)>=r_j;
* finitely many labeled edges (s,u,v,s'), where u is a nonempty input
  parity word and v is a possibly empty output word;
* an actual path on these edges such that t_(j+1)-t_j=|u|,
  r_(j+1)-r_j=|v|, both words are literal for the two fixed orbits,
  and P_(s_j)(x_(t_j),y_(r_j))=0.

After a finite prefix and refinement into irreducible factors, every
recurrent curve is a rational line. There are exactly two alternatives:

1. All retained lines are horizontal. The output orbit is bounded and
   eventually periodic.
2. They have positive slopes, y_(r_j)=a_(s_j)x_(t_j)+b_(s_j). The output
   diverges. Integers h_s,k_s give exact clock and count potentials,

~~~text
   r_j-t_j = constant+h_(s_j),
   O_y(r_j)-O_x(t_j) = constant+k_(s_j),
   a_s = a_* 3^k_s / 2^h_s.
~~~


   In this alternative H2 is equivalent for the two orbits.

The horizontal alternative is indispensable: a finite description of a
bounded output cycle is available for every input and supplies no descent.
Nonconstant finite rational companions are included by clearing the graph
equation Y=H_s(X). The conclusion does not assert that a companion exists.

### One fixed integer supplies the curve identities

Factor each P_s over Q and refine the state by a factor that vanishes at
the actual pair. This still gives a finite state and edge set. Discard
states and labeled edges used only finitely often. The remaining actual
path has a strongly connected recurrent graph: late visits to any two
retained states give paths in both directions.

Write F_w(X)=(3^O(w) X+C_w)/2^|w|. For a retained edge, both

~~~text
P_s(X,Y),  P_s'(F_u(X),F_v(Y))
~~~


vanish at infinitely many actual pairs with distinct X coordinates.
The input states are distinct because a repeated state on a deterministic
orbit would give a bounded periodic tail. Two coprime plane polynomials
cannot have such infinitely many common points: their nonzero resultant
in Y has finitely many X roots, with the finitely many degenerate leading
coefficient fibers treated separately. A polynomial depending only on X
cannot occur at a recurrent state for the same reason. Irreducibility and
the invertibility of the affine substitutions therefore make the two
displayed polynomials associates. Each retained edge is an exact curve
identity, not just an equality at a chosen point.

### A divergent literal path forces two noncommuting input returns

Fix a recurrent state s. Every nonempty input return word w has multiplier
lambda_w=3^O(w)/2^|w| different from one, and rational affine fixed point

~~~text
p_w=C_w/(2^|w|-3^O(w)).
~~~


Its denominator is odd. This fixed point lies in the word's two-adic
parity cylinder: the equation F_w(p_w)=p_w gives the unique seed residue
modulo 2^|w|, and repetition gives the whole periodic word.

If every return at s commuted with one fixed return, every return would
have the same fixed point p, because two nonidentity homotheties commute
exactly when their centers agree. Concatenate the actual successive
returns at s. The same rational p then has each arbitrarily long actual
parity prefix of x_(t_j). Clearing the fixed odd denominator, every power
of two divides one fixed ordinary integer, so x_(t_j)=p. The chosen
return word makes its actual orbit periodic, contradicting divergence.

Thus two input loops A,B at s have distinct centers and nonzero
commutator translation c. This argument does not assume that the loops
are independently selectable on the original orbit. Their edge identities
already exist, and actual returns establish the common-center contradiction.

### Translation invariance makes the curve a line

The two full loop maps on (X,Y) act separately by affine maps in each
coordinate and preserve the irreducible curve at s. Their group
commutator is a translation (X,Y)->(X+c,Y+d), with c nonzero and
c,d rational. Inverses preserve the curve because the edge equalities
are polynomial identities up to nonzero scalar.

For an invariant defining polynomial the translation's scalar is one:
its highest homogeneous part is unchanged. In rational coordinates

~~~text
U=X/c,  V=Y-(d/c)X,
~~~


translation invariance says P(U+1,V)=P(U,V). In characteristic zero a
polynomial periodic in U is independent of U, so P=g(V). One actual
rational point gives a rational root of g. Irreducibility over Q then
makes g linear. Thus the curve is a rational line. Transporting through
the edge identities proves the same for every retained state.

This proof covers finite algebraic correspondences, including branching
root curves. It does not assume a single-valued rational function.

### Clock potentials and divergence

Write the lines as y=a_s x+b_s. A vertical line cannot have infinitely
many distinct actual input states. If one line is horizontal, edge
identities make every line horizontal. Their finitely many output values
and the bounded output block lengths imply a bounded whole output orbit.

Otherwise actual positivity at arbitrarily large x makes every slope
strictly positive. Comparing leading coefficients on an edge gives

~~~text
a_s'/a_s=3^(O(v)-O(u)) 2^(|u|-|v|).
~~~


Choose a reference state. A path to each state expresses the slope ratio
as 3^k_s/2^h_s with integer exponents. The exponents are path independent
because powers of two and three are multiplicatively independent.
Every edge therefore satisfies

~~~text
h_s'-h_s=|v|-|u|,  k_s'-k_s=O(v)-O(u).
~~~


Telescoping gives the two exact bounded differences at the cuts. The
positive finite affine list implies y_(r_j)->infinity. Every output
time is within a bounded number of steps after a cut, and T^i(y)>=y/2^i;
therefore the entire output orbit diverges.

### Synchronization and H2

Let l_s be the actual bounded difference r_j-t_j at a state, absorbing
the initial constant into it. Take an integer J>=0 and J>=max_s l_s.
For an arbitrary sufficiently late t choose the preceding input cut,
t_j<=t<t_(j+1). Its offset i=t-t_j is bounded by the largest input
block length. Then

~~~text
t+J-r_j=i+J-l_s
~~~


is nonnegative and uniformly bounded. Express x_t by its finite input
prefix from x_(t_j), and y_(t+J) by its finite output prefix from
y_(r_j). Substituting the anchor line and inverting the input affine
map gives y_(t+J)=A x_t+B from a finite list with positive A.

The actual pair (x_t,y_(t+J)) consequently has a finite synchronous
affine representation. Discarding its finitely used transitions makes
the remaining transitions identities by infinitely many distinct actual
input values, exactly as in L927. L4553 now transfers H2 in both
directions. A fixed time shift of an orbit preserves H2, so this proves
the asserted equivalence for x and y themselves.

Count balance alone is not used as an H2 consumer; L4551's countermodel
still applies to that weaker statement.

## Scope and controls

The algebraic classification also works for the odd affine cousins 3x-1 and 5x+1; it classifies supplied operations and excludes no orbit by itself. The H2 implication consumes the specifically ternary L4553. Infinite polynomial state, or pointwise transitions from an unbounded word set without a height bound, is outside the statement.
