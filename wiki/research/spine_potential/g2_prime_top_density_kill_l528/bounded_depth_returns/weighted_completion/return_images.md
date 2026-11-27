---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/return_images
title: Arbitrary return images and their primitive height
desc: "Exact inverse admissibility, sparse source survival, cofinal odd shifted values, the unit-repetition obstruction and finite all-scalar quotient costs; the original H2 height estimate remains open."
tags: []
sources: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-31T20:26:15Z
---

# Arbitrary return images and their primitive height

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|whole-L528 sketch]]
keeps one hypothetical divergent positive integer orbit and its original
bounded-depth pd times. Qualitative source survival and later odd values
can be obtained on arbitrary cofinal return sets. The missing input is a
primitive-height estimate using the original depth bound and the exact
Collatz branch rule. The constructions below use cofinality of the allowed
starts. The depth condition also supplies
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/pd_phase_completion|clean O(m)-span banks and deep-to-shallow phase extraction]],
while [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/balanced_forks|raw balanced forks provide a separate genuine-image route]].
Their complete primitive-height estimate remains open.
All new proofs are author-recorded, tier 0.

## Definitions and standing

Write epsilon_t=x_t mod 2, z_t=x_t+1, P_t=3^O(t), and
`2^t z_t=P_t z_0+E_t`. The canonical normalization is

```text
c_t=E_t/P_t, Q_t=log_3(1+c_t), rho=log_3 2,
a_t=floor(log_3((P_t+E_t)/2^t)), r_t=z_t mod 3^a_t,
u_t=(z_t-r_t)/3^a_t, O'_t=O(t)-a_t=ceil(t rho-Q_t).
```

For starts t_i define C'_i(s)=O'_(t_i+s)-O'_(t_i),
Omega'_s=max_i C'_i(s), and lambda'_i(s)=3^(Omega'_s-C'_i(s)).
The aligned value and its full original-seed polynomial are

```text
N_s=sum_i gamma_i lambda'_i(s)u_(t_i+s)+mu,
F_s(Z)=A_s Z+B_s, F_s(z_0)=2^(T+s)N_s, T=max_i t_i.
```

Every primitive image means division by gcd(A_s,B_s), including its
entire odd part. At nonzero evaluation the exact precision is the
dyadic valuation of that primitive evaluation, on the same seed and index.

| Link | Standing | Scope |
| --- | --- | --- |
| Recover the original branch and pd predicate from canonical data | Proved, L4362 (stale) | Exact decoder, not a distributional model |
| Finite deposits give constant late alignment | Proved conditionally, L4361 (stale) | Finite c_infinity; arbitrary gaps and all shift lengths |
| Keep a source after finitely many return constraints | Proved, L4364 (stale) | Any unbounded set of ordinary times; no height estimate |
| Sparse original-pd circuits have cofinal odd shifted values | Proved conditionally, L4364 (stale) | Divergence and finite deposits; shifted ends need not be pd |
| Matching levels improves the primitive pair | False, L4363 (stale) | Full pair is unchanged; non-matching shifts pay K_s |
| Long repeated normalized windows with coefficients (1,-1) supply growing surplus | False, L4365 (stale) | Actual upper bound holds at every nonzero later shift |
| Rank-two image supplies every primitive direction | Proved, L4366 | Nonzero scalar may be costly |
| Least image scalar minimizes coefficient cost | False, L4366 | Exact Collatz finite-bank counterexample |
| Original H2 and admissibility bound selected primitive height | Open | No control at cofinal nonzero indices |

## What survives the rotation shadow

The finite-deposit hypothesis is supplied in the intended application
only conditionally on
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683's full reciprocal-sum assertion at its retained standing]].
That card is kernel-checked and author-recorded, tier 0, with its stated
qualifications. For C_t=z_0+c_t,
`C_(t+1)/C_t=1+(1-epsilon_t)/z_t`; summable reciprocals bound
this product, hence c_infinity is finite. No other literature theorem is
imported into the construction.

[[theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_index|L4361 gives a density-zero exceptional set and constant-two late count spread]].
Put xi=z_0+c_infinity, beta=log_3(1+c_infinity),
R=xi/(1+c_infinity)>1, Obar_t=ceil(t rho-beta),
ybar_t=xi*3^Obar_t/2^t, and ubar_t=floor(ybar_t).
The exact displacement f_t obeys

