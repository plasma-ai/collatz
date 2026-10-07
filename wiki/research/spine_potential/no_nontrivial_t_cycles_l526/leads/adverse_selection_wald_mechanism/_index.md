---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/adverse_selection_wald_mechanism
desc: |
  Open lead: the corner census's adverse-selection correction has a
  mechanism — descent+budget survivors are Cramer-tilted meanders,
  kill cost obeys a Wald first-passage identity, and five production
  numbers reproduce with zero fitted constants. The (v,B)-grid half
  is adjudicated: no multiplicative bridge exists, and the growth
  exponent has a candidate determination H_2(log_3 2), certified
  band. The optional-stopping note is the missing half of a
  theorem-grade curve. Lead language throughout.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T13:25:00Z
updated: 2026-10-07T20:58:26Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/adverse_selection_wald_mechanism

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/adverse_selection_wald_mechanism/evidence/_index|evidence/]]: Exact evidence for the lead's (v,B)-grid adjudication, sign-neutral
class bookkeeping throughout: main.py certifies the rate theorem
lim h^-1 log2 N_h = H_2(log_3 2) with the corrected band and the
production-integer reproductions; bridge_horns.py closes both horns
of the multiplicativity question with exact integer witnesses;
uniform_c.py prices the uniform-constant variant that would still
deliver a finite-to-asymptotic bridge.

***

**Status: open.**

The mechanism behind the conditional remainder cost estimate of
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/_index|the
return-time census path]], filed as a LEAD beside that route --
deliberately not a route of its own: its chain to the kill is the census
path's chain, and what is distinct here is the cost mechanism, not a
mechanism of exclusion. An instrument for the census route.
Tier-0 throughout. Corrected 2026-10-07: the word-descent cut was
attributed to L619, which supplies only the budget predicate and
excludes the descent branch from its statement.

The bar this serves, as the routes shelf states it: the whole-window
kill is a finite computation with a rigorous cost bracket of
[2^56.15, 2^64.44] class operations, never a finite-horizon theorem
(the all-odd class walls every horizon h <= 72). The bracket's
endpoints are exact DPs; the remainder trajectory between them is
MEASURED. This lead's content is that the measured law has a mechanism
with an exact identity at its center, so the whole conditional cost
curve can become theorem-grade -- the decision whether to run the
whole-window computation currently leans on sampling.

## The mechanism

Model: depth-h census classes are parity words of length h
([[theory/g0_cycles/L118_joint_local_blindness/_index|L118]](A) dictionary,
tier 0); class measure fair iid bits; kills the EXACT pair of the
census sieve: word-descent 2^k > 3^{f_k} (the implemented descent cut,
which L619 expressly does not cover), and the budget inequality of
[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|L619]] (tier 0)
with its exact integer recursion and threshold
(D+1)/t_0 = 0.533916916026502614...

- **Survivors tilt to the cycle density.** Conditioned on surviving both
  cuts to depth h, the empirical odd-share of the prefix descends
  0.752 / 0.720 / 0.691 at h = 25/40/70 toward the Cramer tilt
  p* = 1/log2(3) = 0.6309 -- the corner cell's own odd density K/A to
  within 2.5 x 10^-43. Survivors are walks Doob-conditioned to look
  locally like cycle words.
- **Survivor height is a budget-reweighted meander.** E[v_h | survive]
  (bits) measured 4.79 / 5.68 / 6.68 at h = 25/40/70 against the free
  Brownian-meander law sigma* sqrt(pi h / 2) = 4.79 / 6.06 / 8.02 with
  sigma*^2 = p*(1 - p*) (log2 3)^2 = 0.585: exact at h = 25,
  increasingly suppressed by the budget conditioning at larger h (the
  budget cut penalizes paths that linger low). The suppression is why
  measured remainder costs grow slower than sqrt(h).
