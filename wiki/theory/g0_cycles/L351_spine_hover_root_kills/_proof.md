---
name: theory/g0_cycles/L351_spine_hover_root_kills/_proof
title: 'L351: proofs'
desc: |
  Proofs of L351: the mod-4 pin at a nontrivial cycle minimum,
  Theorem R3-1(b) with the ray table and the twin-mirror caveat, the
  master integer identity by affine expansion, the twin-flow
  decomposition and its 3n-1 recursion, and the S-bridge with the
  full-cycle closure form.
tags: []
sources: []
created: 2026-07-24T12:40:00Z
updated: 2026-10-07T20:42:09Z
---

# L351: proofs

***

Setting: the exact dynamics T(x) = (3x+1)/2^{v_2(3x+1)} on positive
odd integers. A pair orbit is (x_r, y_r) with both coordinates
iterating T; write v_x(r) = v_2(3 x_r + 1), A^x_r = sum_{i<r} v_x(i)
(A^y alike), and S_x(r) = sum_{i<r} 3^{r-1-i} 2^{A^x_i}. Unrolling T
gives the affine expansion, exact over Z:

    2^{A^x_r} x_r = 3^r x_0 + S_x(r).                          (E)

A spine-j hover cycle presents, at its minimum x_min, a root state
(x_min, k, N) with hover companion y_0 = 2^k x_min + N.

## 1. The mod-4 pin

**Lemma.** Any nontrivial cycle minimum satisfies
x_min == 3 (mod 4).

*Proof.* x_min is odd. If x_min == 1 (mod 4) then 3 x_min + 1 == 0
(mod 4), so v_2(3 x_min + 1) >= 2 and T(x_min) <= (3 x_min + 1)/4 <
x_min as soon as x_min > 1 — but T(x_min) lies on the cycle, at or
above the minimum. So x_min == 3 (mod 4) or x_min = 1 (the trivial
cycle). QED. The pin is unconditional: it is the +1's dyadics at the
minimum, nothing else.

## 2. Theorem R3-1(b): the anti-merge ray is dead

**Theorem.** At the minimum of any spine-j hover cycle, the
anti-merge root N = -(2^k + 1)/3 (k odd, so 3 | 2^k + 1) dies at
step 1 by minimality — no pinch, no floor, no transcendence.

*Proof.* y_0 = 2^k x_min + N is odd (2^k x_min even plus N odd) and

    3 y_0 + 1 = 3·2^k x_min - (2^k + 1) + 1 = 2^k (3 x_min - 1),

exactly. By the Lemma x_min == 3 (mod 4), so 3 x_min - 1 == 0
(mod 4): v_2(3 y_0 + 1) = k + v_2(3 x_min - 1) >= k + 2, and

    y_1 = T(y_0) = (3 x_min - 1)/2^{v_2(3 x_min - 1)}
        <= (3 x_min - 1)/4 < x_min.

A hover-cycle state below the spine minimum is a contradiction: the
root dies at its first step. QED.

**The ray table.** k = 1, 3, 5, 7 give N = -1, -3, -11, -43: the
kills (1,-1), (3,-3), (5,-11), (7,-43), ..., at every window — the
(1,-1) sliver analysis is the k = 1 line read off this table.

**Root-box distinguisher (rider).** 3N + 1 - 2^k = -2^{k+1}, so
v_2(3N + 1 - 2^k) = k + 1 exactly; within a root box N is the only
state with v_2(3N + 1 - 2^k) >= k + 1. The uniqueness clause is
conditional on a root box that no corpus page defines (the
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]] card, proof
and evidence define none; corrected 2026-10-07); the kill above
consumes none of it.

**Twin mirror (caveat, binding).** At an x_min == 1 (mod 4) minimum
the mirror root N = +(2^k + 1)/3 satisfies
3 y_0 - 1 = 2^k (3 x_min + 1) exactly: under the twin map
(3y - 1)/2^{v_2(3y-1)} the same argument gives
y_1' <= (3 x_min + 1)/4 < x_min — but only for x_min > 1. At
x_min = 1 the inequality fails exactly at the trivial twin cycle,
so the mirror transports the kill only for x_min > 1: no false twin
claim. The sign is consumed twice in R3-1(b): the pin comes from
the +1's dyadics at a minimum, and 3x - 1 == 0 (mod 4) is the
twin's arithmetic appearing inside the 3n+1 kill.

## 3. The master integer identity

Let N = y_0 - 2^k x_0, e_r = A^y_r - A^x_r - k, k_r = -e_r =
k + A^x_r - A^y_r, and N_r = y_r - 2^{k_r} x_r (the defect at
time r; in the regime e_r < 0, k_r > 0 and N_r is an integer).

