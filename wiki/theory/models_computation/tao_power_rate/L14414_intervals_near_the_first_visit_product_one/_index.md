---
name: theory/models_computation/tao_power_rate/L14414_intervals_near_the_first_visit_product_one
desc: |
  In the basin of one, the limiting correction product gives
  arbitrarily large mass relative to length on all intervals
  above a prescribed mesh near one, on recurring blocks of
  scales. A lower bound holds at every small scale for wide
  annuli. On other scales a visit to a narrower annulus
  requires a large sum of late inverse weights.
tags: []
sources: []
id: L14414
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. In the
  basin B of one stop at first arrival there, including time
  zero. In a component E with no cycle continue forever,
  grouping starts whose orbits meet at possibly different
  dates. Let q(x) multiply 3u/(3u+1) over odd departures u,
  s(x)=1-q(x), Delta(x)=q(x)/(3x). For A=B or E let nu_A
  be the weak limit as X tends to infinity of the sum of
  unit atoms at s(x) for x<=X in A divided by X.
  There are absolute c,C>0 such that for all positive integers
  N,D some arithmetic progression of even h of period at most
  2 times 3^(15^D N) gives, for every sufficiently large h in
  it and b=2^(-h), nu_B(I)>=cD max(0,length(I)-Cb) for all
  intervals I in [0,Nb] simultaneously. Thus for any fixed
  R,lambda,F>0 and integer K>=1 the blocks of K consecutive
  dyadic scales r with nu_B(rI)>=F r length(I) for all
  intervals I in [0,R] of length at least lambda recur with
  bounded gaps in the exponent. On one dyadic sequence r
  decreasing to zero, integral f(s/r) dnu_B(s) divided by r
  tends to infinity for every nonzero nonnegative continuous
  compactly supported f on [0,infinity).
  For 0<alpha<1/13 and all sufficiently small r>0,
  nu_B([alpha r,r])>=c_alpha r with c_alpha>0.
  For integers P>=2, a>=1 with 7 times 4^a=1 mod 3^P put
  r=(6/25)4^(-a). Any x in B with s(x) in [5r/8,r] has
  last odd departure (4^(a+j)-1)/3 for j>=2. Going back from
  it let H_i be the shortcut duration to the i-th preceding
  odd departure. The sum of 3^i 2^(-H_i) over available i>=P
  is at least 4^j/140. Thus a bounded number of inverse
  odd gaps followed only by a strict arrival cannot suffice
  as P grows. Strict means the site d shortcuts before the
  target exceeds 2^(d/128) times the target for every d>0
  back to the start.
  For any finite family of paths in E ending at an odd z
  prime to three, arbitrarily large even h allow replacing z
  by (2^h-1)/3 in B with the same paths read backwards.
  At all corresponding sites u,u' with r=2^(-h)/Delta(z)
  one has Delta(u')=r Delta(u) and s(u')/r=s(u)-s(Sz),
  where S is odd return. Along one sequence of finite families
  and copies with r decreasing to zero, every point of the closure
  of s(E) is approximated by rescaled copied values, and
  liminf integral f(s/r) dnu_B(s) divided by r is at least
  c integral f dnu_E for every f as above. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L13826, L13863, L14158]
created: 2026-12-23T03:02:38Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14414_intervals_near_the_first_visit_product_one

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14414_intervals_near_the_first_visit_product_one/_proof|_proof]]: Refine one ternary class to prescribe many different inverse
lists with nearly equal spacings. Count disjoint strict
arrivals. A second inverse calculation with addition seven
forces a large tail sum on other scales. Replacing a common
target copies a finite family with one translation.

***

**On recurring blocks of small scales, every interval above a
prescribed relative width has arbitrarily large mass compared
with its length, already among starts reaching one.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Write $S$
for the next odd site after an odd departure. Two starts are in
the same component if their paths meet, allowing different dates.
In the basin $B$ of one stop at the first visit to one, including
time zero. In a component $E$ without a cycle continue forever.
Write
$$
 q(x)=\prod_u\frac{3u}{3u+1},\qquad
 s(x)=1-q(x),\qquad \Delta(x)=\frac{q(x)}{3x},
$$
with the product over odd departures before stopping, or over
all odd departures on escape. For $A=B$ or $E$ use the finite
measure
$$
 \nu_A=\lim_{X\to\infty}\frac1X
          \sum_{\substack{x\le X\\x\in A}}\delta_{s(x)}
$$
in the weak sense. Here $\delta_t$ is unit mass at $t$. The
divisor is the full starting range.

**Recurring intervals.** There are absolute $c,C>0$ with the
following property. For any positive integers $N,D$ there is
an arithmetic progression of even integers $h$ of period at
most $2\cdot3^{15^D N}$. At every sufficiently large $h$ in
this progression, put $b=2^{-h}$. Then simultaneously
$$
       \nu_B(I)\ge cD\bigl(|I|-Cb\bigr)_+
           \qquad\text{for all intervals }I\subset[0,Nb].     \tag{1}
$$
Here $|I|$ denotes length and $t_+=\max(t,0)$.

