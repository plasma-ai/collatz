---
name: theory/g0_cycles/L2118_proper_run_swap_minimum_descent/_proof
desc: "The complementary zero subset preserves the first B, turning a strict numerator decrease into a strict cycle-minimum decrease."
tags: []
sources: []
created: 2026-10-26T17:20:00Z
updated: 2026-10-26T17:20:00Z
---

# theory/g0_cycles/L2118_proper_run_swap_minimum_descent/_proof

***

Write the unreduced map of a word R at forcing one as
F_R(X)=(p_R X+c_R)/q_R. At forcing d it is
(p_R X+d c_R)/q_R. Concatenation satisfies
c_(UV)=p_V c_U+q_U c_V. A mixed word has c_T>0, so its positive
fixed point d c_T/D forces D=q_T-p_T>0. This D is odd and coprime
to six.

## The distinguished first block

For either coordinate A(X)>X on positive values. Thus a global minimum
cannot follow A. It follows B. In the W coordinate, B strictly decreases
every positive value, so the next letter is A.

For the Y coordinate put b=d c_B/(r-s)>0. If a cycle minimum were at
most b, its predecessor cannot be A. A predecessor x>b under B has
B(x)>b, while a predecessor x<=b has B(x)>=x. The only remaining
possibility is that the minimum and its predecessor are both b. Following
predecessors would force every letter to be B, contrary to the mixed
word. Hence every cycle value exceeds b, B strictly decreases, and the
minimum again precedes A.

Rotate to the B immediately before a selected global minimum x_1, with
starting value x_0. Every maximal A-run now belongs to a disjoint linear
block B A^(k_j); none crosses the cut. The first block contains the
initial B. Swapping all these blocks to A^(k_j) B changes T into its
left rotation by the initial B. This follows at each A-run boundary:
the preceding B moves to its end, while the interiors of both letter
runs keep their order. The rotated fixed point is the actual ordinary
source value x_1.

## Exact additive defects

For k>=1, put E_k=(p^k-q^k)/(p-q). Unrolling A gives
c_(A^k)=c_A E_k. Therefore

$$
c_{BA^k}-c_{A^kB}
=c_A(r-s)E_k+c_B(p^k-q^k)
=\kappa E_k,
$$

where kappa=c_A(r-s)+c_B(p-q). Its value is (r-s)K in W and
288K in Y, so it is strictly positive in both cases.

Replacing one block in P (B A^k) Q changes c_T by
-q_P p_Q kappa E_k. All replacements have unchanged linear parts.
Since the blocks are disjoint, these changes add even when several
blocks are replaced. For a subset J the edited word T_J thus has

$$c_{T_J}=c_T-\sum_{j\in J}\delta_j,\qquad \delta_j>0.$$

The full replacement is a rotation, so

$$d\sum_j\delta_j=D(x_0-x_1).$$

This proves the full-set congruence. If a proper nonempty I satisfies
the congruence, so does its nonempty proper complement. Select the one
called J that omits the first block. Then T_J still begins with B.

## Integrality, positivity and the smaller minimum

The edited word has the same counts and conductor D. Its starting value
is d c_(T_J)/D and is integral by the chosen congruence. It is positive:
the word still contains an A, all offsets are nonnegative, and its
unreduced offset is therefore strictly positive.

Every rotated fixed point of T_J has denominator dividing the same odd
D. From one integral phase, applying the next map produces a rational
number with denominator dividing a power of two. These two denominator
conditions force the next phase to be integral. Induction gives all
ordinary phases. Positive affine maps preserve positivity throughout.

Since J is nonempty, its positive defects give x'_0<x_0. Its initial B
is unchanged and has strictly positive slope. Consequently

$$\min(T_J)\le x'_1=B(x'_0)<B(x_0)=x_1=\min(T).$$

No new target is assumed integral in this comparison: integrality was
proved from its exact conductor divisibility. The strict minimum decrease
also proves that the edited cycle is not a rotation of the original.

Finally, there are only finitely many words with any fixed A and B
counts. An occupied cell has a representative with smallest ordinary
cycle minimum. For this representative a nonempty proper zero subset
would contradict the preceding decrease. Thus its full set is the only
nonempty zero subset. This necessary alternative is not ruled out here.

The rank decrease is internal to the macro cell. Counts are unchanged;
the primitive period might or might not decrease. Turning this consumer
into exclusion needs a unit-forcing theorem that supplies a proper subset
or treats the minimal zero-sum alternative. A literal half-cell target
and arbitrary-source coverage require their own arguments.
