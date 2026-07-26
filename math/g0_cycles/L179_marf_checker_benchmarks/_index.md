---
name: g0_cycles/L179_marf_checker_benchmarks
desc: |
  L179 (MARF checker benchmarks): the exact-arithmetic certificate
  checker's five pre-registered verdicts, as certified results.
  B1 binary GCD PASSES (K = 1, delta = 1 exact, polynomial slack
  certificates). B2 3n-1 global descent REFUSED 148/148 (cycle and
  family paths). B3 basin-{1,5,17}: refused with family witnesses
  only -- the L167 kill transported. B4 honest-T zoo refused
  148/148. B5 kill transport verbatim to truncated accelerated
  maps A_J, 40/40 templates. Proved; map: honest T and twin.
tags: []
sources: []
id: L179
statement: |
  Honest 2-branch map T (T(n) = (3n+1)/2 for n odd, n/2 for n even)
  and its 3n-1 twin T'; certificates are MARF-class data
  (alpha, beta, gamma over Z/2^m, delta > 0, n0) over a template
  (K, m, U) as in L167, judged by the decrease condition (D):
  R(map^K(x)) - R(x) <= -delta for every x > n0 with R defined at
  both window endpoints, plus the coercivity certificate (C):
  alpha + sum of the negative beta_u > 0. Every verdict-path sign is
  an integer power comparison (no floats decide anything). The five
  pre-registered benchmark verdicts, as certified results: (B1)
  binary GCD (Stein) PASSES in tuple mode -- R = log2 a + log2 b,
  K = 1, delta = 1 exact and attained; each of the five branches
  carries a replayable polynomial certificate (the slack
  a*b - 2*a'*b' has nonnegative coefficients in bijective shifted
  guard variables), guard coverage is parity x trichotomy, and
  R >= 0 forces termination in at most log2(a0*b0) steps. (B2) the
  148-row 3n-1 global-descent zoo (6 coefficient patterns x K in
  {1,2,4,8} x m in {0,2} x n0 in {4, 100, 10^6}, gamma-spiced,
  n0 = 2^68 and delta = 1/100 spot rows) is REFUSED 148/148: the
  cycle path (a twin cycle above n0 forces R to return while (D)
  demands a drop) carries every n0 = 4 row, and exact family
  witnesses -- members of the L167 kill families confirmed by the
  window decision -- carry every row at every threshold, including
  a witness above 2^68. (B3) the same zoo at n0 = 136, where all
  three twin cycles {1}, {5,7,10}, {17,...,34} lie inside [1, 136]
  and every x in [1, 136] provably reaches one: refused 148/148
  with every refutation a family witness strictly above the basin
  -- the L167 expressiveness kill transported to the twin, a class
  signal, not an instrument failure. (B4) the honest-T zoo is
  refused 148/148, in constructive agreement with L167. (B5) the
  kill transports VERBATIM to every truncated accelerated map A_J
  (even x -> x/2; odd x -> (3x+1)/2^min(nu2(3x+1), J)), all 40
  templates (J in 1..5, K in {1,2,4,8}, m in {0,2}): CLIMB's odd
  steps have nu2(3x+1) = 1, so A_J agrees with T on climbs for
  every J; DESC and JUMP_X1 are all-even; JUMP_X's odd step takes
  the tail branch and still realizes direction e_x; the Farkas
  combination (1, L3-1, K, K(L3-1)) cancels exactly with right-hand
  side -L3. Truncation frontier = enumeration cost 2^(KJ+m), never
  kill validity. Addendum (PASS path end to end): on the synthetic
  guard-complete system S7 (seven branches, one log2-climbing
  branch x = 7 mod 8 -> 2x+3 that fires only at deep-nu2(x+1)
  sources and pays through the read), R = log2 x +
  (3/4) nu2(x+1), delta = 1/8, n0 = 64 is delta-valid -- provable
  by an exact per-guard-class derivation -- while the alpha-only
  variant FAILS at the witness x0 = 71 and is infeasible uniformly
  in n0 by a two-window sign clash (the 7 mod 8 branch forces
  alpha < 0, the 0 mod 4 branch forces alpha >= delta). [map:
  honest 2-branch T and its 3n-1 twin]
