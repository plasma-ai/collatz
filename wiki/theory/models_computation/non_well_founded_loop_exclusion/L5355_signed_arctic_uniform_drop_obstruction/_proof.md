---
name: theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_proof
desc: "Minimum support configurations, biased parity smoothing and two opposite integer drifts."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_proof

Author-recorded proof. No independent review is asserted; the card's `lean:` declaration is a Lean proof of the statement.

## Statement

Let g(n), n>=1, be the finite real value of a finite max-plus weighted
automaton on the binary digits below the leading 1. Finite weights may be
arbitrary real numbers of either sign; missing transitions have weight
-infinity. Initial and final weights and affine coordinates are allowed.
There is no delta>0 such that, for every n>=2,

    g(n)>=g(T(n))+delta 1_E(n),

where E is all even n, all odd n>=3, or all n>=2. In particular no AZ_d
interpretation of the literal undeleted YAH system with a fixed positive
margin on either dynamic rule exists, in any finite dimension.

Any finite system of strict max-plus row inequalities used for AZ_d has such
a margin: take the least of the finitely many positive coefficient gaps that
supply each finite right-side entry. No rationality hypothesis is needed for
this implication. A max-plus scalar function with merely pointwise strict
comparison and no uniform margin is outside the general value-level statement.

**Inputs.**
[[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index|L5354 gives the pointwise block-mixing theorem used below]].
The support argument in
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201, proof Sections C--E, supplies the nonnegative comparison]];
Section 2 spells out its scope and structural reasoning. No claim from an
unrefereed source is assumed.

## 1. Reduction to nonnegative path weights for rate comparisons only

Choose W so that adding W to every finite binary transition weight makes
it nonnegative. Shift all finite initial and final weights by constants to
make them nonnegative too. The resulting automaton value is

    h(w)=g(w)+W|w|+C.

It is finite on EVERY binary word, including the empty word. Its supports
are unchanged. Only structural estimates below are applied to h. The Collatz
inequality is imposed on g, never on h; the length correction is subtracted
explicitly. This shift does not turn the requested order well founded.

## 2. The finite-support comparison lemma

Let h be a finite nonnegative max-plus word automaton with all finite weights
bounded by B. There exist fixed words a,e,z (z may be empty), a finite set
of reachable recurrent support configurations, and a nonnegative number
lambda(X) for each such configuration, with the following properties.

The word a can be chosen to align all cyclic classes of terminal components
of the deterministic support automaton. The word e has a minimal-ideal
idempotent Boolean support. For an input ending in a e z, its value depends
at first order in word length on the configuration immediately before a.
Precisely:

(U) If a word's bulk is divided into a fixed number of intervals of length
at most epsilon N, with nearly uniform counts of every fixed short word,
and bounded exceptional pieces, then

    h(word) <= lambda(X)|word|+C_B epsilon N+C_epsilon,

where X is its aligned final support configuration. The error can be made
arbitrarily small relative to N by choosing the word-count accuracy and
window length after epsilon.

(L) Suppose the bulk before a e z contains two pieces whose separate laws
are arbitrarily close to uniform binary words, with only bounded pieces
outside them. Independence between the two pieces is not required. With
probability arbitrarily close to one,

    h(word) >= lambda(X)|word|-C_B epsilon N-C_epsilon.

It suffices that an absorbing support word occur before the final a, so X
is reachable and recurrent. These probability bounds hold simultaneously
for all possible initial and final configurations, of which there are
finitely many.

Here and below constants in errors may depend on the automaton and epsilon,
but not on the long word or its length. The estimates also allow a bounded
initial word and deleting an initial epsilon-fraction of each long piece.

### 2a. Boolean supports

Supports of the digit products form a finite monoid S of binary relations.
It contains no zero relation, since a zero product would give h=-infinity
on that word. Choose an idempotent E in the minimal ideal and a nonempty
word e representing it. The local monoid ESE is a group: for R=EXE,
minimality gives E=ARB, and sandwiching by E gives a two-sided inverse
in the finite monoid with identity E.

For clarity, the inverse assertion follows without cancellation: write
E=A' R B' with A',B' in ESE. In a finite monoid a product equal to its
identity makes each factor a unit (a one-sided inverse is two-sided).
Hence R is a unit.

