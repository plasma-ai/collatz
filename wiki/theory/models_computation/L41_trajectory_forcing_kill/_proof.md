---
name: theory/models_computation/L41_trajectory_forcing_kill/_proof
desc: |
  Proof of L41 (trajectory forcing kill): the two forcing clauses
  from the L17 segment inventories, the kills of the additive,
  compositional, and standard-form matrix classes by forced
  monotonicity, Lemma N (the per-residue normal form for arctic
  one-letter trajectories, reducible case included, with the dim-3
  sharpness witness), and the arctic/tropical kill by composing
  Lemma N with L51.
tags: []
sources:
  - "Baccelli, Cohen, Olsder, Quadrat, Synchronization and Linearity, ch. 3 (max-plus cyclicity theorem)"
created: 2026-07-23T17:05:00Z
updated: 2026-10-07T19:27:41Z
---

# theory/models_computation/L41_trajectory_forcing_kill/_proof

***

Notation is the statement's: mu is a termination measure for D on a
step-closed S containing all encodings, t(n) = mu(a^n). "Eventually
monotone nondecreasing" for t means: there is N with t(n) <= t(n')
for all N <= n <= n'. "Eventually periodic" means: there are N and
p >= 1 with t(n + p) = t(n) for all n >= N.

## The two forcing clauses

**(I) Odd-segment forcing.** Fix odd n >= 3. By L17 (ii) the run of
D from a^n reaches a^(T(n)) in exactly n + 1 steps, and every one of
the n + 1 words before a step has length >= 2 (no premature halt).
S is step-closed and contains a^n, so every word of the segment lies
in S and mu decreases strictly at each of the n + 1 steps.
Transitivity of the well-founded strict order gives
mu(a^n) > mu(a^(T(n))). Since T(n) = (3n+1)/2 > n, the pair
(n, T(n)) witnesses a strict descent at a strictly larger index. If
t were eventually monotone nondecreasing with threshold N, pick any
odd n >= N: then N <= n < T(n) requires t(n) <= t(T(n)),
contradicting t(n) > t(T(n)).

**(II) 2^k-chain forcing.** For k >= 1, 2^k is even, and L17 (i)
gives a run of exactly 2^k steps from a^(2^k) to a^(2^(k-1)), all
pre-step words of length >= 2, all in S as above; so
mu(a^(2^k)) > mu(a^(2^(k-1))). Hence for every K the values t(2^k),
k >= K, are pairwise distinct (strict order). An eventually periodic
t with period p and threshold N takes at most p values on
{n >= N}, in particular on {2^k : 2^k >= N}, contradicting
distinctness. (No conflict with well-foundedness arises: the chain
t(2^1), t(2^2), ... descends as k decreases, i.e. it ascends in k --
well-founded orders forbid infinite descent, and the descent here
runs down the finite tail of each single orbit.)

## The monotone kills

**(C1) Additive letter weights.** t(n) = n * wt(a) is monotone
nondecreasing in n for every wt(a) >= 0. Dead by (I). (For
wt(a) = 0 it is also periodic, so dead by (II) as well. This kills
additive weights on S -- strictly stronger than the global kill in
L19, which used cycles that lie outside R.)

**(C2) Compositional monotone algebras.** A strictly increasing
f: N -> N satisfies f(x) >= x (induction: f(0) >= 0, and
f(x+1) >= f(x) + 1 >= x + 1). Then t(n+1) = f_a(f_a^n(e)) >=
f_a^n(e) = t(n): monotone nondecreasing. Dead by (I). The
mirror-composed variant gives the same t on one-letter words.

**(C3) Standard-form matrix interpretations.** With A = M_a:
A^(n+1) = A A^n, so for every j, (A^(n+1))[1,j] =
sum_k A[1,k] (A^n)[k,j] >= A[1,1] (A^n)[1,j] >= (A^n)[1,j],
entrywise over N. Hence t(n+1) = (A^(n+1) v)[1] >= (A^n v)[1] =
t(n): monotone nondecreasing. Dead by (I).

## Lemma N: the per-residue normal form

