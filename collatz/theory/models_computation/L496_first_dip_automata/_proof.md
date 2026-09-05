---
name: theory/models_computation/L496_first_dip_automata/_proof
desc: |
  Proof of L496: the parity-prefix algebra and per-class descent
  thresholds, the two independent automaton constructions and why
  their agreement certifies semantics, the encoding bridge, the
  set-algebra partition argument, the staircase emptiness
  decisions, and the survivor complement identity.
tags: []
sources: []
created: 2026-07-23T17:55:59Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L496_first_dip_automata/_proof

***

**Setup: parity-prefix algebra.** Write v_i for the parity of
T^i(n) and a_j for the number of ones among v_0, ..., v_{j-1}.
Induction on j gives T^j(n) = (m^{a_j} n + rho_j) / 2^j with
rho_0 = 0 and rho_{i+1} = m^{v_i} rho_i + v_i b 2^i, and the
parity prefix (v_0, ..., v_{j-1}) depends on n only through
n mod 2^j (the Terras bijection: prefixes correspond bijectively
to residue classes). On the class of c mod 2^j the dip condition
T^j(n) < n reads (m^a n + rho) < 2^j n, i.e. with d = 2^j - m^a:
if d > 0 it holds exactly for n >= N = floor(rho/d) + 1 (a ray);
if d < 0 and rho < 0 it holds exactly for 1 <= n <= U =
ceil(rho/d) - 1 (a finite piece, possible only for b < 0 since
b > 0 forces rho >= 0); otherwise it holds for no n >= 1 in the
class. Consequently the dip-within-j set D_j is, on each class of
c mod 2^j, the set {n >= minN(c)} union {n <= maxU(c)} where minN
is the least ray threshold and maxU the greatest piece bound over
levels i <= j (folded data), and the level-j event set E_j is the
same shape built from the level-j thresholds alone.

**Automata.** For a fixed level j and per-class threshold data
(L(c), U(c)), the language {canonical w : val(w) = c mod 2^j and
(val(w) >= L(c) or val(w) <= U(c))} is regular: the first j
letters walk a binary trie to the class c, and the remaining
letters encode the high part v (n = c + 2^j v), for which the
condition becomes v >= lo(c) or v <= up(c) with lo, up obtained by
exact ceiling/floor division; comparison of an LSB-first suffix
against fixed bounds is a finite-state process because reading one
letter t maps (lo, up) to (ceil((lo - t)/2), floor((up - t)/2))
and these pairs strictly shrink to finitely many terminal states.
Words ending inside the trie (n < 2^j) are accepted exactly when
canonical and members by their own class row. Hopcroft or Moore
minimization then gives THE minimal complete DFA, unique up to
isomorphism -- this uniqueness is what makes the family
certifiable state count by state count.

**Route 1 and route 2.** Route 1 computes B_j (the automaton of
D_j) from the folded data and takes F_j = B_j intersect
complement(B_{j-1}); route 2 computes the event automata E_i from
per-level data alone and takes F'_j = E_j intersect
complement(E_1 | ... | E_{j-1}). Set-theoretically both equal
{n : sigma_T(n) = j}: D_j = E_1 | ... | E_j, so B_j and the
running event union have the same language, and subtracting the
level-(j-1) stage of either from the level-j stage leaves exactly
the integers whose first dip is at j. The two computations share
no threshold data beyond the sweep itself (route 1 never sees
per-level events, route 2 never sees folds), so isomorphism of
their minimal automata (C9) is a genuine cross-check of the whole
pipeline, not a tautology.

**Partition (C10).** F_i is a subset of B_i by construction, and
chain containment B_i subset of B_{j-1} for i < j is the machine
fact C10a; F_j is disjoint from B_{j-1} by construction. Hence
the F_i are pairwise disjoint by set algebra once C10a holds, and
the running-union equality F_1 | ... | F_j = B_j (C10b) closes
the partition of each B_j. The product-emptiness checks on spot
pairs (C10c) verify the set-algebra conclusion directly on a
subset, guarding the argument rather than replacing it.

**Staircase (C11).** Emptiness of each F_j is decided by
breadth-first search on the minimal automaton -- an exact finite
decision. The observed pattern, F_j empty exactly when no a >= 0
has 2^(j-1) <= m^a < 2^j, matches the integer staircase computed
independently from powers of m. The mechanism (appending a 1 to a
surviving prefix never dips, so first dips happen only where the
drift coefficient can newly cross) is L21's and is cited, not
re-proved: within the horizon the claim is the per-level list of
machine decisions, each exact.

**Oracle and encoding bridge (C12).** The certified DFA accepts w
iff w is canonical and sigma_T(val(w)) = j: exhaustive agreement
with a fresh simulation on an initial segment, random 63-bit
agreement per level, and rejection of the empty word and padded
words are the machine form of the bridge. Since minimal automata
are unique, the oracle checks certify the semantics of exactly the
object whose state count the statement records.

**Survivor identity (C13).** A class of c mod 2^k has dipped by
level k iff some prefix level j <= k put dip content (ray or
piece) into it; counting classes instead by the level at which
their drift first turns positive, each of the g(j) fresh classes
at level j accounts for 2^(k-j) classes mod 2^k. Hence the
never-dipped count is N(k) = 2^k - sum_{j <= k} g(j) 2^(k-j),
which the evidence checks against the exact N3/N5 tables. For
b = +1 this count is exactly the ray count; the identity holding
for b = -1 with the same g vector is the DC1 structure fact.

**DC1 (two layers).** The drift data (a_j, hence d and the
staircase, hence g) depends only on the parity prefix, which the
recurrence shows is independent of the additive sign b; the g
vectors for (3,+1) and (3,-1) are machine-asserted identical. The
sign enters only through rho, i.e. through thresholds and pieces:
the h vector collapses to all-ones for b = -1 (exactly one
fresh-content class per level, pieces filling the staircase gaps)
and six of eighteen minimal sizes move. Any consequence drawn
from the drift layer alone therefore holds verbatim for the
cycling 3n-1 rig and cannot by itself witness convergence
progress; the statement records both layers separately for this
reason.
