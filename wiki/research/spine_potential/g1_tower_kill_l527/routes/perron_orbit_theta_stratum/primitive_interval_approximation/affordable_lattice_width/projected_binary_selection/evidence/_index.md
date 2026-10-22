---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence
title: Exact complete-span binary selection controls
desc: |
  Saturated complete prefixes are tested for formal and evaluated rank,
  exact collinear error, cheap-core membership and full-contact primitive
  restoration. Pole and overlap models have priced companions. An odd
  divisor certifies a proper span; complete contact lines test weighted
  state and sparse-transition bounds, with exact negative boundaries.
tags: []
sources: []
created: 2026-10-21T16:57:52Z
updated: 2026-10-21T16:57:52Z
---

# Exact complete-span binary selection controls

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/main.py|main.py]]: ...

***

The [entry point](main.py) checks the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|binary supplier sketch]],
its [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/cheap_core|cheap complete core]]
and its [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/pole_controls|complete lower-cap pole controls]].
It also checks the finite
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/model_gluing|overlap innovation]]
and the explicit family in
[[theory/g1_tower/L941_proper_binary_contact_spans/_index|L941]].
The [[theory/g1_tower/L942_binary_hankel_weighting/_index|complete contact-line family in L942]]
tests the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/hankel_certificate|weighted finite-state scalar certificate]].
The [[theory/g1_tower/L943_sparse_binary_contact_models/_index|sparse binary theorem]]
and its [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/sparse_models|five-term counterfamily]]
are tested on their exact support, original contact and complete spans.
The [[theory/g1_tower/L944_unbounded_binary_denominator_coefficients/_index|unbounded coefficient family]]
tests fixed-base failures against their explicit scalar and width exits.
It is author-recorded work by Plasma AI. Author execution confers no
independent verification tier.

## Inputs and exact construction

The checker imports the original
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/evidence/main.py|complete-prefix implementation]]
at its public path. It reads that implementation's original
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/evidence/assets/words.json|seven-word asset]]
and [controls.json](assets/controls.json),
[hankel.json](assets/hankel.json) and
[sparse.json](assets/sparse.json) and
[coefficient_envelopes.json](assets/coefficient_envelopes.json).
Small complete lattices are
reconstructed; larger structured cases use the exact algebraic
certificates specified below. No cached basis or cached success is an input.

The imported basis routine checks full contact, full kernel rank,
the integer right inverse and exact reduction inequalities. The local
entry point uses the last admissible Gram length at H=D^floor(M/4),
checks every omitted length and every retained generator's joint
height, and computes formal and evaluated ranks separately. The
proper periodic control has full rank 34 and selected rank 33.
The three scalar controls have formal and evaluated rank one;
the other four original controls already have evaluated rank two.

The cheaper prefix is separately reconstructed at
B=(L+1)c_(L+1)2^M. Its complete price lies below the original
H in all seven retained cases. In the formal-line cases the
checker measures primitive contact, restores its lost power of
z, checks the exact integer form of the cube-fiber inequality,
and verifies membership of the restored row in the original price.
The proof with the larger asymptotic cube side is separate from
these finite T=1 controls.

## Pole controls and their scope

The new asset gives every coefficient of the two primitive models
and their independent companions. Polynomial multiplication checks
the identities 256z^16 and 12288z^20, not a floating determinant.
The lower-cap kernels are reconstructed as complete saturated
lattices, and all their generators already lie below H. The
degree/contact proof on the owning page covers all S_H above
the stated constant thresholds at those caps.

The positive pole intervals are certified by exact endpoint signs
and coprimality. At each prescribed depth 6, 7, 10, 16 and 32,
the checker verifies the exact comparison and its rational
denominator bound. These finite values do not replace the proof
about varying depth on the owning page. At the larger target caps
10 and 12 the whole reconstructed spans have evaluated rank two,
and the explicit companions are inside the original H budget.

A further control appends one binary transition to the first word.
Its reduced primitive model loses one contact genuinely. Restoring
z recovers the original full contact. Multiplication by Dz-x first
gives an individually paid common evaluation zero; the allowed
z/(Dz-x) division is checked for integrality, cap, full contact
and its D-x height contraction. No real combination is divided.

## Complete overlap and proper-span controls

The overlap word uses transition pairs 10 at pair indices -1
modulo 7 or 9, and 01 elsewhere. Its reduced degree-30
model first disagrees at coefficient 125. The checker reconstructs
all complete cheap cores for M=112,L=70,d=16 at starts
0,8,16,24,32,40,48,56. It measures contact loss exactly and
checks the shifted models, the integer cube bound ell<=50 and
the resulting innovation deadline. The explicit degree-49/63
pair at start 32 has determinant 119415758869495808z^112.
Both rows belong to the original cheap cube price. The actual
infinite periodic continuation is checked separately and supplies
an independent bounded-model exit.