```text
f_t=3^O(t)2^(-t)(c_infinity-c_t),
2f_(t+1)=3^epsilon_t f_t-(1-epsilon_t),
z_t/3^a_t=xi*3^O'_t/2^t-f_t/3^a_t, f_t/3^a_t -> 0.
```

The clock mismatch is the occurrence of an integer in
`[t rho-beta,t rho-Q_t)`. Away from it, a value mismatch occurs
exactly when `{ybar_t}<f_t/3^a_t`. These events have density zero;
their finiteness is unproved. Density zero alone does not imply
eventual equality, as the set of powers of two illustrates. A freely
inserted sparse clock pulse need not preserve legal increments: adding
a tick at t=1 in the beta=0 ideal clock makes the initial increment two.

If eta_t=O'_t-Obar_t, eventually in {0,1}, then

```text
a_t-a_K=sum_(K<=s<t)(epsilon_s-ebar_s)-eta_t+eta_K.
```

Let g_t indicate agreement of r_t mod 2 and ubar_t mod 2. Off events,
epsilon_t=g_t, so their prefix counts differ by o(t). Divergence gives
a_t->infinity and the necessary condition
`liminf t^(-1) sum_(s<t)g_s>=rho`. This is not an equivalence:
unbounded sublinear excess is not decided by density. A formal ideal
clock with extra ones on infinitely many zero-density zero positions
already exhibits that distinction, without being an integer realization.

[[theory/g2_divergence/L4362_adaptive_inverse_admissibility/_index|L4362 retains the exact inverse restriction]]:
from u,e,d and z_0 it reconstructs the original a,r,w and branch, or
rejects the data. The ideal code with z_0=2, beta=0, R=2 fails at
its second step, although its seed parameter relation holds. Thus a
control that shares bounded values, flat weights and a rotation clock
does not close every argument reading normalized data. Exact original
admissibility and the original pd predicate remain available restrictions.

Three shadow continuations have exact open inputs:

- **Late events.** An admissible eventual ideal tail with a_t->infinity
  and original H2 is not excluded. Neither infinitely many events nor a
  useful event pattern has been forced.
- **Residue agreement.** A deterministic agreement bound below rho, or
  a bound on unbounded sublinear signed excess, is unproved. Finite
  history and iid models do not control this one exceptional integer.
- **Level returns.** If D_a counts all visits to level a, then the full
  reciprocal sum implies `sum_a D_a/3^a<infinity`, since
  z_t<3z_0*3^a_t. This does not force a return at a useful logarithmic
  denominator or bound the actual displacement below one.

The first tests are exact finite calculations. On the 399-step climb of
ordinary seed 1980976057694848447, finite-horizon shadow events end at
32; agreement on t=33,...,398 is 267/366. Seven of eight equal-width
value bins exceed rho; the other has 18/29 agreement. Quinary seed seven
has 403/798, above log_5 2; V seed 27 has 415/800. These are observed
correlations, not infinite laws or independent prediction tests.
Any suffix containing at least a_t original odd steps determines r_t.
The sufficient suffix lengths range from 4 to 57 on that Collatz climb,
and reach 109 and 295 on the quinary and V samples; bounded memory is
not established.

At q=3,19,65 the same Collatz climb has 147,31,14 pairs at equal
adaptive levels. They need not return to the same integer. At t=167,
q=65, with 41 odd steps, the displacement is
-474326165269382085872525410 and the positive local deposit is
253990395418802088124. The exact equation is

```text
2^q(z_(t+q)-z_t)=(3^p-2^q)z_t+E_(t,q).
```

The upper level bound is z_t/3^a_t<3R_t, with
R_t=(z_0+c_t)/(1+c_t) decreasing to R, not exactly 3R.
A lower bound on |2^q-3^p| alone supplies neither a useful return
nor a sufficiently small deposit.

## Raw, aligned and normalized images

