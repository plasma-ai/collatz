---
name: research/spine_potential/g1_tower_kill_l527/gap_energy
desc: Whole-H1 proof sketch using binary run envelopes, with finite rank-weighted resources and open accumulation of reset losses.
tags: []
sources: []
created: 2026-10-26T19:37:28Z
updated: 2026-10-27T15:36:57Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/gap_energy/completion_and_depth|completion_and_depth]]: Exact reset boundaries, saturated suffix transport, finite fragment repairs, and scoped depth-collapse controls for the open whole-H1 packing supplier.

[[research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/_index|evidence/]]: Exact canonical-offset, cumulative-price, and original-bank record-transport controls on a finite globally present-dominated integer chain.

[[research/spine_potential/g1_tower_kill_l527/gap_energy/packing_capacity|packing_capacity]]: A common-cut reset permits nonsummable ranks, while ideal birth storage separates transport from the missing growing-capacity estimate.

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_packing|phase_packing]]: Sampled-layer overcounting, primitive-head tests, and a finite spatial packing that retains the whole-L527 paid reset while leaving its cofinal loss open.

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/_index|phase_reassignment/]]: A complete fixed-bank route to L527 with paid normalization, coupled signed transport, intrinsic phase prices, and the open support-dependent preservation estimate.

[[research/spine_potential/g1_tower_kill_l527/gap_energy/record_transport|record_transport]]: Canonical record transport, the unavoidable repeated-prefix price, and a common phase clock for births not visible in the original bank.

[[research/spine_potential/g1_tower_kill_l527/gap_energy/reset_storage|reset_storage]]: What the second reset actually implies, the exact original-bank storage dictionary, and the remaining coincidence or paid-creation input.

[[research/spine_potential/g1_tower_kill_l527/gap_energy/terminal_inventory|terminal_inventory]]: Exact terminal optimizer transport, direct source recovery, finite all-rank bounds, and the remaining whole-H1 arithmetic gap.

***

The target is
[[theory/spine_potential/L527_g1_tower_kill/_index|L527: excluding a positive
shortcut-T orbit whose depths tend to infinity along present-dominated times]].
The complete argument below is conditional. Its remaining arithmetic input
concerns one fixed positive integer orbit, not an ensemble of finite realizers.

## The complete conditional argument

At a maximal odd-run anchor c write x_c+1=2^d m with m odd and positive,
and let e=c+d be its exit. Its exit bank is B=x_e+1=3^d m. Between
consecutive late present-dominated anchors write G for the full stretch
from the earlier exit to the next anchor and o for all its odd letters.
With d' and m' belonging to the next anchor, put k=G+d'. Then

```text
2^k m'=3^o B+A,   A>0 odd,
log2 A <= G+(alpha-1)o,   alpha=log2 3.
```

[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies
this complete-stretch identity and the toll estimate]], including every
intervening shallow run. On an H1 tail,
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies
G<(3/2)d' and F>(2/5)N]], where N=e_j-e_0 and
F=sum_(i=1..j)d_i. Since d_i tends to infinity and F<=N, also j=o(N).

Choose once and for all s>=0, kappa=1/100, and decreasing weights
1=w_1>=w_2>=...>=0 tending to zero. Let Psi and W be the envelopes and
shifted-rank loss of
[[theory/g1_tower/L3600_vanishing_rank_energy/_index|L3600, which proves
their finiteness at every fixed integer bank]]. Its interval inequality,
using (k-s)_+>=k-s and the toll estimate, gives

```text
Psi(B_(i+1))-Psi(B_i)
 <= -(1-kappa)d_(i+1)+(alpha-1+kappa)o_i+s+2+W(m_(i+1)).
```

All constants and the original bank B_0 stay fixed. Summing and using
sum o_i<=N-F yields

```text
0 <= Psi(B_j)
  <= Psi(B_0)-delta*N+(s+2)j+sum_(i<j)W(m_(i+1)),
delta=1-3alpha/5-kappa>3/100.
```

**A stronger sufficient open input.** Find such fixed s and weights, and an eta>0, for which
every actual positive-integer H1 orbit satisfies

```text
sum_(i<j)W(m_(i+1)) <= (delta-eta)N+o(N).
```

This would make the displayed nonnegative resource negative for large j,
proving L527. Finiteness of Psi is proved; the open accumulation estimate
is not. The complete H1-restricted supplier is sufficient for L527 and
holds vacuously if L527 holds. No strict weakening of the target is claimed.
The signed cofinal formulation below retains more information and is the
preferred remaining input.

