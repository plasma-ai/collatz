---
name: theory/spine_potential/L1544_inverse_conductor_obstructions/_proof
desc: Binary source lifts preserve full capped ternary conductors, and explicit positive words separate ternary approximation from a bounded physical source.
tags: []
sources: []
created: 2026-10-26T10:05:00Z
updated: 2026-10-26T10:05:00Z
---

# theory/spine_potential/L1544_inverse_conductor_obstructions/_proof

***

## Lifting a coefficient-optimal prefix

Suppose w has the data in the statement. Its binary cylinder is a
residue class modulo 2^N. Adding 2^N*3^K*R to its source preserves
all N parities, and the affine formula changes the endpoint by
3^(O+K)*R. For any competitor v of odd count p<=O+K, its full endpoint
guard is

```text
3^p divides 2^s*y-C_v.
```

This guard is identical at y_0 and y_R. The integer guard of
[[theory/spine_potential/L1543_finite_positive_inverse_spectrum/_index|L1543]]
makes either admissible predecessor a positive integer with the actual
word. A strict coefficient gain at y_R would therefore give the same
gain at y_0, contradicting optimality of w. This proves the first
assertion, including K=0 or R=0.

The one-step word 1 from 1 to 2 has cost 2/3. Any cheaper predecessor
would have positive source m<4/3 by L1543, hence m=1. The actual hits
of 2 from 1 have coefficients (2/3)*(4/3)^j, j>=0, so V(2)=2/3.
In particular the source 1+2*3^K*R has no gain at its first endpoint
2+3^(K+1)*R through odd count K+1. This excludes a source-uniform
bound on extra odd count at prescribed optimal prefixes. It does not
exclude a later gain or a bound depending on the original source.

## Positive words in every ternary neighborhood

Fix K,p>=1 and put M=2^(2K-1). The chosen a is positive and even;
if the least nonnegative residue is zero take a=M. In particular a>=2.
Starting at n=2^p*a-1, the first p steps are all odd and finish at
z=3^p*a-1. The choice of a gives z=1 modulo M. Its next 2K-1 parities
are therefore precisely the prefix (10)^(K-1)1 of the orbit of 1.
Write z=1+M*b, where b=(3^p*a-2)/M is a nonnegative integer.
The same binary lift and affine formula give

```text
y=2+3^K*b,
c(w)=2^(p+2K-1)/3^(p+K)
    =(2/3)^p * 2^(2K-1)/3^K.                              (1)
```

At fixed K the coefficient tends to zero as p increases. Since the
word has positive affine carry,

```text
c(w)*y=n+C_w/3^(p+K)>n>=2^(p+1)-1.                       (2)
```

Thus the actual words that give small coefficients in (1) have
unbounded displayed physical heights. This is a failure of this
construction to preserve a source budget, not a lower bound on the
minimum h(y)=y*V(y): other words to y may have smaller physical heights.

## The global minimum is not lower semicontinuous

The empty word has cost one. In computing V_K it suffices to consider
words of cost at most one and odd count p<=K. Their lengths satisfy
s<=K*log_2(3), so this is a finite set of words. Each admissibility
condition depends only on y modulo 3^p, and hence modulo 3^K.
Thus V_K is constant on positive integer residue classes modulo 3^K.

For K>=1, the class 2 modulo 3^K has V_K=2/3, since the one-step
word attains that cost at 2. Yet (1) makes V(y)<=c(w) arbitrarily
close to zero among actual positive endpoints in the same class.
For each K choose p so that c(w)<1/K. The resulting positive y_K
converge to 2 in the ternary topology and satisfy V(y_K)->0, whereas
V(2)=2/3. This disproves lower semicontinuity at that positive endpoint.
It neither supplies a competitor at a prescribed moving endpoint nor
keeps the actual source in (2) bounded.

## Controls and finite calibration

The full positive integer guard is essential. The 3x-1 cycle through 5
already has inverse infimum zero and unattained, so the hypothesis of
an attained V used by the lifting argument fails there. The congruence
lifting itself is an arithmetic fact, not a three-specific convergence
mechanism. The 5x+1 positive cycles also prevent treating coefficient
facts alone as a proof of convergence.

The evidence independently enumerates all words of cost below 2/3
and odd count at most K+1 for K=1,...,7, checking their full guards
at 2 and at 2+3^(K+1). It checks the positive words (1) for K=1,...,6
and p in {2,5,10,20,40,80}, together with both signed-map controls.
The general assertions follow from the formulas above, not an
extrapolation of that finite range.
