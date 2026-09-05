---
name: theory/g1_tower/L377_u1_residual_collapse/_proof
desc: |
  Proof of L377 (the u = 1 residual collapse): LEMMA TOWER (anchor
  depth forces odd steps), LEMMA Q (drift quantization), the exact
  depth ledger and E-ceiling, THEOREM SQ (the N-free, E-free O^2
  kill below the fence) and THEOREM GU (the unconditional per-O
  law), with the envelope reductions showing every earlier
  instrument of the lane is a specialization.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g1_tower/L377_u1_residual_collapse/_proof

[[theory/g1_tower/L377_u1_residual_collapse/_index|..]]

***

Setting as on [[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]:
T(x) = (3x+1)/2 for odd x, x/2 for even; anchors, depths, mantissas
in y = x + 1 coordinates; A -> B a u = 1 mantissa-return pair with
O odd steps, E even steps, all values >= X_f >= 1; LEMMA D
(L376 _proof.md sec 2) supplies the exact identity 2^{N'} = 3^O P with
N' = N + d_B - d_A, P = product over even-step points of
(1 + 1/y_i) > 1, Lambda := ln P = N' ln2 - O ln3 in
(0, E ln(1 + 1/(X_f+1))].

## 1. LEMMA Q (drift quantization)

**Statement.** N' >= c := ceil(O L3), and with s := N' - c >= 0 and
gamma(O) := c - O L3 in (0, 1): Lambda = ln2 (gamma(O) + s).

**Proof.** Lambda > 0 gives N' > O L3; N' is an integer and L3
irrational, so N' >= c. Then Lambda/ln2 = N' - O L3 =
(c - O L3) + (N' - c) = gamma(O) + s. QED.

## 2. LEMMA TOWER (anchor depth forces odd steps)

**Statement.** The first d_A steps of the segment are odd; hence
N > d_A, O >= d_A, and d_A - d_B <= O - 1.

**Proof.** v_2(y_0) = d_A, and while v_2(y_i) >= 1 the point x_i is
odd and the odd step y -> (3/2) y lowers v_2 by exactly one. By
induction v_2(y_i) = d_A - i for 0 <= i <= d_A, so the first d_A
steps are odd. If N <= d_A then E = 0, impossible (LEMMA D(i));
hence N > d_A and O >= d_A. With d_B >= 1: d_A - d_B <= O - 1. QED.

## 3. The depth ledger and LEMMA E-CEIL

From N' = N + d_B - d_A and N = O + E, exactly:

E = (c - O) + s + Dd, with Dd := d_A - d_B.

So E_nat := c - O (~0.585 O) is the zero-net-descent even count,
every even step beyond it is paid by one bit of net descent (or by
slack s), and LEMMA TOWER's Dd <= O - 1 caps the even budget:

**LEMMA E-CEIL.** E <= (c - O) + s + (O - 1) = c + s - 1.

## 4. THEOREM NO-U1-RETURN-GU (the unconditional per-O law)

**Proof.** Chain the lemmas: ln2 (gamma + s) = Lambda <=
E ln(1 + 1/(X_f+1)) (LEMMA Q + LEMMA D smallness), and
E <= c + s - 1 (E-CEIL), so

ln2 (gamma + s) <= (c + s - 1) ln(1 + 1/(X_f+1)).

Suppose additionally ln2 > (O L3 + 1) ln(1 + 1/(X_f+1)) =: (O L3 +
1) L. Then s >= 1 is impossible: s ln2 <= (c + s - 1) L needs
ln2 <= ((c - 1)/s + 1) L <= (O L3 + 1) L, a contradiction. So s = 0
and the pair can exist only if gamma(O) ln2 <= (c - 1) L — one
exact integer computation per O decides. No hypothesis on N, E, or
depths, no fence, no irrationality measure. QED.

## 5. THEOREM NO-U1-RETURN-SQ (the O^2 kill below the fence)

**Proof.** The map s -> (gamma + s)/(c + s - 1) is minimized over
s >= 0 at s = 0 (it increases toward 1 and gamma/(c - 1) < 1), so
from sec 4's display, ln(1 + 1/(X_f+1)) >= ln2 gamma/(c - 1); with
ln(1 + u) < u at u = 1/(X_f + 1):

X_f + 1 < (c - 1)/(ln2 gamma(O)).

Below the fence (O <= Q_57) the L376 measure gives
gamma(O) >= dist(O L3, Z) > 1/(57 O), and c - 1 = O L3 + gamma - 1,
so (c - 1)/gamma = (O L3 - 1)/gamma + 1 < 57 O (O L3 - 1) + 1.
Dividing by ln2 and writing O L3 - 1 = (O ln3 - ln2)/ln2:

X_f + 1 < 57 O (O ln3 - ln2)/(ln2)^2 + 1/ln2.

No u = 1 return with O <= Q_57 exists above that value — an
N-free, E-free kill at cost 57 ln3/(ln2)^2 = 130.34 per O^2. QED.

**Threshold form (the honest coverage read).** At a value floor
2^F the kill fires exactly for O <= O*(F), the largest O with
2^F + 1 >= 57 O (O ln3 - ln2)/(ln2)^2 + 1/ln2 — asymptotically
O*(F) ~ 2^{F/2}/sqrt(130.34) = 2^{F/2}/11.4165; exactly
O*(71) = 4,256,284,534 (certified boundary flip in the evidence).
SQ empties the above-hyperbola region UP TO that threshold; above
it the theorem is silent and the GU census rows of
[census.md](census.md) are the surviving population. Stating SQ as
a blanket emptiness of the above-hyperbola region over-claims.

## 6. Envelope reductions (nothing earlier is lost)

Every prior instrument of the lane is a specialization of sec 4's
display: inserting gamma(O) > 1/(57 O) and E <= c - 1 ~ O L3 gives
THEOREM SQ; leaving E free gives L376's hyperbola
O(N+2) < 2^{F - 53/100}/57; inserting the depth-law floor
gamma(O) > 1/(360 O^{13.3}) gives the far clause for all O. The
per-O instrument dominates all of them: at O = 10^6 the
unconditional per-O kill line is 2^22.13, against 2^46.89 for the
O^2 envelope over all O <= 10^6 at once and 2^47 for the windowed
benchmark — the uniform clauses pay ~25 bits at the benchmark for
covering every O below a threshold with one constant.

## 7. Companion objects (named, riding this claim)

**LEMMA LD (the exact depth identity; primary).**
E = (L3 - 1) O + Lambda/ln2 + (d_A - d_B) — sec 3's ledger in
logarithmic form; the floor-adic transfer of the lane, the +1
entering as the y = x + 1 carry. **LEMMA R:** an independent
even-run-collapse E-ceiling reaching the same cap by collapsing
maximal even runs. **LEMMA PW-Q / THEOREM NO-U1-RETURN-X:** the
slot-exact form of the L376 fenced measure (per-slot constants in
place of the uniform 57), dropping the windowed benchmark kill from
2^47 to 2^44 (a 2.40-bit drop, coverage extended 1.6-6.0x) and
sitting within ~1 bit of the true best-approximation floor — the
fenced-measure lane is closed to constant-form improvement. These
ride here as named statements verified in the source campaign at
harness-re-run plus hand-proof depth; their full per-line promotion
is open work, and nothing else on this page consumes them.
