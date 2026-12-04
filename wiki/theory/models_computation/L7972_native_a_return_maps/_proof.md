---
name: theory/models_computation/L7972_native_a_return_maps/_proof
desc: |
  Derive the A-return maps, certify their complete masks, and reduce confined triple lifetime to off-core pair survival.
tags: []
sources: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:10:00Z
---

# theory/models_computation/L7972_native_a_return_maps/_proof

***

## Pair endpoints and finite lifts

A common lower residue r at B sends a pair gap d to
B(r+d)-B(r), for r=0,1,2. Thus 3d'=4d+eta, with
eta in {-2,-1,0,1,2}; each allowed integral choice occurs with
multiplicity 3-|eta|. At A the gap is divisible by three and becomes
2d/3. Immediately after A every absolute integer value is even.

For BA substitute d=2z, d'=2z' after the final A. This gives
9z'=8z+eta. For BBA, two successive B corrections a,b give
27z'=32z+4a+3b. The digit set for this second formula is

    {-14,-11,-10,-8,-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,7,8,10,11,14}.

Its 23 digits are distinct modulo27, and the five U digits are
distinct modulo9. This proves uniqueness and the stated domains.
Conversely integrality of the final formula forces each intermediate
gap divisibility: for V first reduce modulo3, divide by3, and use the
second B congruence and final A congruence. Every such B correction
has a lower residue realizing it.

These finite lower choices lift coherently. For even original lower
base x=2(r+3^j h), the image after j letters has a coefficient of h
which is a power of two. This is a unit modulo3, so the next digit of
h selects exactly the required lower residue. Induction gives the
whole finite lift; adding a sufficiently large positive multiple of
the original modulus makes every value positive. This proves finite
existence only. It chooses neither an infinite integer nor one
prescribed small endpoint.

The translation laws are U(z+9)=U(z)+8 and V(z+27)=V(z)+32.
For increasing input difference h>=1, the output numerator differences
are at least 8h-4 and 32h-28, both positive. The maps are strictly
increasing on their integer domains. A U fixed point has eta=z, so
it lies in {-2,-1,0,1,2}; direct substitution makes all five V fixed
as well. No state z>=3 can enter this core under either increasing map.

## Complete shared-base masks

For k=1,2 and Q=3^(k+1), enumerate u,v,r from 0 through Q-1.
Start the literal triple at 2r,2(r+u),2(r+v), apply B^k A with all
A guards, and record its terminal half-offsets. This is a complete
mask test: adding Q to either initial half-offset changes its final
half-offset by 8 for k=1 or32 for k=2, and the lower residue r covers
all even original bases modulo2Q. It also retains multiplicities.

An independent description successively applies the three common B
residues to all offsets, then enforces their A divisibility. The
[[research/record_depth_duality/evidence/_index|evidence entry point]], via
`util/induced_returns.py`, compares these two constructions for every
pair and triple residue. It obtains 19/81 U classes and 349/729 V classes.
The additive condition that H(u),H(v),H(v-u) exist and
H(v)-H(u)=H(v-u) gives 19/81 and367/729 respectively.

The V false admissions are exactly

    (1,2),(1,12),(1,16),(1,26),(2,1),(11,12),(11,26),(12,1),(12,11),
    (15,16),(15,26),(16,1),(16,15),(25,26),(26,1),(26,11),(26,15),(26,25).

In particular the pairwise fixed core does not support a triple:
(0,2,4) survives BA but never BBA. After its first B its offsets are
(3,5),(3,6) or(2,5). The first two lead to an inner offset4 at the
next B and fail A; the last leads to (3,7) or(2,6), also failing A.
This is a direct native-guard check of the crucial core exception.

## Phase and the consumer

The full critical pure phase lies in [1,2), taking B below3/2 and A
otherwise, with multipliers4/3 and2/3. Equivalently its exponent word
is an irrational mechanical word of slope log2(3)-1. It has neither
AA nor BBB. After A the phase belongs to [1,4/3). Its next A return
is BBA when t<9/8 and BA otherwise, yielding the two displayed return
multipliers. The anchored full word starts BBA and reaches t=32/27.
Boundary-limit codings have the same finite language.

There cannot be three consecutive U returns: their preceding A would
give ABABABA with only three B's in length7, whereas every critical
length-7 factor has at least floor(7(log2(3)-1))=4 B's. Here
3^7>2^11 and3^7<2^12 certify the floor. Thus V occurs within every
three complete returns.

A confined triple reaches A within three letters. Its half-offsets
then satisfy 0<u<v<=floor(M/2). If v>=3, the outer pair must follow
the unique off-core U/V trajectory, so its number of successful
complete returns is at most H(floor(M/2)). If v=2 then u=1, and
the next V kills the triple within three returns. The case v=1 is
impossible. Each complete return has at most three letters; allowing
also the initial segment and an incomplete terminal segment gives

    T3(M)<=3 H(floor(M/2))+12.

The same proof uses H_c for the anchored word, with its actual initial
A and t=32/27. No rate or finiteness for unrestricted H is asserted.
