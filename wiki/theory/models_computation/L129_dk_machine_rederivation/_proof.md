---
name: theory/models_computation/L129_dk_machine_rederivation/_proof
desc: |
  Proof of L129 (D_k machine re-derivation): the per-class descent
  trichotomy for general odd m and b = +-1 (rays / finite pieces /
  empty, with rays-only a b > 0 theorem), the encoding-fidelity
  bridge from the class-and-high-part split to the automaton layers,
  and the per-fixed-k machine constructions — two structurally
  different automata whose language equivalence, characterization
  identities, size tables, and piece inventory are exhaustively
  checked in range.
tags: []
sources: []
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T19:49:02Z
---

# theory/models_computation/L129_dk_machine_rederivation/_proof

[[theory/models_computation/L129_dk_machine_rederivation/_index|..]]

***

Throughout, fix a rig (m, b) with m an odd prime in {3, 5} and
b = +-1, under the shortcut map T(n) = n/2 (n even),
(m n + b)/2 (n odd). All arithmetic is exact.

## Step 0: prefix algebra

For a length-j parity word p = v_0 ... v_{j-1} define (a_p, rho_p) by
a = number of ones and the recurrence rho_{i+1} = rho_i on letter 0,
rho_{i+1} = m rho_i + b 2^i on letter 1 (rho_0 = 0). By induction on
j, every n whose parity prefix is p satisfies T^j(n) =
(m^{a_p} n + rho_p) / 2^j, and the Terras coding is a bijection
between residue classes mod 2^j and length-j words: the parity prefix
of n depends only on n mod 2^j, and distinct classes give distinct
words. An equivalent derivation tracks the affine form
T^j(n) = (A n + B)/D with (A, B, D) updated per letter
((A, B, 2D) on 0, (m A, m B + b D, 2D) on 1); A = m^{a_p},
D = 2^j, B = rho_p. The machine evidence asserts both derivations
equal on every algebra call and checks the identity against direct
orbit evaluation exhaustively in range plus 96-bit probes.

## Step 1: the trichotomy (statement (iii))

Fix a class with data (a, rho) at level j and write d = 2^j - m^a.
d = 0 is impossible (2^j is even, m^a odd). For n in the class,
T^j(n) < n iff m^a n + rho < 2^j n iff n d > rho:

- d > 0: n > rho/d, i.e. the ray n >= floor(rho/d) + 1.
- d < 0 and rho < 0: n < rho/d with rho/d > 0, i.e. the finite piece
  1 <= n <= ceil(rho/d) - 1 (possibly empty when the bound is < 1).
- d < 0 and rho >= 0: n d <= 0 <= rho, empty.

Sign of rho: every recurrence step adds b 2^i after multiplying by
m > 0, so b > 0 forces rho >= 0 at every level (rays-only is a b > 0
theorem for every odd m), and b = -1 forces rho <= 0. For b = -1 and
d > 0 the ray threshold is floor(rho/d) + 1 <= 1: every ray is
effective from n = 1. Finite pieces are realized at b = -1: the class
2 mod 8 at level 3 has word (0, 1, 1), a = 2, rho = -10, d = -1,
giving the piece 1 <= n <= 9, whose only class member is n = 2, and
indeed T^3(2) = 1 < 2. The full inventory at levels k <= 12 has
exactly 1,755 class-level pieces (machine-checked).

Membership in D_k on the class of a length-k word is the fold of the
level sets over j <= k: exactly {n >= L(c)} union {n <= U(c)} with
L(c) the least ray threshold and U(c) the greatest piece bound over
levels j <= k (either side possibly absent).

## Step 2: encoding fidelity (the bridge)

Encoding: enc(n) is the unique LSB-first word with value n and last
letter 1 (n >= 1); enc is a bijection onto nonempty words ending
in 1. For |enc(n)| > k, enc(n) factors as the k low bits of n
followed by enc(n >> k), and n = c + 2^k h with c = n mod 2^k and
high part h = n >> k >= 1; for |enc(n)| <= k the whole word is
enc(n) with n < 2^k. The class condition n >= L (resp. n <= U)
translates exactly to h >= lo(c) = ceil((L - c)/2^k) (resp.
h <= up(c) = floor((U - c)/2^k)) by integer arithmetic on
n = c + 2^k h. No padding is involved anywhere.

## Step 3: the two constructions

**Threshold fold B_k.** A depth-k binary trie identifies the class.
Internal states (words of length < k) accept by DIRECT ORBIT
SIMULATION of the value read — never by the algebra — so the
characterization identity below is a genuine algebra-vs-semantics
check. Leaves route into shared tail comparators deciding
"h >= lo(c) or h <= up(c)" on the high-part letters by tracking (bit
position saturated at the bound lengths, relation of the consumed
low bits to lo and to up, last letter); the entry state decides the
h = 0 case (words of length exactly k). Acceptance always requires
last letter 1, so the language is contained in the canonical set.

**Event union B'_k.** Per level j <= k, the event automaton E_j for
{n : T^j(n) < n} is built by the same trie machinery from level-j
data alone (single-level ray or piece, no folds), minimized; B'_k is
the incremental minimized product union of E_1, ..., E_k. B' never
computes folds; the union semantics does that work.

Both automata are complete DFAs built by exact integer arithmetic.
Their language equivalence per fixed k (checked by reachable product
at k <= 14 for (3, +1) and k <= 12 for the cousins; the evidence does
not build B'_k past k = 14) is the target identity: two structurally
different constructions of enc(D_k) agree.

## Step 4: machine checks (per fixed k; all in evidence/main.py)

- Characterization identity: fold membership equals direct orbit
  simulation exhaustively for n <= 2^12 at k = 12 (n <= 2^10 at
  k = 8 in quick mode), all three rigs.
- Dual construction: B_k language-equivalent to B'_k at every
  k <= 14 for (3, +1) and k <= 12 for the cousins.
- Oracle: B_k agrees with direct simulation exhaustively per k, and
  at k in {17, 18} on a deterministic adversarial class sample at
  threshold-straddling members and 63-bit lifts beyond every
  exhaustive band.
- Sizes: minimal state counts (Moore refinement over reachable
  states) equal the recorded tables at every k; the nine even-k
  values for (3, +1) equal the corpus-internal DP table.
- Coefficient blindness: per-level ray-class and ray-less-survivor
  counts are identical for (3, +1) and (3, -1) — the level-j word
  set is all of {0,1}^j for every b (Step 0 bijection) and d depends
  only on the word, so the counts are the correct b-invariant; the
  per-CLASS pattern is not b-invariant (the word-to-class assignment
  depends on b).
- Survivor counts equal the corpus-internal DP tables (N3 to k = 18,
  N5 to k = 12).
- Stability: language equalities D_k = D_{k-1} hold exactly at the
  recorded level sets (checked as automaton equivalences, not size
  equality — equal sizes alone would not imply it).
- Finite pieces: the 1,755-piece inventory, the first witness, and
  its semantics.
- Mutation falsifiability: a bumped ray threshold, a flipped accept
  bit, and a widened witness piece bound are each caught.

Verification scope, stated honestly: layers 0-2 are checked
exhaustively on the finite bands above; the automaton layer at
k = 15..18 for (3, +1) rests on the exhaustive band n <= 2^14, the
minimal-size match with the recorded tables, at k = 17, 18 the
deterministic adversarial sample (including 63-bit lifts that
exercise the comparators far beyond the band), and the deductive
bridge of Steps 2-3; the dual-construction equivalence is checked
only to k = 14 there. A promotion verifier should re-derive the comparator
case analysis independently.
