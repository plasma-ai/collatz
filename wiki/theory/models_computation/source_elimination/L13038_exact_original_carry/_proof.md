---
name: theory/models_computation/source_elimination/L13038_exact_original_carry/_proof
title: "Exact original-bank carry membership: proof"
desc: "An exact carry-language intersection retains the whole original price; varying the affordable coefficient cannot change the reverse ternary guards at fixed word parameters."
tags: []
sources: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Exact original-bank carry membership: proof

***

[[theory/models_computation/source_elimination/L13038_exact_original_carry/_index|The claim card fixes the exact statement and its dependency roles]].

This proof is author-recorded. No independent verification or universal
acquisition theorem is claimed.

Use T(x)=x/2 on even positive integers and T(x)=(3x+1)/2 on odd ones.
An original q is affordable relative to n when 0<q<n. Every positive odd
q has the unique representation q=2^b c-1, b>=1 and c positive odd.
Its first b native letters are O, and their endpoint is Y=3^b c-1.
Affordability is exactly 2^b c<=n, including the strict endpoint q<n.

For an unresolved source cut X>=n, restricting the bank to odd originals
loses no donor. An even original below n stays below n through its
initial halvings, so it must reach its smaller odd part before visiting
X. That odd part is itself an affordable original. A source cut X<n
already closes the original induction without a separate donor.

For a word G of length s with v odd letters, let B_G be its ordinary
affine carry, so G(Y)=(3^v Y+B_G)/2^s. If its O positions are
0<=j_0<...<j_(v-1)<s, then

    B_G=sum_(h=0)^(v-1) 3^(v-1-h)*2^j_h.

Let C_(s,v) contain the carries of all such words, without yet imposing
native guards. Impossible indices give the empty set; C_(0,0)={0}.
Appending a final E preserves the carry, while appending O sends
B to 3B+2^s. Therefore

    C_(s+1,v)=C_(s,v) union (3*C_(s,v-1)+2^s).

The endpoint equation G(Y)=X is exactly

    B_G=H-Mc, H=2^s X+3^v, M=3^(b+v).                 (1)

Let c_max be the largest odd integer at most floor(n/2^b). If c_max<1,
there is no eligible original. Otherwise (1) gives the equivalence

    B_G in C_(s,v) intersect [H-c_max*M,H-M],
    B_G=H-M modulo 2M.                                  (2)

Indeed (2) recovers a positive odd integer c=(H-B_G)/M<=c_max.
The affine endpoint is the positive integer X. Final binary integrality
forces the word to be native: modulo 2 the affine numerator prescribes
the parity of the first letter, whose odd multiplier is invertible;
after that integral step, induction applies to the remaining word.
Each native step from a positive integer remains positive. Thus the
algebraic criterion gives a literal donor path, not merely a formal word.
The converse follows by taking the carry of the actual donor word.

For fixed b,s,v, reverse parsing removes a final E without changing
H-Mc, or removes a final O by subtracting the relevant power of 2 and
dividing by 3. After j O removals the coefficient of c is 3^(b+v-j).
Before any further O removal it is divisible by 3. Consequently that
branch's divisibility guard does not depend on c. The original-price
interval can prune candidates, but changing c in the same fixed
(b,s,v) progression cannot change a reverse ternary guard. This does
not restrict changing the word parameters or source cut.

The exact language has extrema

    min C_(s,v)=3^v-2^v,
    max C_(s,v)=2^(s-v)*(3^v-2^v).

They follow by placing every O position as early or as late as possible.
They are not a replacement for membership in C_(s,v).

The portable `bank` evidence group compares the full interval parser
with separately enumerated native inverse words for odd n=3..51,
source cuts 0..3, tail lengths 0..6, all permitted b and v. It retains
all 84 witnesses across 11,088 parameter panels. Those finite checks
support the implementation; the argument above proves the criterion
and guard independence for all stated parameters.

Ordinary integrality supplies both the positive finite price interval
and the native-word implication. Corresponding affine identities exist
for the control maps, but this theorem asserts no universal paid visit
and hence excludes none of their positive cycles.
