---
name: theory/g2_divergence/kl/L102_kl_profile_transport/_proof
title: Proof of L102 (KL-profile transport and the exponent-complete wall)
desc: |
  Proof of L102: exact affine bounds for phi_G and phi_F; conjugacy
  carries predecessor sets exactly with other-track exclusion; the
  self-contained counting-transport lemma (injective pushforward on
  the main range, gap-range absorbed by the root itself); the
  theorem with per-track ratio floors incl. small-q cases; profile
  domination, the exponent-complete wall, and the conditional 27/64
  instance with exact constant brackets.
tags: []
sources: []
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T20:37:28Z
---

# Proof of L102 (KL-profile transport and the exponent-complete wall)

***

Kind guard: every statement below is about COUNTING FLOORS and about
PROOFS consuming them, never about the truth of any convergence
statement for the genuine map.

## Setting

Genuine system: the charter map C(n) = n/2 (n even), 3n + 1 (n odd),
and its shortcut form T. Fix throughout a map form F0 in {C, T} on Z+.
For q in Z+ and real x >= q the backward count is

    P^F0_q(x) := #{n <= x : F0^k(n) = q for some k >= 0}.

(k = 0 is allowed: q counts itself, so P^F0_q(x) >= 1 whenever x >= q.)

**Uniform-theta floor.** For theta in (0, 1], c in (0, 1], and a set U
of roots, (F0, U) satisfies KL(theta, c) if P^F0_q(x) >= c (x/q)^theta
for every q in U and every real x >= q (threshold K = 1).

**Witness family (L49, hardened variant S_W(m), m >= 3).** Z+ is
partitioned into two forward-invariant tracks U_G, U_F, each carrying a
conjugated copy of the genuine dynamics via explicit strictly
increasing bijections (order isomorphisms) phi_G: Z+ -> U_G,
phi_F: Z+ -> U_F:

    phi_G(2j - 1) = 4m(j - 1) + 1,   phi_G(2j) = 4m(j - 1) + 2;
    phi_F(n) = 4mQ + i + 2   for n = (4m - 2)Q + i, i in [1, 4m - 2].

The witness dynamics on each track is the phi-conjugate of the genuine
shortcut map (L49); for any map form F0 define the track's
F0-PRESENTATION as the conjugate F_W := phi o F0 o phi^(-1) on the
track (phi = phi_G or phi_F). For F0 = T this IS the witness map of
L49; for F0 = C it is the C-presentation of the same conjugated copy.
No compatibility between the two presentations is used anywhere below:
each is transported separately, so the C-vs-shortcut translation layer
is never consumed.

**Exact affine bounds.** For all n >= 1:

    (G) phi_G(n) = 2mn - (2m - 1) (n odd),  2mn - (4m - 2) (n even);
        hence 2m(n - 2) + 2 <= phi_G(n) < 2mn.
    (F) phi_F(n) = lam n + (2 - i/(2m - 1)),  lam := 2m/(2m - 1),
        with offset in [0, 2); hence
        lam n <= phi_F(n) < lam n + 2 <= (lam + 2) n.

*Proof of (G).* Substitute n = 2j - 1 resp. n = 2j into the definition
and collect: phi_G(2j - 1) = 4m(j - 1) + 1 = 2m(2j - 1) - (2m - 1) and
phi_G(2j) = 4m(j - 1) + 2 = 2m(2j) - (4m - 2). The two exact forms
differ from 2mn by -(2m - 1) resp. -(4m - 2), both within
[-(4m - 2), -(2m - 1)], and 2mn - (4m - 2) = 2m(n - 2) + 2. QED

*Proof of (F).* n = (4m - 2)Q + i gives lam n = 4mQ + i lam =
4mQ + i + i/(2m - 1), so phi_F(n) - lam n = 2 - i/(2m - 1), which is
2 - 1/(2m - 1) in (0, 2) at i = 1, decreasing to exactly 0 at
i = 4m - 2; and
lam n + 2 <= (lam + 2) n iff 2 <= 2n, true for n >= 1. QED

## Part 1: conjugacy carries predecessor sets exactly

**Claim.** Fix a track (U, phi) in {(U_G, phi_G), (U_F, phi_F)}, a map
form F0, and any q in Z+. Then, for the witness system's
F0-presentation,

    Pred_W(phi(q)) = phi( Pred_F0(q) ),

