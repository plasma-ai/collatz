---
name: wall/wallb/d2_d3/L301_horizon_non_closure
desc: |
  L301 (the horizon non-closure): at the horizon schedule
  k(x) = floor(log2 x) the four class-realizable recession
  families force alpha = 0 (the growth pays the climb gain by
  zeroing the Archimedean atom), and the resulting
  necessary-conditions cone is NONEMPTY — the fixed-template
  kill's LP closure cannot be reproduced through class families
  at c = 1. A non-closure statement about the kill's cone, not a
  validity statement; the class itself is dead by the chain
  ledger (L247). Map: T, q = 3.
tags: []
sources: []
id: L301
statement: |
  q = 3 throughout; T is the 2-branch map T(x) = (3x+1)/2 for odd
  x, x/2 for even x (the shared tools package fixes the map
  definitions); L3 = log2 3, carried symbolically, with
  84/53 < L3 < 485/306 certified by the integer power comparisons
  2^84 < 3^53 and 3^306 < 2^485. MARF potential over template
  (m, U): R(x) = alpha log2 x + sum_{u in U} beta_u nu2(u(x)) +
  gamma_{x mod 2^m}, U = U_PRIMARY = {x, x+1, x-1, x+3, 3x+1},
  m in {0, 2, 4}; write B1 = beta_{x+1}, B0 = beta_x. The HORIZON
  schedule is s1 at c = 1: k(x) = floor(log2 x) = bitlen(x) - 1.
  A growing-window certificate for k(.) is (R, delta > 0, n0)
  with R(T^{k(x)}(x)) - R(x) <= -delta for EVERY x >= n0.
  CLAIM, three parts.
  (i) FAMILY RESPONSES AT THE HORIZON, exact closed forms:
  ANCHOR x_0 = 2^t - 1: window k0 = t - 1, parity word 1^(t-1),
  endpoint 2*3^(t-1) - 1 at climb depth exactly 1,
  D_{x+1} = 1 - t; the depth-1 endpoint reads 2-adic order data —
  D_{x-1} = nu2(3^(t-1) - 1), D_{x+3} = nu2(3^(t-1) + 1),
  D_{3x+1} = nu2(3^t - 1), matching the closed forms
  nu2(3^j - 1) = 1 (j odd) / 2 + nu2(j) (j even) and
  nu2(3^j + 1) = 2 (j odd) / 1 (j even); along the ladders
  t = 1 + 2^s resp. t = 2^s the reads D_{x-1} resp. D_{3x+1}
  equal 2 + s, so the anchor response is NON-AFFINE in t.
  JUMP_X1 x_0 = 2(2^t - 1): k0 = t, word 0 1^(t-1), the SAME
  endpoint, D_{x+1} = +1 CONSTANT — the window rides through the
  entire climb and the jump direction is absorbed (the
  fixed-template kill had D_{x+1} = t - const on this family).
  JUMP_X x_0 = 2z, z = (2^(t+1) - 1)/3 (t odd): k0 = t, the
  window rides to the literal endpoint 4, D_x = +1 CONSTANT, all
  other reads 0 — absorbed. DESC x_0 = 2^t: k0 = t rides exactly
  to 1, where u = x - 1 reads nu2(0), outside the MARF read
  domain; the descent role at c = 1 is carried by the compound
  DESC_CLIMB x_0 = 2^t(2^(g+1) - 1), word 0^t 1^g, endpoint
  2*3^g - 1, D_x = -t, slope row -(alpha + B0) <= 0.
  (ii) FORCED CONE, conditional form: the slope rows force
  alpha(L3 - 1) <= 0 (JUMP_X1 — a pure alpha row: every read
  constant) and -alpha <= 0 (JUMP_X), hence alpha = 0 since
  L3 > 1; then B1 >= 0 (anchor slope) and B0 >= 0 (DESC_CLIMB
  slope); and GIVEN B1 = 0, the LTE ladders force
  beta_{x-1} <= 0 and beta_{3x+1} <= 0 (their responses are
  beta_{x-1}(2+s) + O(1) resp. beta_{3x+1}(2+s) + O(1); with
  B1 > 0 the -B1 t = -B1(1 + 2^s) term dominates the
  logarithmic-in-t ladder reads, so the two beta bounds are
  necessary only conditionally). This necessary-conditions cone
  is NONEMPTY (interior point exhibited).
  (iii) NON-CLOSURE VERDICT, scope clause normative: the
  fixed-template kill's committed LP closure (L167) CANNOT be
  reproduced through class-realizable recession families at
  c = 1 — the jump rows that closed the fixed-K cone are
  class-unrealizable at the horizon (depth-budget law, L199: a
  residue class pinning a length-k word and an endpoint class
  mod 2^d needs modulus 2^b with b >= k + d, and the horizon
  window k0 = n - 1 exhausts every start's pinnable bit budget),
  the coupled per-K sweep survives at every traversed K (L198),
  and the +k(L3 - 1) climb gain is paid by ZEROING the
  Archimedean atom. SCOPE: this is a feasibility statement about
  the KILL's cone (it cannot close through class families at
  c = 1), NOT a validity statement for any concrete certificate
  over all x >= n0. The s1 c = 1 class itself has NO valid
  member: every alpha = 0 candidate dies against
  both-ends-shallow hop chains (the chain-ledger kill, L247).
  Both facts hold in sequence — this claim records the
  non-closure statement, not a live family.
