---
name: theory/g2_divergence/L4911_paid_binary_clearing_selectors/_proof
title: "Paid binary clearing with bounded and growing cofactors: proof"
desc: "A literal paid full-envelope-zero selector has a convergent high-precision regime and a growing-cofactor regime."
tags: []
sources: []
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T12:50:00Z
---

# Paid binary clearing with bounded and growing cofactors: proof

***

The source cylinder gives depth five, and the same direct affine calculation
as below gives depth six at m. No orbit continuation assumption is used.

## Original price and exact word

At n=71071 the source (272n-419)/243 is 79551, and the literal
word w=111111010100110 has endpoint 143356. Its affine map is
(59049m+82409)/32768. Increasing n by 497664 increases its source
by 17*32768; adding 32768*i preserves the same complete word and
adds 59049*i to its endpoint. Thus T^15(m)=q+Ri for every selected
i. The first six odd letters also verify d(m)=6.

For b>=55 the allowed interval of K is nonempty. Its upper bound yields
2^15*i<n/32. The identity

```text
m+1=(272/243)(n+1)-448/243+2^15*i
```

gives (m+1)/(n+1)<272/243+1/32<5/4. Hence

```text
J(m)/J(n)<(5/4)^9/256<1/32,
```

using 5^9<8*4^9. This pays the entire original source m.

## Complete envelope and cofactor size

The residue choice is unique because R is odd. It gives y=2^K u>0,
so the following K steps are literal halvings. The explicit coefficients
and K<=b-20 give

```text
2n<q<=y<(17/8)n.
```

For the upper bound use
4131/2048+59049/2^20<17/8. Since 2^b<=n<2^(b+1),

```text
2^(b+1-K)<u<2^(b-K+3).
```

As u is an integer, u+1<=2^(b-K+3). The lower bound on K gives
(u+1)^3<=2^(3b-3K+9)<=2^(2K). The
[[theory/g2_divergence/L4909_full_depth_envelope_certificates/_index|exact even-head identity]]
therefore certifies D(y)=0 for the whole future.

For K=ceil((3b+9)/5), b-K tends to infinity. The same inequalities
prove cofactor growth without asserting divergence of any one orbit.
This universal sufficient certificate also forces
u^2(u+1)^3<=y^2, and hence u<y^(2/5). This is a restriction on the
certificate, not a necessary condition for actual D(y)=0.

## Complete finite proof of the convergent regime

For K=b-20, the sharper upper bound y<(17/8)n gives

```text
0<u<17*2^18=4456448.
```

The [complete finite checker](../../../research/spine_potential/g2_prime_top_density_kill_l528/original_source_selectors/evidence/util/cofactors.py)
checks every odd integer from 3 through 4456447 by literal shortcut
iteration until it first reaches a smaller positive integer. Every even
start immediately halves. Ascending induction from the 1,2 cycle proves
convergence of the entire interval.

This check covers 2228223 odd starts and 13316392 literal steps. Its
largest first-descent time is 224, at 1126015. A failure to descend
within its explicit safety limit fails the check; it is never treated as
success. It uses unbounded integer arithmetic and explicit exceptions,
including under optimized Python. The finite obligation is part of this
author-computed proof, not an appeal to a previously cached verification.
It follows that every m in this high-precision regime reaches 1 after
its literal prefix, halving head and finite cofactor orbit.

## Scope, ordinary integrality and controls

The high-precision selector cannot preserve divergence. The growing-cofactor
selector escapes that particular finite-state argument but gives
no fixed-original output unboundedness or divergence transfer. On a fixed
original n its sources belong to a finite strict J sublevel. Reapplying
the construction at later diverging states creates growing new sources
and does not pay from that original sublevel.

The native signed and quinary maps fail the second odd letter of w.
Moreover the full-envelope bound uses 27<32. Neither a cleared raw
residue nor a different finite realizer supplies the actual integer words
and whole original prices used here. ∎
