---
name: theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_proof
desc: |
  Proof of L150 (faces-only pessimal exponent): backward odd-step
  algebra and the realization lemma, the exact 2-of-3 sterility
  phase rule, the three placements and termwise minimality of
  kill-smallest, the per-step Perron mass, monotonicity and
  uniqueness of theta*, the exact-bracket certificates, and the
  geometric-sum barrier with its quantifier spelled out.
tags: []
sources: []
created: 2026-07-23T21:20:00Z
updated: 2026-10-07T20:02:12Z
---

# theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_proof

***

Throughout, C is the charter map (C(n) = n/2 for even n, 3n + 1 for odd
n), alpha = log2 3, and a positive integer is *fertile* when 3 does not
divide it, *sterile* otherwise. All decided inequalities reduce to exact
integer comparisons.

## 1. Backward odd steps and the realization lemma

A *backward odd step* from an odd value w produces the odd values n with
3n + 1 = 2^k w for some k >= 1 (n reaches w by one tripling and k
halvings). Solving, n = (2^k w - 1)/3, which requires 2^k w == 1 (mod 3);
when that congruence holds, n is automatically odd (2^k w - 1 is odd, and
an odd multiple of 3 has an odd cofactor). Call such k the *admissible
shifts* at w.

**Lemma 1 (realization).** Let w be a fertile odd value. If w == 2
(mod 3) the admissible shifts are exactly the odd k, so the least is
k_0(w) = 1; if w == 1 (mod 3) they are exactly the even k, so
k_0(w) = 2. In particular every per-step shift menu is an arithmetic
progression of step 2 with least element 1 or 2, and no fertile odd
value has a shift menu starting at 4 or higher.

*Proof.* 2 == -1 (mod 3), so 2^k w == (-1)^k w (mod 3), and the
admissibility congruence (-1)^k w == 1 (mod 3) fixes the parity of k:
odd k for w == 2, even k for w == 1 (mod 3). Sterile w admit no k. QED

The inventory's ingredient (1) is the worst case of Lemma 1: it prices
every step with the menu {2, 4, 6, ...} (least element p = 2, the larger
of the two possible least elements; larger shifts mean smaller certified
predecessors, so this is the choice least favorable to counting).

## 2. The exact 2-of-3 sterility rule and the three placements

**Lemma 2 (sterility phase).** Fix a fertile odd w and list its
admissible shifts in increasing order, k, k + 2, k + 4, .... Writing
n_j = (2^(k + 2j) w - 1)/3 for the predecessor at the j-th menu
position, n_(j+1) == n_j + 1 (mod 3). Consequently, among any three
consecutive menu positions exactly one predecessor is sterile, and the
sterile positions form an arithmetic progression of step 3 in the menu
index.

*Proof.* n_(j+1) - n_j = (2^(k+2j)(4 - 1) w)/3 = 2^(k+2j) w, and
admissibility says exactly 2^(k+2j) w == 1 (mod 3). So the residues
n_j mod 3 cycle through all of Z/3 with period 3, hitting 0 once per
cycle. QED

This is the elementary face of the mod-9 fertility window of
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]
(its Lemma D territory): the inventory keeps only the count "2 of every
3 consecutive children are fertile" and discards WHERE the sterile child
sits. Under the worst-case menu {2, 4, 6, ...} (position j carries shift
2j), the three possible sterile phases give three *placements* --
kill-{2, 8, 14, ...}, kill-{4, 10, 16, ...}, kill-{6, 12, 18, ...} --
with surviving-shift generating functions (z marking one unit of shift)

f_1(z) = (z^4 + z^6)/(1 - z^6),
f_2(z) = (z^2 + z^6)/(1 - z^6),
f_3(z) = (z^2 + z^4)/(1 - z^6).

**Lemma 3 (kill-smallest is the termwise minimum).** For every
z in (0, 1), termwise per period of 6: z^4 + z^6 < z^2 + z^6
< z^2 + z^4, hence f_1(z) < f_2(z) < f_3(z). The kill-smallest
placement f = f_1 -- one sterile kill per triple, always the smallest
shift, which carries the largest term -- is the placement of minimal
surviving mass, i.e. the placement least favorable to counting.

*Proof.* z^4 < z^2 and z^6 < z^4 on (0, 1); compare the two surviving
terms of each period-6 block. QED

Ingredient (2) of the inventory is f = f_1.

## 3. The per-step mass and what it prices

Ingredient (3) counts by the upper face only: a depth-r word
(e_1, ..., e_r) of admissible shifts with total shift E = e_1 + ... +
e_r certifies its predecessor to lie below x exactly when
2^(E - r*alpha) v_0 <= x (the certified value of the word is
V = 2^E v_0 / 3^r, since 2^(r*alpha) = 3^r). The *pessimal-consistent
instance* is the word space of the fenced inventory itself: at every
step the full surviving menu S = {4, 6, 10, 12, 16, 18, ...} (the
kill-smallest survivors), values priced by V alone.

At counting dimension theta > 0, each word contributes
(x / V)^theta = (x / v_0)^theta * 3^(theta r) * 2^(-theta E) when
V <= x, and the per-step mass is by definition the one-step total

M(theta) = 3^theta * sum over e in S of 2^(-theta e)
= 3^theta f(z), z = 2^(-theta),