For (C4)/(C5), t(n) = u ox A^(ox n) ox v with A = M_a (all letters
of a^n are a), evaluated in max-plus for (C4) and min-plus for (C5);
t(n) is in N for all n >= 1 by the class definition. The kill has
two parts: a normal form for such sequences, then the composition
with L51.

**Lemma N (per-residue normal form).** Let A be a d x d matrix over
(N u {-oo}, max, +), u, v vectors over the same semiring, and
suppose t(n) = u ox A^(ox n) ox v is finite for every n >= 1. Then
there are p >= 1, N0, and for each residue r mod p a rate
lambda_r in Q_{>=0} and a constant c_r in Q, such that
t(n) = lambda_r * n + c_r for all n >= N0 with n = r mod p, and
every lambda_r is a cycle mean of A (cycle weight / cycle length).
In particular the rate set {lambda_r} is a finite subset of
Q_{>=0}. The dual statement holds in min-plus (min-cycle means,
entries in N u {+oo}).

*Proof.* (A^(ox n))_(ij) is the maximum weight of a length-n walk
i -> j in the weighted digraph G(A). Decompose G(A) into strongly
connected components (SCCs); the condensation is a DAG.

(1) *Within one SCC C with at least one edge*: the max-plus
cyclicity theorem for irreducible matrices (Synchronization and
Linearity, ch. 3: Theorem 3.23 for lambda_C, Theorem 3.109 when the
critical graph has cyclicity 1, Theorem 3.112 for exact periodicity
only when G(A_C) and G(A_C^rho) are connected, which fails for a
component of cyclicity > 1 such as the witness's {1, 2}; the general
irreducible statement is Heidergott-Olsder-van der Woude 2006,
Theorem 3.9, not held -- see the index's How to verify) gives
gamma_C >= 1, L_C, and lambda_C = the maximum cycle mean of C,
with, for all x, y in C and l >= L_C,
(A_C^(ox l))_(xy) = lambda_C * l + phi^C_(xy)(l mod gamma_C), where
phi^C_(xy): Z/gamma_C -> Q u {-oo} is -oo exactly on the residues
with no length-l walk x -> y (such parity-type gaps are periodic).
A single-vertex SCC with no self-loop admits only l = 0.

(2) *Itineraries*: a length-n walk i -> j visits SCCs
C_1 > C_2 > ... > C_s (s <= d) along condensation order, crossing
s - 1 transfer edges (finitely many choices of edges and of
entry/exit vertices), and spends l_1 + ... + l_s = n - (s - 1) steps
inside the components. So (A^(ox n))_(ij) is a maximum over finitely
many itineraries I (SCC sequence plus transfer data) of
W_I(n) = max { sum_t (A_(C_t)^(ox l_t))_(x_t y_t) + const_I :
sum_t l_t = n - (s-1), l_t >= 0 }, where components without edges
force l_t = 0. For l_t >= L_(C_t) the within-SCC term has the
periodic form lambda_t * l_t + phi_t(l_t mod gamma_t) of (1); the
finitely many values below the threshold are exact constants,
carried into (3) as pattern data. The periodic form is never applied
below its threshold.

(3) *Allocation exchange*: fix I with at least one edge-bearing
component, let lambda_I = max_t lambda_t over edge-bearing
components, t* one component attaining it, and Gamma_I = lcm_t
gamma_t. Moving m * Gamma_I steps from a component with rate
lambda_t < lambda_I to t* preserves every l mod gamma and changes
the weight by m * Gamma_I * (lambda_I - lambda_t) minus a difference
of phi-constants that is bounded independently of m -- strictly
positive for m past a fixed bound; so some optimal allocation gives
every non-maximal-rate component at most a bounded budget B_I. If
several components attain lambda_I, the total bulk splits among
them: the rate contribution lambda_I * (sum of bulk parts) is
split-independent, and the set of achievable residue tuples
(l_t mod gamma_t over parts >= L) stabilizes in the total V once V
is large -- a tuple achievable at V is achievable at V + Gamma_I
(add Gamma_I to one part), and conversely for V large some part
exceeds L + Gamma_I and Gamma_I can be subtracted back -- so the
achievable set, hence the maximum of the phi-sum over splits,
depends only on V mod Gamma_I. For n beyond a threshold, W_I(n) is
thus a maximum over finitely many bounded patterns (bounded
allocations to non-maximal components, the sub-threshold exact
values from (2), and the residue class of the total bulk in the
maximal-rate components), each contributing lambda_I * n + (a
constant depending only on the pattern and n mod Gamma_I), with
infeasible residues contributing -oo. Hence W_I(n) = lambda_I * n +
psi_I(n mod Gamma_I) for n >= N_I, with psi_I taking values in
Q u {-oo}. Itineraries with no edge-bearing component contribute
only for n <= d and are absorbed into N0.

(4) *Combining*: t(n) = max over the finitely many (i, j, I) with
u_i, v_j finite of [lambda_I * n + psi(n mod Gamma)], with Gamma =
the lcm of all Gamma_I. Fix a residue r mod Gamma: t finite forces
at least one contribution finite on r for large n; among those, the
maximal rate (ties: maximal constant) dominates from some N_r on, so
t(n) = lambda_r * n + c_r on the class eventually. Take p = Gamma,
N0 = max N_r. Rates are cycle means, hence nonnegative rationals
with denominators <= d. Min-plus: identical with min, min-cycle
means, +oo gaps. *QED Lemma N.*

**Sharpness witness.** The dimension-3 instance

    A = `[[-oo, 2, -oo], [0, -oo, -oo], [-oo, -oo, 0]]`,
    u = v = (0, -oo, 0)

has t(n) = n for even n and t(n) = 0 for odd n: exactly Lemma N's
form with p = 2, lambda_0 = 1, lambda_1 = 0. Per-residue rates are
genuinely necessary -- a single-rate normal form is false for
reducible A -- and Lemma N is sharp as stated. (The SCC {1,2} has
one cycle of mean 1 and cyclicity 2, the SCC {3} mean 0; the u/v
support forces walks 1 -> 1 of even length and weight n, or 3 -> 3
of weight 0.)

## The arctic and tropical kills

**(C4)/(C5) from Lemma N and L51.** Lemma N puts the encoding
trajectory t of any (C4) measure with values in N in eventually
per-residue-affine form with rates in Q_{>=0} (the min-plus case is
verbatim via the dual Lemma N). L51 -- proved self-contained on its
page from L17 (i), (ii) and step-closure, by rate propagation along
the chain families n = -1 mod 2^(K+1) -- states that no termination
measure on a step-closed S containing the encodings, with values in
Q_{>=0}, has an eventually per-residue-affine encoding trajectory.
(C4) and (C5) measures have exactly such trajectories; none exists.
*QED (C4)/(C5).*

QED (I), (II), (C1)-(C5).

## Scope and honesty notes

- Lemma N is stated for exactly the shape the class produces on the
  encoding trajectory (one-letter products). No claim is made about
  multi-letter max-plus products beyond what (C4)'s definition
  needs; the measure on general words of S enters only through
  step-decrease, which is what the L51 composition consumes.
- The theorem constrains measures defined on a step-closed S. It
  says nothing about proof methods that are not step-decreasing
  measures on configurations -- macro-step measures defined only on
  encodings with respect to T-segments, RFC-style orders on
  derivations, or match-bound/automata certificates are separate
  targets (see the doors).
- "Standard-form" in (C3) means the M[1,1] >= 1 convention with
  first-coordinate selection. Matrix-shaped measures without that
  convention (permutation blocks, which realize exactly the mod-p
  refinements) are not killed by (C3); they are the live family,
  constrained by the residual gap stated on the index and killed in
  the affine-modular instances by L51.
- The machine legs are illustrative for the corollaries (samples of
  concrete class members exhibiting the forced violation), not
  proof-bearing; the proof is the text above. The L17 inventory
  facts used are themselves machine-validated on L17's evidence.
- An earlier proof of (C4)/(C5) reduced to a single global rate;
  that reduction is false for reducible matrices and was refuted by
  the dim-3 witness above (kept as the sharpness example). Lemma N
  is the repair; the history is recorded on the
  single-rate-reduction door.