For L941, the checker reconstructs the polynomial Bezout identity,
integral remainder and companion, odd common divisor, contact and
height bounds. Small algebraic controls use (h,M) equal to
(2,14),(3,20),(4,26),(8,48). These small controls do not assert
that the asymptotic height interval has opened.

The coupled controls use n=7,8,9,10, with the parameters
k=2^n,d=n+6,M=ceil(16k/d) and the parity-adjusted cap
specified by L941. Additional cap increases of three occur at
n=8 and n=10. The n=7 case reconstructs the complete saturated
prefix: full rank 40, selected rank 39, formal rank two and
evaluated rank two. Its growing cube T=floor(sqrt(d)) is
also reconstructed and lies inside the original price. The
theorem's sufficient whole-inflation inequality is false at
this n=7 input; it is not silently applied there.

At each larger coupled input the exact whole-inflation inequality
is true. The explicit polynomial certificates and the proof's
dimension argument identify the complete affordable hyperplane;
the checker does not run a dense full-lattice reduction on those
larger cases. It checks the strict integer inequality, explicit
pair, degree count and literal interface. The universal statement
about every height-bounded row and every sufficiently large n is
proved in L941, not inferred from this finite list.

## Weighted finite-state controls

The checker forms U=K^(-1)K_N from exact Hankel blocks and
independently computes its columns as polynomial remainders
modulo X^s Q(1/X)/Q(0). It uses the actual primitive contact
and removes the numerator's polynomial part by the stated
offset t=max(0,deg P-s+1). With W=diag(2^i), the weighted
norm is at most 3^N on all three inherited complete collinear
controls. The ordinary norm exceeds 4^N on `three_run`.
Both retained lower-cap pole models fail even the weighted
4^N bound. These are positive and negative finite controls,
not an all-word conclusion.

For L942, dense matrix controls use h=3,4 and M=42h.
The h=3 case also reconstructs the entire saturated prefix,
of rank 34 with formal and evaluated rank one. Its selected
literal row is checked through the full interface below.
The fixed 63 polynomial remainders are checked exactly,
including Y^25=Y^11+Y^9+Y^7-Y^2-1 modulo chi_0.
The proof gives the uniform remainder bound analytically.

The coupled inputs are n=9,10,11,12,13. Cap increases of
three and seven occur at n=12 and n=13. Their contact
lengths are 547,1024,1928,3641,6899. Each input checks the
binary prefix, full contact, primitive model, original height
budget and degree inequality identifying the whole contact
line. Small n are algebraic controls; only sufficiently late
windows are asserted to fit a single depth plateau.
Large matrices are represented by their proved sparse
quotient formula; no large dense inverse or lattice reduction
is substituted for that formula. The raw norm and its explicit
bad-entry inequality fail the proposed 4^N bound at n=12,13
and do not fail it at the three smaller boundary inputs.
Every weighted norm passes the 3^N bound, and every actual
common comparison lies in (1,2).

At n=12, M=3641 and L=2278, the explicit model row also
undergoes every same-row literal check. Thus the retained
unweighted failure has a fully priced scalar exit, with no
missing contact or integer-weight step. A damaged numerator
is rejected on every member. The universal all-height and
cofinal assertions are the algebraic theorem, not extrapolations
from these seven controls.

## Sparse transition and factor controls

The sparse checker forms every tail equation on the actual denominator
support, computes its exact rational rank and checks the two separate
binary cancellations at each step. For four terms it compresses only
consecutive proportional rows. It then finds three independent adjacent
classes, checks all four binary column profiles, and verifies that the
middle actual row balances all absolute weighted coefficients. Dyadic
coefficient bounds, ordinary joint height, positive denominator value,
actual scalar error and restored width are checked separately.

The asset retains a four-term degree-seven model with contact sixteen,
a binomial model with contact eight inside a twelve-coefficient word,
and the three-term boundary P=1-7z-z^2, Q=1-8z+6z^2.
The binomial row needs exactly four powers of z to restore its full
contact; omitting them is rejected. The three-term boundary has
m=p+s=4 and a pole in (1/8,1/7), certified by exact endpoint
signs. It does not satisfy the theorem's strict surplus hypothesis.
A constant-denominator boundary checks the empty tail matrix separately;
it makes no claim to fit a target cap.

The four-term family controls use alpha=2^(h-1), T=alpha z^h,
A_h=1+z+sum_(i=2)^(h-1)2^(i-1)z^i and

```text
P=A_h(1+T^2)+zT,    Q=(1-T)(1+T^2).
```

Coefficients are generated independently by binary blocks: at
i=hj they are alpha^j; at i=hj+1 they are alpha^j
times 1+b_j, where b_j is the periodic flag (0,1,1,0);
at i=hj+t with 2<=t<h they are 2^(t-1)alpha^j.
Exact multiplication checks this construction's original contact.

