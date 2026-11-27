---
name: research/g2_original_source_carry/forced_outputs/atlas
title: "Guarded reset extensions and actual exits"
desc: "A forty-seven-state extension of the paid GE graph and exact finite-floor acquisition failures."
tags: []
sources: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:00:00Z
---

# Guarded reset extensions and actual exits

***

For the positive shortcut map T(x)=(3x+1)/2 on odd x and x/2 on
even x, put d(x)=v2(x+1), J9(x)=(x+1)^9/2^(8d(x)), and
D(x)=sup_(h>=0)(3d(T^h x)-2h). A source is paid when its ORIGINAL J9 is smaller.
All clocks and gains in this argument start at the stated positive integers.
Author-recorded proof; no independent verification or whole-target conclusion.

This is the first test of attaching unbounded excursions to G; it is not just
another random correlation sample. Use native x=input,y=source and state
(a,b) with y=ax+b. The root G is (17/36,-95/36). Its GE returns are the two
7-letter paired words above. Additional EXACT paths are:

| Passage | Input word | Source word | Endpoint state |
| --- | --- | --- | --- |
| G to O | 110011 | 101010 | (17/108,-91/108), so y+1=(17/108)(x+1) |
| O to G | 1100000000001110111110 | 0100001111110111000100 | G |
| G to E | 111001000 | 010111101 | (17/4,0), so y=(17/4)x |
| E to G | 001111110110 | 111101000010 | G |

O admits common odd loops and E common even loops. The full paths, either GE
return, and one copy of each self-loop contain exactly47 rational states (the
L11559 excursion is outside this particular47-state set).
The native update is

    a'=a*3^(j-i), b'=(3^j b+j-a'i)/2,

with i=input parity, j=source parity. This retains both coordinates; binary
valuation of the slope stays -2, while actual odd-count defects change.
Repeated visits and every loop keep the original source unchanged.

Start the original input with AA and choose

    m+1=(459(n+1)-312)/1024.

At input14/source6 the pair is at G. It may then follow any guarded infinite
concatenation of the two GE returns and the two displayed excursions, with any
number of common loops at their reset. Every cycle begins with input11, which
also supplies the guard for the initial source's five-odd head. Original J9
payment is the AA inequality, permanently paid at n.

There is a simultaneous positive ordinary cylinder for every finite complete
schedule. Here is the arithmetic, rather than an appeal to separately chosen
endpoints. At G write native x=36k+31,y=17k+12. A closed schedule of length L
has the same odd count O on the two words (the slope has returned to itself),
so maps (P x+C_x)/2^L and (P y+C_y)/2^L with P=3^O. The exact G identity gives

    36(12P+C_y)+95*2^L = 17(31P+C_x).

Choose k modulo2^L to make the source endpoint integral (17P is odd). Reducing
this identity modulo17 forces y_end=12 mod17 and hence integral x_end too.
Integral endpoints force both full binary words. The initial AA prehistory
adds an odd power-of-three congruence on k, compatible by CRT. Sufficiently
large representatives make both originals and every finite intermediate value
positive. This produces finite ordinary realizers, not one positive infinite
realizer. All literal histories of a chosen fixture retain that one original.

On an ENTIRE actual continuation in the47 states, held L11553 gives

    D(T^(6+t)m) <= D(T^(14+t)n)+235,

and transfers divergence and H2, since all slopes are positive and the finite
intercepts are bounded. The inverse comparison has loss241 because alpha=-2.
This is a whole-future consequence, not a bound inferred from a finite graph
trace. It covers unbounded common odd and even run lengths conditionally.

## Actual finite-floor exits

The strengthened finite atlas is not invariant for all ordinary continuations.
All47 states are reachable, and there are42 compatible outgoing edges leaving
it. `boundary.py` constructs six positive THREE-DIVISIBLE original
inputs that are pd with full D9, have the same paid source with full D15, and
satisfy the forward AND entire odd-ancestor J9 floors through their exit.
The odd-ancestor floor is computed with
A(x)=2^v(x+1)/3^v-1, v=v3(x+1), at every displayed input time.

The shortest exact witness is

    n=17482555234451928963250185075879,
    m=7836418801380308002081870068191.

After input A^14 the unchanged pair is at G, at input98/source90. The actual
next words are input11/source00. At input100/source92 the state is

    (a,b)=(17/324,-235/324),

outside the47-state atlas. The entire finite ancestor floor passes, as do
original payment and complete initial D9/15. Other exits are input110 with
source100 or111, input1110 with source0100 or0110, and input1100/source1011,
at input101 or102. Exact originals and values are in the JSON.

Verdict: "pd plus the displayed entire finite ancestor floors retains the
47-state atlas" is FALSE. The witness does not refute retention or a more
flexible envelope under the complete global minimum. It does not prove that
the chosen source fails H2, diverges, converges or never rejoins. Its full-D
value at the origin is known, its whole-class status is not inferred.

Strong repair left live: absorb these outgoing states into an original-conditioned
cost/valuation process, allowing infinitely many real carries and changed
counts, or use a cheaper literal join. A further finite box alone is not the
missing theorem. The acquired GE gain ratio and finite-atlas consumer identify
exactly what an extension must preserve; the exit witness prevents silently
assuming it. Arbitrary-H2 entry outside the initial AA guard is a second gap.

The complete excursion beyond the first exit is charged by L11559. The
47-state assertion excludes those additional states.


The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.
