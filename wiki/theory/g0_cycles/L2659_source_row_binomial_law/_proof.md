---
name: theory/g0_cycles/L2659_source_row_binomial_law/_proof
desc: "Full prime-power source-state admission, strict convex descent and the complete direct-binomial classification."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2659_source_row_binomial_law/_proof

***

Author-recorded proof, tier 0. Computational checks and the wider supplier gap are
in [[research/g0_cycles/trace_integrality/source_selection/_index|the source-selection argument]].

## Complete source-row binomial law

Let a primitive positive odd integer source satisfy

```text
m*x_i+b=2^e_i*x_(i+1), i modulo K,
A=sum e_i, D=2^A-m^K, S_0=0, S_(i+K)=S_i+A,
```

with positive letters, odd positive m and odd b. Fix 0<sigma<K and let
W_i=S_i-S_(i-sigma). Suppose the W_i take exactly w and w+g, g>0.
Set chi_i=(W_i-w)/g. For an integer t put

```text
v_i=e_i-(t/g)*(e_i-e_(i-sigma)),
H=2^g-1,
c_i=(2^(g-t)-1)/H             if chi_i=0,
    (2^g-2^t)/H               if chi_i=1,
y_i=x_(i-sigma)+c_i*(x_i-x_(i-sigma)).
```

The v_i are integers since e_i-e_(i-sigma)=g*(chi_(i+1)-chi_i).
Their total is A; their normalized prefixes are
S'_i=S_i-t*chi_i+t*chi_0.

**Full-algebra proof.** In B=Q[Y]/(Y^K-2^A), write

```text
rho_e(Y)=sum_i 2^S_i*Y^(K-1-i),
G_e(Y)=sum_i x_i*2^S_i*Y^(K-1-i),
b*rho_e=(Y-m)*G_e.
```

The last identity telescopes every actual source row, including closure.
Y-m is invertible because D is nonzero; rho_e need not be invertible. Set

```text
a=(2^(g-t)-1)/H,
c=2^(g-t)*(2^t-1)/H,
Gamma=2^(t*chi_0)*(a+c*2^w*Y^(-sigma)).
```

For chi=0,1, a+c*2^(-g*chi)=2^(-t*chi). Hence full coefficient
comparison gives rho_v=Gamma*rho_e. Comparing Gamma*G_e and applying
(Y-m)^(-1) gives exactly the displayed y_i. Thus
m*y_i+b=2^v_i*y_(i+1) at every phase and the states close. There is no
division by K, simple-root assumption or positive-root field projection.

**Exact prime-power condition from the one integer source.** For 0<t<g,
let h(g,t)=(2^g-1)/(2^gcd(g,t)-1). Either numerator of c_i has gcd
2^gcd(g,t)-1 with H. Powers of two are units modulo H. Consequently

```text
all y_i are integers
  iff h(g,t) divides x_i-x_(i-sigma) for every i.                (A)
```

This retains every prime power and phase. It does not assume target
integrality. It is a scalar-state criterion: the trace coefficients may have
odd denominators, with cancellation supplied by actual source differences.
It does not assert coefficient integrality.

**Positivity and rank.** For 0<t<g, each c_i lies strictly between zero and
one, and v is a letterwise convex combination of e and its rotation. Thus
v_i>=1 and y_i>0. Distinct phases of a primitive literal odd cycle have
distinct states: equal states force the subsequent valuations and states to
repeat. No paired source states can therefore both equal the maximum, and
every y_i is strictly below it. Once (A) holds the odd carry formula makes
each y_i odd, so v_i is its literal two-adic valuation. A primitive target
lowers the maximum; an imprimitive target lowers the original period. For
an ordinary source A<2K excludes the fixed word of all twos. Simultaneous
negation of states and forcing gives the negative ordinary controls with
the same absolute-rank comparison.

This proves admission, positivity, literal closure and rank in the stated
class. Existence of a qualifying window and t is still missing.

### The omitted determinant hypothesis

A proposed sufficient lemma assuming G|rho_e(3), but not G|D, is false: e=(1,3), G=5, sigma=1, g=2, t=1 has rho_e(3)=5 and
h=3 coprime to G, while v=(2,2) has rho_v(3)=7. Here D=7, not divisible
by G. The proof used 2^A=3^K modulo G at the wrap.

