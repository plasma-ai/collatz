---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset10/word
title: A rotating word with two programmable jumps
desc: |
  A marked digit selects one of three operations. Preceding digits set
  the jump length. Two missing increments and one extra increment
  repair the failed second test.
tags: []
sources: []
created: 2026-12-17T20:40:35Z
updated: 2026-12-17T20:40:35Z
---

# A rotating word with two programmable jumps

***

These are local rules for the
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows|three-operation compiler]].
The jump lengths on success are $P,Q$, the jump length on a failed second test
is $2Q-P$, and a neutral visit costs $K$. In particular a cycle can change the
jump count independently of the ratio between short and long jumps.

## Choosing the constants

Choose positive integers $P,Q$ (possibly with a common factor) with $P>10$,
$Q>2P+5$. Put
$$
 z=Q-P,\qquad K=2PQz,\qquad S=5^z-1,\qquad R=5^K-1,\qquad t=26,\qquad B=5^Q+5^P.
$$
Any larger multiple of $2PQz$ also works for $K$. Take arbitrarily large $D,W$ with
$$
 D\equiv 2Q-P+\lfloor K/2\rfloor \pmod K,\qquad
 B+1/100<t\beta=t\frac R S\left(\frac{5^D}{t^W}-1\right)< B+1/50.
$$
Indeed $\log_5 t$ is irrational, so the multiples of $\log_5t$ are dense modulo
$K$. The open interval for $D-W\log_5 t$ here has positive length. For density,
pigeonhole among sufficiently many multiples modulo $K$ gives a positive
multiple at a nonzero distance less than any prescribed $\epsilon$ from zero on
the circle. Its successive multiples up to one turn form an $\epsilon$-net in
one of the two directions. Translating the net proves density even after
omitting any finite prefix. One can therefore take $W$ arbitrarily large and
choose $D$ in its prescribed class. All constants can be found by integer
search. The density
$$
 \rho=\frac{W+(P+Q)/(2K)}D-\frac1K
$$
lies strictly between $0.48$ and $0.50$ for large choices. Indeed $W/D$ tends to
$\log_{26}5$, between $0.49$ and $0.50$ by $26^{49}<5^{100}<26^{50}$, and
$K>100$.

Fix a positive multiplier $w\equiv-1\bmod25$, $w\equiv1\bmod t^W$. The data are
$n=w5^u t^v$, and $u$ will be a multiple of $\operatorname{ord}_{t^W}(5)$ at a
failed second test. Take a cyclic word $V$ of $m$ digits, all 0 or 1, with
$K\mid m$. Put
$$
 M=5^m-1,\qquad h=M/R.
$$
At a marked visit orient $V$ with the current digit first, in low-to-high order,
and let $q=V+h$. Thus a mark is placed in a whole column of period $K$. At
unmarked visits rotate this word, marks included. In all cases store $X=Mn+q$.

## Operations

The register takes these actions on legal inputs, apart from the exact stop
specified below.

| $X\bmod5$ | Operation | New $X$ |
|---|---|---|
| 0 | H | $X/5$ |
| 1 | C | $X+M+M(t-1)\lfloor X/M\rfloor$ |
| 2 | J | $X+h(5^P-1)+hS\lfloor\beta X/M\rfloor$ |

Require $u>0$ on ordinary digit rotations. Then H rotates 0, while C followed by
H rotates 1 and multiplies $n$ by $t$ before rotation. Each rotation divides $n$
by five. In particular a neutral marked visit at a zero of the underlying word
performs C followed by H, with the next marked visit $K$ digits later. An
unmarked 1 is another C followed by H, so the background count of 1s contributes
to $v$ on all routes.

Prescribe J at a marked 1. The next digit is always zero. The preceding $Q+4$
digits are zero with the following exceptions.

* For a short jump allow one pulse at distance $Q$ before J. At a second test
  require a 1 at distance 2 **after** J as well.
* For a long jump put 1s at distances $z,z-2$ before J.
* For an exact stop put a 1 at distance $Q-1$ before J.

At a marked visit $q/M$ is the backwards repeating base-five fraction. Thus
$$
 q/M=\alpha+\epsilon,\qquad
 0\le\epsilon\le 5^{-Q-4}/2,\qquad
 \alpha\in\{0,5^{-Q},t5^{-z},5^{-Q+1}\}
$$
where the first two choices are for a short jump. For a normal J take $v\ge W$
and $u\ge2$. The quantity $\beta n$ is an integer since $S\mid R$. The control
part $\lfloor \beta q/M\rfloor$ is 0 at a short jump or $5^P$ at a long jump.
For the latter use $B5^{-z}=5^P+5^{P-z}$ and $z>P+5$. Consequently the J step
changes the data to $5^D n/t^W$ and replaces $h$ by $5^P h$ or $5^Q h$. It
consumes no digit itself. The bare 1 of the current site now takes C and H. The
next marked visit occurs after precisely $P$ or $Q$ rotations.

## Switches

**First test.** Request a neutral marked visit with the short-jump field,
including zero just after it, and $v\ge W$ if $u=0$. If $u>0$ this is an
ordinary neutral. If $u=0$ then $n\equiv-1\bmod25$, so $X\equiv2\bmod25$. J
takes the short jump exactly as above. The resulting bare digit is 0 and H is
legal because the boost supplies $D$ powers of five.