status: proved
tier: 0
depends_on: []
created: 2026-07-24T02:30:00Z
updated: 2026-07-24T02:21:04Z
---

# wall/wallb/d2_d3/L301_horizon_non_closure

[[wall/wallb/d2_d3/_index|..]]

[[wall/wallb/d2_d3/L301_horizon_non_closure/_proof|_proof]]: Proof of L301: (i)
the four family orbits computed in closed form at the horizon window (anchor
endpoint at depth exactly 1 reading LTE data; both jumps absorbed; descent via
the compound family), (ii) slope rows force alpha = 0 and the conditional cone,
nonempty by interior point, (iii) non-closure via the depth-budget law: no
class-realizable ray carries the deep jump reads at c = 1.

[[wall/wallb/d2_d3/L301_horizon_non_closure/doors/_index|doors/]]: Doors of
L301: the open sporadic-deep-ender front — the one genuine existence question
the horizon non-closure leaves standing (deep-ending horizon windows at
unbounded scale; class-guaranteed realization is walled by the depth-budget
law).

[[wall/wallb/d2_d3/L301_horizon_non_closure/evidence/_index|evidence/]]: Machine
evidence for L301: the L3 enclosure, LTE closed forms, the four family grids at
the horizon (members beyond 2^190 in full mode), the LTE ladder reads, the
conditional cone with interior point and the B1-domination demonstration, the
depth-budget bijection instances, and the exhaustive deep-ender censuses at
bitlen 16/18/20. Quick ~0.2 s, full ~1 s, exact integer arithmetic only.

***

