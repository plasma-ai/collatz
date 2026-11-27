---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/phases
title: Signed phases retain the original source at their boundary
desc: Exact phase precision and source-dependent exit valuations yield a negative-phase forcing budget, while inter-phase H2 transport remains open.
tags: []
sources: []
created: 2026-10-28T11:09:00Z
updated: 2026-10-28T11:09:00Z
---

# Signed phases retain the original source at their boundary

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/_index|ordinary-source companion sketch]]
needs H2 transfer when a persistent bounded signed carry has unbounded
positive scale. The phase identities below are author-recorded. Their
source-dependent forcing consequence is
[[theory/g2_divergence/L4729_negative_phase_forcing/_index|L4729's negative-phase length bound]].
The bound leaves an inter-phase estimate open and supplies no companion.

## Entry after a large original exponent

For odd multiplier A>=3, offset b=+1 or -1, and two actual odd histories,
write y=2^s(x+q), a=v2(Ax+b), e=v2(Ay+b). Direct substitution gives

    s'=s+a-e,       q'=(Aq-b+b2^-s)/2^a.

Suppose |q|<=C, |s|<=S and N=Aq-b+b2^-s is nonzero. Put
M=AC+1+2^S. Then |N|<=M and v2(N)<=floor(log2 M). If
a>S+floor(log2 M), the negative valuation of q' cannot cancel
the odd next original state. Thus h=s'=a-v2(N)>S and

    y'=2^h*x'+K,       K=N/2^v2(N).

Here K is an odd integer with |K|<=M2^S. When N=0, the successors
merge and have s'=0. Labels at negative s must satisfy ordinary
integrality before this rule is used; they are not freely chosen.

The same estimate shows that a nonmerging pair with |q|<=C and |s|<=S
has a<=S+floor(log2 M). In the ternary positive-offset case,
[[theory/g2_divergence/L4727_signed_carry_transport/_index|L4727 bounds negative scale and gives eventual nonnegative carry at nonnegative scale]],
and [[theory/g2_divergence/L4726_actual_carry_h2/_index|L4726 then bounds original exponents unless the pair merges]].
Therefore unbounded original exponents in a persistent nonmerging pair
force unbounded positive scale and infinitely many negative-scale visits.
No unbounded-exponent assertion about divergent sources is assumed.

For each fixed exponent cap, the corresponding tape set is closed and
null for geometric exponent measure. The union over all caps is null
but dense, hence not closed. These measure statements neither produce
an ordinary companion nor cover the unbounded-scale branch.

## Precision through a signed reference history

Restart at an entry y_0=2^h X+K, and define the signed reference
z_r=U_(A,b)^r(K), where U_(A,b) is the accelerated odd map. Let E_r
be its exponent sum and L_r the actual original exponent sum. Whenever
the next reference exponent is strictly less than h-E_r, the actual
companion shares that exponent and

    y_r=z_r+A^r*2^(h-E_r)*X,
    s_r=h+L_r-E_r.

Subtracting the two identical affine branches proves these formulas
inductively. Remaining reference precision is h-E_r; current scale
also includes L_r. The reference z_r is not the actual evolving carry
y_r-2^s_r*x_r.

For X=1, K=-1 and 3x+1, the copied portion has

    y_r=3^r*2^(h-r)-1,       d_y(E_r)=h-r,       s_r=h+r.

Thus the pair (1,7,3) becomes (1,11,4), with depth decreasing from
three to two. Arbitrarily large versions occur at one fixed positive
pair for each h. They refute identifying current scale with copied
depth, not an infinite divergent-source statement.

## The boundary reads the same original source

At a boundary put p=h-E_r and f=v2(Az_r+b). The next actual
companion exponent is

    e_y=v2(Az_r+b+A^(r+1)*2^p*X).

The valuations of the summands give the exact alternatives

    f<p: e_y=f;
    f>p: e_y=p;
    f=p: e_y=p+v2((Az_r+b)/2^p+A^(r+1)*X).

The last case retains higher bits of the same integer X. At the end
of a -1 phase it becomes e_y=1+v2(3^h*X-1). With K=-1,h=3,
X=1 and X=3 give exponents two and five. Phase entry data (K,h)
alone therefore do not determine an exit. Replacing the high quotient
by a fresh independent lift discards the required ordinary source.

## Depth and exponent spacing

H2 bounds future odd-run depths, not halving exponents. For even a,
X=(2^a-1)/3 reaches one in a single accelerated step and its entire
shortcut history has depths at most one. Arbitrarily many consecutive
large accelerated exponents also occur on such complete histories:
starting at m=1, choose a large a with 2^a*m=4 modulo 9 and replace
m by (2^a*m-1)/3. The new m is positive odd and 1 modulo 3, so
the construction repeats. Reversing the list gives its actual forward
history to one. This refutes exponent-spacing estimates from H2 alone;
a divergence-specific estimate remains possible.

The known -5,-7 and -17 reference cycles have bounded odd runs.
Copying them for a long time does not itself create a large W_y.
The -1 cycle produces long runs, and uncontrolled boundaries can also
create large depths. A classification of reference cycles does not
control those boundaries.

## Original forcing and the remaining inter-phase estimate

For a negative reference K under 3x+1, put
P_r=3^r/2^L_r and S_r=sum_(i<r)1/(3P_i). L4729 proves

    q_r=z_r*2^-s_r-P_r*S_r,
    |q_r|<=C implies P_r<=3C for r>=1,
    R<=1+9C^2/delta_R,

where delta_R=min_(0<=r<=R)P_r and R is within the copied phase.
Both terms in q are negative, so the positive original forcing cannot
cancel the reference contribution. On a divergent original,
delta(X)=inf_r P_r>0 by L4706. Long negative phases at one such
anchor are therefore excluded under a fixed carry cap.

At different entries, however, the bound involves
delta_t=inf_(r>=0)P_(t+r)/P_t. No uniform bound on delta_t at phase
entries or alignment with H2 times is held. Future multiplier minima
are cofinal and have relative delta one, but a useful companion need
not enter a phase at those times. The open estimate must combine the
same-source boundary valuation with these price drops to give cofinal
u for which

    W_y(u)=sup_(v>=u)(3d_y(v)-2(v-u))<=B

for one B, or exclude the persistent pair. A separate bound for each
phase is insufficient. A possible next construction retains the full
original high quotient through each return to bounded scale and tracks
its multiplier minimum, instead of assigning independent phase exits.
This does not discharge ordinary-source occurrence or its full price.

## Exact first tests and controls

The [[theory/g2_divergence/L4729_negative_phase_forcing/evidence/_index|portable phase evidence]]
checks C=64,S=6 and forty large exponents per admissible carry state:
327400 actual spike transitions for each ternary sign and 327560 for
5x+1. For the 3584 ternary reference entries, the finite cycle counts
are 1783 reaching one, 593 reaching -1, 577 reaching -5,-7 and 631
reaching the seven-state -17 cycle. This is a finite entry-set result,
not a universal signed-orbit premise. The sign reversal preserves the
positive cycles of 3x-1. For 5x+1, 4700 of 5120 entries remain
unclassified at 2000 steps; no finite cutoff is called divergence.

The forcing tests use X=1,3,27,7291, h=8,32,128 and carry cap 64.
For X=27 at h=32 and 128, the carry leaves the cap at clock 26 while
the finite multiplier minimum is one. Long convergent examples have
decreasing finite minima and remain compatible with the bound. These
finite minima are not the infinite infimum on a divergent source.

All three controls share the phase algebra. The forcing sign changes
for 3x-1, so its positive cycles are not excluded. The corresponding
quinary finite-phase bound gives neither ternary occupancy nor an
ordinary-source supplier. Every test retains actual fixed integer
sources for its whole declared history.
