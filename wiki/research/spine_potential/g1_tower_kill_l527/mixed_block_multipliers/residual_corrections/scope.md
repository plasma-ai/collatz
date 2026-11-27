---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/scope
desc: Checkpoint endpoints, source normalization and tested circuit repairs identify the exact missing cumulative integer estimate.
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/scope

## Checkpoint chains and the charged endpoint

Use the native notation of the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/_index|complete sketch]].
A maximal consecutive chain of present-dominated times starts at zero
or after an even step: if t is present-dominated and its predecessor is
odd, sigma_(t-1)=sigma_t+5 makes the predecessor present-dominated too.
Under H1, every sufficiently late chain has positive depths and consists
of odd times. An even-to-odd transition raises sigma, so cannot join
two present-dominated times.

Let a chain begin at h_c with depth a_c, have length ell_c, and end at
depth b_c=a_c-ell_c+1>=1. Write h'=h_(c+1) and
E_c=h'-h_c-a_c. The next chain starts at the first maximum strictly
after the current chain. The first following score is sigma_end-5 and
is not present-dominated, so a later score strictly exceeds it. Hence

    epsilon_c=sigma_end-sigma_(h') in {0,1,2,3,4},
    E_c>=1,   3a_(c+1)=5b_c+2E_c-epsilon_c.

Ties are necessary: at source27, h=14, a=3, ell=2, b=2, h'=18,
a'=4, E=1 and epsilon=0. The orbit reaches its cycle, which certifies
the entire future maximum in this finite example.

Since E_c<=(3a_(c+1)-1)/2, one obtains
h_C-h_0<=(5/2)sum_(c=0)^C a_c. The right side includes the run
starting at the terminal cut. It is not occupied length before that cut.
At source43349, h_0=0,a_0=ell_0=b_0=1 and h_1=10,a_1=7,E_0=9,
epsilon_0=2. Only one position of the counted head runs lies in [0,10).
The source reaches1 in41 steps. Thus an endpoint-free finite-cut 2/5
reading is false. At the exits N_C=h_C+a_C, all counted runs are
inside the interval and

    N_C-h_0<= (5/2)sum_(c=0)^C a_c.

This yields the cofinal exit-cut density. The smaller all-cut density
(5-3log2(3))/5 is a separate result,
[[theory/g1_tower/L11125_present_dominated_density/_index|L11125]].
It implies an atom at -1 in every empirical 2-adic limit under H1,
without excluding such an atom.

Let Psi_t=3log2(x_t+1)-2t and x_(h_c)+1=2^(a_c)m_c, with
mu_c=log2 m_c. Every step decreases Psi by at least
kappa=5-3log2(3)>0, and

    3(mu_(c+1)-mu_c)
      =5(ell_c-1)+epsilon_c-(Psi_(h_c)-Psi_(h_(c+1)))
      <=5ell_c-1-kappa(a_c+E_c).

These size constraints do not exhaust integer compatibility. The full
gap retains the equation

    2^(E_c+a_(c+1))m_(c+1)=3^(a_c+k_c)m_c+rho_c,

where k_c counts all gap odd steps and rho_c is the actual positive
even-injection toll. A classification reducing this relation and its
future congruences to the size constraints is unproved.

## Complete finite corrections

Put A=1-w and let P_N be the entire positive-time part of
|A|^2+|R_N|^2. Exact convolution gives S=||P_N||^2 and
D=||A P_N||^2+||R_N P_N||^2, with

    h=A(1-(S/D)P_N), h_0=1,
    ||h||^2+||h Z_N||^2=2+2B_N-S^2/D,

where B_N is the number of complete residual blocks. This replays the
full-gradient family; it is not a superior optimizer relative to
[[theory/g1_tower/L11120_correction_rank_cost/_index|the larger covariance construction]].

| source | cut | blocks | positive-time terms | complete energy |
| --- | --- | --- | --- | --- |
| 97 | 9 | 4 | 23 | 2178/269 |
| 97 | 14 | 5 | 38 | 499/52 |
| 871 | 76 | 29 | 1523 | 6563842/141607 |
| 871 | 84 | 31 | 1745 | 8649848/174775 |
| 871 | 91 | 34 | 2102 | 4238074/78367 |
| 65535 | 17 | 1 | 2 | 7/2 |
| 65535 | 23 | 7 | 65 | 39886/3273 |

Every product is retained through time2N. Source871's cuts76 and84
are globally present-dominated, with depths6 and4; source65535 starts
at a present-dominated depth16 run. The following complete returns
increase these prices. This ray supplies no local-payment inequality;
its failure does not classify all growing corrections.

At source97 the exact unit-scale kernel in
[[theory/g1_tower/L11126_full_scale_residual_credit/_index|L11126]]
does retain negative signed credit. The free-phase comparison drops only
the new relation, keeps the complete old weight, and pays a strictly
larger positive baseline. Sources97+k*2^14 for k=1,2,3 share the same
fourteen parity digits but lack the head relation. The exact
alternating-prefix repair in
[[theory/g1_tower/L11127_alternating_prefix_circuit/_index|L11127]]
forces e=k and a fixed-source upper bound on k. A later-head repair
must use eta_(t+h') eta_t=w^(d+e-2k)eta_(t+h)^2 in the original
weight. Neither tested repair gives a cofinal same-integer family.

## A precise relaxed-model failure

Take the formal word 1^1 0 1^2 0 ... and independent head phases,
keeping its complete block lengths. Its present-dominated depths tend
to infinity. Prescribed positive real affine evolution from v_0=2^16
has core levels at run j bounded below by

    17-2j+(log2(3)-1)j(j-1)/2
      >=(7j^2-55j+408)/24>0,

using 2^19<3^12. These assigned depths are not claimed to be actual
integer valuations. The independent phases are not the characters of
that real evolution or of one integer.

For B_J=sum eta_j(1-w^(b_j)), every signed conditional mean vanishes.
Conditionally in w, the second moment is S=sum|1-w^(b_j)|^2 and the
fourth is at most2S^2. Cauchy--Schwarz then gives probability at least
1/8 of |B_J|^2>=S/2. Since 0<=S<=4J and integral S=2J, a set of w
of measure at least1/3 has S>=J. Consequently

    M(B_J)>=(1/24)log(1+J/2),

which is unbounded. Thus the skeleton and generic analytic estimates
alone cannot pay the baselines. The missing integer head-label and
toll compatibility is precisely what this model discards.

## Other tested inputs and open scope

The exact private-prime test at source2^100-1 finds its maximum at
time100 and entry to1 at time937. At cut101 its sole head has no
private prime; at cut102 one of two heads does, but no present-dominated
head does. At cut938,391 of410 heads have a prime outside {2,3} absent
from every other head, including179 of188 present-dominated heads.
This bounded source proves no asymptotic coloop assertion on a divergent
H1 source. Such growth would be a lower consumer, not an upper supplier.

The evidence also tests prescribed positive real schedules with large
and small gaps. Their core levels fit the checkpoint size allowance.
No quantitative inverse linear-forms estimate is supplied: qualitative
core growth would not contradict an allowance of linear size in depth.
If E is bounded and ell/a<=beta<2/5 eventually, the displayed exact
chain equation forces geometrically increasing depths. Its fixed
clusters then fall within the stated bounded-run scope of
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]],
subject to that result's imported-premise qualifications. This scope
comparison supplies neither bounded E from H1 nor a new use of an
external S-unit premise.

Parameter time-Hardy normalization must also remain distinct from
bidisk-origin normalization. For the actual source4 at cut2,
F=u^4+s u^2 has bidisk-origin optimum3, while its parameter optimum is
(3+sqrt(5))/2. The finite optimum and the valid boundedness consumer
therefore do not classify every permitted H1 supplier.

The main gap is the cofinal cumulative H1 price. The separate additive
supplier, paid even/full comparison, private-head upper bound, orbit-rank
rate, disconnected or growing-lag multiplicity control, frozen-limit
clock rate and frozen-limit arithmetic class remain open. These are
alternatives or necessary diagnostics, not extra proved premises.
All identities retain the controls: the periodic native, signed and
quinary examples have h=1-s^p and complete energies6,8,16. The signed
fixed point outside the positive shifted chart has the direct additive
factor1-s and energy4. None of the scoped failures refutes the target
or a same-source H1 upper estimate.
