---
name: wall/wallb/d2_d3/L246_chain_ledger
desc: |
  L246 (the chain ledger law): horizon windows compose, so
  delta-validity telescopes along hop chains; with alpha = 0
  (forced at the horizon, L301) the drop over any length-r chain
  is bounded by boundary 2-adic reads plus osc(gamma) — and on
  chains with both ends == 2 mod 4 by osc(gamma) alone, beta-free.
  Corollary: every valid candidate funnels n0-high orbits linearly
  deep into the 2-adic roots of its negative forms. The door's new
  wall mechanism. Map: T, q = 3.
tags: []
sources: []
id: L246
statement: |
  q = 3 throughout; T is the 2-branch map T(x) = (3x+1)/2 for odd
  x, x/2 for even x (the shared tools package fixes the map
  definitions). MARF potential over template (m, U): R(x) =
  alpha log2 x + sum_{u in U} beta_u nu2(u(x)) + gamma_{x mod 2^m},
  U = U_PRIMARY = {x, x+1, x-1, x+3, 3x+1}, m in {0, 2, 4};
  B1 = beta_{x+1}, B0 = beta_x. HORIZON schedule: k(x) =
  floor(log2 x) = bitlen(x) - 1; hop(x) = T^{k(x)}(x); a
  growing-window certificate is (R, delta > 0, n0) with
  R(hop(x)) - R(x) <= -delta for every x >= n0.
  COMPOSITION: the horizon window from x ends exactly where the
  next window starts, so validity telescopes along any hop chain
  x_1, x_2 = hop(x_1), ..., x_{r+1} = hop(x_r) with every
  x_i >= n0: r*delta <= R(x_1) - R(x_{r+1}).
  LAW (chain ledger). For every delta-valid horizon certificate
  with alpha = 0 (alpha = 0 is FORCED for the horizon class: the
  L301 slope rows kill both signs) and every hop chain of length
  r above n0: r*delta <= sum_u [beta_u]+ nu2(u(x_1)) +
  sum_u [-beta_u]+ nu2(u(x_{r+1})) + osc(gamma), where
  [y]+ = max(y, 0) and osc(gamma) = max gamma - min gamma (finite:
  gamma is a table on Z/2^m).
  SHALLOW-BOUNDARY FORM. On x == 2 mod 4 the U_PRIMARY reads are
  pinned exactly at (1, 0, 0, 0, 0), so R(x) = B0 + gamma_{x mod
  2^m} there; a chain with BOTH ends == 2 mod 4 gives the
  beta-free r*delta <= gamma_{x_1 mod 2^m} - gamma_{x_{r+1} mod
  2^m} <= osc(gamma) (the B0's cancel; no sign hypothesis on any
  beta).
  HOP-FUNNELING COROLLARY. Call a T-orbit n0-high if every point
  is >= n0 (any divergent orbit has an n0-high tail for every n0;
  so does any hypothetical high cycle). If a delta-valid horizon
  certificate (R, delta, n0) exists (alpha = 0 as forced), then:
  (i) R has at least one strictly negative beta_u — else the law
  needs no end reads and any chain with a 2-mod-4 START gives
  r*delta <= B0 + osc(gamma), bounded while r grows; this needs
  chains of unbounded length (the L247 construction, whose fence
  F-a applies), and the committed exhibits alone already refute
  every delta > (B0 + osc(gamma))/16.
  (ii) every n0-high T-orbit FUNNELS at hop-sample times: along
  h_0 = x, h_{i+1} = hop(h_i), max over negatively-weighted u of
  nu2(u(h_i)) >= (i*delta - C(x)) / sum_u [-beta_u]+, with C(x) =
  sum_u [beta_u]+ nu2(u(h_0)) + osc(gamma) finite — depth in the
  2-adic neighborhoods of the roots of the negatively-weighted
  forms (x-1 -> 1, 3x+1 -> -1/3, x+3 -> -3, x -> 0, x+1 -> -1)
  grows at least LINEARLY in hop count, forever.
  (iii) contrapositive, the kill direction: ONE n0-high hop chain
  per length r (any chain, not a full orbit) with both ends
  == 2 mod 4 refutes every candidate with osc(gamma)/delta < r;
  general boundary classes work too, at the cost of the two
  boundary-read terms in the law. This is what L247 exhibits and
  constructs.
