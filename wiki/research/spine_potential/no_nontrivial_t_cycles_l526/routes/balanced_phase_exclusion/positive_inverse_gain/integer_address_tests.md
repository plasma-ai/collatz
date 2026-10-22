---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/integer_address_tests
desc: |
  Literal positive integer paths can gain inverse weight and renew a
  rational-template shadow after the root's last nonzero ternary digit.
  An exact family defeats a tax at the first mismatch, greedy repair,
  and monotone exhaustion of matching digits. The complete Green
  occupation estimate remains open.
tags: []
sources: []
created: 2026-10-21T17:46:51Z
updated: 2026-10-21T17:46:51Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/integer_address_tests

***

The target remains L526, every positive shortcut periodic point being one
or two. The proposed proof chain is the literal Green construction of
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]]
and the convergent powers of
[[theory/g0_cycles/L904_powered_green_transient_obstruction/_index|L904]],
an integer estimate of the complete weighted occupation, and the
repeated-cycle consumer of
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933]].
These held results are author tier 0. The missing estimate is a common
$u>1$, $d>u/600000$ and finite
individual $C(n)$ with $T_u^m1(n)\le C(n)e^{-dm}$ at every required
positive odd root. The separate fixed-geometric premise of L908 is not
supplied by a rate at an arbitrary $u$.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price|rational
comparison]] motivates testing the eventual zero ternary tail of an
integer root together with its literal inverse path and real endpoint.
The constructions below test three possible ways to turn that distinction
into time credit. All are Plasma AI author work, with no independent
verification. They refute the stated local rules, not the strict rate.

## A fixed rational template and an actual integer shadow

Take the forward exponent word

\[
 b_i=\left\lceil\frac{1539(i+1)}{971}\right\rceil
       -\left\lceil\frac{1539i}{971}\right\rceil,
 \qquad K=971,\quad A=1539,\quad D=2^A-3^K.
 \tag{1}
\]

Let $\rho_0=\sum_{i<K}3^{K-1-i}2^{b_0+\cdots+b_{i-1}}$ and define
$\rho_{i+1}=(3\rho_i+D)/2^{b_i}$, cyclically. The exact-price evidence
checks that these are integers, $\rho_K=\rho_0$, $\rho_0$ is their
maximum, $\gcd(\rho_i,D)=1$, and
$238670<\rho_i/D<477001$ for all $i$. The inverse template from
$\rho_0/D$ has exponents $a_j=b_{-j-1\bmod K}$, indexed from zero.
Write $A_j=\sum_{i<j}a_i$ and $r_j=\rho_{-j\bmod K}$.

If a positive odd integer $n>\rho_0/D$ follows this template for $j$
steps, its endpoint $x_j$ satisfies

\[
 x_j=\frac{r_j}{D}+\frac{2^{A_j}}{3^j}
           \left(n-\frac{\rho_0}{D}\right).
 \tag{2}
\]

Every such endpoint is positive and exceeds its rational counterpart.
Conversely, $3^j\mid Dn-\rho_0$ makes all $j$ inverse divisions integral.
To see the converse, subtract the rational template at each prefix in
(2); $D$ is a unit modulo three, and the first-step congruence gives an
integer odd child, after which induction applies. Thus, when
$Dn\ne\rho_0$, the first failed template step is exactly at

\[
 v=v_3(Dn-\rho_0),\qquad
 D x_v-r_v=2^{A_v}q,\quad q=(Dn-\rho_0)/3^v.
 \tag{3}
\]

At a fixed root this bounds repetition of this one template. It is not
an estimate for other exponent words. In particular, applying (3) to a
word whose numerator and denominator grow with the depth does not give
a uniform bound in that depth.

Here is one completely specified integer witness. Set $v=2639$ and

\[
 n=[\rho_0D^{-1}]_{3^{2639}},\qquad
 x=x_{2639},\qquad q=(Dn-\rho_0)/3^{2639}.
 \tag{4}
\]

Brackets denote the least nonnegative residue. The retained checker
reconstructs this integer, rather than reading a decimal approximation.
It verifies

\[
 \begin{gathered}
 3^{2638}\le n<3^{2639},\qquad n\text{ odd},\qquad
 n>\rho_0/D,\qquad D/3<q<D,\qquad q\equiv2\pmod3,\\
 A_{2639}=4182,\qquad x\equiv269\pmod{729},\qquad a_{2639}=2.
 \end{gathered}
 \tag{5}
\]

All 2639 prefix steps are literal positive odd branches, and all their
vertices exceed $199999$. The original integer's digits at positions
$2639$ and higher are zero. Exactly at that boundary the template calls
for exponent two, whereas $x\equiv2\pmod3$ allows exponent one.
No claim about the future forward orbit of $n$ is used.

