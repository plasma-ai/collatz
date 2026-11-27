---
name: theory/g0_cycles/L2826_nonanalytic_state_bridge/_proof
desc: "A finite collection of power state maps gives literal forward and inverse rows between two supplied integer cycles, even at different return densities."
tags: []
sources: []
created: 2026-10-28T23:34:10Z
updated: 2026-10-28T23:34:10Z
---

# theory/g0_cycles/L2826_nonanalytic_state_bridge/_proof

***

## 1. Why the forcing-251 example requires different functional rows

The source in L2822 has counts (50,80); its only smaller
nonconstant native cycle has counts (40,74). Their clock densities
differ. Suppose a finite closed chain of functional rows has a
nonconstant analytic germ H at a source phase x0, takes it to a target
phase y0, and after p source traversals and q target traversals gives

    H F_source^p = F_target^q H,     p,q positive integers.

Both return branches are affine about their fixed points. Write
Ls=3^50/2^80 and Lt=3^40/2^74. If the first nonzero term of
H(x0+z)-y0 is c z^r, r>=1, comparison gives

    Lt^q = Ls^(p r).

Unique factorization at 2 and 3 would require simultaneously
40q=50pr and 74q=80pr, which is impossible. Thus nonconstant
affine, polynomial, rational germs regular at the source, and analytic
finite-order repairs all fail for this pair. This applies the formal
polynomial obstruction already recorded in [[research/g0_cycles/nonaffine_words/closure_failures|the functional-row failure account]] and
extends its elementary local-order proof to analytic germs. It does
not apply to identities imposed only at one fixed point, to germs that
are constant, or to a state path that never closes as a function.

This is a genuine constraint on a forcing-uniform supplier using such
rows: there is no alternative smaller target at forcing 251 with a
resonant density. The finite period-budget certificate proves that fact.
It is not an impossibility theorem for every non-affine source map.

## 2. First nonlinear repair: a single power map

Let

    gamma = log(Lt)/log(Ls) > 0,
    H(x) = y0 + c sign(x-x0)|x-x0|^gamma,  c!=0.

This is a real non-affine full-return conjugacy. The exponent is
irrational here: a rational gamma would again force proportional
counts. It is not an analytic germ at x0.

The natural minimum-anchor attempt still fails as an entire-orbit map.
At native source minimum x0=1445, the next two phases are 2293 and
3565, with distance ratio 2120/848=5/2. The exact inequality
2^726<3^460 proves gamma>10. If H(x0) and H(2293) were distinct
odd integer phases in the only target cycle, their gap would be at
least 2. Consequently

    |H(3565)-H(x0)| > 2*(5/2)^10 > 15787-91.

They cannot all lie in that target cycle. This tests arbitrary nonzero
c and any target phase chosen for y0, at this fixed source anchor.
It is not a theorem about all anchors or all nonlinear functions.

## 3. State-dependent power germs repair the functional obstruction

Take any two specified admitted cycles at the same multiplier m and
forcing d, with source states X_j, exponents e_j, counts (K,A), and
target states Y_l, exponents f_l, counts (k,B), with 1<=k<=K. Assume
their multipliers

    Ls=m^K/2^A, Lt=m^k/2^B

are both below 1 or both above 1. Set gamma=log(Lt)/log(Ls)>0.
Positive cycles with d>0 satisfy the first alternative; the tested
positive minus-forcing cycles satisfy the second.

All cycle indices are cyclic, so X_K=X_0 and Y_k=Y_0.
Use K states indexed by j. At state j read source letter e_j, and
let n_j=floor(j k/K). Emit target letter f_(n_j) if n_(j+1)=n_j+1,
and emit nothing otherwise. Exactly one original source traversal
emits one target traversal. No repeated source presentation changes
the rank.

Let a_j=m/2^e_j and let b_j=m/2^f_(n_j) on an emitting row and
b_j=1 otherwise. Define positive coefficients by

    c_0=1, c_(j+1)=b_j c_j/a_j^gamma.

Then c_K=Lt/Ls^gamma=1. Define the nonlinear state maps

    H_j(x)=Y_(n_j)+c_j sign(x-X_j)|x-X_j|^gamma.

The literal source edge F_j satisfies
F_j(x)-X_(j+1)=a_j(x-X_j); the target edge or identity G_j satisfies
G_j(y)-Y_(n_(j+1))=b_j(y-Y_(n_j)). Positive homogeneity gives the
full real branch identity

    H_(j+1) F_j = G_j H_j.

Every H_j is bijective on the real line, with inverse

    H_j^-1(y)=X_j+sign(y-Y_(n_j))
                   |(y-Y_(n_j))/c_j|^(1/gamma).

Hence the inverse functional rows hold as well. On the specified
integer source, H_j(X_j)=Y_(n_j) exactly, and the inverse at that
target phase gives X_j exactly. All emitted target edges are the
literal edges of its admitted cycle, at the unchanged forcing.
States with no emission retain the source index as decoration. One
recovered source phase and the retained source word reconstruct the
omitted phases; the target word alone is not inverse data.

This is a finite source-conditioned word transducer with nonlinear
state maps. Its integer domain here is the *specified complete source
orbit*, not all positive integers. Neither the branch identities nor
real bijectivity prove that other integers map to positive integers or
follow the same branch labels. At unit forcing, the construction
preserves every integer source phase precisely when the supplied target
is itself an admitted ordinary cycle.

## 4. Exact first tests and what remains missing

the shared evidence's `util/power_bridge.py` checks every literal source/target edge, every
emission, the exact primitive periods, and the symbolic coefficient
rows. It represents c_j as r_j s_j^(-gamma), with r_j,s_j rational,
so no floating-point power is used as a closure certificate. The
identity Lt=Ls^gamma is the defining real identity in the proof.

The principal tests are:

| Source -> target | Native forcing | gamma | Actual rank |
|---|---:|---|---|
| (15,24) -> (5,8), original p=186793 source | 2428309 | 1/3 | decreases |
| (15,24) -> (5,8), repaired gap terminal | 2428309 | 1/3 | decreases |
| (74,118) -> (3,5) | 125 | irrational | decreases |
| (50,80) -> (40,74) | 251 | irrational | decreases |

The first two outputs have native conductor 13; the full factor 186793
really disappears after scaling back to unit normalization. The next
two tests escape the analytic clock-density obstruction. All use a
known admitted target, explicitly supplied as input.

The same checker runs 3x-1 through 5 and 17, 5x+1 through 13 and 17,
negative unit cycles through -1,-5,-17, and changed-forcing ordinary
cycles. It also tests ordinary fixed point 1. Fixed targets fail the
nonconstancy guard, negative cycles fail the positive-orbit guard, and
5x+1 is not made into a no-cycle theorem. Nothing in the bridge forces
a nonconstant target to exist below a least countercycle.

Thus the functional non-affine transformation is available once both
literal cycles are supplied, even with changed clock density. The
parameters already contain the target phases. This is not a
source-only selector, and treating it as one would be circular.
Selecting an admitted nonconstant lower-rank target, or excluding the
same ordinary source, remains the exact open input. The bridge removes
an unnecessarily analytic restriction on that future construction;
it does not solve the target-membership problem.
