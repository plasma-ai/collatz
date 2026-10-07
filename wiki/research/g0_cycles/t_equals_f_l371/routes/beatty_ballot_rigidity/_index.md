---
name: research/g0_cycles/t_equals_f_l371/routes/beatty_ballot_rigidity
desc: |
  Open route, candidate theorem (tier 0): at every Delta > 0 convergent
  cell, cycle minima's even-step schedules are Beatty-ballot paths
  i_j >= floor(cj), the UNIQUE dip forced at the terminal step at
  depth the rotation's one-sided record {c E_n} = delta_n(c-1),
  interior dips excluded with margin > 2. Substrate for the
  budget-weighted Sturmian cocycle (toy-probed; its growth-constant
  enclosure failed its bar) and the Z/p omission fiber probe.
  Companions: avg deviation >= 112.9778 at the corner window,
  Var(d) >= 1/12 - o(1). Lead language.
tags: []
sources: []
status: open
created: 2026-07-30T13:25:00Z
updated: 2026-10-07T22:30:23Z
---

# research/g0_cycles/t_equals_f_l371/routes/beatty_ballot_rigidity

[[research/g0_cycles/t_equals_f_l371/routes/_index|..]]

***

**Status: open.**

The exact lattice form of the cycle-minimum schedule constraint at
convergent cells, filed on
[[theory/g0_cycles/L371_t_equals_f/_index|L371]] (tier 0, read live) because
it is the T = F strip machinery's schedule side sharpened to its
integer skeleton -- the continuous deviation floor of the
schedule-deviation lead upgraded by a lattice trichotomy and a
continued-fraction record argument. Tier-0 throughout: the rigidity
statement is a lead until its evidence leg and an independent
re-derivation land.

