---
name: theory/g2_divergence/c1/L133_boundary_consumption_transitions/_proof
title: Proof of L133 (boundary consumption transitions)
desc: |
  Proof of L133 (boundary consumption transitions): the four
  pullback identities of (a) as integer equivalences through
  v = (2^m u - 1)/3; the two-value scale bracket by the 2^m u >= 4
  estimate; the determination theorem (b) coordinate by coordinate
  from the affine bits; the g-generation filtration growth by
  induction on the pullback (with the transition-stability
  conjecture kept explicitly open); and the fresh coarsening census
  (c) with its straggler anatomy.
tags: []
sources: []
created: 2026-07-23T20:52:12Z
updated: 2026-07-23T20:52:12Z
---

# Proof of L133 (boundary consumption transitions)

***

Everything below is exact integer arithmetic; `frac` and `log_2`
appear only as names for integer cut conditions. Statement and
notation as on the claim index; C is the charter map (n/2 on evens,
3n + 1 on odds).

## Setting

Fix x >= 2 and N = 3x + 1. For an odd unit u (3 not dividing u),
eps(u) = 2 if u == 1 (mod 3) and 1 otherwise, and the odd
preimage-children of u are v_t = (2^(eps + 2t) u - 1)/3 for t >= 0:
2^m u == 1 (mod 3) exactly when m has the parity selected by eps, so
these v_t are integers, they are the odd numbers whose C-orbit
reaches u by one odd step followed by halvings, and consecutive
children satisfy the rotation

    v_{t+1} = (2^(m+2) u - 1)/3 = (4 (2^m u - 1) + 3)/3 = 4 v_t + 1.

Membership below the cap is the integer equivalence

    v_t <= x  <=>  3 v_t <= 3x  <=>  2^m u - 1 <= N - 1
              <=>  2^m u <= N,                                   (M)

with m = eps + 2t throughout. For odd w <= x the scale is
K(w) = max{k >= 0 : 2^k w <= N} (well defined; k = 0 qualifies), so

    2^K(w) w <= N < 2^(K(w)+1) w.                                (S)

For odd units u <= x, T(u) = #{t >= 0 : 2^(eps+2t) u <= N} by (M);
when T >= 1 the window occupies t = 0 .. T-1 and its top satisfies
eps + 2(T-1) <= K < eps + 2T, giving the kappa identity

    K = eps + 2(T - 1) + kappa,   kappa in {0, 1}:               (k)

kappa is the parity-position of the window top below the scale
ceiling. Conversely (K, eps) determine T and kappa: T = floor((K -
eps)/2) + 1 and kappa = K - eps - 2(T - 1) when K >= eps, and T = 0
when K < eps.

**Phase cuts.** frac(w) = log_2(N/w) - K(w) in [0, 1). For b >= 1
write f_b = floor(b log_2 3) and c_b = f_b + 1 = ceil(b log_2 3)
(3^b is never a power of 2). The pure-lattice cuts at depth b are

    frac(w) >= frac(+b log_2 3)  <=>  3^b 2^K(w) w <= 2^(f_b) N,
    frac(w) >= frac(-b log_2 3)  <=>  2^(K(w)+c_b) w <= 3^b N,

each an exact integer comparison (unfold frac and clear
denominators). B_d(w) is the cell of w in the partition of [0, 1) by
the finitely many cut points {frac(+-b log_2 3) : b <= d};
equivalently, the vector of the 2d cut bits. B_1 is the two bits

    2^(K(w)+2) w <= 3N      (frac(w) >= 2 - log_2 3),
    3 2^K(w) w <= 2N        (frac(w) >= log_2 3 - 1).

**The transition.** The h = 1 transition sends u to the multiset of
its children's one-level data: for unit children (v_t mod 9,
K - K(v_t), T(v_t) mod 3, kappa(v_t), B_1(v_t), eps(v_t)) with a
marker in place of kappa when T(v_t) = 0, and for sterile children
(v_t == 0 (mod 3)) the pair (v_t mod 9, K - K(v_t)). Sterile
children never branch: no 2^k v - 1 is divisible by 3 when 3 | v,
so the backward tree above a 3-multiple is its pure dyadic ray
(this is the sterility structure of L55, re-derived in the one line
just given).

## (a) Pullback identities: every child datum is affine

Fix a window slot t, m = eps + 2t, v = v_t = (2^m u - 1)/3.

**(a1) Membership** is (M): v <= x <=> 2^m u <= N.

**(a2) Child scale.** For every j >= 0,

    2^j v <= N  <=>  2^j (2^m u - 1) <= 3N
                <=>  2^(j+m) u <= 3N + 2^j,                      (*2)

