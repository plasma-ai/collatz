---
name: research/g0_cycles/higher_support_literal_descent/source_refinement/refinement
desc: "Finite native root graphs, early repeated-state decoding and literal controls leave nontrivial ordinary-source nonemptiness open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/source_refinement/refinement

***

This is a tested construction aimed at GAP 3 and at the ordinary decoder
in GAP 1. It is not asserted to be a universal supplier.

For a proper source arc u of length d<K, let P=m^d, R=2^s and
D_u=R-P. Its fixed point is

    z_u = b*C_u/D_u = (R*x_(i+d)-P*x_i)/D_u.

Keep positive roots. If q is the source's reduced denominator, put
g=gcd(q,abs(D_u)). Project z_u to positive points h/g with h odd. The
nearest-point version retains only the closest point; the repaired
version retains both adjacent positive odd points. Each seed has
denominator dividing q. For an ordinary source it is an actual odd
integer before any decoding.

For a seed n, run d literal odd-map steps. A positive nontrivial return
has primitive period at most d<K, so its rank is below the original
source without any maximum comparison. If it does not return, compute
the fixed point of its actual length-d return word. A root of the wrong
sign terminates that branch. Otherwise project again, now with
g=gcd(denominator(n),abs(D_new)). This never increases the conductor.
The fixed-length root bound makes exhaustive finite graph traversal possible; it is not an existence claim.

### Fixed-state consumer

[[theory/g0_cycles/L2558_finite_return_root_graph/_index|The finite-root theorem]] proves that a positive-forcing fixed projection is an actual return, and bounds the fixed-length native refinement graph. These facts permit finite exhaustive traversal, not a nontriviality conclusion.

The sign hypothesis matters. For 3x-1, n=3 and d=10, the actual word
is (3,1^9), the endpoint is 1 and the positive fixed point is
173051/54953. Its nearest odd projection is again 3 although it does
not return. Here lambda>1, so the proof above does not apply.

### Nearest projection: exact successes and a trapping failure

On the retained fifteen-phase source, the proper arc 11123 gives the
closed target

    (227,347,527,797,601)/13,

of primitive period five. It cancels 186793. This is a rational test,
not ordinary-source nonemptiness. On 3x-1 through 17 the test returns
(5,7); the least minus-five cycle has no proper nontrivial period.
On both native 5x+1 sources through 13 and 17 it returns (1,3).
Negation transports the minus results to the required negative controls.

Nearest refinement fails on all 89 distinct initial proper-arc
seed/length pairs tested on the eleven-phase offset-59 source: 61
reach a wrong-sign root and 28 reach a refinement cycle. In particular,
at d=3 it has the nonclosing two-cycle

    1 -> 49 -> 1.

The actual word at 1 is 132, with endpoint 29 and root 1829/37;
the actual word at 49 is 147, with endpoint 1 and root 2773/4069.
Both roots are positive. Thus "no false fixed projection" does not
imply termination or an actual return.

### First repair: concatenate the refinement-cycle words — fails here

Concatenating 132 and 147 yields the literal rational six-word 132147
with root 45371/52283. The other rooting has root 1513291/52283.
Both fail ordinary admission on the offset-59 source. Projecting and
refining them gives respectively

    1 -> 411 -> 137 -> 169 -> wrong-sign root,
    29 -> 143 -> wrong-sign root.

This is an actual failure of that repair on the control, not an appeal
to an untested continuity argument. Other controls do not make the
repair uniform: the minus example returns (5,7), while concatenating
the offset-five d=11 refinement cycle leads to a fixed point and its
presented length 22 already exceeds the source's original period 17.

### Second repair: keep both neighboring native lattice points — succeeds

For the first six edges 132112 of the offset-59 source, the endpoints
are 1 and 119. The root is

    (1024*119-729*1)/295 = 2053/5.

Its odd neighbors are 409 and 411. The nearest is 411, which gives
T^6(411)=235. The other is a genuine ordinary target:

    409 -> 643 -> 497 -> 775 -> 149 -> 253 -> 409,
    exponent word (1,2,1,4,1,1).

