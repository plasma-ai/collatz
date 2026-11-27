---
name: theory/g0_cycles/L9056_binary_minimum_descent/_proof
desc: "A binary normalizer lowers the actual cyclic minimum and the refined primitive rank."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9056_binary_minimum_descent/_proof

***

The three pairs have a common affine identity with
phi(x)=(73x-40)/81. For A the source and target numerators are 251,283
and D=-115; for B they are 421,373 and D=13. For C the map fixes -5.
These identities compose to the stated full numerator identity. Counts
and the number b agree token by token.

Every state of a nonconstant positive rational binary cycle exceeds 1.
Indeed, if a minimum m<=1 has an incoming exponent 1, its predecessor
(2m-1)/3 is smaller. With incoming exponent 2 the predecessor
(4m-1)/3 is smaller for m<1. At m=1 equality forces every predecessor
to be1 with exponent 2, the constant unit cycle. Each word here contains
a one, so that case is absent.

For a C token the smallest state is its start x: f_1(x)>x. For an A
token, each internal state exceeds x; the state after 112 is
(27x+19)/16>x and the other comparisons follow by positive affine
composition. For B, the minimum is just after its first 2: f_2(x)<x
for x>1, and every subsequent C-prefix state exceeds f_2(x).
Thus a global minimum is at a C or A start, or after B's initial 2.

At the first two kinds of cut the corresponding target state is
(73m-40)/81<m. At the third kind both words start with 2, so the
corresponding target state is

$$f_2\phi f_2^{-1}(m)=(73m-28)/81<m.$$

These are actual states of the positive target cycle at the same indices.
Therefore the target's global minimum is smaller. This rational inequality
does not assert a well-order on rational minima. For an ordinary source,
the full-D identity transfers integrality because D is prime to 81;
all rotations are integers. The positive minimum is then an integer.

The lexicographic order on the positive integer triple (E,b,m), E=A-K,
is well founded. On a primitive source turn, a shorter target root lowers
E; an equal-length root has the same b and smaller m. Both words have
A<2K, so the target is nontrivial. No continued parsing of the target
is needed. Rationally the exact gcd is G*gcd(73,D/G), not always G.

The target of A^2 B^25 contains cyclic 111 and does not belong to the
four-state language that forbids it. Thus composition into that language
is not the proof of descent. The actual-minimum comparison supplies the
missing strict coordinate directly.
