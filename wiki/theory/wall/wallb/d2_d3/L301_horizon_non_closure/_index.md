---
name: theory/wall/wallb/d2_d3/L301_horizon_non_closure
desc: |
  REFUTED AS STATED — the frozen part-(iii) proof and consequence
  consume rows L199, L198, and L247, all tier 0 at verdict
  filing. L301 (the horizon
  non-closure): at the horizon schedule k(x) = floor(log2 x) the
  four class-realizable recession families force alpha = 0, and
  the necessary-conditions cone is NONEMPTY — the fixed-template
  kill's LP closure cannot be reproduced through class families at
  c = 1. Not a validity statement: the class is conditionally
  dead on H_Fa (L247). Map: T, q = 3.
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
status: refuted
tier: 0
depends_on: []
created: 2026-07-24T02:30:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/wall/wallb/d2_d3/L301_horizon_non_closure

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L301_horizon_non_closure/_proof|_proof]]: Proof of L301: (i) the four family orbits computed in closed
form at the horizon window (anchor endpoint at depth exactly 1
reading LTE data; both jumps absorbed; descent via the
compound family), (ii) slope rows force alpha = 0 and the
conditional cone, nonempty by an exhibited point, (iii)
non-closure via the depth-budget law: no class-realizable
ray carries the deep jump reads at c = 1.

[[theory/wall/wallb/d2_d3/L301_horizon_non_closure/evidence/_index|evidence/]]: Machine evidence for L301: the L3 enclosure, LTE closed forms,
the four family grids at the horizon (members beyond 2^190 in
full mode), the LTE ladder reads, the conditional cone with an
exhibited point and the B1-domination demonstration, the
depth-budget bijection instances, and the exhaustive
deep-ender censuses at bitlen 16/18/20. Quick ~0.2 s, full
~1 s, exact integer arithmetic only.

***