## Attempt 1: charge a loss at the first tail mismatch

The proposed local step was that the first mismatch after the root's
digits end forces an increased inverse exponent, a killed row, or a
decrease in complete outgoing geometric mass. Such a charge, if it
could be accumulated at later mismatches, was intended to supply the
occupation rate.

The witness (4) defeats this step. At its cut, the rational template has
residue one modulo three and the integer has residue two. For any
$s>0$, the complete rows on the constant function are

\[
 \sum_{a\text{ even},\ a\ge2}(3/2^a)^s
    =\frac{(3/4)^s}{1-4^{-s}},\qquad
 \sum_{a\text{ odd},\ a\ge1}(3/2^a)^s
    =2^s\frac{(3/4)^s}{1-4^{-s}}.
 \tag{6}
\]

The integer row is larger by $2^s$. Every exponent is paid in (6).
All children of the integer cut exceed the finite killed set. The
comparison concerns $T_s1$, not $T_sV_s$: it must not be reported as a
comparison of the complete Green terminal-weighted rows.

**Post-mortem.** A zero digit distinguishes the integer from the
nonintegral periodic template, but it does not fix the sign of the
change in admissible exponents. The implication from mismatch to loss
is false. A blockwise replacement must allow cheaper branches as well
as more expensive ones.

## Attempt 2: let greedy repair bound the whole block

At a unit positive integer choose the smallest admissible exponent
whose child is not divisible by three. This rule gives an infinite
viable inverse path, but it need not minimize a later endpoint or
cumulative exponent sum. At the cut $x$ of (4), its first six exponents
and a competing literal word are

\[
 g=(1,1,1,4,4,4),\quad \sum g=15;
 \qquad h=(1,1,3,3,1,1),\quad \sum h=10.
 \tag{7}
\]

Every intermediate value of both words is a positive odd unit outside
the killed set. The endpoint for $h$ is smaller than that for $g$.
The corresponding geometric path weight is larger by $2^{5u}$.
Choosing a larger exponent at the third step makes later small
exponents available; the locally cheapest choice is not globally
cheapest.

More directly, from the same cut the word

\[
 c=(1,1,3,1,2,1,1,2,1,1,2,1),\qquad \sum c=17
 \tag{8}
\]

is a literal twelve-step continuation with every vertex outside the
killed set. The template's next twelve exponents sum to 19. Since
$3^{12}=531441>4\cdot2^{17}$, the actual word has $T_u$ weight
greater than $4^u$ and endpoint less than $x/4$. It therefore gives a
real contraction of the inverse endpoint, and an increase in inverse
path weight, after the original zero tail has been reached.

**Post-mortem.** A positive drift along a selected greedy path cannot
upper-bound the full inverse sum or even its largest summand. The
actual alternative (8) also defeats a universal positive tax for a
twelve-step repair block. These finite failures do not refute a bound
with an arbitrary root constant: finitely many bad blocks can be
absorbed in that constant. A replacement must control the actual
collection of continuations and elapsed time together.

## Attempt 3: treat matching digits as a nonrenewable reserve

Continue to index the rational template by its original phase even
after the actual path deviates. For an actual exponent $c_j$, put
$e_j=D x_j-r_j$. Its exact update is

\[
 3e_{j+1}=2^{c_j}e_j+(2^{c_j}-2^{a_j})r_j.
 \tag{9}
\]

When $c_j=a_j$ and $e_j\ne0$, its three-adic valuation falls by one.
The proposed repair was to count those decrements and charge every
increase to an expensive exponent. But the second term of (9) can
cancel low ternary digits even when $c_j<a_j$.

For (8), starting at the cut and advancing the template in parallel,
the exact valuations of $D x_j-r_j$ are

\[
 (0,1,0,0,0,0,3,2,1,0,3,2,1),\qquad 0\le j\le12.
 \tag{10}
\]

At steps five and nine, exponent one replaces prescribed exponent
two, yet the valuation increases from zero to three. Matching digits
are replenished at a cheaper edge. This happens after the original
root's zero tail and while the real endpoint drops by more than four.

The cancellation is not peculiar to this calculation. At any template
phase with $a_j=2$, choose a positive odd $x$ for which
$y=(2x-1)/3$ satisfies
$Dy-r_{j+1}=0\pmod{3^t}$, $t\ge1$. The required condition on $x$ is

\[
 2Dx=D+3r_{j+1}\pmod{3^{t+1}}.
 \tag{11}
\]

It has one residue class modulo $3^{t+1}$ and arbitrarily large
positive odd representatives. It gives $x\equiv2\pmod3$, whereas
$r_j/D\equiv1\pmod3$, so $v_3(Dx-r_j)=0$. One actual exponent-one
step creates at least $t$ matching digits. This general construction
does not locate the creation after a previous zero-tail crossing;
(10) supplies that additional property for the displayed witness.