**Theorem.** 2^{A^y_r} N_r = 3^r N + S_y(r) - 2^k S_x(r), exactly.

*Proof.* By (E) for both coordinates:

    2^{A^y_r} N_r = 2^{A^y_r} y_r - 2^{k + A^x_r} x_r
                  = (3^r y_0 + S_y(r)) - 2^k (3^r x_0 + S_x(r))
                  = 3^r N + S_y(r) - 2^k S_x(r).  QED.

The whole k-dependence of the defect transcript is one term: the
x-orbit's carry sum shifted up k bits. The identity holds in Z[1/2]
for every r; the regime e_r < 0 is where N_r reads as an integer
defect against the shifted spine.

## 4. The twin-flow decomposition

With ax_r = 3^r/2^{A^x_r}, bx_r = S_x(r)/2^{A^x_r} (the x-orbit's
affine constants), by_r = S_y(r)/2^{A^y_r}, and m-hat = N/2^k,
define the defect head

    mu_r = ax_r m-hat - bx_r
         = (3^r N/2^k - S_x(r)) / 2^{A^x_r},

a dyadic rational.

**Theorem.** N_r = 2^{k_r} mu_r + by_r exactly, and

    mu_{r+1} = (3 mu_r - 1)/2^{v_x(r)}.

*Proof.* For the split: 2^{k_r} mu_r = (3^r N - 2^k S_x(r))/2^{A^y_r}
(insert k_r = k + A^x_r - A^y_r), so 2^{k_r} mu_r + by_r =
(3^r N + S_y(r) - 2^k S_x(r))/2^{A^y_r} = N_r by sec 3. For the
recursion: S_x(r+1) = 3 S_x(r) + 2^{A^x_r} (peel the last term of
the sum), and A^x_{r+1} = A^x_r + v_x(r), so

    mu_{r+1} = (3^{r+1} N/2^k - 3 S_x(r) - 2^{A^x_r})
               / 2^{A^x_r + v_x(r)}
             = (3 mu_r - 1)/2^{v_x(r)}.  QED.

The defect head evolves by the **3n-1 map's affine form**, driven by
the x-orbit's own halving word v_x(r) = v_2(3 x_r + 1) — a
non-autonomous skew product, not the autonomous 3n-1 system. The +1
of the forward map IS the -1 of the defect flow. On the twin side
the mirror computation (both orbits under (3x-1)/2^v) flips both
signs: mu'_{r+1} = (3 mu'_r + 1)/2^{v'_x(r)} — so the merge and
anti-merge rays swap under the sign flip, exactly as the wall
requires.

## 5. The S-bridge

**Segment identity.** For any q-step segment of the exact dynamics
with halving-word sum A^x_q = p - k, set Delta_p = 2^p - 3^q. Then

    S_x(q) = x_0 Delta_p + 2^{p-k} (x_q - 2^k x_0),

by (E): S_x(q) = 2^{p-k} x_q - 3^q x_0, and the right side expands
to the same — pure algebra, no cycle input.

**Hover reading.** At the spine minimum take the segment to be the
first half-word — the run from x_min to the hover companion state
2^k x_min + N. Substituting x_q = 2^k x_0 + N with x_0 = x_min:

    S(first half-word) = x_min Delta + 2^{p'-k} N,

Delta at the half-word's cell. Hover is exactly the failure of the
half-word to solve the corner congruence S == x_min Delta
(mod 2^{p'-k}), with the miss quantified by N in units 2^{p'-k}.

**Closure form.** If the hover orbit closes in q' steps with word
sum A^y_{q'} = p' (y_{q'} = y_0), (E) for the y-orbit at r = q'
reads 2^{p'} y_0 = 3^{q'} y_0 + S_y(q'), so
S_y(q') = y_0 (2^{p'} - 3^{q'}); substituting y_0 = 2^k x_min + N
gives

    3^{q'} N + S_y(q') = 2^k x_min (2^{p'} - 3^{q'}) + 2^{p'} N,

the full-cycle corner congruence: modulo 2^{p'} the closure
constraint reads 3^{q'} N + S_y(q') == 2^k x_min (2^{p'} - 3^{q'}),
with the miss carried by N in units 2^{p'}. QED.

*Corrected 2026-10-07.* The display previously read
3^{q'} N + S_y(q') = x_min Delta 2^k with Delta undefined, derived
by consuming S_x(q') through the segment identity; with
Delta = 2^{p'} - 3^{q'} it omitted the term 2^{p'} N (trivial cycle,
k = 1, N = -1: -2 against 2). Sections 1 to 4 and the segment
identity and hover reading do not use it.
