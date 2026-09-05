---
name: theory/wall/wallb/d1/L226_blocked_corner_read/_proof
desc: |
  Proof of L226: chain identities and both numerators by direct
  computation; the Phi transport and the exact undercut gap; the
  blocked read from the isomorphism's range; the germ coordinates
  and the staircase; the W2(i) back-propagation identity; the
  strictly negative span response; and the two lane fences
  (Lemma P, VR1) with their reasons.
tags: []
sources: []
created: 2026-07-24T02:00:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/wallb/d1/L226_blocked_corner_read/_proof

[[theory/wall/wallb/d1/L226_blocked_corner_read/_index|..]]

***

Chains are INTO-1 odd chains in orbit order: 3 v_i + c = 2^(e_i)
v_(i+1) with e_i = v_2(3 v_i + c) exact, v_r = 1. Telescoping the
relation gives the margin identity 3^r v_0 + c nu = 2^E with
nu = sum_(i<r) 3^(r-1-i) 2^(s_i), s_i = e_0 + ... + e_(i-1): nu
depends on every letter EXCEPT the last (e_(r-1) enters only
E = sum e_i). That last-letter independence is the engine of the
whole row.

## 1. The three chains

**Source (c = -1).** v_0 = (2^(2t+5) + 1)/3 is integral (2^odd == 2
mod 3) and odd. 3 v_0 - 1 = 2^(2t+5), so the first letter is 2t+5
exactly and v_1 = 1; the 1-loop letter is v_2(3·1 - 1) = 1, giving
word (2t+5, 1, 1, 1) at r = 4, class (4, 2t+8). The numerator:
nu = 27·2^0 + 9·2^(2t+5) + 3·2^(2t+6) + 2^(2t+7)
= 27 + (288 + 192 + 128)·2^(2t) = 27 + 608·2^(2t).

**Partner (c = +1).** Built backward from v_4 = 1 with letters
(26, 8, 1): v_3 = (2^26 - 1)/3 = 22369621, v_2 = (2^8 v_3 - 1)/3 =
1908874325, v_1 = (2 v_2 - 1)/3 = 1272582883 — a t-uniform fixed
tail. Since v_1 == 1 (mod 3), v_0 = (2^(2t) v_1 - 1)/3 is integral
and odd for EVERY t, and 3 v_0 + 1 = 2^(2t) v_1 with v_1 odd gives
first letter exactly 2t: word (2t, 1, 8, 26), class (4, 2t+35),
realized at every t. The numerator: nu* = 27 + (9 + 6 + 512)·2^(2t)
= 27 + 527·2^(2t).

**Phi-image of the source.** The shift isomorphism adds 3^(r-1) = 27
to the last letter: word (2t+5, 1, 1, 28), numerator UNCHANGED (nu
never reads the last letter), E raised by 27 to 2t+35 — the
partner's class. The image is a genuine c = +1 chain: its head
u_0 = (2^(2t+35) - nu)/81 is integral and the forward relation
reproduces the image word letter-exactly (machine-checked at every
replayed t).

## 2. Undercut and the blocked read

nu - nu* = (608 - 527)·2^(2t) = 81·2^(2t) = 3^4 2^(2t) exactly, and
since 81 is odd, v_2(nu - nu*) = 2t: the two +1-class numerators
agree to 2-adic depth exactly 2t and the partner sits STRICTLY BELOW
the Phi-transported source. So the +1 class's minimum among these
chains is attained by a chain that is not a Phi-image: per-residue
minima do not transport along Phi.

"Blocked" is a range statement, not a realizability statement: Phi
adds 27 to the last letter and chain letters are >= 1, so a chain is
a Phi-image iff its last letter is >= 28. The partner's last letter
is 26 <= 27 — no preimage exists — while the partner itself is
exhibited as a chain. C2'a bookkeeping (nu == c 2^E mod 81) holds on
all three chains, checked as the consumed invariant it is.

