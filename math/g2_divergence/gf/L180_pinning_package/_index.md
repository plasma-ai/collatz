---
name: g2_divergence/gf/L180_pinning_package
desc: |
  L180 (the pinning package): four unconditional wall theorems on
  adelic radii of orbit GFs of (ax+k)/2^sigma. Lemma R: all p-adic
  radii of F_n pin at exactly 1 (p not dividing k), so a D2 orbit's
  adelic radius product is 1/lambda < 1. Prop W: no finite-window
  Z-linear transform escapes the 2-adic pinning. Prop W': the
  canonical stream pins at every prime (exact gap law); every
  window transform is a faithful rationality proxy. Family C:
  radii-only rationality criteria below 1 are false. Proved.
tags: []
sources: []
id: L180
statement: |
  Setting as in L172: a >= 3 odd, k odd, sigma in {0, 1},
  U(x) = (a x + k)/2^sigma for x odd and x/2 for x even (sigma = 0
  the unshortened normalization C, sigma = 1 the shortened T);
  a_m = U^m(n), F_n(z) = sum_{m>=0} a_m z^m. For a prime p and an
  integer series G = sum b_m z^m, R_p(G) = 1/limsup |b_m|_p^{1/m}
  (always >= 1) and R_infty(G) is the archimedean radius; "D2
  orbit" means limsup |a_m|^{1/m} = lambda > 1. The pinning
  package, four unconditional theorems about orbits that are not
  eventually periodic:
  Lemma R (adelic radius pinning): for every prime p not dividing
  k, v_p(a_m) = 0 for infinitely many m; hence R_p(F_n) = 1
  exactly for every such p, and for k = +-1 a D2 orbit has adelic
  convergence-radius product R_infty(F_n) prod_p R_p(F_n) =
  1/lambda < 1.
  Proposition W (window closure at p = 2): for every nonzero
  integer window c = (c_0, ..., c_{w-1}), the stream
  b_m = sum_i c_i a_{m+i} has v_2(b_m) = nu := min over nonzero
  c_i of v_2(c_i) for infinitely many m; hence R_2(G_c) = 1 and
  R_infty(G_c) <= 1 -- no finite-window Z-linear transform of the
  orbit raises the 2-adic radius above 1.
  Proposition W' (canonical stream, full pinning): the stream
  b_m = 2 a_{m+1} - a_m vanishes exactly at even steps and is odd
  at odd steps, so R_2(G) = 1; for every odd prime p not dividing
  k, R_p(G) = 1, via the exact gap law
  min(v_p(b_m), v_p(b_{m'})) <= v_p(2^g - 1) at consecutive odd
  steps m < m' of gap g = m' - m; and z G(z) = (2 - z) F_n(z) -
  2 a_0, so G -- and in fact every nonzero window transform G_c --
  is rational iff F_n is (faithful rationality proxies). For
  k = +-1 the canonical stream has every radius pinned.
  Counterexample family C (radii-only criteria are false below
  radius 1): for every T >= 1, H_T(z) = sum_m (2^ceil(m/T) +
  1_S(m)) z^m with S infinite, not eventually periodic (e.g. the
  squares) has integer coefficients, R_infty = 2^(-1/T)
  (arbitrarily close to 1), R_p = 1 for every prime p, and is
  irrational; so at every threshold r < 1 there is no true
  criterion "integer coefficients + R_infty >= r + any radii
  condition some H_T satisfies => rational". [map: parity-driven
  affine systems (ax+k)/2^sigma, both normalizations]
status: proved
tier: 1
depends_on: [L172]
created: 2026-07-23T22:45:00Z
updated: 2026-07-28T10:41:55Z
---

# g2_divergence/gf/L180_pinning_package

[[g2_divergence/gf/_index|..]]

[[g2_divergence/gf/L180_pinning_package/_proof|_proof]]: Proof of L180 (the
pinning package): Lemma R by halving descent and unit-step arithmetic; Sub-lemma
P (word-to-orbit periodicity, restated from L172); Prop W by
F_2-linear-recurrence determinism plus Sub-lemma P; Prop W' by the exact gap
law, reduced mod p^s and bounded by lifting-the-exponent; family C by explicit
construction. With the Remark-I indicator dichotomy.

[[g2_divergence/gf/L180_pinning_package/doors/_index|doors/]]: Doors of L180.
Two open doors: the MT1 below-radius-1 criterion (the named theorem target, its
five proven constraints, and the sharpened odd-prime valuation-growth crossing
shape with the 5x+1 kill test) and the Remark-I AP-dichotomy resolution for the
value-set indicator series.

[[g2_divergence/gf/L180_pinning_package/evidence/_index|evidence/]]: Machine
evidence for L180: unit recurrence per prime (Lemma R), the canonical stream's
exact support and closed forms, special primes, the gap law on every consecutive
odd-step pair (incl. T-norm climbs), the Prop-W lock/recur dichotomy,
faithfulness algebra as truncated formal identities, the family C construction,
and mutation controls. Exact arithmetic; exit 0 = green.

[[g2_divergence/gf/L180_pinning_package/leads/_index|leads/]]:
Leads of L180: one open observation -- the div-corridor narrowing
of the Remark-I AP branch: L325's mod-3 lemma plus forward
closure kill every AP with 3 not dividing d, and L327's per-block
capacity prices the all-odd case, confining survivors to 3 | d
with offset prime to 3 (6 | d all-odd). Narrowed, not closed; the
door's no-D2-leverage fence stands.

***

**Significance.** By
[[g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172]]
(the dependency: its C2 makes irrationality of F_n the divergence
signature this package constrains, and its Lemma A anchors the
door-(d) crossing shape below), a divergent orbit has irrational
F_n; the natural upgrade path is to force MORE than irrationality --
transcendence-grade exclusions via adelic
rationality/algebraization criteria (Borel-Dwork, Polya-Bertrandias,
Cantor, Bezivin-Robba, Andre, Bost-Charles). The pinning package is
the exact, unconditional reason that path stalls at the level of
convergence radii: every non-archimedean convergence radius of F_n
is pinned at exactly 1 (Lemma R), so a D2 orbit's adelic product is
1/lambda < 1 by the D2 hypothesis itself; no finite-window Z-linear
transform escapes at p = 2 (Prop W), the canonical faithful proxy
escapes at no prime (Prop W'), and no radii-only criterion below
radius 1 is even true (family C). Every statement is a wall theorem:
it closes doors and sharpens the named open target, and the walls
are proved, not conjectured.

**Fence (honesty).** Nothing here claims or approaches D2-exclusion. The package
is map-blind by design -- every statement holds verbatim on 5x+1 (and is
machine-checked there), so radii cannot carry a 3-versus-5 distinction; any
future positive criterion's discriminant must live in the one-step ratio-set
data ({1/2} u (a, a+1] at C-norm; margins 3 < 2^2 < 5), exactly as family C's
remark pins down. The open program that would use these walls -- a
Polya-Carlson/Szego analogue below radius 1, and the two residual routes it
leaves -- is recorded on the doors, not claimed:
[[g2_divergence/gf/L180_pinning_package/doors/mt1_below_radius_one_criterion/_index|mt1_below_radius_one_criterion]]
(the named theorem target, five proven constraints, and the sharpened odd-prime
valuation-growth crossing shape) and
[[g2_divergence/gf/L180_pinning_package/doors/ap_dichotomy_indicator/_index|ap_dichotomy_indicator]]
(the one place Polya-Carlson genuinely applies at radius 1 to a forward-orbit
object, with its unresolved AP branch).

**Statement provenance.** The statement is faithful to the frozen
statement of record: the four theorems ARE the claim, and all four
are proved on this page -- the claim files as proved. (The
surrounding hunt program that commissioned the package remains open
and lives on the doors; a reader of the older record could mistake
the program's standing for the claim's.) One recorded correction is
carried, not silently: Prop W'(iii) was originally stated with a
uniqueness flavor ("the one window transform"); the corrected and
generalized form -- EVERY nonzero window transform is a faithful
rationality proxy -- is what is stated and proved here, and it is
what sharpens the door-(d) crossing shape.

**How to verify.** [_proof.md](_proof.md) proves all four theorems
self-containedly (Sub-lemma P, the word-to-orbit periodicity step,
is restated with its short proof; it coincides with
[[g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172]]'s onset
corollary). The attack surface: Lemma R's unit-step arithmetic at
odd p, Prop W's F_2-linear-recurrence determinism, Prop W''s gap
law (the mod p^s reduction and the lifting-the-exponent bound), and
family C's irrationality leg. `evidence/main.py` machine-checks
every load-bearing mechanism in exact arithmetic on all six covered
systems: unit recurrence per prime, the canonical stream's exact
support and oddness, the special-prime rows, the gap law on every
consecutive odd pair (including the T-norm g = 1 bins), the Prop-W
lock/recur dichotomy on periodic versus aperiodic-looking streams,
the faithfulness algebra as truncated formal identities, the family
C construction, and mutation controls.

**Area frame.** [[g2_divergence/_index|The g2_divergence chapter frames
L180 as the wall package of its generating-function lane: four proven
locks on the analytic route, fencing the one named theorem target the
lane still points at]].

**Standing.** Proved by the self-contained arguments in
[_proof.md](_proof.md). The proofs were
re-derived fresh for this page and are elementary throughout:
halving descent and unit-step arithmetic (Lemma R), finite-state
determinism plus the 2-adic affine escape (Sub-lemma P, Prop W),
lifting-the-exponent order growth (Prop W'), and explicit
construction (family C). The adelic/radius language is a
reformulation frame, removable from every proof -- that is the
package's point: the analytic route's doors are proven locked, not
merely unopened.

The claim holds at tier 1: an independent fresh-context
refutation campaign -- all four row theorems verified present and
proved, with Lemma R's k = +-1 adelic qualifier confirmed original
to the old proof page (the registry desc was truncated; no silent
repair), the declared W'(iii) correction verified genuinely proved
in its generalized every-nonzero-window form (the window algebra
re-derived), and the RULED proved-tier-0 status deviation checked
complete on-page; every proof re-derived hostilely (Lemma R's
halving descent with the honest p | k exclusion, Prop W's
F_2-companion determinism including the L = 0 edge, Prop W'(ii)'s
full chain -- the mod-p^s elimination landing on 2^g == 1 (mod p^s)
for both normalizations, the LTE bound, and the linear gap-growth
contradiction -- and family C's irrationality leg), with Remark I's
Polya-Carlson application checked and its open dichotomy honestly
routed; both evidence modes green with armed mutation controls;
both open doors matched to the old bench records including the
5x+1 kill-test duty; and an original two-leg attack -- a gap-law
stress over 202,439 consecutive odd-step pairs across 60 systems at
every odd prime p <= 97 plus the special-prime branch, zero
violations, and a Prop-W all-windows stress (all 624 nonzero
width-<=4 windows with entries in {-2..2} on six verified-aperiodic
orbits of systems the filed evidence never touches, every window
stream recurrently returning to v_2 = nu) -- failed to refute the
claim. The campaign's dep-semantics flag is settled by ruling:
depends_on keeps [L172] as shared-content attribution -- Sub-lemma
P is L172's onset corollary restated self-contained here, so the
edge records genuine shared content, unlike the analogy-only edges
the L433 precedent drops. The campaign's harness is preserved
verbatim as
[[g2_divergence/gf/L180_pinning_package/evidence/verify/_index|verify]]
evidence.

## Roadmap

- [ ]
  [[g2_divergence/gf/L180_pinning_package/doors/mt1_below_radius_one_criterion/_index|mt1_below_radius_one_criterion]]
  -- the named theorem target the package fences, with its five proven
  constraints and two residual routes.
- [ ]
  [[g2_divergence/gf/L180_pinning_package/doors/ap_dichotomy_indicator/_index|ap_dichotomy_indicator]]
  -- the unresolved AP branch of the Remark-I dichotomy.

**Next:**

1. mt1's route (d): the odd-prime valuation-growth crossing shape
   (classical Borel-Dwork + window faithfulness + L172), with the
   5x+1 kill-test duty attached -- the p = 2 side is closed by
   L174.
2. mt1's route (e): genuine p-adic meromorphic continuation --
   poles allowed, no known mechanism; rank it below (d).
3. ap_dichotomy_indicator -- resolve the AP branch; note the card's
   own caveat that even a resolution yields no D2 leverage as
   stated.
