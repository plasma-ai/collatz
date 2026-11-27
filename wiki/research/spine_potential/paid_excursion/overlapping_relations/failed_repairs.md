---
name: research/spine_potential/paid_excursion/overlapping_relations/failed_repairs
title: "Failure points and scope of the finite repairs"
desc: "Exact product, shift, degree-count, effectiveness and persistence failures without an asymptotic impossibility claim."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Failure points and scope of the finite repairs

***

For every nonzero-source original relation,

    16^h <= |phi(c)| <= ||c||_infinity sum_(j<=K) X_j
          < (K+1)||c||_infinity(m+1)(81/16)^K.         (F)

Thus on every individual m with infinitely many normal indices,

    liminf_normal log M_h/h >= log(256/81).

It follows that the universal conditional assertion L11426 is equivalent to
the nonexistence of positive coefficient survivors, using L11425 for its
unbounded normal set. This is not a counterexample to L11426: no positive
survivor has been exhibited. The universal conditional rate remains OPEN.
The same vacuity observation applies to any proposed universal contradictory
supplier. It changes its classification, not its truth value or feasibility
as a proof by contradiction.

Assertions that the finite instrument is universally exhausted
or that no better joint consumer exists are not proved at that scope. What is
proved is (F), and what was observed is that some finite wide witnesses are
near its projected-source floor. A source-dependent asymptotic estimate,
different functional, or new nonlinear construction is not ruled out by this.

## 3. Horizon locality: implication PROVED; ineffectivity inference FALSE

In this paragraph T(h) denotes a finite horizon function. The following
explicitly quantified hypothesis U implies its stopping bound.
If uniform constants satisfy

    delta=log16-tau-kappa log(81/16)>0,

and every positive m surviving beyond T(h) supplies a nonzero relation with
K<=kappa h+c1 and height<=exp(tau h+c2), then (F) forces

    delta h < log(m+1)+log(kappa h+c1+1)+c2+c1 log(81/16).

Choosing h beyond this inequality gives sigma(m)<=T(h). With specified
computable constants and computable T this is an effective bound. The required h has logarithmic scale in m with these fixed constants. The exact first-dip computations
give sigma(27)=59 and sigma(63728127)=376. At h7 and h46, respectively, the
zero-constant diagonal supplier needs tau at least approximately 0.377636 and
0.676374. These decimal numbers are diagnostics for the exact logarithmic
inequality.

The following deductions do NOT follow:

1. A per-source theorem automatically has constants uniform in m, or a modulus
   independent of m. The quantifier exchange is invalid. For example, the
   elementary predicates h>=m hold eventually for every m with computable
   source-dependent threshold, but have no threshold uniform over m.
2. An effective bound is impossible, or a proof must use survival beyond every
   computable horizon. There is no such noncomputability theorem here. If all
   coefficient stopping times are finite, the algorithm that simulates all
   starts m<=M until their first dip computes their finite maximum B(M).
   Thus an unspecified computable uniform bound follows already from total
   coefficient stopping. A prescribed logarithmic or otherwise small bound
   carries additional quantitative content, but is not forbidden.
3. The U-form is *strictly* stronger in logical strength than L529. It implies
   the target and a particular quantitative conclusion. No separation or
   nonimplication in the reverse direction has been proved.

The repaired statement is: a uniform finite-horizon supplier would prove the
corresponding quantitative stopping theorem. Its existence is OPEN. A source
dependent or ineffective theorem is also possible; no choice is forced here.


## 4. Two-scale attack and two repairs

### 4.1 Bare products: extra divisibility FALSE

For a linear relation c define

    L_c(i)=sum_j c_j 3^O_j Y_(i+j).

If its h rows vanish, L_c(i)=phi(c)/16^i for 0<=i<=h. Given heights h1<h2,
the product relation is homogeneous only through i=h1 and its original value
is exactly phi(c)phi(d). If phi(c)=16^h1 and phi(d)=16^h2, its 2-valuation
is exactly 4(h1+h2), not greater. The full original absolute-coefficient
price is the product of the two original prices. Primitive products have
content one by the elementary Gauss-content identity, so there is no free
division afterward.

The product check supplies exact actual-source witnesses:

| m | (h1,K1),(h2,K2) | source quotients | v2(product) | complete product-price bits above 16^(h1+h2) |
| --- | --- | --- | --- | --- |
| 27 | (5,8),(6,9) | 1,1 | 44 | 1.7701 |
| 27 | (6,9),(7,10) | 1,1 | 52 | 2.2937 |
| 31 | (5,9),(6,10) | 1,1 | 44 | 1.9682 |
| 63728127 | (10,14),(14,18) | 21866,308 | 99 | 28.3504 |

For the last row the extra three bits already occur in the two input source
quotients. They are not a joint gain. The first unpaid product residual is
nonzero in every case. For the first row it is 1216976/129140163 at i=6.
One may not transport the product through h2 using h1's exhausted relation.

### 4.2 Source elimination: source-zero, PROVED

With g=gcd(phi(c),phi(d)), the primitive reduction of

    (phi(d)/g)c - (phi(c)/g)d

