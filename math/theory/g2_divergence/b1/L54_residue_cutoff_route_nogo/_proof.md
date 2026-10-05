---
name: theory/g2_divergence/b1/L54_residue_cutoff_route_nogo/_proof
title: Proof of L54 (residue-classes + scaled-cutoffs route no-go)
desc: |
  Proof of L54 (route no-go): the class-system model, then four
  channels -- S3 excursion escape (exact witness 27 at (5, 3000),
  escape ~0.40 of membership, sign-blind), S1 scale non-propagation
  (L36(IV) mechanism, degeneracy to trivial bounds certified
  exactly -- the fatal channel), S2 blind-boundary steelman
  inflation ~3^h/2, and the sign-blind calibration on the 3n-1
  mirror's real alien trees. Verdict, scope, correction record.
tags: []
sources: []
created: 2026-07-23T21:51:19Z
updated: 2026-07-23T21:51:19Z
---

# Proof of L54 (residue-classes + scaled-cutoffs route no-go)

***

Maps and objects as in the statement: charter map C (n/2 even,
3n + 1 odd), the 3n - 1 sign mirror where named; Memb_m(x) and
Within_m(x) as defined there. Throughout, an "odd step" from odd v
is v -> (3v + 1)/2^k odd (mirror: 3v - 1); a "child" of odd u is an
odd v whose one odd step hits u.

## 0. The model (what "residue-classes + scaled-cutoffs" means)

A class-system UPPER certificate for the closing inequality tracks,
per generation g = 0..d, a state consisting of (i) node counts n_g(a)
per residue class a mod 3^h and (ii) a per-class size floor s_g(a)
(the least conceivable node value in that class), granting each
class-a node a worst-case child total and accumulating the certified
total N_up. This is the upper relaxation of the Krasikov-Lagarias
class-system shape: any information the system carries about a node
is a function of (residue class mod 3^h, size floor); the cutoff
schedule (which nodes count, per generation) is arbitrary. The
consumed child-count mechanism is
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]]: for odd u
with 3 not dividing u the odd children are
v_t = (2^(eps + 2t) u - 1)/3 (mirror: + 1), t >= 0, eps = eps(u) in
{1, 2} minimal with the division exact; consecutive children satisfy
v_(t+1) = 4 v_t + 1 (mirror: 4 v_t - 1); with
L = max{k : 2^k u <= 3x + 1} the child total <= x is
T = floor((L - eps)/2) + 1 (0 if L < eps); the child-class walk mod
3^h is a single 3^h-cycle; multiples of 3 are leaves. All of this is
re-validated against brute force in [evidence](evidence/main.py).

## 1. Channel (a): S3 excursion escape (theorem + measurement)

Within_m(x) <= Memb_m(x) always (a within-tree node's forward odd
chain to m exists by construction, so its orbit passes through m).
The inclusion is in general PROPER, and the gap is exactly the
orbits that excurse above x and return:

**Witness (exact).** The odd chain from n to m is UNIQUE when it
exists -- forward orbits are deterministic, so it is the odd
subsequence of n's orbit. For n = 27, m = 5: the odd subsequence of
27's C-orbit reaches 5 and attains maximum odd value 3077. Since
3077 > 3000, the chain leaves [1, 3000], so 27 is not in
Within_5(3000); since the chain reaches 5, 27 is in Memb_5(3000).
Exhaustive counts at (m, x) = (5, 3000): Within = 515,
Memb = 1411 (evidence, exact).

**Measurement (finite-x, no asymptotic claim).** On the UNCAPPED
within-tree at x = 10^6 the escape fraction 1 - Within/Memb is
0.4059 / 0.3945 / 0.4363 / 0.4179 for C roots 5 / 7 / 25 / 29, and
0.41 / 0.41 / 0.40 for the 3n - 1 mirror's real alien roots
5 / 7 / 17 -- roughly flat in x after a small-x transient (root 5:
0.635 at 3x10^3, 0.400 at 10^4, 0.404 at 10^5, 0.406 at 10^6) and
sign-blind. Consequence: any within-cutoff certificate bounds a
count measured ~40 percent SHORT (a ~1.7x factor) of the membership
count the closing inequality needs, and converting Within-bounds to
Memb-bounds requires an excursion-control input the class carries no
state for.

## 2. Channel (b): S1 scale non-propagation (the fatal channel)

By L36(IV), residue-class state cannot carry the exact per-node
window: (IV)(a) no finite residue modulus computes child counts, and
(IV)(b) adjoining the exact scale fails one generation down. The
honest class system therefore propagates per-class SIZE FLOORS. Two
exact facts now compound:

1. **Floors decay.** A class-a node of size >= s has minimum child
   >= floor((2s - 1)/3) (eps = 1 case; eps = 2 is larger): each
   generation multiplies the working floor by ~2/3.
