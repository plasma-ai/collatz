---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/reset_storage
desc: What the second reset actually implies, the exact original-bank storage dictionary, and the remaining coincidence or paid-creation input.
tags: []
sources: []
created: 2026-10-27T00:51:48Z
updated: 2026-10-27T00:51:48Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/reset_storage

***

The target remains
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_packing|finite
ranked packing and complete paid reset]] give a conditional whole-target
argument. Its arithmetic upper bound on accumulated losses remains open.
The following deductions have author standing and do not close that gap.

## The second reset is a necessary lower bound

Write a paid reset as X_i>=g_i+H_i and its exact signed remainder as
R_i=X_(i+1)-p*d_(i+1)-H_i. Then
[[theory/g1_tower/L3607_reset_remainder_lower_bound/_index|L3607 gives]]

```text
X_0+sum_(i<j)(p*d_(i+1)-g_i+R_i)
 =X_j+sum_(i<j)(X_i-g_i-H_i),
sum_(i<j)R_i>=sum_(i<j)(g_(i+1)-p*d_(i+1))+H_j-H_0.
```

For the packing with p=1/100 and w_r=2^(1-r), the shifted pd window
therefore gives liminf sum R_i/N>=delta=1-3log2(3)/5-p on a hypothetical
H1 orbit. The same lower bound holds for the original all-run spread.
The initial high-price value H_0 is finite and is a fixed charge.

Consequently the reset alone cannot supply the desired upper estimate.
This is not a no-go theorem for an arithmetic upper bound below delta.
Such a bound would contradict this necessary lower bound, as intended.
The complete H1 supplier is equivalent to the target by contradiction and
vacuity. A finite chain with a large remainder does not falsify an eventual
H1 statement with a fixed original-bank charge.

In the deep control, with s=12 and eighteen complete intervals,
N=9255 and the reset drift is 891063/100. The lower bound obtained
from the next gains, before subtracting H_0, is 891363/100. Their
difference is the final gain minus the first gain. These are exact
finite calculations, not a proof that H_0 is uniformly small over
different original integers.

## What an original bank records

Fix one exit bank B_0. At a later anchor c_l, let a_l be the odd
count since that exit, let K_l=e_l-e_0, and write

```text
2^K_l*m_l=3^a_l*B_0+D_l,
epsilon_l=D_l/3^a_l>=1.
```

The [[theory/g1_tower/L3608_toll_record_dictionary/_index|exact toll dictionary]]
gives

```text
D_l/2^K_l=epsilon_l*m_l/(B_0+epsilon_l),
c_l^*=D_l modulo 2^(K_l+1),
ell_l=(K_l-bit_length(c_l^*))_+.
```

The symbol c_l^* here denotes a canonical offset, not the anchor time.
The corresponding record is a maximal run ending at bit K_l-1.
A residue modulo 2^K_l gives only the segment below that bit; it
can extend upward and fail the designated endpoint condition.

If D_l<2^K_l, this is an unreduced structural record. Necessarily
m_l<=B_0 and ell_l<log2(B_0+1). Such records alone cannot make a
summably rank-weighted source grow without bound. With a separate
positive price p*a_l they also become unprofitable when a_l grows.
This is a bound on the prescribed records, not on every possible
assignment of resource to the orbit.

Otherwise a long record requires the normalized toll to lie very close
above an even integer:

```text
(epsilon_l*m_l/(B_0+epsilon_l) modulo 2)<2^(-v)
```

for a record of length at least v. Calling this a coincidence records
the missing arithmetic condition; it asserts no probabilistic law.
Fixed-dimensional run estimates at B_0 limit profitable coincidences,
but do not prove H1 would produce them.

The two positive designated records in the
[[theory/g1_tower/L3601_price_area_pd_counterfamily/_index|actual pd pole family]]
are both structural. Their cumulative tolls are

```text
(a,K,D)=(0,129,1),
(a,K,D)=(128,258,3^128+2^129).
```

The run lengths are 128 and 55, and the recorded lower bounds on the
priced resonance minus one are 127 and 1318/25. Thus that family
does not supply an example of deep coincidental storage.

For the depth-512 integer fixture the first two designated records
have lengths 512 and 214 and are structural. All seventeen later
records have nonpositive price-adjusted excess at threshold twelve.
Eight of the nineteen canonical offsets differ from their reductions
modulo 2^K. The actual maximal records after the structural ones have
lengths between zero and five. These finite controls do not refute
an eventual H1-specific creation law.

## Composing the reset before taking an envelope

A direct block repair keeps the complete D_l and uses L3606 just once:
when D_l<2^K_l,

```text
P_(w,s,p)(B_0)
 >=(K_l-bit_length(D_l)-s)_+-p*a_l
       +P_(w^+,s,p+2S)(m_l).
```

