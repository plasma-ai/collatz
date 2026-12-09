---
name: theory/wall/wallb/excursion/L333_consumption_battery/_proof
desc: |
  Proof of L333: the swap-semantics definition and the two
  detectors, the exact algebra behind each verdict (loop identity,
  W1 pole witnesses, fixed-point uniqueness, orientation transport
  failure), the cleaning-shift residual computation with its
  uniqueness and no-common-shift corollaries, the blindness of the
  cylinder and the lattice floor, and what the finite legs certify.
tags: []
sources: []
created: 2026-07-24T01:55:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/wall/wallb/excursion/L333_consumption_battery/_proof

[[theory/wall/wallb/excursion/L333_consumption_battery/_index|..]]

***

Setting and notation as on the claim page. Every leg below is either
a short exact-arithmetic derivation or a finite machine check at the
printed window; the proof's job is to show that each verdict is
forced by the algebra, so that the machine legs certify rather than
sample.

## 1. The two detectors, and why they need controls

The FLIP harness takes a law parametrized by a map sign c_map and a
read sign c_read, and declares CONSUMING when the law holds at
c_read = c_map and fails, with a named witness, at c_read = -c_map.
The INVARIANCE harness computes the instance's conclusion object at
both signs and declares BLIND when the two objects are equal. Either
detector, miswired, could certify anything -- so the battery feeds
each one an instance of the other kind and requires the correct
flag: the e_loop read (values 2 and 1 at c = +1, -1) fed to the
invariance harness must come back NON-invariant, and the cylinder
conclusion fed to the flip harness as a "law" must come back
non-flipping (it holds under both reads). Both planted legs consume
the same harness function objects as the live legs.

## 2. P1: the anchor letter

The loop edge at the anchor is 3 * 1 + c = 2^e, so the loop letter
is e_loop = v_2(3 + c): e_loop = 2 at c = +1 (since 3 + 1 = 4) and
e_loop = 1 at c = -1 (since 3 - 1 = 2). Under the swapped read
e' = v_2(3 - c) the loop identity fails at both signs: at c = +1,
e' = 1 and 3 + 1 = 4 != 2^1; at c = -1, e' = 2 and 3 - 1 = 2 != 2^2.
The diagonal consequence is checked from a fresh backward BFS with
loop edges (budget 3r + 4): B_1^+(r) = 2r and B_1^-(r) = r at every
r <= 8, i.e. e_loop * r under the true read at both signs -- and not
under the swapped read, since the swapped slope is wrong at every
cell. (The certified diagonal ranges beyond r = 8 are L306's and
L314's at c = +1 and the loop-ride one-liner at c = -1; this leg
re-derives only its own window.)

## 3. P2: the entry germ, with the pole witnesses

