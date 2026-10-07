---
name: theory/models_computation/L67_transducer_dk_rederivation/_proof
desc: |
  Proof of L67: the value-based acceptance invariant through the
  generic operation pipeline (the encoding lemma), the bridge from
  language equality to arithmetic set equality, correctness of the
  one-step carry automaton, and the reduction of the isomorphism
  claim to the machine checks that the evidence re-establishes on
  every run.
tags: []
sources: []
created: 2026-07-23T16:40:00Z
updated: 2026-10-07T20:08:03Z
---

# theory/models_computation/L67_transducer_dk_rederivation/_proof

[[theory/models_computation/L67_transducer_dk_rederivation/_index|..]]

***

The claim asserts an isomorphism between specific finite automata,
per rig and per reached level. The proof therefore has two parts of
different kinds: a hand proof that the construction MEANS what the
statement says -- that language equality of D_k^A and B_k is exactly
set equality of the arithmetic sets they present -- and a machine
part, the checks themselves, which any reader re-establishes by
running the evidence. The hand part is below; nothing in it depends
on the outcome of any particular run.

## Step 1: the pair encoding and value-based acceptance

A pair (x, y) of integers >= 1 is represented by any word over the
pair alphabet {0,1} x {0,1} whose track-1 bits, read LSB-first,
evaluate to x and whose track-2 bits evaluate to y; the word length
is any L >= max(|enc(x)|, |enc(y)|), the shorter track padded with
trailing zeros. A single value n in Z_{>=1} is represented
canonically: a nonempty word over {0,1} whose last letter is 1.

Call a relation automaton VALUE-BASED when it accepts a pair word w
if and only if (val_1(w), val_2(w)) lies in the intended relation --
membership depending on the decoded values only, not on the amount
of padding. The construction maintains this invariant through every
operation:

- **Products, unions, intersections** act pointwise on letters and
  preserve value-based acceptance directly (the padding of the
  operands is the padding of the result).
- **Composition and projection** existentially quantify a track. The
  witness track may need more columns than both visible tracks (the
  intermediate value can be larger than either endpoint), so the raw
  product-and-project automaton can reject a short encoding of a
  pair it should accept. The TRAILING-PAD CLOSURE repairs exactly
  this: accept a state s iff the all-zero-letter path from s reaches
  acceptance. Closing under trailing pad is precisely closure of the
  language under the padding quotient, and it restores value-based
  acceptance. This closure is the only padding-sensitive operation
  in the pipeline; every padding or canonicity error the
  construction could make is confined to it.

## Step 2: the one-step carry automaton is T_rel

T_rel = {(x, T_{m,b}(x)) : x >= 1} splits over the parity of x. The
even branch is the shift y = x/2: bit i of x equals bit i-1 of y,
checked by a one-bit pending state. The odd branch is the identity
2y = m x + b: reading LSB-first, the automaton performs the long
multiply-add m x + b with an exact integer carry (the carry may be
negative for b < 0; the arithmetic is floor-division exact) and
compares the produced bit stream against the track-2 bits shifted by
one position. Both branches are deterministic on the pair alphabet;
their union, restricted to x >= 1, is T_rel. The carry values are
bounded (|carry| <= m + 1 suffices for both signs of b), so the
state space is finite and the minimized sizes are as recorded: 9
states for m = 3 (both signs of b), 11 for m = 5. Correctness of
this automaton is a finite statement about a finite machine; the
evidence checks membership against direct T-arithmetic exhaustively
on an initial segment (and at offset pairs that exercise every carry
state), which covers every reachable state and transition of the
minimal machine many times over.

## Step 3: bridge from language equality to set equality

By induction over the operation tree, using Step 1's invariant at
every node: R_j is value-based for the relation
{(x, T^j(x)) : x >= 1}; LT is value-based for {(x, y) : y < x}
(the 3-state LSB-first comparator: the last position where the
tracks differ decides, ties propagate); hence R_j cap LT is
value-based for {(x, T^j(x)) : T^j(x) < x}, its projection S_j is
value-based for {x : T^j(x) < x}, and the union over j <= k is
value-based for the arithmetic set D_k. The final intersection with
the canonical filter (nonempty, last letter 1) turns a value-based
single-track automaton into the automaton of CANONICAL encodings:
its language is exactly {enc(n) : n in D_k}. B_k presents its set in
the same canonical convention. Therefore: language equality of D_k^A
and B_k is exactly set equality of the two arithmetic sets, and
isomorphism of minimized canonical forms is exactly language
equality. A machine check of the isomorphism is a machine check of
D_k = (the set B_k presents), with no residual encoding slack --
which is what makes the isomorphism evidence meaningful.

## Step 4: what the machine establishes

Per rig and per k up to the certified horizon, the evidence
(re-)establishes: (i) the one-step automaton agrees with direct
T-arithmetic on the exhaustive range of Step 2; (ii) each ladder
automaton R_j agrees with direct j-step orbit pairs on spot checks
through every level; (iii) the exact minimal sizes |R_j| equal the
statement's table, including the (3,+1)/(3,-1) identity at every
reached j; (iv) D_k^A and the independently constructed B_k have
equal minimized canonical forms; (v) both agree with a fresh
direct-orbit oracle on an exhaustive integer range. By Step 3, (iv)
is set equality of the presented sets; (i), (ii) and (v) anchor both
sides to orbit semantics computed with no automata at all. The
mutation legs (a corrupted one-step transition and a skipped pad
closure must each break the checks) establish that the harness can
detect a false pipeline -- in particular that the checks exercise
the one padding-sensitive operation of Step 1.

## Step 5: the wall

The composition ladder computes R_{j+1} = R_j o T_rel by product over the shared
track followed by subset construction; the subset construction's intermediate
state count is capped (400,000 states). The cap trips inside composition --
before minimization -- at j = 7 for the m = 3 rigs and j = 6 for (5,+1); the
certified horizons k <= 6/6/5 are the last fully-built levels. This is a
resource fact about THIS pipeline, not about D_k: the minimal sizes |R_j| grow
by a factor of roughly m per level while the pre-minimization subset blow-up
does not stay that small. Composing in the
reversed order (T_rel o R_j) is strictly worse (wall at j = 5 for m = 3) --
recorded as a dead end on the
[[research/models_computation/transducer_dk_rederivation_l67/doors/close_the_algebra_free_gap/_index|close_the_algebra_free_gap]]
door, where the routes past the wall (and the one that is not a route) are
cataloged.

## Remarks

**Remark 1 (independence, stated exactly).** "Algebra-free" means:
no parity-prefix algebra -- no per-class affine data (a, rho), no
Terras-style class-to-word machinery -- anywhere in the D_k^A
pipeline. The pipeline shares generic single-tape DFA infrastructure
(minimization, product, canonical forms) with the algebra route as
INFRASTRUCTURE; independence is claimed for the derivation, not the
DFA library. The comparison target B_k is built FROM the algebra;
that is the point of the cross-validation, not a leak in it.

**Remark 2 (what is NOT claimed).** No uniformity in j or k: the
growth ratios and the (3,+1)/(3,-1) size identity are finite-data
observations at the reached levels. No convergence content: D_k
regularity and its presentations are structure facts about the
coefficient layer of the map, equally true for the divergent-looking
(5,+1) rig and for both signs of b.