- **The kill cost is an EXACT Wald identity.** For a uniform member of
  a surviving depth-h class the continuation is free fair bits, and
  optional stopping gives, with no approximation:
  E[post-h odd steps to descent | survive] =
  (E[v_h | survive] + E[overshoot]) / (2 (1 - log2(3)/2)) -- slope
  1/(2 x 0.20752) = 2.4094 odd steps per bit of survivor height;
  measured mean overshoot 0.42 bits. Per-height buckets at h = 40:
  measured 8.54 / 11.87 / 15.48 / 19.33 / 23.20 against predicted
  8.24 / 11.85 / 15.47 / 19.08 / 22.70.

**Five production numbers reproduced with zero fitted constants.** The
independent word-level tree walk with the two exact cuts leaves 111,623
surviving classes at depth 25 -- byte-identical to the census route's
recorded per-2^25-block count; per-level survivor ratios drift
1.801 -> 1.817 (h = 25 -> 30), reproducing the recorded growth
1.8113 -> 1.82306; the flat mean reproduces as a first-passage constant
(3.4918 +- 0.003 word-level vs the recorded window-measured 3.4956);
the conditional remainder costs land 12.85 +- 0.16 / 14.89 +- 0.34 /
17.22 +- 0.63 at h = 25/40/70 against the route's recorded
12.63 / 14.84 / 17.20 (within Monte-Carlo error at all three anchors);
and the budget-RACE continuation (kill = descent OR budget-fire) costs
6.11 at h = 25 -- the route's own recorded "6 odd steps per deep
survivor" rate.

**The candidate law this assembles.** Under the uniform class measure
with the exact descent+budget cuts: (i) survivors are Doob-conditioned
walks whose letter law tilts to 1/log2(3); (ii) their height is a
budget-reweighted meander, Theta(sqrt h), upper-bounded by the free
meander; (iii) the conditional remainder cost equals
(height + overshoot)/(2(1 - log2(3)/2)) exactly (Wald); (iv) hence
remainder costs grow ~ C sqrt(h), are never O(1), and the census must
run to class degeneracy -- no finite horizon closes it, and the flat
mean understates remainders by exactly the meander factor. Clause (iii)
is proof-grade now; (i)/(ii) are standard-technique candidates (Cramer
tilt + conditioned-walk limit theory, with the budget reweighting the
new ingredient); (iv) is their corollary. This converts the
corner_window door's second-amendment conditional-cost rule from a
measured correction into a mechanism with an exact cost formula.

## What it yields, and the posed sub-problem

(i) **The one-page optional-stopping note**: the Wald clause (iii) at
proof grade, unconditional. (ii) **The monotone (v,B)-grid sandwich
certificate**: two-sided PROVED bounds on the surviving-class growth
rate (measured 1.8113 -> 1.823).

The grid-sandwich clause is adjudicated: the finite-to-asymptotic
bridge it waited on is dead in both directions, with exact integer
witnesses, and the asymptotic growth exponent has instead a candidate
exact determination that needs no bridge at all. Sign-neutral
bookkeeping throughout -- no cycle-exclusion claim of any kind, at any
strength (Lens below). Evidence for every certified number in this
clause: evidence/main.py (anchor, grid sandwich, band, h = 2000
certificate, planted control), evidence/bridge_horns.py (both
witnesses, the violation scan, the h = 70-72 wall enclosures, the
finite-size-shape refutation, an independent band re-certification),
evidence/uniform_c.py (the uniform-constant cells) -- all three exit 0,
each with a planted control that exits nonzero.

