---
name: theory/models_computation/source_elimination/L5518_constructive_affine_corridors/_proof
desc: "An integer controller, compatible exponent refinements and an original-rank consumer with summable signed correction cost."
tags: []
sources: []
created: 2026-10-28T04:50:00Z
updated: 2026-10-28T04:50:00Z
---

# theory/models_computation/source_elimination/L5518_constructive_affine_corridors/_proof

***

Write E for x/2 and O for (3x+1)/2, each permitted only on its native
parity. For positive x, let u be its odd part and define

    rho(x)=(u+1)*(2/3)^v3(u+1).

This is a positive integer. A canonical source n=2^i*w-1, with w positive
and coprime to6, has rho(n)=2^i*w and assigned atom2^(-i)*w^(-2).
The atom is attached to the original, not to a binary cylinder.

## Compact steering

Represent a pair by

    y=3^e*x+D, D=a/3^max(0,-e), e,a in Z.

If the source bit is p, the forced companion bit is q=(p+a) mod2.
Indeed the denominator of D is odd. The exact update is

    e'=e+q-p, D'=(3^q*D+q-3^e'*p)/2.

The new normalized numerator is integral. To remove e, use these rules:

- For a=0 and e nonzero, choose O. It creates nonzero a and preserves e.
- For nonzero even a, choose E. It halves a and preserves e.
- For odd a and e>0, choose O. Then e'=e-1 and a'=(a-3^(e-1))/2.
- For odd a and e<0, choose E. Then e'=e+1 and a'=(a+3^(-e-1))/2.

Let M=max(|a_initial|,3^|e_initial|), and B=bitlength(M).
The bound |a|<=M is invariant in this phase. After at most one zero
preparation and B-1 halvings, an odd move lowers |e| by one. Thus this
phase needs at most |e_initial|*(B+1) letters.

At e=0 the offset a is integral. The following complete rules return
to e=0 and reduce it:

| Condition | Source word | New offset |
| --- | --- | --- |
| a even | E | a/2 |
| a=1 mod4 | OE | (3a+1)/4 |
| a=3 mod4 | EO | (3a-1)/4 |

At a=1 use EEO; at a=-1 use OEE; both end at (0,0).
At a=0 nothing remains. Away from these bases the displayed rules satisfy
|a'|<=4|a|/5. Since (4/5)^4<1/2 and |a|<2^B, at most4B reductions
reach a base. Their cost is at most8B+3 letters. The claimed total bound
follows. It is a bound for chosen control words, not for actual source bits.

A length-L source word determines one residue class modulo2^L: the
numerator of every affine slope is odd, so adding2^t flips the next bit
after any fixed t-letter prefix. When e<0 also impose x+a=0 mod3^(-e).
The binary and ternary moduli are coprime. Their simultaneous solutions
include arbitrarily large positive x, with y positive and integral.
Every forced companion bit is then native. At (0,0) the two affine maps
are identical, proving literal merger on this positive cylinder.

## Refining every finite corridor

Fix h>=1 and an odd exponent class k=k0 mod2^b, b>=1. For the next edge j,
the heads x=3^(k-2j)-1 and y=3^(k-2j-2)-1 satisfy

    y=(x-8)/9.

Their initial compact state is (-2,-8). The prescribed exponent class
fixes the first b+2 source letters. Consume all of those letters, then
apply the compact controller to the resulting state. Pin one extra bit
so that the merger endpoint is odd.

Every such extension can be lifted back to an exponent refinement.
For b>=1, factoring successive differences of squares gives

    v2(3^(2^b)-1)=b+2.

Consequently odd exponents modulo2^(L-2) give bijectively the residues
3 mod8 modulo2^L. The selected source word extends the previous b+2
letters, so its x+1 residue belongs to that power coset and has a unique
exponent lift. This lift preserves every previous bridge. Repeat for
j=0,...,h-1. Require k>=2h+1 to keep all original power labels positive.

Let T be the last bridge clock. It exceeds the previously fixed clocks
because each new bridge consumes the whole fixed prefix. Earlier meetings
can be advanced to T under the same native map. Thus the first and last
heads, and all intermediate heads, coincide at T, with odd endpoint.
The intermediate original labels are equality witnesses; no induction
hypothesis about their ranks has been used.

The implementation's first five outputs illustrate the construction:

| Power gap | Head clock T | k residue | k modulus |
| --- | --- | --- | --- |
| 2 | 8 | 95 | 2^7 |
| 4 | 23 | 2771935 | 2^22 |
| 6 | 29 | 267013087 | 2^28 |
| 8 | 36 | 19057495007 | 2^35 |
| 10 | 49 | 211606326365151 | 2^48 |

For the first bridge the head words are EOEEEEEO and EOEOOOEE.
On U=299 mod512 the heads U-1,U/9-1 meet at (9U+125)/256.
The arbitrary finite-gap assertion follows from the induction, not the table.

## Admission from the unchanged original rank

Let k>=5 be odd, i=1+v3(k+1)>=2, and set

    w=(2^(k+1)-1)/3^i, R=2^i*w, n=R-1, m=R/2-1.

The elementary valuation identity v3(4^a-1)=1+v3(a) follows by
factoring when a is a ternary unit and observing that tripling a raises
the valuation by exactly one. Thus w is a positive odd ternary unit,
rho(n)=R, and rho(m)=R/2. Direct native iteration gives

    n --O^i E O^k-->3^k-1, at clock k+i+1;
    m --O^(i-1) EEO E^(k-2)-->1, first at clock k+i.

The initial odd ranks of n are R, followed by2^k>R. The latter
inequality follows from2^(i+1)<3^i for i>=2. Thus the old companion's
termination does not by itself pay the source.

Let r>=1 be least with2^(i+r)>3^i, and g=2*ceil(r/2).
We have r<=i and g<=i+1. Since k+1 is a positive even multiple of
3^(i-1), k+1>i+g. The exact inequality

    2^(k-g)<2^(i-1)*(2^(k+1)-1)/3^i=R/2

follows by multiplying through: the positive integer difference
2^(i+g)-3^i pays for the subtracted term2^(i-1) because
k-g>i-1. The preceding gap r-1 does not give a rank below R/2,
since2^(i+r-1)<3^i. In particular a fixed quarter gap loses the
below-half property at i=4 and is not below R at i=6.

Choose a g/2-edge corridor and intersect its binary exponent guard with
either k+1=3^(i-1) or2*3^(i-1) modulo3^i. CRT gives two infinite
progressions with exactly this reserve. Keep the explicit finite exception
cutoff k>=max(3T,g+1,5). The final original p=2^(k-g)-1 then satisfies

    rho(p)=2^(k-g)<R/2,
    T^(k+i+1+T)(n)=T^(k-g+T)(p).

The T in a superscript denotes iteration count; the terminal head clock
is the finite T supplied by the corridor. These are original clocks,
not clocks reset at an intermediate label. No intermediate label must be
below R; only the final donor is used in rank induction.

## Forward rank separation and signed cost

The terminal source word begins E. Write its t-letter affine map as
(3^o*x+c_t)/2^t, and substitute x=3^k-1. Put

    delta_t=c_t-3^o+2^t.

Then delta_1=1. An E step adds2^t to delta_t; an O step triples it.
Hence0<delta_t<3^t for t>=1. At an odd checkpoint,
v3(x_t+1)=v3(delta_t)<t<k, and therefore

    rho(x_t)>3^(k-t)>=3^(k-T)>2^k>R.

For the penultimate strict comparison, k>=3T implies
3^(k-T)/2^k>1 by9>8. The pinned odd endpoint controls every earlier
even run, whose canonical rank is that of its next odd value. Together
with the initial prefix calculation, this excludes earlier rank reduction
on the stated guards, including at the meeting. It does not classify every
possible alternative companion or earlier merger.

The unchanged source atom is2^(-i)*w^(-2)=2^i/R^2. Subtracting the
two literal path sums gives boundary delta_n-delta_p. Its length is

    2k+i+1-g+2T<=4(k+1).

Since R>2^(k+i)/3^i and3^(i-1)<=k+1, the weighted length is below
36*(k+1)^3*4^(-k). This series converges. Choosing one corridor per i
does not duplicate a k, because i=1+v3(k+1) is unique. This bounds the
constructed corrections, not the mass of unresolved originals.

At the failed old comparison its boundary remains
delta_n-delta_m-delta_(3^k-1)+delta_1 until a new literal correction
is installed. In particular the unmatched negative terminal is not erased.

## Integrality, controls and limits

Each assertion concerns ordinary positive integers with the stated exact
congruences and valuations. The CRT constructions give finite integer
cylinders; an infinite compatible adic branch is not substituted for an
original. The integer controller uses the contraction coefficient3/4;
the analogous5x+1 translation has coefficient5/4 and does not give this
argument. All original suppliers here have i>=2, so n=3 mod4 starts
with the literal plus-three guard OO. Its second letter is E for3x-1
and5x+1. Their complete positive cycles retain mass in the evidence.

Existence of a selectable merger cylinder cannot imply convergence even
for3x-1: x=12+32t,y=16+32t meet through EEOEE/EEEEO at1+3t,
whereas its fixed pair1,5 lies on disjoint cycles. The
[[research/models_computation/recursive_source_guards/_native_steering_gap|native-occurrence gap]]
gives actual3x+1 originals that reject the selected continuation. Neither
finite-corridor existence nor dense paying cylinders supplies an atomic tail
estimate or proves that a prescribed original eventually pays.
