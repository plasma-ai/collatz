---
name: research/g0_cycles/nonaffine_words/positive_convolution
desc: "Literal cyclic convolution, integer-spacing rank guards, exact constructions, and the open joint target selector."
tags: []
sources: []
created: 2026-10-27T13:22:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/nonaffine_words/positive_convolution

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/positive_convolution/evidence/_index|evidence/]]: Deterministic exact replay of convolution rows, integer-spacing guards, primitive periods and finite cone controls.

[[research/g0_cycles/nonaffine_words/positive_convolution/repairs|repairs]]: Exact scope of the failed statistical, binomial, subset, complement and local-regrafting repairs.

***

The target remains
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, no nontrivial positive ordinary cycle]].
Positive convolution supplies a literal non-affine word operation and a
conditional rank comparison. Its uniform ordinary-source coverage is
open. All results here are author-recorded, tier 0.

## End-to-end argument

Choose a globally least hypothetical nontrivial ordinary source under
the lexicographic rank (primitive odd period K, maximum M). Write one
primitive traversal w=(e_0,...,e_(K-1)), total A, extended prefixes S_j,
and D=2^A-3^K. Its exact fixed point is C_w/D, with
C_w=sum_j 3^(K-1-j)2^S_j, and ordinary closure is D|C_w. Positivity gives
D>0; multiplying the literal edges gives A<2K. No even-even or coprime
count assumption is imposed.

Construct nonnegative rational coefficients beta_t, whose denominators
are coprime to the full D, and periodic integer carries c_j. Their
labels sigma(j)=j-c_j must permute the residues modulo K. The required
literal equations are

\[
 Z_j=\sum_{t=0}^{K-1}\beta_t2^{S_{j-t}}
     =3^{c_j}2^{H_{\sigma(j)}},\qquad
 H_{i+K}=H_i+A,\qquad f_i=H_{i+1}-H_i\geq1.
\]

[[theory/g0_cycles/L2787_positive_cyclic_convolution_transport/_index|L2787 proves full-conductor transport and the source-conditioned inverse]].
In particular the target is an entire positive ordinary unit-forcing
orbit, with actual primitive period at most K. A<2K prevents it from
being a repeated trivial word.

