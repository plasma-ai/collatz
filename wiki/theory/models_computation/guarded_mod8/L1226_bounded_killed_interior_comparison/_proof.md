---
name: theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison/_proof
desc: "Bounded killed interior components admit a summable macro expansion and a conditional guarded comparison. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T23:53:22Z
updated: 2026-10-24T23:53:22Z
---

# theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison/_proof

The wall, Omega_H and exact group fiber S have the definitions in [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_proof|L1222 comparison proof]].

## 5. Killed components: valid reduction, invalid test, and exact counts

### 5.1 What bounded internal products actually give

For this subsection every killed diagonal block has bounded internal
products (the 0/1 case suffices). Fix one word that kills each such block.
Concatenating them gives a common killing word. In a path that stays among
q killed components there are at most q-1 component changes. A sufficiently
long surviving word therefore contains a stretch of length at least a fixed
fraction of its length in one component and avoiding that component's
killing word. Disjoint possible occurrences of a fixed killing word give
an exponentially decaying survival bound for fair bits.

Off-diagonal crossings introduce at most a fixed polynomial in the stretch
length. Thus, for the macro matrix X(W) between two permutation components,
there are C,h and rho<1, depending on the fixed automaton, such that

    sum_(|W|=ell) 2^(-ell) ||X(W)|| <= C ell^h rho^ell.        (KT)

To see the polynomial factor explicitly, sum over the finitely many
component itineraries and their O(ell^q) possible change positions; within
each component an internal product has uniformly bounded entries. Each
surviving itinerary has a long killed-block stretch, giving the exponential
factor. Conjugating by permutation matrices does not increase an entry-sum
norm. This proves summability at the bounded-product scope.

### 5.2 Interior macro comparison

First put both markers in permutation components, so no unaccounted
initial/final killed boundary remains. Enumerate each path by its successive
permutation components, and group all intervening killed components into a
macro word W, including the entering and leaving crossing letters. After
conjugation, its nonnegative matrix is

    Z(W,g)=D_g X(W) D_(g pi(W))^{-1}.

Here the D matrices act only on the permutation components. The exact
expansion is a sum over ordered disjoint macro windows. It is not the sum
over all possibly overlapping windows.

For a fixed cutoff ell_0, replacing disjoint windows by ordered starts
changes the count of a degree-d term by O_(automaton,ell_0)(N^(d-1)).
Indeed any forbidden overlap constrains two of the starts to within
2ell_0, leaving at most d-1 free position choices. Windows crossing the
top/tail junction have the same bound. This is the precise fixed-cutoff
fixed-cutoff estimate; its constants include the window matrices and degree.

For each fixed W and g, an iid top has frequency 2^(-|W|)/|G|. Apply the
Poisson-equation proof from L1222 to the finite chain retaining group
and the necessary look-ahead bits. Future fair bits are independent of the
current group at stationarity. The chain can be periodic, which is harmless
for the Poisson equation. Taking the maximum over starting states gives the
same prefix moment bound. The actual arithmetic top is treated by the two
uniform pieces and the finite number of junction windows.

The discarded weighted macro mass has expectation at most

    C N eta(ell_0),    eta(ell_0)->0,

by (KT). The total weighted macro mass has expectation O(N). Windows
straddling the join of the two top pieces also obey a summable bound:
one of their killed stretches has a long subinterval in a uniform piece;
polynomially many crossing positions and the other piece's dependence do
not remove that exponential survival bound. Conditioning on the fixed
positive-mass mantissa interval multiplies these bounds by a fixed constant.

This is enough for polynomial comparison without interchanging uncontrolled
limits. First bound total weighted mass by C_0 N outside an arbitrarily
small event, using Markov. Then choose the fixed ell_0 so that discarded
mass is at most epsilon N/L outside another arbitrarily small event. A
degree-d term involving a discarded window is at most discarded_mass times
total_mass^(d-1), hence O(epsilon N^d/L)=O(epsilon R N^(d-1)). Choose the
two bad probabilities smaller than the endpoint acceptance probability,
then let R grow. A high-probability statement is not needed for the discarded
mass once these constants have been chosen in this order.

Suppose the periodic tail kills each killed block. A bounded number of
periods kills every path confined to the intervening killed components, so
tail macro lengths have a fixed maximum. Increase ell_0 to include them all.
Then the tail sum is exact and finite.

Let A be the sum of the top-frequency-weighted macro matrices and B_h the
sum for the actual tail entry configuration. The leading degree-d matrix
polynomial is the corresponding marker evaluation of

    sum_(t=0..d) A^t B_h^(d-t) A_len^t B_len^(d-t)/(t!(d-t)!).

The matrix notation distinguishes the operators A,B_h from the scalar
top/tail lengths A_len,B_len. Differentiation inserts
log_2(a)A-mB_h between nonnegative factors. Thus the sufficient finite test is

    log_2(a)A-mB_h >= delta A entrywise,  delta>0,             (K4*)

