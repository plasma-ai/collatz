---
name: theory/wall/wallb/d1/L292_three_roads/_proof
desc: |
  Proof of L292: the trichotomy split by integer-order trichotomy on
  one exact compare; the clean case by rescoping DL2 to the single
  anchor (DL1's proof uses only Delta(a) itself); the dipped case by
  chaining DL3c through d > D into two exact integer refinements;
  TR-c by pigeonholing at the integer level
  D0 = floor(max(2 M0, 30 V0)) + 1.
tags: []
sources: []
created: 2026-07-24T02:10:00Z
updated: 2026-10-07T19:33:14Z
---

# theory/wall/wallb/d1/L292_three_roads/_proof

[[theory/wall/wallb/d1/L292_three_roads/_index|..]]

***

Setting as in the statement: q = 3, T-orbits, v, D3, pd, Phi, the
parity word and factor excess, K_up = 62539/39168 with the wall
39168/62539. The dip machinery — Phi_min(a) attained at a pd time
(M3 strengthened, consumed as stated from L304's terrain via L291),
Delta(a) := log2 Phi(x_a) - log2 Phi_min(a) >= 0, dip segments, and
DL0/DL1/DL2/DL2c/DL3/DL3c — is consumed from
[[theory/wall/wallb/d1/L291_dip_ledger/_index|L291]] exactly as committed
there; nothing of those proofs is re-derived here. This row's whole
content is three observations: the split is one integer compare, the
clean conclusions need only the anchor's own dip, and the dipped
refinements chain through d > D.

## Theorem TR — the pointwise trichotomy

Fix a pd anchor a >= s0 and D in Z_{>=1}.

**The split is total, exclusive, and exact.** Phi(x_a) and
2^D Phi_min(a) are positive integers, so by trichotomy of integer
order exactly one of Phi(x_a) <= 2^D Phi_min(a) (D-CLEAN, the
boundary case included) and Phi(x_a) > 2^D Phi_min(a) (D-DIPPED)
holds. Taking log2, the first is exactly Delta(a) <= D and the
second exactly Delta(a) > D. One exact integer compare decides the
case; no real-number computation of Delta(a) is ever needed.

**Case (i): D-CLEAN.** Fix S in Z_{>=0} and rational alpha below the
wall; let m_D = m_D(alpha, S) be the least integer m with
24 (1 - alpha K_up) m > D + (15 + 24 K_up) S (well-defined below the
wall), and k' the first pd time > a + m_D.

The claim is that DL2's three conclusions hold AT a with B = D, with
no hypothesis on any other anchor. Inspect where DL2's proof (L291)
uses its bounded-dip hypothesis: only in step (i), which invokes DL1
at the single anchor a and substitutes Delta(a) <= B. And DL1's
proof uses the dip at exactly one point — the settlement compare
Phi(x_{k'}) >= Phi_min(a), which bounds the realized drop d_real by
Delta(a) itself. No other anchor's dip value enters anywhere in the
chain. So with Delta(a) <= D:

- **Event.** DL1 at m = m_D gives 15 V + 24 K_up E >
  24 (1 - alpha K_up) m_D - Delta(a) >= 24 (1 - alpha K_up) m_D - D
  > (15 + 24 K_up) S, hence max(V, E) > S (V >= 0 and E is
  realized): the window (a, k'] contains a pd time of depth > S or
  the word on [a, k') has a factor of excess > S.
- **Lag.** MF1 is anchor-agnostic: k' - (a + m_D) <=
  (3/2) v(x_{k'}) + 1, verbatim as at DL2(ii).
- **Disjunction.** Arithmetic from the two exactly as at DL2(iii):
  with G_D := m_D + floor(3S/2) + 1, either an event of size > S
  lies within G_D steps of a, or the lag forces v(x_{k'}) > S — the
  settlement point is itself the deep event, its distance priced by
  its own depth.

This per-anchor rescoping is the row's one new proof step. It does
NOT extend to DL2c: the re-anchoring chain applies the event step at
every chain anchor a_i, so it needs the dip bound at every a_i — the
profile hypothesis, not one anchor's cleanliness. TR(i) is exactly
as strong as one anchor's dip allows, no stronger.

**Case (ii): D-DIPPED.** Delta(a) > D >= 1 > 0 forces
Phi_min(a) < Phi(x_a). The forward minimum is attained at a pd time
b* (M3 strengthened, consumed as stated), and b* > a since
Phi(x_{b*}) = Phi_min(a) < Phi(x_a). So (a, b*) is a dip segment
with d := Delta(a) > D, and DL3c (L291) applies verbatim: with
n := b* - a, O the odd steps on [a, b*), Delta_v := v(x_{b*}) -
v(x_a), either 15 Delta_v >= -d/2 and the segment carries
sub-critical mass 24 n - 24 O L3 >= d/2, or v(x_a) > d/30.

The D-refinements chain through d > D in exact integers:

- **Mass horn.** DL3c's integer form is 3^{48O} Phi(x_a) <=
  2^{48n} Phi(x_{b*}); the case hypothesis in integer form is
  Phi(x_a) > 2^D Phi(x_{b*}). Composing: 2^{48n} Phi(x_{b*}) >=
  3^{48O} Phi(x_a) > 3^{48O} 2^D Phi(x_{b*}), and canceling the
  positive integer Phi(x_{b*}) gives 2^{48n} > 3^{48O} 2^D — the
  mass exceeds D/2 as an exact power comparison.
- **Depth horn.** DL3c's integer form is
  Phi(x_{b*}) 2^{30 v(x_a)} > Phi(x_a); composing with
  Phi(x_a) > 2^D Phi(x_{b*}) and canceling Phi(x_{b*}) gives
  2^{30 v(x_a)} > 2^D, i.e. 30 v(x_a) > D.

Both horns land strictly above the D-thresholds because d > D
strictly. QED (assembly of DL1/DL2/DL3c + attainment; the new
content is the per-anchor rescoping, the D-refinements, and the
exactness of the split). □

## Corollary TR-c — the three roads

Let B* := sup {Delta(a) : a pd time >= s0} in [0, +infinity].

**If B* < infinity:** any rational B >= B* bounds every dip, and
DL2/DL2c (L291) hold verbatim at B — road R1, with the explicit
constants m_B, G = m_B + floor(3S/2) + 1, and the P_C partition
floor on depth-capped stretches.

**If B* = infinity:** suppose roads R2 and R3 both fail — the
sub-critical masses of dip segments are bounded by some M0 and the
pd-anchor depths are bounded by some V0 (both finite, without loss
rational). Set D0 := floor(max(2 M0, 30 V0)) + 1. This is the step
where integrality matters: TR quantifies D over Z_{>=1}, and the raw
level max(2 M0, 30 V0) need not be an integer — at M0 = 1/3,
V0 = 1/45 it equals 2/3, where TR does not apply at all. D0 is an
integer, D0 >= 1, and D0 > max(2 M0, 30 V0) strictly. Since
B* = infinity, some pd anchor a >= s0 has Delta(a) > D0. Apply
TR(ii) at D = D0: the dip at a carries mass > D0/2 > M0
(contradicting the mass bound) or launches from depth
v(x_a) > D0/30 > V0 (contradicting the depth bound). Both strict,
both impossible: R2 or R3 holds. QED. □

**The constant system.** The TR triple (1, 1/2, 1/30) in log2-Phi
units ties the three roads through the single level parameter D: a
dip of size D forces mass > D/2 or launch depth > D/30 (the dipped
face), and a dip profile bounded by D yields R1's constants at
B = D — m_D, G_D, P_C (the clean face). The corollary is nothing but
this triple pigeonholed at one integer level.

## The manufacture reading (interpretive, fenced)

All three roads manufacture germ(-1) structure; they differ in WHERE
it sits, never in whether. R1 manufactures recurring deep-or-excess
events at every size with explicit gaps. R2's sub-critical mass is
manufactured depth-in-waiting: inside pd-free deferral the exchange
is exactly 3 dep = 2 g + carried-D3-head (L305's identity; RL-defer
prices the floor dep >= (2/3) g), so unbounded mass is unbounded
manufacture pressure in the cascade-or-descend terrain. R3
manufactures deep anchors directly. SCOPE FENCE: this deferral
reading describes ONE mechanism of the mass road — sub-critical mass
also accrues on zero-deferral coast zones where the currency is the
second 2-adic tower (the coast horn, L293); the reading here is not
an exhaustive account of R2.

**The R2 mechanism in pure form (G4 witness).** With
x_0 = 2^100 (3 2^300 - 1): the first 100 steps are even (the 2^100
cofactor halves away), pd-free, and the settlement at k = 100 pays
depth exactly 300 (v(3 2^300 - 1) = 300, a pd point). RL-defer's
floor reads 3*300 >= 2*100 with slack, and the slack is the
engineered prepayment: the deferral-ledger identity is EXACT in
vivo, 3*300 = 2*100 + 700 with D3(x_0) = 700 the carried head. The
interior Phi drop is exactly 2^1400 — Phi(x_0) =
x_0^24 2^{5*700} and Phi(x_100) = x_100^24 2^{5*900} with
x_0 = 2^100 x_100, so the ratio is 2^{2400 + 3500 - 4500} = 2^{1400}
— the deferral dips Phi transiently, and DL1c prices the dip as a
delay.

**The R3 mechanism (deep-launch family).** eng(t, 1) = 3 2^t - 1 is
pd at index 0 with v = t exactly (v(3 2^t) = t and the climb
realizes D3 = 3t at index 0), so launch depths are unbounded along
the family; the full-climb dip segment fires the depth horn at every
member in exact integers. The family calibrates the horn logic —
finite engineered members, never divergence evidence.

## The confrontation

The construction-side deep-schedule tower (word 1^j 0^3, j = 4, 8,
12, ..., blocks appended while the length is below 240, 250 letters
in all; its nine funded hops among 108 replayed
column-for-column by this cluster's own stack at L291) reads the
same three roads from the construction side, one quantitative check
per clause:

- **Alternation <-> R1.** The nine funded hops (the pd cashes) are
  pairwise non-adjacent among the 108, and the paying-hop counts
  between consecutive cashes GROW: 2, 3, 5, 6, 8, 10, 11, 13 — the
  construction pays ever more between events, exactly the cadence
  TR(i) prices from every clean anchor.
- **Deferral ledger <-> R2.** Every funded hop carries exactly one
  0^3 separator (O = N - 3 on all nine rows) and satisfies OL1
  (3 Delta_v <= 2 N): funded depth is bought by deferral at the 2/3
  exchange — the mass road's mechanism at micro scale, the G4
  witness being the same mechanism at macro scale with the ledger
  identity exact.
- **Block-transition funding <-> R3.** The funded-hop settlement
  depths strictly increase along the stretch (v = 8, 12, ..., 40 =
  block depth + 4): the construction manufactures ever-deeper
  anchors at its transitions — the depth road in vivo.

What the confrontation buys (no new claim): the engineered tower
realizes ALL THREE roads simultaneously at finite scale, while TR-c
says a genuine divergent tail must carry at least one at unbounded
scale. Its funded gaps (9..37) sit an order of magnitude inside
DL2c's coarse floor (P_C = 93 at C = 40, alpha = 53/100, S = 1,
B = 63 the stretch's realized dip bound) —
the escalating schedule out-performs the worst-case floor, so the
floor's coarseness is a price of universality, not an error term.
The realizability question sharpened by TR — which road can an
integral orbit sustain at unbounded scale — is the door, untouched:
R1 forces event recurrence at every size with explicit gaps, R2
forces unbounded sub-critical mass in the cascade-or-descend
terrain, R3 forces deep arrivals directly; every road ends in
manufacture, and no claim is filed that any of the three demands is
realizable by a positive-integer orbit.

## What the machine checks

The evidence for this claim verifies, in exact arithmetic: the m_D
constant grid with the committed headline pins and the DL1c delay
bracket; the trichotomy sweep at all 4,228 (anchor, D) cells of the
battery plus the deep-schedule window, D in {1, 4, 16, 64} — split
total and exclusive at every cell, all 910 settled clean
(anchor, D, alpha, S) checks (2,126 unsettled cells fenced), and
both D-refinements exact at all 3,722 dipped cells (mass horn 3,047
/ depth horn 675 — the split is data, the disjunction is the lemma);
the integer-D0 pigeonhole arithmetic including the gap witness
(M0, V0) = (1/3, 1/45) where the raw level 2/3 is not an admissible
TR level; the G4 witness with the exact in-vivo ledger identity and
the exact 2^1400 interior drop; the deep-launch family with the
pinned-selector d-floor list; and all three confrontation columns on
the deep-schedule stretch.
