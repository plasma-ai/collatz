---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/quadratic_normal_squares
title: Bare normal squares and the selected quadratic source price
desc: Squaring normal linear or quadratic contact pays sign without an initial gap; an elementary weighted pigeonhole bound pays homogeneous quadratic price but leaves source escape at the same orders open.
created: 2026-10-29T10:45:00Z
updated: 2026-10-29T10:45:00Z
---

# Bare normal squares and the selected quadratic source price

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
All deductions here are author-recorded, without independent review or a
change to that target's standing. The square identities and homogeneous
price have complete arguments below. The selected source-escaping price
remains open. Finite witnesses are checked by the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/squares/_index|exact replay]].

Put $\rho=2/3$, $\alpha=\log_2 3$, $\beta=\alpha-1$ and
$\gamma=2-\alpha$. Use the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/literal_orbit_series|literal even-letter series]]
$F(z)=\sum_{\text{even letters}}2^E z^O$, with no extra leading one.
One unchanged positive integer supplies $C=x_0+1$, every coefficient,
and every endpoint. Its exact identity is

$$
 C+F_t(\rho)=\frac{x_t+1}{3^{O_t}/2^t},
 \qquad F(\rho)=-C\quad\hbox{in }\mathbb Q_2.       \tag{1}
$$

Here $F_t$ includes only the even letters before time $t$. The second
identity follows from the literal integral source recurrence; a family of
finite realizers cannot replace this one source.

## Exact squaring at the normal order

Let $m\geq2$, $r\in\{1,2\}$, and let

$$
 A(z,X)=\sum_{j=0}^r P_j(z)X^j\in\mathbb Z[z,X],
 \quad \deg P_0\leq m-1,\quad \deg P_j\leq m-2\ (j>0),
 \quad A(z,F)=O(z^{2m-2}).                         \tag{2}
$$

Define $Q=A^2$ and $n=2m-1$. Then $\deg_X Q\leq4$,
$\deg Q_0\leq n-1$, and $\deg Q_j\leq n-2$ for $j>0$.
Indeed a nonconstant component contains at least one nonconstant input
component, so its degree is at most $(m-1)+(m-2)$.
Contact is at least $4m-4=2n-2$. The extra degree allowed for the
constant component is essential.

With the full weighted norm
$\|A\|_{\rho,1}=\sum_{j,a}|[z^a]P_j|\rho^a$, the exact identities and
bounds are

$$
 I_A=3^{m-1}A(\rho,-C),\qquad
 I_Q=3^{n-1}Q(\rho,-C)=I_A^2,                     \tag{3}
$$

$$
 \|Q\|_{\rho,1}\leq\|A\|_{\rho,1}^2,\qquad
 \|Q\|_1\leq\|A\|_1^2.                            \tag{4}
$$

Thus there is no extra ternary factor, source factor or first-jet
multiplier. Positivity is exactly the condition $I_A\ne0$.
By (1), normal contact makes $I_Q$ an integer divisible by
$2^{2n-2}$. A strict full coefficient saving below $\gamma n$,
together with nonvanishing at those same orders, contradicts

$$
 2^{2n-2}\leq I_Q
 \leq 3^{n-1}\max(1,C^4)\|Q\|_{\rho,1}.           \tag{5}
$$

The source constant in (5) is never discarded.

## Qualitative even anchors without an initial-gap condition

For a linear input $A_M=Xq_M-p_M$, remove its common initial $z^v$
and put $m=M-v$. The normalized form has contact at least
$2m-2+v$. Its cleared source integer is $I_A$, whereas the
original cleared integer was $2^v I_A$; the original weighted norm
was $\rho^v\|A\|_{\rho,1}$. Both changes are payable.

Choose the common sign so that $q(0)=a>0$. Contact implies
$p(0)=c_0a$, where $c_0=F(0)$, so the square has

$$
 Q(0,X)=a^2(X-c_0)^2.                             \tag{6}
$$

This is a nonzero even anchor with cutoff one. It does not supply the
prescribed odd anchor or first-jet cutoff in the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/anchored_square_lifts|cubic construction]].
There is no condition on $h=\operatorname{ord}_0(F-c_0)$.

For nonrational $F$,
[[theory/g1_tower/L10462_normal_fixed_source_escape/_index|L10462 supplies cofinal fixed-source escaping linear inputs]].
Their normalized orders are unbounded. Otherwise their normalized
numerators and denominators would have bounded degree and contact
tending to infinity. Cross products of sufficiently late pairs would
then vanish identically, forcing one rational function to equal $F$.
Full tending-depth H1 supplies arbitrarily long coefficient zero gaps
and infinitely many even events. An eventually recurrent coefficient
sequence with such gaps is eventually zero, so $F$ is nonrational.
This proves qualitative cofinal positive even anchors without changing
the original source. It proves no price for them.