The reflexive classes of E form a finite partially ordered set; their
rows beta_i are its principal upper sets. Any E-row is a union of these
rows. One proof is to factor E=E^k for arbitrarily large k: a repeated
vertex is reflexive, so every edge factors through a reflexive class.
A relation R in ESE permutes the rows beta_i, preserving their inclusion
order. To see this, its inverse transports principal upper sets back;
a decomposition of the image into two proper upper sets would pull back
to such a decomposition of a principal set. Principal sets are precisely
the nonempty union-irreducible upper sets. The action is therefore a
permutation. Its finite order gives paths both ways between a class and
its image, so they belong to the same SCC of the original support graph.

At an occurrence of e the occupied reflexive classes form an upper set I.
For every later word X, their rows are transported by the permutation
induced by EXE; they cannot merge or die. For a fixed exit word z put

    lambda_z(I)=max {Lambda_C(i): i in I,
                    beta_i has a z-path to a final state}.

Every relevant maximum is nonempty, since h is finite on every word.
Here C(i) is the original support SCC containing class i. Such a component
is killed by no word: EXE transports i inside C(i), and a path between
vertices of the same SCC cannot leave that SCC and return. Thus all the
rates Lambda_C(i) below are defined. Classes transported by the group
remain in the same C and retain their rates.

### 2b. Rates inside a surviving SCC

Let C be a strongly connected digit-support component such that no binary
word kills all paths restricted to C. For a word w let F(w) be the largest
finite weight of its C-product and f(w) its smallest finite weight. Then

    F(uv)<=F(u)+F(v),  f(uv)>=f(u)+f(v),  0<=f<=F<=B|w|.

Define Lambda_C=inf_H E F(U_H)/H, where U_H is uniform on binary H-words.
For every eta>0, with probability tending to one every finite entry of the
C-product of U_N is at least (Lambda_C-eta)N.

Here is the sparse part of the argument, since strong connectivity by
itself is not a license to call every product positive. Apply the preceding
minimal-ideal construction within C. Its reflexive classes are an antichain:
if i<j, a path from j to i would induce an order-preserving finite permutation
sending j below itself, impossible on a finite poset. Strong connectivity
also makes the induced permutation group transitive on these classes.

