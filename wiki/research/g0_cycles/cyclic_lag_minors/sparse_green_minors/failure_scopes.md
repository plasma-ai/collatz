---
name: research/g0_cycles/cyclic_lag_minors/sparse_green_minors/failure_scopes
desc: >-
  Exact quantifier and component counterexamples, declared minor-family failures, and the remaining source-conditioned repairs.
tags: []
sources: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:10:49Z
---

# research/g0_cycles/cyclic_lag_minors/sparse_green_minors/failure_scopes

***

## A closed-source bound is not a full-context bound

Substituting forward rows gives polynomials in $\mathbb Z[1/2][X]$;
declared past rows enlarge this to $\mathbb Z[1/6][X]$. Different
cyclic cuts may differ by a multiple of the closing defect $DX-cS$.
These normal forms do not expand the domain on which a real estimate
has been proved.

For the closed unit word $(1,1,3)$, the labels are $(19,31,49)/5$.
The actual-row form $13x_0-8x_1=X-4$ has value $-1/5$ and nonzero
subunit norm. Yet the window $0<X<5$ contains the ordinary integer
$3$ in the exact first-row class $X\equiv3\pmod4$, and there
$|X-4|=1$. The closed-source value does not imply a strict bound for
all class integers in that window. This counterexample refutes that
domain-changing inference, not a correctly quantified root-count lemma.

The valid elementary statement requires the bound on every integer
of the stated class and window. Such an integer-valued polynomial
must vanish at each of those integers. A separate proof that these
zeros cannot be cycle minima is useful, not circular: the retained
$1471\to797$ unit descent provides one such independent guard.
No theorem that one-variable substitution forbids source-conditioned
selection or guarded-root arguments has been obtained.

For a positive reduced rational $n/q$ with denominator prime to six,
and $2^N>n$, its least positive representative $r$ modulo $2^N$
satisfies $r>n/q$ exactly when $q>1$. If $r\le n/q$, then
$0<rq\le n<2^N$ and $rq\equiv n\pmod{2^N}$, so $rq=n$ and
$q=1$. This is a wordwise test, not a uniform structural supplier.
The least positive representative is not literally a negative ordinary
source; negative controls require an oriented interval or negation.

## Component, trace and sum shortcuts

[[theory/g0_cycles/L2966_full_cycle_quotient_algebra/_index|The full quotient algebra]]
is essential when its polynomial is reducible. The $(1,3)$ word has
nonintegral root $5/7$ but integral single component $9+5\sqrt3$.
Even the correct full trace only detects whether $q$ divides $A$;
the root $19/5$ has integral trace $279$.

An integral sum of labels also does not force ordinary labels. The
word $(1,1,2,4,3)$ has labels $(5,17,35,31,7)/19$, while the reversed
word has labels $(211,91,23,41,109)/95$. Both sums are exactly five.
The equality of sums is consistent with reversal, but supplies no
integrality transfer for the individual labels. These finite tuples
are independently reconstructed by the evidence.

For the first $306$-state word in its stored orientation, the prime
$929$ divides $D$, with orders $464$ and $928$ for two and three.
The closed subgroup walk $\sum_i2^{B_i}3^{-i}$ is $74\pmod{929}$,
not zero. A crude cyclotomic height criterion $(Kt)^{\varphi(t)}<p$
cannot help when $t$ is a common multiple of the orders of two and
three. Put $d=\operatorname{ord}_p(2)$; then $d\mid t$ and
$p\mid\Phi_d(2)$. The product over primitive roots of unity gives
$p\le\Phi_d(2)\le3^{\varphi(d)}\le3^{\varphi(t)}$, since
$\varphi(d)\le\varphi(t)$ for $d\mid t$. This conflicts with that
criterion when $Kt\ge3$. In the $929$ test one uses $d=464,t=928$;
one must not replace $\Phi_d$ by $\Phi_t$ without justification.
This rejects that crude height criterion, not every cyclotomic norm
or representation of the walk.

## Declared finite families

All comparisons use exact arithmetic and the minimum rotations of the
first two $306$-state words; they are not bounds for all possible masks.

