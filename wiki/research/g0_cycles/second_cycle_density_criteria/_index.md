---
name: research/g0_cycles/second_cycle_density_criteria
desc: Three statements, each equivalent to the absence of a second positive cycle of the shortcut map. A share of starts with a prescribed run of odd steps that stay away from 1 without enough odd steps; a variance of a time average on short intervals; and a one-sided sum over odd children. A second cycle gives each a positive lower bound, on Lau's theorem and the fair pair kernel of L1000. Each is a consumer whose supplier is the target, and none excludes a cycle.
tags: []
sources: []
created: 2026-12-02T21:13:00Z
updated: 2026-12-04T02:53:16Z
---

# research/g0_cycles/second_cycle_density_criteria

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/second_cycle_density_criteria/cycle_word_reports|cycle_word_reports]]: Three reports on the exponent words of positive cycles, none derived
here. A barrier: on a family of words with no integer cycle, no closed
path of the digit graph with bounded laps and with labels bounded by a
multiple of the least numerator carries an interior mark. A bound
H_C(Y)^3 <= 16 q n^2 on the low odd elements of one least period
that follow a string of unit exponents. A count of digit vectors by
residue, which restates L526. Second readers judged the first two.

[[research/g0_cycles/second_cycle_density_criteria/evidence/_index|evidence/]]: Exact checks for the density criteria for a second cycle. The table of the pair kernel on literal pairs, the fair law of the first digits, the prefix of odd steps, the constants, the branch product, a sample of starts at three heights with no flag, and a start on a cycle of a neighbouring map that passes the test.

***

[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526 is the statement that the only positive cycle of the shortcut map is $\{1,2\}$; its card has it open]].
This page records three statements that are each equivalent to it. In
each, one second cycle would be seen on a positive share of ordinary
starts, none of them periodic. **None of the three excludes a cycle.**
Each is a consumer whose supplier is the target.

**Standing.** The three statements and their proofs were found on
2 December 2026 in an outside work with the model `gpt-6.2-astra`. The
proof of the first statement below was derived again by the page's
author, Claude Fable 5.2, in a shorter form for the full shell; the
two lemmas it needs were derived again, and one bound was taken from
inside the proof of L1000, which was read once. The other two
statements are given with the steps of their proofs; those steps were
derived again in outline, and their error terms were checked. Another
session of the same model read the work on the same day and found it
correct, with one repair of wording; it is independent of the page's
author by model family and not of the work. No record is filed and
nothing here has a tier.

