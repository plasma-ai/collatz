---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport
desc: "Literal signed survival transport, a finite first-dip ceiling, and the remaining ordinary-residue suppliers."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:43:06Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport

***

The target is convergence of every positive integer, through the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/descent_stopped_payments|original-start stopped pair trace]]
or its literal survivor counts. All results here have author standing.
The all-horizon estimate remains open. The
[[research/spine_potential/adjacent_pair_trace/quadratic_trace|quadratic-trace reduction]]
and the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/full_unit_transport|centered-prefix criterion]]
give equivalent forms of that target, not weaker keystones.

## Original starts and an explicit signed supplier

Use T(x)=x/2 for even x and (3x+1)/2 for odd x. For N=2^k>=2,
I_N={N+1,...,2N} and h_N=k+2, write x_t(m)=T^t(m),
tau_m=min{t>=1:x_t(m)<m}, and S_N(t)=#{m in I_N:tau_m>t}.
Counts are in integer normalization; dividing each by N keeps the original
annular weights and never normalizes by the number of survivors.

A length-t word has T^i(m)=(P_i*m+B_i)/2^i and the ceiling

```text
U_w=min_(i<=t,P_i<2^i) floor(B_i/(2^i-P_i)),
```

with infinity when there is no contracting prefix. Its actual survivors
at t>=h_N are precisely those with r_w in I_N and r_w<=U_w. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/conditioned_tail_transport|literal binary-lift calculus]]
retains both conditions. Once 2^j>2N, only one of the two residue lifts
can retain the original positive start. Its endpoint parity chooses that
lift, not an independent bit.

For rational x define the killed fair reference

```text
p_0(x,m)=1_(x>=m),
p_(l+1)(x,m)=1_(x>=m)*(p_l(x/2,m)+p_l((3x+1)/2,m))/2,
mu_N(t,L)=sum_(m in I_N,tau_m>t) p_L(x_t(m),m).
```

This is the fraction of formal branches passing the old threshold. It is
not the continuation frequency of the actual residue. For example, the
six-step prefix of 27 has (r,P,B,D)=(27,243,287,64) and endpoint 107.
The formal even child 107/2 exceeds 27, whereas the genuine even residue
child is 91, outside I_16. The original 27 must take the odd branch.

For H>t, [[theory/models_computation/pair_trace/L6004_signed_survival_transport/_index|L6004 proves the exact signed identity]]

```text
S_N(H)=mu_N(t,H-t)+J_N(t,H),
J_N(t,H)=sum_(u=t)^(H-1) sum_(m in I_N,tau_m>u)
  (1_(x_u(m) odd)-1/2)*D_(u,H)(m),
D_(u,H)(m)=p_(H-u-1)((3*x_u(m)+1)/2,m)
                         -p_(H-u-1)(x_u(m)/2,m).
```

The branch advantages lie in [0,1]. The precise missing supplier is

```text
For every N there exists finite kappa_N>=0 such that
J_N(t,H)<=kappa_N*sqrt(mu_N(t,H-t))
for every H>t>=h_N.                                    [GAP CUT]
```

This is equivalent to convergence: at fixed t=h_N the reference mass
tends to zero, forcing an integer survivor count to vanish; convergence
conversely leaves finitely many nonzero pairs (t,H) on each interval.
Neither the identity nor negative drift of the reference proves CUT.
A single constant for every N is stronger; its converse from convergence
and the existence of any such constant are not proved here.

## Tests that distinguish the missing inputs

The complete guarded census on I_(2^27) gives S(231)=115 and S(259)=57.
The fair expanding-word comparison on the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/conditioned_tail_transport|conditioned-tail page]]
fails with constant three. For the height-conditioned model above, exact
lower and upper bounds coincide on all 115 retained states and give

```text
mu_(2^27)(231,28)=1645913899/33554432,
57<=mu+3*sqrt(mu).
```

Thus conditioning on actual height repairs that particular test. It does
not give a uniform theorem: [[theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/_index|L6005 refutes every constant at most 17/2]]
at N=16,t=6,H=55, where both 27 and 31 survive but
mu<=29357014177405/562949953421312.

The original-weight removal test still gives

```text
Z_16(29)=241/32, Z_16(30)=363/32,
previous removal credit=81/32,
unpaid increment after that credit=41/32.
```

