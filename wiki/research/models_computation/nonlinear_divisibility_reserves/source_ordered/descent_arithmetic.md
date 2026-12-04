---
name: research/models_computation/nonlinear_divisibility_reserves/source_ordered/descent_arithmetic
title: "Descent comparison and joint residue arithmetic"
desc: "Exact coefficient thresholds, a guarded finite base and a native residue counterexample leave uniform glide control open."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Descent comparison and joint residue arithmetic

***

Write tau for first strict descent and kappa for the first
time 3^{o_k}<2^k on the actual orbit. Put SP* for the assertion
kappa(x)<W*(x) for every x>=2^25, with W* defined below.
All universal conclusions on this page are author-recorded; the
finite base and arithmetic records are rebuilt by the owning evidence.

**PROVED.** At a finite first coefficient crossing k, write o=o_k,
A=3^o, Q=2^k, C for the actual affine carry, and rho=A/Q. The last
step is even, o=floor(k log_3 2), and 1/2<=rho<1. If p_t is the
zero-based position of the t-th odd step, survival before it gives
2^p_t<=3^(t-1). Thus

```text
C=sum_{t=1}^o 3^(o-t)2^p_t <= o*3^(o-1),
tau(x)>kappa(x)=k ==> x<=C/(Q-A)<=M(k),
M(k)=o*3^o/[3(2^k-3^o)].
```

The o=0 case is even-source halving and cannot be a delayed descent.
For o>=1, delta=k-o log_2 3 is in (0,1), and
1-2^(-delta)>=delta/2 gives

```text
0 < k/o-log_2 3 < 2/(3x).
```

If x>=4o^2/3, Legendre's criterion makes the reduced k/o an upper
continued-fraction convergent p/q. The usual convergent lower error
1/[q(q+q_next)] gives x<(2/3)q(q+q_next). If not, then
k>log_2(3)*sqrt(3x/4). A reduction of k/o does not justify writing
k=p; only k>=p is needed for the lower window bound.

**FALSE numerical lower bound:** 1.585<log_2 3. In fact
3^1000<2^1585. Use 15849/10000 instead. `evidence/util/attack_checks.py` obtains rigorous rational
intervals for log 2 and log 3 from

```text
log((1+z)/(1-z)) = 2 sum_{j>=0} z^(2j+1)/(2j+1),
tail after N terms <= 2z^(2N+1)/[(2N+1)(1-z^2)],
```

at z=1/3 and 1/2. The interval proves
15849/10000<log_2 3<1585/1000 and certifies each retained CF digit
by common integer part and reciprocal interval arithmetic. No decimal
CF prefix is treated as a certificate.

**PROVED totality of the exact window.** Defining M(k) for every k by
the integer power comparison for floor(k log_3 2), set
W*(x)=min{k:M(k)>=x}. This search is total: at k=10x,
3^(6x)<2^(10x), so o>=6x; maximality of o gives rho>1/3 and hence
M(10x)>o/6>=x. Thus W*(x)<=10x. For kappa(x)<W*(x), the source
bound forces tau(x)=kappa(x). No irrationality estimate is needed for
this implication or for computability.

**Correct record formulation.** Put Mbar(k)=max_{j<=k}M(j). SP*
is equivalent to saying that for every k with Mbar(k)>=2^25 there
is no integer

```text
2^25<=x<=floor(Mbar(k)) with kappa(x)>=k.
```

The coefficients must survive through k-1, not through k. The latter
wording misses the equality case kappa=W*. Equivalently, the maximum
of kappa(x) over 2^25<=x<=X is less than W*(X) for every integer
X>=2^25; W* is nondecreasing.