## The all-run endpoint and the reason for rank decay

Constant weights w_r=1 give E_s(z)=sum_r(ell_r(z)-s)_+, the number of
all-one windows of width s+1. Rank insertion then has no loss, and the
same formal calculation uses Phi_kappa-Phi_(kappa+2). But low-price
Phi need not be finite by any argument supplied here.

For N=3^a M and z=N-1>0, let Z(z) count zero digits in the finite binary
expansion. Since z is even, its number of one-runs is at most Z(z), and

```text
E_s(z) >= bit_length(z)-(s+1)Z(z).
```

If Phi_(s,kappa)(M) is finite with kappa<alpha, this forces a positive
linear lower bound on Z(3^a M) as a tends to infinity. No such estimate is
proved here. Fixed-rank bounds cannot be substituted for it when the number
of runs grows. L3600 avoids that digit-density premise by making the weight
of the tail ranks tend to zero, while paying the resulting rank shift
explicitly. This repairs finiteness, not the open H1 loss estimate.

## The next high-price term gives a necessary lower bound

Put H_i=Psi_(w^+,s,kappa+2)(m_(i+1)) and
u_i=(k_i-s)_+-log2 A_i-kappa*o_i-2. The reset gives
Psi(B_i)>=u_i+H_i. Retaining the next high-price supremum, instead
of replacing it by its phase-zero energy, gives

```text
W(m_(i+1))>=u_(i+1)-kappa*d_(i+1)+H_(i+1)-H_i,
sum_(i<j)(W(m_(i+1))-u_i+kappa*d_(i+1))
 >=u_j-u_0+H_j-H_0.
```

The [[theory/g1_tower/L3607_reset_remainder_lower_bound/_index|exact reset
identity and shifted pd-window calculation]] consequently force a lower
asymptotic coefficient at least delta for the spread sum on any
hypothetical H1 orbit. The initial H_0 is a finite fixed charge.
This stronger necessary bound needs no estimate on accumulated
phase-zero high-price gains.

The implication is correctly one-sided: the reset alone does not
supply the required upper bound. An independent arithmetic upper
bound below delta would contradict the necessary lower bound and
prove L527. The identity is not a theorem prohibiting such a proof,
and no finite control falsifies the H1-only supplier.

For geometric weights q^(r-1), the exact high-price term is
q*Psi_(w,s,(kappa+2)/q), so its exponent tail has an elementary
bit-length cutoff. The low-price supremum is finite by L3600 but
has no supplied effective cutoff. Even without a global all-run
low-price theorem, a subcritical bound on its nonnegative price
spread would force the included low values to be finite and would
contradict L3607 directly.

A high-price gain can still come from many short runs. At s=8,
M_r=1+341*sum_(j=1..r)2^(16j) has E_8(M_r-1)=0 and
E_8(3M_r-1)=2r, since 3*341=1023. This exact family, checked by
L3600's evidence, prevents interpreting general high-price gain as
proximity to one power of two. It supplies no H1 gain estimate.

## Controls and the remaining attack

The positive toll is used by the one-sided subtraction estimate. Negative
tolls for 3x-1 do not satisfy that hypothesis. For multiplier 5 the analogous
mass coefficient 1-(3/5)log2 5-kappa is negative, and actual banks retain
their congruence 2^d m=1 modulo 3. No cyclic orbit has tending pd depths;
the argument imposes no new exclusion of a finite cyclic root.

The remaining task is to control the maximizing exponent ranges and the
rank shift on one H1 tail. Geometric weights make the latter explicit,
and finite low-price maxima permit an actual maximizing-exponent selection.
The price-area counterfamily below shows that even complete profiles and
large clearances at both ends do not supply the proposed local descent.
An estimate on the total cost of their renewals must retain the same
starting bank throughout the orbit.

## Paying only the actual insertion loss

There is a sharper finite resource for the same reset. Set

```text
f_k(M)=E_(w,s)(2^k M-1)-(k-s)_+,
H_k(M)=sup_(a>=0)(f_k(3^a M)-(kappa+2)a),
W_k(M)=Psi_(w,s,kappa)(M)-H_k(M).
```

For every positive odd M, insertion of the new run increases weighted energy
by an amount between zero and (k-s)_+. Assigning the new run weight one
also gives the stronger lower comparison

