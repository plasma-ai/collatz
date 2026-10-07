---
name: theory/models_computation/L141_threshold_boundary_resolved/_proof
title: Proof of L141 (threshold boundary resolved)
desc: |
  Proof of L141: the descent-certificate datum restated and
  re-derived (affine recurrence, thresholds N_p), the two readings
  (c-fin)/(c-inf), the absorption lemma, the (c-finite) emptiness
  theorem via L138 localization + L139 Corollary S, the collapse
  criterion, the exact (GM) obstruction (why (c-infinite) is
  blocked, not decided), the necessity positioning, post-mortem,
  DC1 mirror, and the machine-check ledger.
tags: []
sources: []
created: 2026-07-23T18:49:24Z
updated: 2026-10-07T19:56:18Z
---

# Proof of L141 (threshold boundary resolved)

***

Conventions as on
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]],
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]],
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]]:
T is the shortcut map (T(n) = n/2 for even n, (3n + 1)/2 for odd
n), MS the macro-step certificate class over the T1-T7 table of
the De Mol 2-tag system D, boundary trajectory
phi(n) = Phi(S1(n, 0)). By L138's shape localization, deciding a
boundary shape X is exactly deciding the strict T-monovariant
shape X: an MS certificate with boundary phi exists iff
phi(n) > phi(T(n)) for all n >= 2. No cone system is needed on
this page: every decision below is by theorem, not by LP run.

## The datum, restated self-contained

A *descent certificate* is a parity word p in {0,1}^j (j >= 1,
bit p_t prescribing the parity of T^t(n)) with ones-count a_p and
3^{a_p} < 2^j. Standard affine composition gives s_p in [0, 2^j)
and rho_p in Z_{>=0} with T^j(n) = (3^{a_p} n + rho_p) / 2^j for
all n == s_p (mod 2^j), the trajectory following parities p
exactly. The recurrence (re-derived, and machine-verified as
evidence leg 1): start (s, a, rho) = (0, 0, 0); at step t, adjust
s by 2^t if the current representative's parity disagrees with
p_t, and at odd bits update a -> a + 1, rho -> 3 rho + 2^t. Each
odd step contributes its 2^t through the +1 of the map, so
rho_p >= 0 always — rho_p is where the sign lives. Writing
d_p = 2^j - 3^{a_p} (positive exactly by validity) and
N_p = floor(rho_p / d_p) + 1: for n == s_p (mod 2^j), n >= 1,
T^j(n) < n iff rho_p < d_p n iff n >= N_p. The threshold N_p is
the sign-seeing datum: the seeded shape (c) is "per-class
thresholds entering non-affinely" — boundary values whose
per-class coefficients consume the N_p (or indicators
[n >= N_p]) as data.

## The two readings

The seed covers two structurally different classes, separated by
whether the keying is finite.

**Definition ((c-fin): finite threshold form).**
phi: Z_{>=1} -> Q_{>=0} is a *finite threshold form* if there
are: a modulus M >= 1; a finite bank set B; finitely many
thresholds N_1 <= ... <= N_m in Z_{>=1}; a key map
kappa: Z_{>=1} -> B which, on n >= N_m, is determined by
(n mod M, [n >= N'_1], ..., [n >= N'_l]) for finitely many
further thresholds N'_i <= N* (some N* >= N_m); and per-bank
polynomials P_b in Q[x] with phi(n) = P_{kappa(n)}(n) for all
n >= N_m, phi arbitrary (Q_{>=0}-valued) below N_m. The
certificate instance: banks = a finite certificate family with
bounded lengths j_p <= J (classes refinable to the common modulus
M = 2^J), thresholds the N_p, coefficients arbitrary functions of
the threshold data — "entering non-affinely" costs nothing, since
per bank they are constants. Coverage remark: a boundary
trajectory is total, so members above the thresholds matched by
no certificate must still be keyed somewhere; the definition
covers every finite completion (uncovered residues get their own
banks). The kill below is therefore coverage-agnostic: it does
not care whether the family covers, only that the completion uses
finitely many polynomial banks.

**Definition ((c-inf): growing-modulus threshold form).** phi
built the same way from an infinite certificate family (e.g. a
regular language of certificate words with unbounded lengths),
key kappa(n) = the selected matching certificate, coefficients
depending on kappa(n) and its threshold data. The genuinely new
case — the defining separation from (c-fin) — is: (GM) there is
NO pair (N0, M) such that phi restricted to [N0, oo) is
per-residue polynomial mod M. (A presentation with infinitely
many banks whose values glue into finitely many per-residue
polynomials is a degenerate presentation of a (c-fin)-type
function; see the collapse criterion.)

## Lemma (threshold absorption)

