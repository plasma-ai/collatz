---
name: zeng_2026_collective_coprimality_threshold
title: "Zeng (2026): Partial collective-coprimality threshold bound"
desc: |
  A July 2026 public proof claim giving a square-root upper bound for the
  collective gcd threshold of the a^n - 1 whenever it exceeds P(n), and an
  exact reduced-fraction counting criterion. Context for the gcd and
  primitive-divisor obstructions of the g0_cycles area, where
  gcd(2^n - 1, 3^n - 1) is the first prefix gcd.
tags: []
sources: []
license: unstated
created: 2026-09-05T09:04:56Z
updated: 2026-10-16T00:44:01Z
---

# Zeng (2026): Partial collective-coprimality threshold bound

[[_index|..]]

[[zeng_2026_collective_coprimality_threshold/coprime_pair_count|coprime_pair_count]]: The number C(M) of ordered coprime pairs in [1,M]^2 equals twice the
summatory totient minus one and is at least M^2/4+M for M>=2.

[[zeng_2026_collective_coprimality_threshold/least_quadratic_nonresidue|least_quadratic_nonresidue]]: The least positive quadratic nonresidue modulo an odd prime q is smaller
than sqrt(q)+1 and hence at most ceil(sqrt(q)).

[[zeng_2026_collective_coprimality_threshold/partial_threshold_theorem|partial_threshold_theorem]]: The threshold h(n) is at most max(P(n),floor(sqrt(4n))+1), and equals P(n)
when P(n)>2sqrt(n) or under the sharper C(P)>n criterion.

[[zeng_2026_collective_coprimality_threshold/prime_divisor_subgroup|prime_divisor_subgroup]]: A prime dividing every power difference through M exceeds M and places
1,...,M in an n-torsion subgroup of size at most n.

[[zeng_2026_collective_coprimality_threshold/reduced_fraction_injection|reduced_fraction_injection]]: If q>M^2, distinct reduced positive fractions with numerator and denominator
at most M remain distinct modulo q.

[[zeng_2026_collective_coprimality_threshold/signed_pigeonhole_representation|signed_pigeonhole_representation]]: If M<q<=M^2, every nonzero residue modulo q is a/k with 1<=k<=M
and a nonzero signed numerator of absolute value below M.

[[zeng_2026_collective_coprimality_threshold/source_record|source_record]]: Records the submitter, date, exact claimed bounds, AI disclosure, and
evidence limits of the July 2026 partial proof claim on the collective
coprimality threshold.

[[zeng_2026_collective_coprimality_threshold/source_snapshot.json|source_snapshot.json]]: ...

***

Jeffrey Zeng, partial proof claim on the collective coprimality threshold,
submitted 24 July 2026 and made, the listing says, using an OpenAI internal
model. There is no paper or standalone PDF, and the folder holds no PDF; the
[[zeng_2026_collective_coprimality_threshold/source_record|source record]]
gives the claim's URL and records its date, claimed bounds and evidence
limits.

For $n\ge2$, define the strict-endpoint collective threshold

$$
h(n)=\min\left\{M>2:\gcd_{2\le a\le M}(a^n-1)=1\right\}
$$

and let $P(n)$ be the largest prime $p$ for which $p-1\mid n$. The claim sets

$$
S(n)=\left\lfloor\sqrt{4n}\right\rfloor+1
$$

and gives

$$
P(n)\le h(n)\le\max\{P(n),S(n)\}.
$$

Consequently $P(n)>2\sqrt n$ implies $h(n)=P(n)$, and odd $n$ satisfy
$h(n)\le S(n)$. Its sharper form uses

$$
C(M)=\#\{(a,b):1\le a,b\le M,\ \gcd(a,b)=1\}
$$

and proves $h(n)=P(n)$ when $p=P(n)>2$ and $C(p)>n$.

The source's Notes give the finite-field proof strategy. The result pages here
expand every compressed step: the subgroup setup, reduced-fraction injection,
the exact count and uniform lower bound for $C(M)$, the signed pigeonhole
representation, and the elementary least-quadratic-nonresidue estimate. The
classical external inputs are Fermat's little theorem, the root bound for a
polynomial over a field, and cyclicity of $\mathbf F_q^*$.

The listing describes the result as partial, says that novelty and priority
have not been determined, and provides no public Lean source, build record, or
certificate for its “Lean-formalized” description. The hosting site also warns
that a proof-claim listing is not a correctness review. No publication or named
acceptance is asserted here. For each fixed $\epsilon>1/2$ and all
sufficiently large $n$, the displayed criterion gives $h(n)=P(n)$ whenever
$P(n)>n^\epsilon$, since then $n^\epsilon>2\sqrt n$.

## Bears on

**Bears on.** Context for the gcd and primitive-divisor obstructions of
[[../wiki/theory/g0_cycles/_index|the g0_cycles area]], not a consumed
result. The prefix gcd at $M=3$ is $\gcd(2^n-1,3^n-1)$, the certificate
$H_d$ of
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/_index|L526's small-order strata sieve]],
whose prime divisors are the primes $p$ with $\operatorname{ord}_p2$ and
$\operatorname{ord}_p3$ both dividing $d$;
[[../wiki/theory/g0_cycles/L78_coprime_hit_lattice/_index|L78]] works with
the same two orders at a prime dividing $2^n-3^k$, and
[[../wiki/theory/g0_cycles/L75_ray_zsygmondy/_index|L75]] supplies primitive
prime divisors of $2^n-3^k$ along rays. The claim's
[[zeng_2026_collective_coprimality_threshold/prime_divisor_subgroup|prime-divisor lemma]]
is the general form of that order condition: a prime dividing every $a^n-1$
with $2\le a\le M$ exceeds $M$ and places $1,\ldots,M$ in the $n$-torsion
subgroup of $\mathbf F_q^*$. The threshold bound concerns the whole prefix
up to $h(n)\ge P(n)$ and says nothing about $\gcd(2^n-1,3^n-1)$ alone or
about the modulus $2^A-3^K$; the source is an unreviewed public proof claim,
and its proofs are reconstructed on the result pages.