For rank descent there are two alternatives. A smaller actual primitive
period suffices. Otherwise construct a nonrotation target satisfying
[[theory/g0_cycles/L2788_integer_spacing_carry_descent/_index|L2788's odd-integer spacing guard]].
With u_j=Z_j/3^(j+1), the exact target phase is

\[
 y_{\sigma(j)}=\sum_t\omega_{j,t}x_{j-t}+E_j,
 \qquad \omega_{j,t}=\frac{\beta_t2^{S_{j-t}}}{Z_j},
\]

where E_j is the finite signed sum of atoms crossing j under the full
lift sigma, divided by 3u_j. Let omega_(j,(r)) be the weights in
decreasing order and put delta_j=2 sum_r r omega_(j,(r)). The sufficient
guard is E_j-delta_j<2 at every phase. The stronger ordered variant uses
delta^ord_j=2 sum_t omega_(j,t)r(j-t), where r(i) counts the source phases
larger than x_i. Both exploit distinct odd integers in one actual orbit;
they are not rational maximum principles.

Carry span at most three guarantees the guard. Span at most four also
does so when every source exponent is at most three. Arbitrary spans
are allowed when the exact guard holds. A nonrotation output has
strictly smaller maximum and hence contradicts leastness.

**[GAP: joint ordinary selector.]** No theorem forces such a target,
carry assignment and coefficient vector from every least ordinary
source. The same full equation D|C_w must supply target positivity,
coefficient-denominator admissibility and either primitive-period loss
or the rank guard. These conditions cannot be supplied by separate
unrelated words. This universal least-source supplier is equivalent to
the win in the vacuous sense, not an independently confirmed weaker keystone.

## Exact constructions

### Unbounded paired word family

[[theory/g0_cycles/L2789_ternary_carry_descent_family/_index|L2789 constructs every word w=(1,B,2,1,3,B,2,3) with B over {1,3}]].
Put h=|B|+3 and b=sum(B)+6. The three summands
2^S_j+8*2^S_(j-1)+2^b*2^S_(j-h) give carries (2,1^(h-2),0)^2.
All target exponents are positive, and an ordinary source has a target
with strictly smaller maximum. The target may leave this language, so
the result excludes only a globally least source from it.

For B=(1), the source and target are
(1,1,2,1,3,1,2,3) and (1,2,1,2,2,2,1,3). The unique fixed-clock
synchronous prefix mixture has negative coefficients, while the
variable-carry construction is positive. Thus the constructor is not
confined to that synchronous class.

The evidence checks all 1023 B of lengths zero through nine and a
length-26 B with seven 3s, defined by
B_j=1+2*(floor(7(j+1)/26)-floor(7j/26)). The larger source and target
both have actual primitive counts (58,92), common reduced denominator
q=241631459895276264674893207, and maxima

\[
 \frac{287061582507910793547422371835}{q}
 \quad\longrightarrow\quad
 \frac{223160562812802365175418403063}{q}.
\]

This rational control has a large normalized minimum. It still does not
replace ordinary integrality in the coverage gap.

### Binary source beyond the small carry caps

Take

```text
w=(1,1,2,2,1,2,2,2), f=(1,2,1,2,1,2,2,2),
c=(14,11,7,12,11,0,10,15),
beta=(1654305/8388608,82117/1048576,105185/524288,755657/262144,
      269419/65536,396683/32768,20073/2048,986755/1024).
```

All coefficients are positive dyadic. The full conductor is
D=1631=7*233, and the modular multiplier sum_t beta_t 3^(-t) is 1001.
The reduced denominator drops from 1631 to 233: the factor 7 really
cancels. Both primitive periods are eight, with maxima
29887/1631 and 4201/233. The worst sorted guard is
1984895/1048576<2, and the worst ordered guard is -4599275/4194304.
Every forward, inverse and literal valuation row is retained. The
source is rational; this is a construction test, not a new ordinary
cycle or an ordinary-cycle exclusion.

A separate span-four test sends (2,2,2,2,2,1) to (1,2,2,2,1,3), with
c=(3,3,1,1,4,0) and beta=(5/64,0,3/4,0,15,68). Its rational maximum
increases from 3367/1319 to 3691/1319, despite the sorted guard -41/24.
This illustrates why the guard requires the integer hypotheses.

### Cancellation at p=186793 and an actual period change

Take w=(1^12,2,3,7), target f=(1,2,1,2,2)^3, and

```text
c=(0,2,0,2,0,2,0,0,3,0,2,1,0,2,1).
```

Let P_(j,t)=2^S_(j-t) and rhs_j=3^c_j 2^H_(j-c_j), with H_0=0.
The exact system P beta=rhs is nonsingular. Its fifteen coefficients
are positive, with common reduced denominator
256742180068097460927056593599679, coprime to D=2428309=13*186793.
The modular multiplier is 1307551=7*186793. The target denominator is
13, and its actual primitive period drops from fifteen to five.
The maximum changes from 2188171493/2428309 to 557/13. The compact
input above reconstructs every coefficient in the evidence; no cached
output is needed. This cancels p through the convolution and does not
count the length-fifteen presentation as a separate smaller cycle.

## Bounded feasibility and controls

For fixed w, f and c, solve the exact prefix matrix system, then test
coefficient signs and denominators. A singular matrix requires linear
feasibility; it is not an automatic rejection of that source. All
matrices in the stated finite tests are checked nonsingular.

For positive coefficients every successive ratio satisfies
2^(min e)<=Z_(j+1)/Z_j<=2^(max e). This necessary filter prunes carry
assignments before exact inversion. It never admits a row by floating
arithmetic. A carry cap R in the following table means every c_j lies
in {0,...,R}; all stated targets and label permutations are enumerated.

| Source and target set | Cap | Ratio candidates | Nonnegative vectors | Admissible vectors |
| --- | ---: | ---: | ---: | ---: |
| Eight-letter binary source above; all 784 nonrotation same-count words | 3 | 616 | 0 | 0 |
| Same set | 4 | 1776 | 0 | 0 |
| Same set | 5 | 4784 | 0 | 0 |
| Same set | 6 | 11560 | 0 | 0 |
| Same set | 8 | 54768 | 0 | 0 |
| Higher forcing-five period-17 cycle to all rotations of the lower one | 3 | 0 | 0 | 0 |
| Same pair | 4 | 374 | 0 | 0 |
| Native 3x-1 cycle through 17; all nonrotation same-count words | 8 | 351827 | 30149 | 0 |
| Native 5x+1 cycle through 17; all nonrotation same-count words | 8 | 405 | 405 | 0 |

All 37 primitive binary source necklaces with D>0 and lengths three
through nine likewise reject all nonrotation same-count targets at cap
three. The source count by length is (1,1,3,3,4,11,14). These are finite
rational controls. The span-fifteen witness repairs one bounded failure
without contradicting those enumerations or proving ordinary coverage.

The native 3x-1 cycle through 5 has no other same-count necklace. The
5x+1 cycle through 13 does have the larger-to-smaller construction
(1,1,5)->(1,3,3), with constant carry zero and beta=(4/5,0,64/5);
its integer maximum decreases from 83 to 43. The least retained cycle
through 17 is not excluded. Negative unit cycles are the reflected
3x-1 controls. Changed positive forcing d multiplies the crossing
correction by d, so the unit-forcing rank inequality cannot be copied
unchanged. The
[[theory/g0_cycles/L2790_positive_convolution_rational_maximum/_index|exact upward forcing-five move in L2790]]
is the control against dropping that qualification.

The two period-17 words, with forcing-five minima 347 and 187, are
fully retained in the evidence. They admit a source-conditioned dyadic
affine dictionary even though their small positive-convolution cones
fail. At their minimum unit-forcing anchors choose H_0(x)=(x+529)/16.
For source and target exponents e,f, recursively put
a_next=a*2^(e-f), b_next=(3b+1-a)/2^f. All seventeen rows
F_f H=H_next F_e, the inverse rows, and the return to (a,b)=(1,529)/16
hold exactly. A failure of a fixed-affine scan therefore does not rule
out all state-dependent affine dictionaries.

## Joint matching: a live construction test

Put rho=2^A/3^K>1 and r=2^(A/K). For each target phase i set
b_i=log_rho(2^H_i/3^i). If sigma(j)=i-K n_j, then

\[
 c_j=j-i+Kn_j,\qquad
 \log_\rho(Z_j/r^j)=b_i-j/K-n_j.
\]

Sorting fractional parts and choosing full-lap integers n_j tries to
put the required rows near a positive geometric ray of the source cone.
Floating logarithms generate candidates only; signs, denominators,
every literal row and the guards are checked exactly afterwards.
The retained discovery program also tests source-biased rays
Z^seed_j=2^S_j+epsilon*r^j at
epsilon in {0,1/32,1/8,1/2,2,8}.

For the eight-letter binary source, geometric matching supplies carries
(32,4,17,13,26,10,23,19) with positive dyadic coefficients and exact
sorted guard 4267397699819/8796093022208<2. The evidence independently
reconstructs this witness. On the period-17 forcing-five pair, the tested
geometric and source-biased matchings supply no guarded output. Those
finite discovery failures are not nonexistence certificates. They show
why constructing a target and proving its closure do not by themselves
supply the phase coupling needed by the rank comparison.

For fixed labels the ordered guard is the strict linear inequality

\[
 \sum_t\beta_t2^{S_{j-t}}
 [x_{j-t}+2r(j-t)-y_{\sigma(j)}+2]>0.
\]

The next link is to choose the target and carries jointly under these
inequalities and the full ordinary equation, or to derive an ordinary
arithmetic replacement for that selection. The tested label and lap
perturbations did not supply that coupling. A new source-only construction
must address it explicitly; selecting a convenient target first leaves
the hard implication open.

There is a compact target rejection independent of carry size. Let

```text
s=(0,1,0,2,1,2,1,2,2,2,2,2,1,2,2,1,1),
j=(1,1,0,3,1,3,2,2,2,3,3,2,2,2,2,1,0),
w=concatenate (1^s_i,2,2),
f=concatenate (1^j_i,3,1^(s_i+1-j_i)).
```

Both words are primitive with counts (58,92), reduced denominator
q=99230961571191723127, and maxima
141125919668033649868247/q and 157216235009724622854491/q.
Since delta^ord<=2(K-1), the ordered guard at the target maximum has
the uniform lower bound

\[
 E-\delta^{\rm ord}\geq \max y-\max x-2(K-1)
   =\frac{4777985722575116549766}{q}>2.
\]

Thus no positive convolution to this particular target passes either
guard, irrespective of its carries or coefficient denominators. A block
rank may value this target differently; the original rank here remains
(primitive period, maximum). This rejects a target, not every rewrite
of its source or the ordinary specialization.

## Standing and post-mortem

Transport, the conditional rank consumer and the ternary family are
proved at author standing. The broad rational maximum principle is
false. The compact binary and p=186793 constructions satisfy the exact
first tests, while the finite small-cap failures identify real limits
of those restricted constructors. Uniform ordinary coverage is unknown.
[[research/g0_cycles/nonaffine_words/positive_convolution/repairs|The repair record separates these limits from broader false inferences]].
The new consumer and the tested matching mechanism leave a concrete
continuing route; no no-go theorem for non-affine desubstitution is claimed.