Fix $R,\lambda,F>0$ and a positive integer $K$. There are
blocks of $K$ consecutive exponents $n$, with bounded gaps
between block starts, on which $r=2^{-n}$ satisfies
$$
       \nu_B(rI)\ge F r |I|
       \qquad(I\subset[0,R]\text{ an interval},\ |I|\ge\lambda).
                                                                  \tag{2}
$$
The block starts contain an eventual arithmetic progression.
There is a single sequence of dyadic scales $r\downarrow0$ on
which
$$
       \frac1r\int f(s/r)\,d\nu_B(s)\longrightarrow\infty       \tag{3}
$$
for every nonzero nonnegative continuous function $f$ of
compact support on $[0,\infty)$.

**All small scales and a restriction on inverse paths.** For
each $0<\alpha<1/13$ there is $c_\alpha>0$ such that for all
sufficiently small real $r>0$,
$$
                     \nu_B([\alpha r,r])\ge c_\alpha r.        \tag{4}
$$
For integers $P\ge2$ and $a\ge1$ take
$$
             7\cdot4^a\equiv1\bmod 3^P,\qquad
             r=(6/25)4^{-a}.
$$
For each $P$ this is one class of $a$ modulo $3^{P-1}$.
If $x\in B$ has $s(x)\in[5r/8,r]$, its last odd departure is
$u_0=(4^{a+j}-1)/3$ for some $j\ge2$. List the earlier odd
departures in reverse order as $u_1,\ldots,u_m$. Let $H_i$
be the number of shortcut steps from $u_i$ to $u_0$, with
$H_0=0$. Then
$$
               \sum_{i=P}^m 3^i2^{-H_i}\ge 4^j/140.           \tag{5}
$$
Call an arrival at $v$ strict if every site $d>0$ shortcuts
before it back to the start exceeds $2^{d/128}v$. As $P$ grows,
one cannot reach this annulus using a bounded number of inverse
odd gaps from $u_0$ followed only by a strict arrival.

**Copying paths from one escaping component.** Given finitely
many paths in $E$ ending at the same odd $z$ prime to three,
arbitrarily large even $h$ allow replacing $z$ by
$z'=(2^h-1)/3$ and reversing all paths with their original
branches. At every pair of corresponding sites $u,u'$,
$$
 r=\frac{2^{-h}}{\Delta(z)},\qquad
 \Delta(u')=r\Delta(u),\qquad
 \frac{s(u')}{r}=s(u)-s(Sz).                                  \tag{6}
$$
There is a sequence of such families and copies with
$r\downarrow0$ on which every point of $\overline{s(E)}$ is
a limit of rescaled copied values. On this same sequence,
for all $f$ as in (3),
$$
     \liminf\frac1r\int f(s/r)\,d\nu_B(s)
                         \ge c\int f\,d\nu_E.                 \tag{7}
$$
The constant in (1) can be decreased to work here as well.

## What it says

The closure of $q(B)$ has Lebesgue measure zero. After
rescaling near one, the deficits fill every bounded interval
up to an arbitrarily fine mesh. Equation (1) counts mass at
that resolution. Equation (6) also preserves the relative
positions of all deficits in a chosen finite family of paths.

## What it does not give

The gap bound in (2) depends on the range, minimum width,
factor and block length. The scales in (7) depend on $E$.
Equation (5) restricts paths with controlled tails. It gives
no upper bound on the full mass in that annulus. In particular
the argument does not settle (4) at $\alpha=5/8$ or decide
whether any component escapes.

## What was on file and what is new

L13863 identifies the first-visit product measure and its null
closed range at one. L14158 identifies the support at odd
targets and the local dimension almost everywhere. L14025 gives
a lower bound around support points for a crossing measure on
escape. Here the simultaneous lower bound (1) uses only the
basin of one. The obstruction (5) concerns actual finite paths
to one, and the comparison (6) keeps an entire family of paths
under one translation and change of scale.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library cards for first-visit
products, correction products, strict arrivals, product deficit,
ordinary annulus, rescaled correction, $1-q(x)$ and $7\cdot4^a$.
The comparison is internal. No outside literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working arguments on
copying paths and repeated inverse gap lists supplied the
construction and the restriction at $5/8$. Two Astra readers
independent of the writers and the card's author examined the
interval estimate, its range of scales and the restriction.
The card's author derived (1) through (7)
from the stated inputs, taking the proofs of those inputs as
given. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]]
supplies the atomless first-visit law at one and the positive
product floor.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
counts strict odd arrivals at each odd target prime to three.
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]]
bounds escape products away from zero.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the visitor product law at each fixed odd target prime
to three on the escaping path, and
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
controls the omitted mass by tightness of the tilted minimum.

## How to verify

In the [proof](_proof.md), check the number of trits retained
when each inverse list is added. Check where two lists first
differ and how strict arrivals give disjoint mass. For (5)
check positivity under addition seven before summing weights.
For (7) take the natural limit at each fixed copy before
increasing the size of the family.

## Roadmap

The interval and path comparisons are proved. To extend (4)
to $5/8$ one needs control of the terms beyond the initial
inverse gaps in (5).