so K(v) = max{j : 2^(j+m) u <= 3N + 2^j}. I claim K(v) is K - m + 1
or K - m + 2, decided by one affine bit. First, 2^m u >= 4 always:
if u = 1 then eps = 2 so m >= 2, and otherwise u >= 5 and m >= 1.

Lower value: j = K - m + 1 satisfies (*2), since 2^(K+1) u <= 2N <
3N + 2^j by (S). Upper exclusion: j = K - m + 3 violates (*2): from
2^m u >= 4, the additive term obeys 2^j = 2^(K+3) u / (2^m u) <=
2^(K+1) u, so 3N + 2^j < 6 2^K u + 2 2^K u = 2^(K+3) u = 2^(j+m) u,
using N < 2^(K+1) u from (S). (K(v) >= 0 also holds directly since
v <= x.) Hence K(v) in {K - m + 1, K - m + 2}, and which one is the
single affine comparison at j = K - m + 2:

    2^(K+2) u <= 3N + 2^(K+2-m),                                 (*sel)

an instance of p 2^i u <= 3^b N + c 2^j with p = c = 1, b = 1 (note
K + 2 - m >= 2 since m <= K - kappa <= K by (k)). The pure-lattice
cut here would be 2^(K+2) u <= 3N; the additive term 2^(K+2-m) that
shifts it is exactly the -1 of v = (2^m u - 1)/3, scaled by the
factor 2^(K+2-m) the comparison was multiplied by -- the inverse
map's additive constant made visible as an off-lattice correction.

**(a3) Child phase cuts.** The two B_1(v) bits, written on v with
K_v = K(v), pull back through 3v = 2^m u - 1:

    2^(K_v+2) v <= 3N  <=>  2^(K_v+2) (2^m u - 1) <= 9N
                       <=>  2^(K_v+m+2) u <= 9N + 2^(K_v+2),
    3 2^(K_v) v <= 2N  <=>  2^(K_v) (2^m u - 1) <= 2N
                       <=>  3 2^(K_v+m) u <= 6N + 3 2^(K_v)

(the first line's final form has the shape p 2^i u <= 3^b N + c 2^j
with p = 1, b = 2, c = 1; the second line's final form is a correct
equivalence as displayed, and its shape-form with p = 3, b = 1, c = 3
is the halved display 3 2^(K_v+m-1) u <= 3N + 3 2^(K_v-1), valid for
K_v >= 1 -- at K_v = 0 that bit is constant-true, m <= K making
2^(m-1) u <= N automatic, so the affine claim is unharmed). Both are
affine cuts with b <= 2 and p, c in {1, 3}, again with the additive
term produced by the -1.

**(a4) Child class and window data.** v_0 = (2^eps u - 1)/3, and
2^eps u - 1 mod 27 is determined by u mod 27 (eps is determined by
u mod 3); since 3 | 2^eps u - 1, division by 3 turns that mod-27
datum into v_0 mod 9. The rotation v_{t+1} = 4 v_t + 1 then gives
every v_t mod 9 from v_0 mod 9. In particular sterility (v_t == 0
mod 3) and eps(v_t) (from v_t mod 3) are determined by u mod 27 and
t. Finally T(v_t) and kappa(v_t) are determined by (K(v_t),
eps(v_t)) through the kappa identity (k) and its converse, including
the T(v_t) = 0 case.

Summary: every coordinate of every child's datum is decided by
u mod 27, (T, kappa), and finitely many affine comparisons

    p 2^i u <= 3^b N + c 2^j,   p, c in {1, 3},  b <= 2.         (*)

## (b) One-generation determination by sigma_1

Define sigma_1(u, x) = (u mod 27, T, kappa, A), where A carries, for
each t = 0 .. T-1, the selector bit of (*sel) and the two pulled-back
B_1 bits of (a3) -- 3T affine bits, finitely many on each (T, kappa)
stratum.

**Theorem (clause (b)).** sigma_1(u, x) determines the transition's
exact child multiset, for every odd unit u <= x and every x >= 2.

*Proof.* eps is determined by u mod 3 (contained in u mod 27), hence
K = eps + 2(T - 1) + kappa by (k). For each t: the class column
v_t mod 9 -- hence sterility and eps(v_t) -- by (a4); the child scale
K(v_t) = K - m + 1 plus the selector bit, by (a2), hence the drop
K - K(v_t); T(v_t) and kappa(v_t) from (K(v_t), eps(v_t)) by (a4);
and B_1(v_t) directly as the two pulled-back bits of (a3). Sterile
children contribute (v_t mod 9, K - K(v_t)), both already determined.
Every step is one of the displayed integer equivalences. QED.

