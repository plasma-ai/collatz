---
name: theory/models_computation/L115_bounded_excess_fragments/_proof
desc: |
  Proof of L115 (bounded-excess fragments): the excess move table
  and truncation exactness, the ledger as conservation of doubling,
  the gate argument, window column-sum bracketing and the two-sided
  chaining, the telescoped death ledger with the exact integer
  crossing J1 = 18409 and per-E share collapse, the E0 = 12
  crossing logic, and the witness inductions.
tags: []
sources: []
created: 2026-07-23T19:40:00Z
updated: 2026-10-07T21:09:23Z
---

# theory/models_computation/L115_bounded_excess_fragments/_proof

[[theory/models_computation/L115_bounded_excess_fragments/_index|..]]

***

Throughout, w_1..w_k is an LSB-first parity word, a_j = #{i <= j :
w_i = 1}, nu = nu_m, e_j = a_j - nu(j), and s_j is the driving word
(s_j = 1 iff nu(j) = nu(j-1) + 1). All arithmetic is exact integer
or rational arithmetic.

## (i) Encoding, ledger, nesting, gate

**Excess moves.** Extending a word by an even step keeps a_j;
an odd step increments it. nu increments exactly at jump levels.
So the excess move at level j is: -1 at (jump, even), 0 at
(jump, odd) and (non-jump, even), +1 at (non-jump, odd). A dip
(excess going negative) can therefore happen only at a jump, from
excess 0, on an even step; an escape (excess exceeding E) only at a
non-jump, from excess E, on an odd step.

**Truncation exactness.** The matrices act on mass vectors over
excess 0..E. At a non-jump level the update g'(e) = g(e) + g(e-1)
realizes "even step keeps e, odd step raises e by 1", and the flow
from e = E to E+1 is exactly the set of words first exceeding E at
this level: dropping it defines Esc_E(j). At a jump level
g'(e) = g(e) + g(e+1) realizes "odd step keeps e, even step lowers
e by 1", and the down-child of e = 0 is exactly the set of words
dipping at this level with fragment-confined history: dropping it
defines Shed_E(j). By induction from the base g_1 = [1] (the word
"1" at level 1, excess 0), the vector at level k counts precisely
the words with 0 <= e_i <= E for all i <= k, sorted by final
excess, so S_E(k) is the confined word count. Each level doubles
the word set (two extensions per word) and the two dropped flows
are disjoint (dips only at jumps, escapes only at non-jumps), so
S_E(j) = 2 S_E(j-1) - Shed_E(j) - Esc_E(j) exactly, with the
off-type term zero at each level — the ledger is conservation of
the doubling.

**Class-level reading.** By the local Terras bijection (the
encoding bridge of the survival cocycle, instance-verified in the
evidence), each parity word of length k is the exact parity prefix
of one residue class mod 2^k, so S_E(k) also counts residue classes
mod 2^k whose excess history is confined — a statement about
orbits, not encodings.

**Nesting and gate.** The confined sets are nested in E and
contained in the never-dip set, so S_E(k) is nondecreasing in E and
S_E(k) <= N_m(k). Monotonicity in k: the ledger drops at most the
doubled gain (Shed + Esc <= S_E(j-1) since each dropped word has a
confined parent and the two drop types are disjoint children of
distinct parents' extensions), so S_E(j) >= S_E(j-1). Gate: for any
never-dip word, e_i = a_i - nu(i) <= i - nu(i), and i - nu(i) is
nondecreasing in i (consecutive differences are 1 - s_i in {0, 1}),
so e_i <= k - nu(k) for every i <= k. Hence when E >= k - nu(k)
the ceiling never binds and S_E(k) = N_m(k).

## (ii) Window rate theorems

Let B be the L+1 interval blocks of
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]](i);
B is an exact superset of the length-L windows of the driving word
(Sturmian factor counting). For any level j, the window of the
driving word starting after level j is a block w in B, and applying
the truncated window product W_E(w) to the nonnegative mass vector
g at level j gives S_E(j + L) = 1^T W_E(w) g, which is bracketed by
the extreme column sums: mincol_E * S_E(j) <= S_E(j + L) <=
maxcol_E * S_E(j). (The shift-monotonicity shortcut available for
the untruncated system is NOT available under the ceiling, so all
E+1 columns enter the min/max — this is a definition here, not a
loss.)

Chain from S_E(1) = 1, writing k - 1 = tL + r with 0 <= r < L.
Lower: if mincol_E den^L > num^L then mincol_E > (num/den)^L, so
S_E(k) >= mincol_E^t >= (num/den)^(tL) >= (num/den)^(k-L); for
k <= L the bound (num/den)^(k-L) <= 1 is carried by S_E(k) >= 1
(the balanced ray of (iv) is confined at every E, so S_E(k) >= 1
for all k). Upper, for 1 < num/den <= 2: if maxcol_E den^L < num^L
then S_E(k) <= maxcol_E^t * S_E(1 + r) <= (num/den)^(tL) 2^r <=
(num/den)^k (2 den/num)^L, using S_E(1 + r) <= 2^r (doubling), r < L
and 2 den/num >= 1 in the last step (without it the step can fail:
for num/den = 3 at k = 1 the bound would read S_E(1) <= 3 (2/3)^L < 1
while S_E(1) = 1). Each certified instance is the single integer
inequality mincol_E den^L > num^L (resp. maxcol_E den^L < num^L) on
the recorded column sums, re-verified independently in the evidence
together with extremality (the next tighter rational in the
producer's threshold list genuinely fails).

## (iii) Anti-coverage along the dyadic subsequence (m = 3)

**Telescoped death ledger.** Only jump levels lose never-dip mass,
and the loss at a jump level j is exactly g_(j-1)(0) (a first-dip
at j forces s_j = 1, excess 0 at j-1, and the even extension).
Summing the per-level identity over (J, 2J]:
N_3(J)/2^J - N_3(2J)/2^(2J) = sum over jump levels j in (J, 2J] of
g_(j-1)(0)/2^j. (The k = 40 instance of the full ledger — 1/2 +
jump sheds + survivor mass = 1 — is machine-checked exactly.)

**Two rate inputs.** With c = (10/19)^512 and u = 19/20,
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]]
gives N_3(k) >= (19/10)^(k-512), i.e. N_3(J)/2^J >= c u^J. With
vhat = 483/500,
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]]
gives N_3(k)^65 <= R^k with R < (1932/1000)^65, hence
N_3(k)/2^k <= (R^(1/65)/2)^k <= vhat^k.

