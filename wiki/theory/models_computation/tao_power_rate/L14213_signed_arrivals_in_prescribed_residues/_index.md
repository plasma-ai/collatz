---
name: theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues
desc: |
  For the odd rule (3x+c)/2, either sign of c, one last odd
  predecessor supplies first visits from every prescribed binary
  and ternary class. A local count at two prescribed clocks
  retains the exact congruence at factors shared with c. It
  counts a restricted family and gives no smaller visitor.
tags: []
sources: []
id: L14213
statement: |
  Use T_c(x)=x/2 for even x and (3x+c)/2 for odd x. Write J_h
  for the odd count in h departures, log=log_2, theta=log 3,
  nu=2-theta. Let c be a signed integer and z a positive integer,
  each prime to six. Put q=abs(c), D=z+q. The estimates are
  uniform for m=log(X/D) sufficiently large, with absolute
  0<delta<delta_0<1, C,c_1>0.
  Prescribe any class modulo 2^d 3^e with 0<=d,e<=delta m.
  Count centers X/2<x<3X/4 first reaching z from above, all
  earlier sites >z, by 128m+log(D/z)+40 shortcuts. Put
  V=X/(D 2^d 3^e). One last odd predecessor a=(2^g z-c)/3
  prime to six, 2^16 D<=a<=2^32 D, 1<=g<=log(D/z)+40,
  avoiding any two specified predecessors, works for all classes
  and gives >> V centers.
  For 1<=u<=delta m put t=floor(delta_0 m), P=exp(-C(1+(u+d)^2/m)).
  At least a constant times VP centers also give equal pairs
  (T_c^t y,i+J_t(y)) for y=3^i x+c b, 0<=i<=u, abs(b)<=2^u.
  All these starts first reach z together from above via a.
  Also prescribe x=s mod L with L>=1 prime to six, C_0=gcd(q,L),
  R=L/C_0, log R<=delta m. Put M=log(X/a). For each pair h,k
  with 9/16<=2^h 3^(-k) a/X<=11/16 and
  M/nu-2 sqrt(m)<=k<=M/nu-sqrt(m), require reaching a at h
  with k odd steps and 2^i 3^(-k_i)>2^(i/128) for 1<=i<=h,
  where k_i counts odds in the last i departures before h.
  The count is zero unless 3^(k+1) s=2^(h+g) z mod C_0.
  If compatible it is 2^h 3^(-k)/(2^d 3^e R) times
  (kappa(a/c) p_(h-d)(k-j)+O(1/m)), with kappa comparable to
  one, j=J_d(x) fixed by the class and p_n the fair binomial
  mass. At least a constant times VP/(R sqrt(m)) of these give
  the simultaneous visit with time h+g and adjusted count k+1.
  Summing gives >> VP/R for C_0=1, or >> VP/(R size(G))
  for z a unit mod C_0, G generated there by 2,3, s in zG
  and exponent of G <= c_1 log m. For c=-q, gcd(L,q)=1,
  allowing different final gaps gives >> (1+max(0,log(q/z))) V/L
  by the original deadline, or this times P with agreement,
  still avoiding the two exclusions.
  For Z>=1 put D=Z+q and recompute m,V,t,P. With L=1 there
  are >> sqrt(m) common pairs H,J for all z prime to six in
  [Z,11Z/10] and all classes. Each gives >> VP/sqrt(m)
  centers per target and class with agreement and first entry
  into the band from above at z, time H and adjusted count J,
  avoiding two last predecessors per target. One may prescribe J_(2t)(x)
  within sqrt(m) of t at a further cost of sqrt(m).
  In each unit coset A of <2,3> modulo q (singleton at q=1),
  sum 1/(z+q) over z in a set of positive odd integers prime
  to three, closed under odd return with at most two internal
  odd parents per site, restricting the sum to z mod q in A.
  This sum is O(size(A)/q). Over distinct positive cycles in A,
  the sum of abs(S-theta p) is O(size(A)) for least shortcut
  and odd return periods S,p. Indices and shifts are integral.
  [map: signed shortcut T_c and odd returns]
status: proved
tier: 0
depends_on: [L13804, L13814, L13897, L14031]
created: 2026-12-22T23:08:50Z
updated: 2026-12-22T23:15:57Z
---

# theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_proof|_proof]]: Lift a strict inverse word through a positive integer terminal
in the required ternary class. Condition one shorter row on an
odd modulus and balance the odd count after an early merger.

[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/evidence/_index|evidence/]]: Integer checks of the final gaps, signed inverse words,
first visits and compatible classes at both signs.

***

**One final odd predecessor works in every prescribed binary and
ternary class, even when the offset is negative and much larger
than the target.**

## Statement

