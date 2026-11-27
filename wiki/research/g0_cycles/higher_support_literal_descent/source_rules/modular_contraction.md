---
name: research/g0_cycles/higher_support_literal_descent/source_rules/modular_contraction
desc: "Full affine congruence transfers every conductor power; independent run contraction permits coprime original totals."
tags: []
sources: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# research/g0_cycles/higher_support_literal_descent/source_rules/modular_contraction

***

This proves [[theory/g0_cycles/L2574_modular_run_contraction/_index|L2574]]
and records the limits of unguarded sampling. It supplies a conditional
constructor in the [[research/g0_cycles/higher_support_literal_descent/source_rules/_index|whole-target sketch]], not arbitrary-source coverage.

## Literal word convention

Let $m>1$ and $b$ be odd integers. The shortcut branches are
$F_0(x)=x/2$ and $F_1(x)=(mx+b)/2$. For a nonempty binary word $z$ of length
$A$ and weight $K\ge1$, define

$$
C(\varnothing)=0,\qquad C(ze)=m^e C(z)+e2^{|z|},\qquad
D_z=2^A-m^K.
$$

The composition in order of application is
$F_z(x)=(m^Kx+bC(z))/2^A$. Its cyclic root is $bC(z)/D_z$.
Every cyclic rotation has the corresponding root formula; its denominator
is odd and its numerator parity is the first bit of that rotation. Thus the
root follows every prescribed branch and returns literally. All phases have
the same reduced denominator

$$q_z=\frac{|D_z|}{\gcd(|D_z|,bC(z))}.$$

They are positive exactly when $bD_z>0$. The odd exponent word records each
one followed by its intervening zeros. Primitive period always means the
period of this actual cyclic word, with repetitions removed.

## Full affine congruence

Let $w$ be a source and $v$ a target, and put $d=|D_v|$. Suppose both
coefficients of $F_w$ and $F_v$ agree modulo $d$ in $\mathbb Z[1/2]$.
Since the target linear coefficient is 1 modulo $d$, this gives

$$
d\mid D_w,\qquad
bC(w)\equiv 2^{A_w-A_v}bC(v)\pmod d.
$$

The power of 2 is a unit, also for a negative exponent. At a prime $p\mid d$,
write $e=v_p(d)$, $f=v_p(D_w)\ge e$, and $t=v_p(bC(v))$. If $t<e$, the
congruence forces $v_p(bC(w))=t$, so the source conductor has exponent
$f-t\ge e-t$, the target conductor exponent. If $t\ge e$, the target
has no $p$ in its denominator. Every target denominator prime divides $d$.
Consequently

$$q_v\mid q_w.$$

This proof retains all prime powers, including primes dividing a multiplicity
and partial cancellation by $b$. An ordinary source therefore gives an
ordinary target. It does not follow from ordinary source admission that the
two affine maps are congruent; that is the constructor's separate hypothesis.

## Independent homogeneous-run contraction

For $m=3$,

$$F_1^R(x)=(3/2)^R(x+b)-b,\qquad F_0^S(x)=2^{-S}x.$$

A consecutive run may be shortened by $R$ ones, or by $S$ zeros, whenever

$$ (3/2)^R\equiv1\pmod d,\qquad 2^S\equiv1\pmod d, $$

respectively, where $d$ is the determinant of the resulting target. Each
removed branch power is the identity modulo $d$. Independent removals in
different runs compose, so both full affine coefficients agree. The preceding
proof gives full conductor containment and the target word gives literal closure.

If the source is its original primitive word, at least one one is removed,
and the target is positive with primitive odd period greater than one, then
its period is strictly below the original source period. In particular an
ordinary positive unit source satisfying these hypotheses would descend in
the lexicographic rank. A selective forward expansion must still be checked
for primitive source period; it is not permissible to repeat a source to make
these hypotheses true.

A uniform unequal expansion replaces each one by $r_1$ ones and each zero
by $r_0$ zeros. Target counts $(k,a)$ become

$$K=r_1k,\qquad A=r_1k+r_0(a-k).$$

It suffices that $r_1-1$ be a multiple of $\operatorname{ord}_d(3/2)$ and
$r_0-1$ a multiple of $\operatorname{ord}_d(2)$. If the target is primitive
and has both bit values, the expanded source is primitive: a period permutes
its cyclic runs, and dividing their lengths by their respective expansion
factors would give a proper period of the target. Coprime source totals occur:

| Target odd word | $d$ | $(r_1,r_0)$ | Original source $(K,A)$ |
| --- | --- | --- | --- |
| $122$ | 5 | $(9,13)$ | $(27,53)$ |
| $1114$ | 47 | $(70,93)$ | $(280,559)$ |
| $12122$ | 13 | $(25,37)$ | $(125,236)$ |