**Conditional in one direction.** In each statement, the direction
"the estimate gives L526" uses
[[../library/lau_2026_explicit_positive_lower_density/theorem_1_3|Theorem 1.3 of Lau's preprint, which counts the odd starts below $N$ that reach a target prime to 3 within a logarithmic number of accelerated steps]].
The library card records that its formal statement was checked by a
local Lean build outside the corpus's Lean tree. The other direction
uses no outside result.

**Beside this page.**
[[research/g0_cycles/second_cycle_density_criteria/cycle_word_reports|Three more reports from the same outside work, on the exponent words of cycles, have a page of their own: a barrier for certificates with bounded laps and labels, a bound on a count of low odd elements, and a count of digit vectors that restates L526]].

## The statement

$T(2n)=n$ and $T(2n+1)=3n+2$ on the positive integers. For a start $x$
and $t\ge0$, $K_t(x)$ is the number of odd terms among
$x,T(x),\dots,T^{t-1}(x)$, and $\tau_1(x)$ is the first time at which
the orbit is at 1, infinite if there is none. For an integer $h\ge63$
put

$$
r=\lfloor h^{1/3}\rfloor,\qquad t=5(h+1),\qquad
S_h=\{2^h\le x<2^{h+1}:\ x\equiv-1\ (\mathrm{mod}\ 2^r),\ x\equiv3\ (\mathrm{mod}\ 6)\},
$$

and let $F_h$ be the share of the $x\in S_h$ with

$$
\tau_1(x)>t\qquad\text{and}\qquad3^{K_t(x)}<2^{4h-252}.      \tag{1}
$$

**Theorem.** (a) If L526 holds, no start has (1): $F_h=0$ for every
$h\ge63$. (b) If a second positive cycle exists, then
$\liminf_{h\to\infty}F_h>0$. So L526 holds exactly when
$\liminf_hF_h=0$.

The starts of $S_h$ begin with $r$ odd steps. They are multiples of 3,
so none is periodic: after one step an orbit is prime to 3 for ever.
Clause (b) is conditional on Lau's theorem.

## Proof

### The pair kernel

Take two orbits $X_i,Y_i$ with $a_i,b_i$ odd steps so far. Put
$d=a_i-b_i$ and $I=3^{\max(-d,0)}X_i-3^{\max(d,0)}Y_i$. One step of
both orbits changes $(d,I)$ by the eight rows of the table on
[[theory/models_computation/L1000_fair_pair_absorption/_index|the card of L1000, with $q$ the parity of $X_i$]];
each row is one line of algebra. The state $(0,0)$ means equal ends
and equal counts, and then the orbits agree for ever.

Let $Y_0$ be $u+1$, or $3^au+c$ with the count of $Y$ started at $a$.
On a class $u\equiv u_0\pmod{2^i}$ the first $i$ parities of both
orbits are fixed, and with $u=u_0+2^ik$ the two ends move by $3^{a_i}k$
and $3^{b_i}k$. So $I$ is constant on the class, and the parity of
$X_i$ is that of $k$ up to a constant. Hence, over $2^j$ consecutive
values of $u$, the first $j$ steps of the pair follow the kernel of
L1000 with fair digits, from the state $(0,-1)$ in the first case and
$(-a,-c)$ in the second.

- **(K1)** L1000 gives $\Pr_{(0,-1)}(\tau>j)=O((\log j/j)^{1/3})$. So
  among any $2^j$ consecutive integers $z$, all but
  $O(2^j(\log j/j)^{1/3})$ have $T^j(z)=T^j(z+1)$.
- **(K2)** The proof of L1000 gives more than its statement: its
  display (TAIL), in the form of its last section with $p=2/3$, is
  $\Pr_s(\tau>j)\le K_s/z+(M_0+CK_sz^2\log z)/j$ with
  $K_s=V_p(s)+BM_0$, and only $V_p(s)$ depends on the start. For
  $s=(-a,-c)$ with $0\le c<3^a$ the three terms of $V_p(s)$ are
  $(R+a)^p$, a square root that is below 1, and a holding clock that
  is at most $3+\log_2a$. So $V_p(s)=O((1+a)^{2/3})$, and with
  $z=(j/\log j)^{1/3}$,

  $$
  \Pr_{(-a,-c)}(\tau>j)=O\bigl((1+a)^{2/3}(\log j/j)^{1/3}\bigr),
  $$

  uniformly in $a$ and $c$.

### Removing the prefix

Write $j=h-r$ and $x=2^r(u+1)-1$. Then $x\in[2^h,2^{h+1})$ exactly
when $u\in[2^j,2^{j+1})$; the first $r$ steps of $x$ are odd and
$T^r(x)=3^r(u+1)-1$; and $x\equiv3\pmod6$ exactly when $u$ lies in one
class modulo 3. The pair $(u,T^r(x))$ starts at the state
$(-r,-(3^r-1))$. By (K2) with $a=r\le h^{1/3}$,

$$
T^h(x)=T^j(u)\qquad\text{for all but }O\bigl(2^jh^{-1/9}(\log h)^{1/3}\bigr)\text{ of the }u.   \tag{2}
$$

### A positive share on a second cycle

**Lemma (the clock $4.85(h+1)$).** Let $s$ be a positive odd integer
prime to 3 and $c_s=s^{-25/11}/D_A$, with $D_A$ the constant of Lau's
theorem. For large $j$ at least $c_s2^j$ integers of $[2^j,2^{j+1})$
reach $s$ within $\lfloor4.85(j+1)\rfloor$ steps of $T$.

*Proof.* By the theorem at $N=2^{j+1}$, at least
$\lfloor2c_s2^j\rfloor$ odd $z<2^{j+1}$ reach $s$ within
$3.4881\ln(z/s)$ accelerated steps. Drop those below $c_s2^j/2$ and
lift each of the others into $[2^j,2^{j+1})$ by a power of 2, which is
bounded; the lifts are distinct. Cut the accelerated path at its first
visit to $s$, after $p$ steps through odd $z_0=z,z_1,\dots$; these are
distinct, since a repeat would put $s$ on a cycle that the path had
already gone round. The number of steps of $T$ is

$$
E=\log_2(z/s)+p\log_23+\sum_{i<p}\log_2\bigl(1+1/(3z_i)\bigr)
\le(1+3.4881\ln3)(j+1)+O(\log j),
$$

and $1+3.4881\ln3<4.84$. $\square$

Let $C$ be a second positive cycle and $s$ an odd point of it; $s$ is
prime to 3. Cut $[2^j,2^{j+1})$ into groups of three consecutive
integers. In a group whose two inner pairs have merged by the time
$j$, in the sense of (K1), the three orbits agree from then on, so at
the time $5(j+1)$ all three are on $C$ or none is. By (K1) the other
groups are $o(2^j)$, and by the lemma at least $c_s2^j$ integers are
on $C$ at that time. So, in each class modulo 3,

$$
\text{at least }(c_s-o(1))\,2^j/3\text{ of the }u\text{ have }T^{5(j+1)}(u)\in C.   \tag{3}
$$

### The flag

Take $u$ in the class of $S_h$ with (2) and (3); they are a share at
least $c_s-o(1)$ of $S_h$. Applying $T^{4j+5}$ to (2),
$T^{t-4r}(x)=T^{5(j+1)}(u)\in C$, since $r+5(j+1)=t-4r$. So the orbit
of $x$ is on $C$ for its last $4r$ steps before $t$, and it never
visits 1. For any start, multiplying the branches gives

$$
\frac{2^t\,T^t(x)}{3^{K_t(x)}\,x}=\prod_{i<t,\ x_i\ \mathrm{odd}}\Bigl(1+\frac1{3x_i}\Bigr),
\qquad x_i=T^i(x).                                            \tag{4}
$$

Let $p$ be the period of $C$ and $D$ its largest point. Every $p$
consecutive steps on $C$ have an odd term, at most $D$. So the product
is at least $(1+1/(3D))^{\lfloor4r/p\rfloor}$, which tends to
infinity with $h$, and $T^t(x)\le D$. For large $h$ this gives
$2^t/3^{K_t}>2^{257}x\ge2^{h+257}$, which is (1). Hence
$\liminf F_h\ge c_s$. This proves (b).

### Under L526 no start has (1)

Let $\tau_1(x)>t$. If two of $x_0,\dots,x_t$ were equal, the orbit
would be on a cycle by the time $t$; under L526 that cycle is
$\{1,2\}$, and the orbit would have been at 1 by the time $t$. So the
terms are distinct, and
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the logarithm of the product in (4) for any path with distinct terms by $8/(3(1-2^{-1/40}))$]],
which is less than $256\ln2$. With $T^t(x)\ge1$ and $x<2^{h+1}$,
$3^{K_t}>2^{t-h-257}=2^{4h-252}$. This proves (a). L6000 is used as a
count for one path with distinct terms, which is all it states.

