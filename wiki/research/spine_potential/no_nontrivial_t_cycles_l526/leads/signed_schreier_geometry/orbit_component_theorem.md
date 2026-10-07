---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/signed_schreier_geometry/orbit_component_theorem
title: 'Signed Schreier geometry: the orbit/component correspondence'
desc: |
  The section map s bijects G_T-orbits on Z with undirected
  T-components; corollaries: at least five G_T-orbits on Z with
  equality iff Collatz plus the negative-side analog, the explicit
  five-word G_5 descent set, and the proved descent-depth bound
  d(n) <= 3 sigma_T(s(n)) + 1. Lead-language support for the
  signed_schreier_geometry entry; tier 0 by construction.
tags: []
sources: []
created: 2026-07-26T09:23:52Z
updated: 2026-10-07T21:30:14Z
---

# Signed Schreier geometry: the orbit/component correspondence

***

Notation: T(n) = n/2 for even n, (3n + 1)/2 for odd n, on all of Z.
The undirected T-graph joins n to T(n). G_T = <a, b, c> with
a = tau_{0(2),1(2)}, b = tau_{1(2),2(4)}, c = tau_{1(4),2(6)}, where,
for disjoint residue classes r1(m1) and r2(m2), tau_{r1(m1),r2(m2)}
interchanges r1 + k m1 with r2 + k m2 and fixes everything else.
Kohl's maps (from the proof of
[[../library/kohl_2017_collatz_groups/proposition_2_2|Proposition 2.2]],
carded with the statement and its displayed maps checked against the
author's preprint, proof not verified; the print's s is the two-case
(n + 2)/2 on 0(2), (n + 1)/2 on 1(2), which is floor(n/2) + 1):
r(x) = 2x - 1 on 1(3), 2x - 2
otherwise; s(n) = floor(n/2) + 1; f the length-at-most-three word
with rf = Tr off 0 mod 6. All identities used below are affine on
each residue class of a modulus dividing 24, so the machine leg
(evidence/main.py) checking them over full residue systems at both
signs is a complete case analysis, not a sample.

**Correspondence.** The map s induces a bijection between G_T-orbits
on Z and undirected components of the T-graph on Z.

The two directions:

- *Orbits refine components.* For every n and every generator g,
  s(gn) equals s(n) or is T-adjacent to it: s(an) = s(n); according
  to n mod 4, either s(bn) = s(n), s(bn) = T(s(n)), or
  T(s(bn)) = s(n); and according to n mod 4 and n mod 6 the same
  three alternatives hold for c. So n -> (component of s(n)) is
  constant on orbits.
- *Components lift.* The s-fiber over x is {2x - 2, 2x - 1}, one
  a-edge, and r(x) is one of its points, so every n is
  G_T-connected to r(s(n)). Every undirected T-edge lifts to the
  section: off 0 mod 6, the appropriate branch of f (one of ac, c,
  b, aba) carries r(x) to r(Tx); on 0 mod 6, r(x) = 2x - 2 is
  2 mod 4 and directly r(x)^{ba} = x - 2 = r(Tx). Hence s(n), s(m)
  in one component forces n, m in one orbit.

**Corollary (orbit count).** T preserves sign, {0} is a whole
component (T(0) = 0 and (2*0 - 1)/3 is not integral), and a
functional graph has at most one cycle per undirected component.
The five T-cycles

    {1, 2},  {0},  {-1},  {-5, -7, -10},
    {-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34}

therefore lie in five distinct components, so G_T has at least five
orbits on Z; the orbits over the four nonpositive cycles contain the
strictly negative points r(-17) = -35, r(-5) = -11, r(-1) = -4,
r(0) = -2, so at least four orbits meet the negative integers (the
fourth is exactly {-1, -2}, the fiber over 0, since s(0) = 1 puts 0
itself in the positive orbit). Equality at five holds exactly when
the Collatz conjecture holds and every negative integer reaches one
of the three negative cycles.

**Corollary (explicit G_5 descent set).** In G_5 = <a, b, c5> with
c5 = tau_{0(3),2(3)}: a descends every odd n (n -> n - 1), b
descends 2 mod 4 (n -> n/2), c5 descends 2 mod 3 (n -> n - 2), and
the residual classes 0, 4 mod 12 descend by c5 b (n -> n/2 + 1 on
0(12)) and a c5 (n -> n - 1 on 4(12)); words act left to right. Each
word acts affinely on its class, so the five words {a, b, c5, c5 b, a c5}
descend every n > 0 with word length at most 2 -- an unconditional
certificate realizing the finite descent set Kohl asserts for G_5.
The residue split is machine-checked on one representative of each
class mod 12, and the descent of every n on [1, 100000].

**Proposition (descent depth against stopping time).** Let d(n) be
the minimal length of a word in {a, b, c} with n^g < n, and
sigma_T(x) the least k with T^k(x) < x. Then

    d(n) <= 3 sigma_T(s(n)) + 1    for every n >= 1.

Proof: put x = s(n). Move n to r(x) by at most one a. Lift the
T-step at each of x, T(x), ..., T^{sigma-1}(x) by its edge word --
f's branch (length <= 3) off 0 mod 6, ba (length 2) on 0 mod 6 --
arriving at r(T^sigma(x)) after at most 3 sigma further letters.
With y = T^sigma(x) <= x - 1, r(y) <= 2y - 1 <= 2x - 3 < 2x - 2 <=
n, so the endpoint descends.

Consequences, stated with their directions explicit. A bound on
sigma_T over any seed set bounds d there, so a global stopping-time
bound would produce a finite descent set; Kohl's
[[../library/kohl_2017_collatz_groups/remark_2_3|Remark 2.3]] that G_T
has none -- asserted there without proof -- therefore transfers back
to the classical unboundedness of sigma_T. The converse --
a lower bound on d in terms of sigma_T -- is open, and
pointwise it is false: every odd n has d(n) = 1 while
sigma_T(s(n)) is unbounded along odd n. The informative statistic is
the envelope max{d(n) : sigma_T(s(n)) = sigma}, measured at
2 sigma - 1 through the search radius (evidence/main.py, descent
leg); whether the envelope admits any proved lower bound growing
with sigma is open. Either way, every descending word projects to an
undirected T-path (the correspondence above), so descent statistics
are functions of the fiber-decorated undirected T-graph.

**Scope.** Lead-language support at tier 0: the correspondence and
the corollaries extend the residue mechanism of Kohl's published
transitivity proof
([[../library/kohl_2017_collatz_groups/proposition_2_2|Proposition 2.2]])
to Z-scope; the negative-orbit statements and the
explicit five-word set are not in the paper, and no
independent-claim value is asserted here -- graduation, if ever
warranted, is a grading decision for the owning program. The machine
legs live under evidence/ with the standard contract.