status: proved
tier: 1
depends_on:
  - L167
created: 2026-07-23T18:20:00Z
updated: 2026-07-23T18:16:10Z
---

# g0_cycles/L179_marf_checker_benchmarks

[[g0_cycles/_index|..]]

[[g0_cycles/L179_marf_checker_benchmarks/_proof|_proof]]: Proof of L179: the
exact window decision (every verdict-path sign an integer power comparison), the
cycle-path and family-path refutation lemmas, the five GCD branch certificates,
the 148-row zoo refusals on the twin and on honest T, the basin transport of the
L167 kill, the verbatim A_J transport on all 40 templates, and the seven-class
exact PASS derivation for the synthetic system S7 with the alpha-only two-window
infeasibility.

[[g0_cycles/L179_marf_checker_benchmarks/doors/_index|doors/]]: Doors on L179:
the two lanes the benchmark family leaves -- nu2_native_termination (open:
positive use of the certificate language, a tuple-mode prover generalizing the
ad-hoc GCD route to the shift-and-add algorithm family) and basin_certificates
(walled by L167 transported to the twin: the class cannot express basin descent
even where it is true, and a language that could would carry the open
conjecture's own strength).

[[g0_cycles/L179_marf_checker_benchmarks/evidence/_index|evidence/]]: Machine
evidence for L179: the enclosure witnesses and exact window decision, the five
GCD branch certificates with coverage, the re-derived twin cycles and [1,136]
basin audit, exact decrease witnesses for all 444 zoo rows (twin, basin re-run,
honest T), the four-family A_J transport with Farkas kill on all 40 templates,
the seven-class exact S7 PASS derivation with brute-force cross-check and the
alpha-only infeasibility, and mutation controls. Big ints and Fractions only;
~0.2 s.

***

**Conventions.** T is the honest 2-branch map (not the shortcut):
T(n) = (3n+1)/2 for n odd, n/2 for n even; T' is the 3n-1 twin. L3
denotes log2 3, carried symbolically and signed via the certified
enclosure 84/53 < L3 < 485/306. MARF certificates, templates
(K, m, U), and the kill families (CLIMB, DESC, JUMP_X1, JUMP_X) are
as on [[g0_cycles/L167_marf_no_decrease_certificate/_index|L167's MARF
no-decrease certificate]]. A_J is
the truncated accelerated map: even x -> x/2; odd x ->
(3x+1)/2^min(nu2(3x+1), J).

**Significance.** L167 kills the MARF class on T by theorem; this
claim is the instrument-level complement, stated as a proposition
about certified results rather than a process log. The benchmark
family pins down what the checker's verdicts are worth in both
directions. Positive controls: a true nu2-native descent (binary
GCD) and a true nu2-requiring descent with a paying climb branch
(S7) are certified PASS by replayable exact certificates -- the
refusals below are not an instrument that refuses everything.
Negative controls: two 148-row zoos of claimed certificates are
refused with exact witnesses, so verdicts agree constructively with
the L167 theorem. Class signal: at the basin threshold the twin zoo
dies by family witnesses alone, transporting the expressiveness
kill to 3n-1 -- the checker separates "cannot express basin
descent" from "no descent exists". Transport: the kill survives
every bounded acceleration A_J because the killing families live in
branches every truncation contains; certificate-language verdicts
should be computed on the honest map and transported, not
recomputed, into accelerations, where exhaustive class enumeration
costs 2^(KJ+m).

**How to verify.** Run `evidence/main.py` (~0.2 s; `--full` extends
the S7 brute-force sweep to 10^6, ~0.7 s). It re-derives, with no
floats anywhere: the enclosure witnesses and the exact window
decision; the five GCD branch certificates and their coverage; the
three twin cycles, the [1, 136] basin audit, and the cycle-path
premises; exact decrease witnesses for all 444 zoo rows (both
systems and the basin re-run); the four-family transport and Farkas
kill on all 40 A_J templates; the seven-class exact PASS derivation
for S7 plus the brute-force sweep, the alpha-only failure at
x0 = 71, and the two-window infeasibility at member magnitudes up
to 2^80; and mutation controls (a true certificate admits no
witness; corrupting a class margin breaks the certification).

**Standing.** Proved at the stated scope: every verdict in
the statement is re-derived here by exact arithmetic. The
supporting checker around those verdicts carries its soundness
contract in prose (_proof.md section 1): refutation paths are
witness-exact and claim-bearing; the prover's PASS path is
incomplete by design and honest about UNDECIDED (arithmetic that
cannot be completed exactly parks the class rather than skipping
the check); the bitvector-search lane is a candidate generator
whose outputs are re-verified exactly and is never claim-bearing --
it is accordingly not rebuilt here. Doors:
single positive-use lane (tuple-mode termination certification
beyond GCD) open; basin certification walled by the transported
L167 kill. Holding at tier 1: an independent fresh-context
refutation campaign — the seven-class guard derivation re-derived
line by line with every margin recomputed by hand and
145^8 < 2^11 * 71^8 verified, an exact independent sweep on
(64, 2e6] (double the evidence cap) with zero violations, the
alpha-only two-window clash re-derived with members above 2^100,
all five Stein slacks hand-expanded, an independent basin audit
(peak 2188 exact) and A_J transport re-verified at four (J, K)
cells, and the catch-and-skip hazard confirmed structurally absent,
with all three evidence modes exit 0 — failed to refute the claim.

**Statement provenance and reconciliation.** The registry row and
the source proof page agree on the five benchmark verdicts and the
PASS-path addendum; the rewrite makes three scoping decisions
explicit. (1) The claim is the proposition about certified results;
run logs, audit trails, and rerun matrices of the source estate are
process history and carry no weight here -- the evidence re-derives
the verdicts instead of replaying artifacts, so the source's
byte-stability accounting (corrected there to certificate scope) has
nothing resting on it in this corpus, where committed output is
reader convenience with zero evidentiary weight. (2) The source's
B6 (the K = 1 compound kill) is part of L167's statement and is
evidenced there; it is not restated as a benchmark verdict. (3) The
source's PASS verdict for S7 rested on a 256-class machine ledger;
the rewrite strengthens this to a seven-guard-class exact
derivation (each class: reads determined or adversely bounded by
residue arithmetic, the log ratio enveloped by a monotone rational
bound, the margin certified by one power comparison), which the
brute-force sweep cross-checks. The source's Tier-1 label belongs
to the old verification economy and is not carried; this page's
tier stands on re-derived proof, re-run evidence, and the
fresh-context refutation campaign recorded in Standing.

**Area frame.** [[g0_cycles/_index|The g0_cycles chapter frames this
claim as the MARF fence's instrument record: the exact-arithmetic
checker that adjudicated the certificate class, carrying its five
benchmark verdicts]].

## Roadmap

- [x] All five benchmark verdicts and the S7 PASS addendum
  re-derived by exact arithmetic (no floats on any verdict path);
  evidence green.
- [x] Tier 1: an independent fresh-context refutation campaign
  survived (guard derivation re-derived line by line, independent
  sweep to 2e6, basin audit, A_J transport).
- [x]
  [[g0_cycles/L179_marf_checker_benchmarks/doors/basin_certificates/_index|basin_certificates]]
  walled -- the L167 kill transported to the twin: the class cannot express
  basin descent even where descent is true.
- [ ]
  [[g0_cycles/L179_marf_checker_benchmarks/doors/nu2_native_termination/_index|nu2_native_termination]]
  -- a guard-complete tuple-mode class prover for the shift-and-add family,
  generalizing the ad-hoc GCD route.

**Next:**

1. Build the tuple-mode prover the door records -- the one positive
   lane the benchmark family leaves, under the same exactness
   contract (every sign an integer power comparison).