For a first exact instance, the seed-seven exit is $x_0=26$, $C=27$,
and its complete literal series begins $F=1+6z+56z^2+\cdots$.
At $m=2$, take $A=X-1-6z$. Then $n=3$,

$$
 Q_0=1+12z+36z^2,\quad Q_1=-2-12z,\quad Q_2=1,
 \quad I_A=-96,\quad I_Q=9216.                    \tag{7}
$$

Its initial gap is one. All twenty-one retained linear inputs satisfy
(2)--(4), including every initial-power and denominator factor. The
selected unit inputs at original orders $48,64$ have output weighted
logarithms about $47.605,86.112$, above their bare allowances
$39.429,52.710$. These are prices of those witnesses, not lattice
minima.

## An elementary homogeneous quadratic price

The following argument uses only a polynomial source envelope, which
can be derived directly without reciprocal-summability results.
On a divergent positive shortcut orbit every state is distinct, and

$$
 \frac{x_t}{3^{O_t}/2^t}
 =x_0\prod_{\substack{u<t\\x_u\ {\rm odd}}}
       \left(1+\frac1{3x_u}\right).              \tag{8}
$$

The $O_t$ distinct odd states, after sorting solely for this product
bound, are at least $2j-1$. Hence the logarithm of the product is at
most

$$
 \sum_{j=1}^{O_t}\frac1{6j-3}
 \leq O(1)+\frac16\log(2O_t+1).
$$

Since $x_t+1\leq2x_t$, (1) and (8) bound the literal mass through
odd position $L$ by $O_{x_0}((L+1)^{1/6})$. The bound also covers
the complete even cluster at position $L$: odd count stays fixed
during that cluster. This sorting does not replace the one orbit.

For $m\geq3$, let $B\geq1$ bound both this mass through $2m$
and its square. Thus $\log B=O_{x_0}(\log m)$. To build (2) with
$r=2$, take columns $(j,a)$, $j=1,2$, $0\leq a\leq m-2$,
and contact rows $m\leq l\leq2m-3$. There are
$U=2(m-1)$ columns and $R=m-2$ rows. Entries are nonnegative
integers satisfying

$$
 M_{l,(j,a)}=[z^{l-a}]F^j
 \leq B\rho^{-(l-a)}.                            \tag{9}
$$

The integral box $0\leq x_{j,a}\leq\lfloor H\rho^{-a}\rfloor$
contains at least $H^U\rho^{-\sum_{\rm columns}a}$ points. Each
image coordinate lies between zero and $UBH\rho^{-l}$, so the
number of images is at most
$((UB+1)H)^R\rho^{-\sum_{\rm rows}l}$. Here

$$
 \Delta=\sum_{\rm rows}l-\sum_{\rm columns}a
       =\frac{(m-2)(m-1)}2,\qquad U-R=m.
$$

Choose $H=\lceil2(UB+1)\rho^{-\Delta/m}\rceil$.
The ratio of the lower domain count to the upper image count is
at least $H^m(UB+1)^{-R}\rho^\Delta>1$. Two distinct points
therefore give a nonzero integral contact vector, with each
$|x_{j,a}|\leq H\rho^{-a}$.
Complete $P_0=-[P_1F+P_2F^2]_{<m}$. Its weighted norm is at most
$B$ times the total weighted norm of $P_1,P_2$. Consequently

$$
 \|A\|_{\rho,1}\leq(1+B)UH,\qquad
 \log_2\|A\|_{\rho,1}
 \leq\frac{\beta}{2}m+O_{x_0}(\log m).            \tag{10}
$$

Squaring at the **unstripped** order $n=2m-1$ gives the same
leading exponent $\beta/2$ in $n$. The strict native margin is

$$
 \gamma-\frac\beta2=\frac{5-3\log_2 3}{2}>0,
 \qquad 3^3<2^5.                                \tag{11}
$$

This proves homogeneous price. It does not ensure that $I_A\ne0$
or that the constant anchor is nonzero. A large common initial power
cannot be stripped at zero norm cost. The qualitative escape theorem
cannot be intersected freely with the cheap family.

