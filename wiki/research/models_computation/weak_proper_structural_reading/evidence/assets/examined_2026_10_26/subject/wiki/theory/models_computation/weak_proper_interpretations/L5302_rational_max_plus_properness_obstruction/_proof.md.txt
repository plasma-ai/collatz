---
name: theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/_proof
desc: "Finite integer normalized controls, simultaneous return balancing, and the signed zero-rate contradiction."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L5302_rational_max_plus_properness_obstruction/_proof

***

## Simultaneous recurrence statement

Let finitely many finite max-plus automata have integer finite edge weights.
In each, retain a strongly connected support component that no binary word
kills. Suppose its maximum and minimum finite product-entry weights, divided
by word length, tend almost surely under independent fair binary letters to
the same number lambda_C <= 0. Then there is a common nonempty word p,
with a suitable fixed initial marker, whose repetitions have bounded weight
in every retained component. The word can additionally return a specified
phase in the finite support-group orbit of the marker.

The common-marker and phase clauses matter: choosing a separate small-growth
word in each component would not prove the needed simultaneous bound.

## 1. Boolean marker and bounded normalized row states

For each component C, restriction of word supports to C is a monoid
homomorphism: a path cannot leave an SCC and later return to it. The image
of a minimal ideal under a surjective finite-monoid homomorphism is the
minimal ideal of the image. Thus a word e representing an idempotent of
the global minimal ideal restricts to a minimal idempotent E_C in each
nonkilling component. An alternative construction concatenates individual
minimal-ideal words and takes a common idempotent power. Killable components
have zero restriction at such a marker.

Fix C. The Boolean local monoid E_C M_C E_C is a group. The reflexive
classes Q_i of E_C are an antichain, and the group permutes their rows
beta_i transitively. These are the support facts of L1201, Section C.

In fact every nonempty row of E_C is exactly one beta_i. A row is a union
of beta classes. If row a contained two different such classes, choose
a path from a reflexive q to a (strong connectivity). Then the q row of
E_C X E_C would contain two different beta classes, contradicting the
group's permutation action. This also shows that distinct beta_i are
disjoint: a shared point can be followed along a path to a reflexive point,
which would make two distinct group rows hit the same beta class.

Let H_C be the integer weighted matrix of e restricted to C. Define B_C
as the largest difference between two finite entries in one row of H_C.
This is finite. If a row vector initially has support beta_i, then after
reading any word x followed by e it has support exactly beta_j, for the
permuted j. All contributing pre-e rows of H_C therefore have this same
support beta_j. Every such row has spread at most B_C, so their max-plus
weighted maximum also has spread at most B_C. Normalizing its largest
entry to zero leaves an integer vector in [-B_C,0] on beta_j.

Start an auxiliary integer row with zero on each beta class, and track
its normalized images and current class. These are auxiliary rows for
bounding the internal products; they need not equal the interpretation's
boundary row. Thus arbitrary fixed finite real boundary weights do not
affect the argument. There are only finitely many joint normalized states.
Track the corresponding data for every retained C, and also any desired
finite support phase. The joint control state remains finite. Each row's
discarded maximum is an additive integer coordinate.

Integer weights are essential at this step: bounded real intervals alone
do not give finitely many normalized states.

## 2. A finite Markov control with integrable integer increments

Let m=|e| and read independent uniform binary blocks of length m. Sample
immediately after each block equal to e. Intervening blocks have a
geometric tail. Their product ends in e and hence updates the finite
control from Section 1, while adding a vector Z of integer row maxima.
The absolute increments are bounded by a constant times the number of
letters read, plus a fixed normalization constant, and are integrable.

The phase updates on supports already fixed by E are permutations.
Their reachable set is a finite group orbit. Any closed recurrent class
of the joint finite control projects onto that entire orbit: its image
is a nonempty closed subset under every supported phase permutation, and
the generated action is transitive on the orbit. Consequently one can
choose a recurrent joint state with the required original phase, after
a fixed prefix.

Fix such a state Y. Excursions from Y to its next return to Y are
independent and identically distributed. Each is a nonempty finite word
ending in e. They have finite expected length T: the finite recurrent
control has finite mean return time in sampled steps, and each next
marker has finite mean waiting time. Wald's identity for the underlying
independent block stream, or conditional summation over the sampled
steps, gives finite expected letter length. The total increment vector
Z satisfies |Z| <= A T + A, and hence E|Z| is finite.

For a tracked row in C, its value along the independent input is squeezed
between the minimum and maximum finite entries of the restricted product,
up to its fixed initial row bounds. The assumed almost-sure rate is
therefore lambda_C. Applying the elementary renewal strong law to the
return excursions yields

    E[Z_i] = lambda_C E[T] <= 0

for every tracked coordinate i belonging to C. In particular all
coordinates in a zero-rate component have zero mean, not merely an
upper bound for a maximum of their means.

The almost-sure hypothesis follows from L1201's minimum-rate statement,
including after an integer shift of all letter weights. Indeed bounded
linear entry weights turn its convergence in probability into convergence
of means. For any fixed block size H, subadditivity of maximum entry
weights and superadditivity of minimum finite entry weights, followed by
the strong law on independent H-blocks, bound limsup and liminf by their
respective expected H-block weights divided by H. Let H tend through
values approaching the common rate. Boundary pieces have bounded length.
Thus this use does not condition the minimum-rate lemma on a rare stopping
event or assume that a variable-length return word is uniform.

## 3. Exact integer balancing of return words

