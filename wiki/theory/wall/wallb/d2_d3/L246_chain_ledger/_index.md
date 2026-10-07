---
name: theory/wall/wallb/d2_d3/L246_chain_ledger
desc: |
  REFUTED AS STATED — the frozen law imports tier-0 rows L301 and
  L247. L246 (the chain ledger law): horizon windows compose, so
  delta-validity telescopes along hop chains; with alpha = 0
  (forced, L301) the length-r drop is bounded by boundary 2-adic
  reads plus osc(gamma) — on both-ends == 2 mod 4 chains by
  osc(gamma) alone, beta-free. Corollary: valid candidates funnel
  n0-high orbits linearly deep into the 2-adic roots of their
  negative forms. Map: T, q = 3.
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
status: refuted
tier: 0
depends_on: [L301, L247]
created: 2026-07-24T02:35:00Z
updated: 2026-10-07T21:00:58Z
---

# theory/wall/wallb/d2_d3/L246_chain_ledger

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L246_chain_ledger/_proof|_proof]]: Proof of the chain ledger law: window composition telescopes
delta-validity along hop chains; with alpha = 0 the drop budget
is boundary reads + osc(gamma); shallow ends pin the reads and
cancel B0; the hop-funneling corollary follows by rearrangement.

[[theory/wall/wallb/d2_d3/L246_chain_ledger/evidence/_index|evidence/]]: Fresh machine leg for the chain ledger law: exact telescoping +
shallow cancellation on rebuilt hop chains across beta samples
and gamma tables, the general law bound, the corollary-(i)
ceilings, and forward cross-validation. Quick ~0.1 s (19
checks, r <= 5, 200-bit forward start); full ~1.1 s (32 checks,
r <= 16, 20011-bit forward start). Exit 0 = green.

***

**Significance.** This is the wall mechanism the growing-window door
ran into: certificate composition across windows. The growth escape
pays its climb gain only by zeroing the Archimedean atom
([[theory/wall/wallb/d2_d3/L301_horizon_non_closure/_index|L301]]),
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
kill direction that [[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]
executes, conditionally on its open chain-supply hypothesis H_Fa.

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
ledger is the mechanism that would close it, given the H_Fa chain
supply (L247). (This delineation was checked
against the L167 text by an independent adversarial verification and
found accurate — a durable citation-safety datum.)

**Scope.** q = 3 page convention, no general-q claim. The law's
arithmetic is q-independent in shape — the telescoping and the
boundary-read bound use nothing about q; only the exhibits and the
alpha = 0 forcing citation (L301) are q = 3. The corollary's
clauses that need chains of unbounded length consume the L247 chain
supply, which L247 states as its open hypothesis H_Fa. The committed
exhibits (r up to 16) are not unconditional: each prices a candidate
only when n0 is at most the minimum of its validity points (all
below 2^85), so the bound delta <= (B0 + osc(gamma))/16 holds only
for n0 <= 9673040141129092653018155
([[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|L559]]).

**Area frame.** [[theory/wall/_index|The wall chapter's brick found in a new
genre: the growth escape pays its climb gain only by zeroing the
Archimedean atom, and what is left telescopes to death under certificate
composition — the walling mechanism is composition itself, three lines
of algebra, beta-free on the shallow boundary]].

**Standing.** **REFUTED AS STATED.** The statement's law says `alpha = 0`
is forced by L301, and corollary (i)'s full-strength unbounded conclusion
consumes L247.  Both were tier 0 at verdict filing; L301 was also refuted
earlier in the same batch verification.  Rule 1 applies before the stale
rule because the dependency failure is itself an auditable substantive
proof gap.

This is a proof-standing refutation: it is not a counterexample to the
proposition.  The telescope, boundary-read inequality, and beta-free
shallow form survived as conditional/self-contained fragments.  The full
frozen row nevertheless cannot retain `proved` standing because
whole-statement fidelity includes its consequence sentences and load-bearing
imported steps.  No repaired theorem is filed under this id; the successor
row is the quantifier-honest
[[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|L559]].

Corrected 2026-10-07: the statement's corollary (i) calls the r <= 16
exhibit bound unconditional and (iii) says L247 constructs
both-ends-shallow chains at every (n0, r); the exhibits hold only for
n0 up to the thresholds L559 records, and L247 proves its kill only
conditionally on the open chain supply H_Fa. The Scope paragraph and
the L247 references in the body now say so; the statement is left as
frozen. On 2026-10-07 the same two overstatements were noted in the
proof page's corollary (i) and (iii), kept as retained text: the r = 16
exhibit bound holds only for n0 <= 9673040141129092653018155 (L559
statement, COMMITTED FINITE EXHIBITS), and (iii)'s conclusion that no
alpha = 0 candidate survives holds only if H_Fa holds (L247 statement,
SUPPLY HYPOTHESIS H_Fa). On 2026-10-07 L247 was added to `depends_on`
beside L301 as a recorded premise: corollary (i)'s unbounded chains and
(iii)'s kill direction consume its construction, which L247 supplies
only conditionally on H_Fa; the refuted status is unchanged.

**Archive reading notes.** The committed chain data is map-convention
sensitive: under the charter map C the committed chains provably fail — a
reading hazard worth carrying. A prior evidence generation emitted kill
display strings with the budget sign flipped (gamma_end - gamma_start where
the law's budget is gamma_start - gamma_end); every committed instance was
true and the claim text correct, but the display was sign-fragile — the
evidence here emits the budget in the law's orientation.

## Roadmap

- [x] Contract-complete verification outcome booked: refuted as stated at
  the frozen pin of 2026-07-26 by the grade of the second independent
  verifier's report of that date; the report itself is not retained, and
  its adopted code and the frozen subject are on
  [[theory/wall/wallb/d2_d3/L246_chain_ledger/evidence/verify/_index|evidence/verify/]].
- [x] The exact unproved load-bearing premises and consuming sites are
  recorded above; the bar was not rewritten.
- [x] No repair is carried under this immutable claim id.  A full replacement
  theorem, if established, must receive a new id and its own evidence.