status: proved
tier: 0
depends_on: [L301]
created: 2026-07-24T02:35:00Z
updated: 2026-07-24T02:37:50Z
---

# wall/wallb/d2_d3/L246_chain_ledger

[[wall/wallb/d2_d3/_index|..]]

[[wall/wallb/d2_d3/L246_chain_ledger/_proof|_proof]]: Proof of the chain ledger
law: window composition telescopes delta-validity along hop chains; with
alpha = 0 the drop budget is boundary reads + osc(gamma); shallow ends pin the
reads and cancel B0; the hop-funneling corollary follows by rearrangement.

[[wall/wallb/d2_d3/L246_chain_ledger/evidence/_index|evidence/]]: Fresh machine
leg for the chain ledger law: exact telescoping + shallow cancellation on
rebuilt hop chains across beta samples and gamma tables, the general law bound,
the corollary-(i) ceilings, and forward cross-validation. Quick ~0.1 s (19
checks, r <= 5, 200-bit forward start); full ~1.1 s (32 checks, r <= 16,
20011-bit forward start). Exit 0 = green.

***

**Significance.** This is the wall mechanism the growing-window door
ran into: certificate composition across windows. The growth escape
pays its climb gain only by zeroing the Archimedean atom
([[wall/wallb/d2_d3/L301_horizon_non_closure/_index|L301]]),
and with alpha = 0 the potential is a pure 2-adic/congruence
functional — bounded reads plus a finite gamma table — which composed
windows telescope to death: the total drop over a length-r chain is
bounded by boundary data that does not grow with r, while validity
demands a drop of r\*delta. The law is elementary (three lines); its
content is that NO Archimedean atom survives at the horizon to pay
for the drop. The shallow-boundary form strips even the beta
hypothesis: on the residue class x == 2 mod 4 every U_PRIMARY read is
pinned, so both-ends-shallow chains bound r\*delta by osc(gamma)
alone. The corollary converts the law into the forced-consequence
statement on integral orbits — any surviving candidate must funnel
every n0-high orbit linearly deep into the 2-adic roots of its
negatively-weighted forms — and its contrapositive is exactly the
kill direction that [[wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]
executes.

**Conventions.** Map convention T (shortcut), q = 3 fixed; the shared
`tools` package fixes the map definitions. Reads are 2-adic
valuations nu2(u(x)) over U_PRIMARY; gamma is a finite table on
Z/2^m. Per-window delta-validity is the door's certificate contract:
R(hop(x)) - R(x) <= -delta for every x >= n0, one fixed delta > 0.
All evidence arithmetic is exact (integers and Fractions; no
floats); sign decisions on expressions in L3 = log2 3 are integer
power comparisons.

**Proof of the law (in brief; _proof.md gives the full argument).**
Telescoping is immediate from composition. With alpha = 0, bound
R(x_1) above by its positive-coefficient reads plus max gamma and
R(x_{r+1}) below by its negative-coefficient reads plus min gamma.
The shallow form: on x == 2 mod 4, x/2 is odd so nu2(x) = 1, and
x+1 == 3, x-1 == 1, x+3 == 1, 3x+1 == 3 (mod 4) are all odd — the
read vector is (1, 0, 0, 0, 0) exactly and R(x) = B0 + gamma_{x mod
2^m}; the B0's cancel across the two ends.

**Why the fixed-template kill never needed this and does not cover
it.** At fixed window length (or any alpha != 0 profile) the
Archimedean atom pays for chains: R(x_1) - R(x_{r+1}) picks up
alpha(log2 x_1 - log2 x_{r+1}), unboundedly positive along a
forward-shrinking chain for alpha > 0, so telescoping extracts
nothing — the four-family LP machinery of L167 was necessary there.
L167's amortization proposition covers adaptive windows with
k(x) <= K_max BOUNDED, via a sign dichotomy whose B1 > 0 case needs
the window to end INSIDE the climb at depth t - k + 1; the horizon
window rides THROUGH the entire climb (L301: the JUMP_X1 endpoint
depth is +1 constant), and its remaining cases spend the sign of
alpha, which the horizon forces to 0. Both hypotheses fail exactly
at c = 1: this claim is the missing unbounded-growth case, and the
ledger is its closing mechanism. (This delineation was checked
against the L167 text by an independent adversarial verification and
found accurate — a durable citation-safety datum.)

**Scope.** q = 3 page convention, no general-q claim. The law's
arithmetic is q-independent in shape — the telescoping and the
boundary-read bound use nothing about q; only the exhibits and the
alpha = 0 forcing citation (L301) are q = 3. The corollary's
unconditional clauses consume the L247 construction where chains of
unbounded length are needed; the committed exhibits (r up to 16)
carry the quantitative refutation delta > (B0 + osc(gamma))/16
unconditionally.

**Area frame.** [[wall/_index|The wall chapter's brick found in a new
genre: the growth escape pays its climb gain only by zeroing the
Archimedean atom, and what is left telescopes to death under certificate
composition — the walling mechanism is composition itself, three lines
of algebra, beta-free on the shallow boundary]].

**Standing.** Proved; the machine leg re-derives the hop/read core
fresh and asserts the telescoping identity and the shallow
cancellation exactly on rebuilt chains across beta samples and gamma
tables (see the evidence page). The claim survived two independent
verification passes charged to refute it: a full-contract
adversarial review whose own hop implementation forward-replayed
every committed chain (which also confirmed the map-convention
sensitivity of the data: under the charter map C the committed
chains provably fail — a reading hazard worth carrying), verifying
the X4 trick on independent seeds; and a fresh-code confirmation
pass of 301 checks that established beta-independence
with random rational betas beyond the four fixed samples. Its
unconditional corollary clauses were cleared when L301's promotion
landed the alpha = 0 forcing at verified grade. A dated defect note:
the prior evidence generation emitted kill display strings with the
budget sign flipped (gamma_end - gamma_start where the law's budget
is gamma_start - gamma_end); every committed instance happened to be
true and the claim text was always correct, but the display was
sign-fragile — the evidence here emits the budget in the law's
orientation (flagged and repaired in this rebuild). The
statement here is rebuilt from the audited page surface,
cross-checked against both verifier restatements. Mathematical
order: L301 is family arithmetic, this law is telescoping algebra —
the dependence is a hypothesis import (alpha = 0), not circular.

## Roadmap

- [x] Proved: horizon windows compose, validity telescopes, and with
  alpha = 0 (forced, L301) the length-r drop budget is boundary
  reads + osc(gamma); the both-ends-shallow form is beta-free.
- [x] Hop-funneling corollary delivered, with the kill contrapositive
  that L247 executes; the committed exhibits (r up to 16) carry the
  refutation delta > (B0 + osc(gamma))/16 unconditionally.
- [x] Evidence leg green (exact telescoping and shallow cancellation
  on rebuilt chains; forward starts to 20011 bits); the old
  sign-fragile display is repaired — the budget is emitted in the
  law's orientation.
- [x] Adversarially hardened: forward-replay and a 301-check
  fresh-code beta-independence confirmation are survived attack
  surfaces; no prior scrutiny transfers as tier.
- [ ] Tier re-grade: filed tier 0; L247's kill direction consumes the
  contrapositive.

**Next:**

1. Area verification ceremony — the ledger is the mechanism L247
   executes, so the load-bearing trigger is met; the two frozen
   reports (including the map-convention hazard: the committed
   chains provably fail under charter map C) script the attack.
2. Strengthening corollary (i) beyond the committed r <= 16 exhibits
   routes through L247's unbounded-length construction (its fence
   F-a applies) — record any such push there, not here.