On the restricted unit-reset face with all odd depths tending to
infinity, the number of preceding even events at position $l$ is
$o(l)$. Thus the coefficients of $F$, and of $F^2$ through
$2m$, have size $2^{o(m)}$. The unweighted box argument, with
the same dimension excess $U-R=m$, gives homogeneous full norm
$2^{o(m)}$, and so does squaring. Full H1 permits intervening shallow
runs; this coefficient bound is not asserted at that scope.

## Exact tests and the selected class still missing

Eight quadratic inputs are retained on two complete positive finite
sources, and two on a bounded nonliteral digit control. Each literal
family keeps its source unchanged across every tested order. The
following unit examples have primitive output content one:

| Normalized input $m$ | Output $n$ | Approximate weighted log norm | Approximate unweighted log norm | Bare allowance $\gamma n$ |
|---:|---:|---:|---:|---:|
| 33 | 65 | 4.018127 | 23.699439 | 26.977437 |
| 43 | 85 | 5.856522 | 27.694110 | 35.278187 |

In both cases the top coefficient of $P_0$ is a ternary unit.
When $3\mid C$, this certifies that the cleared $I_A$ is a ternary
unit, hence nonzero. These are candidate upper prices, with all content
retained. Their sources have 327 and 5152 bits respectively across the
two families; the full source price in (5) prevents a finite contradiction.
No asymptotic estimate or minimum price is inferred.

For a separate control take $y_0=-3$, choose $c_l=1$ if $y_l$
is odd and $c_l=2$ otherwise, and set
$y_{l+1}=3(y_l-c_l)/2$. This bounded series has
$F(\rho)=-3$ in $\mathbb Q_2$, but is not the literal series of
a positive orbit. At $m=24,48$, retained nonzero normal quadratic
forms with zero source value have respective weighted norms

$$
 \frac{23842384640}{31381059609}<\frac45,\qquad
 \frac{352799062581615001600}{8862938119652501095929}<\frac1{20}.
$$

Their vectors are retained and checked directly; no shortest-vector
claim is needed. The corresponding selected escaping squares are also
retained and obey the full source floor. Cheap homogeneous vectors
alone do not price the needed class.

The precise open supplier, called Q2-ESC, is: for every hypothetical
divergent positive orbit satisfying full tending-depth H1, find at one
unbounded set of the **same** orders $m$ an integral quadratic form
satisfying (2), $A(\rho,-C)\ne0$, and

$$
 \log_2\|A\|_{\rho,1}\leq(\gamma-\epsilon)m+o(m)   \tag{12}
$$

for some fixed $\epsilon>0$ along that orbit. A ternary-unit head
is sufficient, but not necessary. Its complete affine projection
index and representative cost must be paid. Adding a congruence to
the homogeneous pigeonhole argument does not do this: its cheap
vectors may all lie in the source kernel. An anchored variant must
also pay its anchor and any common initial-power removal.

Supplier (12) implies L527 through (3)--(5); L527 makes this
actual-H1 conditional supplier vacuous. It is not a strictly weaker
keystone and has no independent referee ruling. The separate native
unweighted interface is not supplied by (10). No equivalence with a
uniform formal-word statement or further recognized open problem is
established. The continuing task is a selected-class estimate using
ongoing literal ordered arithmetic, not a larger finite census.

## Conditional floors and controls

For a cut at clocks $E,p$, the cleared truncation value is
$-2^{E+p}(x_t+1)$. Its logarithmic magnitude minus binary valuation
is exactly $\log_2\operatorname{oddpart}(x_t+1)$. These deficits add
for nonzero products, not for signed sums. At the common denominator
three, the first two seed-seven truncation values are $-84,-96$;
their difference is $12$, and $8(-84)-7(-96)=0$.
Their deficits therefore supply no additive signed-sum rule.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/tail_duals_and_window_lifts|source-dual floor]]
is conditional on the hypothetical orbit. It cannot rule out constructing
a conflicting upper bound and thereby contradicting that orbit. No
impossibility theorem for all polynomials in $z,F$ follows.

The exact replay retains $\Delta(s)=9(s-7)/4096$. For the native
cycle $F=1/(1-2z),C=3$, the form $(1-2z)X-1$ is captured.
For the negative-three cycle $F=1/(1-2z^2),C=-9$, the analogous
$(1-2z^2)X-1$ is captured. Squaring does not exclude either;
negative-three also loses the positive-toll ancestry comparisons.
Multiplier five changes the normal allowance to $2-\log_2 5<0$
and fails the H1 closing margin. The square identity alone is
sign-insensitive; the native source and margin remain essential.
