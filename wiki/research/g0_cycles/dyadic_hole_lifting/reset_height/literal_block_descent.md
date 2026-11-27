---
name: research/g0_cycles/dyadic_hole_lifting/reset_height/literal_block_descent
desc: "Literal block descent handles arbitrary isolated-one binary switching; mixed returns admit a conditional seven-normalizer repair, with its exact residual."
tags: []
sources: []
created: 2026-10-27T07:12:28Z
updated: 2026-10-27T09:11:36Z
---

# research/g0_cycles/dyadic_hole_lifting/reset_height/literal_block_descent

The target is L526. Assume a nontrivial positive ordinary cycle and choose
one of least primitive block count m, where m counts exponents above one.
A literal nontrivial positive ordinary target with smaller m contradicts
that choice. The unrestricted supplier is target-equivalent by this
well-founded argument and vacuity; no strictly weaker keystone is claimed.
The acting construction here is affine conjugacy of an actual return-word
dictionary, followed by the intersection of its coefficient denominator
with the full cycle conductor.

The [[theory/g0_cycles/L2926_isolated_one_block_descent/_index|isolated-one substitution]]
provides that supplier for every word on {1,2} without consecutive ones.
It permits arbitrary ordering and unbounded runs of P=(1,2), E=(2).
This replaces a height estimate by a literal rank decrease on that class.
The full [[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|descent-state graph]]
and its context/height gap remain available for the omitted words.
Neither construction currently covers all primitive sources.

## Arbitrary switching of the bounded runs

Write W_r=P^r E and cut the actual source after each E. For h=0,

    H_0(x)=(7x+2)/9,
    W_0 -> (2),
    W_r -> (1,1,(2,1)^(r-1),3), r>=1.

Each positive r loses one exponent above one. The full target closes
with the same presented K,A, and H_0 belongs to Z[1/6]. Thus an
ordinary source makes the full target ordinary; a rational source only
gives target-denominator divisibility. Positivity and nontriviality are
proved in L2926, including the primitive-period issue.

When every r>=2, the stronger map

    H_2(x)=(1753x+4313)/2916

sends W_2 to (1^4,4) and W_r for r>=3 to
(1^6,(2,1)^(r-3),5). In particular every W_2/W_3 source, with
arbitrary switching, has a literal smaller-block target if ordinary.
The guarded primitive K=800,A=1268 rational source that defeats
the [[theory/g0_cycles/L2925_grouped_block_cycle_exclusion/_index|grouped-core extension]]
has 468 blocks. The H_0 and H_2 targets have respectively 332 and
136 presented blocks; their minima have floors 7183 and 5553, against
the source's 9235. Their reduced denominators divide the source's.
These are rational diagnostics, not ordinary countercycles.

This is not an exclusion of every W_2/W_3 cycle: a hypothetical
source may descend to a cycle outside that return class. It excludes
that source class from a globally least-block countercycle. The
maximum need not decrease, so this result is not inserted into a
least-maximum argument.

## The mixed-return obstruction to one common affine map

Set B=(1,2,2), C=(1,1,2,2), E=(2). Their (rho,Delta) pairs are
(23,5), (73,-17), (1,1). A common affine map H(x)=lambda*x+mu
preserving each block's length and exponent total must satisfy

    rho_target=lambda*rho_source+mu*Delta_source.       (5)

If E remains literal, its only target is E, so mu=1-lambda.
The one-block targets for B have numerators 19,31,49. The only
choice with 0<lambda<1 is rho_target=19 and lambda=7/9.
For C this would require numerator 53, below its one-block minimum
65. Thus no such common contraction reduces both B and C to one
block while leaving E literal.

The explicit rational cycle (1,1,2,2,2) begins at 283/13. Applying
H_0 gives 223/13, whose next five exact exponents are
(1,2,1,1,1), ending at 905/13 rather than closing. A large-minimum
guard for the same dictionary is B^4 C^4 E: it is primitive with
(K,A)=(29,46), full gcd one, and minimum floor 200. These controls
are not ordinary sources; they refute an extension asserted solely
from the literal dictionary and real size guards.

Dropping the requirement on E leaves a unique common contraction
that reduces B and C to one-block targets:

    H(x)=(6x-1)/7,
    B -> (1,1,3), C -> (1,1,1,3).                    (6)