## Two more forms

Let $g(1)=g(2)=0$ and $g(y)=1/(y(y+1))$ for $y\ge3$. The values of $g$
sum to $1/3$. Under L526 no orbit visits a $y\ge3$ twice, so the sum
of $g$ along any orbit is at most $1/3$. On a second cycle $C$,
$g\ge b=1/(D(D+1))$.

### Every short interval

**Statement.** Let $w_h=\lfloor2^h/(16\lceil h^{1/100}\rceil)\rfloor$
and $L=200(h+1)$, and let $W_h(x)$ be the mean of $g(T^i(x))$ over
$L\le i<2L$. Let $V_h$ be the least variance of $W_h$ over the
$x\equiv3\pmod6$ of an interval of $w_h$ consecutive integers of
$[2^h,2^{h+1})$. Then L526 holds exactly when $\liminf_hV_h=0$. The
theorem above also holds with the least share over these intervals in
place of $F_h$.

**Steps.** Under L526, $W_h\le1/(3L)$. For the other direction:

1. *Rotation.* Put $\Phi(t)=W_h(\lfloor2^{h+t}\rfloor)$ on
   $0\le t<1$ and $R(t)=t+\log_23\bmod1$. Moving the window by one
   step costs $1/L$, so $|W_h(2n)-W_h(n)|$ and
   $|W_h(2n+1)-W_h(3n+2)|$ are at most $1/L$. With
   $n=\lfloor2^{h+t}\rfloor$, $e=\lfloor t+\log_23\rfloor$ and
   $m=\lfloor2^{h+R(t)}\rfloor$, the integers $2^em$ and $3n+2$ differ
   by at most 6. The chain $n,\ 2n,\ 2n+1,\ 3n+2,\ 2^em,\ m$ and (K1)
   give
   $\|\Phi-\Phi\circ R\|_1\le\eta_h=O((\log h/h)^{1/3})$.
