---
name: theory/wall/wallb/d4_d5/L256_f1_bar_verdict/_proof
desc: |
  Proof of L256: block protocol well-definedness, the exact lemmas
  F1-B (block ledger), F1-COH (one c-orientation on every realized
  block and sub-segment), F1-SK (the duty's Lambda-signs are c-free
  skeleton), the centerpiece 17-cycle factorization exhibit, and
  the six named-class kills — the both-signs duty cannot consume
  the pole choice at fixed integers.
tags: []
sources: []
created: 2026-07-24T03:58:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/wallb/d4_d5/L256_f1_bar_verdict/_proof

***

Conventions as on the claim page: M_{q,c} on odd nonzero integers,
ORBIT letters, blocks cut at strict local minima of |v_i|,
Lambda_b-signs the integer comparisons [2^{E_b} > q^{ell_b}]. The
five-leg admission bar and the leg-(iii) T1/T2/T3 protocol are
stated on the program page
([[theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_index|L258]]).

## 0. The block protocol is well defined

Cutting at strict local |value| minima needs adjacent-|value| ties
to be impossible on multi-element cycles. If |v_{i+1}| = |v_i| with
v_{i+1} != v_i then v_{i+1} = -v_i, so 2^{e} v_{i+1} = q v_i + c
gives -2^{e} v_i - q v_i = -c, i.e. |v_i| (q + 2^{e}) = |c| = 1 —
impossible for odd |v_i| >= 1 and q >= 3. And v_{i+1} = v_i occurs
only on 1-cycles. So on a multi-element cycle all cyclically
adjacent |values| are distinct and strict minima are well defined;
1-cycles and single-min cycles form one block, the whole period,
anchored at the global |min|. (The evidence re-verifies
distinctness on the entire harvested cycle pool.)

## 1. Lemma F1-B (block ledger)

For any realized segment x_b -> x_{b+1} with word W_b (ell_b odd
steps, letter sum E_b), telescoping the step equation
2^{e_i} v_{i+1} = q v_i + c gives 2^{E_b} x_{b+1} =
q^{ell_b} x_b + c * rho_b where rho_b = rho(W_b) =
sum_{i < ell_b} q^{ell_b - 1 - i} 2^{E_{i-1}} (E_{-1} = 0). Every
summand is positive, so rho_b > 0; every summand except the last
(i = ell_b - 1, which is a pure power of 2) carries a factor q, so
q does not divide rho_b. This is L252's identity M0 (equivalently
L255's F2-D aggregate form) read at block granularity. QED.

## 2. Lemma F1-COH (one orientation everywhere)

Immediate from F1-B: 2^{E_b} x_{b+1} - q^{ell_b} x_b = c * rho_b
with rho_b > 0, so the residual sign equals c on EVERY realized
block — and the same telescoping applies verbatim to every
contiguous sub-segment of every realized chain, cycle or not. The
pole sign enters every window with one orientation. Consequently
block structure adds ZERO pole-choice resolution beyond the single
global F2-D coordinate bit: there is no per-block independent
c-read, and no sub-window of a realized chain carries an opposite
pole read. (The evidence runs this on all 1210 pooled blocks and
all 12240 sub-segment windows.) QED.

## 3. Lemma F1-SK (the duty's signs are skeleton)

[2^{E_b} > q^{ell_b}] mentions only q, ell_b, E_b — no c, no
values. Negation mu (v -> -v) preserves letters, hence preserves
every (q, ell_b, E_b) class: the duty's sign datum transports
across the c-swap with the same read. The evidence confirms single
read per class on all 41 realized skeleton classes in the pool,
every one realized at both c (41/41 portability). The duty's sign
series MIXES along a word (that is exactly what the both-signs duty
demands) while the pole's sign series is CONSTANT (F1-COH): they
are different sign series. QED.

## 4. The centerpiece exhibit

The (3, -1) 17-cycle (17, 25, 37, 55, 41, 61, 91), letters
(1,1,1,2,1,1,4), has minima {17, 41} and exactly two blocks:
17 -> 41 with word (1,1,1,2) (ell 4, E 5, rho = 65) and 41 -> 17
with word (1,1,4) (ell 3, E 6, rho = 19). Lambda-signs:
2^5 = 32 < 81 = 3^4 (lower) and 2^6 = 64 > 27 = 3^3 (upper) —
MIXED, the duty's shape. Residuals: 2^5*41 - 3^4*17 = -65 and
2^6*17 - 3^3*41 = -19 — BOTH read c = -1. On the same integers the
duty's signs mix while the pole's signs cohere. The mu image (the
(3, +1) negative 17-cycle) carries the SAME words and Lambda-signs
with residuals +65, +19 reading c = +1: the Lambda series is blind
to the c-swap; the residual series just re-reads the coordinate.

## 5. The six named-class kills

