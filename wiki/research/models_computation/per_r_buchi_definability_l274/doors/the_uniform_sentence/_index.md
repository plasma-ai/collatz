---
name: research/models_computation/per_r_buchi_definability_l274/doors/the_uniform_sentence
desc: |
  CLOSED AS POSED (judgment, not theorem): one FO(N, +, V_2)
  floor sentence uniform in r. Reading A (r as a variable) dies
  by the section bound — a fixed sentence forces O(log r) per-r
  sections vs measured 5/13/46/158/547 — modulo GAP A, a mintable
  min-DFA growth lower bound, unminted; finite instance data can
  never close this reading. Reading B (modulus as input) dies by
  FACT B: {3^r} is not 2-recognizable. Not an impossibility
  theorem.
tags: []
sources: []
status: walled
created: 2026-07-23T17:54:11Z
updated: 2026-10-07T20:53:56Z
---

# research/models_computation/per_r_buchi_definability_l274/doors/the_uniform_sentence

[[research/models_computation/per_r_buchi_definability_l274/doors/_index|..]]

***

**Status: closed as posed — a judgment with two named kill routes,
NOT an impossibility theorem.**

The object: ONE FO(N, +, V_2) floor sentence uniform in r, where
[[theory/models_computation/L274_per_r_buchi_definability/_index|L274]]
delivers one sentence PER fixed r. The uniform object survives one
level up — the template is uniform (r enters through constants
only) and the prepend functor transports r -> r+1 on every tested
instance — but the object-level uniform sentence carries two kill
routes:

- **Reading A (r as a first-class variable).** A single sentence
  phi(r, X, rho) defining Real_r^c uniformly makes {(r, X, rho)}
  2-recognizable by one fixed synchronized automaton A_phi;
  hard-wiring r = r_0 on its track yields a section DFA with at
  most |A_phi| * (floor(log2 r_0) + 2) states, so the minimized
  per-r sections of any uniform sentence are O(log r). Measured
  minimized sizes: 5/13/46/158/547 at r = 1..5 (the c = -1
  column; c = +1 reads 5/13/45/156/544; the r = 5 automata are
  built only as prepend-probe targets) — a Theta(3^r) pattern.
  The route is closed by **GAP A**, the single missing
  lemma: min-DFA(Real_r^c)/log r -> infinity. Sketch of the
  natural ~3^r Myhill-Nerode bound: mid-word prefixes with
  different accumulated level-0 residues mod 3^r are separated by
  completing through the LAST placement (coefficient 3^0 = 1, a
  unit) at positions ranging over the full cycle of 2^k mod 3^r
  (2 is a primitive root mod 3^r, order 2 * 3^(r-1)). Bounded and
  mintable; not minted on this row. Honesty note: finite instance
  data can NEVER close Reading A — any finite prefix of the
  growth sequence is consistent with a large enough A_phi — so
  Gap A is load-bearing by construction. Scope note: in the ~3^r
  form, the section bound kills every subexponential track
  encoding of r (binary, unary, anything with |encoding(r)| =
  o(3^r)); the /log r form closes the binary reading only. A
  probe reading phi(2^r, X, rho) does not escape: it is covered by
  the same subexponential-encoding note. Gap A is stated for
  Real, the canonical object; a uniform sentence for the mu-graph
  or V-table dies by the same mechanism once the analogous bound
  is stated for that object.
- **Reading B (the tower modulus as input).** Any sentence
  phi(M, X, rho) whose satisfying set projects in M onto exactly
  {3^r : r >= 1} (onto at every r rests, at c = -1, on the
  diagonal cell (r, E = r) being realized at every r — one-word,
  all-ones, machine-checked r <= 4 — and, at c = +1, on the
  all-twos word, whose backward walk stays at v_j = 1, being
  realized at every r) would make {3^r} 2-recognizable, since
  projections of definable relations are definable. **FACT B**
  (general automata theory, self-contained): {3^r} is NOT
  2-recognizable. If it were, its canonical binary language would
  be regular and slender (bit lengths strictly increase, so at
  most one word per length), hence a finite union of chains
  u v^n w; values along one chain have the form
  alpha * 2^(n |v|) + beta with |v| >= 1, so infinitely many
  3-powers in one chain force 3^(d_n) = 2^(|v|) for some d_n —
  impossible by unique factorization. (Equivalently: {3^r} is
  3-recognizable and not semilinear, so Cobham's theorem forbids
  2-recognizability.) The mathematics of this route is closed;
  the remaining gap is pinning the reading's sentence form only.

A packaging that avoids both readings — carrying neither the
realized relation nor any r-indexed projection — dodges the
routes by carrying no per-r-extractable information at all; named
for completeness, no program value. **Reopening bar:** mint Gap A
(which simultaneously proves a no-compression statement for the
per-r procedure — the ~3^r automaton cost is intrinsic), or
exhibit a mechanism that evades the section bound; more instances
can never do it.
