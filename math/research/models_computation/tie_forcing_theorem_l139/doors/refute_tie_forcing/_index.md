---
name: research/models_computation/tie_forcing_theorem_l139/doors/refute_tie_forcing
desc: |
  Attack program against L139 and its Corollary S: re-verification
  of the proof's objects at moduli off the author grid, and a
  complete disjunct-enumeration LP search for a strictly T-monotone
  per-residue-affine survivor at P = 4 and P = 8 with honest
  eventually-semantics. Both designs executed by the independent
  fresh-context verification: every probe agrees (the evidence folds
  them in); the LP search is empty at P = 4 and P = 8. Walled;
  reopens on a SAT pattern or an off-grid probe failure.
tags: []
sources: []
status: walled
created: 2026-07-23T17:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/tie_forcing_theorem_l139/doors/refute_tie_forcing

[[research/models_computation/tie_forcing_theorem_l139/doors/_index|..]]

***

**Target.** The theorem's structural spine (self-loop, CRT walk,
halving cycles) and Corollary S (no strictly T-monotone
Z_{>=1} -> Q_{>=0} is eventually per-residue polynomial).

**Design 1 — off-grid structural probes.** Re-verify the proof's
objects at moduli the author's own validation did not grid (M in
{5, 7, 20, 30, 40, 56, 112}): the -1 self-loop realizedness,
the Step-3 CRT walk (v odd steps, class constancy across instances,
landing class == 0 mod W), and the Step-4 halving cycles (closure;
per-edge witness instances n == 0 mod 2W with
v_2(n+1) = v_2(n/2+1) = 0, mapping class-to-class as claimed). Any
failure refutes the proof's mechanism directly. Status: this
claim's own evidence (`evidence/main.py`) folds these moduli into
its 20-modulus grid — every probe agrees with the proof.

**Design 2 — complete disjunct-enumeration LP attack on Corollary
S, degree <= 1.** Search exhaustively for a strictly T-monotone
per-residue-AFFINE function at modulus P, with honest
"eventually" semantics: for each realized edge the difference
D(k) = const + slope k along the edge's instance AP must be
eventually >= the margin, which for affine data is exactly the
disjunction [slope >= 1 (scaled)] OR [slope = 0 AND const >= 1].
Enumerate all disjunct patterns; solve each as an exact LP over Q.
Completeness: any real candidate scales to satisfy some pattern
(multiply A by a large integer), so all-patterns-UNSAT at P
corroborates Corollary S at (P, degree <= 1); a single SAT converts
to an explicit counterexample and refutes it. Run at P = 4 and
P = 8 (P = 8 subsumes the cutoff-K = 2 keying of
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]]'s
shape (b)).
A weak variant runs the same machinery with weak margins plus a
demanded strict eventual drop on one forced halving-cycle edge —
the theorem predicts UNSAT on every such edge.

**Standing.** Walled: both designs were executed by the independent
fresh-context verification recorded in the claim's Standing —
Design 1's moduli are folded into the committed 20-modulus
evidence grid with every probe agreeing, and Design 2 ran
exhaustively with all disjunct patterns UNSAT at P = 4 and
P = 8. The wall reopens on a SAT pattern (which converts to an
explicit counterexample to Corollary S) or on a structural probe
failing at an off-grid modulus; higher P or degree >= 2
machinery are the natural widenings. The theorem's proof does
not depend on either design succeeding or failing — this door
preserves the strongest known attack surface for any future
refutation attempt.