For any integrable random vector supported on a countable subset S of
finite-dimensional real space, its expectation belongs to conv(S), not
just its closure. One proof uses a supporting hyperplane if the mean lies
on the relative boundary of the closed convex hull: nonnegative distance
from that hyperplane has expectation zero and must vanish on the support.
Reduce the affine dimension, and repeat. In the remaining affine hull the
mean is in the relative interior, which is shared by a convex set and its
closure. Caratheodory then gives a finite convex representation.

Apply this to the excursion displacement Z. There are finitely many
actual return words w_1,...,w_s and real coefficients theta_j >= 0 with
sum theta_j=1 and

    sum_j theta_j Z(w_j) <= 0 coordinatewise.

This is a feasible finite system of rational linear inequalities, since
all Z(w_j) are integer vectors. It has a rational feasible point. Clear
denominators to get nonnegative integers n_j, not all zero, such that

    sum_j n_j Z(w_j) <= 0.

Every w_j returns the full normalized control, its class permutations,
and the chosen phase to Y. Therefore the concatenation

    p = w_1^(n_1) ... w_s^(n_s)

also returns to Y, with nonpositive increment in every tracked row.
There is no unproved exchange of max and expectation here: the row
maxima are exactly the additive coordinates of the finite control.

## 4. Bounded powers and arbitrary internal sojourns

Let v_i be the normalized row at Y on beta_i. Since p returns the class
and normalization, v_i M_p = g_i+v_i with g_i<=0. Hence

    v_i M_p^k = k g_i+v_i <= v_i.

For each a in beta_i, the unit row at a is bounded above by v_i-v_i(a).
Monotonicity implies a uniform upper bound on every entry of M_p^k
starting in beta_i. An arbitrary internal path segment in the infinite
periodic word ppp... has a prefix and suffix of at most two periods until
it meets marker boundaries, and between them consists of full periods.
The finite ends add a fixed cost; all intervening full periods have the
uniform bound just proved. Thus every such internal sojourn in each
retained C has bounded weight independently of its length.

## 5. Transfer to the final exit

The signed-shift argument below forces a minimum exit rate alpha=0
for a putative proper weak interpretation, conditional on L1201's
expanding positive-integer family and upper/lower comparisons. Choose the
support immediately after the final marker at such a minimum configuration;
this is fixed by E and supplies the phase used above. Retain all nonkilling
components with lambda_C<=0. The construction gives a fixed prefix tau'
ending in that phase and a common period p returning it. Append the fixed
exit suffix z.

For a contributing path on tau' p^k z, a long sojourn in a killable
component cannot span the marker. A long sojourn in a positive-rate
component would, at an occurrence of e, factor through an occupied
reflexive class. Transport that class to the final marker. Its SCC does
not change, and the contributing path exits by z, so it would be included
in the exit maximum alpha=0. This is impossible. Every remaining long
sojourn lies in a retained component and is bounded by Section 4. A path
changes SCC at most D-1 times; short sojourns, crossings and fixed ends
have bounded total weight. Thus V(tau' p^k z) is uniformly bounded,
contradicting properness as k tends to infinity.

Clearing a common denominator gives the same conclusion for signed
rational finite digit weights. This is a conditional exclusion of such
tropical weak proper interpretations, not a construction and not a proof of bounded Collatz
orbits. The finite-control lemma, simultaneous balancing, selected phase,
and transfer to the final exit all require adversarial checking before
this is treated as a dependable downstream premise. Signed real or
algebraic tropical weights do not follow from the finite-control argument.


## 6. Signed-shift interface and zero rate

The exact premises consumed from L1201 are its Sections C and E (finite
Boolean idempotents, occupied-class transport, the common finite-entry
component rate, and starting upper and ending lower estimates), Section D
(short-window smoothing for its finite Terras family), and Sections B and F
(actual positive integral endpoints, finite support matching, and expansion).
They are used as author-recorded premises, not as independently verified
facts. No strict rule-removal conclusion from Section G is used.

Multiply rational digit weights by a common positive denominator. Add an
integer K to every finite digit weight so that they become nonnegative;
fixed boundary weights may also be shifted by constants. Then

    V_plus(w) = V(w) + K |w| + constant.

Supports and occupied exit classes are unchanged. Every component rate and
every nonempty exit maximum increases by K. Applying the component and
value estimates to V_plus and subtracting the deterministic length shift
therefore supplies those estimates for V with its signed rates. The proof
of those estimates uses only bounded fixed boundary costs, so real boundary
weights introduce no additional issue. V_plus is not asserted to be weak.

Minimize the signed exit maximum over the reachable terminal support
configurations used in L1201 F, and call it alpha. The exit sets are nonempty
because all canonical values are finite. That section supplies arbitrarily
large actual finite segments with endpoint binary lengths l_0,l_1 such that

    V(x_0) <= (alpha+C_A epsilon) l_0 + C_epsilon,
    V(x_1) >= (alpha-epsilon) l_1 - C_0,
    l_1-l_0 >= k/256,        l_0,l_1 <= 50k+C_epsilon.

Use weakness of V, not V_plus. If alpha>0, choose epsilon small compared
with alpha and let k grow to obtain a contradiction. If alpha<0, choose
epsilon so that alpha+C_A epsilon<0; the starting bound contradicts
properness on arbitrarily long binary words. Hence alpha=0. Sections 1--5
supply a bounded infinite family in precisely this exit configuration,
contradicting properness again.

The quantified conclusion is an exclusion of a finite certificate class.
The finite expanding family is not promoted to one infinite divergent orbit.
