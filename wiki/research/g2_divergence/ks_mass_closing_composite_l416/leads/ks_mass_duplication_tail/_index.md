---
name: research/g2_divergence/ks_mass_closing_composite_l416/leads/ks_mass_duplication_tail
desc: |
  Open lead: level-j window classes are Haar tubes of mass 2^(-j), KS
  mass is dwell-charge times tube volume, and a 2^(theta j) cap is a
  sub-duplication statement. Carried with the regular-variation floor
  (no RV weight of any index is both summable and strictly
  sub-duplicating), its sharp escape witness, and the clause-(6)
  feasibility theorem: a content instrument exists,
  lambda-independently, iff the beyond-Theta family's finite antichains
  satisfy the packing bound. Tier-0 lead material.
tags: []
sources:
- https://doi.org/10.1017/CBO9780511721434
research_state: candidate
review_status: unreviewed
created: 2026-07-26T09:15:00Z
updated: 2026-10-07T22:33:06Z
---

# research/g2_divergence/ks_mass_closing_composite_l416/leads/ks_mass_duplication_tail

[[research/g2_divergence/ks_mass_closing_composite_l416/leads/_index|..]]

[[research/g2_divergence/ks_mass_closing_composite_l416/leads/ks_mass_duplication_tail/evidence/_index|evidence/]]: Machine evidence for the regular-variation floor and the capacity
pinch: exact rational/interval certificates for the RV floor
samples, the smooth normalized counterexample coefficient, the
lumpy witness, the mod-3 escape on both gates, universal maxitive
vacuity, the 4/3 level-growth measurement, and the clause-(6)
feasibility theorem's antichain certificates.

***

**Status: open.** The G2 door's tail (beyond-census
j > 100000, riding the analytic per-level estimate at recorded
standing) re-read in the volume register. A level-j window class is a
residue tube of Haar measure 2^(-j)
(the words-to-residues bijection of
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]], tier 0, cited); the
KS-mass sum is literally dwell-charge times tube-volume -- a
mass-transport bound. Inverse Collatz branches duplicate mass (preimages
2x always, (2x-1)/3 on one residue class -- branching factor 4/3 per odd
level in standard backward-tree bookkeeping), so per-level window counts
bounded by 2^(theta j) with theta < 1 are exactly
sub-duplication-rate statements. The published engine of this shape is
the Krasikov-Lagarias difference-inequality method (Acta Arith. 109
(2003) 237-258, density exponent x^0.84; Applegate-Lagarias density
bounds -- citations verified against the published record,
author-recorded).

On 2026-09-09 the regular-variation floor paragraph below gained library
links for BGT Theorems 1.5.6(i) and 1.2.1 and the card cautions that the
lower direction of Theorem 1.5.6(i) is a consequence of the printed
two-sided bound, not a printed clause, and that the passage from
real-variable functions to the integer weight w(x) is not stated; the
batch report of 2026-07-29, filed under L585's and L586's
`evidence/verify/`, read this page as its Subject 2 claim and proof page
before those cautions existed.

**Cheapest decisive probe: the transfer certificate comes first.**  A
Krasikov--Lagarias difference-inequality computation can be finite while its
conclusion is unconditional: the finite object is an inductive certificate for
specified counting functions, not a sample of large integers.  The counting
functions recorded by that engine, however, are height-cutoff/preimage counts
below \(x\).  The target here is different: at each exact word level \(j\),
count the residue tubes whose \(v_2(x+1)\)-window lies beyond \(\Theta(j)\).
The published density exponent therefore does not transfer by changing
variables.

The missing bridge is a **density-to-window transfer lemma** with three
uniform legs:

1. map every counted level-\(j\) beyond-\(\Theta\) tube to a state of an
   augmented difference-inequality recurrence at a height cutoff \(X_j\), with
   a bounded fiber independent of \(j\);
2. compare the recurrence's height normalization with Haar tube mass
   \(2^{-j}\), without assuming that residue cylinders have comparable least
   positive representatives; and
3. preserve the window threshold and the sign gate through the induction, so a
   finite base certificate propagates to **all** \(j\ge100000\).

The second leg is the main difficulty: preimage counts below \(x\) weight a tube by
how many representatives it contributes below a height cutoff, whereas the
KS-mass target gives every level-\(j\) tube the same mass \(2^{-j}\).
Neither an injection nor a bounded-multiplicity comparison is recorded here.
Accordingly, “run the existing inequalities and obtain
\(2^{0.96j}\)” is not yet a well-posed bounded probe.  The first executable
increment is to write the augmented state recurrence and prove the
bounded-fiber/normalization lemma; only then can a finite linear-program
certificate test a sub-duplication exponent.  A finite table of levels without
the inductive propagation leg would be calibration, not the advertised tail
bound.  No such probe has been run.


