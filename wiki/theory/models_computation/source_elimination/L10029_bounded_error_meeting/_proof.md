---
name: theory/models_computation/source_elimination/L10029_bounded_error_meeting/_proof
desc: "An unrestricted-clock meeting bound with explicit absolute base errors and canonical-clock transport."
tags: []
sources: []
created: "2026-10-29T12:08:54Z"
updated: 2026-10-29T12:21:15Z
---

# theory/models_computation/source_elimination/L10029_bounded_error_meeting/_proof

***

## Standing and conventions

The following proof is author-recorded. The native map is T(x)=(3x+1)/2
for odd x and x/2 for even x, on positive integers. Logarithms are natural.
The minimum m includes both initial points and both meeting points.
The bases follow the actual parity words but omit the additive term.

## Exact logarithmic comparison

At an even step X/P is unchanged. At an odd step its logarithm increases
by ln(1+1/(3X)). Consequently, writing the sums over actual odd steps,

    ln(X_t/P_t)=ln(X_0/P_0)+sum_X ln(1+1/(3X_i)),
    ln(Z_s/P'_s)=ln(Z_0/P'_0)+sum_Z ln(1+1/(3Z_i)).

At a meeting, subtract the two equations. The two sums are nonnegative;
their difference in absolute value is at most their maximum. Therefore

    delta <= eta+max(o,b)/(3m),
    eta=|ln(X_0/P_0)-ln(Z_0/P'_0)|.

This proves the second bound when delta>eta. No restriction on the two
clocks has been used, and the bases need not be powers of 2 and 3.

For the absolute-error version, if m<=K the desired conclusion is
immediate. Otherwise each initial base is at least m-K, and
|ln(u)-ln(v)|<=|u-v|/min(u,v) gives

    eta<=2K/(m-K).

Since m>m-K>0, the previous inequality yields

    delta<=(2K+max(o,b)/3)/(m-K).

Rearrangement proves the claimed bound. When K=o=b=0 and delta>0,
the hypotheses are inconsistent; the same argument excludes a meeting.

The positive gap is essential. A bound that merely drops an initial
relative-error term is false: X0=Z0=1, P0=1, Pprime0=32, t=s=0 has
delta=ln32 and a literal meeting with no odd steps. Both errors divided
by their bases are at most 1, yet the bound max(o,b)/(3delta)=0 fails.

## Canonical normalization and clocks

Write a positive integer x=P+alpha. Let q=v2(x), y=x/2^q,
a=v3(y+1), lambda=(2/3)^a and h=lambda*(y+1)-1. The canonical head h
is a positive odd integer, h+1 is prime to 3, and T^a(h)=y.
Transport its base as P_h=lambda*P/2^q. Then

    h-P_h=lambda*(alpha/2^q)-(1-lambda).

This is a convex combination of alpha/2^q and -1. If |alpha|<=K,
its absolute value is at most max(K,1), even for unbounded a or q.
An orbit point at x-clock s>=q has h-clock a+s-q. If a proposed
meeting occurs before q, first continue it to y; adding q to both
clocks without subtracting the removed initial segment is incorrect.

For the entrance family of L5511, the following specified bases have
absolute error at most 10, also after normalization:

| Positive initial point | Base | Absolute error bound |
|---|---|---:|
| n=(2^(N+36)+17*2^30)/3^23-5 | 2^(N+36)/3^23 | 5 |
| 2^a-1 | 2^a | 1 |
| 3^(A+d)-c, c in {1,5,7,10} | 3^(A+d) | 10 |
| 3*2^(N-3)-5 | 3*2^(N-3) | 5 |
| n/3-2 | 2^(N+36)/3^24 | 4 |
| (512R-C)/729-1, C in {224,272,320,344} | 2^(N+45)/3^29 | 5 |

Only positive integral instances are used as donors. These bounds follow
by substituting R=n+1. They do not price all possible inverse entrances.

## Optional published logarithmic-measure input

Suppose the ratio of the two transported bases is 3^p*2^q with integers
p,q, not both zero. Unique factorization gives delta>0. Put
B=max(|p|,|q|,o,b,2). The published Proposition on page 160, display (7),
of Rhin's 1987 *Approximants de Pade et mesures effectives d'irrationalite*
gives delta>=H^(-13.3) for H=max(|p|,|q|)>=2, by taking its constant
coefficient to be zero. At H=1 the elementary bound delta>=ln(3/2)
is stronger than B^(-13.3). Thus

    m <= M_K(B)=K+(2K+B/3)*B^13.3.

For K=10 and B<=10^14 this is less than 2^664. Monotonicity reduces
the assertion to B=10^14, where the exact integer comparison

    (3*(2^664-10))^10 > (60+B)^10 * B^133

certifies it without floating-point logarithms. The shared exact evidence
checks this comparison. An unrestricted clock can make B larger, so
this numerical cutoff is not a bound for every possible meeting.

The [[../library/rhin_1987_pade_effective_measures/proposition|primary
statement and read status]] specify integer coefficients, natural logs
and all H>=2. The published statement is consumed here; its computational
proof is not verified here. The exponent 7.616 has a separate unspecified
effective threshold and is not used. The elementary claim above requires
none of this external input.

If p=q=0, the transported bases coincide. A literal meeting then equates
the remaining affine constants in the specified common parameter. This
classification depends on the chosen bases. For example, an inverse word
with forward affine expression (3^b*h+Cw)/2^s can be assigned

    P_h=(2^s/3^b)*P_t,
    alpha_h=(2^s*alpha_t-Cw)/3^b.

Its meeting with x_t=P_t+alpha_t is then formally aligned, irrespective
of the prime factors of h. A new prime in an integer donor does not by
itself create a third independent logarithm. Bounding the full error and
price of such inverse words remains a different problem.

## Integrality, controls and limit of the conclusion

The inequalities concern one pair of positive integer trajectories and
their actual native words. They do not produce a meeting. To deduce a
visit below an original n=R-1 from the logarithmic-measure corollary,
one must separately show M_K(B)<R-1 at the relevant clocks.
The minimum is over both prefixes. A small visit on the donor prefix
alone is not a small visit of the original source; a consumer requiring
source descent must additionally locate the small visit on the source
or control the donor's subsequent excursion. Neither is supplied here.

For 5x+1 the elementary argument works with 5 in place of 3; no estimate
for ln5 is imported from Rhin's ln2,ln3 statement. For 3x-1 the odd
logarithmic correction has one sign and magnitude at most 1/(3X-1).
The same calculation gives

    m<=max(K,1/3)+(2K+max(o,b)/3)/delta.

Neither control estimate forces a meeting or excludes its positive
cycles. Positivity is used in the logarithmic corrections and the
minimum; 2-adic or freely chosen words do not satisfy these hypotheses.
