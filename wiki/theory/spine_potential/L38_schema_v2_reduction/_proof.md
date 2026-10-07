---
name: theory/spine_potential/L38_schema_v2_reduction/_proof
desc: |
  Proof of L38 (schema-v2 reduction): a valid schema-v2 certificate
  -- symbol-reading stopping rules with firing (O1), one uniform
  margin (O2), and base cases (O3) -- forces every positive odd
  integer to reach 1, by a telescoping descent with exact treatment
  of empty windows, inclusive thresholds, and the potential's lower
  bound; with the first-stop and family-firing conventions settled
  on-page.
tags: []
sources: []
created: 2026-07-23T12:30:00Z
updated: 2026-10-07T22:43:26Z
---

# theory/spine_potential/L38_schema_v2_reduction/_proof

***

Throughout, Syr(n) = (3n+1)/2^{v(n)} with v(n) = v2(3n+1) is the
Syracuse block map on odd integers, and for odd m let t(m) = v2(m+1)
(trailing 1-bits of m for m > 0). The (v,t)-symbols of an orbit are
the alphabet fixed by
[[theory/spine_potential/L37_vt_transition_structure/_index|L37]]: the
sequence t(n), (v_1, t_1), (v_2, t_2), ... read block by block.

**Definition (schema-v2 certificate).** A schema-v2 certificate
consists of:

- (P) a potential Phi(n) = n^alpha * g(t(n)) on odd n > 1, with
  alpha > 0 rational and the gauge g rational-valued with
  g(t) >= g_min > 0 for all t >= 1 (g may be unbounded above);
- (K) a partition of the odd integers > 1 into finitely many residue
  classes together with finitely many parametric class families, each
  family given by one uniform description (for example
  {2^k - 1 mod 2^k}_{k >= k_0});
- (S) a stopping rule S mapping finite (v,t)-symbol prefixes to
  continue/stop -- S reads the symbols t_0, (v_1, t_1), ...,
  (v_i, t_i) only, never the integer itself;
- (O1) *firing*: from every point of every class, S fires after
  finitely many blocks along the real Syracuse orbit. For a
  parametric family the obligation is per-member finiteness,
  discharged by ONE argument uniform in the family parameter; a
  uniform BOUND on the firing length is not demanded (see the
  convention settlement below);
- (O2) *uniform margin*: one rational q < 1 such that for every class
  member n at or above its class threshold N_c (thresholds
  INCLUSIVE), the first-stop window starting at n satisfies
  Phi(Syr^L(n)) <= q * Phi(n), where L is the window's length; for a
  family, thresholds and margins are uniform in the parameter;
- (O3) *base cases*: N* = sup_c N_c is finite, and every odd
  1 < n < N* has been verified to reach 1 under Syr.

An *S-stopped window* from n is the first-stop window: the prefix at
which S first fires. (Pinning "first stop" is the settled reading; a
certificate discharging (O2) for every stopped window discharges it
in particular for first stops, so the any-stop reading is a superset
obligation family and is covered a fortiori.)

**Claim.** If a valid schema-v2 certificate exists, then every
positive odd integer reaches 1 under Syr -- hence, with
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]], the
Collatz conjecture holds. [map: Syr -> C]

**Proof.**

*Step 1 (no empty windows at covered points).* A valid certificate
never stops on the empty prefix at a class member n >= N_c: the
length-0 window from n is then an S-stopped window, so (O2) demands
Phi(n) <= q * Phi(n) < Phi(n), impossible since Phi(n) > 0. So every
first-stop window from a covered member at or above its threshold has
length L >= 1.

*Step 2 (descent sequence).* Let n > 1 be odd and suppose, for
contradiction, that the Syr-orbit of n neither reaches 1 nor enters
the interval (1, N*). (The supposition must exclude both explicitly:
orbits that reach 1 directly without ever entering (1, N*) -- for
example an orbit hitting 1 from above in one block -- are settled, not
in need of descent.) Every odd iterate m then satisfies m > 1 and
m >= N*, hence m >= N_c for its own class (K covers all odds > 1, and
thresholds satisfy N_c <= N*). Define m_0 = n and, inductively,
m_{i+1} = Syr^{L_i}(m_i) where L_i is the length of the first-stop
window from m_i -- the window exists because (O1) fires from every
point of every class, and L_i >= 1 by Step 1 since m_i >= N_{c(m_i)}
with inclusive thresholds. The sequence (m_i) is therefore infinite
and consists of odd iterates of n, each > 1 and >= N*.

*Step 3 (telescope against the lower bound).* By (O2) applied at each
m_i (covered, at-or-above threshold, first-stop window):

    Phi(m_{i+1}) <= q * Phi(m_i),   so   Phi(m_i) <= q^i * Phi(m_0).