[[theory/g2_divergence/L4363_aligned_residue_correction/_index|L4363 identifies the complete correction]]
when gamma_i=c_i*3^a_(t_i) and mu=sum c_i r_(t_i) match the raw
initial sum. With raw counts C_i(s), maximum Omega_s and the same
denominator 2^(T+s),

```text
F_ad,s=3^(Omega'_s-Omega_s)F_al,s+2^(T+s)K_s,
K_s=mu-sum_i c_i 3^(Omega'_s-C_i(s))r_(t_i+s).
```

Rematching at each shifted or adjacent level recovers the unaligned
raw polynomial exactly. Keeping one normalized vector across shifts
instead requires K_s; it cannot be dropped even when the original
starts are shallow pd times.

For z_0=77672, cuts (3,4,20), c=(-85962370,85831299,131071),
initial levels are (1,0,6), residues zero, and normalized coefficients
(-257887110,85831299,95550759). The initial full pair is
(-1160491995,90137734235640), a nonzero multiple of Z-77672.

| Shift-one image | Value | Full content | Primitive pair | Precision |
| --- | ---: | ---: | --- | ---: |
| Unaligned raw | 22534390577725 | 22534390577725 | (27,8) | 21 |
| Original aligned | -128943555 | 128943555 | (-27,-8) | 21 |
| Adaptive aligned | -128943555 | 128943555 | (-27,-8) | 21 |

Here K_1=0 and the surplus is 21-log_2(35). At shift two K_2=-47840915,
the comparison factor is 1/3, and the raw, aligned, adaptive surpluses
are about -27.070, -15.013, -23.925. The equality at shift one is ordinary
prefix reconstruction, `27z_0+8=2^21`; changing seeds does not make a
fixed-seed supplier.

For z_0=28, globally pd cuts (37,43,46) of depths (2,2,0), and
c=(-257,689,-432), the initial residues are (0,27,41) at level four.
At shift one K_1=28107 and the comparison factor is one. The raw,
aligned and adaptive values are 997272, -648 and 27459, full contents
997272, 648 and 1944, and precisions 47,47,44. Their surpluses are
about 3.714, 0.456 and -6.830. This is an exact counterexample to
automatic correction cancellation from pd membership alone.

The exact recurrence
`F_(s+1)-3^(Omega'_(s+1)-Omega'_s)F_s=2^(T+s)delta_s`
also shows why eliminating only the source between consecutive images
leaves a primitive constant. The filter (243,-371,128) on
`128v_(i+1)=243v_i+b_i` has full image
`(0,128^2(b_1-b_0))`: a changing binary input loses all fourteen
dyadic bits to content. These facts do not rule out a combination that
keeps a source and controls its full two-coefficient cancellation.

## Arbitrary returns: source and nonvanishing

[[theory/g2_divergence/L4364_arbitrary_return_source_selector/_index|L4364 separates qualitative extraction from the height problem]].
On any unbounded set of ordinary times, alpha_t=3^b_t/2^t is outside
the rational span of finitely many Z_(2)-valued constraint rows: its
valuation -t is unbounded below. A finite supported integral relation
therefore kills those rows without killing the source. This also permits
finitely many exact K_s constraints; it does not cancel all future K_s.

For an explicit normalized construction, set

```text
B_m=max(3z_0,27)*27^m*(m+1)^ceil((m+1)/2),
D_m=1+ceil(log_2 B_m).
```

On m+2 sufficiently late original pd cuts separated by D_m, a primitive
minor circuit annihilates the initial value and first m defects, with
max |gamma_i|<=B_m. Its latest supported summand uniquely minimizes
the dyadic source valuation, giving A_0!=0 and
v_2(A_0)=v_2(gamma_T)<D_m. This costs O(m log m) coefficient bits.

For any primitive integral (gamma,mu) on distinct starts, eventual
evenness of all shifted values would be a finite affine recurrence for
u_t mod 2. It would force eventual periodicity. The quotient parity
aperiodicity that L13250 proves under divergence therefore gives
cofinally many odd shifted values, even at arbitrary original return
starts. The sparse circuit's
exact primitive precision there is T+j-v_2(gamma_T). Its height has no
corresponding bound. Shifted endpoints are not asserted to be pd.

