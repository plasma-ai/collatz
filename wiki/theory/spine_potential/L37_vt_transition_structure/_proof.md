---
name: theory/spine_potential/L37_vt_transition_structure/_proof
desc: |
  Proof of L37 ((v,t)-transition structure): five exact congruence
  arguments -- reading classes, the a - b = 2 spine characterization,
  the Collatz branch criterion, one landing class per transition, and
  the partition of the positive odds with the exact negative-side
  exception set.
tags: []
sources: []
created: 2026-07-23T12:04:02Z
updated: 2026-10-07T20:32:49Z
---

# theory/spine_potential/L37_vt_transition_structure/_proof

***

Throughout, Syr(n) = (an+b)/2^{v(n)} with v(n) = v2(an+b) is the Syracuse
block map on odd integers (both signs), a and b odd; the Collatz case is
(a,b) = (3,1). For odd m != -1 let t(m) = v2(m+1); t(-1) is undefined (for
m > 0, t(m) counts the trailing 1-bits of m).

**Claim.**

- (i) (Reading classes; map-free.) For every t' >= 1: t(m) = t' iff
  m = 2^{t'} - 1 (mod 2^{t'+1}) -- one residue class mod 2^{t'+1} per value,
  for odd m of either sign, and m = -1 lies in no reading class.
- (ii) (Spine; exactly the maps with a - b = 2.) If a - b = 2 (in particular
  for (3,1)), then t(n) >= 2 implies v(n) = 1 and t(Syr(n)) = t(n) - 1.
  Conversely, for odd a, b with a - b != 2 this exact spine fails: some odd
  n >= 3 with t(n) >= 2 has v(n) != 1 or t(Syr(n)) != t(n) - 1.
- (iii) (Branch; (3,1).) For odd n: t(n) = 1 iff n = 1 (mod 4) iff
  v(n) >= 2. Hence branching happens only at t = 1.
- (iv) (Landing classes; any odd a, b.) For every v >= 1, t' >= 1 the set
  { odd n : v(n) = v and t(Syr(n)) = t' } is exactly one residue class mod
  2^{v+t'+1}, the solution class of a n = 2^{v+t'} - 2^v - b
  (mod 2^{v+t'+1}). For (3,1) at v = 1 this class is 2^{t'+1} - 1 mod
  2^{t'+2}, i.e. the reading class { t(n) = t' + 1 }.
- (v) (Realization and partition; any odd a, b, stated for (3,1).) Every
  landing class is a full arithmetic progression: within a period 2^K
  (K >= v+t'+1) it holds exactly 2^{K-(v+t'+1)} odd residues, and the
  densities 2^{-(v+t'+1)} over v, t' >= 1 sum to 1/2, the density of the
  odds. The landing classes partition the positive odd integers exactly.
  Over the negative odds the exceptions are exactly the fixed point -1
  (t undefined) and its Syr-preimages n = -(2^v+1)/3 for odd v (landing t'
  undefined); every other negative odd lies in exactly one landing class.

**Proof.**

(i) t(m) = t' says m + 1 = 2^{t'} u with u odd, i.e.
m + 1 = 2^{t'} (mod 2^{t'+1}), i.e. m = 2^{t'} - 1 (mod 2^{t'+1}). Each step
is an equivalence, and the classes for distinct t' are disjoint (they
prescribe different values of v2(m+1)). For m = -1, m + 1 = 0 and v2 is
undefined; -1 = 2^{t'+1} - 1 (mod 2^{t'+1}) misses 2^{t'} - 1 for every t'.

(ii) Direct half. Let a - b = 2 and t(n) = s >= 2; write n + 1 = 2^s w with
w odd (this is (i)). Then

    an + b = a(n+1) - (a-b) = a 2^s w - 2 = 2 (a 2^{s-1} w - 1),

and the bracket is odd since s >= 2: v(n) = 1. Hence
Syr(n) = a 2^{s-1} w - 1 and Syr(n) + 1 = a 2^{s-1} w has v2 exactly s - 1
(a, w odd): t(Syr(n)) = s - 1.

Converse half. Let a, b be odd, u := (a-b)/2 (an integer, since a - b is
even), and suppose u != 1.

- If u is even: pick any n with t(n) = s >= 2 (the class of (i) is
  nonempty). Then an + b = a(n+1) - 2u with v2(a(n+1)) = s >= 2 and
  v2(2u) = 1 + v2(u) >= 2, so v(n) >= 2 != 1 whenever s != 1 + v2(u), and
  v(n) > s when they coincide; either way v(n) != 1 and the spine fails.
  (Witness at (a,b) = (5,1): n = 3 has t = 2 but v = v2(16) = 4.)
- If u is odd, u != 1: as in the direct half, v(n) = 1 for t(n) = s >= 2,
  and Syr(n) = (a(n+1) - 2u)/2 = a 2^{s-1} w - u, so
  Syr(n) + 1 = a 2^{s-1} w - (u - 1) with u - 1 even and nonzero; let
  c := v2(u-1) >= 1. For s - 1 > c the two terms have distinct valuations
  c < s-1, so t(Syr(n)) = c != s - 1 -- the drop fails for every n in the
  class. For s - 1 = c, factoring 2^c leaves (a w - (u-1)/2^c), a
  difference of two odd numbers, which is even: t(Syr(n)) > s - 1 -- the
  drop fails again. Classes with s - 1 > c exist for every c (take
  s = c + 2), so the spine fails. (Witnesses: (5,-1) lands t' = 3, 2, 4
  from n = 3, 11, 19; (7,1) lands t' = 2, 3 from n = 3, 11; (9,-1) jumps
  t: 3 -> 5 at n = 7 -- no corrected constant drop exists for these maps.)

(iii) For odd n: v(n) >= 2 iff 3n + 1 = 0 (mod 4) iff 3n = 3 (mod 4) iff
n = 1 (mod 4) (3 is its own inverse mod 4), and n = 1 (mod 4) is the
reading class t(n) = 1 of (i). Since t(n) >= 2 forces v(n) = 1 by (ii),
the (v,t)-symbol at n is free only when t(n) = 1.

(iv) v(n) = v and t(Syr(n)) = t' say an + b = 2^v m with
m = 2^{t'} - 1 (mod 2^{t'+1}), by (i). Substituting m = 2^{t'} - 1 + 2^{t'+1}k:

    an + b = 2^{v+t'} - 2^v   (mod 2^{v+t'+1}).