Let d(w)=F(w)-f(w), and s=inf_H E d(U_H)/H. Subadditivity and boundedness
imply d(U_N)/N -> s in probability. For the upper tail, split U_N into
independent H-blocks and use the variance bound for bounded independent
variables, then take H with E d(U_H)/H close to s. The lower tail follows
from E d(U_N)/N>=s and 0<=d(U_N)/N<=B: an upper tail above s+eta' with small
probability leaves at most (eta'+B times that probability)/eta mass below
s-eta. Thus both tails can be made small.

Suppose s>0. Trim each of n+1 independent long H-blocks to occurrences of
the idempotent word e within eta H of either end; the failure probability
is exponentially small in H. Between successive occurrences, each reflexive
row class is transported by a permutation. Its best path weight is additive
under concatenation up to a fixed error B|e|: the last e can reroute a best
path to every vertex in its transported row at that cost. Choose a fixed
junction word for each permutation of the transitive group and join the
blocks using independently uniform choices. Ignoring the trimming and
junction errors, the lineage weight vector is a sum of independently
uniformly permuted block vectors (conditional on the block vectors).
If Var(v)=sum_i(v_i-mean(v))^2, transitivity gives

    E_pi Var(u+pi v)=Var(u)+Var(v).

Hence expected variance of the sum is O(n r B^2 H^2), with r classes. The
actual lineage weights differ coordinatewise by O(n eta H)+O(n), after
choosing eta small. A spread at least s(n+1)H/2 would force variance
at least a positive constant times s^2 n^2 H^2. Choose n sufficiently
large, then eta sufficiently small: this contradicts the preceding
upper bound on a set of probability bounded away from zero.

The concatenations really have large spread with high probability. For any
fixed junction choices their total added length is at most nJ, and a set of
uniform words of exceptional proportion delta pulls back to proportion at
most 2^(nJ)delta among the independent H-blocks. First fix n and the junctions,
then choose delta small, then let H grow. The already proved concentration
of d and the trimming estimate supply the required probability. This avoids
assuming that the joined word itself is uniform. Therefore s=0.

It follows that some fixed H has E f(U_H)/H>=Lambda_C-eta. Superadditivity
and the independent-block variance bound give f(U_N)>=(Lambda_C-2eta)N
with probability tending to one. This proves the asserted simultaneous
minimum bound, including arbitrary finite entries rather than just one row.

### 2c. Deriving (U) and (L)

A maximizing path changes support SCC at most D-1 times. For (U), discard
the small intervals containing such a change, at cost O(DB epsilon N).
In any remaining interval it stays in one SCC C. If a fixed word kills C,
near-uniform short-word counts force that word to occur in a sufficiently
long ordinary interval, so such an interval cannot support this path. In
a surviving C, choose H with E F(U_H)/H<=Lambda_C+eta. Splitting in each
of H offsets and averaging bounds every path by its length-H window sum,
plus O(BH). Near-uniform window frequencies therefore give its weight at
most (Lambda_C+O(eta)) times interval length plus O(BH).

An occurrence of the global e in this interval factors the path through
an occupied reflexive class in C. Transport its row to the final e. Since
the original path reaches the final output through z, the transported row
can do so too. Its rate is therefore at most the final lambda_z(I).
Summing the interval estimates proves (U).

For (L), first discard a small initial fraction of each separately uniform
piece and find e there. Apply the minimum-entry estimate in 2b to the rest
of that piece for every surviving C and all finitely many support cases.
A union bound suffices; the two long pieces need not be independent. Follow
a reflexive class of the final maximizing rate backwards through the row
permutations. It stays in the same support SCC throughout, so each good
long piece adds at least (Lambda_C-eta) times its length to that lineage.
The last e reaches its entire beta row, and z reaches an accepting state.
All omitted path weights are nonnegative; their omitted lengths cost
O(epsilon N)+O(1) in the rate comparison. This proves (L).

The support map on subsets of states is a finite deterministic automaton.
A fixed absorbing word takes every reachable subset to a terminal SCC:
drive each remaining image state to a terminal component in succession.
For its finitely many cyclic classes C_i choose a word a minimizing
sum_i |C_i a|. For every word v,

    C_i v a = C_(i+|v|) a,

since inclusion holds and a strict inclusion would make v a a better
minimizer after summing over cyclic classes. This proves alignment.
In a finite irreducible uniform-digit Markov chain of period d, every
compatible state has probability bounded below by a common c>0 at every
sufficiently large compatible time; this follows from a positive power of
the transition matrix on each cyclic class. These facts supply the finite
configurations and the steering bound used next.

## 3. Minimum configuration and a common binary suffix

Fix a, e and take z empty if desired. Let r be the length-s binary word
s=a-length+e-length+z-length spelling a e z; increase the fixed suffix if
necessary so s>=1. Leading zeros in this low suffix are retained.
Among every reachable recurrent support state X choose X0 minimizing the
rate after a e and exit z. Put

    alpha=lambda(X0)-W.

The number alpha can have either sign. Choose a fixed canonical top word
tau taking the initial support to X0, and let d be its support period.
If the arbitrary intervening low word has length m, choose the free high
bit length L in [3m,3m+d) with L+m=0 mod d. The alignment property implies
that, for every such intervening word u, a fraction at least c>0 of the
free L-bit strings v satisfy

    support(tau v u a)=X0 a.

Thus their final configuration is the minimizing one. The constant c
depends only on the automaton, not on u,m,L or the approximation errors.

## 4. Actual positive integers with either drift and that suffix

Let eta be the first s Collatz parities of the integer r (including r=0
as a residue, not as the positive starting integer). Fix p=1/2 or p=3/4.
Take K independent Bernoulli(p) bits sigma, put m=s+K, and take the inverse
parity residue R of the word eta sigma eta of length m+s. If Q is uniform
on the integers whose canonical top word is tau followed by L free bits,
define

    n=Q 2^(m+s)+R.

Then n mod 2^s = T^m(n) mod 2^s = r. The first m parities are eta sigma.
If o is their odd count, the exact affine identity gives

    T^m(n)=3^o Q 2^s + T^m(R),
    0<=T^m(R)<2^(s+1)3^o.

The upper bound follows from the usual affine offset sum, whose terms after
dividing by 3^o are bounded by the geometric sum of 2^(-j-1). All numbers
on the segment are positive and greater than 1, since even dividing by 2
at every step leaves Q 2^s. No integer-orbit normality is assumed.

Writing ell for canonical digit length,

    ell(T^m(n))-ell(n)=o log_2 3-m+O(1),
    ell(n),ell(T^m(n))<=C m+O(1).

With probability tending to one o/m->p, and both odd and even step counts
are at least c_p m. Thus p=1/2 gives contraction by at least kappa m bits,
and p=3/4 gives expansion by at least kappa m bits, for some kappa>0.

The source's free high bits are uniform. Its biased low middle bits have
nearly uniform fixed-window frequencies on every fixed macroscopic
partition with probability tending to one. To justify that consequence of
pointwise block mixing, partition each macroscopic interval into fixed
large H-bit chunks. Their marginals approach uniform away from the initial
fixed parity prefix; for uniform H-bit chunks the mean absolute error of
J-window frequencies is O(sqrt(J/H)). Average the errors and use Markov;
independence of chunks is unnecessary. Then let H grow. The fixed first
and final parity blocks lose only boundedly many boundary bits.

The endpoint, after removing its common s-bit suffix, has form

    Z=3^o Q+C_R.

Its low L bits are exactly jointly uniform, since 3^o is odd and Q runs
over a complete interval of 2^L consecutive values. Its high part
floor(Z/2^L) ranges approximately uniformly over an interval of length 3^o.
For any fixed Delta, all but a bounded number of its high leading bits
can be chosen as one jointly uniform piece up to total-variation error
O(2^(-Delta))+O(3^o/2^L): choose the number of retained low bits of this high
part to be floor(o log_2 3)-Delta. Each interior high-part value has a
number of preimages differing from 2^L/3^o by at most one, and at most two
incomplete residue cycles remain on reducing modulo the retained power
of two. This proves the stated bound directly. The two endpoint pieces
may be dependent. Their lengths total ell(endpoint)-O(Delta+|tau|+s).

An absorbing support word occurs in the exactly uniform low L-bit piece
with probability tending to one. Consequently the endpoint configuration
before the common a e z is reachable and recurrent. Its alpha is at least
the chosen minimum alpha.

## 5. The contradiction

Choose p=3/4 when alpha>=0 and p=1/2 when alpha<0. Fix the steering constant
c before choosing any error tolerances. Choose Delta, the rate-lemma errors,
window lengths and frequency tolerances so that every bad event together
has probability less than c. Then take m sufficiently large. The source
has the minimizing configuration on a set of probability at least c,
conditionally on every parity word; the preceding normality, drift and
endpoint properties therefore have a simultaneous realization.

Subtracting W ell+C from (U) and (L) at that realization gives

    g(n) <= alpha ell(n)+epsilon C_A m+C_epsilon,
    g(T^m(n)) >= alpha ell(T^m(n))-epsilon C_A m-C_epsilon.

The weak/strict inequalities along the actual integer segment give

    delta c_p m <= g(n)-g(T^m(n))
      <= alpha(ell(n)-ell(T^m(n)))+2 epsilon C_A m+2C_epsilon.

The term with alpha is nonpositive: select expansion for alpha>=0 and
contraction for alpha<0. Choose epsilon<delta c_p/(4C_A), then let m grow.
This is impossible. The statement follows.

## 6. Controls, exact scope, and what remains

The proof uses both freely chosen expanding and contracting integer
segments. The calibration n -> 3n+1 supplies no contracting family, so its
negative-slope scalar certificate is not contradicted. The even-only
terminating subsystem supplies no expanding family, so its positive-slope
certificate is not contradicted. Actual 3x-1 and 5x+1 cycles already rule out
these certificates; the smoothing mechanism transports to their nonzero
increments without giving a false cycle-exclusion conclusion.

Affine max-plus automata are covered by homogenization, including a
constant-only path. The proof never inserts a fictitious floor at zero.
Finite lexicographic coefficient comparisons reduce to real max-plus
comparisons by choosing a sufficiently small positive rational value for
the formal infinitesimal in the finite list of comparisons, so that
particular finite lexicographic repair does not evade this obstruction.
No assertion about arbitrary context-dependent vector orders follows.

The ordinary sum-product real-matrix construction is still open. Taking a
logarithm of a sum-product automaton does not turn it into a finite max-plus
automaton. Margins can shrink, signs can cancel, and no analogue of the
uniform-drop contradiction above has been supplied for that remaining class.
