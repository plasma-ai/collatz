---
name: theory/models_computation/L10964_periodic_family_ancestor_regularization/_proof
title: "Periodic families admit neutral-editable ordinary ancestors: argument and scope"
desc: "Finite-monoid rigid words have fixed periodic collars; each such family admits bounded-overhead ancestors with positive neutral-edit density."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Periodic families admit neutral-editable ordinary ancestors: argument and scope

***

**Standing.** Author-recorded, tier 0. No independent adversarial
review or formal verification is claimed. Finite computations have the
explicit scope below; they do not establish an unbounded density theorem.

Let phi map binary words to a finite monoid M, with K=|M|. A word is rigid
when no different word of the same length has its product. Write R for this
language.

The language R is factorial, since a replacement in any factor gives a
replacement in the whole word. At each length at most K words are rigid, since
phi is injective on that slice.

Here is an effective proof of confinement for this finite-monoid language. After reading w, maintain

    (m,S),  m=phi(w),
    S={phi(v): |v|=|w| and v differs from w}.

The start is (1,empty). On digit d, update

    m' = m phi(d),
    S' = S phi(0) union S phi(1) union {m phi(1-d)}.

The word is accepted iff m is not in S. Thus R has a deterministic automaton
with at most N=K*2^K states. Rejection persists under extension. Remove all
unreachable states and rejected states; every remaining state is accepting.

Every cyclic strongly connected component of this partial deterministic graph
is a simple directed cycle. Otherwise some vertex has two internal outgoing
edges with different labels and return paths. Power the two return words to
the same length. Their arbitrary concatenations give arbitrarily many accepted
words of one length, contradicting the bound K.

An accepting path cannot pass through two cyclic components. Pump a cycle in
each by multiples of a common length. Trading repetitions of the first cycle
for repetitions of the second gives arbitrarily many accepted words of the
same length. The words differ at the point of exit from the first component,
by determinism. This again contradicts K.

Consequently every sufficiently long accepted word has an acyclic prefix, one
cycle segment, and an acyclic suffix, with bounded partial-cycle pieces. It is
contained in one of finitely many families x v^t y, with collars bounded by
2N. The primitive period of v is at most K: factoriality puts all its cyclic
factors in R, and a primitive period d supplies d distinct factors at every
sufficiently large length. Hence d<=K. Replacing the cycle label by its
primitive root may impose a congruence on t; containment in the unrestricted
family is all that is needed below.

This proves confinement for the finite-monoid rigid language. It does
not turn the general residual into a bounded number of runs. Words made of
many long rigid blocks can have o(L) breaks while their number of breaks tends
to infinity. The fixed-collar theorem below does not cover that case.

## Literal ancestors of a fixed periodic family

**Proposition.** Fix a finite monoid morphism phi. Fix binary
words x,v,y, with v nonempty, such that the canonical LSB-first words
w_t=x v^t y encode positive integers n_t for arbitrarily large t. Restrict to
the t for which n_t is an odd unit greater than one. There exist fixed
D,C,b and rho>0 such that every sufficiently large such n_t has a literal
unit ancestor z_t of depth D with

    len(z_t)<=len(n_t)+C,

and a positive fraction at least rho of disjoint width-b interior blocks of
z_t admit same-width phi-neutral replacements. The block-grid phase may be
chosen from a fixed finite set. The constants depend on the family and phi,
not on t. No payer or maximality hypothesis is needed for this proposition.

Write a=|x|, p=|v|, q=2^p-1, and use val for LSB-first binary value. Then

    n_t = c*2^(pt)+r,
    c=2^a*(val(y)+val(v)/q)>0,
    r=val(x)-2^a*val(v)/q.                         (3)

The denominator of c is odd. Positivity of c follows from canonical
unbounded length. Let h=v_3(c), which is a fixed integer, possibly negative.
Choose D>=1 with

    H=D-h>=1,  2*3^(H-1)>K=|M|.                  (4)