**Significance.** The root of the door-2 closure stratum. Door 2 of the
wall program registered certificates whose window length GROWS with the
start (escape coordinate: fixed K, against the fixed-template kill
L167), and the horizon schedule k(x) = floor(log2 x) is the door's only
bar-passing shape: the shorter rates c < 1 die by a four-family Farkas
argument (L196) and c > 1 is beyond every start's pinnable bit budget
(L200). This claim is what "passing the bar" at the horizon actually
consists of, and it is deliberately double-edged. On one edge, the kill
under escape genuinely does not extend: alpha = 0 is forced, the
remaining cone is nonempty, and no class-realizable family closes it —
the fixed-K escape succeeds exactly as the door demanded. On the other
edge, the price of the escape is the whole Archimedean atom: growth
pays the +k(L3 - 1) climb gain only by zeroing alpha, which leaves a
pure 2-adic/congruence functional — and that surviving class is
precisely what the chain ledger
([[wall/wallb/d2_d3/L246_chain_ledger/_index|L246]]) telescopes to death
([[wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]). The
escape from the old kill and the exposure to the new one are the same
event; this row records the first half timelessly, as the non-closure
statement about L167's cone that remains true after the class died.

**Conventions.** Map T (shortcut convention), q = 3 with no general-q
claim on this page. All committed sign decisions are integer power
comparisons; L3 is carried symbolically with the enclosure
84/53 < L3 < 485/306 re-proved at every evidence run. D_u denotes the
window increment nu2(u(x_end)) - nu2(u(x_0)) for u in U_PRIMARY; "climb
depth" of an odd endpoint e is nu2(e + 1). A slope row is the
coefficient of the unbounded parameter direction in a family's exact
window response: delta-validity bounds the response above by -delta at
every member, so every slope must be <= 0. Family grids in the evidence
run to members near or beyond 2^190; every displayed closed form is
machine-asserted per member.

**The conditional cone, and why the wording matters.** An earlier
record of part (ii) listed beta_{x-1} <= 0 and beta_{3x+1} <= 0
unconditionally. They are necessary only given B1 = 0: the ladder
members carry D_{x+1} = 1 - t = -2^s alongside the logarithmic read
2 + s, so for B1 > 0 the -B1 t term dominates and the ladder response
recedes to -infinity regardless of the beta signs — no forcing occurs.
The conditional form stated here is the one the machine evidence
records (an adversarial verification note); the correction
only SHRINKS the exhibited cone, so nonemptiness — the only fact part
(iii) consumes — holds a fortiori under either wording.

**Scope.** Part (iii) speaks about class-realizable recession families:
affine families whose full increment profiles (word, D_u reads, gamma
classes) are aligned across scales, the only objects the fixed-template
kill's LP consumes. Sporadic deep-ending horizon windows EXIST (the
evidence carries exhaustive small-scale censuses, consistent with a
2^(n-1-d) depth heuristic); their existence at unbounded scale is open
and is fenced as this claim's door. Nothing here re-arms the
fixed-template kill at c = 1, and nothing here validates any concrete
certificate — the validity half resolved negative
([[wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]), by a NEW
mechanism (the chain ledger), not by L167's.

**Area frame.** [[wall/_index|The wall chapter's double-edged grading
recorded timelessly: the escape from the fixed-template kill genuinely
succeeds — alpha = 0 forced, the remaining cone nonempty, no class
family closes it — at the price of the whole Archimedean atom, and the
non-closure half stays true about the kill's cone even after the class
died by a different wall]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)); the
evidence re-derives every family fact, ladder read, cone constraint,
depth-budget bijection instance, and census count in exact integer
arithmetic, green in quick and full modes. Dependencies are recorded
from actual consumption: the exact-evaluator cross-check discharging
the mechanical gate is L195's, the depth-budget law in part (iii) is
L199's, the coupled per-K sweep survival is L198's, and the kill under
escape is L167 — all cited in prose since those rows live outside this
lane's rebuilt tree or in sibling clusters; an earlier record of this
claim listed its dependencies forward, at the chain rows L246-L248
that CONSUME it, an inverted orientation not reproduced here. There is
no circularity in the consumption chain: this row is family
arithmetic, the chain ledger
([[wall/wallb/d2_d3/L246_chain_ledger/_index|L246]]) is telescoping
algebra that takes
part (ii)'s alpha = 0 forcing as a hypothesis, and the shallow-chain
kill ([[wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]) adds an
independent backward construction. Verification
history carried as provenance (tiers do not transfer; this filing is
the author's): the claim survived an independent fresh-context
adversarial verification charged to refute it, dual-confirmed —
the first verifier re-derived every family fact fresh for
t in {4..13, 17, 33, 65}, re-proved the LTE closed forms, re-derived
the alpha = 0 forcing under a fresh L3 enclosure, and verified cone
nonemptiness by interior point; the second confirmation was recorded
as an attestation only, with no separate artifact filed — demandable,
and priced accordingly. A provenance note: the claim's original ledger
row was minted only by a later accounting audit, well after its
content had stabilized — the content itself stood unchanged throughout
and the late mint has no bearing on it.

## Roadmap

- [x] Proved: exact family responses at the horizon, alpha = 0
  forced by pure slope rows, and the conditional
  necessary-conditions cone nonempty by interior point.
- [x] Non-closure verdict delivered: the fixed-template LP closure
  cannot be reproduced through class-realizable families at c = 1
  (depth-budget law); scope clause normative — a feasibility
  statement about the kill's cone, not a validity statement.
- [x] Evidence leg green: family grids past 2^190, LTE ladder reads,
  the interior point and B1-domination, depth-budget bijection
  instances, exhaustive deep-ender censuses at bitlen 16/18/20.
- [x] The conditional-cone wording repaired (the two beta bounds are
  necessary only given B1 = 0); nonemptiness holds a fortiori under
  either wording.
- [ ]
  [[wall/wallb/d2_d3/L301_horizon_non_closure/doors/sporadic_deep_enders/_index|sporadic_deep_enders]]
  — do deep-ending horizon windows exist at unbounded scale? The one genuine
  existence question the claim leaves standing.
- [ ] Tier re-grade: filed tier 0; the alpha = 0 forcing is a
  hypothesis import for L246, L247, and L248. Prior scrutiny is
  hardening only — its second confirmation was attestation-only —
  so the re-grade prices a full fresh pass.

**Next:**

1. Area verification ceremony for the chain cluster, this row first
   — everything downstream imports part (ii)'s forcing; demand the
   missing second-confirmation artifact as part of the pass.
2. Push the sporadic-deep-ender front on its constructive terms
   (e.g. backward-tree counting in the Krasikov-Lagarias style for
   unbounded-scale existence); its shallow twin is the chain family
   that would close L248's correction corridor.