```text
0 <= E_(w^+,s)(M-1) <= f_k(M) <= E_(w,s)(M-1).
```

Consequently H_k is finite, attained, and bounded between the shifted and
unshifted high-price envelopes. In particular 0<=W_k(M)<=W(M). Applying
the subtraction lemma directly before the rank-insertion estimate gives

```text
Psi_(w,s,kappa)(B)
 >= (k-s)_++H_k(m')-log2 A-kappa*o-2.
```

Thus W_(k_i)(m_(i+1)) can replace W(m_(i+1)) in every displayed interval
and total bound. This retains the entire paid reset and is at least as
strong as the fixed rank shift. It still has no proved H1 amortization.

For geometric weights and N_t(z) the number of runs of z longer than t,
the exact insertion deficit is

```text
E_(w,s)(M-1)-f_k(M)
 = integral_(s<=t<=max(s,k)) (1-q^N_t(M-1)) dt.
```

The integrand is a step function, so this is a finite sum. In contrast,
the coarser rank shift pays the same integral up to infinity. The sharper
formula stops charging levels above the length of the new run.

The next-reset lower bound also applies to this repair: use
H_i=H_(k_i)(m_(i+1)) in the abstract identity of L3607. The next
interval uses H_(i+1) with its own k_(i+1), and those terms telescope
without requiring the two thresholds to agree. Keeping phase-zero
values would give only a weaker necessary condition. The arithmetic
upper estimate remains open.

## The signed cofinal formulation

The price increase can be beta=8/5 rather than 2. Set lambda=kappa+beta,
and now use

```text
H_(k,lambda)(M)=sup_(a>=0)(f_k(3^a M)-lambda*a),
R_i=Psi_kappa(B_(i+1))-kappa*d_(i+1)
       -H_(k_i,lambda)(m_(i+1)).
```

The low expression before subtracting H is exactly the supremum over
a>=d_(i+1) of E_w(3^a m_(i+1)-1)-kappa*a. Thus R_i may be negative.
Every term is finite by L3600. The same subtraction proof, with
alpha*a<=beta*a, gives

```text
0<=Psi_kappa(B_j)
 <=Psi_kappa(B_0)-delta*N+(s+2)j+sum_(i<j)R_i.
```

It therefore suffices to prove, on each actual positive-integer H1 orbit
with this fixed original bank,

```text
liminf_(j->infinity) sum_(i<j)R_i/N < delta.
```

This is open. Neither a pointwise bound on R_i nor a nonnegative spread
bound is required by this formulation. No strict weakening of L527 is
claimed for the complete H1-restricted supplier.

## Full price area does not give the proposed local descent

The finite, nonnegative price area and its associated resource are

```text
P(B)=Psi_kappa(B)-Psi_lambda(B),
V(B)=Psi_kappa(B)+P(B)=2*Psi_kappa(B)-Psi_lambda(B).
```

They retain more information than one high-price maximizing exponent.
Nevertheless, at s=12 and w_r=2^(1-r),
[[theory/g1_tower/L3601_price_area_pd_counterfamily/_index|L3601 constructs
actual pd intervals with V(B1)-V(B0)=3687/25]]. Their consecutive depths
are 128,128,128, both intervening stretches are one even step, and both
exit clearances are 382. The full low-price envelopes are determined by
an analytic pole-profile formula; there is no unverified exponent cutoff.

Thus V(B1)-V(B0)<=-eta*(e1-e0)+(s+2) is false even for eta=0. Requiring
one more deep pd anchor does not fix this example. It also lies in the
discounted pd_(1/10) class, so the larger mass coefficient on that face
does not repair the local law. This does not refute a larger unspecified
constant, a payment from the original bank, or the H1 cofinal inequality.

The decisive arithmetic addition is a fixed-dimensional source estimate
showing D3(u*3^j+1)=o(j) for u=1,2. It certifies that the constructed
positive integers' distant tails do not overtake the designated pd
anchors. The rational shadow and the varying seeds only construct finite
controls; they are never substituted for the fixed orbit in the target.

The same family tests whether ordinary multiplicative carry pays this
local energy increase. Let Q_t be the product of shortcut linear factors
through time t, and normalize Omega_t=(x_t+1)/((x_0+1)*Q_t).
Over the first exit interval, the exact bank identity gives

```text
B1=(3^128/2^129)*(B0+1),
Omega_(e1)/Omega_(e0)=1+1/B0.
```