**The bridge is obstructed in both directions -- exact witnesses.**
Write M_n = N_{n+2} for the number of n-letter continuations after the
forced prefix (production words begin 11, the L619(ii) x == 3 (mod 4)
cylinder; under this convention the exact recursion reproduces the
111,623 anchor). In (v, B) coordinates an odd letter sends
(v, B) -> (v + log2(3) - 1, B) and an even letter sends
(v, B) -> (v - 1, B + 2^{-v}) -- the even-step payment at time k is
exactly 2^k/3^{f_k} = 2^{-v_k}, a function of the current height alone
-- so the state order v >= v', B <= B' monotonically enlarges every
continuation set. Scalar submultiplicativity fails: exact enumeration
gives M_4 = 5 and M_8 = 31 > 25 = M_4^2 -- the all-odd four-letter
endpoint alone supplies 14 of the 31 continuations against 5 from the
start state; accumulated height is continuation credit a scalar
product discards. Supermultiplicativity fails too: M_2 = 3 < 4 =
M_1^2; and it must fail, since M_1 = 2 under a supermultiplicative law
would force rate >= 1 bit per letter against the ceiling below, whose
exponent H_2(p*) = 0.9499555... is below 1. An exact scan of all
pairs a + b <= 27 finds 43 violations of one sign and 139 of the
other (smallest by depth: (1,1) and (4,4)). One fact read twice: the
budget B is a consumed, non-renewable resource (concatenation adds
consumption -- two separately surviving halves can each spend most of
(D+1)/t_0), while the height v is accumulated credit (concatenation
adds credit); a scalar count carrying one resource of each kind is
multiplicative in neither direction. Fekete's lemma is therefore
unavailable in both directions. The uniform-constant variant
N_{a+b} <= C N_a N_b -- the one remaining shape that would still
bridge -- has certified lower bounds on any valid C climbing
6.56 -> 190.9 across a + b = 20 -> 120 (computational evidence of
unboundedness, not a theorem: the proved brackets below are too loose
to decide it).

**The asymptotic rate needs no bridge -- candidate exact
determination.** With p* = log_3(2) = 1/log2(3) and H_2 binary
entropy, mu = 2^{H_2(p*)}:

    lim_{h} (1/h) log2 N_h = H_2(p*),  and  N_h <= (h+1) mu^h for
    every h >= 2 (an all-depth ceiling, not only a limit).

Upper leg: terminal survival alone forces 3^{f_h} >= 2^h, i.e.
f_h >= ceil(p* h) (no positive powers of 2 and 3 coincide); binomial
coefficients decrease beyond p* h > h/2, and C(h,k) <= 2^{h H_2(k/h)}
follows from a single term of the binomial theorem -- exact, no
Stirling, no local-limit step, no relaxation of the integer count.
Lower leg (the one new device -- the exact budget cut is
RATE-TRANSPARENT): prepend an all-odd climb of m = O(log h) letters,
m least with h (2/3)^m < (D+1)/t_0, to a cyclic rotation, taken after
the last minimum, of any length-(h-m) word with ceil(p* (h-m)) odd
letters. Every tail prefix then has positive height, so every
even-step payment is (2/3)^m 2^{-(tail height)} <= (2/3)^m and the
exact integer budget predicate holds strictly at every prefix; the
rotation and the matching type bound
C(n,f) >= 2^{n H_2(f/n)}/(n+1) cost only polynomial factors. The
classical ingredients (cycle-lemma rotation, exact finite-n type
bounds, Chernoff-tilt shape at the zero-drift density p*) are
re-derived in exact form, none of them new; the load-bearing new step
is the climb's rate-transparency, which shows the budget cut -- the
constraint that made this census look asymptotically intractable --
costs only a subexponential factor.

**The corrected band (CERTIFIED), replacing the dead 1.84 proposal.**
Exact rational interval arithmetic certifies

    9659065/5000000 < mu < 9659066/5000000,
    i.e. 1.9318130 < mu < 1.9318132.

Every proposed asymptotic ceiling below mu is dead outright -- the
1.84 proposal included: the h = 2000 climb certificate below already
has 2000-th root > 19/10 by pure integer comparison. The ballot line
previously recorded here (words of length h number <= 1.931888^h,
Chernoff at theta* = 0.4881) stays valid as a rounded ceiling --
1.931888 exceeds mu by 7.49 x 10^-5 -- but it is not the exact rate.