The five-term family is the owning page's explicit
Q=(1-2z)[1+2^h z^h(1-z)] and P=(Q+z^(h+2))/(1-z).
The checker expands the rational model by an independent sparse
integer recurrence through index 3h+2. Its first nonbinary ratio
is exactly four there. It checks the false coefficient envelope
and the successful radius-three factor inequality
(2/3)^h(4/3)<1. Its actual comparison and error are bounded.

Small inputs are (terms,h,M)=(4,3,27),(4,4,36),(5,11,35).
The first and third reconstruct complete saturated prefixes of
rank eight and nine respectively. Every basis row is already
under the original height, and both formal and evaluated rank
are one. Larger inputs use n=7,8,9,10, M=158,293,547,1024,
with cap increases three and seven at the last two inputs.
Both families are tested at each n; h=floor(M/9) for four
terms and h=ceil((M-2)/3) for five terms.

Every family member checks coprimality, Q(0)=1, p+L<M and
8p<=3M. The owning degree argument identifies the whole contact
lattice with the integer shift basis. The truncated reciprocal
1/Q supplies its unit triangular block's integer right inverse,
checked by exact polynomial multiplication. This is the larger
cases' saturation certificate, not a rational nullspace with
rowwise denominator clearing. Every shifted basis row has the
same paid height. The explicit original model undergoes all
same-row checks below, and the two small reconstructed prefixes
also select an original reduced generator for those checks.

The general sparse theorem and the five-term family's complete-span,
price-slack and cofinal scope are algebraic proofs. These finite
controls do not assert sparse models or bounded bad-factor degree
for every binary word. Damaged contact is rejected on every family
member.

## Unbounded coefficient controls

For L944 the checker constructs U, V, P and Q from the listed
pairwise coprime periods. It generates the coefficients independently
from the divisibility indicators, and checks the full rational-series
identity through the first nonbinary coefficient. The first failure is
exactly a ratio of three. It checks coprimality, the entire contact-line
degree criterion, the original joint-height bound, and the integer
right inverse from the truncated reciprocal of Q.

The small periods (11,13,17) use M=210,L=131,d=10.
The complete saturated prefix has rank 54, all below the original
height, with formal and evaluated rank one. The coupled examples are:

| n | Periods | M | L | p | Full rank | Q_2 | Failed base |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 11 | 47,53,59,61,67,71 | 1928 | 1205 | 706 | 500 | 10 | 3 |
| 12 | 43,47,53,59,61,67,71,73,79,83 | 3641 | 2278 | 1254 | 1025 | 18 | 4 |

Their first failures are at indices 4981 and 4041, beyond the
retained contact. The larger cases use the algebraic full-kernel
and integer-right-inverse certificate, not dense lattice reduction.
The exact common comparison is checked against its independent
positive-factor expression. Its scalar error, Q(q)>7/8,
N(Q)<(3/2)2^r, paid width and full same-row literal interface
all pass on the original model. Damaged contact is rejected.

The factorial parameter formula is separately checked at
n=7,10,20,40,80,120 for pairwise coprimality, degree slack,
binary contact interval and a sufficient integer price inequality.
These are parameter-only checks: no large polynomial or full lattice
is constructed at those larger indices. They do not prove the
asymptotic quantifiers, which follow from the owning proof.

## Same-row checks

Every selected finite literal witness is checked for all of:

- Degree, every original contact coefficient and ordinary joint height.
- The actual error Q(q)H_M(q)-P(q) and its N(Q)(2q)^M/(1-2q) bound.
- Integer weights W_j=c_(L+1-j)Q_j and every normalized kernel equation.
- The exact reverse-lift factor c_(L+1)<=2^(L+1) on both entries.
- Integrality of B D^(L+1)[yQ(q)+(1-u)P(q)], its full aM valuation,
  its ordinary absolute-value bound and nonzero value on that same row.

The finite literals use two explicit rational tails. They are
finite cylinders, with no asserted fixed-denominator infinite seed.
The proof supplies the signed infinite implication under its exact
normalization premises. A wrong numerator coefficient is rejected
by the original contact equations. Preconditions remain enforced
under optimized Python.

## Execution and limits

From the repository root:

```sh
uv run --no-sync python -B -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/evidence/main.py
```

Default and `--quick` reconstruct the same declared finite domain.
Arithmetic uses integers and rational numbers, with one python-flint
thread from the pinned project environment and the shared Checker
and argument parser. A full run takes about thirty seconds on one
CPU thread; the larger periodic controls use explicit polynomial
certificates instead of dense lattice reduction. The entry point
writes no files. Its runtime
manifest [runtime_closure.json](assets/runtime_closure.json)
records the repository imports and environment files.
Discovery probes are not evidence inputs.

The checks certify these complete finite constructions and the stated
interfaces. They do not prove uniform spectral control, the remaining
linear-degree scalar estimate, a cofinal independent evaluated pair,
an overlapping literal window cover, or L527.