All three source pairs satisfy $3^K<2^A<4^K$. Transfer holds for
$b=1,-1,59$; the negative-forcing cases with these positive determinants
have negative phases and are not positive controls.

For a small selective example, lengthen the first one-run and first zero-run
of $122$ by four each. The primitive source $1111162$ has counts $(7,13)$
and odd phases

$$ (4043,9067,16603,27907,44863,70297,3389)/6005. $$

On four distinct actual odd phases it gives

$$y_0=\frac{32x_0-45x_4+30x_5-24x_6}{5}=\frac{23}{5}.$$

The target is $(23,37,29)/5$, with literal equations
$2y_1=3y_0+1$, $4y_2=3y_1+1$, $4y_0=3y_2+1$.
This law follows from kept shortcut arcs $[4,7)$ and $[11,13)$ and
$2x_5-3x_4=1$, using the [[research/g0_cycles/higher_support_literal_descent/source_rules/boundary_surgery|four-boundary identity]].
It cancels 1201 and lowers the actual primitive period from 7 to 3.
The source is rational, not an ordinary countercycle.

Similarly, $(1^{13},14,1,2,2)$ has coprime counts $(17,32)$ and conductor
$4165827133$, and contracts to $12122$ of conductor 13. The source-only run
enumerator finds these contractions without being supplied a target.
For a prime-power test, $1223$ has determinant $175=7\cdot5^2$;
selective expansions of 180 ones and 120 zeros preserve admission for
$b=1,5,7,25,59,175$. Its target $a=2k$ is only an arithmetic test, since
that equality separately excludes a nontrivial ordinary positive unit target.

The $(7,13)\to(3,5)$ construction also separates literal closure from
periodic scalar-coefficient closure. Three source laps and seven target laps
align 21 odd edges, but their exponent totals are 39 and 35. A nonzero
transport coefficient would have holonomy $2^4=16$ and could not be periodic.
The literal target nevertheless closes by its two actual block equations.
No repeated presentation is used in the rank comparison.

## Forcing and sampling controls

For general $m$, the one-run forcing is

$$ b\frac{m^R-2^R}{(m-2)2^R}. $$

The linear congruence need not kill this term if $m-2$ is not a unit modulo
$d$. For $m=5$, target $124$ has $d=3$. Expanding each one six times and
each zero seven times satisfies the naive linear guards. The primitive source
$(1^{11},8,1^5,22)$ has counts $(18,46)$ in the band
$5^{18}<2^{46}<6^{18}$, but conductor $22184682304013$, not divisible by
the target conductor 3. Retaining both affine coefficients repairs the rule.
The $m=3$ simplification uses $3-2=1$ exactly.

Symmetric bit expansion is another sufficient grammar. If the target has
prefixes $s_j$ and $t_j=3^{k-1-j}2^{s_j}$, replacing every bit by $r$ copies
gives

$$D_r=2^{ra}-3^{rk},\qquad C_r=(3^r-2^r)\sum_j t_j^r.$$

The guard $2^{r-1}=3^{r-1}=1\pmod {D_v}$ gives $C_r=C_v\pmod {D_v}$,
so the same valuation proof applies. It is repetition of individual bits,
not repetition of the source cycle. Unguarded higher-moment cancellation is
insufficient: for $1223,r=2$, the terms $(27,18,24,32)$ have square sum
2653 divisible by 7, but sum 101 not divisible by 7. The expanded source
has conductor 1685, whereas the target has conductor 175. The lost prime 7
does not divide the grouped forcing factor 5. For $13,r=3$, the conductors
481 and 7 similarly fail away from grouped forcing 19. The evidence also
retains the $m=5$ examples $(124,r=2)$ and $(23,r=3)$.

Cyclic sampling itself passes the retained rational first test. On the
length-24 parity word of $(1^{12},2,3,7)$, sampling positions $0,3,6,\ldots$
modulo 24 gives $11114$ with phases $(211,323,491,743,1121)/13$; stride 9
gives $12122$ with phases $(319,485,367,557,421)/13$. Both cancel 186793
and lower the original primitive odd period from 15 to 5. Sampling reads
the source and the requested grid, not a target. The full 1-grid test has
no nontrivial lower output.

Ordinary controls expose the admission limit directly. Repeat the
$3x-1$ word through 17 twice and sample every second bit; the result has
word $1231112$ and denominator 139. Repeat the $5x+1$ word through 13
three times and sample every third bit; the result $322$ has denominator 3.
The ordinary offset-59 word $111313$ is the double-bit expansion of $122$,
whose offset-59 phases are $(1357,2183,1711)/5$. Repetitions here only
exhibit admission failures and confer no rank comparison.

These counterexamples rule out unguarded transfer, not a construction
conditioned on the full equations of one positive ordinary unit source.
The unresolved condition is existence of a qualifying contraction or another
admitted lower target for that source.
