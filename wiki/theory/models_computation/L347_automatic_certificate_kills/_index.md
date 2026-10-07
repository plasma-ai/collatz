---
name: theory/models_computation/L347_automatic_certificate_kills
desc: |
  L347 (automatic-certificate uniform kills): threshold pumping turns
  finite window UNSATs into all-threshold kills for P1 descent
  certificates (padding-stable LSB-first 2-tape DFAs, descent-seed +
  inductivity + irreflexivity, complete-DFA state count); no P1
  certificate with <= 3 states (solver-free, 4.25M machines) or <= 4
  states exists at ANY threshold; the side-condition collapse puts
  shared-suffix fooling pairs in bijection with divisibility events
  q | RHS — no depth bound. Proved.
tags: []
sources: []
id: L347
statement: |
  Fix the shortcut map T on Z_{>=1}: T(n) = n/2 for even n,
  (3n + 1)/2 for odd n (extended to Z by the same formulas where
  integer scope is stated). Pairs of nonnegative integers are encoded
  as synchronized LSB-first base-2 words over {0, 1, 2, 3} (letter =
  xbit + 2 ybit, shorter tape zero-padded). A P1 certificate at
  threshold N0 >= 1 is a padding-stable synchronized 2-tape DFA U
  (acceptance a function of the value pair) with (a) descent-seed
  D_{>=N0} = {(T(n), n) : n >= N0} subseteq U, (b) inductivity
  U o D_{>=N0} subseteq U, and (c) irreflexivity U cap EQ = empty;
  machine size is complete-DFA state count over the 4-letter alphabet
  (dead state counted). THEOREM P (threshold pumping): the 5174
  obligation words forced by (a)-(c) for the family Delta =
  {1, 3, ..., 79} at depth 25 (all chains (delta, i, j) with
  3^{a_l} >= 2^l throughout [i, j), taken at starts 2^m + delta) have
  exact block form u (0,0)^{m-c} v with (u, v) m-independent and
  c <= cmax = 35; the 0-run walk of an N-state machine has preperiod
  <= N-1 and period dividing Lambda = lcm(1..N); hence if the
  necessary constraint system (obligation verdicts +
  padding-stability + diagonal-death) is UNSAT for complete N-state
  DFAs at every exponent m in [m1, m1 + Lambda), m1 = max(25, N + 35),
  then it is UNSAT at every m >= m1 — and with threshold monotonicity
  and encoding necessity, NO P1 certificate with <= N states exists
  at ANY threshold. The residue subtlety is real and handled: minimal
  unsatisfiable cores are residue-specific mod Lambda (the 3-state
  nine-obligation core is SAT at m == 3 mod 6 with exactly 40
  surviving machines), so windows must cover all residues with the
  FULL family. THEOREM K3: no P1 certificate with <= 3 states exists
  at any threshold — window [38, 44) all UNSAT, established
  solver-free by exhaustive enumeration of all 3^12 x 2^3 = 4,251,528
  complete 3-state machines (zero survivors at every window point,
  robust to excluding the letter (0,0) from the diagonal-death
  closure). THEOREM K4: no P1 certificate with <= 4 states exists at
  any threshold — window [39, 51) all UNSAT (twelve exponents,
  SAT-established; original run artifacts pinned as evidence assets).
  LEMMA C (side-condition collapse): for parity words (w, k, a) and
  (w', k', a') with registers c_w, c_{w'} (odd step at position i
  maps c to 3c + 2^i; 2^k T^k(n) = 3^a n + c_w on the class s_w mod
  2^k) and integer margins dalpha, dbeta, every INTEGER solution Y of
  the margin equation Y (2^K - 3^A) = 3^{a'} c_w + 2^k (3^{a'} dalpha
  + c_{w'} - 2^{k'} dbeta) (K = k + k', A = a + a') automatically
  satisfies BOTH class congruences — Y == s_w (mod 2^k), and
  Z := T^k(Y) + dalpha == s_{w'} (mod 2^{k'}) — and the exact return
  identity T^{k'}(Z) = Y + dbeta; hence the shared-suffix fooling
  population per scale pair is in bijection with divisibility events
  q | RHS, q = |2^K - 3^A| — at most one Y per parameter tuple,
  exactly one per event — enumerable with NO depth bound;
  per-solution finite domain checks (thresholds, positivity, nonzero
  margins, non-straddling) travel with the lemma. N = 5 remains open
  (compute-bound). [map: 3n+1 shortcut T]
status: proved
tier: 0
lean: Collatz.L347.claim
depends_on: []
created: 2026-07-23T21:23:11Z
updated: 2026-10-07T22:42:10Z
---

# theory/models_computation/L347_automatic_certificate_kills

[[theory/models_computation/_index|..]]

[[theory/models_computation/L347_automatic_certificate_kills/_proof|_proof]]: Proof of L347: the P1 certificate class and its forced obligations
(soundness, transpose-avoidance, monotonicity, encoding necessity),
the threshold-free obligation family and its exact block form, the
threshold-pumping theorem, the uniform 3-state and 4-state kills at
every threshold, and the side-condition collapse lemma with its
divisibility-event bijection.

[[theory/models_computation/L347_automatic_certificate_kills/evidence/_index|evidence/]]: Machine evidence for L347: family and block form re-derived
(|F| = 2587, cmax = 35, exact u (0,0)^t v at every window point),
the solver-free 3-state kill (4.25M complete machines, zero
survivors at all six exponents, relaxed-closure variant, the exact
40-survivor residue control at m = 33), the collapse lemma
forward/backward with mutation controls, pumping mechanics on
random machines, the two-state control, and pinned-asset
consistency for the SAT-derived N = 4 window. Quick ~5 s, full
~30 s.

***

**Significance.** The program's first all-threshold impossibility
statements for automatic descent certificates, and the closure of
their side-condition calculus. A P1 certificate — a synchronized
regular relation containing the descent step, closed under
composition with it, and irreflexive — would prove that T has no
nontrivial cycle at one stroke (soundness is Lemma 0.1 of
[_proof.md](_proof.md)), so the class boundary is a genuine frontier:
every kill must be exactly scoped. Before this claim, kills in the
class were per-threshold — each new threshold a new, unbounded
family of SAT instances. Theorem P converts the infinite threshold
ladder into ONE finite window of lcm(1..N) consecutive exponents per
machine size N, by locating the threshold entirely inside the length
of a zero run that a small machine can only read periodically.
Theorems K3/K4 execute the windows: below five states, no threshold
— however astronomically large — admits a certificate. Lemma C
closes the OTHER enemy census: the side conditions of the
shared-suffix fooling parametrization are free (every integer
solution of the margin equation satisfies them automatically), so
the fooling population per scale pair is exactly the set of
divisibility events q | RHS — a depth-unbounded enumeration by pure
divisibility, with the class congruences and the return identity
delivered by the algebra rather than searched for.

**The class boundary, exactly.** Padding-stable synchronized
LSB-first 2-tape DFA; descent-seed (a), inductivity (b),
irreflexivity (c); complete-DFA state count with the dead state
counted. Each convention is load-bearing: padding-stability makes
acceptance a function of the value pair (and is forced on reachable
states by the language itself); irreflexivity plus reachability
forces diagonal-death; the complete-DFA count is what the exhaustive
enumeration and the pumping bookkeeping quantify over; and the
obligations POS (T^j z, T^i z) in U / NEG (T^i z, T^j z) notin U are
forced exactly when T^l(z) >= N0 for all l in [i, j) — ancestor
included, descendant exempt. The forcing, monotonicity (a
certificate at N0 is one at every N0' >= N0 — so kills at a cofinal
family of thresholds kill all thresholds), and encoding necessity
(trim + junk-pad) are proved in [_proof.md](_proof.md) section 0.

**Where the +1 lives.** The obligation words consume the exact carry
stream of the +1: their low blocks u are the exact orbit pairs of
the offsets, their top blocks v the 3^a patterns, and the threshold
enters only as the length of the (0,0) run between them (Lemma 1.3).
The mirrored class-level control — for the 3n-1 shortcut the
analogous (a)+(c) system is unsatisfiable outright because the
5 -> 7 -> 10 -> 5 cycle puts a diagonal pair into the composed seed —
is the same sign gate that
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]] operates at the
tag-system level and
[[theory/models_computation/L491_negation_conjugation_transducer/_index|L491]]
formalizes as a transducer conjugation. In Lemma C the +1 enters
through the registers c_w: for the 3n-1 analog the margin equation
has zero-margin solutions (the lifted cycles) at every scale, while
here every solution is priced by a divisibility event against
q = |2^K - 3^A|.