The definition demands only q < 1; if q <= 0 the first inequality is
already absurd, since Phi(m_1) <= q * Phi(m_0) <= 0 contradicts
Phi > 0 pointwise. So q in (0, 1), and Phi(m_i) -> 0. But every m_i
is odd and > 1, so
m_i >= 3, and m_i >= N*; hence

    Phi(m_i) = m_i^alpha * g(t(m_i)) >= g_min * max(N*, 3)^alpha > 0,

a positive constant independent of i. (The max with 3 is not
decorative: the definition's letter admits N* <= 0, where N*^alpha is
undefined or 0; the descent points being odd and > 1 is what carries
the bound.) Contradiction.

*Step 4 (base cases).* So the orbit of n reaches 1 or enters
(1, N*). In the latter case it visits an odd m with 1 < m < N*, and
(O3) has verified that m reaches 1. Either way n reaches 1. Since
n > 1 was an arbitrary odd integer, every positive odd integer
reaches 1 under Syr, and L25 transfers this to the Collatz
conjecture. QED

**Remark 1 (instance of the windowed descent schema).** The argument
is an instance of
[[theory/spine_potential/L24_windowed_descent_schema/_index|L24]]: setting
Psi(n) = the least j with Phi(n) <= q^j * Phi_max on the finite guard
region (and 0 past it) discretizes the telescope onto L24's abstract
schema -- each stopped window strictly decreases Psi, and Psi = 0
forces the guard region. The proof above is self-contained; the
discretization records where the schema family places it.

**Remark 2 (the bounded special case).** Fixed-length GLOBAL rules -- S fires
exactly at prefix length L, one L for all classes -- are the bounded special
case of this schema: (O1) is immediate and (O2) becomes a finite family of
fixed-window obligations. This conjunct is deliberately narrower than "the v1
schema embeds here": it does not. Class-indexed window lengths L_c are not a
function of the symbol prefix alone, and v1's residue-indexed gauges gamma(n mod
2^tau) fall outside (P) -- distinct residues sharing one t-value would need two
gauge values at one symbol. Both failures are witnessed exactly on the
[[research/spine_potential/schema_v2_reduction_l38/doors/v1_embedding/_index|v1 embedding
door]]; the door is walled, and the special case stays as stated: bounded rules,
not v1.

**Remark 3 (inclusive thresholds are necessary).** Strict thresholds (n > N_c)
break the proof exactly at the sup-achieving class: Step 2 needs (O2) at members
equal to N* when N* = N_c there. The strict reading is not merely un-provable
but false -- small deterministic symbol systems admit certificates, accepted
under the strict reading, whose threshold is parked on the start of the one
violating window while the system provably fails to send that point to 1; the
inclusive reading rejects them at (O2). The construction is preserved on the
[[research/spine_potential/schema_v2_reduction_l38/doors/finite_model_attacks/_index|finite-model
attacks door]].

**Remark 4 (convention settlement: family firing).** For parametric
families, (O1) demands per-member finiteness discharged by one
uniform-in-parameter argument, and does NOT demand a uniform bound on
firing lengths. Grounds: (a) the theorem consumes (O1) exactly once
-- "the first-stop window from m_i exists" -- which is per-point
finiteness; no proof step reads family firing data, so the stronger
demand cannot change the theorem's validity, only shrink the
certificate class. (b) Demanding uniform bounds would settle by
definitional fiat a question that must stay open: the capstone's
residual gap for history-reading rules against per-member-bounded
families (L62, stated there as gap (2)) turns precisely on this
convention -- inflating (O1) would close it vacuously. (c) Uniformly
bounded firing is already representable: it is the bounded special
case of Remark 2. Consequence honored: that residual gap is genuine,
not definitional.

**Remark 5 (where the difficulty lives).** The reduction localizes the
arithmetic wall into (O1). (O2) on a fired window is a finite exact-arithmetic
check (the affine form of the window against one rational q), and (O3) is a
finite verification; both are machine-checkable per instantiation
(`evidence/main.py`). What no finite computation settles is (O1): that a
symbol-reading rule fires from every point of every class of the real orbit.
Known kills narrow the openings: congruence-based give-back discharges fail
within the finite-residue fragment of (K)
([[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]]), and the parametric
give-back case is closed at the capstone (L62, case (I.b)); L39 also excludes a
density-floor discharge, conditionally on L31. The surviving routes are
collected on the
[[research/spine_potential/schema_v2_reduction_l38/doors/firing_wall/_index|firing wall
door]], which is this claim's open frontier, not a defect of the theorem: the
reduction is proved as stated, with (O1) as certificate data.