Use the integer shortcut map $T_c(x)=x/2$ on evens and
$T_c(x)=(3x+c)/2$ on odds. Let $J_h(x)$ count odd departures
in the first $h$ steps. Take a signed integer $c$ and positive
integer $z$, each prime to six. They may share factors. Use
$\log=\log_2$ and put
$$
 q=|c|,\quad D=z+q,\quad m=\log(X/D),\quad
 \theta=\log 3,\quad \nu=2-\theta .
$$
All bounds are uniform for $m$ sufficiently large, with absolute
constants $0<\delta<\delta_0<1$ and $C,c_1>0$. All times, counts,
digit lengths and shifts are integers. Count centers $X/2<x<3X/4$
in any one prescribed class modulo $2^d3^e$, $0\le d,e\le\delta m$.
Write
$$
 V=\frac{X}{D2^d3^e},\qquad H_* =128m+\log(D/z)+40.
$$
A visit from above means that every site before the hit exceeds
$z$. In particular the path stays positive through its first hit.

### One final predecessor

Exclude any two odd predecessors of $z$ under the odd return
(the next odd site at positive time). One can choose a predecessor
$a$ outside the exclusions and an integer $g\ge1$ with
$$
 a=(2^gz-c)/3,\qquad (a,6)=1,\qquad
 2^{16}D\le a\le2^{32}D,\qquad g\le\log(D/z)+40 .
$$
With this same $a$ in all classes,
$$
 \#\{x\text{ visiting }z\text{ from above by }H_*
                  \text{ with last odd predecessor }a\}\gg V . \tag{1}
$$

For $1\le u\le\delta m$ put
$$
 t=\lfloor\delta_0m\rfloor,\qquad
 P=\exp\big(-C(1+(u+d)^2/m)\big).
$$
Among the centers in (1), $\gg VP$ also satisfy
$$
 (T_c^t y,i+J_t(y))=(T_c^t x,J_t(x)),\qquad
 y=3^i x+cb,\quad 0\le i\le u,\quad |b|\le2^u .                \tag{2}
$$
All these starts first reach $z$ together from above via $a$.
Their common arrival time may depend on $x$. Only the center
is required to have the prescribed class and size. Call this
a simultaneous visit.

### A count at two prescribed clocks

Additionally require $x\equiv s\bmod L$ with $L\ge1$, $(L,6)=1$.
Put $C_0=(q,L)$ and $R=L/C_0$. Require $\log R\le\delta m$.
There is no size restriction on $C_0$. Write $M=\log(X/a)$.
Take any integers $h,k$ satisfying
$$
 \frac9{16}\le\frac{2^h3^{-k}a}{X}\le\frac{11}{16},\qquad
 M/\nu-2\sqrt m\le k\le M/\nu-\sqrt m .                         \tag{3}
$$
Count centers with $T_c^h x=a$ and $J_h(x)=k$, imposing on the
part **before** the final $g$ steps the condition
$$
 A_i=2^i3^{-k_i}>2^{i/128}\quad(1\le i\le h),\qquad
 k_i=J_h(x)-J_{h-i}(x).                                       \tag{4}
$$
These paths give first visits from above at time $h+g$ with
$k+1$ odd departures. The count vanishes unless
$$
                     3^{k+1}s\equiv2^{h+g}z\pmod{C_0}.         \tag{5}
$$
In every compatible class it is
$$
 \frac{2^h3^{-k}}{2^d3^e R}
       \left(\kappa(a/c)\,p_{h-d}(k-j)+O(m^{-1})\right),        \tag{6}
$$
where $j=J_d(x)$ is fixed by the binary class,
$p_n(l)=2^{-n}\binom nl$ extended by zero, and $\kappa$ is the
limiting mass of the multiplier words defined in the
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_proof|proof, Section 3]]. It is bounded above
and below by absolute positive constants. The error inside
parentheses is absolute. It gives relative accuracy when
$k-j=(h-d)/2+O(\sqrt m)$.

For every pair in (3) satisfying (5), even for an atypical $j$,
the count in (6) with the further requirement of a simultaneous
visit is
$$
                         \gg\frac{VP}{R\sqrt m}.               \tag{7}
$$
The common date is $h+g$ and the common adjusted count is $k+1$.

### Sums and common clocks

**Over clock pairs.** For $C_0=1$, summing (7) gives $\gg VP/R$.
For $C_0>1$ suppose $(z,C_0)=1$ and write $G=\langle 2,3\rangle$
in the units modulo $C_0$. If $s\bmod C_0\in zG$ and the
exponent of $G$ is at most $c_1\log m$, the sum gives
$\gg VP/(R|G|)$. For larger exponents retain (5) pair by pair.

**Over final gaps.** Suppose $c=-q$ and $(L,q)=1$. Allowing
different last odd predecessors, still avoiding the two
exclusions, gives
$$
                 \gg (1+\log^+(q/z))V/L                        \tag{8}
