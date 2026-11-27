---
name: research/g0_cycles/recursive_denominator_targets/marked_source_targets/companions
desc: "Coprime Kummer units, the all-cell algebra, exact module repairs and their finite coverage limits."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/recursive_denominator_targets/marked_source_targets/companions

***

The transport theorem is
[[theory/g0_cycles/L9078_complete_divisor_companions/_index|L9078]]. It retains
all prime powers of the closing divisor, including repeated presentations.
The missing input is a useful word-shaped target, not divisor transport.

## Coprime units and normalization

For $\gcd(K,A)=1$, let $\theta^K=2$, $d_i=KS_i-Ai$ and
$\alpha_w=\sum_i\theta^{d_i}$ in $\mathbb Z[\theta,1/6]$.
Negative $d_i$ need the localization. Normalize by
$\bar\alpha_w=\theta^{-m_w}\alpha_w$, $m_w=\min d_i$.
A quotient of normalized polynomials must be multiplied by
$\theta^{m_t-m_w}$ to become a raw quotient.

The following literal corrections are checked by coefficient arithmetic:

| source to target | multiplier of normalized polynomials | raw theta shift |
| --- | --- | ---: |
| $115\to133$ for $5x+1$ | $(1+\theta^2)/5$ | $4$ |
| $1212221222\to1212121232$ | $3/(1+\theta^2)$ | $-8$ |
| $1212122222\to1212121232$ | $3/(1+\theta^6)$ | $-4$ |

The last two pairs have $(K,A,D,G)=(10,17,72023,7)$, numerators
$201677,177485,155981$ respectively, and block counts $7,7,6$.
They are primitive because the counts are coprime.

For an integer $a\ge1$, put $g=\gcd(a,K)$, $m=K/g$, $\ell=a/g$.
The permutation of the $K$ roots under exponentiation by $a$ consists
of $g$ cycles of length $m$, giving
\[
\operatorname{Norm}(1+\theta^a)
 =(1-(-1)^m2^\ell)^g.
\]
It is a unit after inverting six precisely when $\ell\in\{1,3\}$
for odd $m$, or $\ell\in\{1,2\}$ for even $m$. The second list
contains an impossible coprimality subcase $\ell=2$ when $m$ is even.
For odd $\ell\ge3$, $2^\ell+1=3^j$ forces even $j$ modulo eight;
factoring $3^j-1$ gives two powers of two differing by two, yielding
$\ell=3$. For even $\ell$, reduction modulo three excludes a positive
$j$. Similarly $2^\ell-1=3^j$ has only $\ell=1,2$, by modulo eight
once $\ell\ge3$.

The exact inverse is
\[
\frac3{1+\theta^a}
=\frac3{1-(-1)^m2^\ell}\sum_{j=0}^{m-1}(-1)^j\theta^{ja}.
\]
At $K=5,a=3$ the alternating sum times $1+\theta^3$ is $9$, not
$3$. Nor is an arbitrary cyclotomic quotient a unit: at $K=5,a=2$,
$1-\theta^2+\theta^4$ has norm $13$. The factors $\theta^g-1$
for $g\mid K$ are units, since their norms have absolute value one.

## Word shape is a separate restriction

For coprime counts, the exponents $d_i$ have distinct residues modulo
$K$. Write the coefficient in residue $\rho$ as $2^{q_\rho}$.
For $1\le a<K$, multiplication by $(1+\theta^a)/3$ has positive
power-of-two coefficients precisely when its two incoming exponent floors
at every residue differ by one. This is
$2^u+2^v=3\cdot2^z$ if and only if $\{u,v\}=\{z,z+1\}$.

Put $r=-aA^{-1}\bmod K$ and $n=(Ar+a)/K$. The difference of
the incoming floors, indexed at a source phase, is the length-$r$
cyclic exponent sum minus $n$; the criterion is that every such sum
belongs to $\{n-1,n+1\}$. After the coefficient test, restore the
initial exponent zero and order residues by $\rho\mapsto\rho-A$.
If the successive lifted exponents are $d'_i$, the target exponents
are $(d'_{i+1}-d'_i+A)/K$ and must all be positive. The multiplier
must separately satisfy the unit condition to invoke exact gcd preservation.
These are exact criteria, with no existence conclusion.

## All-cell multipliers and the first repair

The algebra $B=\mathbb Z[1/6][z]/(z^K-2^A)$ retains the entire
word polynomial $P_w=\sum_i2^{S_i}z^{K-1-i}$, with literal recursion
$P_{\rm new}=zP+2^S$. Over the larger ring
$R_D=\{a/b:\gcd(b,D)=1\}$, any exact multiplier has gcd charge
$G\gcd(U(3),D/G)$. Rotation gives
$P_{w^{(j)}}=2^{-S_j}z^jP_w$, so this is precisely the coefficient
system of [[research/g0_cycles/synchronous_mixing/_index|synchronous mixing]].