has original evaluation zero. All four exact tests have content one and
zero source after elimination. More generally any integral combination has
source a phi(c)+b phi(d); eliminating that value cannot at the same time
retain a nonzero contradiction certificate. This does not prohibit a new
zero estimate using the relation, but such an estimate must be supplied.

### 4.3 Aligning endpoints: precision loss PROVED

Shift c by d<=h to starts d,...,d+K. After clearing only its required power
of 3, its coefficients at d+j are

    e_(d+j)=3^q c_j 3^(O_d+O_j-O_(d+j)),

and its source is

    phi(e)=3^(q+O_d) phi(c)/16^d.

It kills the first h-d original rows. If c is primitive, any new content is
a power of 3, so primitive reduction does not recover the lost 4d binary
digits. On m27,h6,K9 with phi(c)=16^6, shifts d=1,2,3 give source values
28311552,47775744,80621568 with valuations20,16,12, against24 originally.
These are full source-weighted shifts, not resets to the later source.

**Post-mortem:** products, source elimination and endpoint alignment do not
supply the multiscale gain. An actual relation linking different scales is
still needed. This is a failure of these concrete operations, not a theorem
against all Roth-type arguments. No Roth zero estimate is imported.

## Dependent formal polynomial constraints

The assertion that degree d transport needs K>dh assumes
independence of constraints which are highly dependent. For example, at
m27,h5,K5 the primitive linear relation has a nonzero square. Its quadratic
transport is exact with K=h, not K>2h.

## Escape is required for differentiation

The evidence checks the differentiated recurrence at d=2,3,4 on a literal
all-odd window with original2^64-1 and checks the beta bound on510 complete
words of lengths1..8. For the formal all-odd extension,

    Y_n=(m+1)16^(-n)-81^(-n),

the power recurrence polynomial has roots
16^(-(d-k))81^(-k), k=0..d. Its differentiated recurrence annihilates Y exactly.
This tests the coefficients and normalization, not survivor nonrationality.

Removing escape is false. On the genuine negative fixed orbit m=-1,
Y_n=-81^(-n), so Y_n^d satisfies a first-order recurrence. Its differentiated
recurrence fails; for d2 its residual at n0 is -65/104976. The finite word
polynomial has the actual root X=-1 but is not identically zero. The negative
and native-five controls thus do not obtain an unauthorized exclusion.

**Open interface:** a finite source-zero polynomial obtained by eliminating
two window relations is known to vanish only over their overlap. ZD cannot
be applied to it as an eventual identity. ZR instead needs states exceeding
its complete coefficient threshold inside that same overlap, and enough
independent differentiated rows. No such length/height/escape supplier has
been proved; the bare product already fails immediately beyond its paid
overlap in the product control. This is the exact missing input to the multiscale repair.
The zero estimate is a tool for that input, not a replacement name for a proof.


## Analytic place balance and the real-boundary control

For infinitely many nonzero block carries, their bounded non-3 valuations and
bounded absolute sizes give

    R_infinity(G)=3^(liminf O_n/n),
    R_3(G)=3^(-limsup O_n/n), R_2(G)=1,

and the other finite-place radii are1. At zero coefficients the relevant
liminf/limsup can be taken over nonzero carries: monotonic O and the next or
preceding nonzero carry recover the same extremal slopes. Thus the product
of the local radii is at most one. This calculation is valid, but supplies
neither a strict Hankel gain nor an impossibility theorem for another tool.

Also, a finite positive limit L=lim16^n Y_n only gives the real Abel limit

    lim_(z up to16) (16-z)Y(z)=16L.

Calling this a meromorphic simple pole requires continuation not proved here.
The finite-pattern alphabet and coefficient survival alone do not force it.
Here is an explicit exact control, retained with exact finite checks in the evidence owner.

Let O_n be the least k with

    16*3^k >= 16^n(n+4)^2.

Then O_0=0 and a_n=O_(n+1)-O_n is2 or3, because successive target ratios
are strictly between9 and27. At block n use the word1100 when a_n=2 and
1110 when a_n=3. Their carries are5 and19. All shortcut prefixes have
coefficient at least one: block endpoints have

    (n+4)^2/16 <= lambda_(4n) < 3(n+4)^2/16,

and the odd steps precede the even ones within each block. Moreover

    5/[3(n+5)^2] < 16^n g_n <= 19/(n+5)^2.

Hence G(16) converges in the real numbers, while its real derivative from
below diverges. G is not analytic at16. The associated Y cannot have a
meromorphic simple pole there, since (16-z)Y=16m+zG would make G analytic.
The word is not eventually periodic: O_n/n tends to log_3 16, which is
irrational. Its formal normalized carry series is nonrational by L11424's
finite-projective-window implication, which does not need ordinary admission.

This is a formal word with a coherent 2-adic initial value, not an exhibited
ordinary positive survivor. Every finite prefix has a least ordinary source;
the tested source bit lengths at1,2,4,8,16,32,64,128 blocks are
3,8,16,32,63,127,256,511. They are different originals. No assertion that their
coherent 2-adic limit is or is not an ordinary positive integer is made.
The control refutes only the automatic analytic-continuation inference from
the stated local/real data. Ordinary-source admission remains essential.

A strict arithmetic gain or meromorphic continuation remains open. Finite
prime factorizations do not refute a survivor-subsequence valuation claim.