2. *Localization.* For an arc $A$ and a convergent denominator $Q$ of
   $\log_23$, $|\int_A\Phi-|A|\int\Phi|\le Q\eta_h+6/Q$: average over
   $Q$ rotations, whose points lie within $1/Q$ of a grid of step
   $1/Q$.
   [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 gives $q_{k+1}<360\,q_k^{13.3}$ for the denominators of $\log_23$]],
   so the first $Q\ge h^{1/50}$ is below $360h^{0.266}$, and both
   errors are $o(h^{-1/100})$. The same holds for $\Phi^2$.
3. *Mass.* By the lemma, a positive share of the shell reaches 1
   before the time $L$, where $W_h=0$, and a positive share reaches
   $C$, where $W_h\ge b$. So the variance of $\Phi$ is at least
   $c_1c_sb^2/9$, and by step 2 the same holds on every arc of length
   about $h^{-1/100}$. Groups of six with merged inner pairs carry it
   to the class $3$ modulo 6.

For the theorem on intervals, steps 1 and 2 are applied at the height
$j$ to the share of the clocks between $4.85(j+1)$ and $4.95(j+1)$ at
which an orbit is on $C$; the exceptions to (2) are $o(1)$ of every
interval because $1/100<1/9$.

The outside work takes the mass in step 3 from
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 (tier 0), which rests on the same theorem of Lau]].

### A one-sided sum over odd children

**Statement.** For $H\ge1$ put $J=2^{100H}$ and $M=J^2$, let
$A_M(x)$ be the mean of $g(T^i(x))$ over $M\le i<2M$, and

$$
E_H=\sum_{2^H\le n<2^J}\frac{\bigl(A_M(2n+1)-A_M(n)\bigr)_+}{2n+1}.
$$

Then L526 holds exactly when $\liminf_HE_H=0$.