These data do not exclude all larger constants, suitably spaced
contractions, or every signed transport. Consecutive strict survivor-count
contraction fails because S_16(29)=S_16(30)=2.

[[theory/models_computation/pair_trace/L6002_maximal_first_dip_carry/_index|L6002 supplies an attained maximum beta_a of first-dip carries]],
where t_a=bit_length(3^a),

```text
beta_0=0,
beta_a=3*beta_(a-1)+2^floor(log_2(3^(a-1))),
V_a=floor(beta_a/(2^t_a-3^a)),
M(H)=max({V_a:t_a<=H} union {0}).
```

An integer surviving its first dip must be at most V_a. Hence, for every
m>M(H), actual survival and coefficient survival agree through H. Since
M(259)=4862, the 115/57 count test already lies entirely in this regime.
Its unconditioned discrepancy is a residue-distribution problem; survival
after a first coefficient dip is not responsible for it.

[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|L6003 proves for every m>1 that chi(m)<=5754 implies tau_m=chi(m)]]
by the finite-to-seed reduction M(5754)=841477 and an exact check of all
2<=m<=2^20. This covers the 27/31, 47 and 251 examples and the N=16
removal window. It says nothing about whether chi is finite at an
arbitrary start. For the two survivors in the removal test, U is infinity
at both times 29 and 30.

## A complete conditional proof sketch

Put s_t=A_t log 3-t log 2 and
e_t=sum_(j<t,x_j odd) log(1+1/(3*x_j)). The exact identity is
log(x_t/m)=s_t+e_t. [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the reciprocal mass of every finite distinct segment]]
and therefore bounds e_t independently of time on a nonrepeating orbit.
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 uses this to prove the coefficient-stopping equivalence]]

```text
no divergent positive orbit
  <=> chi(m)<infinity for every positive integer m.       [GAP NE]
```

The bridge is held: on a divergent orbit s_t tends to infinity, and the
suffix from its unique global minimum has every coefficient prefix
expanding. Conversely an all-expanding positive suffix cannot be bounded,
because a positive +1 cycle has strictly contracting coefficient product.
NE itself remains open. On its residual all-expanding words U=infinity;
no improved upper bound on a finite ceiling can reject them.

[[theory/models_computation/pair_trace/L6007_danger_height_separation/_index|L6007 separates the cycle and divergence obligations]].
Let O_N,E_N count odd and even alive visits with m<=x_t(m)<2m.
Even danger causes immediate descent, so E_N<=N. A bound

```text
(O_N-E_N)/2 <= kappa_N*(1+sqrt((O_N+E_N)/4))              [GAP DZ]
```

is equivalent to finitely many odd danger visits. For all N it is exactly
the exclusion of nontrivial positive cycles. Bounded stopped logarithmic
height mass for every N is exactly no divergence, hence equivalent to NE.
Thus a second complete conditional route is

```text
(DZ for every N) and NE => no nontrivial cycles and no divergence => C.
```

It exposes two still-open suppliers; it does not derive them from the
one-step danger observable. The time-dependent D in CUT cannot be replaced
by danger alone.

## Repairs and their exact limits

Bounded carry removes the need for an additional sparse-return premise
when extracting the expanding suffix. It does not prove that a divergent
orbit cannot return below a constant times t^(1/3) infinitely often.
Summability controls visited values, not their time order. The distinct
abstract sequence taking (2j+1)^2 at times 2^(j^2), j>=1, and 2^(t+1)
elsewhere has convergent reciprocal sum and such sparse returns. It is
not a Collatz orbit and refutes only that summability implication.

Nor does finite carry alone force the signed defect to vanish. The
formal all-odd path from 3 has x_t=4*(3/2)^t-1 and finite reciprocal mass,
yet survives forever. Its third prescribed odd step is applied to the
even integer 8 and gives 25/2: it fails the actual parity condition.
It refutes a carry-only relaxation, not the integer supplier.

Revealing a fixed j additional actual bits makes the reference
mu_N(t+j,L-j) when L>j. It is only a row shift. Revealing a horizon-sized
prefix may make the reference exact while losing the fixed-height decay
used in the extinction proof. A repair of that kind needs its own uniform
decay estimate.

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/_index|quarter-horizon adaptive comparison]]
supplies that estimate for cuts bounded by floor(L/4), even with the
worst allowed revealed heights. Its exact asynchronous identity retains
the selection and killing terms. The selected signed supplier remains
convergence-equivalent, and bounded stopping alone does not prove it.