**Why bare sub-duplication is vacuous; the correct tube form.** On any
countable deterministic map, choose a positive summable seed measure mu and
1<lambda<2, let P push mass along the map, and set
w=sum_(n>=0) lambda^(-n) P^n mu.  Then w is positive and summable and
P w=lambda(w-mu)<=lambda w.  Thus existence of a point weight with branch
factor below 2 distinguishes no dynamics.

The usable statement lives instead on the word tree of level-j residue
classes, where both refinements always exist.  If P_j is the set of property
classes, child mass is at most lambda times parent mass, and
m_j=min_{u in P_j} w(u), then

    #P_j <= lambda^j w(root)/m_j.

To obtain #P_j<=2^(theta j), the bridge must prove the level-uniform lower
bound m_j>=w(root)(lambda/2^theta)^j.  This is the nonvacuous clause; without
it the resolvent construction above manufactures a weight for free.

A per-root fiber version cannot replace the tube statement.  Realizability of
word u over root x is one congruence modulo 3^a(u), and double counting gives

    sum_(x mod 3^j) #fibre_words_j(x) = sum_(|u|=j) 3^(j-a(u)).

Root aggregation therefore carries exponential multiplicity.  Uniformity must
be proved on the level-j tube classes themselves.  The odd inverse branch
(2x-1)/3 is the additive sign-site retained by this word-tree typing.

**Regular-variation floor (tier-0 maturation).** Put y_x = (2x - 1)/3 at
gated x == 2 (mod 3) and R_w(x) = [w(2x) + w(y_x)]/w(x). No positive
regularly varying integer weight w(x) = x^{-rho} L(x), rho >= 0, is both
summable and uniformly strictly sub-duplicating (R_w <= 2 - eps at every
sufficiently large gated x). For rho < 1, Potter's Theorem
([[../library/bingham_goldie_teugels_regular_variation/theorem_1_5_6|BGT Thm 1.5.6(i)]],
used in the lower direction) gives w(x) >= x^{-(rho+eta)}
eventually with rho + eta < 1, hence nonsummability. For rho >= 1, the
uniform convergence theorem
([[../library/bingham_goldie_teugels_regular_variation/theorem_1_2_1|BGT Thm 1.2.1]]) applies on the fixed compact
ratio set around {2, 2/3} and gives R_w(x) -> F(rho) = 2^{-rho} + (3/2)^rho.
F is strictly convex with F(0) = F(1) = 2 and F'(1) = (1/2)log(27/16) > 0,
so F < 2 exactly on 0 < rho < 1 and F > 2 for rho > 1. At rho = 1 the limit
is exactly 2, so no fixed deficit survives there either. The power floor
recorded on the one-object card is therefore the whole regularly-varying
floor. Card cautions on the two imports: the "lower direction" of
Theorem 1.5.6(i) is a consequence of the printed two-sided ratio bound
(the case y = X fixed), not a printed clause; both theorems are stated
for positive measurable functions of a real variable on a neighborhood
of infinity, and the passage to the integer weight w(x) = x^{-rho} L(x)
(by interpolation, or by the book's sequence theory of Section 1.9, not
held) is not stated here; and the corpus's DOI is the 2013 online
edition while the held preview is the 1989 paperback's 2001 digital
printing; the online edition was not inspected, so that the two theorem
numbers agree between the two printings is assumed, not checked.

**The boundary's second-order sign, fenced.** If L is eventually C^1 with
delta(x) = -x L'(x)/L(x) > 0, delta -> 0, and additionally
sup over c in [2/3, 2] of |delta(cx)/delta(x) - 1| -> 0 (local ratio
regularity), then
R_w(x) = 2 + delta(x)((3/2)log(3/2) - (1/2)log 2) + o(delta(x)) + O(1/x) > 2.
Strict positivity does not rest on comparing the unsigned O(1/x) against
delta: because y_x < (2/3)x and L is decreasing, the exact gated term
strictly exceeds its (2/3)x proxy, so the inequality is identical, not
asymptotic. In particular L = (log x)^{-a}, a > 1, has excess
a log(27/16)/(2 log x) + o(1/log x). Normalized/Zygmund slow variation
alone does NOT imply this: taking
-x L'(x)/L(x) = (a/log x)(1 + (1/2)cos(4 log x + phi)) gives a smooth
normalized L ~ c (log x)^{-a} -- a summable index-one weight for a > 1 --
whose gated factors cross both sides of 2 along infinite subsequences,
because local ratio regularity fails: delta(cx)/delta(x) retains a fixed
oscillatory phase shift. Separately, a lumpy non-Zygmund witness
(L = (log x)^{-2} prod over M_n <= x of (1 - 1/(n+2)), M_n = 2(3*2^{2^n}+2))
is slowly varying and summable yet has gated factors below 2 at sparse
scales (exactly 1.9533623761... at its n = 8 scale). The no-go above is
unaffected: it rests on the limit 2, not on a universal sign.

