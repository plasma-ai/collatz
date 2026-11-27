---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/fixed_clock
desc: "Source-first coupled integer carries leave a failed rational source span, while exact division, height and lap obstructions preserve the ordinary selection gap."
tags: []
sources: []
created: 2026-10-29T03:56:00Z
updated: 2026-10-29T03:56:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/fixed_clock

***

The [[theory/g0_cycles/L10817_complete_integer_carry_graph/_index|canonical
graph theorem]] supplies the complete same-count representation. This page
retains the constructions and exact failures that determine its open
ordinary strict-return problem.

## Coupled carries before admission

For an actual native source 2^e_i x_(i+1)=3x_i+c, choose an integer
anchor a and signed cyclic integers k_i satisfying

    p_i=a+2^e_i k_(i+1)-3k_i=2^h_i, h_i>=0,
    f_i=e_i+h_(i+1)-h_i>=1.

Then U_i=ax_i+ck_i is positive by the cyclic positive inverse, and
y_i=U_i/2^h_i has the actual native f-recurrence. It is both dyadic and
of odd denominator dividing D, hence an odd integer. The complete seam
pays D directly. No admitted target was an input to these equations.

Use the source

    e=(2,2,1,2,2,1,2,2,2,2,1,2,2,1,2,2,1,1),
    K=18, A=30, D=686321335, G=91595, c=7493.

The following exact solution gives a strict target:

    a=7,
    k=(17,13,9,11,7,4,3,1,1,1,3,9,9,7,9,9,7,11),
    h=(3,2,1,1,1,0,1,3,3,4,4,4,3,2,4,3,3,3),
    f=(1,1,1,2,1,2,4,2,3,2,1,1,1,3,1,2,1,1).

Its initial state is 81643 and its primitive rank is (12,8), below the
source's (12,12). The input `centered_e18_anchors.json` retains every
state and the replay independently reconstructs the literal orbit.

Let W_i=2^B_i, C_i=W_i x_i and let Y be the twisted cyclic shift with
Y^K=2^A. Then (Y-3)C=cW and

    W=(Y-3)C/c,
    C=(c/D) sum_j3^(K-1-j)Y^jW.

The rational cyclic spans of C and W coincide. Adding the actual integral
cofactor does not enlarge that span. On this source the monic polynomial
q(X)=X^6+32X^3+1024 divides P_W(X), P_C(X) and X^18-2^30, where
P_v(X)=sum_i v_i X^(17-i). It therefore divides every vector polynomial
in the rational source span. The constructed target has remainder,
in ascending coefficient order,

    (-134217728,-201326592,-92274688,
     -2097152,-13631488,-2883584).

Thus the construction leaves the entire rational source span. The
[[theory/g0_cycles/L10816_admitted_cyclic_span_separation/_index|full
source-span counterexample]] does not prohibit these signed corrections.
The example has c>1 and supplies no ordinary strict-return theorem.

## Centered boxes, exact duals and the ordinary gauge

The pole-five carry is the periodic solution r_next=r+1 at a source one
and r_next=r/2 at a source two. Its normalized forcing is 1+3r_i and its
cofactor is 4x_i-3c(1+r_i). At anchor a the carry center is

    kappa_i(a)=(4-a)x_i/c-3(1+r_i).

Search every integer k_i between floor(kappa_i)-R and ceil(kappa_i)+R,
retaining every literal row and the seam. On the 18-letter source at
a=4, radii 0,1,2,4,8 give no path; 16,32,64,128,256 give only the
scaled source. Exact rational duals separate each nonempty family from
the pole forcing; one retained margin is 1611/65. Anchors 0,...,8 at
R=64 or 256 give seven paths, including the strict path above, but the
full cone still has separating margin 1411/65. A strict rank witness
therefore need not solve the stronger prescribed-mixture problem.

Thirty explicit native binary source words give the following complete
finite dictionary tests:

| Anchors | Carry interval | Height interval | Sources with a strict target |
| --- | --- | --- | --- |
| 7 | 0 through 32 | 0 through 5 | 19 of 30 |
| Odd 1 through 31 | 0 through 64 | 0 through 7 | 23 of 30 |
| Odd 1 through 31 | -64 through 64 | 0 through 7 | 26 of 30 |

All source words, successful paths, empty families and duals are retained
as inputs and independently replayed by deterministic forward iteration.
The four residual sources are failures only of the stated dictionaries.

At c=1 changing a to a' sends k_i to k_i+(a-a')x_i, an integer change
of coordinates preserving U,p,h,f. The center shifts by the same integer.
Different anchors therefore do not enlarge a centered ordinary box.
Native anchor improvements cannot be promoted to an ordinary mechanism.

## Determinism and exact escape terms

On an actual path h_i=v2(ax_i+ck_i); the successor k is uniquely fixed.
Two closed one-lap paths sharing a phase and U coincide thereafter.
Counting power choices before odd integrality is enforced counts objects
that cannot simultaneously be actual paths.

For b=A-K and M=2^b, real size trapping follows from

    3x_i+c <= 3U+c2^h <= M(3x_i+c).

Two arithmetic exits remain: division can be nonintegral, or the next
valuation can exceed b. On an ordinary binary row, failed division is
exactly e_i=2, h_i=0 and U=3 modulo 4. At e_i=1 the numerator is even;
at e_i=2 and h_i>=1 it is divisible by four. Both losses occur locally:
3->5 with b=1 allows U=5 but sends it to 8 of valuation 3; 9->7
allows U=11 but sends it to 34/4. These are actual local ordinary rows,
not closed countercycles. The exact local replay checks every odd source
from 3 through 511 at b=1,2,3, including 443829 retained integer edges.

The complete native graph tests are:

| K,A,c | Allowed residue | Phase-zero interval candidates | One-lap fixed paths | Nonbinary fixed paths |
| --- | --- | ---: | ---: | ---: |
| 6,10,59 | U=x modulo c | 57 | 1 | 0 |
| 18,30,7493 | U=x modulo c | 41048 | 1 | 0 |
| 21,34,33587 | U=x modulo c | 398540 | 1 | 0 |
| 6,10,59 | All integer U | 3316 | 100 | 78 |

Candidates include initial values rejected by valuation before their first
edge. The first three graphs are complete only for their native residue
restriction. At ordinary forcing this residue condition is void. The last
row represents all 36 admitted indexed words among all 126 positive words
in its count cell. Neither the finite bound nor real trapping forces a
nonbinary ordinary fixed point.

## Longer recurrence does not lower the original rank

The native 18-letter graph has a three-cycle of its one-lap map:

    2705152 -> 2165656 -> 1506272 -> 2705152.

Its full literal target word is

    (1,2,1,1,1,1,1,1,1,1,4,2,1,1,1,1,2,2,
     1,1,4,2,1,1,1,2,1,1,2,4,2,4,1,1,2,1,
     1,3,1,1,3,2,1,2,2,3,1,2,1,1,2,3,1,3).

Every row is integral and inside the canonical bounds. The word is
primitive of length 54 and total 90; its rank (36,23) exceeds (12,12).
The input `multilap_cycle.json` retains all states, heights and seam cuts.
This refutes substituting arbitrary nonbinary recurrence for the one-lap
rank supplier. It has minimum 10375<27095 and is useful for the separate
least-minimum consumer, where arbitrary laps are legitimate.

The fixed-clock trace at this native residue restriction is 1, while the
third return trace is 4. A proof using higher return powers must retain
the distinction. The ordinary one-lap supplier and independent nonbinary
coverage both remain open.
