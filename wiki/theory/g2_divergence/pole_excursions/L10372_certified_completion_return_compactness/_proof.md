---
name: theory/g2_divergence/pole_excursions/L10372_certified_completion_return_compactness/_proof
title: "Certified completion-cap returns — argument"
desc: "Finite full-depth certification, ordinary-source compactness, exact finite exclusions, and the signed and quinary controls."
tags: []
sources: []
created: 2026-10-28T12:03:20Z
updated: 2026-10-28T12:34:08Z
---

# Certified completion-cap returns — argument

***

## A finite certificate for the entire depth envelope

For every positive $x$,

$$
T^j(x)+1\le(3/2)^j(x+1),\qquad
2^{v_2(x+1)}\le x+1.
$$

Suppose the certificate in the statement ends at $y_h$. For every
$v\ge0$ its unexamined tail satisfies

$$
\frac{(T^v(y_h)+1)^3}{2^{2(h+v)}}
\le \frac{(y_h+1)^3}{2^{2h}}(27/32)^v
\le2^D.                                             \tag{1}
$$

Together with the examined values through $h$, this bounds every term
of the full envelope by $D$. Conversely, if the full envelope is at
most $D$, all its finite checks pass. The endpoint inequality eventually
holds because

$$
\frac{(y_h+1)^3}{2^{2h}}
\le(y_0+1)^3(27/32)^h\longrightarrow0.              \tag{2}
$$

This is an exact terminating test for the full envelope, not a truncated
lookahead assumption. A uniform upper bound on its length is any integer
$h$ for which $(y_0+1)^3 27^h\le2^D32^h$.

## A strict cap supplies an actual infinite original

The identity

$$
K_t(m)=m+1+\sum_{j<t,\ T^j(m)\ {\rm even}}1/P_j(m)   \tag{3}
$$

makes $K_t$ nondecreasing. Each source in a certificate therefore obeys
$m+1\le B$. There are only finitely many positive ordinary integers
with this property. One fixed $m$ occurs with unbounded certificate times
$t$, since a finite union of bounded sets of times is bounded. Equation
(3) then gives $K_j(m)\le B$ for every fixed $j$.

This orbit cannot repeat. A positive periodic word has at least one odd
letter and affine form $x\mapsto Px+c$, with $c>0$. At its positive
fixed point $P<1$. Repeating that period would make
$(x+1)/(P_{\mathrm{entry}}P^k)$ unbounded, contrary to the cap. An all-even
positive period is impossible. A nonrepeating orbit of positive ordinary
integers eventually leaves every finite set, so it diverges. Thus
$\kappa(m)=\lim K_j(m)\le B$.

The same selected source has cofinal certified cuts with full envelope
at most $D$. L4506 now gives H2. This step uses both a finite set of
ordinary sources and certificates for the entire future at each selected
cut; freely chosen rational histories supply neither.

For a divergent minimum $n$, the lower bound is actually strict:
$\kappa(n)>n+1$. An infinite all-odd positive history is impossible,
since it would require $2^j\mid n+1$ for every $j$. Hence there is an
even input and (3) has a positive deposit. Consequently $B=n+1$ is
one usable strict cap. The theorem does not assert that any companion
returns under it. This fixed cap is a sufficient replacement condition;
it need not include every profitable merging companion.

## Certification does not acquire a history

At an actual target $z_u=T^u(n)$, a strict competing history from $m$
with multiplier $P_V>P_u(n)$ would obey

$$
m+1\le \frac{z_u+1}{P_V}
       <\frac{z_u+1}{P_u(n)}=K_u(n).                \tag{4}
$$

The first inequality is (3) on that literal history. Therefore every
strict source into any target with $u\le U$ lies in the finite range
$1\le m\le\lceil K_U(n)\rceil-2$. This restriction does not bound the
length or odd count of its history.

The retained check gives the following exact data:

| Original $n$ | Target window $U$ | $K_U(n)$ | Complete source range | Full depth and certificate |
|---:|---:|---:|---:|---:|
| $27$ | $58$ | $13546827679130451968/450283905890997363$ | $1\le m\le29$ | $D_n(0)=9$, $h=3$ |
| $703$ | $80$ | $506539918418529624201887744/717897987691852588770249$ | $1\le m\le704$ | $D_n(0)=18$, $h=9$ |

For $27$ the certifying endpoint is $31$, with $(31+1)^3=2^{9+6}$.
The script checks the analogous exact endpoint inequality for $703$,
all examined depth values, and every multiplier floor in both windows.

Every integer in each stated source range is replayed to the $1,2$
cycle, requiring at most $71$ and $109$ stored states respectively.
No target in either window is $1$ or $2$. The replay therefore exhausts
every possible future visit to any target; its unexamined future is the
disjoint cycle. At each visit the exact multiplier ratio is tested, and
none is strict. All history lengths and odd counts are covered. These
are finite, rerunnable certificates, not a density or random census.

The original $31$ provides a positive control: $27\to41\to62\to31$
has multiplier $9/8$ and price $8/9$ already at target clock zero.
Thus the checker accepts an unequal-count competitor when it exists.
Both excluded originals converge later; their data do not refute a
supplier that essentially uses divergence or a later endpoint.

## Native controls

For $3x-1$, the natural coordinate is $x-1$ and its even deposits are
negative. The ordinary-source lower cap and monotonicity in (3) fail.
Even using the literal coordinate $x+1$ does not repair this: on the
positive cycle $5,7,10$, all $K_t=(x_t+1)/P_t$ are at most six, because
the phase values are $6,16/3,44/9$ and each lap divides them by $9/8$.
This is a repeating orbit despite that uniform cap. The cube growth
estimate with $x+1$ still holds and the full envelopes are bounded, so
the indispensable failure is the completion argument, not a missing
finite check.

For $5x+1$, the natural coordinate $x+1/3$ has positive even deposits,
so the ordinary cap argument itself survives if supplied. The natural
dyadic pole is measured by $v_2(3x+1)$. Its odd multiplier is $5/2$,
giving $125/32>1$ in place of the decreasing factor $27/32$ in (1).
For example $x=1\to3$ changes $3x+1$ from $4$ to $10$, already
violating the claimed factor-four decrease of its cube. Thus the same
tail certificate is not justified for that map. The positive quinary
cycles also have multiplier below one, so a uniform positive completion
cap on them is not an input to this argument. No return supplier, for
either control map or for $3x+1$, follows from the compactness lemma.
