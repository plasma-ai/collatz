---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/x0_pin_sieve
desc: |
  Open route: the x0-pin sieve -- the quotient-class law pins the moving
  quotient of the depth-r transfer integer to the single class -rho_r
  mod D_r, so at a chosen shallow conductor exceeding the realized
  cycle-minimum window the pin class either misses the window
  (realized-cycle exclusion) or forces one exact candidate. Exact demos
  on record (empty candidate set at the first level; twin-consistent).
  Cell-sign fence recorded: the sieve's plus-side consumption reads
  only Delta > 0 cells -- at a Delta < 0 cell a positive carry has a
  negative moving quotient and the positive-window comparison is
  vacuous. The hard step is stated honestly: all-j uniformity is NOT a
  finite-orbit pigeonhole -- the ladder recurrence mod D_r is
  nonautonomously CF-driven -- and needs new modular structure of the
  digit stream. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-30T06:39:32Z
updated: 2026-07-30T18:00:19Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/x0_pin_sieve

[[spine_potential/L526_no_nontrivial_t_cycles/routes/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/x0_pin_sieve/evidence/_index|evidence/]]: Evidence for the x0-pin sieve route: the exact first-level demo
(empty candidate set at j = 5 through D_4 = -7153) and the
twin-consistency control, the executable witness record for the
nonautonomy obstruction to any finite-orbit uniformity shortcut, and
the cell-sign preflight fixing the Delta > 0 cell fence.

***

**Status: open.**

A realized-cycle exclusion instrument on L526's cycles ground, at
conductors doubly-logarithmically small in the level: the moving
quotient of the depth-r transfer integer is not free -- it lies in ONE
residue class at the shallow conductor, and the class either misses the
realized window or names a single testable candidate. Tier-0
throughout; tiers below are read live from `math/lemmas.md`.

Instrument-class distinction (argued against the nearest neighbors):
[[spine_potential/L526_no_nontrivial_t_cycles/routes/quotient_t_slice_pipeline/_index|the
quotient t-slice pipeline]] reads the collapsed representative's
quotient through the staircase at the DEEP conductor (slice structure);
this route pins the moving quotient's CLASS at a chosen SHALLOW
conductor and consumes the realized-cycle window -- different object,
different consumption. The corner kills door records no
shallow-conductor class-avoidance idea; this is a new instrument class
on the ladder, owned by no door.

## The chain

