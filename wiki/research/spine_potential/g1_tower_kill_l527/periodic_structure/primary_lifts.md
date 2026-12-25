---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts
desc: |
  Controlled-denominator height, primary-only selection, and a distinct-factor repair with an unresolved joint valuation and size condition.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts

***

The target remains
[[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|positive integer unit-toll cycles at unbounded depth for every fixed valuation floor]].
The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/coupled_selection|complete sufficient sketch]]
separates arithmetic admission from the full return. Neither is settled by
a polynomial identity or an admissible rational periodic point.

## The extended coefficient reduction

Use $Q=q^d>A=2^h$, $B=Q-A$, $x=2^e$, $H=2^\eta x^2$,
$T=x+\epsilon$, $k=v_q(T)$ and $M=q^{du-k}$, with
$s,\epsilon\in\{-1,1\}$ and $\eta\in\{0,1\}$. Put

$$F_c=cx^2-sx+s\epsilon,\qquad R_u=A^uH/Q^u.$$

[[theory/g1_tower/L10785_parity_repunit_interface/_index|L10785 supplies the exact seed and coefficient endpoint]]:

$$W(u)=\frac{(H-1)(1+AH/Q)}{Tx^2|R_u^2-1|}
       +\frac{sx-s\epsilon}{x^2}.$$

In addition to the signed clock and $c\le W(u)$, admission requires
$M\mid F_c$, $cT-s>0$, $v_2(cT-s)=\eta$ and $cT\equiv s\pmod B$.
These give an integer seed and the partner's starting bank
$n=(cT-s)/(2^\eta B)$. Its complete return is still required.

For $q=3$ and $d\ge\max(256,2h)$,
[[theory/g1_tower/L10786_extended_repunit_clock_selection/_index|L10786 extends the complete one-coefficient reduction to either factor and either excess parity]].
It gives $e\ge256$, $u>d^2$, $du<5e$ and
$W(u)<9721x(5e)^{14}$. Across the complete fixed-parameter clock interval,
only the first least positive coefficient can be admitted; its prime
divisibility determines the terminal cutoff. Size gives a native suffix or
negative prefix. The coefficient need not be a three-unit when $k=0$.
Every admitted terminal length still requires the actual decoder. The
numerical logarithm cap is not asserted for five.

## What a primary-only lift supplies

In the native sign, let $q$ be odd, $q\nmid x$, and suppose
$cx^2\equiv x-\epsilon\pmod{q^m}$. Write $y=x^{-1}$ in that ring.
Then $y^2=\epsilon(y-c)$, so direct substitution gives

$$y^2+y^4=2(\epsilon-c)y+c^2-2\epsilon c\pmod{q^m}.$$

Consequently a new coefficient with
$q^m\mid c'x^4-x^2-1$ obeys

