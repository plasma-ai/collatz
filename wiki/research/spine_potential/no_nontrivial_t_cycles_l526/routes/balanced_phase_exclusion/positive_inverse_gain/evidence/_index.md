---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/evidence
desc: |
  Partial Green masses at chain roots, with explicit limits on their
  interpretation, and exact positive integer witnesses for occupation,
  adaptive stopping, finite-height exits and source reweighting.
tags: []
sources: []
created: 2026-10-21T11:41:48Z
updated: 2026-10-21T11:41:48Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py` path
from the repository root. Default and `--quick` have identical coverage;
expected runtime is under a minute. No input is fetched and no output
file is written.

The program checks exactly that `t` exponent-one inverse steps lead
from `2*3^t-1` to `2^(t+1)-1` and that the exponent-three child is a
leaf, for `2<=t<40`. It then enumerates every inverse path whose nodes
stay at most `1000` times the root, at the three parameter pairs of the
sketch's table, and checks that the partial complement of the dominant
branch is below `0.9 s/600000` of the partial total. These are
double-precision partial sums of positive terms; they bound both masses
from below, so the check illustrates the mechanism and is not a
counterexample to the criterion. Finally it checks that `1819` is the
least odd start whose orbit has an odd value above `200000`.

The helper `util/occupation_checks.py` replays the two first-descent
sources at `213563`, the exact length-971 word and its positive
integer lift, and the separated high-digit families of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/occupation_attempts|occupation
argument]]. These checks use only integers and rational numbers.
The unbounded family conclusions use that page's proofs. The
complete off-branch census and infinite-tail certificate at `425645`
belong to L935's separate default evidence entry point; this program
does not replace that census.

The helper `util/adaptive_checks.py` reads the four complete positive
words in `assets/adaptive_windows.json`. It replays the failed
logarithmic horizons, every selected height exit on the actual
length-512 spine at height four times its root, the sibling-word
copies through depth six, and the positive chains reached by large
exponents through depth eight. All these checks use integers and
rationals. The finite-arm example retains its exact tail beyond the
enumerated arms. The unbounded conclusions use the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/adaptive_stopping|stopping
argument]] and
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/source_reweighting|source
reweighting proofs]]. These checks do not prove that every integer
has a stopping certificate, and they do not refute the full
occupation rate.

The helper `util/exact_price_checks.py` checks the exact telescoping
edge identity on actual branches and builds complete exact-price
height certificates at $s=3$: every vertex below the height of the
exact stopping page's (3) is enumerated, a repeated vertex raises an
error, and all children above the height are paid by a geometric
integer upper bound. It does this at seven roots outside the verified
set and, with only one killed, at every odd root from 5 to 999. It
replays the 971-step positive rational cycle of the balanced word with
exponent sum 1539 through the scaled integer map, checks that all its
values are nonintegral and lie between 238670 and 477001, checks the
ratio and lower bound of that page's Proposition 4, checks that the
15601-step convergent cycle has all values above $2\cdot10^8$, and
carries the reversed word from an integer shadow of the largest value. The
unbounded conclusions use the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price|exact
stopping argument]]; the certificates illustrate its Theorem 1(b) and
are not part of its proof.

The helper `util/address_checks.py` reads
`assets/integer_address.json`, reconstructs its positive integer from the
balanced rational template, and replays all 2639 inverse steps to the
root's first zero-tail mismatch. It verifies both six-step repair words,
the twelve-step continuation and its endpoint contraction, and every
valuation in the exact defect recurrence. The checks retain the trivial
positive cycle and the negative cycles through $-1$, $-5$, and $-17$,
and reject a changed root residue. All arithmetic is integer arithmetic.
The infinite family and the complete one-step geometric sums are proved
in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/integer_address_tests|integer
address argument]]. The checks do not estimate the full Green terminal
weights or refute the strict fixed-root rate.

The helper `util/measure_checks.py` checks the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/syracuse_measure|Syracuse-measure
form]] on complete finite word sets: every word of length 5 with
exponents at most 8 is admissible from exactly one root in
$[1,3^5]$, the root congruent to its three-adic series, and adding
$3^5$ to a root keeps its word set. For each such word the real
series equals the root minus the scaled endpoint. It checks that the
inverse words of $-x$ under $3x+1$ are those of $x$ under $3x-1$ for
$x\le81$, the $3x-1$ cycles through $1$, $5$ and $17$, and the
recursion $R_{a+2}=4R_a+1$ with its residue cycling below $20000$.
These checks use integers and rationals. The row constants and the
critical tilt use 40-digit `mpmath`. The last check evaluates
$T_u^m1$ on every residue modulo $3^m$ for $m\le11$ at the critical
tilt, with exponents at most 64, in double precision. It confirms the
Haar means and the controls at $-1$ and one, and agrees with nine
direct depth-5 tree sums. The profile illustrates the page's table;
it certifies no decay rate. On the same profile it checks the exact
even-root relations below $1000$, and it tests the two-adic class
hypothesis of the page's interval recursion: odd roots below $162$
carry between $0.73$ and $0.79$ of the weight for depths 6 to 11, and
at each of seven tilts some interval of $81$ to $729$ roots has bias
sum above $1.15$. It also checks that the interval supremum
$\sup_Y\Phi_m(Y)/Y$ is attained at $Y=3159$ at depth 9 and at $Y=396$
at depth 10, and that their ratio exceeds $1.08$ by more than the
rounding term of the page's recursion. Those numerical counterexamples
to uniform statements use double precision with a wide margin; the
separate rational interval check below certifies the class obstruction
at $u=3/2$. Finally
it follows the orbit of $27$ for sixteen odd steps to $593$, with
exponent sum $21$, and checks that the profile at $593$ exceeds the
weight of that orbit's last eleven steps.

The first-moment calibration uses 40-digit `mpmath` arithmetic. It
compares a formal averaged threshold to the model constant printed
in the Lagarias-Weiss source card. It is a numerical comparison of
heuristic constants, not an integer growth theorem.

The helper `util/phase_checks.py` checks the witnesses of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/phase_rigidity|phase-sensitive
attempts]] with integers and rational intervals. Actual exponent-one
chains have lengths 4, 16, 64 and 256 and stay outside $F$; the last
gives a positive summable-norm approximate invariant defect below
$1/100$. A large literal predecessor tests the interior analytic norm.
The complete zero-digit sum on roots zero through eight grows by more
than $11/10$ from depth four to depth five at $u=3/2$. Integer square
roots enclose all retained branch weights, and the omitted exponents
are paid by the complete unrestricted-word tail. This finite increase
does not refute an eventual estimate or a bound outside $F$.
The same enclosure at depth six proves that the complete two-adic
class bias below $162$ exceeds $11/10$ at $u=3/2$, so no uniform
class bounds there can give the proposed interval factor $\Gamma<1$.

For the positive rational 971-cycle, the helper encloses all 971
logarithmic phases by the positive logarithm series with its full
tail, proving $|M_{971}|>9999/10000$. It checks closing-word identities
on literal positive and negative paths, preserves zero residuals at
actual cycles, and checks the separate scalar endpoint family without
admitting it as a word. No calculation supplies a strict inverse rate.

The helper `util/limit_checks.py` checks the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/real_ternary_limit|chain-limit
argument]] with integers and rationals. On five literal inverse chains
of length 60 from roots outside $F$, every exponent is replayed forward
and the identities $S_m=n(1-P_m)$ and $3^my_m=n2^{A_m}P_m$ hold
exactly at every depth. At one the word of twos gives
$S_m=1-(3/4)^m$ through depth 50. The word $(3,1,1)$ has common sum
$19/5$ and is the inverse cycle $19,49,31$ of $3x+5$; the balanced
971-letter word is an inverse cycle of $3x+D$ from $C(w)$, with every
value above $238670D$. The $3x+q$ branches for $q=5,7,11,13$ are $q$
times those of $3x+1$. At vertices with admissible children their digit
law runs through every residue modulo three. Finally the three transitions
of the page's Proposition 6 are replayed above $200000$: the loop at one keeps the residue and
lowers $v_2(x-1)$ by two, the loop at minus one keeps the residue with
$v_2(x-1)=1$, and an exponent-one step lands within $2^{-J}$ of one for
$J=2,\ldots,40$. For Proposition 7 it checks every word with at most
seven letters, exponents at most six and $D>0$: $3x+D$ returns exactly
at $C(w)$, and $D$ divides $C(w)$ only for the powers of $(2)$. For the
971-letter word it checks that $D$ does not divide $C(w)$. These finite
checks illustrate the proofs; they bound no chain beyond its retained
length and exclude no cycle beyond the listed words.

The helper `util/path_occupation_checks.py` checks the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/simple_path_occupation|uniform simple-path occupation argument]].
It reconstructs every parity word and its affine error through shortcut
depth ten, checks the exact counting bound on 132 literal simple paths
at twelve integer cutoffs and eleven block lengths, and tests that
removing the final block of vertices makes the iterate injective. A
late iterate of the path from $27$ supplies the negative control for
omitting that endpoint condition. Five paths have their reciprocal
tails checked using exact fortieth powers. The source-restricted
renewal check at one includes all $501$ odd sources at most $1001$
through odd depth $24$, at $u=2$, comparing direct visits with the
first-visit convolution. It omits no later return from those sources
within that range and asserts no bound for omitted sources. The known
cycle $1,2$ distinguishes occupation of its two values from occupation
over repeated traversals. All checks use integers or rational numbers;
the universal tail and coincidence classification rely on the page's
proof, and no strict rate or nontrivial cycle exclusion is claimed.