Every odd unit z>1 has an ordinary odd-unit inverse with valuation at most
four. If z=2 mod 3, try valuations 1 and 3; if z=1 mod 3, try 2 and 4.
Their two integral outputs are related by u' =4u+1, so they cannot both
be zero mod 3. Both chosen outputs exceed one. Repeating this D times gives
an ordinary unit ancestor

    z_t=(2^A n_t-B)/3^D=c'*2^(pt)+r',
    c'=2^A c/3^D,  r'=(2^A r-B)/3^D,  A<=4D.      (5)

There are only finitely many paths of this chosen type, hence only finitely
many possible constants r'. Every z_t is integral, while v_3(c')=-H.
Since 2 is a 3-adic unit, (5) forces v_3(r')=-H. In reduced terms the
odd denominator of r' therefore contains 3^H. Its eventually periodic
2-adic expansion has least eventual period P divisible by

    ord_(3^H)(2)=2*3^(H-1)>K.                     (6)

For clarity, the eventual-period assertion is elementary: an eventually
periodic binary rational of period P has reduced odd denominator dividing
2^P-1, while long division modulo any fixed odd denominator supplies such a
period. This also proves the divisibility used in (6).

The low pt+v_2(c) bits of z_t agree with the expansion of r'. Its length is
pt+O(1). After discarding a bounded prefix and suffix, therefore, its word
is a long segment of one of finitely many periodic sequences of primitive
period P>K. All bounds are uniform over the finitely many chosen paths.

Such a periodic sequence has at least K+1 different length-K factors. To
see this without a theorem citation, its factor complexity is nondecreasing.
If two successive complexities agree before reaching the primitive period,
every factor has a unique right extension. The recurrent factor graph is
then a single cycle and the sequence has that smaller period, a contradiction.
Starting with complexity one at length zero proves the assertion.

At most K of these factors are rigid. Thus at least one width-b factor,
b=K, is editable, and it recurs with a positive periodic frequency. Among
the b disjoint-grid phases, choose one retaining a positive fraction of its
occurrences. The finite list of periods and phases gives a uniform rho>0.
Discarding the canonical end bits changes only a bounded number of blocks.
Finally (5) gives z_t<2^(4D)*n_t, so C=4D is a safe length-overhead bound.
This completes the proof.

**Interface to L10963.** Here phi must be the simultaneous diagonal word
product of the natural reader. Use L10963's representation with k+1 upper
triangular layers, finite diagonal monoids, and positive limsup G(L)/L^k,
where G(L) is its maximum on ordinary odd units greater than one of length
at most L. Universal block replaceability is not assumed.
Suppose a fixed finite collection of these families
contains, for every sufficiently large cap L, an ordinary unit n_L with

    len(n_L)<=L,  f(n_L)>=G(L)-B_0*L^(k-1),

where B_0 is fixed. Under payment, its ancestor z_L has f(z_L)>=f(n_L)+D.
The proposition provides neutral density with a fixed length overhead C.
L10963's edits and guarded shrinking ancestors can now use arbitrarily
large shrink depth while their edit-loss constant stays fixed. Absorb C in
the chosen shrink and obtain L10962's estimate on every sufficiently large
cap. This contradicts positive degree-k limsup.

There is no hidden assumption that every near-maximal source tends to infinity.
For each fixed desired shrink, the finitely many sources too short for its
editing threshold have readout bounded by a constant F. If k>=2, a cap using
one of them has G(L)<=B_0*L^(k-1)+F<=(B_0+1)*L^(k-1) for sufficiently large
L. The desired difference bound is then immediate, with a coefficient
independent of the shrink. If k=1, monotonicity and unboundedness of G imply
G(L)-B_0 tends to infinity, so these short sources eventually disappear.
Thus both cases justify the every-large-cap estimate.

This excludes a payer with uniformly near-maximal coverage by a fixed finite
union of single-period families, and in particular by its rigid language R.
It does not exclude occasional rigid maxima or a sparse sequence of caps.
The all-large-cap quantifier is essential; sparse-shell estimates do not
supply the telescoping argument.

**First test.** `evidence/util/attack_tests.py` uses x=y=1 and all 14 words v of lengths
one through three, with t=24,...,80. Ten templates have ordinary unit
members in this range; four are excluded entirely by the mod-3 guard. On
the resulting 300 sources, it follows every selected inverse edge exactly,
checks the valuation of the rational denominator, its exact multiplicative
period, and the length bound. Every check passes. It also measures the
three-state cycle/reset neutral density. This is a finite test of the
construction; the proposition rests on the proof above.

## Limits of forward transfer and run-length shifts

If S^t(n)=z, payment says

    f(z) <= f(n)-t.

The proposed forward repair needs a lower bound
f(z)>=G(L)-O(L^(k-1)). The displayed payment inequality does not give one.
Even proving positive editable density for every binary 3^t would not fix
this missing transfer.

A concrete fragment countermodel is g(n)=v_2(n+1)^2 on odd n>1, with g(1)=0.
This is a finite natural binary series: a finite reader counts its initial
run of ones, a tensor square takes the square, and a regular halt gate gives
the value at one. For odd t>=3 the ordinary unit n=2^t-1 is a maximum at
length cap t and has the literal unit fragment

    n_i=3^i*2^(t-i)-1,  0<=i<=t-1,
    g(n_i)=(t-i)^2.

Every edge of this fragment is paid, but the final readout is 1 rather than
t^2-O(t). The tests retain t=3,5,9,17. This g is not a full payer (17->13
has values 1,1); the counterexample refutes the proposed use of just the
fragment inequalities, not a stronger theorem using all payment constraints.
That stronger theorem remains unproved here.

The retained finite powers-of-three test has the following scope. For cycle/reset components
with 2,3,4 states, `evidence/util/attack_tests.py` exhausts equal-product alternatives at
widths 1,...,8, then checks 3^t for 1<=t<=2000 whenever there are at least
16 disjoint interior blocks. Width one has zero editable density identically,
so a claim of positive density for every width is false. At widths larger
than the cycle size, the only rigid block is all ones. For the three-state
component at width four the minimum sampled editable fraction is 13/16,
at t=42. At width five for all three components it is 6/7, at t=70.
These finite passes give no all-t density theorem and supply no rank transfer.

There is a separate error in the assertion that every bounded run-length
shift costs only O(L^(k-1)). A quasipolynomial can have different leading
coefficients on different residue classes. For instance, a regular length
parity gate multiplying the kth power of the zero count is a natural
polynomial reader. On the ordinary unit family n_t=3*2^t+1, switching t by
one switches this readout between zero and a quantity of order t^k.
For k=2 with the even-length gate, n_10=3073 has value 81 and n_11=6145
has value zero. All n_t are odd units. The repaired local statement restricts shifts to a
common period of the relevant matrix powers. It does not classify all cheap
edits, and it does not prove any arithmetic steering property.

## Ordinary inputs and complete controls

`evidence/util/attack_tests.py` reconstructs every edge of the complete halted-shortcut
native cycles, including even vertices:

* 3x-1: 5,7,10 and 17,25,37,55,82,41,61,91,136,68,34;
* 5x+1: 13,33,83,208,104,52,26 and 17,43,108,54,27,68,34.

Their odd margins are respectively 2,7,3,3 and their scalar telescoping
balances are zero. Any claimed full rank must fail on a complete cycle edge.
The new statements concern restrictions on a representation or exact finite
inverse paths; they do not assert termination of either control map. The
5-map vertices divisible by three and all even vertices are retained.

Every ancestor used in the regularization proposition is one ordinary
positive integer with exact valuations and unit guards throughout. Its
binary word is canonical, and end bits are not edited. The existing paired
source/image residues, four paired prefixes, carry flush, exit and halt
guards of the complete product remain part of the outstanding payer/cone
obligation. The rational-center calculation of [[theory/models_computation/L10965_period_three_ancestor_boundary/_index|L10965]] has its own explicit ordinary lifting argument. No independent CRT realizers are treated as an orbit.