This ratio tends to one along the integer family, while the complete
price-area increase remains 3687/25 and the area already decreases by
P(B0)-P(B1)=(8/5)*128. For any fixed finite K, adding
K*log(Omega_(e1)/Omega_(e0)) to the toll s+2 therefore still fails to
give the proposed local descent. More generally a correction tending
to zero with this logarithmic carry increment cannot repair it uniformly
in the initial bank. No ordinary-carry bound is needed for this test.
It does not refute an H1-only block estimate, an initial payment depending
on the fixed original bank, or a different arithmetic gain comparison.

## Matched finite profiles and a separate exact control

For a selected chain ending at exit j, put

```text
A_i=sum_(i<=t<j)(o_t+d_(t+1)),
Psi_p^A(B)=max_(0<=a<=A)(E_w(3^a B-1)-p*a),
P_i=Psi_kappa^(A_i)(B_i)-Psi_lambda^(A_i)(B_i),
V_i=2*Psi_kappa^(A_i)(B_i)-Psi_lambda^(A_i)(B_i).
```

All caps are actual remaining odd counts, so A_i=o_i+d_(i+1)+A_(i+1).
The subtraction bridge holds on these matched finite domains, using
H_i maximized over 0<=a<=A_i-o_i. Define R_i with that H_i and the
target cap A_(i+1). Then

```text
V_(i+1)-V_i <= -g_i+R_i+P_(i+1)-P_i,
g_i=(k_i-s)_+-log2 A_i^toll-kappa*(o_i+d_(i+1))-2.
```

Here A_i^toll denotes the stretch toll, distinct from the exponent cap.
The initial resource is at most 2*Psi_kappa(B_0), independent of j, and
V_j=E_w(B_j-1)>=0. This is a legitimate finite-domain route to a
contradiction if a paid H1 drift estimate can be supplied.

The uniform finite-chain law with drift -3N/100 and toll (s+2)j is
already false. Take the least positive realizer of the finite word
whose first twenty odd-run depths are 512+floor(i/6), each followed by
one even step, followed by a run of depth 518 and one even step.
The [[theory/g1_tower/L3601_price_area_pd_counterfamily/evidence/_index|retained
finite check certifies its actual pd anchors and matched profiles]].
At s=12, w_r=2^(1-r), the first twenty exits give

```text
j=19, N=9771, A_0=9752, V_0=500, V_j=506,
-3N/100+14j=-2713/100 < V_j-V_0=6.
```

The same source upper bound is verified even for the all-run energy on
this finite exponent interval. It is not a certificate for its infinite
low-price envelope. Allowing an additional original-bank charge or an
eventual H1 condition remains outside this finite refutation.

Finally, lowering the subtraction price while retaining the same insertion
reward fails a direct integer test. In the first interval of this control,
take a=512, k=513, A=1, s=12, and geometric ratio 9/10. The weighted
energy lost by subtracting 3^a A from 2^k*3^a*m'-1 is 74873/100,
which exceeds (3/5)a+2=1546/5. Dividing the formal multiplication by
2^a reduces the toll's bit length but also removes the bottom-run reward;
the lost reward cannot be omitted from the accounting.

## A different finite resource: price each run separately

The failure of price area leaves a different construction to test. If a
one-run of 3^a M-1 has length ell and lower bit position l, set

```text
rho_(a,ell)=(ell-s-kappa*a)_+,
M_(s,kappa)(M)=sum_(a,runs)rho_(a,ell),
C_(s,kappa)(M)=sum_(a,runs)(l+1)*rho_(a,ell).
```

Both resources count every profitable run and every profitable exponent.
They charge the exponent separately to each run, so they are different
from the supremum of all-run energy minus one exponent price. They also
retain runs that never maximize any price envelope.

Both sums are finite at every fixed positive odd M. Indeed L3580 bounds
every individual run by Pi_(kappa/2)(M)+(kappa/2)*a. A positive rho
therefore forces

```text
a < 2*(Pi_(kappa/2)(M)-s)/kappa.
```

Only finitely many exponents and finitely many runs remain; their bit
positions are finite as well. This argument supplies no effective cutoff.
It needs neither rank decay nor a zero-digit density theorem.

There is an exact arithmetic transport of each labeled run. Represent a
target-bank run by its positive odd offset c, where
v2(3^a B_(i+1)+c)=K and bit_length(c)=l. The complete interval identity
then gives the source candidate