There are two useful comparison proofs. First, a raw aligned relation
with mu=0 and source S=sum c_i*3^O(t_i)/2^t_i!=0, if zero at shift s,
satisfies S z_s+J_s=0, where

```text
J_s=sum_i c_i 3^O(t_i) E_(s,t_i)
                   / (2^t_i 3^(O(s+t_i)-O(s))).
```

The local bound `0<=E_(s,t)/3^(O(s+t)-O(s))<=2^t-1` gives
`|z_s|<=sum_i |c_i|3^O(t_i)/|S|` at every zero shift. Thus
persistent raw zero implies boundedness. Signed seed five, cuts (0,3),
c=(1,-1), has S=-1/8 and bound 80; its coordinate cycle (4,6,9)
indeed supports a persistent zero relation. The same estimate with
absolute deposits covers digits of absolute value at most q-1 for
denominator q.

Second, finite deposits give a direct nonvanishing proof for normalized
mu=0 forms. Put h_t=u_t/alpha_t and theta_t={t rho-beta}. Away
from finitely many boundaries h_t converges to

```text
alpha(theta)=3^(1-theta-beta),
h(theta)=floor(xi alpha(theta))/alpha(theta), 0<theta<1,
2^s 3^(-Omega'_s)N_s=sum_i gamma_i alpha_(t_i) h_(s+t_i).
```

The circle function h has a nonzero jump because R>1. A tail of zero
values would force a zero linear combination of its finite translates
by t_i rho on every common continuity interval. Group jumps by their
irrational-rotation orbits; in any group the least jump index minus the
greatest supported shift occurs in exactly one summand. Its nonzero
jump cannot cancel. This proves nonvanishing in that subcase. The
binary recurrence proof is stronger, permits mu, and does not need
finite deposits.

## Unit repetition fails at every later image

[[theory/g2_divergence/L4365_small_source_shifted_surplus/_index|L4365 bounds actual surplus after the entire gcd]].
For initial source A_0=2^T S and any nonzero later value n=N_j,
write s=A_j/2^(T+j). Then |s|<3|S| and

```text
F_j=2^(T+j)[s(Z-z_0)+n],
surplus <= log_2(|n|/(|s|+|n-z_0 s|))
        <= -log_2(1-3z_0|S|), if 3z_0|S|<1.
```

This is an upper bound on actual surplus at all nonzero shifts, unlike
the first-failure triangle lower bound in L4360. Long equal normalized
clock profiles have uniformly close alpha values under finite deposits.
Hence two identical long windows with coefficients (1,-1) have S->0
and limsup surplus at most zero, whichever later nonzero shift is chosen.
The obstruction does not cover growing non-scalar coefficients whose
norm times the clock-matching error fails to tend to zero.

The finite controls retain complete content. Sparse V seed-one circuits
at m=2,4,8 first give odd values at shifts 51,13,51, with precisions
220,323,621. The quinary tests give odd shifts 3,5,10 with precisions
213,325,709. The Collatz terminal-cycle circuits retain a source but
do not fire in the checked hundred shifts, outside the aperiodicity
premise. A V seed-27 repeat at (100,184), length 16 or 40, first fires
at 61 with surplus about 0.130117; a length-80 repeat does not fire
within the tested 180 shifts. Quinary repeats give first-firing surpluses
about 1.184163,0.302804,0.095420; full-digit seed four gives about
0.005895 and -0.013966. Every applicable small-source inequality is
checked exactly at all nonzero shifts in the horizon, not only the first.

## The surviving weighted construction and exact finite costs

At n=2m+6 original shallow pd cuts, impose sum c_i=0, initial raw
value zero, original aligned zeros at shifts 1,...,m, and K_s=0 at
shifts 1,...,m+1. The paired raw/adaptive images are then proportional
through the specified first failure. A source-zero vector is rejected.
The first test uses the first n depth-at-most-three pd cuts in [0,350].
Membership is global on the convergent Collatz seeds, and only
finite-horizon on V and quinary controls.

Exact kernels at m=2,4,8 on ordinary seeds 27 and 77671, V seed 27,
and quinary seed seven have rank-two full pair images. Thus they admit
non-scalar changes of primitive direction, outside the unit-repeat
obstruction. Signed seed five has image rank one; signed seed 17 has
ranks two and one at m=2,4; full-digit seed four has rank two in both
tests. These are finite ranks, not a uniform theorem.