**f1-a (block congruence BC_j).** BC_j(c'; B) = [2^{E_b} x_{b+1} ==
q^{ell_b} x_b + c' rho_b mod q^j], j <= ell_b. The own slot holds
for every j (F1-B is an equality); the swapped slot differs by
2 c rho_b, and q never divides rho_b, so it fails at EVERY j >= 1 —
theorem-backed, not a scan (the machine grid is j in {1, 2, ell_b}
truncated per block). The flip reads the q-adic congruence-tower
position of the fixed data, not the pole: C2'a-genre bookkeeping at
block granularity, the q-adic face of L252's P-C prong, walled from
certificate use by the design rule. bar-FAIL leg (iv).

**f1-b (block-ledger sign BLS).** The inner sign IS the F2-D
coordinate c on every realized block (F1-COH), so the observable is
[c' = c(data)]: pure data-determination (T2). The swapped slot is
counterfactual — the c-swapped forced walk from the block head
diverges from the block word at letter index 0 (L255's F2-S), so no
realized-vs-realized flip at fixed block data exists. bar-FAIL
leg (iii).

**f1-c (block-form skeleton BFS).** [2^{E_b} > q^{ell_b}] has NO
c-slot: nothing reads c, so nothing can consume it — no flip exists
at fixed (integers, word). Its content is pure (q, ell_b, E_b)
skeleton, portable across the c-swap with the same read (F1-SK);
its wordless regenerated variant is exactly f1-d. bar-FAIL
leg (ii).

**f1-d (both-signs duty reader BSD).** BSD(c; n) = [the
M_{q,c}-orbit of n enters a cycle whose canonical block
decomposition carries both Lambda-signs] — wordless and fenced.
Genuine truth-value flips exist (BSD(-1; 17) TRUE via the 17-cycle,
BSD(+1; 17) FALSE via 17 -> 13 -> 5 -> 1 into {1}), but the c-swap
REGENERATES the letter stream (divergence at index 0, F2-S), and
the exact localization reconstruction BSD(c; n) = BSD(+1; c*n)
holds on the ENTIRE decided sweep: the two c-slots are one function
of the invariant point c*n, so the read is the point's LOCATION —
which basin of one fixed system (BSD(+1; -17) = TRUE closes the
named exhibit as location). The entered cycle's duty-signs are
c-free skeleton (F1-SK). Census: 360 flip pairs of 1024 decided
pairs, 1976 fence pairs, loud. bar-FAIL leg (iii), T3.

**f1-e (cycle-Delta sign CS).** CS(c; n) = sign(2^E - q^ell) of the
entered cycle. On every decided orbit CS(c; n) = c*sign(n) =
sign(c*n): a realized positive cycle has Delta-sign = c (its unique
block ledger forces 2^E x = q^ell x + c rho with x of one sign), so
the read is the F2-D coordinate in cycle clothes — c is recoverable
from the read (T2) — and its entire content is the SIGN OF THE
INVARIANT POINT c*n (exact reconstruction, T3; pole ownership
nowhere). bar-FAIL leg (iii).

**f1-f (corner-witness membership CW).** The corner cell constants
(q43, p43, Lambda(q') > 0) are pinned on the c = +1 side; the
c-slot's only role is definitional CELL SELECTION — a hard-coded
chart label (T1); the twin's mirrored statement lives at a
DIFFERENT cell. No common-domain exact function of (c, same fixed
data) exists: definition-level death, not a fence datum. No witness
enumeration is in range: the witness-window floor 3.745000e21
exceeds 2^71 ~ 2.3612e21 by exact integer comparison. Scope note:
the corner duty concerns a HYPOTHETICAL cycle word and never
descends to fixed integers below the window, so no fixed-integer
statement here smuggles the cycle hypothesis. bar-FAIL
legs (i)/(iii).

## 6. Theorem F1 (shape verdict)

The both-signs duty factorizes at fixed integers as (c-free
word-skeleton order arithmetic) x (the single F2-D coordinate
read): (1) its not-all-lower leg is sign(sum of block forms) =
sign(Delta), which on realized data is the F2-D coordinate
c*sign(v) — consumed once, globally, with every block residual
reading the SAME c (F1-COH); (2) its not-all-upper leg at the
corner is c-free pinned-CF arithmetic on the word skeleton (cited;
the evidence carries the exact-rational consistency check
Lambda_hi*(q42 + q43) < 3/100 < 693/1000 <= ln 2, hence
eps43 < 1/(q42 + q43), from the pinned integers — a check of the
cited comparison, not a re-derivation); (3) the per-block sign data
the duty ranges over is (q, ell_b, E_b) skeleton, c-free and
mu-portable (F1-SK). The block mechanism composes with the point
datum ONLY through c-coherent residuals — no per-block independent
c-read exists — so no fixed-integer witness statement of the duty
consumes the pole choice beyond blind grammar plus pole geometry.
Every named f1 class dies at the bar with its killing leg named
above. The verdict is a named-class NO under the intrinsicness
hypothesis, fenced as on the claim page; the residual outside the
named classes is open. QED.
