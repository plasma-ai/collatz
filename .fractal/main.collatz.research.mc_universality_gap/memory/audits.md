---
name: audits
desc: |
  The REVIEW audit ledger: one entry per iteration -- model stamp,
  timestamp, iteration label, central claim, verdict, reason, and the
  audited-state fingerprint addendum.
created: 2026-07-30T04:32:47Z
updated: 2026-07-30T04:32:47Z
---

# audits

## 34.2

Model stamp: Claude Fable 5 (`claude-fable-5`), as this session's own identity
states. Timestamp: Thu Jul 30 06:45:31 UTC 2026. Label: 34.2.

**Central claim audited:** C4 (ATTACK's `dec_edge_proof.md`, the iteration's
lead finding): in the step-exact offset discipline with encoding
E(s,x,y) = Q(C + 2^x 3^y) + ℓ_s, branch modulus 6Q, and step-exactness on
EVERY configuration, the relation
ℓ_s ≡ ℓ_t (mod Q) is a machine bisimulation (same instruction type; INC
targets related; both DECJZ targets related); hence any pair shared mod 6Q is
bisimilar, Q ≥ b(P), m = 6Q ≥ 6·b(P), and Fence 3's DEC-edge exception is
empty — the plan's outcome (B).

**Verdict: SURVIVED** — not refuted by this pass, never "verified".