All six rows and the seam were checked exactly; the primitive period
is six, below the original eleven. Its maximum exceeds the source's
maximum, which is allowed by the fixed lexicographic rank because its
primitive period decreases. The two-neighbor version also keeps the
retained rational five-cycle and the native minus/five control descents.
The extra monotone offset-five source has shorter ordinary returns too.

This changes the construction after the nearest-projection failure. It
does not merely enlarge the target-word enumeration. The repaired map
has at most two successors per state, with complete decoding of every
edge and a conductor grid inherited from one source. Source-conditioned
successful reachability is nevertheless still open.

### Unit-forcing repair of trapping by decreasing seed value — false

One might hope the offset refinement cycles disappear because unit
forcing makes the root update decrease n. That proposed potential fails
on an actual positive ordinary 3x+1 trajectory:

    n=165, d=17, T^17(n)=167,
    word=(4,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3), A=27.

Here D=5077565>0 and the root is 1106233681/5077565. Nearest
projection sends 165 to 217, then to the trivial fixed point 1. The
two neighboring root projections at the first step are both above 165.
Thus even positive unit forcing does not supply a decreasing seed-value
potential. This is a finite ordinary prefix, not a periodic source and
not a counterexample to a stronger source-conditioned trapping theorem.

The exact remaining input is: from a hypothetical least ordinary source,
some proper-arc projection branch reaches a nontrivial literal return
before any wrong-sign exit, useless graph cycle, or a trivial return.
The no-false-fixed-state lemma is only a consumer. Finite branching and
integer seeds alone do not prove this input.

## Refinement cycles and early actual returns

**False:** every nonreturn positive-unit refinement branch is acyclic.
For ordinary seeds 231 and 285 and d=17, actual iteration gives

    seed  endpoint  actual word
    231   233       (1,1,2,1,1,2,6,1,1,1,1,2,2,1,2,1,1)
    285   283       (3,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2).

Both exponent sums are 27. The respective return roots are
1441352971/5077565 and 1178670569/5077565. Their neighboring odd
integers are (283,285) and (231,233). Thus 231 -> 285 -> 231 is an
exact refinement cycle, although neither seed returns under T^17 and
neither prefix has an earlier repeated state. The full finite graph
through the root bound has this two-vertex cyclic component; it is not
closed. Its other edges exit it. Nearest rounding takes
231 -> 283 -> 1, and 285 -> 233 -> a wrong-sign root.

The two roots sum to 516, so their arithmetic trace center is the even
integer 258. Its adjacent odd projections also do not supply a lower
nontrivial cycle: nearest refinement from 257 goes through 415,5,1;
from 259 it goes through 365 to a wrong-sign root. This is a test on
ordinary prefixes, not a counterexample about phases of one ordinary
periodic source. It blocks a trace-based automatic admission inference
at precisely that broader domain.

**False before repair:** every closed component without an exact
length-d return is a genuine nonreturn trap. For 3x+17, d=3, the set
{1,5,7} is closed under both neighboring projections:

    1: word 252, root 2533/485, neighbors 5,7;
    5: word 525, root 3961/4069, neighbor 1;
    7: word 117, root 323/485, neighbor 1.

But the actual map has 1 -> 5 -> 1, of period two. Testing only
T^3(n)=n misses this cycle because two does not divide three.

**Proved decoder repair:** inspect all d+1 actual values, and accept
the first repeated value. If its first two occurrence indices are
i<j<=d, the intervening segment is an actual primitive cycle of period
j-i<=d, with every row and closure already checked. A finite transient
is harmless here because an actual return, rather than just a long
transient, has been exhibited. For proper d<K this is a strict period
drop. For d=K the actual primitive rank is checked separately. A
unit-forcing fixed point 1 is always rejected as a nontrivial target.

The repaired decoder removes the displayed false trap. Its first test
on all 210 pairs b=1,3,...,59 and d=2,...,8 for 3x+b found no closed
nonreturn component. This finite test does not prove that all closed
components contain an early actual cycle. The latter assertion is
**open**, and even a proof would allow all exits to be wrong-sign or
trivial. An attempted convex-hull proof stops because F(n)=T^d(n) lies
between n and its positive return root, but need not be one of the
vertices of the component. Even actual invariance under T^d would only
bound a cycle period by d times a set's size, not by d.

The bound and graph construction also ran on 5x+1 and 3x-1. Positive
forcing is essential to the no-false-fixed-projection lemma from the proper-arc analysis;
the negative-control counterexample there is not removed by this bound.

