---
name: research/g0_cycles/higher_support_literal_descent/source_lattices/conductor_scope
desc: "Affine reach is equivalent to conductor containment, but polynomial powers, rational slope ranges and shared cyclotomic primes require separate scope."
tags: []
sources: []
created: 2026-10-28T00:05:24Z
updated: 2026-10-28T00:05:24Z
---

# research/g0_cycles/higher_support_literal_descent/source_lattices/conductor_scope

***

All arguments here are author-recorded. These facts delimit arithmetic
reach; they do not rule out an ordinary-source target selector. The
[[research/g0_cycles/higher_support_literal_descent/source_lattices/_index|least-source construction]]
still needs a changed closed target and a rank argument.

## What an affine certificate says

Fix one literal mx+b source, with common reduced denominator q, and
a prescribed literal target with denominator r. A dyadic-affine
expression for one target phase in the actual source phases exists
if and only if r divides q. Necessity follows because every such
expression belongs to q^(-1)Z[1/2]. The target denominator is odd.

For sufficiency write x_0=n/q and y_0=n'/r in lowest terms. Choose
an integer c satisfying

    c*n = n'*(q/r) (mod q).

This is possible since gcd(n,q)=1. Then e=y_0-c*x_0 is an integer,
so y_0=c*x_0+e already uses one source phase. At q=1 take c=0.
This is existence for a *prescribed pair*. It neither selects that
target from the source nor provides positivity, a useful bound or
smaller original rank. A source-conditioned rule can use ordinary
integer spacing even though the bare certificate relation has this
conductor characterization.

For example, the
[[theory/g0_cycles/L2552_crossing_bound_ordinary_descent/_index|correction-below-twelve consumer]]
uses maxima of one actual positive ordinary cycle with forcing one.
Its proof does not extend by merely scaling a rational source and
the forcing. Thus conductor containment does not collapse that
consumer to an offset-uniform statement.

## Polynomial and dynamic scope

A polynomial certificate of total degree at most s in phases with
denominator q has target denominator dividing q^s, not necessarily q.
The prime support remains contained, but prime powers can grow.
For the 3x+1 words113 and1232,

    x_0=19/5, y_0=19/25=4*x_0^2-57.

The target phases are (19,41,37,17)/25. Scaling by the source
conductor five does not make them integers. Consequently polynomial
reach cannot be treated as preserving the same ordinary offset.

An odd-denominator seed n/q with gcd(q,m)=1 retains exactly its
reduced denominator along mx+b steps and divisions by powers of two:
gcd(m*n+b*q,q)=1 and two is a unit modulo q. A bounded such orbit
therefore visits finitely many rational values and eventually repeats.
The initial seed must belong to this domain. Neither a bounded initial
value nor conductor cancellation proves subsequent boundedness,
nontrivial return or a return period below the original source's.

## Restricted freshness and shared factors

The ordinary slope restriction log_2(m)<A/K<log_2(m+1) is not a
restriction on all positive rational targets. The primitive source11114
has counts(5,8), denominator13 and root211/13. The one-letter target4
has root1/13=9*x_0-146, a smaller period and the same conductor,
but slope4. A determinant-prime census confined to the ordinary
slope range cannot exclude this target. A valid freshness argument
must name and exhaust its actual target domain.

For counts (K,A)=d(k,a), factorization gives

    2^A-m^K=product_(e divides d) Phi_e(2^a,m^k).

A reduced target's conductor divides D0=2^a-m^k. It removes every
source-conductor prime absent from D0. Higher cyclotomic factors,
however, can share primes with D0. At m=3,(k,a)=(3,5),d=5,

    D0=5, Phi_5(32,27)=3841105=5*768221,
    D=19205525.

The primitive source (1^14,11) has conductor D, and the reduced
word113 still has conductor five. Removing every prime occurring
in a higher factor would be false. On the specified (15,24) source,
the higher factor186793 is coprime to D0=13, so the retained
period-five constructions do remove that particular factor.

The [[research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/_index|exact scope checks]]
recompute these word values and factors. No finite terminal census
is used as a universal ordinary-source premise.