**Significance.** The root of the door-2 closure stratum. Door 2 of the
wall program registered certificates whose window length GROWS with the
start (escape coordinate: fixed K, against the fixed-template kill
L167), and the horizon schedule k(x) = floor(log2 x) is the door's only
bar-passing shape: the shorter rational rates c < 1 die by a four-family
Farkas argument (L196) and c > 1 is beyond every start's pinnable bit
budget (L200, which parks c > 1 and claims no kill there). This claim
is what "passing the bar" at the horizon consists of, and it is
double-edged. On one edge, the kill does not
transport under the escape: alpha = 0 is forced and the remaining cone
is nonempty (parts (i)-(ii), which survived as fragments), while the
non-closure through class-realizable families, part (iii), is refuted
as stated here and is carried by the successor
[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558]],
whose part (iii) consumes L198 and L199, both tier 0. On the
other edge, the price of the escape is the whole Archimedean atom: growth
pays the +k(L3 - 1) climb gain only by zeroing alpha, which leaves a
pure 2-adic/congruence functional — and that surviving class is
precisely what the chain ledger
([[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|L559]], successor of
the refuted [[theory/wall/wallb/d2_d3/L246_chain_ledger/_index|L246]])
telescopes against, conditionally on the H_Fa chain supply
([[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]). The
escape from the old kill and the exposure to the new one are the same
event. This row records the first half, the non-closure statement about
L167's cone, which does not depend on the validity half's conditional
resolution (L247); as filed here it is refuted as stated, and L558 is
its successor.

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
certificate — the validity half resolved conditionally negative on H_Fa
([[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]; the committed
r <= 16 exhibits unconditional only for n0 at most the minimum of each
exhibit's validity points, all below 2^85, per L559), by a NEW mechanism
(the chain ledger,
[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|L559]]), not by
L167's.

**Area frame.** [[theory/wall/_index|The wall chapter's double-edged grading:
the escape from the fixed-template kill — alpha = 0 forced, the
remaining cone nonempty, the class-family non-closure carried by the
successor L558 — costs the whole Archimedean atom, and the class is
conditionally dead, on H_Fa, by a different wall]].

**Standing.** **REFUTED AS STATED.** The frozen part-(iii) consuming
passage imports L199's depth-budget law and L198's coupled per-K survival,
and its consequence sentence imports L247's no-valid-member kill.
All three stood at tier 0 at verdict filing, so they are unproved
load-bearing premises under the pre-committed grading instrument; on the
live ledger L199, L198 and L247 all stand at tier 0.

This is a proof-standing refutation: it is not a counterexample to
the proposition.  Parts (i) and (ii)—the exact family responses,
slope forcing `alpha = 0`, and nonempty conditional cone—survived
the independent attacks as proper fragments.  The full frozen row
nevertheless cannot retain `proved` standing because whole-statement
fidelity includes its consequence sentences and load-bearing imported
steps.  No repaired theorem is filed under this id; the successor
row, minted as its own claim, is
[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558]].
On 2026-10-07 two defects of the retained statement were noted and the
text kept: part (ii)'s "JUMP_X1 — a pure alpha row: every read constant"
holds only on one fixed constancy class such as t == 3 mod 4, since along
the whole family D_{x-1}, D_{x+3} and D_{3x+1} vary with t (L558 part (i);
this row's own proof extracts the row on t == 3 mod 4); and part (iii)'s
"The s1 c = 1 class itself has NO valid member" holds only if the open
supply hypothesis H_Fa holds (L247 statement, CONDITIONAL CONSEQUENCE).
On 2026-10-07 the proof's closing paragraph was corrected to the same
conditional reading and to cite L559 for the chain ledger in place of the
refuted L246. On 2026-10-07 a third defect was noted and the text kept:
part (ii)'s "(interior point exhibited)" holds only as "(a point
exhibited)", since the point (0, 1, 0, -1, -1) of this row's proof,
part (ii), has B1 = 0 and lies on the cone's face B1 = 0 (L558 part (ii)
exhibits a relative-interior point, with B1 = 1). On 2026-10-07 the
proof's part (iii) was corrected to define the jump-family members
"with w >= 1" as x_0 = 2(2^t(2w + 1) - 1), the parameter of L196's
family constructors, of which the JUMP_X1 family is w = 0. On 2026-10-07
the Scope paragraph's "committed r <= 16 exhibits unconditional" was limited
to n0 at most each exhibit's validity-point minimum (L559 statement,
COMMITTED FINITE EXHIBITS), and the evidence page's "interior point" was
corrected to an exhibited point on the face B1 = 0.

**Archive reading notes.** An earlier record of this claim listed its
dependencies forward, at the chain rows L246-L248 that CONSUME it — an
inverted orientation not reproduced here. The prior verification history's
second confirmation was recorded as an attestation only, with no separate
artifact filed, so it carries no verification warrant.

## Roadmap

- [x] Contract-complete verification outcome booked: refuted as stated at
  the frozen pin of 2026-07-26 by the grade of the second independent
  verifier's report, recorded on
  [[theory/wall/wallb/d2_d3/L301_horizon_non_closure/evidence/verify/_index|evidence/verify/]].
- [x] The exact unproved load-bearing premises and consuming sites are
  recorded above; the bar was not rewritten.
- [x] No repair is carried under this immutable claim id.  The replacement
  theorem carries its own id and evidence:
  [[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558]].
- [ ] Successor-repair groundwork — the exact JUMP_X1 read-vector closed
  form, its maximal constancy classes (the grid class t == 3 (mod 4) is
  C(1, 1)), and two latent scope defects in this claim's evidence gate:
  [[research/wall/wallb/d2_d3/horizon_non_closure_l301/leads/jumpx1_read_vector_classes/_index|jumpx1_read_vector_classes]]
  (probe green; the successor states the qualifier or the full partition).

## Research

Approaches and exploratory work concerning L301 are collected in
[[research/wall/wallb/d2_d3/horizon_non_closure_l301/_index|its research collection]].