**What the floor yields: every bare-sub-duplication witness is irregular.**
The resolvent weight recorded above -- w = sum_k lambda^{-k} P^k mu for the
shortcut map, any positive summable mu and any lambda in (1,2) -- is
positive, summable (sum w = ||mu|| lambda/(lambda - 1)) and satisfies
Pw = lambda(w - mu) <= lambda w pointwise, hence is strictly
sub-duplicating with eps = 2 - lambda. By the floor above, no resolvent
weight is regularly varying. So the vacuity is not merely a construction
trick: any witness of bare sub-duplication is necessarily irregular at some
scale, and the lumpy witness above is structurally expected rather than
exotic.

**The minimal counting core, and what is not an axiom.** If tube contents
c(u) >= 0 satisfy sum over v in Ch(u) of c(v) <= lambda c(u) with
c(root) < infinity, then for a property family P_j with
m_j = inf over P_j of c > 0, #P_j <= lambda^j c(root)/m_j -- the level
induction plus a single nonnegativity step. For a monotone set function the
local sum inequality follows from disjoint superadditivity on sibling
tubes, containment of their union in the duplicated parent, and per-parent
duplication control; disjoint superadditivity is used only to convert a
union bound into a sum. The lower bound m_j >= c(root)(lambda/2^theta)^j
remains the separate level-uniformity bridge; putting it in the capacity
definition assumes the target.

**Maxitivity is vacuous universally.** Maxitivity (mu(A union B) = max) and
disjoint superadditivity are outright contradictory on any family of two or
more disjoint tubes of positive content: sum_i mu(A_i) <= max_i mu(A_i)
with nonnegative terms forces all but one to vanish. So no maxitive
capacity whatever can supply the counting lemma's inputs when m_j > 0 and
#P_j >= 2 -- not merely the constant one.

**The additive shadow, and its sharp hypothesis.** If a finite monotone
capacity is disjointly superadditive on finite singleton families and its
atoms satisfy a(n) = c w(n)(1 + o(1)) for a regularly varying w, then the
atoms are a summable point weight and the floor above forbids uniform
strict sub-duplication. Asymptotic proportionality is sharp: coarse
two-sided comparability is explicitly insufficient. The mod-3
residue-modulated weight

    w(n) = h(n mod 3) n^{-41/40},   h(0) = h(2) = 1,  h(1) = 2/5

is summable, satisfies sum over m in Ch(n) of w(m) <= (9/5) w(n) at every
n >= 9 (and at every n >= 2 with 19/10 in place of 9/5), and obeys
(2/5) n^{-41/40} <= w(n) <= n^{-41/40} with n^{-41/40} regularly varying.
Its mechanism: the gated branch moves n between residue classes mod 3 while
the height register is residue-blind, so a bounded mod-3-periodic factor is
free in the RV register and pays real deficit in the branch bookkeeping. It
is twin-blind -- the mirrored construction on (2x + 1)/3 at x == 1 (mod 3),
with h relabeled by the transposition 1 <-> 2, carries the identical
certificate and the identical asymptotic worst case 1.7118463857...

**Consequence: the whole content of this demand is the level-uniformity
clause.** The witness satisfies summability AND strict sub-duplication and
fails only the tube floor: on any level family containing the all-E
(max-height) tube -- in particular the ambient level family -- its level
minimum decays at 2^{-41/40} per level = 0.49141..., while the clause
demands lambda/2^theta per level (0.92530... at theta = 24/25, 0.93160...
at the analytic theta = 0.9502); on the unpinned beyond-Theta subfamily the
floor is untested, which changes nothing here -- the clauses this witness
satisfies are what the sentence assesses. Neither global disjoint
superadditivity nor a regularly-varying-comparable height gauge is excluded
by anything recorded here. Indeed satisfiability is not merely possible but
cheap at every lambda > 1: for the shortcut map the pushforward P preserves
total mass, so w = sum_n lambda^{-n} P^n mu with any everywhere-positive
summable mu obeys Pw = lambda(w - mu) <= lambda w pointwise and
sum_x w(x) = ||mu|| lambda/(lambda - 1) < infinity for EVERY lambda > 1.
Hence a further necessary condition lambda < 2^theta -- which does hold,
since lambda >= 2^theta would keep the level floor from decaying and force
every property tube to carry weight >= w(root), which a summable weight
cannot -- never binds: lambda may be taken arbitrarily close to 1. (For
orientation: at theta = 24/25 the budget reads lambda < 1.945309..., at the
analytic theta = 0.9502 it reads lambda < 1.932140..., and at theta = 1 --
the regime of the exact far-band caps 2^j/j^3, 2^j/j^4 -- it collapses to
the counting lemma's own lambda < 2. Theta_eps(j) ~ 0.6637 j is the WINDOW
THRESHOLD, not a counting exponent; do not substitute it for theta here.)
The mod-3 modulation class has its own floor
lambda >= (3 + sqrt 13)/4 = 1.651387818..., so that class is excluded
exactly when theta < log_2((3 + sqrt 13)/4) = 0.723678968... -- a fact
about the class, not about this demand.

