---
name: theory/g0_cycles/L117_rotation_identity_catalog/_proof
title: Proof of L117 (rotation identity catalog)
desc: |
  Proof of L117: the six identities (R1)-(R6) derived from the
  circuit map alone, and the part-(B) re-aim argued from the
  catalog's word-universality, the tower witness, and the printed
  [SdW] Lemma 12 input.
tags: []
sources: []
created: 2026-07-23T16:36:51Z
updated: 2026-07-23T16:36:51Z
---

# Proof of L117 (rotation identity catalog)

***

Map convention: the shortcut map T (odd step (3x + 1)/2, even step
x/2). Fix a cyclic parity word of period n with K >= 1 odd letters,
and let y_1, ..., y_K be the odd elements, in cyclic order, of a
T-cycle carrying that word -- an integer cycle, or the forced
rational solution the word determines (the unique rational fixed
point of the word's affine composite; its T-orbit repeats the word).
Let g_j >= 1 be the number of T-steps from odd position j to odd
position j + 1 (indices cyclic, sum_j g_j = n), D := 2^n - 3^K, and
rho^(j) := y_j D.

Between consecutive odd positions the orbit takes one odd step and
then g_j - 1 even steps, so the circuit map is

y_{j+1} = (3 y_j + 1) / 2^{g_j}.  (*)

The rho^(j) are integers: composing (*) around the cycle from
position j gives y_j = (3^K y_j + rho_j) / 2^n with rho_j the
integer affine constant of the word rotated to start at position j
(a sum of terms 3^{K-i} 2^{G_{i-1}} over the rotated gap partial
sums G_i); solving, y_j (2^n - 3^K) = rho_j, i.e. rho^(j) = y_j D is
that integer. In min-rotation coordinates,
rho^(1) = sum_{i=1}^{K} 3^{K-i} 2^{G_{i-1}} with G_0 = 0,
G_i = g_1 + ... + g_i.

## (R1) Rotation action

Multiply (*) by D: rho^(j+1) = (3 rho^(j) + D) / 2^{g_j}. Since D is
odd, 2 is invertible mod D, so rho^(j+1) == 3 * 2^{-g_j} rho^(j)
(mod D). Composing around the cycle multiplies by
3^K 2^{-n} == 1 (mod D) -- consistent exactly because
2^n == 3^K (mod D). The orbit {rho^(j) mod D} is thus a
multiplicative <2,3>-orbit mod D. **Divisibility propagation:** if
D | rho^(j) for one j, then from rho^(j+1) = (3 rho^(j) + D)/2^{g_j}
and invertibility of 2^{g_j} mod the odd D, D | rho^(j+1); iterating
(and running the loop backwards, which is division by the invertible
3 * 2^{-g_j}) propagates D | rho^(j') to every j'. One divisibility
condition, not K.

## (R2) Product identity

From (*), 3 y_j + 1 = 2^{g_j} y_{j+1}. Multiply over j = 1..K: the
right side telescopes cyclically to 2^{sum g_j} prod y_j =
2^n prod y_j, so prod_j (3 y_j + 1) = 2^n prod_j y_j. Scaling by D^K
(each factor 3 y_j + 1 = (3 rho^(j) + D)/D and y_j = rho^(j)/D)
gives prod_j (3 rho^(j) + D) = 2^n prod_j rho^(j).

## (R3) Polynomial form

Let P(X) := prod_j (X - y_j) (in Z[X] for integer cycles, Q[X] in
general). Then P(0) = (-1)^K e_K and
P(-1/3) = prod_j (-1/3 - y_j) = (-1)^K 3^{-K} prod_j (3 y_j + 1),
so 3^K P(-1/3) = (-1)^K prod_j (3 y_j + 1) and
2^n P(0) = (-1)^K 2^n prod_j y_j; by (R2)'s y-form the two are
equal: 3^K P(-1/3) = 2^n P(0). (Up to standard sign/normalization
conventions this is the resultant of P with 3X + 1; no convention is
fixed here.)

## (R4) Elementary-symmetric relation

With e_t := e_t(y_1, ..., y_K), e_0 = 1, expand
prod_j (1 + 3 y_j) = sum_{t=0}^{K} 3^t e_t. By (R2)'s y-form this
equals 2^n e_K, so sum_{t=0}^{K-1} 3^t e_t = (2^n - 3^K) e_K =
D e_K: one exact linear relation on the coefficient vector of P,
with coefficient 3^t on e_t and D on e_K.

## (R5) Margin as a coefficient ratio

Assume all y_j > 0 (in particular every positive integer cycle).
From (R2)'s y-form, prod_j (1 + 1/(3 y_j)) = 2^n / 3^K, and taking
logarithms, Lambda := n ln 2 - K ln 3 = sum_j ln(1 + t_j) with
t_j := 1/(3 y_j) > 0. The elementary bounds t - t^2/2 <= ln(1 + t)
<= t for t >= 0 (integrate 1 - s <= 1/(1+s) <= 1 over [0, t]) sum to

p_1/3 - p_2/18 <= Lambda <= p_1/3,

where p_1 := sum_j 1/y_j and p_2 := sum_j 1/y_j^2. Newton's identity
for the top coefficients gives p_1 = e_{K-1}/e_K, and p_2 <= p_1^2
termwise, so |3 Lambda - e_{K-1}/e_K| <= p_2/6 <=
(e_{K-1}/e_K)^2 / 6. The Baker/Rhin object Lambda is, to second
order, the ratio of the two top coefficients of P.

## (R6) Scaling; sign uniformity

e_t(rho^(1), ..., rho^(K)) = e_t(D y_1, ..., D y_K) = D^t e_t(y) --
each degree-t monomial scales by D^t. Nothing in the derivations of
(R1)-(R4), (R6) used a sign: they hold verbatim when D < 0 (the
negative-side integer T-cycles through -1, -5, and -17), with the
same formulas. (R5) used y_j > 0 and is stated for the positive side
only.

## Part (B): the re-aim

The SdW/Hercher ceiling line (see
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116]] for the anatomy)
applies its linear-forms-in-logarithms input exactly once, to the
single form Lambda = n ln 2 - K ln 3. The inputs of that
application -- the algebraic numbers 2 and 3 and the integer
coefficients n, K -- have heights independent of the circuit count
m; the printed bound ([SdW] Lemma 12) depends on K alone. So an
"apply the linear-forms input once to an m-independent object"
program is already the status quo: the exponential-in-m character of
the ceiling family enters on the other side of the crossing, the
real-admissible profile family that L116 Part (A) isolates.

The catalog cannot substitute for a profile constraint: (R1)-(R4),
(R6) hold for the forced rational solution of every parity word
(word-universality is exactly how they were derived -- nothing used
integrality), so they are blind to the minima profile; the evidence
witnesses this on tower-shaped words whose solutions ascend
geometrically. Hence any exclusion through this algebra must either
constrain realizable profiles or replace the polynomial-type margin
lower bound with an m-aware one, and the integer content available
to it is exactly: the one propagating divisibility D | rho^(1) of
(R1), the 2-adic run conditions, and positional structure of rho.

Finally, the rotations y_1, ..., y_K are dynamical images of one
another, not algebraic conjugates over any number field: P(X) does
not factor through a norm form, and resultants over the orbit
collapse to (R2)/(R3), whose content is already the product
identity. A genuinely new algebraic object would need the rotations
to become conjugates of a single algebraic quantity in some other
structure -- a functional equation -- which no construction here
provides. QED (A); (B) as argued from (A), the profile-blindness
witness, and the printed [SdW] Lemma 12 input.