**Scope and honesty.** The kills are relative to the P1 class as stated —
padding-stable synchronized LSB-first base-2 encoding, complete-DFA state count.
K3's solver-free warrant enumerates every complete 3-state machine against a
WEAKENED (hence still necessary) system — obligations plus reachable-state
padding-stability and diagonal-death — so its zero-survivor verdicts kill the
full class. K4's twelve window verdicts are SAT-derived; this page pins the
original run records as assets (zero evidentiary weight; provenance only) and
its machine evidence re-runs everything EXCEPT those twelve verdicts — the
honest re-verification split is stated leg by leg on the evidence page, and the
re-establishment want with its acceptance bar and upgrade paths is recorded at
the
[[research/models_computation/automatic_certificate_kills_l347/doors/n4_window_reverification/_index|n4_window_reverification]]
door. Lemma C is stated and proved for every integer solution Y (T extended to
Z); the per-solution domain checks — thresholds, positivity, nonzero margins,
non-straddling — are part of the statement and travel with every downstream use.
N = 5 is open and compute-bound; nothing here asserts anything about five or
more states. The high-threshold fooling census and the register-avoidance
phenomenology are downstream programs, recorded at the doors, not claimed here.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the automatic-certificate lane this claim sweeps:
uniform all-threshold kills over the P1 descent-certificate class
at machine scale]].