2. **Blind granting re-seeds globally.** The boundary remainder
   r = T mod 3^h must be placed blind (the placement class requires
   u mod 3^(h+1), which the state does not carry -- L36's closure
   obstruction), so every class receives the worst-case grant
   q + 1 whenever r > 0, and every class's floor re-seeds from the
   GLOBAL minimum child floor: the system cannot remember which
   class the small children landed in.

So the working floor contracts geometrically toward 1, the granted
per-node totals grow toward the full-window count, and the certified
total explodes. Certified exactly (evidence, exact integers,
BFS-independent -- the computation never touches the true tree): at
depth 12, x = 10^6, the certified N_up exceeds x for every
h in {1, 2, 3}, every tested root {5, 7}, both signs -- i.e. the
certified h(m) = N_up/x is >> 1 (factors up to ~10^9 at h = 3): the
bound is TRIVIAL, and the closing inequality (which needs summable
h < 1) is uncertifiable. Raising h worsens the blow-up (the
per-generation grant scales with 3^h); h = 1 already fails.

## 3. Channel (c): S2 blind boundary (the steelman cap)

Steelman: grant the system every node's EXACT child total T free of
charge (unimplementable by channel (b)) and leave only the boundary
placement blind. Per node the certified grant is
3^h q + 3^h [r > 0] against the true T = 3^h q + r: a worst-case
inflation approaching 3^h/2 on average. Measured over the
depth-matched (depth 12) within-tree at x = 10^6, C roots
{5, 7, 25, 29}: certified/true = 1.63-1.69 at h = 1, 4.31-4.66 at
h = 2, 12.9-14.0 at h = 3 (evidence checks these brackets exactly).
A constant factor -- survivable alone, but it caps even the
unimplementable steelman strictly above the truth, and it compounds
with (a): the "truth" it inflates is already the wrong (Within, not
Memb) count.

## 4. Channel (d): sign-blind calibration (measurement-grade)

Every ingredient above -- class walks, floors, cutoffs, boundary
placement -- is sign-blind: it holds verbatim for the 3n - 1 mirror.
That map HAS alien trees (predecessor trees of its nontrivial
cycles), and they are LARGE: membership proportions among odd
n <= 10^6 are 162122/500000 = 0.324244 (the five-cycle tree of {5, 7})
and 174392/500000 = 0.348784 (the 17-cycle tree) -- order one
(evidence reproduces both counts exactly). Consequence: any
sign-blind certificate that alien-tree membership is pincer-small
(h-values summing below 1) valid from a threshold x_0 <= 10^6 is
refuted by these two trees alone (together they carry 0.67 of odd
integers there). The literal for-all-large-x target with x_0 beyond
measured range is measured-implausible, not disproved -- the hedge
rides the statement. A closing theorem for C must therefore consume
+1-specific input or push its threshold past every measured scale.

## 5. Verdict

The residue-classes + scaled-cutoffs upper route to the closing inequality is
CLOSED as modeled: (b) kills the honest implementation outright (theorem-grade
mechanism, degeneracy certified exactly); (c) caps even its steelman by a ~3^h/2
factor; (a) shows the entire class bounds a counting function measured ~40
percent short of the one the target needs; and (d) retypes the target itself as
+1-specific at measured scales. The surviving route is the re-aimed one recorded
on the
[[research/g2_divergence/b1/residue_cutoff_route_nogo_l54/doors/excursion_control_reformulation/_index|excursion_control_reformulation
door]]: a within-window bound PLUS an excursion-control invariant, with the
drift language of [[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]]
as its natural formulation.

## 6. What is NOT claimed

No asymptotic statement about the S3 fraction's limit (finite-x
measurements; the ~0.40 flatness over 10^4..10^6 is data). No claim
that ALL conceivable upper systems fail -- only the class as
modeled (state = residue class mod 3^h + size floor, any cutoff
schedule, any h >= 1), the upper-relaxed K-L shape; the model's
fidelity to that shape is an explicit modeling choice: any system
whose per-node knowledge factors through (class, floor) is covered,
one carrying finer state is outside scope. Nothing here bounds the
LOWER route (the size floors of
[[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]] and its
family are unaffected -- they are lower bounds on what alien trees
must carry, proved by different machinery).

## 7. Dependencies and evidence

Load-bearing for (b)-(c)'s mechanism:
[[theory/g2_divergence/c1/L36_child_count_identity/_index|L36]] (child
enumeration, closed-form totals, class-walk cycle, closure
obstruction) -- consumed, and re-validated against brute force in
the evidence rather than taken as given. Channels (a) and (d) are
self-contained (exact witness + exhaustive enumeration).
[evidence/main.py](evidence/main.py): 47 checks quick (~2 s), 49
full (~2-4 min; x = 10^6 sweeps); exact integer arithmetic
throughout, no floating point; exit 0 = green.
