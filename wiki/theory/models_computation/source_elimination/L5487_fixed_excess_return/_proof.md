---
name: theory/models_computation/source_elimination/L5487_fixed_excess_return/_proof
desc: "Exact loop conjugacy, a literal terminal and an original ternary guard prove the fixed-excess family."
tags: []
sources: []
created: 2026-10-27T02:20:00Z
updated: 2026-10-27T02:20:00Z
---

# theory/models_computation/source_elimination/L5487_fixed_excess_return/_proof

***

This proves [[theory/models_computation/source_elimination/L5487_fixed_excess_return/_index|the fixed-excess family]].
All words below are forward words; an O is permitted only at an odd
integer and an E only at an even integer. Put R(n)=128n+219.

## Loop and exit

For A=OOOE and its companion word A'=OOEO,

    T_A(n)=(27n+19)/16,
    T_A'(x)=(27x+23)/16,
    T_A'(R(n))=R(T_A(n)).

These are literal whenever n follows A. Write n=8y-1. The word A
forces y odd. Starting at R(n), its four successive images are
1536y+137, 2304y+206, 1152y+103 and 1728y+155; these give exactly
OOEO. The final value is R((27y-1)/2). The next source O makes the
source endpoint odd when another block follows.

Let V=(OOE)^3 O and V'=OOEOOOEOO E^8. Then

    T_V(n)=(2187n+3767)/1024,
    T_V'(x)=(2187x+3223)/131072,
    T_V'(R(n))=T_V(n).

The source guard for V is n=1024K-5 with integer K>=1. Its relative
is 131072K-421. Both words have the same literal parities as at K=1;
all values stay positive and the endpoint is 2187K-7. An alternative
parity check uses X=2^h Z+c at successive odd values. If the source odd
gap is g and N=3c+1-2^h has valuation a<h+g, then the companion gap
is exactly a and the next state is (h+g-a,N/2^a). From (7,219), the
paired gaps of V before its last O are

    (1,1),(2,2),(1,1),(2,1),(1,2),(2,1).

They end at (8,85). There 3c+1=2^h, so the last source O and the
companion O E^8 give an actual merger.

The loop and exit therefore work for every j>=0, with no reset of the
original source, along A^j V and (A')^j V'.

## Original ternary guard and threshold

Taking twelve odd inverses from R is legal exactly when

    3^12 divides R+1=4(32n+55),
    n=116251 mod531441.

Indeed the intermediate values are 2^i(R+1)/3^i-1, i=1,...,12;
the displayed divisibility gives every intermediate odd-inverse guard.
The endpoint is

    m=2^12(R+1)/3^12-1=(524288n+369679)/531441.

It is positive and odd on the positive source class. The strict value
threshold is n>369679/7153=16073/311, below the class's least positive
element 116251. Thus m<n throughout the claimed guard.

The original is 1 mod3. Consequently v3(n+1)=0 and rho(n)=n+1.
For any positive odd m, rho(m)<=m+1, so rho(m)<rho(n). The literal
binary word determines one residue modulo 2^(4j+10). It is compatible
with the ternary class by CRT, producing infinitely many positive sources
for each j. The stronger word w_j O is also a binary cylinder and has
the same compatibility.

## Early payment and length

Under the extra O guard every completed OOOE or OOE block ends at an
odd value and strictly increases value. Its endpoint is 1 mod3, hence
has rank equal to that value plus one. Consecutive O steps between odd
values preserve rank: x+1 becomes 3(x+1)/2. The last O of a completed
block has the same odd part as that block's endpoint. Thus no rank
decrease occurs inside or between the blocks. The extra O makes the
meeting value odd; its rank is still the last burst's rank. This proves
the all-source early-payment clause under that extra guard.

Repeated loop algebra gives

    11 T_A^j(n)+19 = (27/16)^j(11n+19).

Integrality implies 2^(4j) divides 11n+19, and hence
8j+39<=2log2(11n+19)+39. This bounds the two literal word lengths
for a fixed original; it does not realize unbounded j at that original.

For j=20 an exact witness is

    n=469227008995439566106650670244583,
    m=462911386385696661030902144548863,
    clocks 90 / 109,
    meeting 35140461345424369811911540784286783287.

## Complement, mass and controls

The source 19248127 is in the same ternary class but begins with ten O
letters. Six successive source gaps 1 take the relative from (7,219)
through (7,265),(6,167),(6,219),(6,297),(5,207) to (5,295).
This last carry exceeds the separated-even phase bound 7*2^5.
The relative cannot supply a later equal-odd merger within that grammar.
This is a failure of this relative on this complement, not of other
excesses, changing meetings or eventual termination.

The original mass is 2^k/(n+1)^2 with k=v2(n+1), equal to 2 when
j=0 and 3 when j>=1. The merger transports that original atom unchanged;
it supplies no terminal mass loss. The odd inverse uses x=2 mod3 and
the +1 carry. Replacing the map by 3x-1 or 5x+1 changes these guards;
already the OO beginning of this 3 mod4 source guard fails for either
native control. Their complete nonabsorbing cycles retain positive mass
in the linked evidence.