This avoids repeatedly charging the original prefix. However, the
structural restriction confines m_l to the finite set of positive odd
integers at most B_0 and confines the bottom record by the source
height. The displayed lower bound cannot diverge through those
terms as a_l grows.

Reducing D_l canonically repairs the domain only by changing the
target bank. If q_l=floor(D_l/2^(K_l+1)) and c_l^*<2^K_l, then

```text
3^a_l*B_0+c_l^*=2^K_l*(m_l-2q_l).
```

The new positive odd target is m_l-2q_l, not the actual bank m_l.
The same reset can be applied to it, but H1 gives no held estimate
on that target or its high-price resource. The deep fixture tests
the proposed automatic production of profitable bottom records and
refutes it. A general noncanonical capacity assignment remains open.

## Real continuation has its own missing input

Suppose the real toll series from the fixed original exit converges
to epsilon_infinity. This is an explicit hypothesis for the identities
here. Put theta_0=B_0+epsilon_infinity. At exit e_l define

```text
theta_l=3^(a_l+d_l)*theta_0/2^K_l,
epsilon_tail_l=theta_l-B_l.
```

The exact transport identity is

```text
3^a_l*theta_0/2^K_l=m_l+epsilon_tail_l/3^d_l.           (1)
```

Interpreting (1) as a zero block below the prescribed scale requires
epsilon_tail_l<3^d_l and a quantitative margin. Convergence of the
series from one fixed starting point does not provide that uniform
moving-tail estimate.

An explicit first test separates these conditions. For n>=0 set
D_n=100*3^n. Form a positional word with one hundred runs of depth
D_n at each stage, one even letter between equal-depth runs, and
2D_n even letters between the last run of that stage and the first
run of depth D_(n+1)=3D_n. At equal-depth transitions the anchor
score 3d-2c decreases; at each stage transition it is unchanged.
The next clearances are 3D_n-2 and 5D_n respectively. Thus all
anchors are pd, no even point is pd, and every pd point in stage n
has depth at least ceil((3D_n-2)/5). This is positional H1.

The number of even letters in every sufficiently long prefix is at
most one tenth the number of odd letters. Each ordinary intervening
zero has at least one hundred preceding odd letters available in
its stage, and each final gap of length 2D_n follows one hundred
complete runs of depth D_n. Earlier stages satisfy the same bound.
Hence a_t>=10t/11 apart from a fixed initial shift, and
sum_(even tau)2^tau/3^a_tau converges geometrically, since 3^10>2^11.

Nevertheless at the last exit of every stage the following even
gap contributes

```text
epsilon_tail>=2^(2D_n)-1>3^D_n.
```

Thus the claimed zero block at that exit does not follow from real
convergence and positional H1. This is a formal-word control, never
an integer H1 counterexample. A replacement needs a mixed real and
2-adic condition using the one positive integer. The
[[research/spine_potential/g1_tower_kill_l527/leads/cut_criterion_wall/_index|recorded
cut-criterion analysis]] describes a different, specifically scoped
failure of a proposed two-completion criterion; it is not a barrier
to every such condition.

## Other first tests and the exact open obligation

Present domination alone does not make odd parts distinct or monotone.
The actual orbit from 83 has globally pd anchors at times 0 and 26
with odd part 21 and depths 2 and 3. The complete terminating orbit
checks this assertion. Recurrence of a bounded odd part at unbounded
depths on one H1 orbit is a stronger, unresolved question; this finite
example neither establishes nor excludes it. L1452's fixed-count
bound retains elapsed time and does not directly exclude that recurrence.

At a ternary exit, x_e=3^d*m-1 has at least d terminal ternary twos.
An envelope in powers of two would be a different resource. Substituting
any proposed one-step reset for it into the first displayed identity
still leaves an arithmetic remainder to estimate. This algebraic first
test supplies no new signed gain; it is not a prohibition of a ternary
construction with an additional arithmetic inequality.

The complete binary-energy sketch holds its reduction, mass estimate,
finite ranked source, paid reset, and conditional closure. Its hardest
link remains a cofinal upper bound below delta on the signed remainder,
or an independent storage lower bound growing without bound at the
fixed original source. Direct canonical injection and the composed
structural reset do not provide that link. No proved distinction from
the difficulty of L527 is claimed. The exact next arithmetic object is
an assignment of sampled creation to finite original capacity that
retains modulo-two endpoint parity, full tolls, phase prices, and
global rank changes; its construction remains open.

Positive tolls, multiplier-three mass, and the fixed positive integer
remain essential. Negative tolls do not supply the one-sided estimates,
the multiplier-five closing coefficient has the wrong sign with its
state congruence retained, and the seed-seven control is unchanged.