where Pred denotes the full backward orbit set (all n with some iterate
hitting the root).

*Proof.* Within the track, F_W = phi o F0 o phi^(-1) gives
F_W^k(phi(n)) = phi(F0^k(n)) for all k >= 0, so phi(n) descends to
phi(q) within the track iff n descends to q: phi(Pred_F0(q)) is
contained in Pred_W(phi(q)), and conversely any TRACK point of
Pred_W(phi(q)) is phi(n) with n in Pred_F0(q). Points of the OTHER
track never enter: both tracks are forward-invariant under the witness
dynamics in every presentation (the presentations act track-wise by
definition, including on the F-track's planted cycle), so no point of
the other track reaches phi(q). QED

## Part 2: counting transport (self-contained)

**Lemma.** Let phi: Z+ -> Z+ be strictly increasing with phi(n) <= A n
for all n >= 1 (A >= 1 rational). Let P be a subset of Z+ containing q,
and suppose #(P cap [1, y]) >= c (y/q)^theta for all real y >= q, with
c in (0, 1], theta in (0, 1]. Put rho := phi(q). Then

    #(phi(P) cap [1, x]) >= c (rho/(Aq))^theta (x/rho)^theta
    for ALL real x >= rho.

*Proof.* Main range x >= Aq: if n <= x/A then phi(n) <= An <= x, so phi
maps P cap [1, x/A] injectively into phi(P) cap [1, x], and

    #(phi(P) cap [1, x]) >= #(P cap [1, x/A]) >= c (x/(Aq))^theta
                         = c (rho/(Aq))^theta (x/rho)^theta,

the middle step because x/A >= q. Gap range rho <= x < Aq (empty unless
rho < Aq): here q in P gives rho = phi(q) in phi(P) cap [1, x], so the
left side is >= 1, while

    c (rho/(Aq))^theta (x/rho)^theta
      < c (rho/(Aq))^theta (Aq/rho)^theta = c <= 1.   QED

Remark (entailment hygiene). A map-agnostic statement of this genre
exists under a distortion hypothesis (L53); the ten-line proof above is
included so that nothing here load-bears on it, and because the
gap-range trick -- absorbing the K = 1 threshold using q in P -- is
needed in exactly this root-anchored form.

## Part 3: the theorem

**Theorem (KL-profile transport into class A).** Fix m >= 3 and a map
form F0 in {C, T}. Suppose the genuine system satisfies KL(theta, c) on
a root set U (any theta in (0, 1], c in (0, 1]). Then the witness
S_W(m) of L49, in its F0-presentation, satisfies

    P_W,rho(x) >= c_G (x/rho)^theta at every G-track root
        rho = phi_G(q), q in U, all real x >= rho,
        with c_G := c (2m)^(-theta);
    P_W,rho(x) >= c_F (x/rho)^theta at every F-track root
        rho = phi_F(q), q in U, all real x >= rho,
        with c_F := c 3^(-theta).

In particular the transported floors hold with the SAME exponent theta,
the same threshold K = 1, and per-root-uniform constants depending only
on m.

*Proof.* By Part 1, P_W,phi(q)(x) = #(phi(Pred_F0(q)) cap [1, x]), and
q in Pred_F0(q) (k = 0). Apply Part 2 with P = Pred_F0(q):

G-track: A = 2m (from (G): phi_G(n) < 2mn). The ratio floor: for
q in {1, 2}, phi_G(1) = 1 and phi_G(2) = 2 (substitute), so
rho/(Aq) = 1/(2m); for q >= 3, by (G)

    rho/(2mq) >= (2m(q - 2) + 2)/(2mq) > 1 - 2/q >= 1/3 >= 1/(2m)

(m >= 3 gives 1/(2m) <= 1/6 < 1/3). So uniformly rho/(Aq) >= 1/(2m)
and Part 2 gives the floor with c (rho/(Aq))^theta >= c (2m)^(-theta)
= c_G.

F-track: A = lam + 2 (from (F)). The ratio floor: rho = phi_F(q)
>= lam q, so rho/(Aq) >= lam/(lam + 2) = 2m/(6m - 2) > 1/3, hence
(rho/(Aq))^theta > 3^(-theta) and the floor holds with c_F. (Both
constants are generous, never optimized: sharper per-q constants exist
but are not needed.) QED

**Scope note (root sets, stated exactly).** The transported floors are
asserted at the CONJUGATED roots phi(U). For U = the genuine
3-indivisible roots this is precisely the witness's own structural unit
set on each track, since S_W(m)'s arithmetic structure is defined by
transport along phi: parity labels in L49, 3-adic labels (index mod 3^k
through phi_G/phi_F) in the variants section of
[[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]]. No claim is made
at any other point of Z+ as root -- such roots exist, e.g. the
F-track's planted-cycle basin roots not of the form phi_F(q), q in U;
the class-A KL-Count schema of L100, posed on L99's labels, quantifies
over the unit-label roots, which is the set covered here.

## Corollaries

**Corollary 1 (profile domination).** Define the class-A counting
profile at bad-set density d0 as

    Theta_A(d0) := sup{theta : some class-A member with bad-set lower
      density >= d0 satisfies KL(theta, c) in its F0-presentation at
      all its structural unit roots, some c > 0},

for the fixed form F0 (for F0 = T the member's own map; for F0 = C the
C-presentation of a member assembled from phi-conjugated copies of the
genuine map, as S_W(m) is, never the member's own shortcut map), and
the genuine profile Theta_gen := sup{theta : the genuine system
satisfies KL(theta, c) in form F0 at all 3-indivisible roots, some
c > 0} (either sup may be a supremum only, not attained; both are about
floors PROVABLE-OR-TRUE of the respective systems -- see the kind
guard). Then
for every m >= 3, taking d0 = 1 - 1/(2m):

    Theta_A(1 - 1/(2m)) >= Theta_gen.

*Proof.* S_W(m) has bad-set lower density >= 1 - 1/(2m) (L49, variant
family) and by the Theorem its F0-presentation inherits every
KL(theta, c) the genuine system satisfies in form F0, at all structural
unit roots, with positive constants. QED

Consequence: any exponent ever established for the genuine backward
tree (at these quantifiers) is AUTOMATICALLY realized inside class A
jointly with bad-set density arbitrarily close to 1 -- the class
boundary can never be pushed below the genuine KL boundary, so "raise
theta on the genuine side" is structurally incapable of separating.

**Corollary 2 (wall: exponent-complete relabeling covariance).** No
proof mechanism whose input from backward-tree counting is a
uniform-theta floor KL(theta, c) at unit roots -- for ANY exponent
theta in (0, 1], any constant, any K = 1 threshold, in either map
form -- can distinguish the genuine system from class-A members with
bad sets of lower density >= 1 - 1/(2m): every such input holds
verbatim (same theta) in the witness's F0-presentation. This upgrades any per-instance
observation at a fixed exponent to all exponents at once. Scope clause:
the covariance is of the input CLASS {KL(theta, c) : c > 0} -- the
transported constant degrades by (2m)^(-theta) resp. 3^(-theta), so a
hypothetical mechanism consuming a specific constant VALUE is outside
this corollary (none in the atlas is constant-sensitive that way). A
separation must therefore consume an input that BREAKS
conjugation-covariance -- the recorded candidate families (2-adic
affine integrality / rho-positivity, class-naming anchoring, positional
structure) are none of them uniform-theta counting floors; see the
covariance_breaking_inputs door.

**Corollary 3 (the 27/64 instance; conditional, cited at standing).**
IF [[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]
holds -- the genuine C-map satisfies KL(27/64, c_*) at every
3-indivisible root, with the exact rational

    c_* = 8095023335726428583502783/2166063406385685928716795904

-- THEN S_W(m)'s C-presentation satisfies, at every conjugated unit
root,

    KL(27/64, c_* (2m)^(-27/64))   (G-track),
    KL(27/64, c_* 3^(-27/64))      (F-track);

e.g. m = 3 (bad-set lower density >= 5/6): the G-track constant
c_* 6^(-27/64) satisfies the exact rational brackets

    17/10000 < c_* 6^(-27/64) < 18/10000,

certified by the integer-power scheme (compare 64th powers:
17^64 x 10^(-256) < c_*^64 / 6^27 < 18^64 x 10^(-256) as explicit
integer fractions -- see `evidence/main.py`). The conditionality is
SOLELY L52's truth at its standing; the transport is proved here
unconditionally. The verdict for the counting lane: the separating
"+1 input" is not to be found among uniform-theta backward floors at
any exponent the Krasikov-Lagarias-style method can reach.