**How to verify.** `evidence/main.py` imports the shared `tools`
package and `numpy`; the second is not in the repository's dependency
groups, so supply it on the command line. From the repository root,
run:

```sh
uv run --no-sync --with numpy python wiki/theory/models_computation/L347_automatic_certificate_kills/evidence/main.py
```

Add `--quick` for the reduced sweep (about 5 s); the full run
takes about 30 s (the random-machine pumping-invariance sweep
dominates, the 4.25M-machine enumeration at all six window points
takes about 3 s). The evidence
re-derives the family and block form (|F| = 2587, m_stab = 25,
cmax = 35, exact u (0,0)^t v decomposition with m-independent (u, v)
at every window exponent of both kills plus spot checks), runs the
solver-free K3 enumeration (zero survivors at all six points, the
diagonal-death relaxation, the 40-survivor positive control at
m = 33, and a planted-mutation control), verifies Lemma C forward
(4,000 genuine chain pairs solve the margin equation) and backward
(divisibility events over a parameter grid satisfy both congruences
and the exact return, including negative-Y and diagonal k' = 0
cases, with a corrupted-register mutation control), checks the
pumping mechanics end to end (random machines give identical
verdicts at m1 vs m1 + Lambda; walk repeats within N + 1 steps), and
runs the N = 2 exhaustive control. Exact integer arithmetic in every
verdict-bearing path.

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is
self-contained — the class soundness (Lemma 0.1), obligation forcing,
monotonicity, encoding necessity, block form, pumping, and the
collapse lemma are all derived in-page; no corpus claim is consumed
(the adjacent margin-equation and register material used by other
areas' fooling censuses is re-derived here in the form Lemma C
needs). Machine evidence green in quick and full modes. Doors record
the live frontier (N = 5 window), the certificate-direction
architecture (exact regular base + searched tail), the
register-avoidance/deterministic-emptiness program with the repaired
census discipline, and the third-obligation-class question that any
uniform impossibility proof must answer. **Kernel scope disclosure**:
the Lean surface `Collatz.L347.statement`/`.claim` renders the abstract
pumping core alone — walkPeriodicity, blockSplitting, windowTransfer
(abstract over any obligation family with an m-independent base
constraint), and set-level thresholdMonotonicity. THEOREM K3, LEMMA C, and the
concrete-family half of THEOREM P are warranted by this page's machine
evidence and THEOREM K4 by its SAT-derived window verdicts (pinned, not
re-run in-tree), not by the kernel; no independent adversarial
verification of this claim has a report, grade or verification record
retained in this repository, so none warrants a tier. The claim
therefore stands author-recorded at
tier 0 — the kernel fragment `Collatz.L347.claim` exists and passes the
axiom audit but is a partial warrant, disclosed here so the ledger's
`lean` column is never read as whole-statement kernel coverage, and no
independent fidelity audit of it is retained. The claim stands as
author-recorded until a record is filed under `evidence/verify/`.