```text
a_old=a+d_(i+1)+o_i,
K_old=K+k_i,
c_old=3^(a+d_(i+1))*A_i^toll+2^k_i*c,
v2(3^a_old*B_i+c_old)=K_old.
```

The valuation identity is exact. It is not yet a paid reset law for M
or C: c_old can be too large to give a profitable source run, and
successive transports can reuse the same available capacity. The
position charge records a loss of offset size that a scalar price area
omits, but no bound paying all such losses is proved.

The arithmetic question is whether these explicitly labeled records
admit a capacity accounting over many pd intervals, with one fixed source
bank and only sublinear unpaid cost on H1. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/record_transport|exact
record-transport analysis]] shows that direct injection into profitable
original-bank records fails on a finite actual pd chain. It also identifies
the repeated original-prefix price: L3603 proves its total divided by N
must diverge on any hypothetical H1 integer orbit. Collecting every epoch
but charging only the final exponent instead gives an infinite resource,
by L3602. Neither repair supplies a paid block law.

A negative drift estimate for either nonnegative finite resource, with an
O_s(j) interval toll, would still close the same whole-target argument.
The record analysis supplies a different exact representation of births:
all exponent and bit-position phases move under one increasing normalized
carry clock. Its sampled-creation estimate remains open. The signed
cofinal formulation above is still the complete sufficient input; none
of these finite controls refutes it on an H1 orbit.

In the preceding finite pd control, the matched cap gives
M_source=4561791/50 and C_source=628457043/25, whereas the cap-zero
terminal values are 506 and 1012. The retained evidence recomputes these
finite sums. This first test preserves substantial capacity that the
maximizing price profile discards; it supplies no uniform drift estimate
and does not certify either infinite sum by numerical truncation.

Local monotonicity is false even for these matched finite masses. In the
same block, the fifth and sixth selected exits have remaining-odd caps
7704 and 7192. The retained check gives increases 6841/20 for M and
10833939/10 for C. The live question is consequently a paid estimate
over blocks; a decrease observed between the first and last exit does
not establish a per-interval reset law.

## A finite packing with independently chosen phases

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_packing|phase-packing
argument]] retains a broader source and its complete reset. L3604 shows
why pooling every sampled phase overcounts one ternary head. L3605 rules
out unit-weight endpoint pricing even with ordered phases and disjoint
primitive runs at threshold eight. These are scoped failures, not a
barrier for all phase transport.

L3606 instead ranks all selected intervals together, makes their spatial
support disjoint, and charges their largest phase once. The resulting P
is finite for vanishing global rank weights. Its bottom inserted run and
upper intervals may use different phases, and trimming gives a proved
paid reset. With geometric weights its signed cofinal supplier has the
same positive mass margin as the original sketch. That accumulated-loss
input remains open. Exact finite tests show that the broader resource
still supplies neither local monotonicity nor automatic zero-remainder
drift over a complete matched pd block.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/reset_storage|reset
and storage analysis]] gives the exact necessary lower bound, distinguishes
structural records from residues modulo twice their endpoint scale, and
tests direct block composition and real continuation. These refinements
identify what the missing arithmetic must control; they neither refute
nor establish the complete H1 supplier.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/packing_capacity|common-cut
capacity analysis]] separates transport from the final reward obligation.
L3609 pays one spatial cut and at most one borrow per phase, allowing a
paid reset for nonsummable vanishing rank weights. L3610 shows that even
lossless separate birth storage on a diffuse positional H1 word has
finite priced value for every such rank sequence. The actual-integer
supplier remains open: it needs additional source capacity or an
arithmetic reason why that diffuse storage regime cannot occur.


The [[research/spine_potential/g1_tower_kill_l527/gap_energy/completion_and_depth|completion
and depth analysis]] keeps the exact reset endpoints and proves that
phase-specific guaranteed suffixes are already maximal. Retaining
terminal inventory recovers additional source capacity on the CRT
control, while no cofinal signed upper bound is established. Formal and
finite actual depth collapses test the proposed persistence repair; a
source-height upper bound cannot be treated as a compulsory lower cost.


The [[research/spine_potential/g1_tower_kill_l527/gap_energy/terminal_inventory|terminal
inventory analysis]] reconstructs finite optimizing witnesses, tests
direct original-bit recovery and source-aware selection, and proves
finite upper bounds for every number of terminal intervals. L3613
shows that sufficiently late terminal pieces are excluded from every
nonnegative packing at a fixed source. Neither this phase horizon nor
the tested transports supplies the open cofinal signed upper bound.
