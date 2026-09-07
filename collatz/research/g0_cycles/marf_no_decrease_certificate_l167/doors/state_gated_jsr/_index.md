---
name: research/g0_cycles/marf_no_decrease_certificate_l167/doors/state_gated_jsr
desc: |
  Door (walled): the state-gated JSR / adelic Barabanov program -- in
  the pole coordinate u = x + c/3 the Syracuse step is exactly linear,
  and the program's root claim was that the nonnegative-matrix / PF /
  JSR / antinorm toolbox exists only at c = +1. The root claim is
  false: diag(1/c, 1) conjugates the pole-coordinate family exactly to
  the c = +1 family for every odd c, so all matrix-level content is
  c-blind; this door's evidence carries the exact-rational witness.
tags: []
sources: []
status: walled
created: 2026-07-24T12:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/marf_no_decrease_certificate_l167/doors/state_gated_jsr

[[research/g0_cycles/marf_no_decrease_certificate_l167/doors/_index|..]]

[[research/g0_cycles/marf_no_decrease_certificate_l167/doors/state_gated_jsr/evidence/_index|evidence/]]: Exact-rational witness for the wall: pole-coordinate
linearization, the diag(1/c, 1) conjugation of M_a(c) to M_a(+1)
for every odd c, the invariant cone {u <= 0, t >= 0} at c = -1,
and the twin 5-7 cycle as an eigenvalue-1 fixed vector inside the
c = +1 matrix system. Runs in under a second, no flags.

***

**Status: walled** (by exact-rational witness, carried in this door's
own evidence; the walling is a computation, not a theorem page — its
standing is stated below).

**The program.** In the pole coordinate u = x + c/3 the shortcut step
x -> (3x + c)/2^a is exactly linear: (u, 1) -> M_a(c) (u, 1) with
M_a(c) = [3/2^a, c/3; 0, 1]. The program claimed that this places the
sign datum inside matrix positivity theory — a nonnegative matrix
family "only at c = +1" — unlocking Perron–Frobenius / joint spectral
radius / Barabanov and antinorm floors, with magnitude-gated alphabets
(an all-ones climb of length K reachable only from x >= 2^K - 1) as
the nonlinear payment source, plus certified IQC multipliers and
Wazewski isolating blocks. Relative to this claim's MARF kill, the
program sits exactly in the fence the statement leaves open:
state-dependent schedules are outside the killed quantifier shape —
which is why the door lives here.

**The wall.** The root claim is false, three ways, all exact-rational
(this door's `evidence/main.py`): (i) diag(1/c, 1) conjugates
M_a(c) to M_a(+1) EXACTLY for every odd c and every a — JSR values,
Barabanov norms, and antinorm floors transport isometrically across
the whole affine family, so no matrix-level object can read the sign;
(ii) the claimed "no common invariant proper cone at c = -1" is also
false — the cone {u <= 0, t >= 0} is invariant under every M_a(-1);
(iii) the twin map's cycles live INSIDE the c = +1 matrix system: the
3n-1 5-7 cycle's word product fixes (14/3, 1) at c = -1 and,
conjugated, fixes (-14/3, 1) as an eigenvalue-1 fixed vector of the
same word in the c = +1 family. What remains after the matrix layer
is quotiented out — the all-ones gate, affine-slack sign — is
pre-existing classical arithmetic, not a positivity unlock.

**Do not conflate.** This wall is a mathematical falsification of the
specific root claim, by witness. It is independent of the separate
closure of generic "JSR / matrix-norm search" proposals, which is a
judgment with no refuting theorem; refuting either does not reopen
the other. A future norm-family attempt must survive this door's
conjugation witness even after meeting that closure's reopening
condition.

**Standing and reopening condition.** Killing instrument: the
exact-rational conjugation witness (reproducible in one line of
Fraction arithmetic; re-run via this door's evidence). Scope: any
"the matrix/positivity toolbox exists only at c = +1" root claim on
the pole-coordinate family. Standing: scope-bounded computational
falsification — the walling brick is this recorded computation, not
a filed theorem. Reopening condition: a norm family whose contraction
certificate READS the sign datum (it must consume a named +1 input
per the wall area's port discipline, take a floor shape, and still
survive the conjugation witness).