## 3. What R_A1 sees

**Germ shallowness.** v_0 + 1 = (2^(2t+5) + 4)/3 = 4(2^(2t+3) + 1)/3
with odd cofactor, so v_2(v_0 + 1) = 2; v_0 - 1 = 2(2^(2t+4) - 1)/3
with odd cofactor, so v_2(v_0 - 1) = 1 — both shallow, uniformly in
t. The family's depth is at the MIRROR germ: v_2(3 v_0 - 1) = 2t+5.
R_A1's channel is v_2(· + 1) along the forward T-orbit; the family
parameter never appears there.

**The staircase.** T(v_0) = (3 v_0 + 1)/2 = 2^(2t+4) + 1, and the
odd points of the T-orbit are x_j = 3^j 2^(2t+4-2j) + 1 for
j = 0..t+1: each odd step is 4 x_(j+1) = 3 x_j + 1 (one T-step plus
one halving — v_2(3 x_j + 1) = 2 exactly while the exponent stays
>= 2). Every staircase point has x_j + 1 = 2(3^j 2^(2t+3-2j) + 1)
with odd cofactor: v_2(x_j + 1) = 1. So the span is GERM-QUIET —
presents 3 v_2(x + 1) are 6 at v_0 and 3 on the staircase — and the
orbit loses value at ratio 3/4 per odd step.

**Back-propagation only (the W2(i) identity).** On a germ-quiet span
the running maximum in D3's definition is never set by span data
beyond the head: unwinding D3(x) = max(3 v_2(x+1), D3(T x) - 2) down
the span from v_0 to the last staircase odd value (bottom =
4·3^(t+1) + 1, at T-index jend) gives
D3(v_0) = max(6, D3(bottom) - 2 jend) exactly: the head's own
present (6) against the discounted continuation, nothing in between.
The identity is machine-checked at every replayed t with the
certified evaluator on both sides. This is where the row's honest
repair lives: a first draft claimed D3 = O(1) on the whole orbit
window, which is FALSE as a window statement — D3(v_0) is hostage to
the continuation through the second branch, and the machine refuted
the draft — while the span-structural statement (back-propagation
only, the exact identity) is true and is what the row asserts.

**Span response.** From v_0 to bottom the value collapses from
~2^(2t+3) to ~3^(t+1) while Delta D3 = D3(bottom) - D3(v_0) is
bounded by the identity; the response 24 Delta log2 x + 5 Delta D3
is strictly negative at every replayed t (exact integer comparison
bottom^24 2^(5 D3(bottom)) < v_0^24 2^(5 D3(v_0))). R_A1 prices the
family span as the descent it is; the family neither funds nor
threatens the candidate — it is INVISIBLE to the germ(-1) channel,
and its structure lives in coordinates (first-letter arrival depth,
last-letter parity) that R_A1 never reads.

## 4. The two fences

**Lemma P (sign-decoder exclusion).** On INTO-1-anchored data the
last letter's parity decodes the sign c (here: e_3 = 1 odd at
c = -1; 26 and 28 even at c = +1). Any functional reading
e_(r-1) mod 2 therefore reproduces sign information by definition —
bookkeeping of the anchoring, not discovered content (the same
verdict class as C2'a on mu-variance). Binding consequence for the
lane: every sigma-variance leg must exclude the last-letter-parity
channel or control it explicitly on the row.

**VR1 (the two-numerator test).** Any residue-conditioned floor
built on this lane meets this family before investment: evaluate
BOTH numerators — the realized-min 608-form and the blocked-undercut
527-form — and state which one the floor's reading returns per
residue class. Because the undercut is exact and holds at every t, a
floor that silently returns the Phi-transported form is refuted by
the family at every t; the test converts that failure mode from a
latent error into a stated check.

No minimality is claimed anywhere: whether these chains are the true
per-residue minima is the source row's terrain (enumerated at t <= 3
and congruence-certified there), cited as theirs.
