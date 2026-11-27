---
name: theory/g0_cycles/L77_cycle_valuation_balance
desc: |
  L77 (cycle valuation balance, map T): over the odd elements y_i of
  any T-cycle on nonzero integers, Pi(3y_i + 1) = 2^n Pi(y_i);
  per-prime, Sigma v_p(3y_i + 1) = Sigma v_p(y_i) for every odd prime
  p and Sigma v_2(3y_i + 1) = n; the cycle's odd prime support is
  closed under the odd-part-of-(3y+1) step, in both directions.
  Sign-free -- exact on the negative cousin cycles. Proved; the
  identity descends from L3's product identity.
tags: []
sources: []
id: L77
statement: |
  Cycle valuation balance. Map convention: T, the shortcut map
  T(x) = x/2 for even x and (3x + 1)/2 for odd x, on the nonzero
  integers. Let x_0, ..., x_n = x_0 be a T-cycle traversal of period
  n on Z \ {0} (n need not be the minimal period), with k >= 1 odd
  steps, and let y_1, ..., y_k be its odd elements, listed with
  multiplicity in traversal order. Then:
  (i) (product identity, integer form)
  Pi_{i=1..k} (3 y_i + 1) = 2^n * Pi_{i=1..k} y_i.
  (ii) (valuation balance) For every odd prime p,
  Sigma_{i=1..k} v_p(3 y_i + 1) = Sigma_{i=1..k} v_p(y_i),
  and for p = 2, Sigma_{i=1..k} v_2(3 y_i + 1) = n (each y_i odd).
  (iii) (support closure) Every odd prime dividing some 3 y_i + 1
  divides some y_j, and conversely: a T-cycle's odd prime support is
  closed under the odd-part-of-(3y + 1) step, in both directions.
  Sign-free: the statement quantifies over ALL T-cycles on Z \ {0}
  and holds verbatim on the negative cousin cycles; the
  sign-explicitness burden falls on any future imbalance input
  consumed against (ii).
status: proved
tier: 0
lean: Collatz.L77.claim
depends_on: [L3]
created: 2026-07-23T16:35:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/g0_cycles/L77_cycle_valuation_balance

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L77_cycle_valuation_balance/_proof|_proof]]: Proof of L77 (cycle valuation balance): the product identity from
L3's clause (i) with an independent telescoping derivation, the
valuation split with v_p extended to negatives, support closure,
and the p = 3 corollary (no cycle element is divisible by 3).

[[theory/g0_cycles/L77_cycle_valuation_balance/evidence/_index|evidence/]]: Machine evidence for L77: the four known T-cycles on nonzero
integers recomputed and checked over their complete prime supports
(product identity, per-prime balance, support closure, p = 3
corollary), the product identity exact on every short parity
word's rational fixed-point traversal (doubled words included),
and mutation falsifiability legs.

***

**Significance.** L77 is the prime-side (valuation) form of the cycle equation:
it converts the multiplicative product identity of
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3, the cycle product identity]],
into an exact per-prime conservation law. On any T-cycle the odd primes' mass is
balanced -- the multiset of valuations that the numbers 3y_i + 1 carry equals,
prime by prime, the mass the cycle elements y_i themselves carry -- while the
prime 2 absorbs exactly one unit per step. Two consequences orient the whole
divisor-lattice band. First, at p = 3 the left side vanishes identically
(v_3(3y + 1) = 0 for every y), so no element of any T-cycle is divisible by 3 --
the classical predecessor argument, recovered as a one-line corollary of the
balance. Second, (iii) says a cycle's odd prime support is a closed ecosystem:
primes can neither enter nor leave along the cycle, which is what the
forced-prime and divisor-lattice claims (L73, L74 and their consumers) push
against. The balance is exact and carries integrality -- the valuations are
valuations of actual integers -- so inputs consumed against it are not barred by
L5, the real relaxation barrier, whose real witnesses carry no valuations. The
named consumption target (an imbalance input that would contradict (ii) on a
putative positive cycle) is recorded as the open door
[[research/g0_cycles/cycle_valuation_balance_l77/doors/imbalance_input/_index|imbalance_input]].

**How to verify.** Re-derive the three clauses against
[_proof.md](_proof.md): (i) is one line from L3's clause (i) (or,
self-contained, one telescoping pass around the traversal -- the
proof records both routes); (ii) is additivity of v_p on products of
nonzero integers, with v_p extended to negatives by
v_p(-m) = v_p(m); (iii) reads (ii) at a single prime. Then run
`python3 evidence/main.py --quick` (~0.1 s) or in full mode (no
flag, ~0.7 s): it recomputes the four known T-cycles on Z \ {0} by direct
iteration and checks (i)-(iii) over their complete prime supports
(deterministic factorization), verifies the p = 3 corollary, checks
(i) exactly over the rational fixed-point traversal of every parity
word with at least one odd step up to length 8 (quick) or 12 (full),
including every word doubled (non-minimal traversals with
multiplicity), and confirms mutated balances fail.

**Standing.** Proved. The statement reconciles the proof page and registry row
of its source corpus without discrepancy; the one correction recorded there is
carried here: the derivation of (i) consumes L3's product-identity clause
load-bearingly, so L3 is a dependency (an independent telescoping derivation,
kept in [_proof.md](_proof.md), makes the page self-contained but does not
remove the canonical route's citation). The lemma is deliberately sign-free and
is verified exactly on the negative cousin cycles (through -1, -5, -17); any
future imbalance input consumed against (ii) must therefore be sign-explicit --
a candidate indifferent to the sign of y is dead on sight. No positivity,
minimality, density, or finite-check upgrade enters anywhere: (i)-(iii) are
exact identities over all T-cycles on Z \ {0}, hypothetical positive ones
included. The declaration named in the `lean:` field, `Collatz.L77.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean`
pins are retained for its module, and no independent whole-statement fidelity
audit of that declaration is retained (no report, grade or decision record
naming its subject date, paths, scope and verdict). Author-recorded (tier 0):
no independent verification record (subject paths, date, scope, verdict) is
retained under `evidence/verify/`; the standing rests on the proof and
evidence named here.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the divisor-lattice wall's cycle side: exact per-prime
valuation balance over any T-cycle, the burden statement every consumer
inherits]].

## Roadmap

- [x] Proved: the three clauses are exact identities over all T-cycles
  on Z \ {0}, verified on the negative cousin cycles through -1, -5,
  -17 over complete prime supports.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date, verdict) and
  a distinct grader's grade retained under `evidence/verify/`.
- [ ]
  [[research/g0_cycles/cycle_valuation_balance_l77/doors/imbalance_input/_index|imbalance_input]]
  (open): the named consumption target of clause (ii) -- a true, sign-explicit
  prime-mass imbalance statement on positive windows; none has been built.

**Next:**

1. Build the imbalance input: odd parts of 3y + 1 carrying strictly
   more p-mass than y itself on windows [B, Y], with error terms
   beating the odd-step count k -- sign-explicit from the start, since
   the cousin cycles satisfy (ii) exactly and kill any sign-indifferent
   candidate on sight.
2. Lean on the door's integrality asset: inputs consumed against (ii)
   are valuation statements about actual integers, so L5's real
   relaxation barrier provably does not close this channel.

## Research

Approaches and exploratory work concerning L77 are collected in
[[research/g0_cycles/cycle_valuation_balance_l77/_index|its research collection]].