$$x(c'-c^2+2\epsilon c)=2(\epsilon-c)\pmod{q^m}.$$

This identity transfers old digits only. At a larger precision $q^{m'}$,
the class $c'=x^{-2}+x^{-4}$ is fixed by $x$ alone. The old coefficient
does not select the new high digits. In the preferred case $e\ge2$ and
even $c$, the integer on the left minus the right has exact binary
valuation one. It is nonzero, hence

$$|c'-c^2+2\epsilon c|
 \ge \frac{q^m-2|\epsilon-c|}{x}.$$

This removes an interval around a proposed lift; it supplies no small
representative. The finite modular test uses $q=3,5$, $2\le e\le59$,
$2\le m\le39$ and the preferred factor, for 4408 exact cases.

The possible intermediate is a positive rational multiplier:

$$D F'=G F_c^2,\qquad
F'=c'x^4-sx^2+s\rho,\qquad q\nmid D.$$

[[theory/g1_tower/L10787_controlled_denominator_lift_height/_index|L10787 gives the denominator-dependent height obstruction]].
With the old bit condition, $x\ge64$ and $1\le D\le x/64$,

$$c'\ge\frac{x^3}{1152D^3}.$$

Any native large-depth admission at new exponent $2e$ therefore requires

$$D^3>\frac{x}{1152\cdot9721(10e)^{14}},$$

unless $D>x/64$ already. Fixed, polynomial-in-$e$ and $2^{o(e)}$
denominators fail eventually. Exponential denominators remain outside
this exclusion. The old bit is essential: the negative-sign identity
with $c=D=1$, $\epsilon=\rho=-1$ has
$G=2x^2-2x+1$ and $c'=2x^2+2x+3$; its old bit is $e$.
It is a polynomial counterexample to dropping the hypothesis, not a cycle.

Write $F_c=q^aC$, $q\nmid C$. The least reduced denominator is
$J=F_c^2/\gcd(F_c^2,F')$. A $q$-free denominator exists exactly when
$v_q(F')\ge2a$, and then $J\mid C^2$. Choosing $D=C^2$ is just the
primary-only requirement. It is not a construction of a small new
coefficient. Intermediate divisors above the height threshold are an open
possibility. The same bound forces either $C^2>x/64$ or
$C^6>x/(1152\cdot9721(10e)^{14})$ for a successful native transfer.

The required precision must be recomputed from the new clock. In the
preferred three-map interface, doubling $e$ at fixed $d,h$ and taking
$u'=2u$ preserves $k$, so $m=du-k$ becomes $2m+k$, not $2m$.
The available valuation is exactly $v_q(G)+2v_q(F_c)$ for $q\nmid D$.
Changing depth or length changes the requirement as well.

## Exact dual equation and control tests

The selection core for either sign is equivalently

$$cx^2-q^n g=s(x-\epsilon),\qquad
g\equiv s(\epsilon-x)q^{-n}\pmod{x^2}.$$

Solutions translate together by $(c,g)\mapsto(c+q^n,g+x^2)$.
The size interval for $c$ translates exactly to an interval for $g$.
Both cofactors vary, so no fixed-support finiteness theorem is consumed.

The clock-directed test uses 120-digit logarithms to propose convergents
and intermediate convergents $E/u$ of $\log_2(q^d/2)$, with $h=1$,
$1\le d\le12$, $u\le2048$, and $E\ge2$. It checks every proposed clock
with integer inequalities, both factors, and every coefficient lift below
the exact $W$. Completeness of real continued-fraction computation is not
a premise; the claimed domain is this deterministic proposal calculation.

| System | Factor choices at exact clocks | Least coefficients failing size | Complete control representations |
| --- | ---: | ---: | ---: |
| Native three | 260 | 260 | 0 |
| Negative three | 138 | 136 | 2 |
| Natural five | 108 | 106 | 2 |

The native set has 468 proposals and 130 exact clocks. Its smallest $c/W$
is $395707/219775>1$, at $d=1,e=1,u=5,\eta=1,\epsilon=-1$.
Negative three replays $(3,3)$ at $Q=9$ from bank one in two
representations. Five replays $(1,4,1,4)$ from bank one and
$(1,1,5,1,1,5)$ from bank 13. Every admitted control has every edge
and its natural-unit banks checked.

The even-excess controls have $F_c=27,9,125$, all pure prime powers.
Their exponent-doubling tests recompute clocks at depths $d,d+1,2d$.
The nonempty new clocks give negative-three coefficients 592 and 106
against $W=1714/493$, and five coefficient 18982 against
$W=152543822/2208621$. Each fails both size and bank congruence;
the other proposed higher-depth intervals are empty. These controls
exercise the actual new clock and bit, but no beneficial coprime
cancellation, since their reduced denominator is one. There is no
native admitted seed hidden in this test.

These finite failures are not a tail theorem or a distribution law.
They do not prove the target or its negation.

## Distinct factors and the remaining joint selection

[[theory/g1_tower/L10788_distinct_repunit_product/_index|L10788 replaces square preservation by an exact product of different quadratics]].
Choose integers $a\ge1,j$ and put

$$b=(2x+1)a-(s+1)(x+1)+jx^2,\qquad
c=ab-2sa+s+1+sj(1-x).$$

For $b,c>0$, the positive factors
$P_+=ax^2-sx+s$, $P_-=bx^2-sx-s$ satisfy

$$P_+P_-=cx^4-sx^2-1,\qquad
P_--(2x+1)P_+=R_j,$$

$$R_j=jx^4-(s+1)x^3+(s-1)x^2-2sx-2s.$$

Their exact primary valuations add, but the lesser is at most $v_q(R_j)$
when $R_j\ne0$. The native central choice $j=-1,a=x/2+1$ has
$c=x^2/4-2$, the correct new height scale, yet fails primary precision
for all $e\ge4$, in both the three and five tests. The negative-three
central analogue also fails. The repair $j=-2,a=x+2,b=3x$ really gives
a common three-primary factor at $e=5$, with both valuations two.
Nevertheless $3^{v_3(R_{-2})}\le27e^2$ makes this displayed family
fail all new clocks for $e\ge22$. These are full tails for the stated
families, not a theorem about general changing $a,j$.

The exact surviving native selection is

$$a\equiv(x-1)x^{-2}\pmod{3^r},\qquad
b\equiv(x+1)x^{-2}\pmod{3^t},\qquad
b=(2x+1)a-2(x+1)+jx^2.$$

Writing $\ell=\min(r,t)$ gives the necessary coupled congruence

$$j\equiv2(x^3+x+1)x^{-4}\pmod{3^\ell}.$$

The actual valuation sum must cover the new modulus, not merely an
independently assigned $r+t$. Also $b,c>0$, the new exact bit, $c\le W$,
and the bank class must hold together. The next test is whether the
allowed integer interval for $a,j$ can meet these conditions at useful
precision. Merely changing a residue period does not select that interval.
This general coupled selection is unknown here.

## Sketch standing and continuation

Exact closure, the seed parametrization, the coefficient reduction and the
scoped lift obstructions are held at author standing. **GAP 1** is joint
arithmetic selection at unbounded depth for every fixed floor. Distinct
factors escape the repeated-square height obstruction, but their two
explicit central families lose primary precision. Changing coupled
parameters is the concrete remaining repair. Intermediate divisors of the
old coprime square above the lower threshold are another unproved selector.

**GAP 2** remains the full deterministic partner: all valuations at least
$h$, the required total excess, and the exact final bank. A first drop,
an arithmetic endpoint or a cyclic CRT residue pair does not give it.
**GAP 0**, outside this sufficient subclass, is still the whole closure
divisor; proper-factor cancellation alone leaves its residual unpaid.

Joint solutions to GAP 1 and GAP 2 would give L10771 and the conditional
consequences for L3789 through L8489 and for L8833 and L8843 through
[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]]
(tier 0). No converse or strict-weakness claim is proved. The original
all-floor target, even unbounded depth at floor one, remains open. A
single positive integer seed is constructed only after the exact
arithmetic filters, and a cycle only after full return. Different cycles
may have different sources.

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|evidence entry point]]
retains the exact identity, denominator, clock, control and distinct-factor
checks. L10786--L10788 are author-recorded tier 0. Neither finite absence
nor these restricted obstructions settles the supplier.