**The crossing predicate.** P(J): c u^J >= 2 vhat^(2J), integer
form 19^J 10^512 500^(2J) >= 2 * 20^J 19^512 483^(2J). Passing from
J to J+1 multiplies the LHS/RHS ratio by (19/20)(500/483)^2 > 1,
an exact integer fact: 19 * 500^2 = 4750000 > 4665780 = 20 * 483^2.
So P is monotone; exact binary search on the integer predicate
gives P(18409) true and P(18408) false, so J1 = 18409.

**Forced death mass and pigeonhole.** For J >= J1, the telescoped
sum is >= c u^J - vhat^(2J) >= (c/2) u^J by P(J). The window
(J, 2J] contains at most J jump levels, so the maximum term is at
least the average: some jump j in (J, 2J] has g_(j-1)(0)/2^j >=
(c/2) u^J / J. (*)

**Per-E share collapse.** Fix E in the certified set {2, 4, 5, 6},
with upper certificate num/den < 19/10. At the witnessed jump j,
Shed_E(j) <= S_E(j-1) (ledger: shed mass is part of the doubled
previous mass), and S_E(j-1) <= (2 den/num)^512 (num/den)^(j-1)
by (ii). Divide by (*) with j - 1 >= J and j <= 2J, collect powers:
Shed_E(j)/g_(j-1)(0) <= (2 den/num)^512 (19/10)^512 J
(10 num/(19 den))^J. The base 10 num/(19 den) < 1 exactly because
the upper rate num/den is < 19/10 — the defining property of the
certified set — so the share -> 0 exponentially in J. Along the
subsequence of witnessed jumps (one for each J >= J1), every
certified-set fragment covers a vanishing share of first-dips.

**Crossing logic (uniformity failure).** At E0 = 12 the lower
window certificate gives S_12(k) >= (19/10)^(k-512): the E = 12
fragment already carries the full family's certified lower rate.
Two all-k statements about the same sequence are incompatible if
one bounds it below at rate 19/10 and the other above at rate
< 19/10, so no upper certificate at any L can place S_12 strictly
below 19/10. The share mechanism above needs the fragment's
certified upper rate strictly below the full family's certified
lower rate 19/10, so it is unavailable for E >= 12 against the
current constant. Extending anti-coverage past the certified set
would need a certified full-family lower rate strictly above sup_E
of the fragment rates — exactly the open sup question; no claim is
made.

**m = 5.** The death series sums to 1 - lim N_5(k)/2^k (the
sequence N_5(k)/2^k is nonincreasing). That the limit is positive,
so that the ledger does not exhaust, is not proved here
(numerically N_5(k)/2^k is 0.176026... at k = 1000, 2000 and 3000,
per the third review's Finding 3); the inputs force no lower bound
on late death terms, and no anti-coverage statement is claimed.

## (iv) Witnesses

**Balanced ray.** The word w_1 = 1, w_j = s_j (j >= 2) satisfies
a_j = nu(j) for every j, by induction: a_1 = 1 = nu(1), and at
level j+1, a increments iff w_(j+1) = s_(j+1) = 1 iff nu
increments. So its excess is exactly 0 at every level: it never
dips (dips need a jump-even step from excess 0 — but at jumps this
word takes the odd step) and lies in the E-fragment for every
E >= 0. At each level k it is realized by exactly one residue
class mod 2^k (local Terras bijection; the lift is unique at each
bit, and the evidence verifies the realizing residues in all four
rigs (m, b) and that flipping the top bit flips the final parity).
Consequently "every class in the fragment dips" is false already
at E = 0, and rate statements are the strongest true uniform form
over fragments.

**All-ones spine.** The all-ones word has a_j = j, so excess
j - nu(j). For m = 3: 3^12 > 2^19 forces log_3 2 < 12/19 (else
2^19 >= 3^12), so nu(j) <= (12/19) j + 1 and the excess is >=
j (1 - 12/19) - 1 -> infinity. For m = 5 identically from
5^7 > 2^16. So the word exits every fixed fragment (exact escape
levels per E are nu computations, tabulated in the evidence) yet
never dips: the survivor spine is outside every fixed fragment,
and fragment coverage of survivors fails absolutely.

## (v) b-blindness (DC1)

b enters no defining object: the driving word comes from integer
comparisons of m-powers with 2-powers, the matrices are fixed, and
the ceiling constrains excess only. Every statement above holds
verbatim for b = -1; the evidence re-verifies semantically from raw
orbits (all residues mod 2^k) at k <= 14 for (3,+1), (3,-1) and
k <= 12 for (5,+1), (5,-1). All parts are coefficient-layer structure
facts: they hold for the 3n-1 map with its positive cycle, hence
are bounded away from deciding convergence by themselves; the
sign-consuming layer is outside this construction.
