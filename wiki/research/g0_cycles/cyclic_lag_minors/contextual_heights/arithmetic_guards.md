---
name: research/g0_cycles/cyclic_lag_minors/contextual_heights/arithmetic_guards
desc: "Paid affine noninteger-root guards and mixed-label forms on five complete stress sources."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/contextual_heights/arithmetic_guards

***

The source words are retained by path in the sibling
`height_rotation/evidence/assets/sources.json`. The three 306-odd-state
words have 485 shortcut rows; the two long words have 24727 shortcut rows
and 15601 odd states. Every source is rooted at its actual minimum.

Let an ordinary source minimum satisfy m in [l,h] and m=R modulo M,
where the actual cyclic context gives M=2^u3^v. Suppose integers a,b with a!=0 obey

    aR+b=0 mod M,
    max(|al+b|,|ah+b|)<M,
    a does not divide b.

Then F=am+b is an integer divisible by M. Its affine real bound is strict
on the entire interval. It is nonzero because its only root -b/a is not an
integer. This contradicts integrality. The argument does not need
primitivity, and F need not have a constant sign on [l,h].

For literal forcing c use the homogeneous form F=am+bc. The stated root
test is for c=1. Clearing a rational unit source by q changes both m and c
and gives F_clear=qF; it is not permissible to retain the c=1 root test
after clearing. The degree is one and both integer coefficients are paid.

The selector in `evidence/util/refined_and_signed.py` uses only the actual parity word,
the mass interval, a<=64, h_2<=32 and z_3<=20. It obtains the two residues
from forward and backward affine rows, combines them by CRT, and selects a
constant in -aR+M Z nearest the interval midpoint. It then checks both
endpoints and the noninteger root exactly. The exact rational minimum and
q are used only afterwards to replay the witness and its literal clearing.

### First tests — proved finite certificates

The following intervals contain every **ordinary integer** minimum allowed
by L2976's depth-mass bounds. All the roots below lie inside their respective
intervals, and every form changes sign there.

| Complete source | Ordinary interval | F | M | Actual local window | Endpoint bound divided by M |
| --- | --- | --- | --- | --- | --- |
| original 306 | [943,1886] | 9m-9143 | 8192 | [0,13] | 7831/8192 |
| modified 306 | [983,1967] | 9m-9143 | 16384 | [0,14] | 535/1024 |
| third 306 | [8075,16164] | 5m-60227 | 24576 | [-2,13] | 20593/24576 |
| long 1 | [63766,127532] | 3m-240445 | 262144 | [0,18] | 142151/262144 |
| long 3 | [103440,206883] | 9m-1737335 | 1048576 | [0,20] | 806375/1048576 |

The corresponding roots are 9143/9, 9143/9, 60227/5, 240445/3 and
1737335/9. The least representatives are 5567, 13759, 2215, 254911 and
659071. For example, on the original source,

    9*5567-9143=5*8192,
    -656 <= 9m-9143 <= 7831.

Thus the original rational stress source is excluded by a thirteen-row
ordinary-context certificate whose nonvanishing is arithmetic. On the third
source R=2215 lies **below** the allowed interval, rather than above its
upper endpoint; the lower mass bound matters.

### Exact limit — proved, not a universal impossibility theorem

If an integer n in [l,h] belongs to the same local residue class, no such
guard can succeed: F(n) is a multiple of M of absolute value less than M,
so F(n)=0, contradicting the noninteger-root condition. More generally, a
polynomial certificate valid on an entire locally ordinary class cannot
exclude an actual integer member of that class lying in its real domain.
This says nothing against adding further same-source constraints.

Consequently a classification of all nonvanishing mechanisms into
positivity and primitivity is false. The compatible-lift obstruction remains. They do not by themselves move from local exclusion to a
uniform ordinary-cycle theorem.

## Fractional-position refinement

[[theory/g0_cycles/L2983_fractional_position_depth_mass/_index|L2983 supplies the binned positive closed-source interval]].

Root at its actual minimum. The retained four-label form is exactly

    F=-x_(-3)+x_(-2)-x_(-1)+x_3=(m+65c)/24.

Its native local rows give 2^6|F at c=1. The coefficient denominator is
24=2^3*3. The necessary root precisions are (9,1), whose divisor window
is [-2,9]. The actual label support also uses phase -3, so the **full paid
window is [-3,9]**. Thus positivity and m<1471 would give a strict certificate.

The J=1 upper bound is 1886.210170..., and the corresponding normalized
endpoint bound is 1.270319..., so that bound really fails. The bin repair
gives:

| J | minimum lower bound | minimum upper bound | (upper+65)/(24*64) |
| --- | --- | --- | --- |
| 4 | 1289.269070... | 1534.776058... | 1.041520... |
| 8 | 1358.853707... | 1483.356045... | 1.008044... |
| 16 | 1400.759264... | 1464.272246... | 0.995619... |
| 32 | 1418.491889... | 1451.035364... | 0.987002... |
| 64 | 1429.086590... | 1446.125854... | 0.983805... |

The displayed decimals are not acceptance tests; the exact rational
inequalities are in the freshly generated refinement report. J=16 closes this finite
height gap with a twelve-row two-sided context.

## Mixed-prime finite certificates

Using the unrefined mass interval, the retained balanced forms
already have endpoint bounds below one on the modified and third 306-state
sources, respectively 0.025706... and 0.031166.... An exact check of all
117370 pairs on each of the three 485-row shortcut words gives zero paid
mixed-prime affine pair certificates on the original and modified words,
but sixty on the third; its best endpoint bound is 0.026121....

The two long forms also pay against the unrefined mass interval:

    long 1: x_11-2x_13+x_(-552), endpoint bound 0.6409779597...;
    long 3: x_4-x_5-x_(-50)+x_(-3), endpoint bound 0.4215899587....

Their actual windows and two-prime denominator charges are recomputed in
the freshly generated affine-context report. These are full finite source exclusions from independent
bounds, rather than comparisons only at the rational source value. A
uniform choice of these forms remains unproved.