**The finite grid remains the tight instrument, and its certified
ratios climb.** The directed budget grid is sound as a finite
enclosure: the ceil-rounded grid over-charges every payment and so
counts a subset of true survivors (lower bound), the floor-rounded
grid under-charges and retains every true survivor (upper bound),
height and odd count exact in both. At R = 65536, depth 40, the
certified one-step enclosure is N_40/N_39 in
[921637746/500674187, 921887483/500542349] =
[1.8407934..., 1.8417771...] -- the four production integers of
record, reproduced -- the depth-25 anchor reproduces exactly, and a
word-by-word audit of all 573,162 descent-surviving depth-25 words
confirms both rounding directions. At R = 16384 the certified
one-step enclosure rises above 1.85 at h = 60 and above 1.90 at
h = 120; at the census route's own wall,

    475079066376554891 <= N_72 <= 476122401436096733

(a 0.0032-bit window), with N_72/N_71 certified above 1.88. The
separate exact climb certificate at h = 2000 (m = 21, n = 1979,
f = 1249) has 2000-th root > 19/10. So the certified finite local
ratios UNDER-estimate the eventual rate and are still climbing at
h = 120 -- the old re-estimation direction ("upward") was right and
terminates at mu. The stretched-exponential finite-size shape
N_h ~ C mu^h 2^{-c sqrt(h)} is refuted: at c = 0.87 its one-step
ratios are certified to be at most 1.8617 at h = 60 and 1.8803 at
h = 120, both strictly below the certified lower endpoints 1.8745
and 1.9003, and the proved lower bound forces a polynomial, not
stretched-exponential, prefactor. (The prefactor's exact order is
open; nothing here is a monotonicity claim about per-level ratios,
which are not monotone: M_1 = 2 exceeds mu.)

**The entropy-cone sentence is withdrawn.** The exponent 0.8477509
cannot cap total N_h: H_2(p*) > 0.9499555 (certified), and the
h = 2000 certificate is a finite contradiction (its root exceeds
19/10 and log2(19/10) > 0.8477509, certified). Nor is it repairable
as written: 2^{0.8477509} = 1.7997... is a growth-rate-scale base at
the low end of this page's own measured band, while 2^{0.8570255} =
1.8113... is the log2(1.8113) scale it was compared against -- read
as a cap the sentence sat below the page's own measured growth (the
"margin stands" ran backwards), and read as an estimate the margin
comparison was vacuous. No restricted subcount carrying 0.8477509 is
defined anywhere in wiki/; a restricted referent may return only once
defined and proved.

**Fugacity: a scoped weighted theorem, and the two exact gaps.** The
proof extends to the terminal-height partition function
W_h(z) = sum_{survivors} z^{v_h}: for z >= z*, where z*^{log2 3} =
p*/(1 - p*) (log2 z* = 0.488077..., the recorded saddle theta* =
0.4881), its rate is log2(z^{log2 3 - 1} + z^{-1}), equal to
log2(mu) at z = z*. This does NOT instantiate the R = 4096 cocycle
above: that experiment's fugacity marks budget mass, not terminal
height, and no weight definition or executable probe for it exists
under this lead. The two exact gaps are (1) a weight-identification
theorem tying the cocycle's weight to a precise partition function
and (2) the ordering theorem for z > 1 rounded partition functions
(the unweighted inclusion order does not automatically order
cell-dependent weights). The recorded drift-width failure therefore
stays an implementation-level negative; no structural-void conclusion
is drawn.

