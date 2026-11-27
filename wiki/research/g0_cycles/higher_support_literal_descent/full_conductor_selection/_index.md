---
name: research/g0_cycles/higher_support_literal_descent/full_conductor_selection
desc: "Full-admission buffered returns and source-certified carry menus, with exact failures of uniform suppliers and an open ordinary zero-residue link."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:11:52Z
---

# research/g0_cycles/higher_support_literal_descent/full_conductor_selection

[[research/g0_cycles/higher_support_literal_descent/_index|..]]

***

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of every nontrivial positive shortcut cycle]].
Choose a globally least hypothetical nontrivial ordinary cycle by
original primitive odd period and complete maximum. A source-paid,
fully admitted, nontrivial literal target of smaller rank would
contradict this choice. The
[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/_index|buffered-return theorem]]
supplies that target on explicit source grammars. Two distinct links
remain open: a general ordinary supplier even inside the $P/u$
language, and coverage of arbitrary ordinary source words.

The notation here is local: $u=12$, $v=122$, $P=uuvv$, $R=uvuv$.
For an exponent word use $K,A,N,D,G$ as defined in the
[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/_proof|self-contained full-admission proof]].
Here $D=2^A-3^K>0$, $G=\gcd(D,N)$, and ordinary admission has
$G=D$. A native forcing $b=D/G$ is a diagnostic of the constructor,
not a replacement for the ordinary hypothesis.

## Whole argument and its current links

1. **Proved conditional reduction.** Choose the least original
   ordinary source. Do not repeat its word to improve the rank.
   A same-count target has primitive odd period at most the original
   period; a strict complete-maximum decrease makes the rank lower.
2. **Open coverage.** Prove that the least source is represented in
   one of the treated source languages, or construct a target on
   the uncovered language. No coverage theorem is assumed.
3. **Proved on stated grammars.** Smooth common charts in L10641
   preserve the whole $G$ and bound every target phase by the
   original maximum. They cover long runs, four-runs, two-buffer
   long runs and three separate short-run buffered families. Its
   mixed short-run contraction argument excludes another ordinary
   grammar directly.
4. **Proved conditional menu consumer.** On the remaining $P/u$
   sources, the safe menus below give complete-maximum descent
   for every selected word tuple. One weighted congruence modulo
   the entire $G$ supplies all phases and closure.
5. **Open supplier.** For an exceptional least ordinary source
   outside the solved grammars, prove that these menus, or a
   specified stronger source-conditioned construction, contain a
   tuple with weighted increment zero modulo $D$. Neither menu
   nonemptiness nor many choices proves this congruence.
6. **Proved conditional conclusion.** A supplied admitted target
   contains exponent one, hence is nontrivial at ordinary forcing,
   and contradicts leastness. This conclusion cannot be used before
   links 2 and 5 are paid.

The hardest remaining supplier is unknown here. Its logical strength
relative to the whole cycle target is not independently classified;
no strictly weaker keystone claim is made.

## Why the whole cancelled gcd matters

For a source packet $P$ beginning after counts $(k_i,a_i)$, put
$\rho_i=3^{K-k_i-10}2^{a_i}$. With
$C_P=148813$, $G_P=6487$ and
$H=C_P+5G_P=181248=2^{10}\cdot3\cdot59$, shifted composition gives

$$N+5D=H\sum_{i:P}\rho_i,\qquad
G=\gcd\left(D,59\sum_{i:P}\rho_i\right).$$

Indeed a $u$ packet has zero shifted carry $N(u)+5D(u)$, whereas
each $P$ contributes $H$. Equal-count replacements $P\mapsto Q_i$
give the exact independent carry increment

$$\Delta N=\sum_{i:P}\rho_i\bigl(N(Q_i)-C_P\bigr).$$

The necessary and sufficient admission condition at the source's
native forcing is $G\mid\Delta N$. For an ordinary source it is
$D\mid\Delta N$. Checking only 59 loses every other cancelled
factor and its multiplicity.

The prescribed source $P^{21}u^{16}$ has $(K,A)=(242,384)$ and
$G=59$. Among supports of size at most three for $P\mapsto R$,
there are exactly 23 admitted supports, all triples. Only
$\{0,2,10\}$ and $\{0,5,9\}$ lower the complete maximum.
The admitted triple $\{1,3,11\}$ increases it. Thus admission
does not imply rank descent even on this initial source.

