---
name: theory/g1_tower/L376_no_u1_return_pw/_proof
desc: |
  Proof of L376 (THEOREM NO-U1-RETURN-PW): LEMMA PW (the fenced
  measure — a best-approximation sandwich, elementary), the certified
  CF instantiation for log2(3) (kappa = 57 below q_217,
  integer-optimal), LEMMA D (the u = 1 dictionary in +1
  coordinates), and the five-line theorem chain with both clauses
  and the benchmark brackets.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g1_tower/L376_no_u1_return_pw/_proof

[[theory/g1_tower/L376_no_u1_return_pw/_index|..]]

***

Setting: T(x) = (3x+1)/2 for odd x, x/2 for even x, on positive
integers; anchors, depths, mantissas as in the statement; y_i =
x_i + 1; L3 = log2(3) with continued-fraction partial quotients
(a_k) and convergents p_k/q_k (q_0 = 1).

## 1. LEMMA PW (the fenced measure; elementary)

**Statement.** Let alpha be irrational with partial quotients (a_k)
and convergents p_k/q_k. Fix K >= 1 and set
kappa = 2 + max{a_j : 1 <= j <= K}. Then for every integer p and
every integer q with 1 <= q < q_K: |alpha - p/q| > 1/(kappa q^2).

**Proof.** Pick k = max{j : q_j <= q}; then 0 <= k <= K - 1 and
q_k <= q < q_{k+1}. By the law of best approximation of the second
kind, |q alpha - p| >= |q_k alpha - p_k| for every integer p (since
q < q_{k+1}). By the identity |q_k alpha - p_k| =
1/(alpha_{k+1} q_k + q_{k-1}) with complete quotient
alpha_{k+1} < a_{k+1} + 1: |q_k alpha - p_k| >
1/((a_{k+1} + 1) q_k + q_{k-1}) >= 1/((a_{k+1} + 2) q_k) >=
1/(kappa q_k), using q_{k-1} <= q_k and k + 1 <= K. Hence
|alpha - p/q| = |q alpha - p|/q > 1/(kappa q_k q) >= 1/(kappa q^2),
strict. QED.

**Instantiation for L3 (certified).** The partial quotients of L3
are certified from an exact rational enclosure of log2(3)
(dual-bracket agreement: the CF of both bracket ends share the
prefix quoted; `evidence/main.py`):

- max{a_1, ..., a_217} = 55, attained at a_14 and again at a_46
  (the two-worst-slots fact — see [coverage.md](coverage.md)); so
  **kappa = 57 holds for every q < q_217**, and q_217 has 107 digits
  (> 10^100). The fence is Q_57 := q_217 - 1.
- The first partial quotient exceeding 55 is **a_218 = 100** (kappa
  degrades to 102 beyond q_217), then a_230 = 964 (966 beyond
  q_229), then a_243 = 88, then a_267 = 75; the 966 ladder step
  holds only to q_329 (a_330 = 2436).
- **kappa = 57 is integer-optimal below the fence:** 56 fails at the
  binding site q_13 = 190537 — the slot-local constant there is
  c_13 = 56.394 (certified bracket), so
  |L3 - p_13/q_13| < 1/(56 q_13^2). The evidence additionally runs
  the fenced measure exhaustively over every 1 <= q < q_14 =
  10590737 (minimal margin 1.0107 at q_13) — no
  best-approximation law consumed on that range.

## 2. LEMMA D (the u = 1 dictionary in +1 coordinates)

**Statement and proof.** Let x_0 -> ... -> x_N be a segment with
N >= 1, both ends anchors (depths d_A, d_B, mantissas m_A, m_B), O
odd steps, E = N - O even steps, every x_i >= X_f >= 1. (N >= 1
excludes the degenerate one-point pair A = B, whose empty segment
satisfies m_B = m_A vacuously with O = E = 0; N >= 1 forces O >= 1,
since a segment leaving an anchor and returning to one begins with
an odd step.) Odd step:
y_{i+1} = (3x_i + 3)/2 = (3/2) y_i, exact — the +1 carry is what
makes the odd step clean. Even step:
y_{i+1} = (y_i + 1)/2 = (y_i/2)(1 + 1/y_i). Telescoping:
y_N = y_0 3^O 2^{-N} P with P = product over even-step points of
(1 + 1/y_i), each factor > 1. A mantissa return m_B = m_A forces
y_N/y_0 = 2^{d_B - d_A}, hence with N' := N + d_B - d_A:

2^{N'} = 3^O P (exact integer-rational identity).

Consequences:

(i) **E >= 1 is automatic:** E = 0 gives P = 1, 2^{N'} = 3^O,
impossible for O >= 1.

(ii) **Side law:** P > 1 gives Lambda := ln P = N' ln2 - O ln3 > 0 —
the linear form sits strictly on the upper side, N'/O > L3. (Twin
honesty: under the -1 carry every factor drops below 1 and the side
reverses — the conclusion is carry-signed, not sign-blind.)

(iii) **Smallness:** every even-step y_i >= X_f + 1, so
Lambda <= E ln(1 + 1/(X_f + 1)) < E/(X_f + 1).

(iv) **Diophantine hook:** Lambda = O ln2 |N'/O - L3|, so any
measure |L3 - p/q| > 1/(kappa q^mu) applied at (p, q) = (N', O)
gives Lambda > ln2/(kappa O^{mu - 1}). QED.

## 3. THEOREM NO-U1-RETURN-PW

**Proof.** Chain (iii) and (iv): ln2/(kappa O^{mu-1}) < Lambda <
E/(X_f + 1), so X_f < X_f + 1 < kappa O^{mu-1} E / ln2, i.e.

log2 X_f < (mu - 1) log2 O + log2 kappa + log2 E + log2(1/ln2),

and log2(1/ln2) < 53/100 (certified: 2^53 ln2_lo^100 > 1). Clause
(a) instantiates (mu, kappa) = (2, 57) via LEMMA PW, valid for
O <= Q_57 — note N' and O are the integers the measure is applied
to, and O <= Q_57 is the only fence hypothesis. Clause (b)
instantiates (mu, kappa) = (14.3, 360) via the depth law recorded on
L328, valid for all O with no exceptional q. E <= N < N + 2 gives
the charter form in both clauses. QED.

**Coverage (contrapositive of (a)).** On an orbit whose values all
exceed 2^F, a u = 1 return with O <= Q_57 needs
log2 X_f >= F, so O E >= 2^F ln2/57 — every return with
O E < 2^F ln2/57 (charter form O(N+2) < 2^{F - 53/100}/57) is
impossible. The kill region is a hyperbola in (O, N), a region, not
a single number: any one-number quote fixes an N|O scaling — see
[coverage.md](coverage.md) for the slice tables and the scaling-free
refutation this repairs.

**Benchmark (N = O = 10^6).** The clause-(a) threshold
log2 O + log2 57 + log2(N+2) + 53/100 lies in **(46.2259,
46.2261)** — kill at X_f >= 2^47; the clause-(b) threshold lies in
**(294.03, 294.05)** — kill at X_f >= 2^295. Certified brackets, no
floats; both re-derived by `evidence/main.py`.

## 4. Sharpness posture

kappa = 57 is exactly optimal as a single below-fence constant
(sec 1), and the slot-local refinement (the kappa staircase,
[coverage.md](coverage.md)) is within ~1 bit of the true
best-approximation floor — the fenced-measure lane is closed to
constant-form improvement; the successor instruments are the per-O
quantized law and the O^2 envelope on
[[theory/g1_tower/L377_u1_residual_collapse/_index|L377]].
