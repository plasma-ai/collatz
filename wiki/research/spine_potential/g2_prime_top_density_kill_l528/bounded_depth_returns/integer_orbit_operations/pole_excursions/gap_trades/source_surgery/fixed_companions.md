---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/fixed_companions
title: "Fixed companions, changing centers, and certified returns"
desc: "Three repairs of early source acquisition: exact depth amplification, adaptive rational centers with paid history tests, and a finite-cap return reduction."
tags: []
sources: []
created: 2026-10-28T12:03:20Z
updated: 2026-10-28T12:03:20Z
---

# Fixed companions, changing centers, and certified returns

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/_index|early-source sketch]]
remains open at acquisition on one fixed ordinary original. The repairs
below retain that original, use its actual endpoints, and pay the entire
price. None asserts that a guessed inverse word occurs as an actual donor.

## A prescribed companion and its centered repair

The three signed quarter trades suggest $m_1=(n-3)/4$. This is a
positive integer when its elementary binary guard holds, but the affine
relation alone controls neither its future nor its full depth.
[[theory/g2_divergence/pole_excursions/L10371_quarter_companion_depth_amplification/_index|L10371 gives complete positive originals with $D_n(0)=6$ and $D_{m_1}(0)\ge9r-2$]].
They keep every prefix multiplier at least one through $3r+14$.
The failure occurs at the very next companion state:

$$
v_2(n+5)=3r+3,\qquad
v_2(T(m_1)+1)=3r.
$$

For those same originals, changing the center to $-5$ repairs the
construction: $m_5=(n-15)/4$ has full depth six and merges with price
$1/4$. This proves that the obstruction to the center at $-1$ is not
an obstruction to every source-dependent center. It also shows why a
center must be selected from additional source information. The suffix
in the construction pays the residual; merely recognizing a repeated
$110$ prefix does not supply that suffix on another original.

Allowing a finite initial delay does not contradict L10371. It abandons
the false initial envelope bound and again owes eventual H2 and divergence
for the same companion. The completion-cap reduction below is a precise
way to supply both without demanding a merge.

## References selected from the actual prefix

Let an expanding actual prefix have length $t$, $a$ odd inputs, and
constant $C$. Its negative fixed point is $-c_t$, where

$$
c_t=\frac{C}{3^a-2^t}>0.
$$

This permits an unbounded changing reference, rather than a fixed cycle
palette. On a divergent original it has the real limit

$$
c_t=\frac{P_t(K_t-n)-1}{P_t-1}
\longrightarrow\kappa(n)-n.
$$

There is an exact cost to its binary fidelity. In reduced form write
$c_t=A/B$. The actual endpoint equation gives

$$
2^t\mid nB+A,\qquad nB+A>0,\qquad
B\ge\frac{2^t}{n+c_t}.                             \tag{1}
$$

Indeed $\gcd(3^a-2^t,C)=\gcd(3^a-2^t,z_t-n)$, since $2^t$ is a
unit modulo $3^a-2^t$. Dividing by this gcd gives (1). Bounded real
centers thus require unbounded denominators along a divergent positive
original. They cannot be silently replaced by a finite rational palette.
The denominator growth is not itself a barrier to using them: a successful
construction would have to pay the changing residual.

A concrete selector rounds

$$
m_t=\operatorname{nearest}_{\mathbb Z}
       \left(\frac{n+c_t}{4}-c_t\right),            \tag{2}
$$

keeping positive values below $n$ and breaking a half-integer tie downward.
Every selected value is one actual integer, and its actual orbit is then
tested against the original's actual target window. Rounding pays the
ordinary source division; it does not pay an inverse word or make that
source follow the prefix used to choose the center.

The exact first tests stop their target window just before the original's
first loss of $P_t\ge1$. They examine all future visits of each selected
companion to this fixed target window; every tested companion reaches
the $1,2$ cycle. The results are:

| Original | Target clocks | Distinct positive choices in (2) | Choices with a strict merge |
|---:|---:|---:|---:|
| $2380354495$ | $0$ through $34$ | $5$ | $1$ |
| $15818159871$ | $0$ through $34$ | $4$ | $1$ |
| $14049157759$ | $0$ through $34$ | $7$ | $1$ |
| $27$ | $0$ through $58$ | $5$ | $0$ |
| $31$ | $0$ through $55$ | $4$ | $0$ |
| $703$ | $0$ through $80$ | $3$ | $0$ |

For the full-depth-six representatives of L10370 at $r=27,64$, the
selector chooses respectively eight and seven distinct positive sources
and finds the centered quarter companion in both cases. Thus actual-prefix
centers repair the examples that broke the prescribed center, but do not
give a universal acquisition theorem.

For $31$, the quarter selector misses the genuine $27\to31$ history.
The next repair replaces $4$ in (2) by the gains