The following three sources all have the same counts $(242,384)$
but $G=41864099=59\cdot709561$:

```text
PuPuPuPPuPPPPuuuPuPPPPuuuPuPPuPPuPPuu
uuuuPPPPPPPuPPPuPuPPuuPuuuPuuPPPPuPuP
PuPPuPuuPPuuPuuPuPPPPPPPuPPuPuuuPuPPu
```

No nonempty $P/R$ subset is admitted at their entire $G$. This is
an exhaustive subset statement, rechecked by matching the two
halves of the weighted residue sum. It refutes universal native
supply by this two-choice dictionary. It gives no ordinary
countercycle and does not refute larger source-dependent menus.

## Safe menus determined by the original maximum

Work at the actual forcing $b$ and let $M$ be the complete source
odd maximum. For $0\le h<48144$, define

$$T_h(X)=(1+h/H)X+(5h/H)b.$$

At the actual input $x_i$ of each $P$, allow every positive word
$Q$ of counts $(10,16)$ satisfying

$$N(Q)\le C_P+h,\qquad f_Q(T_hx_i)<M
\quad\hbox{for every included prefix }f_Q.$$

There are only $\binom{15}{9}=5005$ candidate words before these
source-dependent tests. Negative carry increments are allowed;
their exclusion is a narrower experimental menu, not part of the
general definition. Keep every singleton $u$.

For a chosen $Q$, $L_QT_h\le T_hL_P$ follows exactly from
$N(Q)\le C_P+h$. Also $L_uT_h=T_hL_u$. The full composed target
has multiplier $3^K/2^A<1$. Therefore its closed boundary value is
at most $T_h$ of the corresponding source boundary: applying its
return to that upper value gives a value no larger than itself,
and the increasing affine contraction has its fixed point below
it. Propagate this inequality around all packets.

Every target $Q$ phase is below $M$ by its menu test. If $B$ is the
largest source packet boundary, the possible interior of an
unchanged $u$ is bounded by $(3T_h(B)+b)/2$, and

$$O(B)-\frac{3T_h(B)+b}{2}
=\frac{3(48144-h)}{2H}(B+5b)>0.$$

Here $O(B)=(243B+319b)/128=M$. The $u$ initial phase is smaller
than its interior because the target is positive. Thus every menu
tuple gives a literal rational target of strictly lower maximum,
including its complete seam. If in addition
$\sum\rho_i(N(Q_i)-C_P)=0\pmod G$, it is a positive odd integer
target at the original forcing. All words of counts $(10,16)$
contain exponent one, so an ordinary target is nontrivial.

This is a proved consumer, not a zero-residue existence theorem.
The exact positive witnesses and the complete finite failures below
are retained in
[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/evidence/_index|the reproducible evidence]].

## Tested failures and repairs of the menu supplier

On the first multifactor source above, the narrower nonnegative
increment band $0\le N(Q)-C_P\le10368$ has exactly 2090188800
tuples and 48 admitted lower targets. The meet-in-the-middle halves
contain 60480 and 34560 choices, so this count does not require
iterating over two billion complete targets. The same band has
explicit lower admitted targets on the other two sources. Their
retained witnesses establish existence; no exhaustive count is
claimed there.

The fixed narrow-band supplier fails on the source

```text
PPPuPuPuPuPuPuPuPPuPPuuPuPPuPPuuPPuPu
```

It also has $G=59\cdot709561$. The nonnegative band has 2064384
tuples and no admission. Allowing negative increments at $h=10368$
gives 4096000 tuples and still none; at $h=20736$ it gives 5764801
tuples and none. These are complete negative censuses. Increasing
the source-safe envelope to $h=31104$ gives an admitted lower
target, with maximum ratio approximately $0.96405145$. Values
$h=41472$ and $47000$ also have explicit successes. This repairs
the same failed source and rules out stopping at the first menu
obstruction.