**What the adjudication yields, measured.** Candidate-theorem-grade
control of the survivor-count exponent, an all-depth ceiling, and the
death of every sub-mu target -- and an honest measure of what it does
NOT yield at production depth: log2 of the certified enclosure on N_h
against the ceiling log2((h+1) mu^h) runs [29.7796, 29.7800] vs
43.3558 / [58.7209, 58.7241] vs 74.5866 / [103.1091, 103.1147] vs
120.9135 at h = 40 (R = 65536) / 72 / 120 (R = 16384) -- slack
+13.58 / +15.86 / +17.80 bits, where the grid pins log2 N_72 to a
0.0032-bit window. The census route's cost bracket is
growth-rate-free by construction (both ends exact word-DPs, its
optimum horizon set by the window width independently of the growth
rate), so this adjudication moves that bracket in neither direction.
What died is the hope that a sub-mu asymptotic ceiling could certify
the cost curve; what the instrument still needs is unchanged
and now isolated: clause (i)'s Wald note -- uniform conditional
height/overshoot cost law. The grid stays the exact local enclosure
engine; it is no longer asked to supply a bridge that cannot exist.

**Companion measurement riding the filing**: racing the exact
per-integer budget certificate (sound for excluding cycle elements by
L619, which consumes closure) against descent cuts the depth-70
remainder sweep 17.22 -> 9.39 odd steps, a ~45% reduction at the
census's optimum horizon; whether the degenerate-phase (h > 72,
singleton classes) accounting already races the budget is the checkable
question for the census route.

## Caveat (the census route adjudicates)

The grid certificate dies if the DEAD transfer_matrix_import ledger row
is read broadly. Checked against the grave as recorded: that row buried
the import of transfer-matrix SPECTRAL machinery as a KILL instrument;
this certificate is a two-sided numerical enclosure of a count the
census program already consumes -- cost accounting, not a kill --
and it falls under the census route's own named sharpening ("verify
the uniformity certificate at deeper horizons"). If the grave is read
more broadly, the grid mechanism dies with it; the Wald note
(i) survives either reading.

## Lens

Sign-site: the cost statement is word-level and sign-blind AS A COST
MODEL -- it kills nothing, so twin cycles falsify nothing. The +1
enters where the model touches integers: the budget carrier
b_A = (x+1) Delta (alpha-rigidity: the only affine telescoping
invariant offset is the map's own +1 -- offset alpha = c is forced at
the odd step), Delta > 0 cell selection, and term positivity of the
budget increments. Twin answer: the cost model transports to 3n-1 by
design (it assigns the twin's census the identical cost); at c = -1 the
telescoping offset flips to x - 1 and the even-step budget increments
change sign, so the EXCLUSION half breaks on the twin exactly at
rho > 0, as it must. Fences: L5 untouched (a cost estimate, never a counting
closer); L118 untouched (no fixed-modulus predicate claimed decisive);
L167 untouched (no decrease certificate); no word family designed
(L575(iii) not triggered); no census re-pose (it explains and sharpens
the census program's cost law; the pathmerge/mod-9 fence respected -- no
merged-orbit or predecessor cut used anywhere); all remainder numbers
conditional-on-survival by construction, per the door's second
amendment.

## What would upgrade this

The one-page Wald note filed and audited; independent verification of
the candidate rate theorem (its evidence is landed and re-runnable:
evidence/main.py, evidence/bridge_horns.py, evidence/uniform_c.py,
each exit 0 with a planted control exiting nonzero); the two fugacity
gaps (the cocycle weight-identification theorem; the z > 1 ordering
theorem); the census route's adjudication of the
transfer_matrix_import reading. Literature anchors: tilt + meander
theory is known (Iglehart; Bolthausen; Bertoin-Doney); the rate
proof's rotation step is the classical cycle lemma (Dvoretzky-Motzkin;
Spitzer) and its type bounds are the standard exact finite-n forms --
the load-bearing new step is the budget cut's rate-transparency under
an O(log h) all-odd climb; the published Collatz stochastic
literature (Terras; Everett; Lagarias-Weiss; Kontorovich-Sinai)
estimates stopping times of random inputs, never the conditional
remainder of a class census -- the exact Wald cost identity in
census units appears new.