Conversely this congruence writes an + b = 2^v (2^{t'} - 1 + 2^{t'+1} k)
whose second factor is odd (t' >= 1), pinning v2(an+b) = v exactly AND
(an+b)/2^v = 2^{t'} - 1 (mod 2^{t'+1}), i.e. t(Syr(n)) = t' exactly. Since
a is odd it is invertible mod 2^{v+t'+1}, so the solutions form exactly one
residue class at that modulus. Members are odd: the right side is even and
b is odd, so an is odd. The v = 1 evaluation for (3,1): 3n = 2^{t'+1} - 3
(mod 2^{t'+2}) is solved by n = 2^{t'+1} - 1 (check:
3(2^{t'+1} - 1) = 2^{t'+2} + 2^{t'+1} - 3), which is the reading class
t(n) = t' + 1 of (i) -- as (ii) forces.

(v) Counting: a residue class mod 2^{v+t'+1} meets [1, 2^K) in exactly
2^{K-(v+t'+1)} points for K >= v+t'+1, all odd by (iv); nonemptiness (a
full two-sided arithmetic progression, infinitely many positive members) is
immediate. Densities: sum over v, t' >= 1 of 2^{-(v+t'+1)} =
(1/2)(sum_{v>=1} 2^{-v})(sum_{t'>=1} 2^{-t'}) = 1/2. Disjointness: if n
satisfies the class congruences of (v,t') and (w,s'), then (iv) pins
v2(an+b) to both v and w, so v = w; and reducing both congruences mod
2^{v+min(t',s')+1} forces 2^{t'} = 2^{s'} (mod 2^{min(t',s')+1}), false
unless t' = s'. Coverage of the positive odds: every positive odd n has
v(n) >= 1 defined and Syr(n) a positive odd (so != -1), hence
t' = t(Syr(n)) >= 1 defined; n then lies in the class of its own pair by
(iv). Negative odds: v(n) is defined for every negative odd n (an + b is a
nonzero even integer for n != -b/a, and -b/a is never an odd integer with
an+b = 0 for (3,1) since 3n + 1 = 0 has no integer solution), and the
landing t' is undefined exactly when Syr(n) = -1, i.e. 3n + 1 = -2^v, i.e.
n = -(2^v+1)/3 -- an integer iff 2^v = 2 (mod 3) iff v is odd. That set
contains the fixed point -1 (v = 1); at every other negative odd both
symbols are defined and (iv) applies. QED.

## Remarks

1. Every part is a finite chain of exact congruences; no induction on
   orbits appears, nothing presupposes termination, and the density
   identity in (v) is a consistency check, never an input to anything
   downstream.
2. The scope annotations are part of the claim: (i) is map-free, (iv) and the
   counts and densities of (v) hold for any odd a, b, (ii) holds precisely for
   a - b = 2, and (iii) is specific to (3,1). The coverage step of (v) uses
   an + b > 0 at every positive odd n (true when a > 0 and a + b > 0); it
   fails otherwise, e.g. at (3,-5), where n = 1 lands on -1, and the
   negative-side exception set is computed for (3,1). The converse half of (ii) is what forbids transferring the
   spine to cousin maps; see the
   [[research/spine_potential/vt_transition_structure_l37/doors/general_map_transfer/_index|general
   map transfer door]].
3. Negative odd arguments are included deliberately: the shadow machinery
   of [[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]] reads
   (i) and (iv) at negative cycle elements, and the exception
   set in (v) is exactly the -1-preimage family.