The exceptional source $u^7P^{20}u^7P^2$ has $G=59$. The one-$P$
long-run formula produces a larger maximum there. Safe menus at
$h=10368$ repair it, and L10641's two-$P$ formula gives a uniform
repair with ratio approximately $0.98583786$. The mixed source
$u^4P^{11}u^8P^{12}$, with counts $(254,404)$ and $G=59$, cannot
combine the two separate one-buffer charts: their cross-images are
nonliteral. The wider safe menu at $h=47000$ does admit a lower
target on that same source, with ratio approximately $0.89658615$.

The universal chart fixtures include the same source
$u^{16}P^3u^{16}P^{39}$ with
$G=3122575=5^2\cdot29\cdot59\cdot73$. The long-run and buffered
constructions each preserve that full number, including $5^2$,
and lower the complete maximum. The four-run construction also
has a source $u^4P^{15}u^4P^{39}$ with
$G=56935=5\cdot59\cdot193$. These test several cancelled factors
simultaneously; their ordinary analogues follow from the proved
smooth-denominator argument, not from these finite examples.

## Exact obstruction for one-buffer common charts

This obstruction concerns a universal constructor on all positive
native $P/E_j$ sources, where $E_j=u^jP$. It is not an impossibility
theorem for an ordinary-conditioned selector or for larger packets.

Suppose a single smooth affine chart $T(X)=kX+\mu b$ gives literal
equal-count images $P\mapsto Q_0$, $E_j\mapsto Q_j$.
Put $c_0=N(Q_0)$ and $q=\mu-5k$. Composition forces

$$k=(c_0-6487q)/181248,$$
$$N(Q_j)=8^jc_0+59049(8^j-9^j)q.$$

Since $9^j-8^j$ is prime to six, smoothness and integer carries
force $q=a/3^c$ in reduced form with $0\le c\le10$.
Smooth $k$ is then equivalent to
$59\mid3^cc_0-6487a$. Also $k>0$: $D(E_j)<0$ and, writing
$\mu=c_0/6487-kz$, a nonpositive $k$ would make its image carry
negative.

The actual largest source boundary obeys $B>B_j=U^jz$. For a
$Q_0$ prefix $f(Y)=sY+t$, put $z_0=c_0/6487$ and
$\lambda=59049/65536$. Requiring nonnegative source-maximum
difference on this actual ray gives the exact upper bound

$$0<k\le\min_f\left\{
\frac{O_s}{s\lambda},
\frac{O(B_j)-sz_0-t}{s\lambda(B_j-z)}\right\}<11/5.$$

For $Q_j$ test $O(U^jX)-f(TX)$ on $X>z$; for $Q_0$ test
$O(B)-f(TL(B))$ on $B>B_j$. An affine function is nonnegative
on such a ray exactly when its slope and endpoint value are
nonnegative. Strict positivity on the open ray additionally
excludes the identically zero function.

The weak tests are necessary for a chart that lowers every native
source in this fixed-$j$ language. Sources $E_jP^m$ approach the
lower endpoints as $m$ tends to infinity. Sources
$E_j^nP^{n^2}$ have $D>0$ for large $n$ and approach unbounded
inputs at the last $E_j$ and its following $P$, since $L_{E_j}$
expands. A negative endpoint value or slope therefore gives a
finite positive rational countercycle; its native scaling gives
an integral counterexample to that universal native constructor.

The finite literal choices for $c_0$, the bound on $k$ and the
59 congruence give a complete coefficient interval, not a chosen
denominator-height cutoff. Exact enumeration yields:

| $j$ | Smooth coefficients | Literal common charts | Weak maximum charts | Strict charts |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 2649099 | 8614 | 18 | 0 |
| 2 | 7394878 | 4138 | 18 | 0 |
| 3 | 15356786 | 2558 | 18 | 0 |
| 4 | 25700566 | 1797 | 22 | 4 |
| 5 | 37390172 | 1277 | 18 | 0 |
| 6 | 49353033 | 1046 | 18 | 0 |
| 7 | 60981203 | 977 | 18 | 0 |

For every $j$, eighteen weak charts are actual phase shifts,
forward by 0 through 6 odd steps or backward by 1 through 11.
Their complete target cycles are rotations and have equal maximum.
Only $j=4$ has additional strict charts. The entry point regenerates
all 198825737 coefficients, independently redecodes every literal
candidate, and cross-checks $j=1$ by all 3978000 eligible literal
word pairs. This is author-recorded computational evidence, not an
independent review.

