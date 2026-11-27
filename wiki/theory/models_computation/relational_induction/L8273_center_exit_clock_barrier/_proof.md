---
name: theory/models_computation/relational_induction/L8273_center_exit_clock_barrier/_proof
desc: "Exact rational entry words lead to 38 positive exits and one cubic-square exit; elementary growth bounds exclude all short unequal-clock mergers."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/models_computation/relational_induction/L8273_center_exit_clock_barrier/_proof

***

Retain the entire original family from
[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_index|L8272]],
with e=e53 modulo 2*3^677 and e>=e53. In particular e is odd,
v3(e)=42 and 2^(e-7)<n<2^(e-6). These size bounds imply

    m_583=(9n+141)/2^586-17>0.

The heads decrease with their deletion index, so all 583 are positive.
[[theory/models_computation/relational_induction/L8271_guarded_center_copy/_index|L8271]]
therefore supplies all 583 native copies at the original price.

## Exact finite reduction of the copied endpoints

Let (AT,CT,DT) be the affine data of the fixed tail B^7 P. Put

    k=(2^64*2^e+2^64-5*3^43)/3^43,
    xr=(DT*k-CT)/AT,
    ell=ceil(j/11),
    Sj=2^(11ell-j)*(xr+17)/3^(7ell)-17, 1<=j<=583.

Each Sj is a positive integer by the copy lemma, and is an affine
expression alpha_j*2^e+beta_j with beta_j of odd denominator.
Iterate the rational constants using parity of the numerator and the
same O,E formulas. This is a finite algebraic device: for every fixed
word and sufficiently large e, the 2^e term contributes no low binary
digits, so the actual integer follows that word. It is not an infinite
integer trajectory.

Exact iteration of all 583 constants gives:

| Deletion indices | Entry constant | Coefficient of 2^e | Entry clock |
| --- | --- | --- | --- |
| 4 | -10 | 3/16 | 490 |
| 14 | -10 | 3/16 | 491 |
| the other 581 | 1 or 2 | a positive rational using only 2 and 3 | at most 1413 |

The last group enters the positive cycle {1,2}; the first two enter
the cycle {-10,-5,-7}. The source constant, obtained from xr, enters
the fixed point -1. The evidence reconstructs these finite orbits,
rechecks their affine word data and verifies e53 exceeds all native
precision bounds. Thus every entry word is native for every original
in the stated exponent class. This finite enumeration is exhaustive
over the displayed 583 formulas, not over original integers.

The source constant orbit is disjoint from each helper constant orbit:
a meeting would force their eventual cycles to coincide. If a fixed
native word pair merged xr and one Sj for infinitely many unbounded
e, it would eventually follow these constant orbits. Equality of two
affine expressions in 2^e on infinitely many e forces equality of
their constant terms, a contradiction. This proves the fixed-word
assertion. It does not exclude parameter-dependent words.

## The canonical native exits

Normalize an entry at constant 1 by one O, to get constant 2. Every
positive entry then has the actual form 2+3^a*2^(e-b), with integers
a,b>=0. If b is even, the native macro

    (EO)^((e-b-1)/2) E

ends at 3^((e+2a-b-1)/2)+1. If b is odd, the native macro
(EO)^((e-b)/2) ends at 3^((e+2a-b)/2)+2. These identities
follow by iterating the EO map x -> (3x+2)/4 around its fixed
point 2. Until the indicated last step, the power of 2 supplies
exactly the required even and odd parities. The full exponent class
makes all run lengths nonnegative integers.

The exact 38 resulting pairs (c,delta), where the exit is
3^((e+c)/2)+delta, are the following. The count is the number of
deletions producing that form; the largest deletion has the cheapest
original head among those entries.

| c | delta | Count | Largest deletion |
| --- | --- | --- | --- |
| -925 | 1 | 4 | 582 |
| -869 | 1 | 10 | 583 |
| -819 | 2 | 47 | 579 |
| -773 | 1 | 23 | 525 |
| -759 | 2 | 4 | 555 |
| -757 | 1 | 19 | 521 |
| -689 | 1 | 45 | 499 |
| -657 | 1 | 50 | 443 |
| -617 | 1 | 15 | 394 |
| -611 | 1 | 4 | 380 |
| -555 | 1 | 26 | 387 |
| -549 | 1 | 9 | 356 |
| -509 | 1 | 23 | 362 |
| -507 | 2 | 11 | 284 |
| -477 | 1 | 21 | 314 |
| -447 | 2 | 5 | 207 |
| -431 | 1 | 6 | 266 |
| -417 | 2 | 9 | 293 |
| -413 | 1 | 46 | 274 |
| -373 | 1 | 1 | 239 |
| -369 | 1 | 25 | 216 |
| -357 | 1 | 12 | 174 |
| -333 | 1 | 1 | 176 |
| -329 | 1 | 2 | 183 |
| -293 | 2 | 17 | 157 |
| -291 | 2 | 28 | 185 |
| -267 | 2 | 13 | 122 |
| -235 | 2 | 17 | 116 |
| -231 | 1 | 18 | 103 |
| -221 | 1 | 23 | 117 |
| -195 | 1 | 16 | 75 |
| -185 | 1 | 6 | 54 |
| -159 | 2 | 3 | 26 |
| -155 | 1 | 3 | 42 |
| -125 | 1 | 4 | 27 |
| -117 | 1 | 7 | 36 |
| 23 | 1 | 6 | 17 |
| 33 | 1 | 2 | 10 |

For j=4,14 the entry is 3*2^(e-4)-10. Since e=3 modulo 6,
the following is a native macro:

    3*2^(e-4)-10 --(EOO)^((e-6)/3) EO--> 3^(2e/3-2)-7.

Indeed EOO fixes -10 and multiplies x+10 by 9/8. After
(e-6)/3 blocks the value is 12*3^(2(e-6)/3)-10; the final
EO gives the stated endpoint, with every letter obeying its parity.
The source's known EOEE O^(e-4) macro from 2^e-6 ends at
X=3^(e-3)-1.

## A lower bound for every remaining merger

For positive integers z and all j>=0,

    z/2^j <= T^j(z) <= (3/2)^j*(z+1)-1.

Both bounds follow by induction from the two single-step formulas.
Consequently, if X>3^L*(H+1), then T^i(X)>T^j(H) for all
i,j<=L: the source is at least X/2^L and the helper is less
than 3^L*(H+1)/2^L. This also excludes unequal clocks.

Put q=e/3-1. For the cubic-square pair,

    X=3^(3q)-1, H=3^(2q)-7,
    X-3^q*(H+1)=6*3^q-1>0.

Thus any merger has max(i,j)>=q+1=e/3. For each positive form,
H+1<=3^((e+33)/2)+3. Since e>=117 and e=3 modulo 6,

    3^(e-3)-1 > 3^(e/3-1)*(3^((e+33)/2)+3).

For example, the difference between the leading exponents is
e/6-37/2>=1; the factor of at least 3 absorbs the remaining
3*3^(e/3-1)+1. The same clock bound applies with L=e/3-1.

These are local clocks starting at the specified exits. Earlier
mergers, other cheaper heads and different clauses are unrestricted by
this theorem. The explicit progression has unbounded ordinary e, so
no uniform constant additional clock, and hence no finite bank of fixed
post-macro words, completes these particular exits.