Indeed, for target numerators u in {19,31,49} and
v in {65,89,125,179}, lambda=(17u+5v)/756. Only the pair
(u,v)=(19,65) makes lambda less than one. Equation (5) then gives
mu=-1/7. For the four possible boundary repairs EC,CE,EB,BE,
the numerators 6rho-Delta have residues 6,5,2,6 modulo seven.
Their images under (6) have noninteger forcing numerators, so none
is a literal word with the same K,A, regardless of its block count.
This tests those actual regroupings, not every contextual operation.

## Pairing E repairs literal forcing but exposes an odd normalizer

There is a constructive repair:

    E E=(2,2) -> (1,3)

under the very same H in (6), since its numerator becomes
(6*7-7)/7=5. Consequently every closed source over B,C,EE has
a positive literal target, with every source block of block count two
replaced by one of block count one. The ordinary implication holds
if its common boundary state is 6 modulo seven. The three source
maps all preserve that residue. It also holds whenever
7 does not divide the full conductor Delta: the target has denominator
dividing both seven and Delta, and hence is integral.

For a nontrivial ordinary source the new boundary values are positive
and strictly smaller. The target contains an exponent one, and its
primitive block count is smaller. Thus this is an ordinary conditional
descent with an explicit residual, rather than a formal target whose
literal forcing has not been checked.

Let b,c,d count B,C,EE blocks. Modulo seven their slopes are 5,4,1.
Thus the residual 7|Delta is exactly

    b even and c=b modulo three.                     (7)

Condition (7) does not force an imprimitive word. The primitive source
B^84 C^63 E^2 has (K,A)=(506,802), minimum floor 1429,
gcd(rho,Delta)=7 and v7(Delta)=1. Its reduced denominator q is
1 modulo seven, and its boundary value is 1 modulo seven. It is
ordinary at seven but not an ordinary integer. The target under (6)
has denominator exactly 7q. Hence integrality at the introduced prime
alone does not imply the needed residue; the full ordinary unit-source
condition is still absent from this countermodel.

Grouping B^r and C^s separately does not immediately remove this
normalizer. Exhausting all one-block target rotations for
1<=r,s<=6, with EE still having one target block, gives only
r=s=1 and (6). This is a finite first test, not an impossibility
theorem for arbitrary grouping depth or for targets with more blocks.

## A periodic carry repair and the exact remaining link

For the three-letter B,C,E dictionary, allow translations to vary
while keeping the slope 7/9. Write a target boundary as

    z_i=(7x_i+2)/9+j_i.

Choosing the minimal one-block target of each source block gives the
complete carry rows

    B: 32 j_next=27 j,
    C: 64 j_next=81 j+12,
    E:  4 j_next=3 j.                               (8)

These rows construct the rational target and its positive periodic
correction. On B^4 C^4 E the correction at its displayed cut is

    j_0=58331800535040/1738366812781,

not an integer. All other rows and the closing row are checked exactly.
Thus neither a constant translation nor silently rounding the periodic
correction supplies an integral target. This does not refute a carry
selector derived from one entire ordinary source.

The remaining construction is explicit: select actual literal target
rotations or a larger target dictionary while solving the cyclic carry
equations integrally, maintaining positivity and a strict decrease in
primitive block count. For the paired-E repair, one may instead use
ordinary closure outside the seven-adic component to force its required
residue, or replace the normalizer. No such implication is proved.
The tests above permit continued work on those mechanisms, but do not
license claiming that full prime-power integrality or closure has been
supplied. Exponents above two also remain outside these dictionaries.

The whole-target post-mortem is therefore to keep the literal
substitution, use block rank consistently, and attack the source-conditioned
cyclic carry at mixed runs. A height bound was not obtained. Counts,
separate prime conditions and the tested fixed common maps do not
discharge that carry equation. The unrestricted integer supplier remains
equivalent to L526, while the scoped results here have no confirmed
strict-weakness classification.

All assertions have author standing. The
[[theory/g0_cycles/L2926_isolated_one_block_descent/evidence/_index|exact replay]]
retains the words, complete small dictionaries, two primitive guards and
signed controls. The denominator-six substitution uses the coefficient
3 and positive forcing one; the transported multiplier-five slope is
27/25 and fails contraction, while the positive 3x-1 cycle through five
is pure P with no E. No control cycle is excluded by the stated argument.

The [[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_exponent_normalizer|paired-exponent continuation]]
constructs the full fold (1^s,k,(2k-1)^r,k) to
(1^(s+1),(2k-1)^(r+1)), with normalizer 2^k+3. It also tests
positive slopes above one, proves a uniform bounded-offset obstruction,
and retains a coupled three-rotation repair and an exact two-choice
subset count. The remaining ordinary-source nonvanishing is explicit;
none of these repairs supplies full cycle coverage.