Every finite threshold form is eventually per-residue polynomial
(in the sense of
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]'s
definitions) with modulus M and threshold N0 = max(N_m, N*) + 1.

*Proof.* For n >= N0 every indicator [n >= N_i], [n >= N'_i] is
constantly 1, so kappa(n) depends on n mod M alone; write beta(r)
for the bank of residue r. Then phi(n) = P_{beta(n mod M)}(n) for
all n >= N0: one polynomial per residue class r mod M. The
finitely many below-threshold values are absorbed by the
threshold N0 — "eventually" costs nothing for impossibility, as
in [[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]]'s
below-threshold note. QED.

The point: *threshold data is finite data*. However non-affinely
the N_p enter the coefficients, they enter as per-bank constants,
and above the largest threshold the indicator structure freezes.
Nothing about the shape survives that a fixed modulus does not
already see. Evidence leg 3 runs this bookkeeping mechanically on
a concrete form (M = 64, three thresholds), and a mutation probe
confirms the freeze genuinely fails below N0.

## Theorem ((c-finite) decided empty)

No MS certificate (values factoring through Q_{>=0} as in L138's
margin/Q form) has a boundary trajectory that is a finite
threshold form. Equivalently, by localization: no finite
threshold form is strictly T-monotone.

*Proof.* Suppose phi is a finite threshold form with
phi(n) > phi(T(n)) for all n >= 2. By the absorption lemma, phi
is eventually per-residue polynomial (modulus M, threshold N0).
By [[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
Corollary S, no strictly T-monotone Z_{>=1} -> Q_{>=0} is
eventually per-residue polynomial — any modulus, any degrees.
Contradiction. By
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
(localization), an MS certificate with such a boundary would
produce exactly such a phi. QED.

The decision is complete for the class: empty, no SAT branch, no
candidate. This is a theorem-kill, not an LP outcome, so no
Farkas certificate applies; the machine evidence corroborates the
two ingredients this page adds — the certificate identity and the
absorption bookkeeping — plus the DC1 sign layer.

## Corollary (collapse criterion — the exact decided/blocked frontier)

Let phi be ANY threshold form (finite or infinite certificate
family, any selection rule, any threshold organization). If there
exist N0 and M such that phi restricted to [N0, oo) is
per-residue polynomial mod M — in particular whenever the
coefficient assignment factors above some threshold through
n mod M for a fixed M — then no MS certificate has boundary phi.

*Proof.* That is literally eventual per-residue polynomiality;
L139 Corollary S plus L138 localization, as above. QED.

So the decided/blocked frontier for shape (c) is exactly the
eventual periodicity of the induced coefficient structure:
everything on the fixed-modulus side of (GM) is dead, whatever
its presentation.

## (c-infinite): blocked — the exact obstruction

A genuinely growing-modulus form — one satisfying (GM) — escapes
every tool of this cluster. The obstruction, precisely: the
tie-forcing machinery of
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]] is
per-FIXED-modulus. Its hypothesis names one modulus M and one
polynomial per residue class; its proof manipulates exactly that
data inside the single lattice P = lcm(4, M):

1. *Degree kill at -1* (proof step 1) compares A along the
   realized self-loop of the class -1 mod P (instances
   n == -1 mod 2P); "polynomial vs
   polynomial on an AP tail" requires both endpoints' restrictions
   to be single polynomials on that AP.
2. *Forward flood* (step 2) propagates forced constancy
   class-to-class along realized edges of the digraph mod P —
   again one polynomial per class.
3. *CRT walk* (step 3) builds instance families as full AP tails
   n = 2^v u - 1, u fixed mod P, inside the fixed lattice.
4. *Cycle equalization* (step 5) sums constant differences around
   a finite cycle of classes mod P; undefined when a class
   carries infinitely many constants.

Under (GM), no modulus P admits one polynomial per residue class
on any common tail — that would be "phi eventually per-residue
polynomial mod P", which (GM) negates for every P. So "one
polynomial per class" fails at every P simultaneously: no step of
the argument can even be stated for such phi, let alone run. The
refinement trick that killed
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]]'s
shape (b) (key periodic mod 2^(K+1), hence refine M) is exactly
what (GM) forbids: there is no modulus at which the keying
stabilizes.

**What would decide (c-inf).** Either (i) tie-forcing along single orbits — an
orbit-local, key-agnostic descent obstruction that never aggregates values into
per-class polynomials; no such tool exists in this corpus. Or (ii) the
automata-side route: the Terras-coding relation is not synchronized-regular
([[theory/models_computation/L69_terras_coding_nonregular/_index|L69]]) — the same
growing-modulus structure seen from the word side; minimal-DFA sizes for the
coding languages grow precisely because live prefixes carry unbounded extension
state. One structure, two formalisms. A decision of (c-inf) by either route is
new technology, not a gap-filling calculation. This is the
[[research/models_computation/threshold_boundary_resolved_l141/doors/seed_at_gm/_index|seed_at_gm]]
door.