$$
3/2,\quad9/8,\quad27/16,\quad81/64,\quad243/128,\quad729/512.
$$

It recovers $27$ at the first prefix of $31$, with center $c_1=1$,
gain $9/8$, and actual price $8/9$. On the hard signed fixture it
finds five further ordinary histories into target clock $34$, with full
prices $16/27,2/3,16/27,8/9,64/81$. Each selected word, as well as
the original quarter word, is absent from the entire actual future
after clock $34$. The choice of a paid history therefore continues to
require no donor occurrence.

This richer repair still finds no strict history in the stated windows
for $27$ and $703$. Here the absence is stronger than a failure of the
chosen gains: [[theory/g2_divergence/pole_excursions/L10372_certified_completion_return_compactness/_index|L10372 exhausts every possible positive competing source and all its future]],
with no bound on competing odd count or history length. The targets lie
outside the final cycle, so the finite source replays are all-future
certificates. These convergent originals do not refute a later or
divergence-dependent supplier.

An unlimited gain list does not solve the guard problem. The positive
gains $3^b/2^l>1$, with $l\ge b$, are dense in $(1,\infty)$.
To see this, put $\alpha=\log_2 3$, which is irrational by unique
factorization. Pigeonholing $0,\alpha,\ldots,N\alpha$ modulo one
gives a nonzero multiple within $1/N$ of an integer. Successive positive
multiples of that small rotation, in either direction, form a mesh of
size less than $1/N$ around the circle. The same mesh can start at an
arbitrarily large index. Thus $b\alpha$ modulo one is dense even for
arbitrarily large $b$; its integer part is absorbed in $l$, and
$\alpha>1$ ensures $l\ge b$ eventually. For any fixed
positive $c$ and $1\le m<n$, choosing a gain sufficiently close to
$(n+c)/(m+c)$ makes rounding return $m$. Consequently an unrestricted
rounded-gain selector can enumerate every smaller ordinary source.
Coverage of candidate integers still does not imply a profitable history,
bounded completion, or H2. This is the exact remaining input in the
changing-reference repair, not a prohibition on changing references.

As a finite first test of that unrestricted replacement, center $c=1$
and counts $1\le b\le32$, $b\le l\le\lfloor\log_2 3^b\rfloor$
already select every smaller positive source for $n=27$ and $31$.
Replacing $3^b$ by $5^b$ does the same. This verifies candidate coverage
and its lack of map specificity; it does not test or assume an inverse
history for each candidate.

## The strongest nonmerging replacement

[[theory/g2_divergence/pole_excursions/L10372_certified_completion_return_compactness/_index|L10372 gives a finite-certificate sufficient condition]]:
fix $B<\kappa(n)$ and one depth bound $D$. For arbitrarily large actual
cut clocks $t$, supply a positive ordinary $m$ with $K_t(m)\le B$ and
a complete finite certificate for $D_m(t)\le D$. Since $m+1\le B$,
one fixed $m$ recurs at unbounded clocks. Monotonicity then gives
$\kappa(m)\le B$ and excludes periodicity; ordinary integrality gives
divergence. The certified returns give H2. The choice $B=n+1$ is
already strictly below the completion of a divergent original.

The full-envelope certificate has no hidden future debt. It checks the
actual states $y_j=T^{t+j}(m)$ through an offset $h$ and verifies

$$
3v_2(y_j+1)-2j\le D\quad(0\le j\le h),\qquad
(y_h+1)^3\le2^{D+2h}.
$$

The decreasing factor $27/32$ bounds every later state. This certificate
exists exactly when the complete envelope is at most $D$.

Its first test separates certification from acquisition. The full initial
envelopes of $27$ and $703$ are certified after only three and nine steps,
yet their complete strict-history exclusions last through clocks $58$
and $80$. For the prescribed quarter companions of $27,703,15818159871$
and the $r=27$ delayed-trade representative, the finite completion cap
$B=n+1$ first fails at companion clocks $12,58,220,696$, respectively.
Thus arbitrarily late capped returns are not supplied by these finite
tests or by eventual entry into the shallow $1,2$ cycle.

The native signed cycle $5,7,10$ invalidates the positive monotone-cap
step. For the quinary map the natural pole coordinate is $3x+1$ and
the proposed tail estimate has factor $125/32>1$. These are explicit
control failures, not assumptions that an otherwise map-independent
candidate enumeration somehow converges only for $3x+1$.

The open link is now precise in two forms: acquire a profitable literal
history at an actual endpoint of the fixed original, or produce
arbitrarily late certified returns of actual companions under one strict
completion cap. The repaired selectors and finite certificate checker are
consumers of those witnesses. No deterministic supplier using the original's
DIV and H2 hypotheses has been established.