Requiring G|D repairs that sufficient version. For an actual source at
minimal forcing |D|/G, h coprime to G is sufficient but not necessary for
(A). For ordinary m=3, g=2,t=1 and g=6,t=3 remain unconditional sufficient
cases because h is 3 or 9 and 3 does not divide D. The sentence claiming
these are the only unconditional gaps over realizable sources is not needed
and is not established here.

### First tests

the research evidence helper `binomial.py` checks the formula, (A), every literal row and strict
maximum decrease on every two-window interpolation in these ranges:

| multiplier and range | primitive sources | interior candidates | integral images | additions beyond the unit-denominator guard | candidates with gcd(K,A)>1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3, K=2..7, K<=A<=2K+1 | 1338 | 620 | 559 | 13 | 178 |
| 5, K=2..5, 2K<=A<=3K | 716 | 482 | 445 | 29 | 222 |

All checks passed; the old 546 and 416 admissions survive. These are
changed-forcing/control sources, not nontrivial ordinary positive examples.

For m=3,b=35, e=(1,1,1,5), x=(13,37,73,127), G=5, take
sigma=2,g=4,t=2. Although h=5 shares G, (A) constructs
v=(1,3,1,3), y=(25,55,25,55), reducing primitive period four to two.

Prime powers cannot be replaced by first-order tests. For m=5,b=129,
e=(1,1,7), x=(13,97,307), sigma=1,g=6,t=3, h=9, the differences
(-294,84,210) are all divisible by 3, not by 9. The literal rational image
v=(4,1,4), y=(137/3,67/3,361/3) is not integral.

The actual five-map control e=(1,1,5), x=(13,33,83), sigma=1,g=4,t=2
gives v=(3,1,3), y=(27,17,43), a rotation of the maximum-43 cycle. Its
source differences are divisible by 5. The least five-map word (1,3,3)
fails its g=2,h=3 difference condition.

## Classification of direct binomial images

**Three-point lemma.** An affine function f(x)=a+b*x taking three distinct
positive powers of two to positive powers of two is constant or proportional
to x. A common positive scale on the outputs makes no difference.

Normalize the increasing inputs to (1,2^r,2^s), 0<r<s. With positive
slope normalize outputs to (1,2^u,2^v), 0<u<v. Collinearity requires

```text
(2^s-1)/(2^r-1)=(2^v-1)/(2^u-1).
```

The left ratio is strictly between 2^(s-r) and 2^(s-r+1), the right
between 2^(v-u) and 2^(v-u+1). Hence s-r=v-u=d. Subtracting 2^d
gives (2^d-1)/(2^r-1)=(2^d-1)/(2^u-1), so r=u,s=v and the normalized
map is the identity. With negative slope the normalized outputs decrease
as (1,2^-u,2^-v); their secant ratio is less than 2, while the input ratio
is greater than 2. This is impossible. Zero slope is the constant case.

Apply this to a+c*2^-W_i. It handles every three-or-more-valued
window set, not only equally spaced ones. A genuine direct binomial word
image requires two window values. Their two output factors have ratio
2^-t for an integer t, giving exactly the displayed two-window word formula. A
monomial prefactor rotates and dyadically rescales. This argument uses the
full Y coordinates, so it retains all count gcds. The exact finite check tests
784 normalized triples; the proof carries the unbounded quantifiers.

**Direct-binomial rigidity on {1,2}.** Adjacent window sums differ by
-1,0,1, so their attained values form an interval of integers. Three
values force a rotation by the lemma. Two values have gap one. The
rotation difference has both signs; positivity of 2-t and 1+t forces
t=0 or t=1. These are the source and its rotation. This does not restrict
an intermediate vector that is not a word.

For consecutive letters {c,c+1}, every integral point of the convex
hull of rotations is a rotation: in each coordinate, an integral average
of c and c+1 is an endpoint, so all positively weighted rotations agree
in every coordinate.
The linked research contains an explicit counterexample to extending
this statement to all dyadic multipliers.
