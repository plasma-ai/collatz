---
name: research/spine_potential/pointwise_slack/profiles
desc: |
  Separate cycle consequences of finite suppliers and the exact lower-profile replacement.
tags: []
sources: []
created: 2026-10-28T08:41:36Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/pointwise_slack/profiles

***

## Supplier scopes

Use the path, clocks and Lambda from the
[[research/spine_potential/pointwise_slack/_index|main sketch]]. Write
a=log2(3), rho=.049, delta=.01. The unprofiled sufficient statements
[[theory/g1_tower/pointwise_slack/L8833_uniform_pointwise_slack/_index|T]],
[[theory/g1_tower/pointwise_slack/L8843_source_independent_segments/_index|U]]
and [[theory/g1_tower/pointwise_slack/L8845_block_arithmetic_conversion/_index|AC]]
remain open as stated. They have distinct cycle consequences. None is
silently identified with the infinite-path exclusion G_h.

The exclusion G_h itself implies bounded minimum K for cycles through
each fixed bank, by
[[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_index|the
cycle-ladder theorem]]. Repetitions of one cycle can supply enough clock
to pay the next cycle's finite envelope excess. No single repeated cycle
tests G_h, but a sequence of cycles at the same bank with minimum K
tending to infinity does. Their minimum D need only remain at least h.

## What single-cycle repetition forces

Let a floor cycle have source b, total clock N_0, ternary clock E_0,
toll product P and t edges. Repeating it r times preserves one envelope
constant: each later period starts with more accumulated clock and the
same bank b. At its endpoint X=2^(rN_0)b.

For T, divide by r and let r tend to infinity. Its necessary consequence is

```text
.99N_0-log P <= A_h sum_cycle(1+log(K_i+1)).          (T-CY)
```

The floor gives a left side at least .039N_0. Jensen's inequality makes
the right side at most A_h*t[1+log(N_0/t+1)], so T bounds the mean K
over all such cycles at its cutoff. Replacing this entropy by
H_D=sum(1+log(D+K)) does not remove that conclusion: positivity around
the cycle gives aE_0<N_0, so
H_D<=t[1+log((1+1/a)N_0/t)].

For U the same limit gives .97N_0-log P<=0. But its floor makes the
left side at least .019N_0>0. Thus U excludes every floor cycle at its
cutoff. The exact loop b=1, D=41,K=65,C=2^65-3^41 refutes cutoffs at
most 41, and the seven-edge cycle through b=1 in
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]]
(tier 0) refutes cutoffs at most 99; neither settles the existential
higher cutoff.

For AC the carry cannot be discarded. Put R_0=N_0-aE_0>0. The
[[theory/g1_tower/pointwise_slack/L8842_complete_block_heights/_index|complete residual bound]]
at scale 60 gives on r repetitions
P_res<=arN_0/59+O_cycle(log r)+rR_0. Consequently AC forces

```text
.99N_0-log P <= aN_0/59+R_0+A_h sum_cycle(1+log(K_i+1)).
```

For h fixed, the carry bound gives R_0<=t*g_h with
g_h=-log(1-2^(-rho h)). Hence

```text
(.039-a/59)(N_0/t) <= A_h[1+log(N_0/t+1)]+g_h.
```

The coefficient is positive, so AC also bounds cycle mean clock.
For unit tolls and all D_i>=d, positivity gives N_0/t>ad and
R_0/t<=log(1+3^(-d)); thus these unprofiled suppliers impose additional
unit-toll cycle exclusions at sufficiently large d. This is not a claim
that the suppliers are false at every cutoff. For T and U,
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]]
proves the resulting incompatibility: neither can hold together with
the open
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]],
which asks for unit-toll cycles at unbounded depth.

The exact cycle
(11,10,5),(3,6,1),(8,8,23),(4,12,1),(3,10,25) through b=1 has banks
1,173,73,1871,37,1 and c=2. It requires A_T>=1.5766685845 and
A_TD>=1.4034167187 for h=2 or 3. At 1,10,100,1000 repetitions the
complete scale-60 residual is respectively 0,0,80.8696,818.4577 bits;
at 1000 repetitions its retained carry is 36.0875 bits. These are
diagnostic logs of exact checks, not fitted universal constants.

## Active profile-dependent statement

Retain K_i>=phi(i), where phi is nondecreasing and tends to infinity,
and permit B_(M,c,phi). The active candidate is

```text
Lambda <= .01log X+A_h H_D+B_(M,c,phi).             (T_D_phi)
```

[[theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_index|L8846]]
proves its consumer without extra premises and its equivalence to G_h
under the explicitly stated fixed-depth arithmetic interface. It is
not classified as a strictly weaker keystone. The profile
phi(i)=3+floor(log2(i+1)) allows only 16 edges of the displayed repeated
cycle. Its constant cannot be divided out along an infinite repetition
outside its hypotheses. The fixed-bank ladder obligation remains.

An analogous AC_phi retains the full P_res and the same profile dependence.
Its consumer uses P_res<=aN/59+o(N). Another alternative is the one-source
statement U_phi: Lambda<=.01log X+.02N+B_(M,c,phi) under the original
envelope. Its direct consumer has positive margin rho-.01a-.02.
It is not source-independent U, and its constant cannot be transferred
to changing block sources. With fixed-depth finiteness, these alternatives
are also consequences of G_h by taking a maximum on each finite tree.

## Open link

No compactness equivalence constructs any of these arithmetic bounds.
The remaining task is a source-sensitive, length-independent inequality
retaining all floors and joins. No cycle theorem is silently substituted
for that target, and the old cards retain their exact open statements.
