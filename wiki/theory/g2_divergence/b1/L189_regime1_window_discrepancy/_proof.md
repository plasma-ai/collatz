---
name: theory/g2_divergence/b1/L189_regime1_window_discrepancy/_proof
title: Proof of L189 (Regime-I theorem, window discrepancy)
desc: |
  Proof of L189 (the Regime-I theorem): the bridge Lemma S between
  divergent C-orbits and divergent Syracuse traces; the linear floor
  on the orbit product under a one-sided band (L92 identities); the
  sublinear packing cap over pairwise-distinct odd positive values
  (L29 + L63); the certified contradiction threshold p*(x_0, W) with
  the exact e^(1/2) < 1649/1000 chain; the corridor and its
  prefix-scoped fence; and the regime consequences on C.
tags: []
sources: []
created: 2026-07-23T21:41:19Z
updated: 2026-10-07T20:03:03Z
---

# Proof of L189 (Regime-I theorem, window discrepancy)

***

## Conventions

Syracuse map on odd positive integers: Syr(n) = (3n + 1)/2^{v(n)},
v(n) = v_2(3n + 1). Along the orbit x_0, x_1, ... write v_j for the
j-th block valuation, e_j = v_0 + ... + v_{j-1} (e_0 = 0), and

    R_j = 3^j / 2^{e_j}    (exact rational; R_0 = 1).

R_j = 6^{D_j} defines the prefix discrepancy D_j; no step below uses
D_j as a real number -- every load-bearing comparison is between
rationals by integer cross-multiplication, and log/exp forms are
displays. On the charter map C (n/2 on evens, 3n + 1 on odds), at a
cut of the itinerary with k odd and e even steps done, the window
multiplier is M = 3^k/2^e = 6^D; "window discrepancy" quantifies over
ALL windows of the itinerary, and prefix discrepancy is the window
with left endpoint 0.

Ingredients consumed, each at its stated interface, never re-proved:

- [[theory/spine_potential/L92_renormalized_value_identity/_index|L92]]
  parts (i)/(i'): the exact additive identity
  y_p := x_p 2^{e_p}/3^p = x_0 + (1/3) sum_{j<p} R_j^{-1} and the
  exact product identity 2^{e_p} x_p = 3^p x_0 P_p with
  P_p := prod_{j<p} (1 + 1/(3 x_j)), along any Syracuse orbit prefix
  (map-generic; the b = -1 and a = 5 forms are used only in the sign
  controls).
- L29 part (i), cited in plain text at its stated content: the
  value-repeat dichotomy for positive C-orbits -- bounded iff
  eventually periodic; divergent orbits have pairwise-distinct
  values.
- L63 part (ii), cited in plain text at its stated content: the
  packing cap -- if the odd-step values at a cut with k odd steps
  are pairwise-distinct odd positive integers, then the cut product
  P satisfies P <= C(k) := prod_{i=1..k} (1 + 1/(3(2i - 1))), and
  log C(k) <= 1/2 + (1/6) log k for k >= 1, i.e.
  C(k) <= e^{1/2} k^{1/6}. Its recorded proof mechanism consumes
  only cut-level distinctness of the odd values (the product over
  any k pairwise-distinct odd positive integers is at most the
  product over the k smallest ones); the prefix-scoped remark (2b)
  rides exactly that recorded scope.
- L44 part (v), cited in plain text at its stated content: the
  regime trichotomy frame on C -- every divergent positive C-orbit
  falls in exactly one of regime I (window discrepancy unbounded
  above), the crash stratum (bounded above, unbounded below), or
  regime II proper (all-window |D| <= W for some W) -- together with
  the 6^D = M identity convention. Step 5 discharges its named
  target: no divergent positive C-orbit has window discrepancy
  bounded above.
- L5, cited in plain text: the real-relaxation barrier's mandate
  that a uniform exclusion consume integrality/realizability
  somewhere. Context only, not load-bearing: Step 2 names the unique
  consumption point.

## Step 0 (Lemma S: the Syr/C bridge)

Let n_0 be a positive integer with divergent C-orbit.

**(a)** The C-orbit contains infinitely many odd terms: if n_k,
n_{k+1}, ... were all even then n_{k+i} = n_k/2^i would be a positive
integer for every i, impossible. Let x_0, x_1, ... be the odd terms
in orbit order; between consecutive odd terms the C-orbit is exactly
the halving cascade of 3 x_j + 1, so x_{j+1} = Syr(x_j): the odd
trace is a Syracuse orbit.

**(b)** The x_j are pairwise distinct: they are values of a divergent
C-orbit, and by L29(i) a divergent positive C-orbit has
pairwise-distinct values.

**(c)** Divergence coincides across the two presentations. The
identification in (a) is total (all-even tails are impossible for any
positive orbit), and Syr-trace values are C-orbit values. A divergent
C-orbit has unbounded trace: every C-term after the initial halvings
is at most 3 x_j + 1 for the most recent odd term x_j, so a bounded
trace would bound the orbit. Conversely a divergent Syr trace makes
the containing C-orbit unbounded, hence divergent by L29(i)'s
dichotomy. Likewise a repeated Syr value makes the Syr trace -- and
then the C-orbit -- eventually periodic. So for positive orbits,
divergence, non-eventual-periodicity, and pairwise-distinct values
coincide on both presentations. In particular the theorem's Syr-side
hypothesis and this lemma's C-side framing name the same class, and
Step 2's orbit-scoped consumption of L63(ii) reads the C-orbit
through this equivalence.

**(d)** (Multiplier interleaving, anchored form.) Anchor windows at
the first odd term x_0: the window multiplier from the x_0-cut to the
cut with exactly j odd and e_j even steps past it is 3^j/2^{e_j} =
R_j exactly. For n_0 itself the prefix multiplier at that cut is
R_j/2^h with h = v_2(n_0) the initial halvings (h = 0 iff n_0 odd);
prefix and anchored multipliers differ by the fixed factor 2^{-h}
only. Within block j the anchored multiplier moves monotonically from
3 R_j (the cut just after odd step j + 1 fires, before its halvings:
3^{j+1}/2^{e_j}) down to R_{j+1} through the halvings; hence every
anchored-window multiplier M satisfies R_{j+1} <= M <= 3 R_j for its
enclosing block j, and in particular the sup over anchored cuts of M
is finite iff sup_j R_j is finite. Load-bearing direction: if the
C-itinerary's window discrepancy is bounded above by W, then in
particular every window anchored at the first odd term is (anchored
windows ARE windows of the itinerary), so R_j <= 6^W for every j
(each R_j IS an anchored-window multiplier) -- no dependence on h
anywhere in this direction.

## Step 1 (Linear floor under the one-sided band)

Fix an integer W >= 0 and an integer p >= 1 and assume R_j <= 6^W for
all j < p. By L92(i), exactly,

    y_p := x_p 2^{e_p} / 3^p = x_0 + (1/3) sum_{j<p} R_j^{-1},

and by L92(i'), 2^{e_p} x_p = 3^p x_0 P_p with
P_p := prod_{j<p} (1 + 1/(3 x_j)); dividing, P_p = y_p / x_0. Each
summand obeys R_j^{-1} >= 6^{-W} (inverting the one-sided band), so

    P_p  >=  1 + p 6^{-W} / (3 x_0)     -- LINEAR in p.

Only the UPPER bound on R_j is consumed: no lower bound on R_j is
assumed anywhere, so the floor holds across arbitrarily deep
downward excursions (the crash shapes). Positivity enters here twice:
the division by x_0 > 0, and the +1 sign of the additive channel
(each summand is positive) -- exactly the sign whose failure kills
the -1 analog (Sign checks, item 2).

## Step 2 (Packing cap)

The orbit is divergent, so its values -- in particular the trace
values x_0, ..., x_{p-1} -- are pairwise-distinct odd positive
integers (L29(i) via Lemma S(b)). At the C-cut immediately after the
p-th odd step fires, the cut data reads k = p with odd-step values
exactly x_0, ..., x_{p-1} and cut product equal to this P_p; L63(ii)
gives

    P_p <= C(p) = prod_{i=1..p} (1 + 1/(3(2i - 1))) <= e^{1/2} p^{1/6}

-- SUBLINEAR in p. This packing step is the composition's SINGLE
consumption of order, integrality, and positivity: p
pairwise-distinct odd positive integers are, sorted increasingly, at
least 1, 3, 5, ..., 2p - 1 -- exactly the consumption the
real-relaxation barrier (L5) mandates for any uniform exclusion.
Every other step of this proof (the Step 1 identities and band
algebra, Step 3's arithmetic) is real-relaxation-blind: it holds
verbatim for real x_j > 0 with distinctness as hypothesis.

## Step 3 (Contradiction; the explicit p*)

Combining Steps 1-2 under the band hypothesis:

    1 + p 6^{-W}/(3 x_0)  <=  P_p  <=  e^{1/2} p^{1/6}.

For real p > (3 e^{1/2} x_0 6^W)^{6/5} we have
p^{5/6} > 3 e^{1/2} x_0 6^W, hence

    e^{1/2} p^{1/6} < p 6^{-W}/(3 x_0) < 1 + p 6^{-W}/(3 x_0)

-- a strict contradiction. Certified rational form:
e^{1/2} < 1649/1000, by the exact chain

    e = sum_{n>=0} 1/n! < sum_{n<=6} 1/n! + (1/7!) sum_{k>=0} 8^{-k}
      = 1957/720 + (1/5040)(8/7) = 1957/720 + 1/4410
      = 31967/11760 < (1649/1000)^2 = 2719201/1000000.

(The tail step: for n = 7 + k, 1/n! = (1/7!)/(8 * 9 * ... * (7 + k)) <=
(1/7!) 8^{-k}. The final comparison is the integer cross-check
2719201 * 11760 > 31967 * 1000000, i.e. 31977803760 > 31967000000.)
So it suffices that p^{5/6} > (4947/1000) x_0 6^W with
4947/1000 = 3 * (1649/1000), i.e. the INTEGER comparison

    p^5 * 1000^6 > (4947 x_0 6^W)^6,

whose least solution is p*(x_0, W). For every p >= p*(x_0, W) the
band hypothesis is contradictory; since W was arbitrary,
sup_j R_j = +infinity. QED (1).

## Step 4 (Corridor; the prefix fence)

Fix p >= 1 and let B_p := max_{j<p} R_j (B_p >= R_0 = 1). Step 1's
computation with 6^W replaced by B_p (each summand R_j^{-1} >=
B_p^{-1}) gives P_p >= 1 + p/(3 x_0 B_p); Step 2 caps
P_p <= e^{1/2} p^{1/6}. Hence

    p/(3 x_0 B_p) <= P_p - 1 < P_p <= e^{1/2} p^{1/6},

so B_p > p^{5/6}/(3 e^{1/2} x_0) > p^{5/6}/((4947/1000) x_0), strict,
with the certified constant substituting via Step 3's e-certificate.
(Direction check: replacing e^{1/2} by the LARGER 1649/1000 only
lowers the right side, so the certified display is the
weaker-but-rational one; both hold.) QED (2).

For (2b): Step 1's identity and this step's algebra are prefix-local;
Step 2's packing consumes only cut-level distinctness per L63(ii)'s
recorded proof mechanism -- the product over any p pairwise-distinct
odd positive values is at most the product over the p smallest odd
positive integers. So (2) holds verbatim for ANY p pairwise-distinct
odd positive integers forming a Syr orbit prefix, with no divergence
hypothesis on the full orbit. The fence in the statement stands: the
headline claims (1) and (3) consume only the orbit-scoped statement,
and (2b) is stated separately so it can be attacked separately.

## Step 5 (Regime consequences on C)

Let a divergent positive C-orbit have window discrepancy bounded
above by some W (integer without loss of generality -- enlarge). By
Lemma S(d) its Syr trace has R_j <= 6^W for all j; by Lemma S(b)/(c)
the trace is a divergent Syr orbit with pairwise-distinct values; (1)
makes the band false at p = p*(x_0, W) -- contradiction. So no
divergent positive C-orbit has window discrepancy bounded above. By
the trichotomy frame (L44(v), plain text): the crash stratum and
regime II proper both REQUIRE window discrepancy bounded above, so a
divergent positive orbit realizes neither; the remaining case, regime
I (window discrepancy unbounded above), holds. QED (3).

Alignment of the two window conventions: L44's regimes are defined by
ALL-window discrepancy; the band hypothesis killed here is the PREFIX
form (windows with left endpoint 0 -- anchored at the first odd term
per Lemma S(d) for a general C-orbit). Prefix windows are windows, so
bounded-above all-window discrepancy implies bounded-above prefix
discrepancy, and killing the weaker prefix form kills the
bounded-above strata a fortiori. The quantifier direction matches:
the target quantifies over divergent positive C-orbits, and Lemma S
transports exactly that class to the Syr side and back, with the
multiplier identification M = 6^D = 3^k/2^e shared by both
conventions.

## Sign checks

1. **Order/integrality consumed exactly once -- in the exclusion
   machinery.** Within the floor-vs-cap tension that performs the
   exclusion (Steps 1-4 run on a relaxed orbit: real x_j > 0,
   distinctness as hypothesis), Step 2's packing floor is the unique
   discreteness consumption, entering through L63(ii) and nowhere
   else. Hypothesis BOOKKEEPING outside the tension also touches
   integers -- Lemma S(a)'s all-even-tail impossibility and L29(i)'s
   pigeonhole consume integrality/positivity, but only to convert
   "divergent" into the distinctness hypothesis, never to exclude;
   and Step 1's floor direction consumes positivity (division by
   x_0 > 0, the +1 sign of the additive channel).
2. **The -1 analog dies by positivity, separately.** For
   (a, b) = (3, -1) (equivalently 3n + 1 on negative integers) the
   L92 identities are map-generic with b/a = -1/3:
   y_p = x_0 - (1/3) sum_{j<p} R_j^{-1} -- the additive channel
   points DOWN, so no linear lower floor forms; independently, the
   per-step factors (1 - 1/(3 x_j)) < 1 make the product P_p^- < 1,
   so the linear-vs-sublinear tension above 1 never arises. Two
   failures, both sign-rooted; no conclusion of this page transports
   to the -1 side. (Machine checks: the b = -1 identity and the
   per-period products 2/3, 8/9, 2048/2187 < 1 on the three 3x-1
   Syracuse cycles {1}, {5, 7}, {17, 25, 37, 55, 41, 61, 91}.)
3. **Eventually periodic orbits exit via repeated values.** The
   distinctness hypothesis fails on them and NOTHING is claimed --
   exactly where the 3x-1 Syracuse cycles live (machine check:
   periods 1, 2, 7), and where every convergent 3x+1 orbit (the
   {1, 4, 2} C-cycle) lives. Cycle exclusion is neither attempted
   nor implied.
4. **5x+1 control (nothing over-excluded).** The identities are
   map-generic; for (a, b) = (5, 1) the believed-divergent orbit of
   7 has R_j = 5^j/2^{e_j} crossing 6, 6^2, 6^3, 6^4 at j = 4, 7, 9,
   14 on the computed prefix -- the conclusion shape (D_j growing),
   not the hypothesis. The theorem forbids only BAND-CONFINED
   divergence; genuine 5x+1 divergence is drift-driven with
   unbounded-above discrepancy and is correctly untouched. (The
   packing argument itself transports to (5, 1) with 1/5-constants
   and yields the same shape kill there -- compatible: divergent
   5x+1 orbits are regime I in their own gauge. This theorem is a
   divergence-SHAPE kill, never a convergence proof, on any (a, b).)

## What this proof does not deliver

No bound on how regime-I excursions are realized beyond the corridor
demand (2) --
[[theory/g2_divergence/b1/L192_bs4_excursion_profile/_index|L192]] is that
demand read as a kill-only instrument. No emptiness of regime I. No cycle
exclusion. No transport of any exclusion to 3n-1 or 5n+1. The
corridor constants are certified but not sharp: the machine leg's
marginal-band control shows the true linear-floor/packing crossing at
(x_0, W) = (1, 1) is p = 22 against the certificate p* = 59.