$$
first visits from above by $H_*$, or this bound times $P$ for
simultaneous visits. Here $\log^+v=\max(0,\log v)$.

**Across targets.** For real $Z\ge1$ use $D_0=Z+q$ in place of
$D$ in $m,V,t,P$ and the digit ranges. Take $L=1$. There are
$\gg\sqrt m$ common pairs $H,J$ for all targets $z$ prime to six
in $[Z,11Z/10]$ and all classes. Each pair gives
$$
                        \gg VP/\sqrt m                         \tag{9}
$$
centers per target and class satisfying (2). For all the starts
in (2) every site before $H$ exceeds $11Z/10$, and at $H$ the
site is $z$ with adjusted count $J$. The last odd predecessor
can avoid two exclusions per target. Prescribing any one
$J_{2t}(x)$ within $\sqrt m$ of $t$ costs at most a further
factor $\sqrt m$ in (9). Distinct targets and clock pairs give
disjoint sets of centers.

### First entrances and cycles

For the odd return of $T_c$ let $\mathcal R$ be a set of positive
odd integers prime to three, closed under that return, with at
most two odd predecessors in $\mathcal R$ per site. Let $A$ be
a coset of $\langle2,3\rangle$ in the units modulo $q$, using a
single class for $q=1$. Then
$$
 \sum_{\substack{z\in\mathcal R\\z\bmod q\in A}}\frac1{z+q}
      \ll\frac{|A|}{q},\qquad
 \sum_{\text{positive cycles in }A}|S-\theta p|\ll |A|.        \tag{10}
$$
The second sum counts each distinct cycle once, with $S,p$ its
least shortcut and odd return periods respectively.

## What it says

Moving the terminal of an ordinary inverse word preserves enough
digits to impose the initial class. A factor of the modulus shared
with the offset fixes a condition on the clocks. Once this
condition holds, only the remaining factor costs a divisor in
(6), even when the two factors have common primes.

## What it does not give

Condition (4) tests the multiplier. The lifted heights before
$a$ exceed $a$, with no requirement that they exceed $2^{i/128}a$
at reverse date $i$. Formula (6) counts only the specified family.
The gain in (8) is for a sum over gaps. No positivity after the
hit is required. The estimates supply large visitors and give no
smaller visitor at a fixed site. The cycle sum allows additional
cycles.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels/_proof|L14047]]
translates arrivals to negative integer terminals for the
ordinary shortcut. [[theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_index|L14179]]
gives exponential counts at prescribed dates for that map.
The theorem *Strict arrivals in a prescribed class* in
`paper/parts/p04_backward_tree/strict_arrivals.tex` already centers
the count after a binary prefix, using actual heights with tilt
$1/16$. [[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
describes the rotation of reciprocal mass by residue for fixed
$c\ge-1$ and a fixed modulus at one date. The choice of an
unused predecessor occurs in
[[theory/models_computation/tao_power_rate/L13909_reciprocal_cost_of_a_first_entry_tree/_proof|L13909]].
Here the offset can vary with either sign. The same final edge
works for every class, and the count retains both clocks and
the exact restriction (5).

**The search behind "new".** The comparison on 2026-12-22
covered the ledger, theory and research pages and library cards
for “signed arrivals”, “signed offsets”, “strict arrivals”,
“simultaneous first visits”, “first entries by residue”,
“unused predecessor”, $T_c$, $3x+c$ and $2^gz-c$.
No literature search or priority assessment is claimed.

## Standing

Proved at tier 0 on the inputs below, recorded by Plasma AI.
Working arguments supplied the terminal lift, the refinement at
two clocks and the sums. A separate reader (Astra), distinct
from the writers and the author of this card, checked those
arguments, including the error after imposing one class, the
balancing of the count and the restrictions on the sums.
The author derived the lift and all estimates here, taking the
four inputs at tier 0 without rederiving their proofs. No
independent verification record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
counts ordinary strict arrivals in the two intervals used for
(1). [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (2)]]
gives a lower bound for the proportion of binary classes with
equal site and adjusted count. The integer rows in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031, proof Section 1]]
supply the signed convolution, its tail and positive total before
the excess restriction.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
compares the endpoint and count on a single class modulo an
odd integer with their unrestricted law. These last two
inputs enter (6).

## How to verify

In the [[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_proof|proof]] check the two signs
of the inverse correction, the modulus after canceling $C_0$
and the cancellation of $3^j$ on restoring the prefix. Check
where the absolute error becomes relative in (7). From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/evidence/_index|finite tests]] check
the lift, first visits and congruences on short words. They
do not certify the asymptotic estimates.

## Roadmap

The counts hold on the stated inputs. Connecting an entrant
to the basin of one in the positive shortcut map would require
a further argument.
