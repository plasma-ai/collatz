---
name: theory/wall/wallb/d1/L291_dip_ledger/_proof
desc: |
  Proof of L291: DL0 by attainment plus future-minimality of argmin
  anchors; DL1 by MF2's proof with the one anchor step generalized
  through the exact settlement identity; DL2 by evaluating DL1 at
  m_B with MF1 pricing the lag; DL2c by re-anchoring the chain at
  the settlement point itself; DL3 from the ledger with eta~ >= 0
  dropped, DL3c by a half-split on the depth correction.
tags: []
sources: []
created: 2026-07-24T02:00:00Z
updated: 2026-10-07T19:50:04Z
---

# theory/wall/wallb/d1/L291_dip_ledger/_proof

[[theory/wall/wallb/d1/L291_dip_ledger/_index|..]]

***

Setting as in the statement: q = 3, T-orbits, v, D3, pd, Phi, the
parity word and factor excess, K_up = 62539/39168 with the wall
39168/62539. All objects consumed from L265/L266 are used exactly as
stated there; the anchor machinery (attained D3, pd predicate,
min-Phi attainment M3, the settlement identity underlying AF(i)) is
consumed as stated from its own row (L304, cited bare). Throughout,
"the identity" is the exact per-window settlement accounting: for pd
times a < k' with n' := k' - a steps, O odd steps, and eta~ the
nonnegative pricing correction at points >= 41,