**Finite base, author-recorded computational result.** The C loop audited all
8,388,608 sources 3 mod4 below 2^25, using a boundary table constructed
by exact Python integer powers. Even sources have tau=kappa=1, and
sources 1 mod4 above 1 have tau=kappa=2. The loop rejects integer
overflow, an exhausted time cap, a missed glide, or tau!=kappa. Its
largest intermediate was 153148462601876, below the guarded uint64
limit. The maximum glide is 298 at 26716671. The only exceptions to
tau<=2h^2 in the full base are 27 and 31, with glides 59 and 56.

The correct crude records are floor(Mbar(22618))=30404188 and
floor(M(22619))=45086468. The value 30404188 occurs at index 21565, not 22619.

**The sharper bound is already in the corpus and in Terras's method.**
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/arithmetic|The existing extremal arithmetic analysis]]
proves the unique extremal first-crossing word and its exact threshold
D_k^*, where D_k^* is the maximum over first crossings of lengths at
most k. [[../library/terras_1976_stopping_time_problem/_index|Terras's stopping-time source]]
(Theorems 2.6 through 2.10) gives
the corresponding mini-max procedure. The crude M bound is not a new
improvement over that exact extremal theorem.

Replaying the exact extremal recurrence gives

```text
floor(D^*_(23672))=32525517 < 2^25,
floor(D^*_(23673))=58068030 > 2^25.
```

Consequently tau=kappa for every ordinary x>1 with kappa(x)<=23672:
a delayed descent would have x<=D^*_(23672)<2^25 and is ruled out by
the re-run base. This is an author-recorded finite arithmetic corollary
of the existing method, not progress on the unbounded glide gap. This does not change the standing or scope of L22.

**OPEN at the exact missing input.** SP*, or its analogue using the
larger exact-extremal window, requires a lower bound for actual positive
integer residue positions among never-dipped words. A count of words,
the extremal real threshold, and existence of arbitrarily large finite
realizers do not supply that bound. GC_W is also open. These are
sufficient full-C inputs, not verified weaker keystones.

## Joint residue and carry

For a first-crossing word w, write A=3^o, Q=2^k and C as above.
Its least positive ordinary source is

```text
r(w)=(-C*A^(-1) mod Q), using Q when the residue is zero,
Theta(w)=C/(Q-A).
```

Every other positive source is r(w)+lQ. Thus an integer delayed
descent exists for this word exactly when r(w)<=Theta(w), subject to
the halt exclusion. This is the joint residue/threshold input that a
proof must control. It does not replace one actual source by independently
chosen valuations.

**FALSE first simplification.** The word maximizing Theta need not be
the word minimizing r/Theta. The first discriminating test at length
seven gives

| Word | A | Q | C | Least source | Theta | r/Theta |
| --- | --- | --- | --- | --- | --- | --- |
| 1101100 | 81 | 128 | 85 | 59 | 85/47 | 2773/85 |
| 1110100 | 81 | 128 | 73 | 7 | 73/47 | 329/73 |

Both words are literal first-crossing words; they map 59 to 38 and
7 to 5, respectively. The threshold-maximizer gives no worst-case
integer-position test. Moving a one right raises C but changes r by a
modular inverse, so it need not improve the relevant ratio.

Post-mortem: optimizing only the real carry discards exactly the residue
position needed for the integer conclusion. Retaining both is credible,
but neither a monotonicity theorem for their joint ratio nor the required
all-length bound has been proved. Rather than increase a residue census,
the next construction reuses actual completed paths, with exact
source-to-image certificates and an intrinsic value on overlaps.

## Relationship to the other reserves

The [[theory/models_computation/L12010_finite_descent_closure/_index|finite descent comparison]]
is conditional on a global scalar rank and its valid envelope. For
L9927's odd-core F_2 a safe full-input bound is
sigma(x)<=2h(x)+2+P(h(x)+1), P(h)=4h^4+4h^3+3h^2.
It gives a corresponding GC bound, not SP*. Likewise the valid S_N
envelope gives its own GC assertion. No converse or strict logical
separation among these global assertions is proved here. A missing
proof of an implication is not a counterexample to that implication.