**Steps.** Under L526, $A_M\le1/(3M)$ and $E_H\le(J-H)/(6M)$. For the
other direction put $\Phi_i(t)=A_M(\lfloor2^{i+t}\rfloor)$. Let $S$ be
the union of the cells of the shell $H$ whose integer reaches 1 by the
time $M$: at most $2^H$ intervals, of measure at least $c_1/3$ by the
lemma, with $\Phi_H=0$ on $S$. At the shell $J$,
$\int\Phi_J\ge c_sb/3$. Steps 1 and 2 at the height $J$, with
$Q\ge2^{2H}$ and the error $6\cdot2^H/Q$ for the $2^H$ intervals,
give $\int_S\Phi_J\ge c_1c_sb/9-o(1)$. Since
$\lfloor2^{i+1+t}\rfloor$ is $2n$ or $2n+1$ with
$n=\lfloor2^{i+t}\rfloor$, and the cell of an odd child has measure at
most $1/((2n+1)\ln2)$,

$$
\int_S(\Phi_J-\Phi_H)\le\frac{J-H}{M}+\frac{E_H}{\ln2}.
$$

This is the form for cycles of
[[research/basin_section_rigidity/harmonic_criterion|the harmonic criterion, which states the whole conjecture as the finiteness of a sum over the starts that reach 1 while their odd child does not]].

## What this gives and what it does not

- **It excludes no cycle.** Each estimate is equivalent to L526. The
  proofs carry one second cycle to a positive share of starts; they
  say nothing against its existence.
- **The estimates are about ordinary starts.** No sampled start is
  periodic, no cycle word enters, and in the first statement the test
  is one comparison of two integer powers for each start.
- **Half of the first statement is unconditional and exact.** Under
  L526 the set of (1) is empty, for every $h\ge63$. So one start with
  (1), at any height, would be a second cycle.
- **The cycles alone, beside the whole conjecture.**
  [[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524 (tier 0) has two counts of starts: if the count with strict records has density zero along one sequence, no orbit is unbounded (clause (a)), and if the count with weak records has, every orbit reaches 1 (clause (b))]].
  A start is in the second count and not in the first only if its
  witness returns to its own value, that is, lies on a second cycle.
  So the cycles alone are the difference of the two counts. The first
  statement here is a count for the cycles alone, by another test.
- **What the maps must have.** The merging of adjacent starts with
  equal counts, (K1), fails for $x\to(3x+q)/2$ with $q>1$ prime to 6:
  equal ends and equal counts at $z$ and $z+1$ would give $q\mid3^k$.
  Lau's theorem is for the addend 1 and positive starts.

## What was on file

- [[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933 (tier 0), clause (f), states L526 as the growth of the least ancestor at depth $m$ of every odd target outside a finite set]].
- [[theory/spine_potential/L684_tape_form_cycle_shell/_index|L684 (tier 0) states it for periodic parity words]],
  [[theory/spine_potential/L689_tape_form_conjecture/_index|L689 (tier 0) shows that the whole conjecture is that form together with a form of the same kind for divergent orbits]],
  and
  [[theory/g0_cycles/L2621_native_dual_equivalence/_index|L2621 (tier 0) states it as a uniform certificate on dyadic graphs]].
- [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/proportional_prefix_phase|One research page shows that the family of marked estimates of its route is equivalent to L526]].

**The search behind "new".** Run on 2 December 2026 over the ledger,
the research pages, the theory pages and the library, with 18 terms:
"equivalent" and "if and only if" near L526 and near "no nontrivial
cycle"; "density", "variance" and "logarithmic" near L526; "pairwise
distinct" and "distinct states"; L6000 and its exponent $39/40$; and
the words for censuses of cycles and of the primes of $2^n-3^k$. Read
as ledger rows: L315, L684, L689, L933, L2621, L6000, L13524 and
L13525. No claim or page found
states L526 as a density of starts, as a variance, or as a boundary
sum.

## Evidence

The [[research/g0_cycles/second_cycle_density_criteria/evidence/_index|evidence]]
checks the eight rows of the table on literal pairs, the fair law of
the first digits, the prefix, the constants, the product (4), a sample
of starts at three heights with no flag, and a start on a cycle of
$x\to(3x+5)/2$ that passes the test.