**Second test.** Request a short J at $u\ge2$. If $v\ge W$ it succeeds as usual.
On $v=1$ require $u$ a multiple of $\operatorname{ord}_{t^W}(5)$. Then
$n=t^W r+t$ for a positive integer $r$. The integer inside the jump is
$$
 \lfloor\beta X/M\rfloor = \frac R S (5^D-t^W)r+B,
$$
since $0<t\beta-B<1/50$ and the short field gives $\beta q/M<.04$. The new data
are $5^D r$ with a surplus of $tM$, and the mark moves to $2Q-P$ by
$5^P+SB=5^{2Q-P}$. The bare 1 with the surplus reads 0. H rotates the 1, and
leaves surplus $5M$. The next digit is 0 and the following one is 1. Two further
H steps rotate them and cancel the surplus completely. To see the cancellations,
a unit low digit would normally add $M$ before division by five. A surplus $26M$
thus leaves $(26-1)M/5=5M$, the zero digit leaves $M$, and the next unit digit
consumes exactly that $M$. This skips the two pulses C at positions 0 and 2.

Require that up to distance $D$ all new marked sites be neutral, that the site
at distance $D$ be an unmarked 0, and that there be exactly $W-2$ pulses C
strictly between 2 and $D$. Equivalently, the number of background 1s in $[0,D)$
plus the number of marked sites in $(0,D)$ on this route must be $W$. The first
$D$ rotations are funded by the boost $5^D$. At distance $D$ the data are
$$
 n_* = t^{W-2} r = (n-t)/t^2\equiv -1\pmod5.
$$
Indeed $5^2\mid n$ and $t\equiv1\bmod5$. The empty unmarked digit therefore
reads 1. The C step changes $n_*$ to $tn_*+1=n/t$, leaving the intended digit 0
ready for H. This erases the discrepancy exactly. The two omissions followed by
one extra C cause a net loss of one unit of $v$ on this branch compared to the
ordinary count.

An arrival with $v=1$ can use a final long J with $v=W$ and no additional marked
neutral or unmarked pulse in its $Q$ rotations except for its own bare 1. This
is why a short J can accept a preceding pulse at distance $Q$.

## Accounting

For a path between marked visits of length $L$ rotations with $j$ jumps, $N$
neutral marked visits and $F$ background 1s in the half-open interval of those
rotations, the changes are
$$
 \Delta u=Dj-L,\qquad \Delta v=F+N-Wj-e.
$$
Here $e$ counts failed second tests. A jump from a failed first test receives no
neutral credit at its departure. A jump from a failed second test counts as one
jump of length $2Q-P$ and obeys the same formulas after the correction. In
particular, setting $\kappa=\rho+1/K$ gives
$$
 \Delta(v+\kappa u)=F-\rho L-e+\frac1K\sum_{\text{jumps}}((P+Q)/2-k_i),
$$
where $k_i$ denotes the corresponding jump length. This also holds on ordinary
prefixes ending at marked visits. A neutral marked visit and any intermediate
unmarked pulse are governed solely by the low digit. No spacing restriction on
background pulses is needed except at the stated fields and on the branch
waiting for repair.

## Exact stop and depth conditions

Designate a single marked stop field as above, reached with $v\ge W$ and
$u\ge2$, and let $f=\beta q_h/M$ at that orientation. We have $.19<f<.20$. For
the stop use $\beta 5^{1-Q}$ with the field error at most $\beta 5^{-Q-4}/2$.
Ordinary short fields contribute less than $.04$. The second switch adds less
than $.02$ to that fraction. At a long jump the excess over $5^P$ is bounded by
$5^{P-z}+.02\cdot5^{-z}/t+\beta5^{-Q-4}/2$. Thus the ordinary fractional parts
at J, including both switches, are in $[0,.07)$. All J inputs including halt are
$2\bmod25$.

Choose an integer scale $U$ clearing denominators and put
$$
 b_J=UM/\beta,\qquad \delta_J=(1-f)b_J,\qquad
 b_C=UM,\qquad \delta_C=b_C/100,\qquad k=51UM/100.
$$
In either active row the ceiling in the compiler is exactly one more than the
indicated floor. For J the depth $b_J\lceil(UX+\delta_J)/b_J\rceil-UX-\delta_J$
lies in $(0,k)$ except that it is 0 precisely at the stop. The digits of $q$ are
always in $\{0,1,2\}$, with 2 possible only in a single column of period $K$.
Hence $0\le q/M\le 1/4+1/(5(1-5^{-K}))<.46$. The C depth lies in
$(.53 UM,.99 UM]\subset(k,2k)$, as required. The compiler ratio for J as the
narrow operation is $(1-2)/(0-2)=3\bmod5$.

[[theory/models_computation/L14001_small_universal_maps/evidence/_index|The local check]]
uses smaller constants with the necessary floor inequalities checked directly.
It exercises the two ordinary jumps, both outcomes of the first test and all
37,631 rotations of a second-test repair. The placements in this example are
separate tests. They do not constitute a universal program.
