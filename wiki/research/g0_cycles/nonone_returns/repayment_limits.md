---
name: research/g0_cycles/nonone_returns/repayment_limits
desc: "Exact failed clock repairs, actual-source negative exit, stationary-chart classification and a primitive-rank warning."
tags: []
sources: []
created: 2026-10-28T00:32:22Z
updated: 2026-10-28T00:32:22Z
---

# research/g0_cycles/nonone_returns/repayment_limits

***

These author-derived failures constrain particular repairs of the
[[research/g0_cycles/nonone_returns/_index|ordinary cyclic selector]].
None is a closed ordinary counterexample to that selector. Their exact
witnesses and finite tests are reconstructed by the local research evidence.

## Virtual convergence can leave an unpaid clock

Write $H_h=(h,-1,1)$ and $U=(1,0,3)$ in slope class seventeen.
Whole-suffix affine decoding gives $H_h\to U$ on source $1^r$ for

$$
(h,r)=(1,4),(2,1),(3,3),(4,2),
$$

with respective target words 1111121252111, 3111, 2121512111,
and 2512111. The same repair is false at $h=7$ for every $r$.
Evaluate at the source-one fixed point $w=1/5$. The starting target
$2191/15$ first reaches $U(1/5)=49/5$ with word

$$
(2,2,2,1,2,3,2,2,2,1,1,1,1,1,3,2,5,2,1,1,1),
$$

whose counts are $(21,38)$. It then cycles with word 311. A genuine
affine return over $1^r$ would require target odd count $3r+1$.
Every visit to $49/5$ instead has count $21+3t$, divisible by three.
No earlier visit occurs, as direct iteration of this displayed word
checks. Prescribed positive exponents with the same odd-denominator
endpoints must be native: an excessive exponent introduces a dyadic
denominator that cannot subsequently disappear. An insufficient exponent
gives an even value, so the next positive exponent introduces that
denominator, or the terminal value is even. Thus another
positive exponent word cannot evade this fixed-point obstruction.

Equivalently, the source-one invariant $J=3h+5j$ becomes 7 on the
virtual cycle, whereas $U$ has $J=3$. Convergence to the correct
cycle does not repay the counts. The analogous all-one failure for
$Z_1=(0,-2,0)$ is proved with
[[theory/g0_cycles/L8611_dual_zero_run_return/_index|the dual zero-run return]]:
$17/45$ reaches $49/5$ with word 51112111 and counts $(8,13)$;
later visits miss four divisions forever.

## The actual source unit changes a negative virtual exit

At the source-two fixed point $w=-5/17$, the virtual value of $H_h$
is $1-(5/3)2^h$. For $h=4$, the exact target word 23212 over one
source two gives $Y=17w$. A following zero makes that formal endpoint
even and requires further absorption, exactly as the dual zero-run
return describes.

At $h=7$, the virtual value $-637/3$ reaches $-7$ in fourteen
steps and 27 divisions. Appending its virtual 212 period would give
seventeen steps and 32 divisions. But after four actual source twos
followed by source one, the boundary is $w=13+32u$, and that word's
formal endpoint is

$$
(17w-5)/2=4(27+68u),
$$

which is even. The actual last exponent is four rather than two, with
native word 22211212214313214 and endpoint $(17w-5)/8$.
This reaches chart $(-3,0,-5/8)$: the ternary debt is paid, while a
negative dyadic phase and fractional intercept remain.

One actual ordinary realization starts at $U$ and follows
$02^4 0^{10}$ to $H_7$, then $2^4 11201$. Use the canonical
integer cylinder of that complete finite source word. The initial
target prefix is $16111\mid1^{12}\mid1^6 3\mid v_{911}\mid2$,
where $v_{911}$ is the finite native path from 911 to one. The evidence
checks this entire ordinary source and target, not just the negative
virtual orbit. The negative cycle through $-7$ is the control through
$-5$; it has not been excluded.

## A stationary centered replacement cannot be strict

Consider one constant chart $Y=pw+1$, with source zero mapped to
target 22, source two mapped to a word of counts $(4,6)$, and source
11 returning the same chart with counts $(6,10)$. The source-two
equation forces

$$
p=(\rho(v)+17)/5.
$$

The source-11 offset is 59, so its integer target numerator makes
$59p$ integral. Since $p$ has denominator dividing five, $p$ must
be integral. Among the ten positive compositions of six into four
parts, exactly

$$
(v,p)=(1122,18),(2112,24),(2211,32)
$$

meet that condition. Their source-one outputs are respectively 122,
212 and 221, with source-11 outputs the corresponding repeats.
They are the original source chart and the one or two preceding
exponent-two cuts. None gives an exponent greater than two or a strict
block loss. This classification is confined to one stationary chart
with these count-matched loops; variable phases, intercepts and periods
are not covered by it.