## Necessity (why the blocked territory is the habitat)

By L139 Corollary S (unconditional), any MS boundary that exists at all is not
eventually per-residue polynomial for any M — i.e. it satisfies (GM). Quantifier
scope, spelled out: for boundaries factoring through Q_{>=0}, this is L138
localization plus Corollary S; for boundaries not factoring through Q_{>=0} —
e.g. genuinely ordinal-valued — "eventually per-residue polynomial" cannot hold
at all, polynomials being Q-valued, so (GM) holds vacuously. Either way the
habitat statement stands; the ordinal case stays open only on the killing side,
as
[[research/models_computation/nonaffine_boundary_empty_l140/doors/beyond_the_seeded_shapes/_index|L140's
residual catalog]] records. Together with L140 (capped v_2 keying dead for
every cutoff; lex secondaries dead), the growing-modulus territory is not a
corner case: it is the necessary habitat of any surviving MS certificate, and
(c-inf) being blocked-not-decided is the honest frontier of the whole MS
program.

## Post-mortem ((c-finite))

The reachable family that kills every finite threshold form is
the same one that killed L140's shapes (a) and (b): the -1
self-loop classes seeding the degree kill, the CRT odd-chain walk
landing in the 0-mod-W classes, and the 0-mod-W halving cycles
where the forced ties contradict strictness — all inside the
fixed lattice mod P that the absorption lemma produces. Not the
L28 window family: threshold forms die at tie-location level,
before any amortization margin is consulted. The threshold layer
— the genuinely sign-seeing datum — buys nothing here because it
is finite data: absorption folds it into the "eventually", and
the tie-forcing families live arbitrarily far out. A shape must
consume UNBOUNDED sign-seeing data along the orbit — the (GM)
territory — to even escape the statement.

## DC1 (where the +1 enters; D' mirror)

In the shape's data the coefficient/denominator layer
(a_p, j, d_p = 2^j - 3^{a_p}) is sign-blind — identical for the
3n-1 rig. The sign enters exactly through rho_p, hence through
the thresholds: for the 3n-1 shortcut T' (T'(n) = n/2 even,
(3n - 1)/2 odd) the same recurrence updates rho -> 3 rho - 2^t at
odd bits, giving rho'_p <= 0 for every word, so d_p n > 0 >=
rho'_p and every valid certificate certifies descent from
N'_p = 1 — thresholds vacuous (evidence leg 4, all words to
j = 10). Why that does not contradict D' immortality: the cycle
minimum 5 of the T' cycle 5 -> 7 -> 10 -> 5 is matched by no
valid certificate at any length — the cycle's parity word read
from 5 is periodic with ones-density 2/3 and 3^{2/3} > 2, so
every prefix read from 5 has 3^a >= 2^j (evidence leg 5, exact
integers to j = 60). The phases 7 and 10 genuinely dip and are
matched by short valid certificates ((1,0) at 7, (0) at 10);
the coverage failure at the cycle minimum is what blocks every
certificate from covering D'. On the
3n-1 side the sign moves the failure from thresholds to
coverage. The (c-finite) kill is consistent: it proves shape
emptiness, and on D' the entire class MS(D') is already empty
outright
([[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
COROLLARY (D' mirror)) — a fortiori no D' threshold-form
boundary exists.
No sound-for-both-signs mechanism derives a descent conclusion,
so the sign duty is respected: the kill consumes the tie-forcing
families of the 3n+1 realized digraph, and its D' analog holds
for the separate (cycle) reason.

## Machine check

`evidence/main.py` (exact integer arithmetic; stdlib on
`tools/`): leg 1 re-verifies the certificate identity for all
parity words to j = 10 (2046 words) against direct T iteration on
the first 50 class members, including the threshold equivalence
in both directions with instances on both sides of N_p wherever
the class has them; leg 3 runs the absorption bookkeeping on a
concrete finite threshold form (M = 64, banks of degrees 1-2,
three global thresholds) over [N0, 20000]; legs 4-5 check the DC1
sign layer (rho'_p <= 0 for all words to j = 10; the T' cycle
(5 7 10) never below its minimum 5; all parity prefixes read from the cycle
minimum 5 invalid to j = 60); mutation probes confirm the 3n+1
side has genuinely
non-vacuous thresholds (the sign contrast is real), that
perturbing rho_p breaks the identity, and that the absorption
freeze fails below N0. Measured: quick about 0.1 s, full about
0.2 s; exit 0 = all checks pass.