All fixed source/target pairs in
[[theory/g0_cycles/L2445_binary_denominator_descent/_index|L2445's retained finite class test]]
are replayed: $206$ classes in $77$ cells.

| outcome | classes |
| --- | ---: |
| unique rational multiplier | 157 |
| consistent singular system | 27 |
| no rational multiplier for that pair | 22 |
| unique multiplier integral over $\mathbb Z[1/6]$ | 45 |
| unique multiplier integral over $R_D$ | 133 |
| unique multiplier a unit over $R_D$ | 107 |

The final three rows are subsets of the first, not a partition. Singular
systems are not labeled units or universal failures. The supplied targets
preserve $G$ exactly in $182$ cases and only preserve divisibility in
$24$, as permitted by L2445. Among $38$ repeated source presentations,
$11$ supplied targets do not lower original primitive rank. For example
$(12222)^2$ has primitive excess $4$, while target $1111125114$
has primitive excess $8$. This does not refute L2445's stated presented
block change. Root reduction and repetition of a strict root target repair
that rank issue in the marked-seed test.

For source $1111222222$ and supplied target $1111112224$, the unique
multiplier has a coefficient denominator divisible by $13\mid D=6487$.
Exhausting that same cell gives $39$ strict $G$-admitted target necklaces,
exactly two inside the $R_D$ multiplier module. One is
\[
1111222222\longmapsto1111131313,\qquad
P_t=\frac6{z+4}P_w,\quad G=13,
\]
with rank $(6,6,7789)\to(6,3,6605)$. The expanded multiplier has
only two and five in its denominators. The other target is $1112131312$,
with rank $(6,4,8225)$. The analogous fixed cells for $1112222222$
and $1122222$ have $164$ and $63$ strict module-admitted necklaces.
These are complete tests of the named repairs, not uniform coverage.

The [[theory/g0_cycles/L9079_conductor_local_multiplier_coverage/_index|twelve-letter separator]]
then shows that even the entire $R_D$ multiplier language can miss a
full-gcd fold. Its obstruction is visible already at $z=1$ modulo five.
The existing affine fold $(6x-1)/7$ extends to words over $1$ and
$22$ by replacing $22$ with $13$. Its complete identity is
$7N(t)=6N(w)-D$. When seven divides $D$, ordinary use still needs
an actual boundary state $x\equiv6\pmod7$.

The exact native pole $w=1^6 2^{10}$, $t=1^6(13)^5$ has
\[
D=24062143,\quad N(w)=102597313,\quad N(t)=84503105,
\quad G(w)=7,\quad G(t)=1.
\]
It defeats unqualified rational preservation. Actual source phases supply
a different successful marked return in [seed_repairs.md](seed_repairs.md),
but no ordinary pole-cancellation theorem follows.

## Bounded units and an all-unit control

A finite test allows products of at most three unit factors
$1\pm\theta^a$ and their inverses, $1\le a\le3K$, together with
arbitrary global powers of $\theta,2,3$ and a sign. Intermediate
polynomials need not be word-shaped. For each $3\le K\le16$, use
the least $A\in(K,2K)$ with $D>0$ and coprime counts. The complete
counts at height three are:

| $K,A$ | binary necklaces | sources with nonrotation companion | sources with strict companion |
| --- | ---: | ---: | ---: |
| $3,5$ | 1 | 1 | 1 |
| $4,7$ | 1 | 0 | 0 |
| $5,8$ | 2 | 2 | 1 |
| $6,11$ | 1 | 1 | 1 |
| $7,12$ | 3 | 2 | 1 |
| $8,13$ | 7 | 0 | 0 |
| $9,16$ | 4 | 2 | 2 |
| $10,17$ | 12 | 3 | 3 |
| $11,18$ | 30 | 4 | 2 |
| $12,23$ | 1 | 1 | 1 |
| $13,21$ | 99 | 7 | 5 |
| $14,23$ | 143 | 12 | 9 |
| $15,26$ | 91 | 15 | 13 |
| $16,27$ | 273 | 0 | 0 |

These are not bounds on all units. An actual all-unit failure is available
in cell $(4,7)$: the five necklaces $1114,1123,1132,1213,1222$ have
six-free absolute norms $343,23,7,7,1$. Thus $1222$ cannot have any
nonrotation unit companion. Its ordinary case is already excluded by its
own norm; it is not an ordinary-source counterexample.

A separate complete direct association test to the unique one-block
necklace in every positive coprime cell $K\le14$ checks $441$ binary
necklaces. Only $122\to113$ succeeds. Direct association covers any
sequence of unit moves to that same endpoint by transitivity, but says
nothing about other excluded endpoint languages.

## Native controls

The positive $3x-1$ cycles through five and seventeen have words $12$
and $1112114$. The latter has states $17,25,37,55,41,61,91$;
$1112113$ is the wrong cell. Complete companion tests explicitly visit
the correct words. Their negative $3x+1$ conjugates and the fixed point
$-1$ remain admitted at their native signs.

For $5x+1$, $115$ and $133$ have cycles $(13,33,83)$ and
$(17,43,27)$ and are unit companions. The reverse direction lowers
blocks and still ends at a genuine cycle. Positive one has word $2$,
which is coprime in counts but lies on $A=2K$. Word $22$ retains the
noncoprime boundary. The explicit unit windows use $1+2=3$; the strict
ordinary contradiction additionally requires positive unit forcing,
$A<2K$ and the legitimate unit-three base exclusions.
