---
name: theory/g1_tower/L3591_diffuse_birth_capacity/_proof
desc: A fixed-rank tail estimate proves sublinear storage and an exact formal H1 ramp tests the failure at positive phase price.
tags: []
sources: []
created: 2026-10-27T03:17:04Z
updated: 2026-10-27T03:29:51Z
---

# theory/g1_tower/L3591_diffuse_birth_capacity/_proof

***

## The lossless resource


Let d_1,...,d_j>0 be birth lengths, F_j=sum d_i, and d_(r,j) their
decreasing rearrangement. For fixed nonincreasing weights w_1=1 with
w_r tending to zero, grant the ideal resource

    B_j=sum_(r<=j) w_r d_(r,j).

There is no erasure, incomplete-run loss, threshold, or overlap charge
in this resource. It is more generous than simply retaining disjoint
pieces of these births. If

    max_(i<=j) d_i / F_j -> 0,                            (diffuse)

then B_j/F_j tends to zero. Indeed, for every fixed k,

    B_j/F_j <= k*max(d_i)/F_j + w_(k+1).

First take j to infinity, then k to infinity. Also F_j tends to infinity: otherwise the fixed positive d_1 would keep max(d_i)/F_j bounded away from zero. There is no variable-term
arithmetic constant or interchange of quantifiers in this proof.
If the final phase a_j includes all those odd letters, a_j>=F_j, any
fixed positive price p therefore gives

    B_j-p a_j <= B_j-p F_j -> -infinity.

The same conclusion holds for length excesses (d_i-s)_+, since those
only decrease the reward. Thus a proof relying only on independently
ranked retained births cannot close this diffuse case, even under the
lossless concession. A positive-integer H1 orbit satisfying (diffuse)
is not constructed here. The result is conditional on that additional
shape; L1452 alone does not show that every H1 orbit has it.

## Exact positional-H1 first test

Take the infinite formal tape consisting of 1^(16+i) followed by one
zero for i=0,1,2,.... Its successive anchor scores 3d_i-2c_i decrease
by 1-2d_i. At position k in its i-th one-run, the present score is
at least all future anchor scores precisely when

    5k <= 2d_i-1.

The depth there is d_i-k>=(3d_i+1)/5 and tends to infinity. The zero
between runs is not pd. Future anchor scores tend to minus infinity,
so the discounted maximum is attained. This proves the formal tape's
positional-H1 property, not its realization by any infinite integer orbit.

For its first j complete births,

    F_j=j(j+31)/2,
    max d_i=j+15,

so the diffuse condition holds. Every fixed vanishing rank sequence
fails the lossless birth supplier on this tape. With geometric weights
w_r=2^(1-r), the reward is exactly

    B_j=2j+28-28/2^j.

At price p=1/100, the largest value of B_j-p F_j, over integer j>=0,
is

    991/5 - 7/2^183,

attained at j=185. The successive difference is
(184-j)/100+14/2^j, positive through j=184 and negative for every
j>=185. The bound 14/2^185<1/100 proves the entire negative tail.
This particular resource keeps all raw birth lengths and uses phase
F_j; constants for resources with thresholds or extra phase offsets
are not interchangeable with this one.

The exact first test evaluates geometric, harmonic and logarithmic
weights at j=4,16,64,256,1024; verifies the geometric formula and
peak; and checks all positions in the first one hundred formal runs
against the displayed pd criterion. All checks survive optimized Python. The infinite conclusions rest on
the proofs above.

## Repair comparison

Using nonsummable but vanishing weights does not repair the diffuse
failure: the proof uses only w_r tending to zero, not summability.
Assigning the same fixed decreasing weight sequence by age instead of
size cannot increase the reward, by the rearrangement inequality. This
statement does not cover a phase-dependent cutoff or a changing weight
sequence. Dropping the positive phase price would change the
finite-source resource, and its finiteness would require a new proof.

A cutoff depending on phase can retain a nonvanishing fraction of the
births, but fixed-k source estimates give no uniform control at that
growing cutoff. H1 itself does not supply that missing arithmetic
bound. The live repair therefore needs additional compatible
source capacity or signed interactions between records, with their
original-prefix cost paid. It cannot be obtained by assigning all
past birth lengths new weights without paying the resulting source
resource. This leaves the actual signed remainder upper bound open.

The complete H1-only signed supplier is target-equivalent by contradiction
and vacuity. The diffuse birth lemma is a scoped failed-construction
result; no strictness comparison or separate K claim is made for it.

## Controls and verification scope

No infinite positive integer is asserted to realize the formal tape. The diffuse lemma is map-independent and therefore cannot itself exclude the signed or multiplier-five controls. Its role is to refute the specified lossless resource as a sufficient universal supplier. The actual signed reset remainder and any resource using extra compatible-source information remain open. The proof is author-recorded; the finite checks are not an independent review.