**The formulation gap is the ambient level object, not just Theta.** A
finite exact probe of the gated tree (x -> 2x, and x -> (2x - 1)/3 at
x == 2 mod 3) through level 20 shows the expected pinch among candidate
gauges: x^{-1/2} passes local factor < 1.94 on the probe but fails
summability, the tube floor (already at j = 1, by the exact comparison
2^23 < (97/50)^50) and Haar normalization; 1/(x log^2 x) fails local
sub-duplication with every probed gated factor > 2.0207996871...; the
constant maxitive candidate passes only its vacuous max bound. But that
probe enumerates admissible backward paths from one root, whose level
counts grow at the 4/3 rate this card itself records (measured 1.33335...
over levels 28..38, root-independent across three roots). Since
2^{0.9502} = 1.93214 > 4/3 and 2^{0.96} = 1.94531 > 4/3, the whole level
already satisfies #level_j <= 2^{theta j} for large j, so the probe cannot
calibrate a 2^{theta j} target in either direction. The target's ambient
level family is the 2^j residue tubes of mass 2^{-j} given by
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]]'s bijection, a
different object from root-anchored admissible paths. Closing the
formulation gap therefore means pinning the height-to-tube map and the root
ensemble, not only Theta.

**What kind of object the level-uniformity clause is.** On the level-j tube
family each tube has exactly two children (a residue class mod 2^j splits
into two mod 2^{j+1}), and the beyond-Theta family is ancestor-closed
whenever Theta is non-decreasing with Theta(j) <= j. Work with the minimal
node-gauge axioms. Then two things are exact. First, no depth-only content
beats theta = 1: if c(u) = c_j depends only on the level, sub-duplication
forces 2 c_{j+1} <= lambda c_j, so m_j <= c_0 (lambda/2)^j, and the clause
needs 2^{-j} >= 2^{-theta j}, i.e. theta >= 1 -- no information, since
#P_j <= 2^j is trivial. Any instrument reaching theta < 1 must concentrate
on the property family. Second, for the property-indicator content class
the clause is equivalent to a per-node branching bound strictly stronger
than the target count: with c = A_j on P_j and 0 off P, writing
k_u = #(children of u in P_{j+1}) and K_j = max over P_j of k_u, admissible
{A_j} exist iff prod over i < j of K_i <= 2^{theta j} for every j; and
since #P_j <= prod K_i always, that demands a uniform per-node bound where
the target asks only for an aggregate count. So neither natural content
class converts a count into the clause. Any surviving instrument is a
non-uniform, non-indicator content, and its existence is now characterized
exactly. For an ancestor-closed property family P on the tube tree, a
content satisfying sub-duplication and the level-uniformity clause at
exponent theta exists for some lambda > 0 iff it exists for every
lambda > 0 iff every finite antichain A of P satisfies
sum over u in A of 2^{-theta |u|} <= 1 (tier-0 candidate proof; necessity
needs no ancestor-closure: normalize g = c/(c(root)(lambda/2^theta)^j),
note lambda cancels from sub-duplication, and push antichains up the tree;
sufficiency is the explicit gauge S(u) = sup of normalized antichain sums
below u, which satisfies S(u) = max(1, 2^{-theta} sum over Ch of S)). Three
consequences are exact. Conservation of difficulty: level slices are
antichains, so the clause-(6) route is available iff the antichain-uniform
strengthening of the target count already holds -- the route yields
#P_j <= 2^{theta j} at the cost of the same bound on every antichain,
never more cheaply; the instrument question has no capacity content left.
Strictness: families exist meeting #P_j <= 2^{theta j} at every level whose
mixed antichains exceed 1 (exact witness at theta = log_2(3/2): level
counts 1,1,2,3,5,6 with a violating antichain of mass 316/243), and the
congruence proxy Theta(j) = ceil(0.6637 j) is itself antichain-infeasible
at theta = log_2(3/2) (extracted 46-node antichain of mass
5344744/4782969) although its level counts 2^{j - Theta(j)} meet the target
with room -- so the strictness is not an engineered pathology. Kill test:
once the formulation gap pins the beyond-Theta predicate, one finite
antichain with sum 2^{-theta |u|} > 1 walls the whole route at that theta,
for every lambda and every content (set-function capacities restrict to
node gauges); conversely the antichain-packing bound itself, if true,
supplies the instrument. The lambda-irrelevance sharpens the never-binding
budget above: the route's feasibility does not depend on lambda at all. The
clause is therefore a statement about the antichain geometry of the
beyond-Theta family, and the general-content route strictly extends the
indicator class (an exact caterpillar witness is indicator-dead from
j = 11 yet content-feasible at theta = log_2(15/8)).

