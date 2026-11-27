---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/finite_tests
desc: Exact finite controls delimit return, word-membership and cofinal-center claims without asserting an infinite realization.
tags: []
sources: []
created: 2026-10-28T12:50:00Z
updated: 2026-10-28T12:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/finite_tests

***

All domains below are replayed by [evidence/main.py](evidence/main.py).
Integers, rational numbers and rational logarithm enclosures decide the checks;
displayed logarithms are diagnostics. The three exact cycle edge lists and
three alignment witnesses are retained as inputs, not cached success reports.

## Floor cycles and restored words

| Edges | Total N | Total S | Minimum D | Minimum K | Maximum log2 bank |
| --- | --- | --- | --- | --- | --- |
| 7 | 1539 | 971 | 99 | 183 | 116.558 |
| 94 | 24727 | 15601 | 5 | 235 | 868.587 |
| 91 | 24727 | 15601 | 4 | 241 | 979.528 |

Each edge is reconstructed from the input start bank and (D,K), by
`m_next=ceil(3^D m/2^K)` and `C=2^K m_next-3^D m`. The program checks
unit-six conditions, every exact floor, return, positive telescoping and
`Lambda^10 1080^10 S^133>1`, a rational weakening of L3803's lower bound.
All three cycles are simple; none is an infinite ladder through a fixed bank.
The 94- and 91-edge controls have no bank other than one below 2^32.

The complete L3804 decoder tests all allowed ternary restorations. The
seven-edge transition counts are [0,0,0,0,0,8,0]; every supplied cycle has
an empty edge. The shared first edge (328,275) of the two larger cycles
has restored z=197,198,199,200, all to z_prime=14 with terminal depth 12
and ternary phase 2. Raw-bank rejection alone would miss this structure.
Regular and burst words through eight edges, two-even-letter words, the
seed-seven path and the unit cycle admit their original phases.

The pumping family in the approach is tested at t=0,1,2,8,64,1024.
Its unbounded low-bank gaps refute the arbitrary-cycle structural input;
the proof for all t is the displayed exact concatenation.

## Return precision and bank-ratio charge

Rational series bounds for ln(2),ln(3) certify every one-sided gap
`ceil(S log2(3))-S log2(3)` for 1<=S<=10^6. The last record is
(N,S)=(301994,190537). Both cycle totals (1539,971) and (24727,15601)
appear in this record list, which includes one-sided semiconvergents.
The rational lower bound on return deficits in this finite range is
approximately 2^(-24.886). It is not an asymptotic irrationality measure.
The same enclosure helper certifies 1.18<c_star<1.19 exactly.

For all pairs i<j through n=8,16,32,64, define
`H_ij=max(m_i,m_j)/gcd(m_i,m_j)`. In regular words the smallest displayed
ratio `max(1,log2 H_ij)*log2 N_j/(.049 min K)` is approximately
735,1908,5542,12745; in burst words it is 1127,2536,5724,12917.
Integer bit-length lower bounds independently certify that each tested
ratio exceeds one. These domains do not prove a universal height barrier.

L3805's price is independently replayed for all prefix/endpoint pairs through
8 and 16 in regular, burst and two-even-letter families: 516 pairs in total.
The programs clear both global denominators and the complete gcd, retain all
ternary phases and replay every ordinary shortcut letter. The smallest J/N
in the six domains lies between 2.408 and 2.740.

## One-source convergent selection

All selection tests use the unchanged M=1 edge list in
`separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json` under
the joint-clock approach. They test every prefix cut and both main-case axes:
(s>=0,w=z=0) and (s=z=0,w>=0). The threshold is
`W<2^floor(.99 N)`. This is an axis search, not the complete multivariable
cover, and the strict integer threshold is not claimed equivalent to every
real-valued .01-saving condition.

| j | N | Convergents visited | Necessary next-quotient screen passes | Cheap centers |
| --- | --- | --- | --- | --- |
| 8 | 223 | 99,077 | 666 | 0 |
| 16 | 490 | 1,088,147 | 948 | 0 |
| 32 | 1058 | 8,957,471 | 77 | 0 |

The least full J/N among screen survivors is approximately 1.080,1.451,1.506.
These values are not claimed to minimize over other valuations or failed
screen cases. Source-price and denominator-price screens use necessary lower
bounds before a cell is omitted.

Three retained exact witnesses show why gamma cannot be dropped. The program
reconstructs each center from the original history and checks
`pre_W^100<2^(99N)` but `W>2^N`, where pre_W uses d in place of H(u/d).
At j=8,e=0,s=156,w=z=0 the next quotient is 18641 and Q=-29347.
The apparent price is about .940868N; full price is 1.131927N.
The three omitted alignment charges are approximately 42.606,252.680,551.654
bits. The input integers, rather than these rounded diagnostics, carry the
counterexamples.

The proper-content search uses endpoint 8 and the same two axes, testing
g=m_e,1,gcd(m_e,m_j),gcd(m_e,t), t=5,19,25,95. This exhausts all divisors
of m_5=475 but only selected divisors at other cuts. No cheap center is found.
The separate formula box checks 1440 primitive pairs, including 480 with
positive ternary denominator exponent. One screened g=95,h=5 candidate has
J/N about 1.078934 versus 1.079901 for full content; the difference supplies
no asymptotic progress. The missing joint cofinal-selection theorem remains
explicit in the approach.