[[theory/g2_divergence/L4366_primitive_direction_quotient_cost/_index|L4366 identifies the complete fibre and gives an exact rank-two optimization]].
For a fixed primitive target (a,b), let k_0 be the least image scalar
and c_0 one preimage. With J the kernel of the **entire** pair map,
all possible lifts have the form k c_0+J for nonzero integers k.
The two metrics are

```text
H_coeff(c)=sum_i 3^a_(t_i)|c_i|+|sum_i c_i r_(t_i)|,
W(c)=sum_i |c_i|[P_(t_i)+|E_(t_i)-2^t_i r_(t_i)|]/2^t_i
                                      +|sum_i c_i r_(t_i)|.
```

W includes the complete initial source weights, including the residue
constant. Neither metric is the primitive pair's own height. When
rank J=1, clearing denominators and embedding these weighted coordinates
gives a rank-two lattice. A Gram projection bound restricts one lattice
coordinate to a finite interval; exact convex minimization handles the
other. This proves minima over all nonzero scalars. LLL only chooses
the basis. Rank-two J tests are coordinate-reduction upper bounds.

| Map, ordinary seed | m | Target | Optimal multiplier magnitude relative to k_0 | log_2(min W) |
| --- | ---: | --- | ---: | ---: |
| Collatz, 27 | 8 | (1,4) | 1735283 | 53.295466 |
| Collatz, 77671 | 4 | (1,53400) | 13 | 50.731700 |
| Collatz, 77671 | 4 | (27,8) | 3 | 48.385046 |
| Collatz, 77671 | 8 | (1,53400) | 17921873 | 73.615672 |
| Collatz, 77671 | 8 | (27,8) | 179363162 | 71.322031 |
| V, 27 | 2 | (1,5) | 71 | 23.422348 |
| V, 27 | 4 | (1,5) | 25212283 | 57.620215 |
| V, 27 | 8 | (1,5) | 5590051065916454481776683304 | 132.104420 |

The first exact W is 777882095813091674798195803839/70368744177664;
for the m=4 target (27,8) it is
202078429267623553440959067/549755813888. Thirty runs cover fifteen
map/order/target cases in both metrics; sixteen have rank-one J and
exact minima. The finite Gram ranges use one to seven lines.

The least scalar is not necessarily cheapest. In the Collatz seed-27,
m=8 example its minimum coefficient cost is about 2^73.476, whereas
the all-scalar minimum is exactly 8829321044323095, about 2^52.971,
at multiplier magnitude 1735283. A bounded scan of scalar magnitudes
would miss it. The exhaustive quotient calculation resolves that finite
optimization error; it does not prove a uniform H2 estimate.

The minima concern specific banks and directions. They give no lower
bound on other banks, other directions, or a divergent H2 history.
Large W also does not refute direct control of the primitive image:
(27,8) retains precision 21 and surplus 21-log_2(35) regardless of
the expense of its particular lift.

Every new image is compared with ordinary prefix reconstruction. If
M=T+j covers its primitive precision nu, then

```text
P_M(a,b)=a(P_M,E_M)+(0,P_M b-a E_M),
2^nu divides P_M b-a E_M.
```

P_M is odd, so this is precisely the scope of
[[theory/g2_divergence/L1015_order_image_odd_saturation/_index|L1015's odd-saturated ordinary-prefix comparison]].
No new congruence class has escaped the ordinary prefix lattice.

## Next mathematical link

The live question is quantitative: on moving legal H2 banks, control
the selected preimage modulo the full image kernel and all content,
or control the primitive pair directly at the cofinal odd shifts.
The estimate must use the original bounded depths and inverse
admissibility. They are not consequences of normalized pd times,
finite-rank images, constant alignment or cofinal nonvanishing alone.
The coupled modules are a tested non-scalar construction; their
moving-bank height law remains unproved.

All positive-seed evaluations use the same original integer. Refreshed
finite lifts, 2-adic tapes and empirical densities do not supply this
integrality premise. Signed cycles, the quinary multiplier, V, and
full-digit seed four remain explicit controls on every generic estimate.