1. **The cycle-equation ground (held).** Any nontrivial T-cycle is a
   cell (K, A) hit D | rho(w') with positive staircase rho -- L2
   (tier 2). Every object below speaks through this stratum.
2. **The quotient-class law (exact, elementary).** For a word w' at
   cell (q_j, p_j) and any depth r with gcd(D_r, D_j) = 1: if
   D_j | rho(w'), then the transfer integer
   C := rho(w')·D_r - rho_r·D_j factors EXACTLY as
   C = (x_0·D_r - rho_r)·D_j with x_0 = rho(w')/D_j -- so the moving
   quotient lies in the SINGLE class -rho_r (mod D_r). (Two lines:
   (x_0·D_r - C/D_j)·D_j = rho(w')·D_r - C forces, by coprimality,
   D_r | x_0·D_r - (C/D_j + rho_r) -- the class is pinned.) Pinning is
   not bounding -- the moving-quotient obituary on this ground is
   honored, not evaded -- but the deep Archimedean obligation becomes a
   shallow-conductor single-class avoidance problem. Conductor-ladder
   arithmetic rides L618 / L337 (tier 0, read live).
3. **The sieve (held window, tier 1).** The realized cycle-minimum
   window is the T = F / Theorem S window (L371/L372, tier 1). Fix a
   shallow conductor D_r with q_r >~ log_3(q_j q_{j+1}): then |D_r|
   exceeds the window length, so the pin class -rho_r (mod D_r) either
   MISSES the window -- realized-cycle exclusion at that word -- or
   forces a single exact candidate, testable by one comparison. One
   modular inversion at a small modulus replaces work at the level
   conductor.
4. **The demos (exact; evidence below).** At j = 5 through
   D_4 = -7153: rho_5 = 537924426458212707509,
   D_5 = 420491770248316829, pin class
   rho_5 · D_5^(-1) ≡ 4541 (mod 7153), window (0, q_5 q_6] =
   (0, 2173] -- the candidate set is exactly EMPTY (a 4-digit-modulus
   inversion replacing work at the 59-bit conductor). Twin honesty
   control: for the 3x-1 17-cycle (rho = 2363 = 17·139, D = -139), the
   pin classes are 4 (mod 13) and 17 (mod 7153), both consistent, and
   the realized x_0 = 17 INHABITS its window -- the sieve excludes
   nothing on the twin, exactly as an honest instrument must.
5. **The hard step, stated honestly (open -- the route's standing
   obligation).** All-j uniformity at fixed D_r does NOT reduce to a
   finite-orbit pigeonhole: the ladder recurrence mod D_r is
   NONAUTONOMOUSLY driven by the fresh CF digits a_n -- the same
   modular state has different successors under different digits, so
   there is no fixed transition map on the pair
   (rho_j mod D_r, D_j mod D_r) -- and finite range alone does not
   imply eventual periodicity (on record: a two-valued sequence,
   the indicator of powers of two, with finite range and no eventual
   period). A uniform statement must prove new modular structure of
   the CF coefficient stream of log2 3: a finite transducer taking the
   digit residue as explicit input with a safety proof over every
   reachable transition, or a special theorem for that digit stream.
   A finite table mod D_r remains legitimate for any fixed bounded-j
   horizon. Gap owner: this route (nothing published does this step);
   any claimant prices it before consuming the sieve uniformly.

## First probe (posed, and first leg run)

The avoidance census at D_4/D_5 across the area-3 stratum at
j in {8, 10}, reading survivor structure: what fraction of pin classes
miss the window, and whether survivors cluster. The j = 10 leg keeps
out of the j = 8 in-cell frame ground -- the sieve is a different
instrument class and reads only pin-class-vs-window membership, never
frame certificates.

**Run record (connected sharpening; exact arithmetic).** The census
was run on the CONNECTED area-3 sharpening -- every fixed-cut interior
three-consecutive-unit configuration plus both mixed 2+1 families --
which is a finite sharpening, not the full non-adjacent stratum (the
open leg below). Results: at D_4 = 7153 the window
1 <= x_0 <= q_j q_{j+1} is WIDER than the modulus, and all 1,449 j = 8
rows and all 69,765 j = 10 rows land with multiple in-window
candidates (zero misses) -- the conductor-depth condition
q_r >~ log_3(q_j q_{j+1}) genuinely binds, exactly as stated above. At
|D_5| = 420,491,770,248,316,829 every one of the 71,214 rows MISSES
the window: 100% measured exclusion on the tested families. The twin
control is inhabited exactly as the sign law demands: the twin's pin
class is 17 at both conductors -- its realized x_0 = 17. What this
buys: evidence-grade support for the sieve mechanism at correctly
sized conductors, on a finite connected sharpening.

**Cell-sign fence (exact; sign_preflight evidence below).** The cells
that census posed sit on the wrong conductor side: at j = 8,
2^1054 < 3^665, and at j = 10, 2^50508 < 3^31867, so
D_j = 2^{p_j} - 3^{q_j} < 0 at both (CF parity alternation — even j is
the Delta < 0 side in this indexing, as j = 5 is the Delta > 0 side).
A positive carry rho(w') then forces the actual moving quotient
rho(w')/D_j NEGATIVE before any residue arithmetic, so membership of
its pin class in the positive realized window 1 <= x_0 <= q_j q_{j+1}
is not evidence about plus-side realized cycles — positive cycles
force 2^n > 3^k (L2, tier 2, read live). The connected-family record
above therefore stands as a mechanism demonstration (the modular
arithmetic and the conductor-depth condition behave exactly as
stated), but its 100% window-miss rate at D_5 carries no plus-side
exclusion content; the j = 5 demo, at a Delta > 0 cell, is unaffected.
The twin control transports unchanged (pin classes 4 mod 13 and
17 mod 7153 inhabit the realized x_0 = 17). The honest open leg,
re-posed: the non-adjacent family census AT Delta > 0 cells (odd j in
this indexing), the conductor/window pair re-priced there, and
survivor structure at any conductor/level pair that leaves in-window
survivors.

## Honest scope and what a landing buys

Scope: strata only, never a full cell fiber (pigeonhole); a
REALIZED-CYCLE statement, weaker than formal divisibility -- stated
plainly. A landing buys realized-cycle exclusion for Cond_r-failing
levels at doubly-logarithmically small moduli, where the campaign's
missing repulsion becomes finite per conductor -- relocated, not
evaded.

## Lens, twin, fences

Lens: joint -- the Archimedean window (tier-1 carriers L371/L372)
consumed together with the pin congruence (finite place). Sign-site:
rho-term positivity and Delta > 0 selection make the realized window
two-sided; the +1 enters through the window's carriers. Twin: verified,
not argued -- the pin transports to the 17-cycle verbatim and excludes
nothing there (demo 4 above). Fences: L5 (the window is never consumed
alone -- always jointly with the pin congruence); L118 (the closure
congruence is coupled to the conductor-size window by construction);
L167 (per-cell exclusion, no descent language); the moving-quotient
obituary honored (pinning is not bounding); saturation pricing does not
apply verbatim -- the pin conductor is coprime to D_j, not a divisor
of it.