| Family | Declared domain | First source | Second source |
| --- | --- | --- | --- |
| Equal-clock block pairs | Lags $1$ through $12$, all phase pairs with equal block weight | $91944$ nonzero; minimum norm $>1$ | $91929$ nonzero; minimum norm $>1$ |
| Unequal-clock forms | Both lengths in $\{1,2,3\}$, all distinct phase pairs | $419985$ nonzero; a subunit form | $419985$ nonzero; minimum norm $>1$ |
| Alpha-basis quadratic minors | Both gaps in $\{1,2,3\}$, every column base | $4365$ nonzero; minimum norm $>37000000$ | Same count and lower bound |
| Regular Green cubics | Rows $(0,h,2h)$, columns $j+(0,s,2s)$ modulo $A$, $h,s\in\{1,2,3,5,8\}$, every $j$ | $10940$ nonzero, $1185$ zero; no subunit | $10947$ nonzero, $1178$ zero; no subunit |
| Adaptive Green cubics | Rows $(0,u,v)$ and columns $j+(0,s,t)$, each pair in $\binom{\{1,\ldots,12\}}2$, $-12\le j\le12$ | $102388$ nonzero, $6512$ zero, $59$ subunit | $102600$ nonzero, $6300$ zero, $8$ subunit |

All normalized Green factors are retained; the matrix entries are
explicit actual-label multiples. The useful selected witnesses from
the last family are recorded with their charged contexts in
[[theory/g0_cycles/L2963_three_cubic_context_certificates/_index|the three cubic certificates]].
The third retained word has a larger minimum and its own successful
cubic, so it is a stress test rather than a counterexample to that
construction.

The first degree repair adds one row in $[-6,24]$ and one column in
$[-12,12]$ to each selected cubic, excluding repeats and retaining only
differences inside its already declared context. Each form uses the
exact sparse cofactor identity and its full fixed divisor.

| Source | Borders | Zero | Positive-coefficient forms | Subunit certificates | Best ceiling |
| --- | ---: | ---: | ---: | ---: | ---: |
| First | $533$ | $0$ | $533$ | $8$ | $28988480897/2276543$ |
| Second | $202$ | $8$ | $135$ | $7$ | $4353116377/366439$ |
| Third | $252$ | $0$ | $224$ | $0$ | $22897207/7153$ |

No source's ceiling improves over its selected cubic. This rules out
improvement by the declared border family on these inputs, not all
quartics or arbitrary degree. The subsequent paid column repair reaches
the sharp least-residue ceiling within its explicitly stated affine
class; it still needs a source-height supplier.

Repeated-block contexts of total length at most $40$ on the first word
give $258$ repetitions, $55$ with the tested internal nesting. Pulling
each exact threshold to the root through both affine directions gives
a best height below $65$, far below the actual minimum above $1438$.
The two-block family theorem remains valid, but this finite nested
implementation does not cover arbitrary switching words.

## Failures and live repairs

| Link | Missing input and standing | Exact control or limit | Repair still open |
| --- | --- | --- | --- |
| Uniform cubic strictness | Unknown simultaneous height/divisor gain | Canonical nonzero cubic has norm greater than $22$ on both large controls | Adaptive charged contexts with a justified source height |
| Ordered-mask nonvanishing | False without additional selection | $c^2(5m-19c)/972$ vanishes on $(1,1,3)$ at $m=19/5$ | Select a positive cofactor, as the canonical cubic does |
| Whole norm or one small coefficient | The tested normalization fails | All normalized coefficients are scaled positive labels; whole norms have over $15000$ numerator bits | Selected minors with paid indices |
| Positive wrap circulation | False for raw increments | Both extension orders satisfy exact zero circulation | A source-conditioned potential using more than digit increments |
| Carry-range termination | False for the stated general hypotheses | Literal $306$-state clearing has $t_0=0$, $304$ positive quotients and every unit-range carry | Use $c=1$ and all actual ordered residue constraints |
| Full-context affine height beyond $r$ | False within the monotone positive-affine criterion | $G\mid ar+b$ forces $(G-b)/a\le r$ | Guarded roots or additional closed-source estimates |
| Closed-source guard cover | Unknown, not refuted by an open-path construction | Arbitrarily long ones obstruct a fixed horizon for open paths | A height-dependent cover using closure and paid repetition |
| Interior strict ordinary target | Unknown | $D_2/\gcd(D_2,\kappa)$ remains; an ordinary suffix target can be trivial | Unit-specific divisibility and nontriviality, or a different target |

The best tested continuation is the all-phase unit carry construction,
with the offset excursion as its first adversarial test. Nothing in
these failures authorizes a full-method impossibility claim or a
mathematical resolution of the target.