**Reason:** (i) Independent re-implementation written from the theorem's
statement alone (`tmp/review/34.2/refute_c4.py`, this seat, fresh — machine
model, bisimulation partition refinement, demand builder, and affine fitter
all my own; integrality/positivity deliberately dropped, a SUPERSET of
genuine GCFs): q=2 exhaustive (128 non-bisimilar machines × Q ∈ {1,2,3} ×
C ∈ {1,7} × ℓ_0 ∈ [0,6Q) × h ∈ [−12,12]: 230,400 systems) and q=3 stress
grid (14,112 machines with ≥2 classes, all-states-congruent labels,
2,286,144 systems) — **0 counterexamples**; three fitter controls fire
(bisimilar sharing consistent; N4 witness consistent on its 6 reachable
configurations, INCONSISTENT at full grade). Printed output read; exit 0;
~41 s. (ii) Load-bearing symbolic steps re-derived at this seat by hand
before reading any record's walk: the five-bucket residue census (p = 5
unreachable), the forced slope table (1) including DECJZ zero-branch splits,
the phase-overlap condition p' = p − δ, the δ=4 H/D1 near-miss killed only
by slope_{D1}(0) = 1/3 ≠ 1 (the "every overlap" quantifier is load-bearing),
the DEC nonzero-target division ℓ_diff = Qh/P_i with P_i | h forced by the
phase table, the zero-target singleton trick (rich family forces the slope-1
rule; the other state's unique (0,0) configuration inherits it), and the
quotient bound ∼_Q ⊆ ≈ ⟹ b(P) ≤ #∼_Q-classes ≤ Q. (iii) N4's orbit-grade
witness verified whole by my own arithmetic (21↦17, 22↦21, 24↦22, 28↦24,
36↦28; classes 3/4/0/4/0/5; m = 6 < 12 = 6·b(P); off-orbit break 23 ≠ 19) —
the grade-boundary disproof is real, so the closure's "step-exact on every
configuration" hypothesis is sharp, exactly as the staged prose states.
RESOLVE's F1 routing correction adjudicated CORRECT: the witness's modulus
6 = 2·3 has two primes, so N4 settles the orbit-grade SHARING bound, not the
orbit-grade single-completion question — the filed door text must carry F1's
split (it does; FILING.md §7). Record integrity: all three records stamped
34.2; CONVERGE/RESOLVE model stamps match the deployed pins (claude-opus-5 /
claude-fable-5).

**Fingerprint addendum.** Audited-state token: `3760b1af76a2c21ee46a8ce50824f12263d33279`.
Exact command run, from the worktree root, after all claim-bearing writes
(filings, memory fold, post-mortem, blocker notes):

```bash
cd "$(git rev-parse --show-toplevel)" &&
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.mc_universality_gap/.fractal/main.collatz.research.mc_universality_gap &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.mc_universality_gap/.fractal/main.collatz.research.mc_universality_gap/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.mc_universality_gap/.fractal/main.collatz.research.mc_universality_gap/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 34.1

Model stamp: Claude Fable 5 (`claude-fable-5`), as this session's own identity
states. Timestamp: Thu Jul 30 04:32:26 UTC 2026. Label: 34.1.

**Central claim audited:** Fence 1′ (CONVERGE's N1′, adopted by RESOLVE as the
iteration's lead finding): under the one-step separable encoding
E(s,x,y) = Q(C + A^x B^y) + ℓ_s, the four-point collision
(m | QA^x(A^δ−1) and m | QA^x(B^w−1) for some x ≥ 0, δ,w ≥ 1) holds iff no
prime p has p | B, p ∤ A, v_p(m) > v_p(Q); hence a step-exact simulator with
both zero tests forces two distinct primes each out-valuating Q inside m — no
prime-power branch modulus (no single p-adic completion) programs a
two-counter machine in this discipline, m ≥ 6, and m = 6 forces the bases to
split {2,3}.

**Verdict: SURVIVED** — not refuted by this pass, never "verified".

**Reason:** (i) Independent re-implementation written from the criterion's
statement alone (`tmp/review/refute_n1prime.py`, this seat, fresh): 13,104
tuples (m ≤ 40, Q ≤ 8, A,B ≤ 8), criterion vs bounded exhaustive direct search
— 0 disagreements; 418 both-test survivors, none of prime-power modulus; least
surviving modulus 6; all six m=6 base pairs split {2,3}. Printed output read;
exit 0. (ii) Load-bearing symbolic steps re-derived at this seat: the
two-family slope forcing (y=0 family forces a/d = 1, y=w family forces
a/d = 1/B, contradiction inside one residue class) and the
M_x = m/gcd(m,QA^x) stabilization to M_∞ = ∏_{q|m, q∤A} q^{max(0,v_q(m)−v_q(Q))}
with the gcd(B, M_∞) = 1 solvability reading — both valid. The named totality
gap (step-exactness on all configurations, reachability-restricted simulation
not excluded) is real and stands on the fence's face in the staged filing.
Record integrity: all three records stamped 34.1; CONVERGE/RESOLVE model
stamps match the deployed pins (claude-opus-5 / claude-fable-5); ATTACK's
model attribution has no recorded column (noted by CONVERGE, carried here).

**Fingerprint addendum.** Audited-state token: `af8d94f3e76bcf5fe15f0d41a4c5fd3b1cfb0c16`.
Exact command run, from the worktree root, after all claim-bearing writes
(filings, corrections, memory fold, post-mortem):

```bash
cd "$(git rev-parse --show-toplevel)" &&
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.mc_universality_gap/.fractal/main.collatz.research.mc_universality_gap &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.mc_universality_gap/.fractal/main.collatz.research.mc_universality_gap/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.mc_universality_gap/.fractal/main.collatz.research.mc_universality_gap/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 34.4

Model stamp: Claude Fable 5 (`claude-fable-5`), as this session's own identity
states. Timestamp: Thu Jul 30 10:35:46 UTC 2026. Label: 34.4.

**Central claim audited:** CONVERGE 34.4 §8 (the iteration's lead finding, the
only load-bearing NEW mathematics in an adoption iteration): no elementary
two-counter machine with b(P) = 5 is weakly universal — the monotone
certificate is sound and terminates on every configuration of every
HALT-reachable five-class shape (case analysis on an infinite run), the
4,096 HALT-free shapes halt nowhere (N2a), hence b(P) >= 6, m = 6·b(P) >= 36,
and the residual window b(P) in [6,65] is candidate-proof on both sides.

**Verdict: SURVIVED** — not refuted by this pass, never "verified".

**Reason:** (i) Fresh re-run at this seat of the claim's machine check
(`five_class_decidable_check.py`, no inputs, exact arithmetic): printed output
read — shape space 15,625; HALT-free 4,096; HALT-reachable 11,529; reductions
11,529 → 994 (zero-edge condition) → 126 (recurrence condition) → 0
(frozen-counter step); the three screen-resisting shapes confirmed HALT-free;
all 7 checks PASS, exit 0. (ii) Case A's frozen-counter contradiction — the
step CONVERGE flagged to hunt hardest — walked at this seat from the stated
rule: with both zero branches firing infinitely often, HALT on a zero target
halts the run, HALT on a recurring INC's target halts it, and HALT on a
DECJZ nonzero branch means that branch never fires on an infinite run, so the
counter is never decremented yet returns to 0 at its infinitely many zero
events — forcing the counter to sit at 0 and its INC never to fire again,
against the recurrence; the shape-quantified closure of the recurrence premise
is machine-checked over all 11,529 shapes (reduction to 0 survivors). (iii)
Leg B's orbit witness hand-walked whole in exact arithmetic at this seat:
52≡1 → (52+83)/3 = 45; 45≡0 → 129/3 = 43; 43≡1 → 126/3 = 42; 42≡0 → 126/3 =
42 fixed; decodings under E(s,x,y) = 2(20+2^x·3^y)+s are (0,1,1) → (1,1,0) →
(1,0,0) → (0,0,0), exercising both DECJZ branches on each counter; modulus 3
is a prime power. (iv) Honest trims, named: the planned fresh
partition-refinement recount of b(U₂) = 270 by this seat was NOT re-implemented
(REVIEW's line arrived at a third of its priced budget after upstream seat
overruns); b(U₂) = 270 rides its three prior independent computations (ATTACK's
producer re-run at 34.4, CONVERGE 34.3's independent implementation, the
two-algorithm staged check re-run green at CONVERGE 34.4 §9) — adopted
verdicts, not this audit's product. Record integrity: all three records
stamped 34.4; CONVERGE/RESOLVE model stamps match the deployed pins
(claude-opus-5 / claude-fable-5).

**Fingerprint addendum.** Audited-state token: `460a216e8e10312bb2fbd54398b7f4dfa62ad185`.
Exact command run, from the worktree root, after all claim-bearing writes
(filing, evidence wiring, steer fold, post-mortem):

```bash
cd "$(git rev-parse --show-toplevel)" &&
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.mc_universality_gap/.fractal/main.collatz.research.mc_universality_gap &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.mc_universality_gap/.fractal/main.collatz.research.mc_universality_gap/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.mc_universality_gap/.fractal/main.collatz.research.mc_universality_gap/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
