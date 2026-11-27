---
name: theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_proof
desc: "Entropy proves finite-state conditioning; stationary envelope widths give deterministic rates."
tags: []
sources: []
created: 2026-10-27T11:50:49Z
updated: 2026-10-27T11:50:49Z
---

# theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_proof

***

Standing: author derivation, not independently examined. This lemma concerns
word dynamics. It supplies no Collatz comparison without a separate arithmetic
consumer. It does not assume L5342 Sections 3, 4, or 7.

## 1. Uniform fairness survives finite-state conditioning

A family of binary words of lengths N is uniformly fair if, for each fixed
block length J and each eta>0, every interval of length at least eta*N has
sliding J-block frequencies tending uniformly to 2^(-J). Let Q be a fixed
finite deterministic automaton, with q_(k+1)=delta(q_k,b_(k+1)).

Every such run reaches a bottom strongly connected component in o(N) time.
Indeed from every non-bottom state there is a word taking it into a bottom
component. Concatenating words that remove the currently surviving transient
images gives one word taking *all* states into the union of bottom components.
Every uniformly fair word has that fixed word in its first o(N) positions.

Fix a bottom component C; let P(q,r) be one half the number of bits taking q
to r. The irreducible finite Markov chain P has a unique stationary law pi,
even if it is periodic. On every macroscopic interval whose run lies in C,

    frequency(q_k=q, b_(k+1)...b_(k+J)=v) -> pi(q)*2^(-J).       (FS)

This is uniform over intervals, words, and the finitely many starting states
in C. In particular one must condition on the actual recurrent component;
normality does not identify stationary laws in different bottom components.

Here is a proof of the independence in (FS), including the point that the
automaton state can depend on an arbitrarily long past. If (FS) failed,
extract a subsequence of offending intervals and, by a diagonal subsequence,
limits of all empirical finite labelled-block distributions. Boundary losses
are o(1), so these limits are stationary and consistent. Their bit marginal
is the fair Bernoulli distribution at every finite length. They can be used
as finite distributions directly; equivalently they define a stationary
process (Q_k,B_(k+1)) with deterministic transitions.

Use entropy in bits and put

    h_j = H(B_(j+1) | Q_0, B_1,...,B_j),       j>=0.

Stationarity and the deterministic transition imply h_(j+1)<=h_j: the older
conditioning data determine Q_1 and contain the conditioning data for the
shifted shorter block. Also h_j<=1. For every k,

    k <= H(Q_0,B_1,...,B_k)
      = H(Q_0)+sum_(j=0)^(k-1) h_j <= k+log2|Q|.

If any h_j<1, monotonicity would contradict the left inequality for large k.
Thus every h_j=1. Equality in the binary entropy bound says that each next
bit is conditionally fair given all the displayed conditioning data. Hence
P(Q_0=q,B_1...B_J=v)=P(Q_0=q)*2^(-J). Stationarity then makes P(Q_0=.) a
stationary distribution for P; irreducibility identifies it as pi. This
contradicts the offending subsequence and proves the uniform assertion.

## 2. Graph-directed scalar envelope transfer

On a fixed bottom component C suppose there are scalar functions f_q^-(w)
and f_q^+(w), bounded in absolute value by B*|w|, such that f^-<=f^+ and

    f_q^-(uv) >= f_q^-(u)+f_delta(q,u)^-(v),
    f_q^+(uv) <= f_q^+(u)+f_delta(q,u)^+(v).

Let a_n^+/- be the expectation of f_Q^+/- on n fair independent bits with
Q initially distributed as pi. Stationarity gives subadditivity for a_n^+
and superadditivity for a_n^-. Suppose

    a_n^+ - a_n^- = o(n).                                      (WIDTH)

Fekete's elementary bounds (split n into blocks of fixed size and a remainder)
then give a common limiting rate lambda for a_n^+/- / n.

For a deterministic run in C, split the word into length-J blocks at each
of the J offsets, apply the cocycle bounds, and average the resulting J
inequalities. The omitted initial and terminal fragments cost at most 2BJ
in the averaged inequality. Consequently the value is bounded below/above
by 1/J times the sum of its length-J local lower/upper envelopes, with an
O(BJ) boundary error. Formula (FS) makes these sums per letter tend to
a_J^-/J and a_J^+/J. Let J grow after taking the word-length limit. This
proves, uniformly on uniformly fair families,

    f_q^-(w) = lambda*|w|+o(|w|),
    f_q^+(w) = lambda*|w|+o(|w|).

The same argument applies uniformly to substrings of a length-N word, with
error o(N): first treat intervals of length >=eta*N, then use the B bound on
shorter intervals and let eta decrease. It applies to additive edge rewards
by taking the two envelopes equal.

## 3. Scope of the repair

Finite-state conditioning itself is therefore not the unresolved part of a
graph-directed rate proof. The actual unresolved inputs are a valid pair of
cocycles with a common expected rate (WIDTH), and correct treatment of floors
and of how the actual counter trajectory chooses its phase. The original
unfloored/floored equality is still false for the scalar map x -> x-1 with
a zero floor: its unfloored rate is -1 and its floored rate is zero. The
clipping comparison in [[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_proof|low-rank argument]] remains necessary.

This lemma also does not say that each phase's block frequencies are uniform
for a single finite word merely because its one-bit frequencies are uniform.
All fixed block lengths, on macroscopic subintervals, are used. A word with
long 0 and 1 runs is a direct counterexample to that weaker premise.
