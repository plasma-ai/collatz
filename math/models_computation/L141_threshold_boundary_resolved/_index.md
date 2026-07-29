---
name: models_computation/L141_threshold_boundary_resolved
desc: |
  L141 (threshold boundary resolved): the third seeded non-affine
  MS boundary shape — threshold forms built on descent-certificate
  thresholds N_p — is split and resolved. (c-finite): every
  threshold form with finitely many polynomial banks is EMPTY
  (the absorption lemma folds finite threshold data into a
  fixed modulus; L139 Corollary S kills it through L138's
  localization). (c-infinite), property (GM): BLOCKED, exact
  obstruction stated. Any surviving MS boundary
  satisfies (GM). Map: shortcut T.
tags: []
sources: []
id: L141
statement: |
  Let T be the shortcut map on Z_{>=1} (T(n) = n/2 for even n,
  (3n + 1)/2 for odd n) and MS the macro-step certificate class of
  L138 over the T1-T7 table of the De Mol 2-tag system D (encoding
  E(n) = a^n). A descent certificate is a parity word
  p in {0,1}^j (j >= 1, bit p_t prescribing the parity of T^t(n))
  with ones-count a_p and 3^{a_p} < 2^j; there are s_p in [0, 2^j)
  and rho_p in Z_{>=0} with T^j(n) = (3^{a_p} n + rho_p) / 2^j for
  all n == s_p (mod 2^j), and with d_p = 2^j - 3^{a_p} and
  N_p = floor(rho_p / d_p) + 1: T^j(n) < n iff n >= N_p. A finite
  threshold form is phi: Z_{>=1} -> Q_{>=0} which above its
  largest threshold is given by finitely many polynomial banks
  keyed by n mod M (M >= 1) and finitely many threshold
  indicators, arbitrary below — any finite completion of uncovered
  classes included. THEOREM ((c-finite) empty): no MS certificate
  has a boundary trajectory phi(n) = Phi(S1(n, 0)) that is a
  finite threshold form; equivalently, no finite threshold form is
  strictly T-monotone. COROLLARY (collapse criterion): any
  threshold form — finite or infinite certificate family, any
  selection rule — that is eventually per-residue polynomial for
  SOME fixed modulus admits no MS certificate boundary. FENCE
  ((c-infinite) BLOCKED, not decided): forms with property (GM) —
  phi not eventually per-residue polynomial for ANY fixed modulus
  — escape every tool of this cluster; the obstruction is exact
  and stated in the proof. NECESSITY: any MS boundary that exists
  at all satisfies (GM). [map: shortcut T]
status: proved
tier: 1
depends_on: [L138, L139]
created: 2026-07-23T19:00:00Z
updated: 2026-07-28T10:52:45Z
---

# models_computation/L141_threshold_boundary_resolved

[[models_computation/_index|..]]

[[models_computation/L141_threshold_boundary_resolved/_proof|_proof]]: Proof of
L141: the descent-certificate datum restated and re-derived (affine recurrence,
thresholds N_p), the two readings (c-fin)/(c-inf), the absorption lemma, the
(c-finite) emptiness theorem via L138 localization + L139 Corollary S, the
collapse criterion, the exact (GM) obstruction (why (c-infinite) is blocked, not
decided), the necessity positioning, post-mortem, DC1 mirror, and the
machine-check ledger.

[[models_computation/L141_threshold_boundary_resolved/doors/_index|doors/]]:
Doors of L141: the open frontier door (seed any future MS work directly at
property (GM), with the two candidate routes and what each must deliver), the
open attack brief against the (c-finite) kill (certificate identity, absorption
generality, consumption points, DC1 layer), and the walled presentation-escape
door (closed by the collapse criterion — the kill consumes the function, not its
bank decomposition).

[[models_computation/L141_threshold_boundary_resolved/evidence/_index|evidence/]]:
Machine evidence for L141: the descent-certificate identity re-verified against
direct T iteration (all parity words to j = 10), the threshold equivalence in
both directions, the absorption bookkeeping on a concrete M = 64 form, the DC1
sign layer (rho' <= 0; the uncovered D' cycle to j = 60), and mutation probes
for each. Exact integer arithmetic; quick about 0.1 s, full about 0.2 s.

[[models_computation/L141_threshold_boundary_resolved/leads/_index|leads/]]:
Leads of L141: the growing-modulus confluence -- four
monovariant-impossibility estates (MS boundaries, MARF potentials,
schema v1, schema v2) terminating at the same growing-modulus
frontier, one mechanism under the kills, one discharge interface
(L24), and the crosswalk that would make kills transport -- and
the tame/wild dichotomy -- the (GM) fence matched to Kohl's
published tame/wild divide for residue-class-wise affine
mappings, the existing toolbox for the surviving regime.

***

**Significance.** L141 closes the seeded boundary-shape program of
the MS cluster. The threshold layer is the genuinely sign-seeing
datum of the descent-certificate world: the thresholds N_p encode
the +1 of the map (the coefficient layer a_p, j, d_p is sign-blind),
so shape (c) was the seeded shape most plausibly able to consume
sign information that the affine grid of
[[models_computation/L137_macro_step_cone/_index|L137]] and the
non-affine shapes of
[[models_computation/L140_nonaffine_boundary_empty/_index|L140]]
cannot see. The resolution shows the threshold layer buys nothing
while it is finite: threshold data is finite data, absorbed above
the largest threshold into an ordinary fixed-modulus keying, where
[[models_computation/L139_tie_forcing_theorem/_index|L139]]
Corollary S kills as usual. What survives is exactly the
growing-modulus territory (GM) — and the necessity statement turns
that from a corner case into the habitat: every MS boundary that
exists lives there. The decided/blocked frontier for the whole MS
program is therefore the eventual periodicity of the induced
coefficient structure, located here exactly.