Setting (fixed by L371's frame): corner cell
(K, A) = (205632218873398596256, 325919355854421968365),
E = A - K even steps at times i_1 < ... < i_E, c = log_{3/2} 3 =
2.70951129135145477697..., deviations d_j = i_j - c(j-1), ballot floor
d_j > c - 1, delta = A - K log2(3) = 1.2841075422647379444e-22, and
(3/2)^{c-1} = 2 exactly (the forbidden-deduction wall of the
schedule-deviation lead, honored throughout -- nothing here attempts a
terminal-run length bound).

## The rigidity statement (candidate theorem)

At every Delta > 0 convergent cell (q_n, p_n), every cycle minimum's
min-rotation word has even-step schedule satisfying

    i_j >= floor(cj)  for 1 <= j < E_n,   and   i_{E_n} = floor(c E_n) - 1,

i.e. in integer coordinates h_j := i_j - floor(cj): h_j >= 0 for
j < E_n and h_{E_n} = -1 with barrier equality -- the deviation path is
a first-passage-at-exactly-E_n path of a Beatty ballot, its unique dip
forced at the terminal step, of depth exactly the rotation's one-sided
record. The proof needs only three ingredients, each elementary once
stated:

1. **The exact minimum barrier.** With Y_k = 2^k(x_k + 1)/3^{f_k} (odd
   steps leave Y invariant; an even step at time i adds 2^i/3^{f_i}),
   closure gives B_A = (x+1)/T, and x_k >= x for all k is EXACTLY
   S_j := sum_{l<=j} (2/3)^{d_l} >= (x+1)(2 (2/3)^{d_j} - 1) for every
   j, with equality at j = E. Unconditional consequences at any
   Delta > 0 cell (only closure, minimality, x > 0): d_j > (c-1) -
   delta(c-1) strictly for every j < E (the ballot floor's exact slack
   is delta(c-1) ~ 2.1952e-22, the one-bit slack of the cell in
   deviation units), and the terminal deviation is FORCED:
   (2/3)^{d_E} = (1 + 1/T)/2 exactly, the floor attained with equality
   exactly once, at the terminal step.
2. **The lattice trichotomy.** d_j lies in Z - c(j-1), so with
   h_j = i_j - floor(cj): h_j <= -2 is impossible at any j; h_j = -1 at
   j < E is possible only if {cj} < delta(c-1) (the dip must fit inside
   the one-bit slack); h_E = -1 is forced.
3. **The record inequality (resonance).** c = theta/(theta - 1) is a
   GL_2(Z) image of theta = log2(3), so their continued fractions share
   a tail. Three exact facts, machine-checked (no evidence script is
   retained; the certified leg is item (i) of the section below): the
   even-step counts of the Delta > 0 cells are exactly the convergent
   denominators of c
   (E_n = q'_{n-1}, checked n = 1..45); the terminal slack is the
   rotation's own record, {c E_n} = delta_n(c-1) exactly (verified at
   the corner to 28 digits); and min_{j<E_n} {cj} = delta_n(c-1) +
   |eta_{n-2}| > 2 delta_n(c-1) always (eta_m the signed convergent
   errors of c) -- NO interior dip can ever fit. Computed margins run
   2.02-223 across the ladder n = 3..47, all > 2; corner margin
   38.2489; the corner's exact interior minimum is {cj} = 8.3964e-21 at
   j = q'_40 against slack 2.1952e-22.

Mechanical validation at cell (5,8) (Delta = 13, E = 3): among all 20
weight-8 words with a_1 = 1, exactly the 7 whose rational fixed point
is the orbit minimum have h-path (h_1 >= 0, h_2 >= 0, h_3 = -1), and
every non-minimum word breaks the pattern -- the converse direction has
teeth at word level.

## Companion inequalities riding the filing

- **Mean-deviation (area) bound**, one line via Jensen on the pin's E
  terms, with the corner window's B_A <= 1.5339169160...:
  avg_j d_j >= log_{3/2}(E/B_A) >= 112.977881 -- a strict strengthening
  of the recorded max-form corollary (max >= mean), equivalently the
  whole word is odd-front-loaded by more than 112.977 time-units per
  even step ON AVERAGE (not >= 112.98: the bound is 112.97788...).
  Sign-honest: the twin cycle {5,7} saturates its own twin-Jensen with
  equality.
- **Variance floor (anti-concentration)**: for any admissible word,
  Var_j(d_j) >= 1/12 - O(D_E) (D_E the discrepancy of {cj}) -- the
  integer parts cannot cancel the forced fractional-part spread
  (numerically min_m avg dist^2 = 0.083331 vs 1/12 = 0.083333...), so
  Jensen is never tight: the first-order pinch provably loses a
  positive amount. REFINE NOTE (open, named obstruction): the +0.0168
  quantification of the Jensen defect is NOT a theorem -- the third
  moment of d is right-skewed with the wrong sign for the naive
  second-order Taylor; the honest route is fourth-order Taylor with a
  signed-third-moment hypothesis, or conditional Jensen over h-levels.
- **Dead sub-family, fenced by its corpse**: no second-order
  (Beatty-discrepancy) resurrection of the terminal-run bound exists --
  the maximal descent rate of h over any m-window satisfies
  floor(c(j+m)) - floor(cj) - m < (c-1)m + 1 STRICTLY (computed
  supremum over 2e6 windows: 1.0000, approached never attained), so
  floor-function fluctuation buys a bounded factor < 3/2, never a
  growing wedge. The exact cancellation (3/2)^{c-1} = 2 survives at
  second order; the whole sub-family "beat the wall by discrepancy" is
  dead.

## What it buys (the posed sub-problem)

(i) **The certified evidence leg**: exact-integer CF-ladder check of
the record inequality min_{j<E_n}{cj} > 2 delta_n(c-1) over all upper
n <= 45 on the certified 530-term ladder of
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]] (tier 1), every check
exit-determining. (ii) **Independent re-derivation** of the
barrier-equality trichotomy. Then mint as the rigid substrate (id from
the parent's block). What the substrate makes well-posed: the
budget-weighted Sturmian cocycle (the census transfer matrices with a
fugacity marking budget mass, driven by the Beatty word of c, whose
Lyapunov curve would convert the census route's MEASURED growth
constant into a PROVEN enclosure -- cell-n truncation at E_n = q'_{n-1}
makes the CF renormalization exact, since cell n's ballot system
contains cell (n-2)'s as its renormalization prefix), and the Z/p
omission fiber probe (the demanded residue evolves along ballot paths
by an affine skew product on Z/p driven by the same Sturmian base --
"reach misses the residue" = non-surjectivity of the ballot-constrained
path image). Both consumers have been toy-probed on this substrate, exact
arithmetic throughout: the CF-block renormalization identity
(P_n = P_{n-2} P_{n-1}^{a_n} on the standard-word transfer products)
passed
entrywise at all seven tested recurrence levels -- the identity that
makes certified interval products along the CF ladder possible -- while
the R = 4096 fugacity-weighted enclosure failed its own drift-width bar
(0.0157614... > 0.01176; an implementation-level negative: z > 1
rounded partition functions lack an ordering theorem, and the exact
unweighted grid at R = 65536 does beat the drift width). The Z/p fiber
probe at eight toy conductors found NO coset or subgroup trapping:
seven primes saturate fully under the ballot+budget constraints, the
eighth (2^19 - 1) covers all but six residues at depth 32 with the
deficit shrinking 18,181 -> 1,156 -> 6 across the last three depths and
no additive or multiplier-coset structure on the missing set -- and the
constrained walk covers MORE residues than its unrestricted control at
comparable sample size, the opposite of Sturmian-block localization.
Ladder-uniformity comes free: the margin > 2 holds at
every upper cell, so any instrument built on the rigid ballot inherits
uniformity in n; what is NOT uniform is the budget pin's window
(per-cell Hercher input) -- a window-free budget wall is the named,
unowned gap.

## Lens

Sign-site, three named entries: the (x+1) in the pin (the Y-process
GAINS budget at c = +1 and LOSES it at c = -1); Delta > 0 corner
selection (which cells carry the Beatty FLOOR rather than the twin's
ceiling); and the terminal-equality direction (first passage from
above). Twin answer VERIFIED: on 3x-1 the same derivation gives a
decreasing Y, the minimum condition becomes a budget CEILING, and the
genuine twin cycles satisfy the mirrored law (validated at {5,7} and
the 17-cycle at (7,11), 4/4 even steps). The rigidity law itself is a
positional structure law -- it constrains positions and excludes
nothing alone, so it correctly does not contradict the twin's inhabited
cells. Fences by name:
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]] -- consumes
positional structure and the integer lattice, exactly the consumption
L5's row leaves open (position-using arguments are not barred);
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] -- not a
fixed-modulus local predicate; the floor is a global-schedule statement
coupled through closure (L118(C)'s required coupling is the pin,
carried explicitly);
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] -- no
monotone certificate;
[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|L575]](iii) -- no
word family proposed (the law constrains ALL candidate words;
coordinates are complementary to L575's letter-position caps:
h_1 = s_1 - 2 in [0, 70] under L575's s_1 <= 72 cap, which is proved
for cycles whose minimum lies in the corner window -- no conflict);
the corner_window bar -- score ZERO by construction, not an
instrument, stated per the L573/L574 precedent; christoffel_extremality
(dead row) -- one-sided best-approximation records only, no
Christoffel/extremal-word import; q_deformation (dead row) -- no
deformation program; the census -- named as the
consumer of the exact-floor form, never re-posed.

## What would upgrade this

The two evidence legs above landing green, then a non-author audit of
the minted substrate. Literature position (as checked to date):
the three-distance/record machinery is textbook CF theory (Sos; van
Ravenstein; Alessandri-Berthe), and
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188]] (tier 0)
carries the two-sided inhomogeneous theory for theta -- the record
argument here is the one-sided homogeneous cousin, no statement
overlap, and the certified ladder is directly reusable as the evidence
substrate. Irrational-slope Beatty-path enumeration at non-quadratic
slopes has no published exact theory; the resonance identity
({c E_n} = delta_n(c-1), E_n = c's own convergent denominators,
terminal dip = one-sided record, interior clearance >= 2x uniform)
appears stated nowhere in or out of the corpus -- genuinely new as an
organizing statement; the rigor is elementary CF algebra.
