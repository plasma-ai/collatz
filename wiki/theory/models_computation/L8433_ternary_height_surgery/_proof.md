---
name: theory/models_computation/L8433_ternary_height_surgery/_proof
desc: "Three carry identities, exact peak decompositions, and a forced unit residue establish the conditional strict caps."
tags: []
sources: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8433_ternary_height_surgery/_proof

In each rule the input and output words have equal length and odd
count. Their carries, with the output last, are respectively

    (5,11,14;10), (319,454,682;485), (1805,2471,3098;2458).

The first three sum to three times the fourth. Hence equal means
propagate at each rule and at common letters. Over the assumed
complete schedule,
[[theory/models_computation/L8432_cyclic_mean_integrality/_index|L8432 pays the denominator 3]]
and all native parities without changing q. Positive formal maps
preserve positivity. Boundary means of three distinct source phases
are strictly below M. For each rule write a,b,c for the entrances
on its inputs in the displayed order and y=(a+b+c)/3.

## Four-letter rule

The only interior local peak is at clock 3. Actual source rows
A=(9a+5q)/4, B=(3b+q)/2 and C=c give

    y_3 = A/6+B/4+3C/8+11q/12
        <= 19M/24+11q/12 < M

under M>22q/5. The other interior rows halve or rise toward this
peak; the last step halves to the next boundary mean.

## Rule whose inputs have no 00

Actual source rows at clocks 5,5,7 are

    P=(81a+85q)/32, Q=(81b+130q)/32, R=(243c+682q)/128.

The output's interior local peaks are

    y_1=16(P+Q)/81+64R/243-542q/243,
    y_4=2(P+Q)/9+8R/27-34q/27,
    y_6=(P+Q)/6+2R/9-4q/9.

Their positive coefficients sum to 160/243, 20/27 and 5/9,
respectively. Since q>0, each is strictly below M without any
size guard. The remaining interior rows are halves or increase
toward a displayed peak or the exit mean.

## Rule whose inputs avoid both 00 and 111

Use actual rows P=(9a+5q)/4, Q=(3b+q)/2 and R=(9c+10q)/8,
at clocks 2,1,3. The interior local peaks satisfy

    y_3=P/6+Q/4+R/3+q/2,
    y_5=P/8+3Q/16+R/4+7q/8,
    y_9=27P/128+81Q/256+27R/64+493q/128.

The first two are strictly below M when M>2q. The last is at
most 243M/256+493q/128, so M>986q/13 pays every peak. As above,
halvings and increasing odd runs account for all other interior rows.

For q=1, occurrence of the first input U=1101010101 forces

    3^6 a+1805 = 0 mod 1024, hence a=683 mod 1024.

This follows from the actual integer source endpoint, and does not
choose a fresh lift. Positive ordinary a is at least 683, so its
source row P is at least 1538. Thus this rule's unit guard is paid.
The other inputs require b=897 and c=854 modulo 1024, but no
independent assembly of these classes is asserted.

## Complete unit consequence

For a nonterminal ordinary positive unit cycle its minimum m is odd
and at least 3. An odd predecessor of m would be (2m-1)/3<m,
which is impossible; its predecessor is therefore 2m. Hence M>=6,
paying the first rule's guard. The third rule's guard is paid at
its own occurrence, and the second has none. Every output boundary
is at least m>=3, so the positive integer output cannot be terminal.
All intermediate heights and the complete cyclic boundary are now
accounted for, conditional on the supplied schedule.

The literal unit input is used twice: m>=3 excludes a terminal
output, and a positive integer in the forced residue class has
a>=683. Neither inference applies to an arbitrary rational unit
source. Offset-scaled cycles must keep q in their height guards.