The obstruction's missing resource is the packetization. Enlarging
$u^jP$ to $u^jP^2$ changes the allowable chart denominators and
produces the successful L10641 families. Even these do not provide
an unrestricted whole-word rule: applying the four selected
two-buffer charts at all 21 $P$-following cuts of each of the three
multifactor sources gives respectively 40, 48 and 40 integral
image carries among 84 trials per source, but no literal target.
These are exact failed first tests outside the proved grammars.

## Repairs outside the common-chart packetization

Whole-source merging was tested before demanding any individual
short-run image. Fifty-two explicitly retained smooth charts each
lower the native source $u^{16}P^{21}$. Applied at every P-following
cut of each complete multifactor source, the fourth menu-failure
source and the seven-run counterexample, they give respectively
234, 112, 232, 329 and 1144 literal targets. Every target is admitted
at the entire original $G$, and every one increases maximum. Thus
whole-source merging alone does not repair those particular charts.

For convex charts $T_\theta=(1-\theta)\operatorname{Id}+\theta L^{-1}$,
an $u^jP$ image has carry
$N(u^jP)+\theta H(9^j-8^j)$. Smoothness and integer carry force
$\theta=t/3072$, $1\le t\le3071$, when an individual nonzero
$u^jP$ image must be integral. Testing these weights on whole words
at every P-following cut of the same five sources gives 31, 0, 18,
77 and 208 literal targets, all increasing the maximum. This is
not an exhaustive test of higher-denominator whole-word convex
charts; the successful two-buffer constructions use that freedom.

Variable interfaces provide another exact first test. Put

$$T_e(X)=(499X+135b)/472-e b/59,\qquad e\in\mathbb Z.$$

When $59\nmid b$, at an actual source boundary the admissible
errors satisfy
$e\equiv[(499x+135b)/8]b^{-1}\pmod{59}$, with oddness checked
separately. Exhaust every such error giving a positive odd start
below the original complete maximum, then follow its forced odd
trajectory for the original $K$ steps, requiring original total
$A$ and exact final closure. Intermediate packet counts and
intermediate error integrality are not required, so this test is
stronger than insisting on a fixed packetwise correction path.

On the three multifactor sources, the fourth menu failure, the
seven-run counterexample and $P^{21}u^{16}$, the numbers of starts
are respectively 8254, 11246, 10160, 8018, 8170 and 21733. None
closes below the original maximum at the original counts. The
retained entry point reruns this entire finite test. It refutes
repairing this particular slope by integer residue offsets on
those native sources, not every variable-interface construction.
At ordinary forcing these errors can parametrize all smaller
positive odd starts; their availability still does not force a
nontrivial return.

## Post-mortem and tested continuation

Full-$G$ preservation and all-phase descent are solved simultaneously
on the stated grammars. The new flexibility that succeeds is a
larger source packet together with a smooth common boundary chart;
native triple admission by itself and a larger coefficient search
inside the one-buffer class do not supply that flexibility.

For the remaining mixed or insufficiently buffered sources, use
the original maximum to select safe carry menus, permit negative
increments, and widen the envelope only within the proved margin.
The first tests already show that this escapes the three
multifactor subset failures, the fourth fixed-band failure, the
seven-run chart failure and the mixed four/eight-run failure.
The next mathematical input is a zero-residue existence theorem
using ordinary $G=D$ and those same source-dependent menus. An
unrelated native cycle, a smaller rational seed, or counts of
choices without residue control cannot supply it.

A second tested mechanism for other approaches is the direct
ordinary residue-floor comparison for contractive return languages.
Its first test works for $u^jP^{j+1}$, $1\le j\le7$, and fails
at the exact next multiplier, $u^8P^9$. A stronger source-dependent
choice of contracting blocks would have to prove contraction and
an entry bound below the corresponding positive residue floor.
No extension beyond the proved alphabet is asserted.

The controls remain the positive $3x-1$ and $5x+1$ cycles, negative
$3x+1$ cycles and ordinary base one; the proof states the precise
hypothesis each violates. Source positivity, ordinary integrality,
full admission and original primitive rank are all load-bearing.
L526 remains open.