## Eventual periodicity does not control original primitive rank

Take the positive rational source label word $0^2 2^5 11$, with
$(K,A)=(30,48)$, offset $D$, and

$$
w=D/(2^{48}-3^{30}),\qquad Y_0=34w+3.
$$

Native iteration of this literal target has preperiod 66 and primitive
period counts $(150,240)$, with 45 exponents above one. The source
word is primitive. Its original excess is 18; the target's is 90.
The earliest repeated-value test reconstructs the complete period and
checks these counts. This is a rational counterexample to using
eventual periodicity or lower average block count as a primitive-rank
argument; it is not an ordinary-source counterexample.

In general, a count-matched target over $m$ primitive source laps that
repeats its own primitive word $r$ times has primitive excess $mE/r$.
Descent follows when $r>m$, or when $r=m$ and the block loss is
strict. If $r<m$, no block loss can repair the first coordinate.
The missing ordinary selector currently controls neither $m$ nor $r$.

## Finite complete-numerator tests

The unique positive exponent word with given $(\rho,k,a)$ can be
decoded by repeatedly setting $e_0=v_2(\rho-3^{k-1})$ and removing
that first exponent. Reject a nonpositive difference, an impossible
positive exponent, or a final numerator other than one. Thus these
tests constrain the entire word, not an intermediate carry dictionary.

For $Z_c\to U$ across suffix $Q$ with source data $(K,A,D)$,
the test is

$$
\operatorname{decode}(3\,2^{A-1}+17D,K+2c,A-1).
$$

It finds no closure for $1\le c\le4$ and all source suffixes of
length at most nine. For a $Z_c$ self-return on $P0^c$, where $P$
starts and ends nonzero, the test is

$$
\operatorname{decode}(17D(P),K(P)+2c,A(P)+4c).
$$

It finds no positive-conductor closure for $1\le c\le4$ and
$|P|\le10$, in respectively 38182, 39230, 39353 and 39365
positive-conductor cases. The specialization $P=1^r$ also fails
for $1\le c\le16$, $1\le r\le128$. These are finite failures,
not an all-length barrier.

For comparison, a complete $W\to U$ suffix has decoder
$\operatorname{decode}(3\,2^A-7\,3^K+34D,K+1,A)$.
Its suffixes 2001 and 2002 close exactly, and
[[theory/g0_cycles/L8612_seventeen_mixed_closed_returns/_index|the closed W families]]
show why changing the entry chart can succeed. Failure at one initial
chart cannot be promoted to failure of every ordinary-conditioned
selector.

## Two narrower repairs and their limits

In slope class fourteen put $C=(0,0,1)$, $F=(1,0,3)$,
$G=(1,1,7)$ and $I=(3,0,5)$. The rows

$$
C\xrightarrow{2/1211}F,\quad F\xrightarrow{2/1131}F,
\quad F\xrightarrow{1/1112}G,\quad G\xrightarrow{1/12}I,
$$

$$
I\xrightarrow{1/521}C,\quad C\xrightarrow{1/113}C,
\quad C\xrightarrow{0/22}C
$$

close $0^c2^a1^t$ for $c\ge0,a\ge1,t\ge3$.
An apparent growing ternary phase on that family is therefore an
artifact of particular chosen paths. It gives no necessity theorem
for unbounded phase, and does not solve the hard zero-to-two selection.

A separate ordinary lift rounds $(108w+5)/7$ to the nearest odd
integer, with initial even error in $[-6,6]$. On the guarded first-test
prefixes with $r=1,2,3,4,8,16,32$, actual target evolution aligned
by source odd count leaves that error box within two source blocks.
The exact replayer reconstructs these ordinary cylinders. This refutes
that fixed-error repair, not arbitrary height-dependent intercepts.

The fixtures
$S2=(0,1,0,2,1,2,1,2,2,2,2,2,1,2,2,1,1)$ and
$V7=(1,1,1,2,2,0,1,1,2,2,1,1,2,2,1,2,2)$ keep their
old calibration roles: literal slope-fourteen one-lap closure occurs
at zero-based S2 cuts $2,3,6,7,14$, and at none of the V7 cuts.
V7's rejection by the specific old dictionaries is supplied by their
retained claims; this literal test alone is not an all-power dictionary
test. The
[[theory/g0_cycles/L8610_seventeen_zero_run_descent/_index|slope-seventeen V7 return]]
supplies its separate strict rational target without changing that fact.

## Remaining input

The missing implication is from one **closed ordinary** least source
to complete count and intercept repayment, with original primitive-rank
control. The open-prefix counterexamples, rational period warning and
finite suffix failures do not satisfy that hypothesis. The next mixed
return must retain the actual unit in the high-valuation branches and
the internal cut. Neither a bound on the required phase nor a bound on
the number of laps has been proved. The first tests of this variable
mechanism have not refuted it.