15 (v(x_{k'}) - v(x_a)) = 24 n' - 24 O L3 - 24 eta~ - d_real,

where d_real := log2 Phi(x_a) - log2 Phi(x_{k'}) is the realized
drop. This is the unfolding of the anchored inequality with the
compare term kept explicit rather than discarded — the whole row is
the observation that keeping it explicit costs exactly Delta(a).

## DL0 — free anchors are cofinal; the ladder

(a) **Attainment.** Fix a pd time a. Pd times recur (OL0), and Phi
takes positive-integer values, so {Phi(x_c) : c pd time >= a} is a
nonempty set of positive integers and has a least element:
Phi_min(a) is attained. (This is the strengthened attainment form of
M3, cited; nothing new is proved here.)

(b) **Cofinality.** Fix any index N and let a* be the earliest pd
time >= N attaining min{Phi(x_c) : c pd time >= N}. The pd times
>= a* are a subset of the pd times >= N, so the minimum over the
smaller set is at least the minimum over the larger — and Phi(x_{a*})
equals the larger minimum, hence attains the smaller one too:
Delta(a*) = 0, a* is free, and a* >= N. Free pd times are therefore
cofinal on any orbit whose odd points persist (all that was used is
pd-recurrence and positivity).

(c) **Ladder.** Let a < a' be consecutive free pd times. Freeness of
a means Phi(x_a) <= Phi(x_c) for every pd c >= a; applying this at
c = a' gives Phi(x_a) <= Phi(x_{a'}). Free values are non-decreasing.

On a divergent orbit x_k -> infinity (unbounded = divergent, L29(i)
consumed in T-orbit form), Phi(x_k) >= x_k^24 -> infinity, so the
ladder tends to infinity and every dip is transient: for each a there
is a later free anchor whose value exceeds Phi(x_a).

**Consequence (uniformization).** Inspect MF2's proof (L266): the
anchor enters at exactly one step — the settlement compare
Phi(x_{k'}) >= Phi(x_{s*}), which holds because s* is future-minimal
among pd times. No other property of s* is used. Therefore MF2 holds
verbatim with s* replaced by ANY free pd time: on a divergent tail
the every-horizon demand re-fires from a cofinal set of clean
anchors, with anchor values laddering upward. □

## DL1 — the dip-penalized demand at every pd anchor

Fix a pd anchor a >= s0 and a horizon m >= 1; let k' = k'(m) be the
first pd time > a + m (exists by pd-recurrence), n' := k' - a > m.
Start from the identity above and bound each term exactly as in
MF2's proof — the ONLY change is the compare step:

- **Compare.** By definition of Phi_min, Phi(x_{k'}) >= Phi_min(a),
  so d_real = log2 Phi(x_a) - log2 Phi(x_{k'}) <= log2 Phi(x_a) -
  log2 Phi_min(a) = Delta(a). (At a free anchor d_real <= 0 and the
  clean MF2 bound returns.)
- **Depth.** v(x_a) >= 0 and v(x_{k'}) <= V(m), since k' is a pd
  time in (a, k'].
- **Density.** The full word on [a, k') is a factor of itself, so
  O <= alpha n' + E_alpha(m).
- **Pricing.** eta~ <= O c41 at points >= 41, and L3 + c41 <= K_up
  by the N2/N3 certificates.

Chaining: 15 V(m) >= 15 v(x_{k'}) = 24 n' - 24 O L3 - 24 eta~ -
d_real + 15 v(x_a) >= 24 n' - 24 O K_up - Delta(a) >= 24 n' -
24 K_up (alpha n' + E_alpha(m)) - Delta(a), so

15 V(m) + 24 K_up E_alpha(m) >= 24 (1 - alpha K_up) n' - Delta(a)
> 24 (1 - alpha K_up) m - Delta(a),

using n' > m and 1 - alpha K_up > 0 below the wall. This is DL1;
MF2 is its Delta = 0 face. Note the penalty's normalization:
d_real is already in log2-Phi units in the identity, so Delta enters
with coefficient exactly 1 — any 24-weighted form double-counts the
drop against the same ledger.

**DL1c.** Since 15 V + 24 K_up E <= (15 + 24 K_up) max(V, E) when
V >= 0, DL1 gives max(V, E) > (24 (1 - alpha K_up) m - Delta(a)) /
(15 + 24 K_up), which is positive for every m > Delta(a) /
(24 (1 - alpha K_up)): the dip shifts the linear event-size floor
right by exactly that many horizon steps and changes nothing else —
a delay, never a cancellation. □

## DL2 — bounded-dip event recurrence, self-priced

Assume Delta(a) <= B at every pd a >= s0, and fix S in Z_{>=0},
alpha below the wall. Let m_B = m_B(alpha, S) be the least integer m
with 24 (1 - alpha K_up) m > B + (15 + 24 K_up) S (well-defined:
the left side is an unbounded increasing linear function of m).
Fix any pd anchor a >= s0 and let k' := k'(m_B).

**(i) Event.** DL1 at m = m_B with Delta(a) <= B gives
15 V + 24 K_up E > 24 (1 - alpha K_up) m_B - B > (15 + 24 K_up) S.
Since 15 V + 24 K_up E <= (15 + 24 K_up) max(V, E) at V >= 0, we get
max(V, E) > S: the window (a, k'] contains a pd time of depth > S,
or the word on [a, k') has a factor of excess > S.

**(ii) Self-priced settlement.** Apply MF1 (anchor-agnostic) at
s = a + m_B + 1: the first pd time at or after s is exactly k' (by
definition of k' there is no pd time in (a + m_B, k')), and MF1
gives 3 v(x_{k'}) >= 2 (k' - (a + m_B + 1)), i.e.
k' - (a + m_B) <= (3/2) v(x_{k'}) + 1.

**(iii) Disjunction.** Set G := m_B + floor(3S/2) + 1 and suppose no
event of size > S lies within G steps of a. The event from (i) lies
in (a, k'], so k' - a > G, hence the lag k' - (a + m_B) is at least
floor(3S/2) + 2. By (ii), v(x_{k'}) >= (2/3)(floor(3S/2) + 1); a
half-integer check at either parity of S gives v(x_{k'}) > S (for
S = 2r: (2/3)(3r + 1) > 2r; for S = 2r + 1: (2/3)(3r + 2) > 2r + 1
since v is an integer). The settlement point itself is the deep
event, and by (ii) its distance from a is priced by its own depth. □

## DL2c — the frequency floor on capped stretches

The settlement point k' is itself a pd time. Re-anchor the chain AT
it: a_0 := a, a_{i+1} := k'(a_i; m_B). The half-open windows
(a_i, a_{i+1}] partition the stretch after a, and each contains an
event of size > S by DL2(i) applied at the pd anchor a_i (the
bounded-dip hypothesis holds at every pd anchor, so every step of
the chain is licensed). On any stretch where pd depths stay <= C,
DL2(ii) at a_i gives a_{i+1} - a_i <= m_B + (3/2) v(x_{a_{i+1}}) + 1
<= m_B + floor(3C/2) + 1 =: P_C (the left side is an integer).
Hence over M steps at least floor(M / P_C) full windows close, each
carrying an event: N_{>S}(M) >= floor(M / P_C).

Re-anchoring at k' itself — rather than at the next pd time after
k' — is what makes the constant P_C correct as well as tight: a
chain through the NEXT pd time needs a second MF1 application to
cross the gap from k' to that time, whose correct certificate is
floor(3C/2) + 1 (not floor(3C/2)), giving the weaker
P = m_B + 2 floor(3C/2) + 2 once the certificate is stated
honestly. The settlement point being pd makes the extra hop — and
its error-prone gap term — vanish. The gap certificate
floor(3C/2) + 1 is realized exactly on engineered data, so no
smaller constant can serve.

**Consistency with RL3a.** L265's RL3a kills every infinite
(alpha, D)-upper-capped divergent tail word below the wall, but a
pd-depth cap gives only a run cap, not such a word cap (BL4's
(1,1,0)^R family has pd depths <= 2 at density 2/3), so whether the
capped regime (pd depths <= C forever) is finite on divergent tails
is open — an H2-type tail of L304. The unconditional content of DL2
is the disjunction (iii) — events recur cofinally, and every long gap is
closed by a settlement point whose depth prices the gap.

**The honest contrapositive.** If the dip profile is bounded — ANY
finite B works at every pd anchor of the tail — then the explicit
recurrence holds at every (S, alpha) with the B-explicit constants.
Contrapositively: on any divergent tail, either that recurrence
holds, or dips of arbitrary mass occur. Both sides remain open as
properties of actual orbits; B is a hypothesis parameter. □

## DL3 — dip-density; DL3c — mass or depth

Let a < b be pd times with d := log2(Phi(x_a)/Phi(x_b)) > 0,
n := b - a, O odd steps, Delta_v := v(x_b) - v(x_a). The identity at
(a, b) reads 15 Delta_v = 24 n - 24 O L3 - 24 eta~ - d. Dropping
eta~ >= 0:

24 O L3 <= 24 n - d - 15 Delta_v.

Its exact integer form: substituting Phi = x^24 2^{15 v} into
Phi(x_b) 2^d <= ... — more directly, the per-step ledger telescoped
over [a, b) gives 2^n x_b = 3^O x_a * prod(1 + 1/(3 x_j)) over odd
steps j, and the correction product is >= 1, so 3^O x_a <= 2^n x_b.
(The log form above is this inequality with the depth terms of Phi
canceled exactly — the multiplicative shadow of the identity.)
Reading: on a dip segment the ones-density O/n sits below the
critical 1/L3 by (d + 15 Delta_v)/(24 n L3) — dips are
below-critical stretches.

**DL3c.** Split on the sign-size of the depth correction:

- If 15 Delta_v >= -d/2: then 24 n - 24 O L3 >= d + 15 Delta_v >=
  d/2 — the segment carries sub-critical mass at least half the dip.
  Exact integer form: 3^{48O} Phi(x_a) <= 2^{48n} Phi(x_b)
  (multiply the log inequality by 48 and re-absorb the exact Phi
  powers; every step is a power comparison).
- If 15 Delta_v < -d/2: then 15 v(x_a) = 15 v(x_b) - 15 Delta_v >
  15 v(x_b) + d/2 >= d/2, so v(x_a) > d/30. Exact integer form:
  Phi(x_b) 2^{30 v(x_a)} > Phi(x_a).

A big dip either carries big sub-critical mass or launches from big
depth. Both horns are objects the committed machinery reads:
sub-critical mass is the terrain where RL-defer manufactures depth
at rate 2/3 inside pd-free stretches (L265), and a deep launch
anchor is itself a deep arrival — an event. □

## Shape control — the settlement is load-bearing under dips

The L265 witness x_0 = 2^100 (3 2^300 - 1) realizes 0^100 pd-free.
At m = 99 the UNSETTLED window has V = 0 (empty pd set) and E < 0
(all-zero factors), so the naive left side is <= 0 — and it stays
below 24 (1 - alpha K_up) 99 - j for every dip penalty j <= 23
log2-Phi units at alpha = 62/100. No dip penalty rescues unsettled
forms of DL1; the settlement point k'(m) is load-bearing exactly as
in MF2, and the witness's settlement pays depth exactly 300 at
k = 100 — the priced fd-deferral, unchanged.

## What the machine checks

The evidence for this claim verifies, in exact arithmetic: the DL2
constant grid; the DL0 window form (free anchors, ladder, the
late-window anchor-position contrast on convergent data); the DL1
proof-form at all 203,480 settled horizons from all 1,896
(anchor, alpha) runs of the battery with the clean face at all 54
window-free runs (penalty ordering: realized drop <= window dip <=
true tail Delta, so the proof-form is the strongest check); the DL2
disjunction and MF1 lag at all 196 settled (anchor, S, alpha) cells
under realized dip bounds; the DL2c floor on the engineered capped
stretch; DL3/DL3c on all 932 realized dip segments (mass horn 776,
depth horn 156 — the split is data, the disjunction is the lemma);
the G4 shape control; and the deep-schedule table replay (108 hops,
9 funded) by this folder's own stack.