**Five-part instrument record.**

- **Would-deliver:** a level-uniform tube floor
  m_j >= w(root)(lambda/2^theta)^j on the target property antichains would
  turn D4 property-tube content into #P_j <= 2^{theta j}, and nothing else
  is now missing at the weight level.
- **Reduction:** serves only the D4 mass/capacity demand and the L416/L565
  up-window tail; it implies no other carrier demand.
- **First increment:** pin the formulation gap's height-to-tube map and
  root ensemble on the 2^j-tube level family, then decide the
  antichain-packing bound sum over A of 2^{-theta |u|} <= 1 on the pinned
  beyond-Theta family -- by the feasibility theorem this bound is exactly
  the existence of a clause-(6) instrument, for every lambda at once; a
  single violating antichain kills the route at that theta.
  Sub-duplication is satisfiable and supplies no obstruction. Depth-only and
  indicator contents are both ruled out above, and the indicator class is
  strictly weaker than the general content class.
- **Kill tests:** maxitivity plus disjoint splitting is contradictory
  (universal, no example needed); global disjoint superadditivity plus
  asymptotic proportionality to a regularly varying gauge is killed by the
  additive shadow, while coarse two-sided comparability is not (witness
  above); a depth-only content yields only theta = 1; an indicator content
  needs a per-node branching bound stronger than the target count; a finite
  table over root-anchored paths calibrates nothing about 2^{theta j}; a
  finite antichain of the pinned property family with
  sum 2^{-theta |u|} > 1 kills every content instrument at that theta
  (necessity leg of the feasibility theorem, closure-free). The
  lambda < 2^theta budget is necessary but never binding, so it is not a
  kill test.
- **Sign story:** every statement here is twin-blind instrument-space
  analysis -- the floor, the escape witness and the lambda budget all
  survive the twin gate unchanged. A live capacity must consume the
  x == 2 (mod 3) gate and the v_2(x+1) threshold; nothing recorded here
  does.

**The surviving escape.** Any content meeting the tube-form
level-uniformity clause, with lambda < 2^theta, on the 2^j-tube level
family. The D4 demand remains open.

**Evidence.** [[research/g2_divergence/ks_mass_closing_composite_l416/leads/ks_mass_duplication_tail/evidence/main.py|evidence/main.py]]
re-runs the exact checks: the rational logarithm enclosures and both power
sides, the logarithmic-correction samples, the lumpy witness, the smooth
normalized counterexample coefficient (|H|/2 > C), the gated tree through
level 20 with its level-growth rate, the mod-3 escape certificate on both
gates, and the lambda < 2^theta arithmetic. The feasibility theorem's
finite certificates (DP = antichain-supremum cross-validation, the exact
construction check at three lambda values, and the three extracted
violating antichains) run in the same evidence home. Finite checks support
only their stated scales; the analytic statements are proved in the prose
above.

**Sign-site in the bridge.**  The odd inverse branch is available exactly at
\(x\equiv2\pmod3\), where \(y=(2x-1)/3\) is the odd predecessor.  The augmented
recurrence must retain that gate together with the \(v_2(x+1)\) threshold.
Erasing either while passing from tubes to height counts produces a
sign-blind density certificate and cannot carry the KS window conclusion.

**Registers.** Volume/duplication register native. State-machine form:
the backward-tree automaton whose (2x-1)/3 branch is the +1 site.

**Sign-site.** Depth events are v_2(x+1) events -- the +1 sits inside
the window definition itself; the duplication reading quantifies how much
backward mass the +1 branch feeds per level.

**Fences.** DIV-face only by construction; no Fourier object; nothing
rides the L417 RIDER; the walls are consumed only through the cited
bijection.