The first-dip carry maximum does not order residues: at length seven,
the words 1110100 and 1101100 have (B,r)=(73,7) and (85,59).
Maximizing B raises the descent margin from 256 to 2688. The still-open
integer slice is

```text
B_w=(2^t_a-3^a)*m+2^t_a*ell,
w an actual first-dip word, 2<=m<=V_a, ell>=0.          [GAP SLICE]
```

Uniform exclusion of SLICE is not proved; V_a>=floor(a/6) prevents a
fixed checked seed interval from closing it. Even proving this optional
exclusion would leave NE. It has not been shown necessary for C and must
not replace the target by a stronger coefficient-stopping conjecture.

[[theory/models_computation/pair_trace/L6006_predecessor_join_obstruction/_index|L6006 refutes a convenient fixed-length fixed-count predecessor repair]]:
27 never has a smaller positive source with the same state and cumulative
odd count at the same elapsed time. At fixed length and count, the carry
move B'=B+3^a*q would provide such a source m-q if 0<q<m. Its unconditional
existence is therefore false.

A possible repair allows both count and length to change. For words
(t,a,B) from m and (s,b,C) from n, the exact join condition is

```text
3^a*2^s*m+2^s*B=3^b*2^t*n+2^t*C,  0<n<m.             [GAP JOIN]
```

Both words must belong to their stated integer. First tests show that
27 reaches 31,47,251 in 3,4,27 steps, while 27 first joins any smaller
positive orbit at time 59, at 23=T(15), exactly its first descent.
Demanding a strictly earlier join is already false. A useful new
construction would derive the late join without assuming an exit, or
show that failures of exact carry moves force growth of the required
positive source residue. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/inverse_efficiency|source-conditioned inverse-join recurrence]]
is a concrete tool to test; its local ternary congruence must retain the
full incoming source condition. No conclusion of that work is imported.
The all-start existence of JOIN is itself equivalent to C by induction.

## Landing envelope and controls

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/arithmetic_profile|explicit multiplier-gap landing profile]]
still pays its stated canonical families and the finite 47 and 251
examples. Its sufficient conditions t<=2 log y and m*delta>=2t/3 fail
in those long or near-cancellation examples, although the cubic term pays
them. Neither failure refutes the profile. A general finite landing
payment remains open, and a finite landing statement does not bound every
prefix of a hypothetical never-descending integer.

For 3x-1 the cycle 5,7,10 gives stopped Z_4/H^2 tending to 1/36.
For 5x+1 the cycles through 1 and 13 give liminf Z_8/H^2>=1/9800.
Both are exact cycle controls, not inferences from apparent finite
divergence. Start 5 in either control has no endpoint in the complete
forward orbits of any smaller positive start. The coefficient bridge
uses the +1 cycle sign, and the reciprocal compression uses multiplier
three. No control is incorrectly proved extinct.

## Relation to source arguments

[[../library/garner_1985_heights_collatz/_index|Garner's parity constructions]]
motivate exact residue reconstruction, but no exhaustive stem classification
is assumed. [[../library/elia_tucker_2015_consecutive_integers_collatz/_index|Elia and Tucker's counterexamples]]
explain why that extra exhaustiveness premise would require a separate proof.
[[../library/tao_2019_almost_all_orbits/_index|Tao's almost-all theorem]]
has logarithmic-density scope; it supplies no assertion about every fixed
original start and all horizons. The proofs above are self-contained and
import none of these source theorems.

## Evidence and remaining decision

The individual claim entry points check their exact scopes. This page's
`evidence/literal_survival/main.py` additionally reruns the complete guarded
N=2^27 census and compares every retained original state, computes the
height-conditioned fraction, and replays the N=16 original-weight removal
gap. Its quick mode replays retained rows but explicitly does not establish
census completeness. The retained rows are mathematical inputs, not a
cached success report. All arithmetic is integral or rational.

The remaining step is a quantitative joint residue estimate such as CUT,
or an explicit source-respecting construction supplying NE and the cycle
exclusion. The finite ceiling theorem locates the failure in the required
tests; it does not supply that all-horizon step. No general impossibility
theorem for signed transport follows from these scoped obstructions.
