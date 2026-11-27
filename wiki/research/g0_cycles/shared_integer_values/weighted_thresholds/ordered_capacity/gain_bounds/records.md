---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/records
desc: Record phases can change the zone; denominator clearing preserves literal offsets but does not eliminate unit-sensitive integer occupancy arguments.
tags: []
sources: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-28T09:45:22Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/records

***

## Record choice is part of the data

[[theory/g0_cycles/L10315_shifted_gain_record_bounds/_index|L10315 gives the exact prefix/suffix-minimum criterion and exposure comparison]].
The word $1112222222$ has record phases $0,8,9$ and rational minimum
$155129/72023>1$. Thus choosing a record does not imply uniqueness.

A word may also have both flat and steep admissible records. Construct
the literal offset-3949 cycle from 461, take its 109-letter exponent
word, and replace its final exponent 7 by 3. The resulting unit rational
cycle has $K=109$, $E=178$, and minimum

$$
\frac{531865566030536578903929198398240281470218948414904671}
{372979709475904035560796092370400572394089198190354861}>1.
$$

Its records, with counts of unforced nonclosing rows, are
$(0,2),(1,4),(2,5),(18,7),(90,0),(91,0),(101,0),(102,0),(106,1)$.
The original offset cycle has normalized minimum $461/3949<1$ and
therefore does not itself lie in the unit rational domain of L2626;
the modified word does. The evidence reconstructs both exact words.

The shorter example $1^{31}2^{44}1,2^2$ has $K=78$, $E=124$,
minimum between 10 and 11, and records 0 and 75. The former is steep,
the latter flat. It satisfies the rank minorants $y_{(j)}\ge2j+5$
and the product bound in L10315, but has a sorted gap less than two.
Imposing the gap lower bound too does not fix the rational surrogate:
[[theory/g0_cycles/L10319_spacing_record_surrogate/_index|L10319 supplies an all-steep counterexample satisfying all those inequalities]].

## What denominator clearing does prove

For a positive word write $D=2^E-3^K>0$ and $y_i=N_i/D$.
Both $D$ and every $N_i$ are odd, and $D$ is prime to three.
The identities $2^{e_i}N_{i+1}=3N_i+D$ show that
$g=\gcd(N_i,D)$ is independent of phase. Put $q=D/g$ and
$x_i=N_i/g$. Then

$$
2^{e_i}x_{i+1}=3x_i+q,\qquad
x_i,q\in\mathbb Z_{>0}\text{ odd},\qquad
\gcd(x_i,q)=1,\quad\gcd(q,6)=1.
$$

The exponents are exact because each successor is odd. A primitive word
gives distinct vertices: a repeat in this deterministic map would force
a shorter repeating exponent word. Conversely an integer offset
realization primitive with its offset has offset $q$. Unit integrality
is exactly $q=1$; at positive offset $\lambda$ it is exactly $q\mid\lambda$.

This is the rational/primitive-offset correspondence of
[[../library/lagarias_1990_rational_cycles/_index|Lagarias's rational-cycle framework]],
rederived above in odd-only coordinates. No new source theorem or novelty
claim is required. Later counting results from that paper are not used.

For offset $\lambda$, the native source interval is $[1,\lambda H)$,
with length $\lambda H-1$. The scaled interval $[\lambda,\lambda H)$
has length $\lambda(H-1)$ and requires a normalized source at least one.
Using the latter interval on an offset source below $\lambda$ does not
give the native size-forcing theorem.

## Flat occupancy and the remaining arithmetic gap

On a flat record, every nonclosing cylinder has width $u_i(H-1)$ and
modulus at least $3u_i(H-1)$, so it contains at most one integer.
The closing cylinder also has modulus larger than its width, since
$u_{K-1}=\rho2^{e_{K-1}}/3$ and its modulus exceeds
$2^{e_{K-1}}(H-1)$. If all cylinders are inhabited, select their integers.
The congruence and size proof in L2626 applies without an order
assumption and forces every row, including closure. Thus

$$
\text{all cylinders inhabited}
\iff\text{ordered feasibility}\iff q=1
$$

in the eligible unit flat setting. This proves an equivalent test, not
a uniform exclusion of $q=1$. A useful strict inequality must establish
that the simultaneous occupancy is impossible.

Denominator clearing does not classify all source-conditioned nonlinear
cuts. Proving $q\ne1$ need not compute $q$ exactly; because $q$ is prime
to six, even $q\ge5$ suffices. Integer rounding and anchored occupancy
are not invariant under dividing the vertices by the offset. The exact
window algorithm uses powers of two and three and real interval endpoints,
without factoring $D$. It rejects the unit normalizations of the offset
five cycles through 19, 23, 187 and 347 and the offset-59 cycle through
217, while accepting their literal integer offset realizations. These
tests are retained in the evidence. They do not supply a uniform theorem.

The finite-window additive scope of L2182 and the specified linear
projection scope of L2905 remain distinct from this nonlinear,
source-conditioned occupancy question. No obstruction to every choice of weights,
depth or window shape follows from denominator covariance.

## Offset-cycle flatness and its false source-only repair

It remains open whether every positive integer offset cycle is flat at
every admissible record at its native height $\lambda H$, or at least
at one. The all-record version implies the some-record version; their
relative strictness is not established. The some-record version at
$\lambda=1$, together with the flat exclusion, would suffice for the
ordinary target. The retained literal controls pass these first tests.

Dropping the offset from a source-only gain estimate is false. At
$\lambda=6613603775$, the word $(1,1,1,1,1,37)$ has the integer cycle

$$
(1,3306801889,8267004721,15707308969,26867765341,43608449899).
$$

Its fifth-prefix gain is $243/32>6$, although its source is one. It is
still flat at native height $8796093022208/665$. More generally, put
$A=3^K-2^K$, choose $r>0$ with $2^r\equiv1\pmod A$ and
$D=2^{K+r}-3^K>0$, and set $\lambda=D/A$. The word
$(1^{K-1},r+1)$ has numerator $A$, so denominator clearing gives an
integer cycle through one with gain $(3/2)^{K-1}$. Such $r$ exist because
$A$ is odd. This refutes an offset-independent source bound, not native
height-dependent flatness. For the explicit cycle, $K=6$, $r=36$.