Note the cross-range strength: sigma_1 contains neither x nor u, yet
the child multiset (whose scale entries are DROPS, not absolute
scales) is the same for any two nodes with equal sigma_1, in equal or
different ranges x. The census below exercises exactly this.

## Filtration growth: derived direction and the conjecture

Pull a general cut (*) back one generation through a child
v = (2^m u - 1)/3 of u:

    p 2^i v <= 3^b N + c 2^j
      <=>  p 2^i (2^m u - 1) <= 3^(b+1) N + 3c 2^j
      <=>  p 2^(i+m) u <= 3^(b+1) N + 3c 2^j + p 2^i.

One generation of pullback multiplies the 3-power coefficient by 3
and adjoins one new additive term (the incoming -1). By induction,
the cuts needed to decide generation-g data from u carry coefficient
3^(b+g) and g additive terms; the resulting affine filtration Phi_g
is finite for every g (finitely many children per window, three bits
per child per generation) and strictly grows. The class leg grows in
lockstep: deciding generation-g classes mod 9 needs u mod 3^(g+2) by
(a4) applied g times. Both legs are the SAME 3-power tower, acting
3-adically on classes and archimedean-affinely on scales.

**What is derived vs conjectured.** The computation above shows
Phi_(g+1) SUFFICES for generation-(g+1) data. It does NOT show that
Phi_g fails -- that no fixed truncation of the filtration is
transition-stable is a CONJECTURE (the claim's named open item),
supported but not proved by the measured pure-lattice failures of
(c).

## (c) The coarsening ladder: fresh census

All counts re-derived by this page's own harness
(`evidence/main.py`, exact integer arithmetic, exhaustive over every
odd unit 5 <= u <= x with T >= 1, for x in {10^6, 10^6 + 1234,
2 10^6 + 1}; 1,167,024 nodes; states are keyed jointly across the
three ranges, so cross-range collisions are visible):

- **T1, the bounded design state** (u mod 9, T mod 3, one depth-1
  phase bit): 36 states realized, ALL 36 collide -- same state, two
  nodes, different child multisets. Witness pairs include (19, 37),
  (29, 47), (23, 59) at x = 10^6. Enriching one class level alone
  (u mod 27, T mod 3, same bit) still collides at all 108 realized
  states.
- **T5, the affine-adjacent state** (u mod 27, T, kappa, B_2): 1251
  states realized, exactly 10 collide. The stragglers' (u mod 27, T,
  kappa) groups are (1,1,0), (1,3,1), (1,4,0), (2,2,1), (5,3,0),
  (5,3,1), (5,7,0), (8,4,1), (19,1,0), (22,7,0).
- **T6, the one-level-coarser control** (u mod 9, T, kappa, B_1):
  257 of 288 realized states collide. One class level is genuinely
  consumed per generation (T6 vs T5), matching the theorem's
  mod 27 -> mod 9 shape.
- **P1, lattice-depth persistence:** replacing B_2 by the full
  pure-lattice bucket at depths b <= 3, 4, 5 leaves the SAME 10
  colliding states at each depth: identical groups and witness
  pairs, no decay. One internal-signature nuance: at b <= 3 the
  group (5, 7, 0) carries a third colliding signature (member
  u = 599 at x = 2 10^6 + 1) that separates at b >= 4.
- **P2, anatomy:** across all 10 collisions, every differing child
  coordinate is a bucket B_1', a scale drop, or window data -- ZERO
  differences in class coordinates. Witness pairs include u = 103
  (x = 10^6) vs u = 211 (x = 2 10^6 + 1); u = 275 at x = 10^6 vs the
  SAME u at x = 10^6 + 1234 (a pure-phase straggler); u = 70313 vs
  u = 70367 (x = 10^6), differing in the scale drop of a sterile
  child.
- **sigma_1 exactness check:** keyed by sigma_1, the same census has
  ZERO collisions across all 803 realized sigma_1 states -- the
  theorem (b), exercised cross-range.

The stragglers are not finer-lattice cases (P1): by (a) they
straddle affine cuts (*), and the additive 2^j term of (*) is
off-lattice -- no partition of the phase circle by 3-power cuts
expresses it. This is the exact mechanism behind the failure of
bounded summaries: the missing datum is not a point on the log_2 3
circle but the integer u's position against an x-scaled affine cut
family -- value-pinned data.

## Sign mirror (scope note)

All of (a)-(c) is +1-side: children (2^m u - 1)/3. The mirror
algebra replaces the -1 by +1 in the numerator, flipping the sign of
every additive term in (*) (cuts p 2^i u <= 3^b N - c 2^j). Nothing
is claimed for the mirror beyond this one-line transcription; no
mirror derivation or run was performed.