Theorem W1 (L316's, cited) reads the germ d = v_2(v_0 + c), with
d infinite at the pole v_0 = -c (v_0 + c = 0). Its three clauses are
stated on the claim page. The battery's sweep recomputes every
letter and rho from scratch (r = 6, odd v_0 <= 2001, both signs) and
confirms all three clauses under the true read. Under the swapped
germ d' = v_2(v_0 - c) the clauses fail, and the pole makes the
failure exactly computable at v_0 = 1:

- At c = +1 the swapped germ of v_0 = 1 is v_2(1 - 1), infinite, so
  swapped clause (a) predicts rho = bar_3(6) = 665. The actual +1
  chain from v_0 = 1 is the loop word (2, 2, 2, 2, 2, 2) with
  rho = 3^5 + 3^4*4 + 3^3*16 + 3^2*64 + 3*256 + 1024 = 3367 != 665.
- At c = -1 the chain from v_0 = 1 is the all-ones ride
  (1, 1, 1, 1, 1, 1) with rho = bar_3(6) = 665 exactly (the true
  germ v_2(1 - 1) is infinite: clause (a)). The swapped germ is
  d' = v_2(1 + 1) = 1, and swapped clause (b) demands
  rho >= bar_3(6) + 2 * bar_3(5) = 665 + 422 = 1087 > 665.

Both witnesses are single exact integer computations. The sweep is a
consumption test on a finite window; W1 itself, quantified over all
v_0, is not re-proved and not touched.

## 4. P3: the ray fixed point

The letter-1 backward step is x -> (2x - c)/3, an affine map of
slope 2/3; it has exactly one fixed point, and (2x - c)/3 = x gives
2x - c = 3x, x = -c. The swapped read asserts the fixed point at
x = +c, where (2c - c)/3 = c/3 != c (c != 0): the identity leg
fails exactly. The ride consequence flips with it: the anchor 1
rides letter-1 backward steps forever iff 1 is the fixed point, i.e.
iff c = -1 (verified as a 12-step exact self-ride), while at c = +1
the anchor has no letter-1 preimage at all ((2 - 1)/3 is not an
integer) and the read's prediction under the swap contradicts the
map at both signs. The mechanism context is re-verified exactly as
stated on L314: 377 -> 251 -> 167 -> 111 under (2x - 1)/3, each
intermediate state == 2 mod 3, and 111 == 0 mod 3 has no
full-extraction preimage at any letter: 111 * 2^e - 1 == -1 == 2
mod 3 for every e, never divisible by 3 -- a one-line theorem; the
printed e < 30 sweep is its machine corroboration.

## 5. P4: the orientation, and the honest swap

W2/W3 (L317's, cited) are stated on M_+ only, and their sign content
is the ORIENTATION of the margin: the cap 3^r (v_0 + 1) <= 2^E + 2^r
bounds v_0 from above because the +1 chain's rho enters positively.
There is no read dial to turn independently of the map -- swapping
"v_0 + 1" to "v_0 - 1" on the plus map only weakens the cap
(vacuous pass), which is why the read-dial harness is recorded as
not applicable to this instance. The honest swap is the transport
the displays themselves invite: hold the displays fixed and swap the
MAP. On every enumerated M_+ INTO-1 chain with r <= 5 and
E <= 2r + 6 all three displays hold; transported verbatim to the
minus map they fail at the first cell -- r = 2, v_0 = 1, word
(1, 1), E = 2:
the cap reads 3^2 (1 + 1) = 18 <= 2^2 + 2^2 = 8, false. The minus
map's own-shift version (v_0 - 1) also fails (witness r = 2,
v_0 = 11, word (5, 1), E = 6: 9 * 10 = 90 > 2^6 + 4 = 68), so the
displays are +1-only exactly as their page states, not repairable by
re-shifting. Sharpness context is re-attained: the (r, E) = (2, 4)
root chain from v_0 = 1 has rho = 3 + 4 = 7 = bar_3(2) +
2 * bar_3(1), meeting the B = 1 floor with equality; and the twin
diagonal 1^r (the all-ones M_- word from v_0 = 1) has
rho = bar_3(r) exactly and violates both W2 displays at every
r = 2..5, exactly the sign-asymmetry the orientation encodes.

## 6. U0/U1: the cleaning-shift table

Write the halved odd branch of M_{q,c} as x -> (qx + c)/2 and shift
by y = x + b. The shifted image is

(qx + c)/2 + b = (q/2)(y - b) + c/2 + b = (q/2) y + (c - b(q - 2))/2,

so the branch is exactly linear in y iff the residual
(c - b(q - 2))/2 vanishes, i.e. iff b = c/(q - 2) -- existence and
UNIQUENESS in one line. Over the four maps (q, c) in
{3, 5} x {+1, -1} the cleaning shifts are c/(q - 2) = +1, -1, +1/3,
-1/3: four maps, four values. The even branch x -> x/2 under the
same shift becomes y -> y/2 + b/2, residual b/2, unique root b = 0;
since c/(q - 2) != 0 whenever c != 0, no shift cleans both branches
of any one map unless c = 0. In backward form at q = 3 the odd step
is x -> (2x - c)/3 = (2/3) x + t with additive term t = -c/3, and
b = -3t = c recovers the same value. The machine legs check the
linearization exactly (q in {3, 5}, both signs, odd x < 400) and
grid-solve both residuals over a rational grid containing all
candidate roots; the position-dependence consequence (no single
affine substitution linearizes the map globally) is recorded in
L146's absorption-by-normalization prose and stays there. The un-halved odd branch z -> 3z + c is conjugated
by w = 2z + c to w' = 2(3z + c) + c = 3(2z + c) = 3w -- exactly
multiplicative, which is why all sign content of the odd branch
lives in the halving interaction, not in the tripling.

## 7. N1/N2: blindness

N1: for the shortcut map T_c, the depth-k parity word of x depends
only on x mod 2^k (each step's parity bit is determined by the
current residue, and T_c maps residues mod 2^(j+1) to residues mod
2^j consistently), so the word map descends to residues mod 2^k; the
battery counts the distinct words of all 2^k residues at every
k <= 12 and finds 2^k at both signs -- a bijection, with identical
conclusion objects (k, count, bijectivity), plus a
word(x) = word(x + 2^k) spot sweep. (In the (3, +1) shortcut case, this is the parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) The cylinder structure carries
no sign input: BLIND. N2: D(k) = min_n |2^n - 3^k| is a function of
(2, 3)-lattice data alone -- its input signature has no c slot. The
battery still runs it through the invariance harness (k <= 16,
tables equal by construction) as the stated null cell: what "no sign
input" looks like to the detector.

## 8. What the battery proves, and what it does not

Each P-leg proves: at the printed window, the instance's conclusion
holds under the true read and fails under the swapped read with the
named witness -- the read is load-bearing. Each N-leg proves the
conclusion object is sign-independent. The planted legs prove both
detectors can fail on the inputs named. Nothing here re-proves,
extends, or moves the cited claims; nothing asserts uniformity over
all arguments or that swap-sensitivity decides anything beyond the
necessary-read criterion it operationalizes. The transport-status
guardrail is definitional: CONSUMING quantifies over reads at a
FIXED map, transport quantifies over maps at a fixed statement --
independent axes, and the per-instance typing on the claim page
(P1/P2 covariant pairs, P3 mixed, P4 one-sided) records where each
instance sits on both.