**Area frame.** [[models_computation/_index|The models_computation
chapter frames the macro-step boundary frontier this claim closes
out: the threshold shape split and resolved, naming exactly what a
surviving MS boundary must consume]].

**How to verify.** Read `_proof.md`: the descent-certificate datum
is restated self-contained and re-derived (no external claim is
load-bearing for it), and the absorption lemma, the (c-finite)
kill, the collapse criterion, and the necessity argument are each
a page of elementary arithmetic given
[[models_computation/L138_ms_localization_theorem/_index|L138]]
(shape localization) and
[[models_computation/L139_tie_forcing_theorem/_index|L139]]
(Corollary S). Run the evidence:
`python3 evidence/main.py --quick` (about 0.1 s) or full
`python3 evidence/main.py` (about 0.2 s, measured); exit 0 means
all checks pass. The evidence re-verifies the certificate identity
against direct T iteration, runs the absorption bookkeeping
mechanically, checks the DC1 sign layer exactly, and carries
mutation probes for each.

**Standing.** Proved; the proof is a re-derivation, and no prior
corpus's verification outcome is carried as evidence. Holding at
tier 1: an independent fresh-context refutation campaign
re-derived the absorption lemma with its own proof (no silent
bound: finitely many finite thresholds fold every configuration)
and machine-folded 20 random threshold forms exactly, re-derived
the descent-certificate identity by hand and machine-verified it
for all 2046 parity words to j = 10 with the threshold seam
checked at the nearest class members on both sides for all 1635
valid words, pressed the (GM) honesty claim (BLOCKED, not decided
— the obstruction negates precisely the one-polynomial-per-residue
hypothesis every step of L139's machinery consumes, verified step
by step), spelled out the necessity quantifier scopes, re-derived
the DC1 sign layer, and ran an original rotation-coverage attack
on the D' cycle that refuted an earlier wording of the DC1
coverage clause — cycle phases 7 and 10 are matched by short
valid certificates, so the certificate escape is at the cycle
minimum, exactly as the DC1 section states; the theorem content
held throughout. The proved
content is the split resolution: the (c-finite) emptiness theorem,
the collapse criterion, and the necessity statement. The
(c-infinite) fence is not a theorem and is not claimed as one: it
is the exact record of why the per-fixed-modulus machinery cannot
run under (GM), kept on this page because locating the frontier is
the claim's deliverable. The dependency set here is {L138, L139}:
the statement of record in the source registry carried only L139,
but the proof uses L138's shape localization essentially (the
decision is routed to strict T-monotonicity before any number
theory runs) — the under-recording is tightened here rather than
reproduced. The descent-certificate datum originates in the
Terras-coding world (compare
[[models_computation/L20_dk_exactly_regular/_index|L20]] and
[[models_computation/L69_terras_coding_nonregular/_index|L69]]);
it is consumed here as a shape definition only, restated above and
independently re-verified by the evidence, so no external claim is
load-bearing for it. No Lean declaration is planned for this
claim. The D' mirror carries the DC1 duty: on the 3n-1 rig the
same recurrence gives rho'_p <= 0, so every valid certificate
certifies descent from threshold 1 (thresholds vacuous) and the
sign moves the failure from thresholds to coverage — the cycle
minimum 5 of the T' cycle (5 7 10) is matched by no valid
certificate at any length (the phases 7 and 10 dip and are matched
by short certificates; the failure at the minimum suffices);
consistently, MS(D') is empty outright by
[[models_computation/L138_ms_localization_theorem/_index|L138]]'s
COROLLARY (D' mirror), so no D' shape decision arises.

## Roadmap

- [x] The split resolution proved: (c-finite) empty, the collapse
  criterion, and the necessity statement; the (c-infinite) fence is
  an exact obstruction record, deliberately not a theorem. Holding
  at tier 1 (independent fresh-context campaign: absorption lemma
  re-proved, 2046-word identity check, the (GM) honesty claim
  pressed step by step, a DC1 coverage-clause wording refuted and
  repaired with the theorem content intact).
- [x] Evidence green in quick and full modes; the dependency
  under-recording (L138 missing from the source registry) tightened
  here.
- [x] Presentation escapes closed at
  [[models_computation/L141_threshold_boundary_resolved/doors/escape_by_presentation/_index|escape_by_presentation]]
  (the collapse criterion is presentation-independent).
- [ ] The (GM) frontier — every MS boundary that exists at all lives there, and
  the two candidate routes in are recorded:
  [[models_computation/L141_threshold_boundary_resolved/doors/seed_at_gm/_index|seed_at_gm]].
- [ ] The standing attack brief against the (c-finite) kill awaits a
  fresh-context runner:
  [[models_computation/L141_threshold_boundary_resolved/doors/refute_the_resolution/_index|refute_the_resolution]].

**Next:**

1. Seed future MS boundary work directly at
   [[models_computation/L141_threshold_boundary_resolved/doors/seed_at_gm/_index|seed_at_gm]]:
   pursue the two recorded routes into (GM) territory (orbit-local tie-forcing;
   the automata-side coverage structure of L69) against what each must deliver.
2. Run the recorded designs at
   [[models_computation/L141_threshold_boundary_resolved/doors/refute_the_resolution/_index|refute_the_resolution]]
   fresh-context — each attack names what a hit would break.
