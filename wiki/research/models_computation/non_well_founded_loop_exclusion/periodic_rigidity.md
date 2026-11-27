---
name: research/models_computation/non_well_founded_loop_exclusion/periodic_rigidity
desc: "Periodic integer comparisons constrain binary growth, but odd periods miss finite phases; local additive weights admit a complete rigidity proof."
tags: []
sources: []
created: 2026-10-27T00:27:35Z
updated: 2026-10-27T02:25:21Z
---

# research/models_computation/non_well_founded_loop_exclusion/periodic_rigidity

The [[research/models_computation/non_well_founded_loop_exclusion/_index|whole-cycle construction]]
needs a context-compatible interpretation whose scalar binary output H
weakly decreases under every nonterminal Collatz step and is strict on
an entire parity. This page records necessary periodic conditions and
the boundary between their local and general forms. No construction or
solution of integer cycle exclusion is supplied.

## Local weights

[[theory/models_computation/non_well_founded_loop_exclusion/L5362_local_window_potential_obstruction/_index|L5362 excludes every finite binary window-sum output]],
allowing signed weights and arbitrary finite endpoint tables. Its proof
uses multiplication by 3 on cyclic binary words, a finite Markov graph
for doubling, and Fourier telescoping. The local restriction matters:
a general finite automaton can remember an unbounded prefix, and its
periodic average can depend on the entering state.

## Exact periodic alignment and spectral comparison