**Post-mortem.** The root's finite ternary expansion is not a
nonrenewable reserve for later states. The affine subtraction in (9)
creates new matches; omitting it is the exact broken implication.
The identity retains the arithmetic but gives no signed accumulated
credit by itself. A rule charging only the number or length of matches
must be replaced by an estimate of their complete weighted law.

## The witnesses are not a finite exceptional set

Let $\ell$ be the multiplicative order of three modulo $D$, and choose

\[
 P=2K\,3^{15}\ell,\qquad
 v_t=2639+tP,\qquad
 n_t=\frac{\rho_0+3^{v_t}q}{D}\quad(t\ge0),
 \tag{12}
\]

where $q$ is the fixed integer in (4). The order exists since
$\gcd(3,D)=1$; no value or factorization of it is needed. Equation
(12) consists of positive odd integers because $3^P=1\pmod D$ and
parity is unchanged. By (5), $3^{v_t-1}<n_t<3^{v_t}$ and
$v_3(Dn_t-\rho_0)=v_t$.

Each integer follows the rational template through its own last
nonzero digit. Its cut has the same template phase as $x$, and is

\[
 x^{(t)}=\frac{r_{2639}+2^{4182+tPA/K}q}{D}.
 \tag{13}
\]

The powers of two have order $2\cdot3^{15}$ modulo $3^{16}$.
For completeness, $v_3(4-1)=1$, and cubing a number equal to one
modulo three raises the valuation of its difference from one by
exactly one; induction proves this order formula. Hence
$x^{(t)}=x\pmod{3^{16}}$. This retains every incidence in (7)--(8)
and every exact valuation in (10), since after $j\le12$ steps the
congruence still has precision $16-j$.

The real cut increases with $t$, and all the displayed continuations
increase with it. The balanced template has
$|A_j-jA/K|<1$, so $2^{A_j}/3^j>1/2$ for every prefix. Equation
(2) therefore makes even the smallest prefix vertex tend to infinity
with $t$. The family defeats these three local rules outside any
fixed finite set. It still varies the root with the delay and supplies
no fixed-root asymptotic counterexample.

## Complete occupation and the remaining link

For $W=V_s^r$, $u=rs$, L904 gives the convergent kernel
$B(n,z)=T_u(n,z)W(z)/W(n)$, row sum $\theta(n)$ and its normalized
law. The exact quantity remains

\[
 T_u^m1(n)=W(n)\mathbb E_n\left[
     \frac{\prod_{i<m}\theta(X_i)}{W(X_m)}\right].
 \tag{14}
\]

None of (6)--(13) bounds the conditional law in (14). In particular,
the complete geometric row (6) cannot replace its Green terminal
weights. The known Haar average cannot replace the law at a specified
integer either. The tested address mechanisms would have supplied
pathwise credit before averaging, and fail at actual integer paths.
They leave open an arithmetic estimate of the full weighted law,
including regenerated matches, changing words, and every later return.

The single-path checks remain valid inside that complete law. For a
literal path $x_0,\ldots,x_h$, its contribution to the right side of
(14) is exactly

\[
 W(x_0)\left(\prod_{j<h}\frac{B(x_j,x_{j+1})}{\theta(x_j)}\right)
 \frac{\prod_{j<h}\theta(x_j)}{W(x_h)}
   =\prod_{j<h}(3/2^{c_j})^u.
 \tag{15}
\]

Thus (8) supplies a genuine lower bound greater than $4^u$ for
$T_u^{12}1(x)$, with all Green factors accounted for. It does not
compute that path's normalized probability separately, or give an
upper estimate for the other paths. The finite delayed loss and the
finite value of $W(n)$ can still be absorbed in a root constant. The
missing common asymptotic credit is not decided by (15).

The exact stopping supplier is equivalent to L526. No converse from
L526 to the strict free-power or fixed-geometric premise has been
established, so the latter premises must not be called equivalent to
L526 on the strength of that weaker equivalence. The present tests
give no common strict exponent and no all-integer stopping policy.
They identify false proposed links and the exact remainder; they do
not declare the inverse family exhausted.

The evidence stores the short defining data of (4), (7), (8), and
(10) in `evidence/assets/integer_address.json` and reconstructs the
entire 2639-step integer path. It also retains the positive fixed
point one and the literal negative cycles through $-1$, $-5$, and
$-17$ as controls: an integral periodic template can agree forever,
so (3) requires its nonzero residual hypothesis. The infinite-family
argument is (12)--(13), not an extrapolation of a finite scan.