on the relevant blocks, with a positive observable leading term. A
per-g version implies this after summing g. Noncommuting matrices cause no
sign problem: their order is retained. A sufficiently large fixed cutoff
preserves a strict entrywise margin, because there are finitely many
positive entries of A and the truncated top sums increase to A.
The L1222 maximum-configuration argument, endpoint law and finite-upper
observation now apply. This proves the interior
bounded-killed reduction under (K4*) and actual relevance.

The top operators are rational: one may sum the uniformly averaged killed
transitions by a convergent resolvent, retaining the finite group state.
The tail operators are rational finite sums. Their comparison with log_2(a)
can be certified by an explicit rational lower bound verified by integer
exponentiation. No floating comparison is required.

### 5.3 An unbounded killed block is outside the summable class

In L1217 the middle block has H_0=2S and H_1=0. Its products on 0^ell
have weight 2^ell. A macro is W=1 0^ell 1, of matrix X(W)=2^ell S^ell.
Its iid contribution for a fixed prefix group has magnitude

    2^(-ell-2) 2^ell / |G| = 1/(4|G|).

For |G|=6 this is 1/24 for EVERY ell. The top sum diverges, even though a
1 kills the middle block. There is no geometric weighted truncation and
no finite natural resolvent of the bounded-product type. This is an exact
failure of a bounded-product application to that block, not a counterexample to the
bounded-product lemma. L1217's separate fixed-buffer proof is unaffected.

The finite evidence computes its finite periodic-tail weights as well, but these
cannot turn the infinite top sum into a polynomial-frequency comparison.
This example belongs to the separate unbounded/zero-rate difficulty.

### 5.4 Two valid exact first tests

Replace H_0=2S by H_0=S, leaving H_1=0, the outer S3 blocks and the
crossing 1 edges unchanged. This is the bounded-weight counterpart of the
specified nine-state automaton. For W=1 0^ell 1:

- even ell gives Z(W,g)=D_g R D_g^{-1}, top frequency 1/(3|G|);
- odd ell gives Z(W,g)=I, top frequency 1/(6|G|).

These two permutation matrices have disjoint supports. The exact counts
by prefix group and zero-run parity therefore verify the entrywise test
directly, not merely a scalar total-weight inequality.

The second test is the zero-run-square value, sum r_i^2 over zero runs.
It is the sum of all 0 windows, weight 1 at length one and weight 2 at
every larger length. Its iid rate is

    1/2+2 sum_(ell>=2) 2^(-ell)=3/2.

Its cyclic tail rate is the exact sum of squared zero-run lengths divided
by the binary period. The retained matrices in `comparison_checks.py`
have bounded internal products and realize this value.

| Test | K | Tail denominator/period | Exact positive margin lower bound |
|---|---:|---|---|
| zero-run square | 6 | sum r_i^2=818601, P=545746 | 123701469/136436500 |
| zero-run square | 8 | sum r_i^2=20231362, P=13485010 | 237434402/168562625 |
| bounded killed S3, smallest entrywise margin | 6 | joint period 1091492 | 10707941/818619000 |
| bounded killed S3, smallest entrywise margin | 8 | joint period 40455030 | 39421817/1517063625 |

The logarithm bounds are log_2(3^13)>5151/250 and
log_2(3^17)>26944/1000, checked by integer powers. Complete counts,
including wraparound zero runs and the actual rational tail rather than
the unrelated numerator -1 on a composite denominator, are retained in
the retained exact tables. Both test automata have markers in permutation blocks
and a positive observable term, so the proved interior comparison applies.

### 5.5 Remaining killed-boundary obligation

If a marker starts or finishes in killed components, its boundary path can
multiply the leading coefficient. It cannot simply be discarded as a
lower-order overlap. The interior estimates alone do not prove a statement with arbitrary killed boundaries.

A concrete proposed repair is to choose a common leading word containing
enough copies of a word killing all killed components. A path that never
enters a permutation component then dies in that prefix. L1222 can
make this exact same leading word occur at every actual endpoint. A fixed
long suffix containing enough complete killing tail periods similarly
bounds the last killed boundary stretch. First-entry and last-exit paths
would then range over finite sets, giving explicit nonnegative boundary
markers before applying the interior argument.

What is not proved here is that this choice retains a positive relevant
configuration for an arbitrary given value. It may kill every accepted
path. A wholly killed-support value, or a value whose only accepted
entrance avoids the common killing prefix, is not covered. The required
input is an actual nonzero leading coefficient after the chosen common
prefix and suffix, or a different compatible boundary construction. It is
an accepted-support question, not a consequence of 0/1 internal products.
The two examples above do not have this problem. The general killed-boundary extension remains open
at this exact interface, with a concrete finite first test available for
each supplied automaton.