Let u be a p-bit word of value 0<U<2^p-1, put M=2^p-1, and write
3U=qM+U' with q in {0,1,2} and 0<=U'<M. For a positive integer prefix P,
a suffix length l, and 0<=s<2^l, choose d in {1,2} with
s+q*2^l congruent to d modulo 3 and s+q*2^l>=d. Then
Q=(q*2^l+s-d)/3 lies in [0,2^l), and

    3[P u^j Q]+d=[(3P+q) (u')^j s].

The suffixes have exactly l bits. The source is reached from 2m+1
when d=2, or from 4m+1 in two steps when d=1, where m=[P u^j Q].
This identity follows by expanding the finite geometric series for u^j.
It is valid for even as well as odd p; U'=0 is allowed.

Suppose H(n)=r M_w a on binary digits w below the leading 1, with
nonnegative binary matrices having positive row sums, a positive
column a, and a nonzero nonnegative row r. If H weakly decreases under
Collatz, this alignment bounds periodic growth. For a nonzero
nonnegative row y define

    rho(v;y)=limsup_j (y M_v^j 1)^(1/j).

Nonnegative matrix growth and positivity of every prefix state give

    rho(M_u) >= sup_s rho(u';r M_s),

where the supremum is over binary suffixes satisfying
s+q*2^{len(s)} not congruent to 0 modulo 3. Indeed the source value has
an upper bound C*j^{d-1}*rho(M_u)^j, while the endpoint is
r M_s M_{u'}^j x with x>0. Taking j-th roots proves the inequality.
The matrices M_v use the same left-to-right digit-reading convention as
the whole-cycle sketch, so appended digits multiply on the left.

Call the row access complete if this suffix supremum equals rho(M_v)
for every word v and every q. For odd p, multiplication by 3 is a
permutation of the nonzero residues modulo M. Under complete access,
iteration of the inequality gives equality of spectral radii along
every such orbit. Cyclic rotation also preserves spectral radius.

The restriction to accessible coordinates is substantive. A coordinate
seen only at endpoints divisible by 3 need not be seen by an allowed
suffix. More importantly, even complete access and all the odd-period
equalities do not force uniform periodic growth.

## A phase counterexample to spectral uniformity

Take

    F=[[0,2],[1/2,0]],  T=[[0,1],[1,0]],  a=(1,1),  r=(1,1).

Both binary matrices have positive row sums, and every row r M_s is
positive, so access is complete. Every odd-length product is an
antidiagonal matrix whose two nonzero entries have product 1. Its
spectral radius is therefore 1. In particular every odd-period
multiplication-by-3 equality holds.

But rho(FT)=2 whereas rho(F^2)=1. Thus odd-period equalities do not
imply a common growth rate for all binary products, even when F+T is
irreducible and the output is positive. This is a counterexample to
that inference, not a Collatz Lyapunov function or a certificate.

The full periodic inequality rejects these same matrices. At p=6,
U=7 gives u=000111, q=0 and u'=010101. Their radii are respectively
2 and 8, contrary to the required inequality. Thus the directed
even-period comparisons are a genuine repair candidate. Whether the
full accessible inequalities force uniform growth in general remains
open; the odd-period orbit equalities alone cannot carry that step.

## A triangular transient counterexample

Odd-period spectral equalities also fail to identify the largest
triangular diagonal when zero diagonal entries are allowed. Take

    F=diag(2,2,1), T=[[0,1,0],[0,0,1],[0,0,1]], r=(1,1,1).

Every mixed product has spectral radius 1; a pure F product of length
p has radius 2^p. Access is complete. For q=0 the allowed suffix 1 gives
rT=(0,1,2), which sees a top F diagonal; for q=1 or 2 the empty suffix
already suffices. All products have bottom diagonal 1, which every
such row sees. Nevertheless max diag(F)=2 and max diag(T)=1.

A comparison that extracts the largest F diagonal from products with
one T silently needs a nonzero T diagonal on a corresponding top
coordinate. Strictly positive diagonals supply this missing condition;
positive row sums do not. The full directed inequality rejects the
example at p=2, U=1: the word 01 has radius 1, while its image 00 has
radius 4. This is a counterexample to the spectral inference, not a
Collatz potential.

## A phase counterexample to automaton rigidity

For a finite deterministic automaton with transition delta(s,b), let
A(u,s) be the average weight per copy of u on the eventual cycle of
its block transition, starting from s. Additive digit outputs yield,
from the same integer alignment,

    A(u,s(P)) >= A(u',s(3P+q))

for every positive prefix P. Fixed prefixes and suffixes contribute
only bounded terms as the number of copies tends to infinity.

Consider the two-state automaton delta(s,b)=1-s for both digits, with
weights g(s,b)=(-1)^s*b. Every odd-length block flips its entering
state, so successive blocks have opposite sums. Consequently A(u,s)=0
for every odd-length u and both states. All odd-period inequalities
hold, for every pair of prefix states.

Nevertheless the closed walks 01 and 10 starting at state 0 have sums
-1 and 1. Their equal lengths exclude a common constant plus a vertex
coboundary. Thus even a strongly connected permutation automaton need
not be rigid under all odd-period comparisons.

The even-period repair rejects this example already at p=2, U=1,
q=1, U'=0, P=1. The source has block 01 entered at state 0, with rate
-1; the endpoint prefix 3P+q=4 has state 0 and block 00 has rate 0.
The necessary inequality fails. The general all-period finite-automaton
rigidity statement remains open.

The [[research/models_computation/non_well_founded_loop_exclusion/sparse_supports/_index|finite-phase first test]]
uses periods 2 through 6 and actual prefixes 1 through 255 for all
296 strongly connected labeled three-state binary automata. Exact
linear arithmetic forces constant cycle mean in this finite scope.
It does not settle the arbitrary-state statement.

A separate shortcut through extrema of entering states also needs
care. In the residue-mod-3 automaton, the occurring prefix pairs are
exactly {(s,q):s=0,1,2}, because 3P+q has residue q. The second
projection is not onto, despite strong connectivity of the binary
automaton. Hence one cannot freely minimize or maximize over endpoint
states in these inequalities. A proof must use the actual pair relation.

## What a positive word supplies

[[theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/_index|L5363 closes the positive-word part of the matrix construction]].
One entrywise positive binary product gives projective contraction in
mean over free binary prefixes. Its logarithmic growth function admits
a bounded Fourier transfer, although it need not have uniform finite
memory. This proves a common length growth factor for all binary
product norms. Finite integer segments pin that factor to one, and a
finite parity prescription forces the positive word before arbitrarily
many strict steps. No universal classification of sparse products is
used.

The exact sparse reset/permutation case can also be constrained:
[[theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction/_index|L5364 excludes either rank-one binary matrix, regardless of the other rank]],
under exact carries. It uses exact geometric moments of the reset ray,
even when there is no positive product. The general case with both binary ranks at least
two or genuinely slack reducible carries remains open.

One finite phase class has a complete elementary repair:
[[theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction/_index|L5366 treats a singleton coordinate exchanged with a positive block]].
Writing d_ab for the four scalar two-step factors, the odd periods
3 and 5 force d00=d11 and d01*d10=d00^2. The directed period-6
comparison 000111 -> 010101 forces d01=d10 too. Uniform state bounds
then rule out either strict parity, even with weak carries and zero
columns. Larger phase blocks need their own argument.

The signed additive S_3 coupling has a separate exact finite dual:
[[theory/models_computation/non_well_founded_loop_exclusion/L5365_coupled_permutation_obstruction/_index|L5365 excludes its full continuous binary family]].
Its checker reconstructs actual prefix pairs and verifies both signs
on all six backtracks and a hexagon; it makes no claim of a general
finite-automaton rigidity theorem.

## Remaining construction link

The local signed additive supplier is excluded by L5362. General
nonnegative matrix interpretations still require an actual universal
certificate or a class-wide obstruction. The surviving sparse periodic
route must keep the access restrictions and handle phase information and coupling between blocks. Its
odd-period shortcut is false; directed even-period comparisons remain
available. These counterexamples identify missing hypotheses rather
than closing that route.

Even a future complete obstruction to this matrix class would leave
nonlinear partial orders and other interpretation domains as separate
construction questions. All these statements concern necessary
certificate properties; no sign-blind certificate for the cycle
controls has been inferred.
