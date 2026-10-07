---
name: research/models_computation/automatic_certificate_kills_l347/leads/divisor_lattice_transport
desc: |-
  Open lead: same object under two names -- Lemma C's divisibility
  events q | RHS, q = |2^K - 3^A|, at zero margins are exactly L6's
  integrality criterion at concatenated parity words (cycles, which
  Corollary C.1's nonzero-margin check excludes from the fooling
  census); since q does not depend on the margins, the g0_cycles
  divisor chapter -- L73's rank-2 lattice, L74's forced prime
  classes, L79's conditional window-ray structure -- transports to
  the q side of the depth-unbounded fooling census: an arithmetic
  skeleton for the register-avoidance and modulo-base doors, and
  L73's dormant mod-p^2 door's first out-of-area consumer.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:34:06Z
---

# research/models_computation/automatic_certificate_kills_l347/leads/divisor_lattice_transport

[[research/models_computation/automatic_certificate_kills_l347/leads/_index|..]]

***

**Status: open.**

**Where it points.** The same object carries two names in two areas.
[[theory/models_computation/L347_automatic_certificate_kills/_index|L347's
Lemma C puts the shared-suffix fooling population per scale pair in
bijection with divisibility events q | RHS, q = |2^K - 3^A|]], for
the margin equation
Y (2^K - 3^A) = 3^{a'} c_w + 2^k (3^{a'} dalpha + c_{w'} - 2^{k'} dbeta).
At zero margins (dalpha = dbeta = 0) the
RHS collapses to 3^{a'} c_w + 2^k c_{w'}, which the register
recursion (odd step at position i maps c to 3c + 2^i) identifies as
the register of the CONCATENATED parity word ww' -- and the register
of a word is exactly the rho of
[[theory/g0_cycles/L6_cycle_algebra_package/_index|L6, whose part (iv)
states the integrality criterion: the rational cycle on parity
vector s is integral iff (2^n - 3^k) | rho(s)]]. So the zero-margin
divisibility event q | RHS at scale pair (K, A) IS L6(iv)'s
criterion at the composed word, Y is L6(ii)'s rational fixed point
x_0(ww', +1) turned integer, and the exact return identity
T^K(Y) = Y that Lemma C delivers is the cycle. L347's own page reads
the identification in the mirror: for the 3n-1 analog the margin
equation has zero-margin solutions at every scale -- the lifted
cycles. The zero-margin events themselves are not fooling
configurations: Corollary C.1's domain check (dalpha, dbeta) != (0, 0)
excludes them from the census. What carries over is the modulus:
q = |2^K - 3^A| is the same D = 2^n - 3^k at every margin. The
g0_cycles divisor chapter -- everything the band proves about primes
of D = 2^n - 3^k -- therefore transports verbatim, within each part's
hypotheses, to the q side of L347's depth-unbounded enemy census:
which primes divide q at which scale pairs, on what geometry; which
nonzero-margin RHS values those primes divide is the census's own
question.

**What it rests on.** On the census side, the bijection itself:
[[theory/models_computation/L347_automatic_certificate_kills/_index|Lemma C
is consumed at printed strength -- at most one Y per parameter
tuple, exactly one per event, the class congruences and exact return
delivered by the algebra, the per-solution domain checks traveling
with every use]]. On the g0_cycles side, three proved instruments,
each named per part under L73/L74's map disclosure (their facts
reach shortcut-T cycles through the cycle equation x_min D = rho --
and the zero-margin equation Y (2^K - 3^A) = c_{ww'} is literally
that equation, margins restoring Lemma C's full generality):
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73(iv), the
explicit rank-2 lattice -- p | 2^a - 3^b iff (a, -b) in L_p, of
index lcm(ord_p 2, ord_p 3) dividing p - 1]], which makes the set of
scale pairs (K, A) where a fixed prime can price an event one rigid
lattice slice; [[theory/g0_cycles/L74_forced_prime_classes/_index|L74(iii)
and (iv), the sign x parity forcing table -- which residue classes
of primes are forced into 2^n - 3^k by the parities of n and k]],
the q-side skeleton uniform in scale; and
[[theory/g0_cycles/L79_per_prime_window_collinearity/_index|L79(iii), the
per-prime window collinearity -- inside the near-critical cone W_B,
once 1000 K^2 <= 2079 B |H_p|, a fixed prime's window hits lie on
one primitive ray with apparition-progression levels and an explicit
count]], the enumeration geometry a ray-structured census would walk
where that condition holds, with L73(iv)'s full lattice slice as the
unconditional fallback. The consumers already stand as L347's
doors:
[[research/models_computation/automatic_certificate_kills_l347/doors/register_avoidance/_index|the
register_avoidance door holds the high-threshold fooling census (28
scale pairs outstanding, exact-arithmetic reuse discipline stated)
and the live sign/range/domain emptiness target, posed over blind
per-q enumeration]], and
[[research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class/_index|the
third_obligation_class door names the fooling web as one of the two
known enemy populations, both collapsing at high thresholds, past
which any uniform impossibility proof must find a third obligation
class]].
One dormant door gains its first out-of-area consumer:
[[research/g0_cycles/divisor_lattice_structure_l73/doors/mod_p2_lifting/_index|L73's
mod_p2_lifting door records the mod-p^2 lattice refinement as
dormant precisely because no band consumer needs global p^2-density]]
-- v_q >= 2 divisibility events in the census are exactly such a
consumer.

**What it buys.** An arithmetic skeleton where the census has
blind enumeration, chaining toward G0 through L347's own doors. The
register-avoidance program's live target -- register residues
systematically missing the divisibility windows mod q -- inherits
L73's subgroup arithmetic per prime of q (orders, lattice slice) and
L74's forced classes instead of treating each q as an opaque
modulus; the
[[research/models_computation/automatic_certificate_kills_l347/doors/n5_window/_index|n5_window
frontier]] and the third-obligation-class hunt would read the same
structured population wherever fooling obligations enter their
instances; and
[[research/models_computation/automatic_certificate_kills_l347/doors/modulo_base_architecture/_index|the
modulo_base_architecture search -- where a surviving candidate would
be a G0 proof -- would price its searched tail against a census with
a skeleton rather than an enumerated one]]. Navigation only: nothing
here moves standing on either endpoint.

**Upgrade condition.** Two steps, either sufficient for promotion to
route. (1) File the zero-margin identification as a checked
observation: an exact-arithmetic probe under this entry's
`evidence/` verifying, over a grid of composed words ww', that Lemma
C's events at dalpha = dbeta = 0 reproduce L6(iv)'s D | rho
criterion -- same q, same RHS, same solution Y = x_0(ww', +1) -- on
both signs of 2^K - 3^A (negative Y included, the d = -1 side by
L6's negation symmetry). (2) Run one ray-structured event census
over a scale-pair window with L73/L79 as instruments (per-prime lattice
slice throughout, primitive-ray enumeration only where an L79-style
cone and index condition is re-derived for the scale-pair window,
exact big-integer residues, a planted large-q positive control per
the register_avoidance reuse discipline), demonstrating the
depth-unbounded enumeration on ground the recorded per-scale-pair
enumerator never completed.