## Roadmap

- [x] Proved on [_proof.md](_proof.md): class soundness and forced
  obligations, Theorem P (threshold pumping), Theorem K3 (solver-free,
  4.25M machines), Theorem K4 (window all UNSAT), and Lemma C with its
  divisibility-event bijection.
- [x] Machine evidence green in both modes, with the honest
  re-verification split for K4 stated leg by leg.
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject's
  paths and the review date, an independent fresh-context reviewer's report
  with its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; none is retained.
- [x] Partial kernel warrant disclosed: `Collatz.L347.claim` renders
  the abstract pumping core only; K3, Lemma C, and the concrete-family
  half of Theorem P are evidence-warranted, K4 by its pinned SAT-derived
  window verdicts.
- [ ] The N = 5 uniform window (sixty residues, compute-bound):
  [[research/models_computation/automatic_certificate_kills_l347/doors/n5_window/_index|n5_window]].
- [ ] K4's twelve SAT-derived verdicts pinned but not re-run in-tree:
  [[research/models_computation/automatic_certificate_kills_l347/doors/n4_window_reverification/_index|n4_window_reverification]].
- [ ] The third obligation class any uniform-in-threshold impossibility proof
  must exhibit:
  [[research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class/_index|third_obligation_class]].
- [ ] The certificate-direction modulo-base search (N = 6..16, r = 2..4):
  [[research/models_computation/automatic_certificate_kills_l347/doors/modulo_base_architecture/_index|modulo_base_architecture]].
- [ ] The register-avoidance census completion and unconditional emptiness
  mechanism:
  [[research/models_computation/automatic_certificate_kills_l347/doors/register_avoidance/_index|register_avoidance]].

**Next:**
1. Execute the N = 5 window [40, 100) — Theorem P fixes everything
   except the compute; partial windows prove nothing, so the run is
   all sixty residues or nothing (n5_window).
2. Re-establish the twelve N = 4 verdicts by re-runnable means (a
   sanctioned-solver verification round or solver-free backtracking
   enumeration), closing the one recorded-not-re-run link in K4's
   warrant (n4_window_reverification).
3. Hunt the third obligation class — inductivity chains, where the
   N >= 5 hardness empirically lives — since both known enemy webs
   collapse as wall material at high thresholds
   (third_obligation_class).
4. Push the modulo-base tail search at N = 6..16, r = 2..4: UNSAT
   extends the kills modulo the base; a surviving candidate that also
   passes the exact automaton checks of (a)-(c), with Lemma 0.1's
   finite check below the threshold, would be a G0 proof
   (modulo_base_architecture).

## Research

Approaches and exploratory work concerning L347 are collected in
[[research/models_computation/automatic_certificate_kills_l347/_index|its research collection]].