## Source means and original-rank checks

This test changes the decoder, not the set of initial words or means.
It starts with the source_traces projection rule's existing arithmetic
and harmonic means, corrections -1,0,1, and both native neighboring
points. It then exhausts the finite root-refinement graph, using the
repaired early-return decoder. No target word is an input. Conductors,
all literal rows, primitive periods and original ranks are checked.

On the eight-phase source 11311213, the same twelve initial seeds have
only seventeen reachable states: thirteen refinement states, one
wrong-sign exit and three prefixes reaching the fixed point. There is
no lower nontrivial return. Restoring the original conductor 233 at
each refinement gives exactly the same graph. This rules out that
particular repair on this test; it does not rule out native selection
from a different source-dependent center. In particular the already
held target 12121222 with maximum 4201/233 remains a lower return for
this source, just outside these seed graphs.

For the retained fifteen-phase source, the reduced length-five graph
has 78 states and four distinct primitive five-cycles. Besides the
already held harmonic seed 323/13, the refinement actually closes

    1069/13 -> 557/13: target word 22121, maximum 557/13;
    2389/13 -> 341/13: target word 21113, maximum 905/13;
    4479/13 -> 383/13: target word 12131, maximum 665/13.

These arrows are refinement arrows, not Collatz edges. The retained
JSON and replay record the actual target rows separately. All four
targets cancel 186793 completely and retain exactly conductor 13.
They meet the retained rational-source test, not ordinary-source
existence.

The full length-fifteen harmonic graph supplies two changed
same-count primitive returns, reached from the harmonic +1 projection
78829035/2428309:

    via 45274603/2428309:
      v1=(1,1,1,1,1,1,4,1,3,2,1,2,2,1,2),
      maximum 540937673/2428309;
    via 45274605/2428309, then 78829037/2428309:
      v2=(2,1,2,1,3,1,1,2,1,2,1,1,2,3,1),
      maximum 182087333/2428309.

Both maxima are below the original 2188171493/2428309. Both retain
the entire conductor 2428309. They establish actual rational rank
decrease, not cancellation of 186793 by these
particular two targets. Their relation to the E consumer is tested
in the rounding-box analysis, rather than inferred from a smaller rational maximum.

Ordinary controls: the offset-59 source's unchanged mean seeds now
reach four primitive six-cycles, fully ordinary, below its original
period eleven. For 3x-1 through 17 they reach the 5,7 cycle; through
5 there is no lower nontrivial return. For 5x+1 through 13 they reach
the 17,43,27 cycle of the same period and smaller maximum; through 17
this mean-seed graph supplies none. Negative 3x+1 controls are the
literal reflections of the 3x-1 checks under x -> -x. None of these
passes uses even-even source totals or a repetition to alter rank.
The procedure still supplies no universal lower return on the
hypothetical ordinary unit-forcing domain.

## Minimum-incidence construction

[[theory/g0_cycles/L2559_minimum_arc_root_bound/_index|The minimum-arc bound]] gives a complementary root below b(K-1) and full native conductor removal when the deleted exponent is one.

The first tests isolate the remaining failure:

* Retained source: z=4836217/3605639, both seeds 1,3; conductor one,
  and both tested prefixes contain only the trivial eventual return.
* Eight-phase source: z=4727/1909, again seeds 1,3 and only that return.
* Offset-59 source: z=132387209/134158679, seed 1; the length-ten
  refinement graph has 71 states and reaches four actual six-cycles.
* 3x-1 through 5 and 17: complementary roots -1 and -817/295 have
  the wrong sign. Their reflected negative 3x+1 cases fail the same
  positive-relative-to-source root test.
* 5x+1 through 13 and 17: roots 7/39 and 1/3 project to 1, and its
  actual two-cycle 1,3 is a proper-period control return.

The stated b(K-1) proof is for multiplier three and positive forcing;
the control runs do not silently extend it. Full conductor removal is
therefore not the missing input for this construction on the retained
source. Its missing input is a source-conditioned way to prevent all
branches from producing only the trivial return. Real spacing of the
retained source does not do that: the proper-arc analysis already verified its minimum
odd-phase gap exceeds two.