because sum over e in S of z^e = f_1(z) by the geometric series per
period. Equivalently, expanding 3^theta = 2^(theta alpha) termwise:
M(theta) = sum over e in S of 2^(theta (alpha - e)).

## 4. Claim (1): monotonicity, continuity, uniqueness

Every surviving shift satisfies e >= 4 > alpha = 1.58..., so each term
2^(theta (alpha - e)) of M is strictly decreasing in theta, and on any
half-line theta >= t_0 > 0 the terms are dominated by the summable
geometric tail 2^(t_0 (alpha - e)); M is therefore finite, continuous,
and strictly decreasing on (0, infinity). As theta -> 0+ the closed
form 3^theta (z^4 + z^6)/(1 - z^6) with z -> 1- diverges to +infinity;
as theta -> infinity it tends to 0. So M crosses 1 at exactly one
theta* in (0, infinity), PROVIDED it crosses at all -- which the sign
change of claim (2) certifies. QED (1)

## 5. Claims (2) and (3): the exact-bracket certificates

For rational theta = p/q the two transcendental placeholders in the
closed form are z = 2^(-p/q) and t = 3^(p/q). Both are bracketed by
exact rationals verified by q-th powering: z_lo < 2^(-p/q) < z_hi is
DECIDED by the integer comparisons z_lo^q * 2^p < 1 < z_hi^q * 2^p, and
t_lo < 3^(p/q) < t_hi by t_lo^q < 3^p < t_hi^q (decimal seeds only
propose the candidates; exact powering decides). The map
(t, z) -> t (z^4 + z^6)/(1 - z^6) is strictly increasing in each
placeholder separately on t > 0, 0 < z < 1 (positive numerator
increasing in z; 1/(1 - z^6) increasing in z), so

t_lo f(z_lo) < M(p/q) < t_hi f(z_hi)

with both ends exact rationals. Running this certificate (see
`evidence/main.py`; bracket width 6 * 10^-80) yields

- M(407/1024) > 1.0023 > 1 and M(51/128) < 0.9993 < 1, so by claim
  (1) the unique theta* lies in (407/1024, 51/128) -- claim (2);
- M(27/64) < 0.9293 < 1 and M(21/32) < 0.50022 < 0.5003 -- claim (3).

QED (2), (3)

## 6. Claim (4): the geometric-sum barrier

Fix theta with M(theta) < 1. On the pessimal-consistent instance, the
number N(x) of words (of any depth) whose certified value V lies below
x obeys, by Chernoff-style overcounting (each indicator [V <= x] is at
most (x/V)^theta),

N(x) <= sum over all words of (x / V)^theta
= (x / v_0)^theta * sum over r >= 0 of M(theta)^r
= (x / v_0)^theta / (1 - M(theta)),

since the depth-r words' total 3^(theta r) 2^(-theta E) mass is exactly
M(theta)^r (shifts are chosen independently per step, so the depth-r
generating function is the r-th power). The quantifier, spelled out: a
*faces-only floor at exponent beta* is a certificate, produced from the
fenced inventory's information alone, that N(x) >= c (x / v_0)^beta for
all sufficiently large x. The inventory cannot exclude the
pessimal-consistent instance (its information is exactly consistent
with it), and on that instance N(x) <= (x / v_0)^theta / (1 - M(theta))
for ALL x. For beta > theta the floor and the bound contradict at large
x; for beta <= theta they do not. Hence M(theta) < 1 bars faces-only
floors at every exponent STRICTLY ABOVE theta, and bars nothing at or
below it. With theta = 51/128 (claim (2)): no faces-only floor at any
exponent above 51/128. In particular 21/32-grade floors
(21/32 = 0.65625) and the class-certified 27/64 = 0.421875 (the
exponent of
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]) are
unreachable faces-only. QED (4)

## 7. The any-placement floor

By Lemma 3, M_i(theta) = 3^theta f_i(2^(-theta)) satisfies
M_1 < M_2 < M_3 pointwise. Every surviving shift of every placement is
>= 2 > alpha, so the section-4 argument applies verbatim to each M_i:
all three are continuous and strictly decreasing with unique critical
exponents theta*_i, and pointwise domination gives
theta*_1 < theta*_2 < theta*_3. Concretely, the evidence certifies the
exact lower bounds M_2(51/128) > 1.46 and M_3(51/128) > 1.73 (and
likewise > 1 at 27/64 and 21/32): both alternative placements are still
supercritical at the top of the bracket, so the bracketed theta* of the
kill-smallest placement is a FLOOR over the three placements of the
fence -- the pessimal reading of the statement's label. QED

## 8. Remark: why the placement label is part of the theorem

Lemma 3's labeling -- displayed f = kill-smallest = termwise minimum --
is proved rather than assumed because it was once disputed: an
intermediate correction read the triples as {4, 6, 8},
{10, 12, 14}, ... (a menu starting at 4, which Lemma 1 shows no fertile
odd value realizes), concluded the displayed f was the FRIENDLIEST
placement, and proposed a (z^6 + z^8)/(1 - z^6) successor for the
"true" pessimal floor. That recipe kills both 2 and 4 in the first
triple of the fence's actual menu -- two kills in one triple is not a
2-of-3 placement (Lemma 2 forces exactly one sterile child per
consecutive triple) -- and is struck for cause. The full walling is in
the
[[research/g2_divergence/b1/faces_only_pessimal_exponent_l150/doors/placement_relabel/_index|placement_relabel]]
door.
