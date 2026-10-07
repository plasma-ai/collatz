---
name: theory/spine_potential/L25_reaching_one_equivalence/_proof
desc: |
  Proof of L25: step-fusing identities between C, T, Syr, four orbit
  implications (two inclusions, two strong inductions on the step
  count of the assumed reaching orbit), and the certificate-transfer
  corollary via L24.
tags: []
sources: []
created: 2026-07-23T11:43:30Z
updated: 2026-10-07T21:45:38Z
---

# theory/spine_potential/L25_reaching_one_equivalence/_proof

***

Conventions: C(n) = n/2 for even n and 3n+1 for odd n; T(n) = n/2 for even n
and (3n+1)/2 for odd n; for odd n, Syr(n) = (3n+1)/2^{v(n)} with
v(n) = v2(3n+1) the exact power of 2 dividing 3n+1; and
odd(n) = n / 2^{v2(n)} the odd part.

**Claim.** For every integer n >= 1 the following are equivalent:

- (i) the C-orbit of n contains 1;
- (ii) the T-orbit of n contains 1;
- (iii) the Syr-orbit of odd(n) contains 1.

**Corollary (certificate transfer).** If (W, Phi, m) satisfies the hypothesis
of [[theory/spine_potential/L24_windowed_descent_schema/_index|L24]] for
(S, F, t) = (Z_{>=1}, T, 1) or for (odd Z_{>=1}, Syr, 1), then every C-orbit
on Z_{>=1} reaches 1 -- the charter conjecture.

## Step-fusing identities

For even n, T(n) = n/2 = C(n). For odd n, C(n) = 3n+1 is even, so
C(C(n)) = (3n+1)/2 = T(n): an odd T-step is two C-steps.

For odd n and 1 <= i <= v(n), the value (3n+1)/2^i is even for i < v(n) and
odd for i = v(n); hence, by induction on i, T^i(n) = (3n+1)/2^i for
i <= v(n) (the first step is the odd rule, each further step halves an even
value). In particular Syr(n) = T^{v(n)}(n).

Finally odd(n) = T^{v2(n)}(n): v2(n) even T-steps halve n down to its odd
part.

## The four implications

*(ii) => (i).* By the fusing identities and induction on j, each T^j(n)
equals C^i(n) for some i >= j (each T-step is one or two C-steps). So the
T-orbit of n is a subset of the C-orbit of n; if it contains 1, so does the
C-orbit.

*(i) => (ii).* By strong induction on k we show: for all k >= 0 and all
n >= 1 with C^k(n) = 1, the T-orbit of n contains 1. If k = 0 then
n = 1 = T^0(n). Let k >= 1 and assume the claim below k; let n have
C^k(n) = 1. If n = 1 we are done. If n is even, T(n) = C(n) and
C^{k-1}(T(n)) = 1; by the inductive hypothesis the T-orbit of T(n) contains
1, hence so does that of n. If n is odd, then n >= 3, so
C(n) = 3n+1 >= 10 != 1, forcing k >= 2; and C^{k-2}(T(n)) = 1 since
T(n) = C^2(n). By the inductive hypothesis at k-2 the T-orbit of T(n)
contains 1, hence so does that of n.

*(iii) => (ii).* odd(n) = T^{v2(n)}(n) lies on the T-orbit of n, and for odd
m, Syr(m) = T^{v(m)}(m); so by induction along the Syr-orbit, the Syr-orbit
of odd(n) is a subset of the T-orbit of n. If it contains 1, so does the
T-orbit of n.

*(ii) => (iii).* By strong induction on k we show: for all k >= 0 and all
n >= 1 with T^k(n) = 1, the Syr-orbit of odd(n) contains 1. If k = 0 then
n = 1 and odd(1) = 1. Let k >= 1 and assume the claim below k. If n = 1 we
are done, since odd(1) = 1. If n is even: T(n) = n/2 has
odd(T(n)) = odd(n), and T^{k-1}(T(n)) = 1; apply the inductive hypothesis to
T(n). If n is odd: odd(n) = n; put v = v(n). We claim v <= k: for 1 <= i < v the
value T^i(n) = (3n+1)/2^i cannot equal 1, since (3n+1)/2^i = 1 would give
3n+1 = 2^i and hence v = v2(3n+1) = i < v, a contradiction; so if v > k,
then T^k(n) -- one of these values, as k >= 1 -- would not be 1. Thus
v <= k, Syr(n) = T^v(n), and T^{k-v}(Syr(n)) = 1 with k - v < k (as
v >= 1). By the inductive hypothesis the Syr-orbit of odd(Syr(n)) = Syr(n)
contains 1 (Syr(n) is odd); since Syr(n) is the successor of n in the
Syr-orbit, the Syr-orbit of n contains 1. QED.

## Proof of the corollary

L24 applied to (Z_{>=1}, T, 1) (resp. (odd Z_{>=1}, Syr, 1), noting
Syr(1) = 1 keeps the space invariant) gives that every T-orbit (resp. every
Syr-orbit of an odd start) reaches 1. For arbitrary n >= 1, (ii) => (i)
(resp. (iii) => (ii) => (i)) yields that the C-orbit of n contains 1. QED.

## Remarks

1. The inductions are on the finite step count k of an assumed-reaching
   orbit -- they never assume unproved termination; all quantifiers are
   pointwise; no density language appears.
2. The proof of (ii) => (iii) contains the one non-obvious micro-claim,
   v(n) <= k for odd n != 1 with T^k(n) = 1 and k >= 1 (the guard is
   needed: at n = 1, k = 0 the claim fails, v(1) = 2 > 0): the halving
   chain out of an odd n cannot hit 1 strictly before the 2-part of 3n+1
   is exhausted.
   `evidence/main.py` checks it exhaustively to its bound alongside the
   fusing identities.
