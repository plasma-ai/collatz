---
name: theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers/_proof
desc: "All direct incoming valuations and an unrestricted-clock inverse odd-count boundary."
tags: []
sources: []
created: 2026-10-26T17:30:00Z
updated: 2026-10-26T17:48:53Z
---

# theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers/_proof

***

Author-recorded proof of [[theory/models_computation/source_elimination/L5251_ternary_power_incoming_barriers/_index|L5251 at tier 0]]. No independent verification or conjecture-level conclusion is asserted.

For the shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd n,
write n+1=2^k 3^s v for each positive odd integer n, with gcd(v,6)=1,
and set pi(n)=(k+s,v). Put o=(1,1),
X={(j,v):j>=1,v>=1,gcd(v,6)=1} minus o, and

    Q(j,v)=pi(oddpart(3^j v-1)),   rho(j,v)=2^j v.

The fiber of (j,v) is {2^i 3^(j-i)v-1:1<=i<=j}; rho is its smallest
member plus one. Let L be Q pushforward killed at o, with delta_o=0,
and fix a(j,v)=2^(-j)v^(-2). Write A={j=1},
B={j>=2,3^j v=1 mod4}, D={j>=2,3^j v=3 mod4}.
For the displayed fiber member, i successive odd steps give 3^j v-1;
removing its powers of two gives the same burst endpoint for every i.
These are positive integer fibers, not arbitrary symbolic words.

### No smaller direct Q predecessor of an odd power of three

For odd d>=1, x=pi(3^d)=(2,(3^d+1)/4) has no direct Q predecessor p
with rho(p)<rho(x). This includes every incoming valuation and every region.

Proof. Put R=3^d+1 and lambda=log_2 3. The possible actual incoming odd endpoints in the fiber
are 3^d and m=(3^(d+1)+1)/2. The first is divisible by 3, so
2^ell*3^d+1 cannot have a ternary divisor. For the second,

    N=2^ell m+1=2^(ell-1)3^(d+1)+2^(ell-1)+1.

A smaller parent has 2^J<=rho(p)<R and
N=rho(p)(3/2)^J<R^lambda. Since m>=R,
ell<(lambda-1)log_2 R<log_2 R. Divisibility by 3 requires ell even.
Put k=ell-1, positive odd, with k<3^d. The elementary identity
v3(2^k+1)=1+v3(k) is at most d, since otherwise 3^d divides k.
Thus J=1+v3(k). Now

    rho(p)>2^(k+J)3^(d+1-J) >=4*3^d>R,

a contradiction. The middle inequality uses 2^k>=2k, k>=3^(J-1), and
2^(J+1)>=4. The valuation identity follows by factoring a^3+1 repeatedly,
after the odd exponent prime to 3 case; no external theorem is assumed.

The incoming parametrization yields a complete finite algorithm for smaller
direct parents of any given target of rank R: J<log_2 R and N<R^lambda
bound the finitely many fiber endpoints and ell. The checker uses this
derived bound, not an arbitrary cap. It confirms the theorem for odd d<=41.

### A smaller inverse ancestor needs more than d+1 odd letters

Let n=3^d and M=(3^(d+1)+1)/2. For any d>=1, a literal shortcut path
from 0<m<3^d to M must have more than d+1 odd steps.

Proof. Suppose its length is t>=1, odd count q<=d+1 and carry B. Then

    2^t M=3^q m+B,
    c=(2^(t-1)-B)/3^q
      =m-2^(t-1)3^(d+1-q)

is an INTEGER. Since c and m agree modulo 2^(t-1), their first t-1
parities agree, including when c is zero or negative.

If the last letter from m is odd, its previous value is 3^d; the
corresponding orbit from c has value zero. Zero has no other integer
predecessor under T. Thus c=0, its earlier letters are all even, q=1,
and m=2^(t-1)3^d>=3^d, a contradiction.

If the last letter is even, its previous value is 3^(d+1)+1; the orbit
from c has value 1. Nonpositive integers cannot reach 1, so c>=1.
The prefix formula gives 2^(t-1)=3^q c+B_prefix>=3^q c. Consequently

    m=2^(t-1)3^(d+1-q)+c >=3^(d+1)c+c>3^d,

again a contradiction.

For odd d this controls the noncanonical member M of the Q fiber.
The canonical member 3^d has no smaller positive literal predecessor:
before a first odd letter there are only divisions by two, and an odd
image cannot be divisible by 3. Therefore a rho-smaller Q ancestor of x,
if one exists, requires more than d+1 literal odd steps to reach its fiber.
No larger odd budget is excluded.

The precise failure point of extending this proof is q>d+1: c need not
be an integer. A rational shadow can reach zero through -1/3, so the
integer predecessor argument disappears. No denominator-payment theorem
is supplied there. A rational-shadow budget would be an additional premise.

Complete finite checks decide every m<3^d for d=1,3,5,7,9 by actual
trajectories and find no predecessor of M. This is not an arbitrary-d
nonexistence theorem. It does show that merely enlarging the inverse
budget to reach the SAME first successor cannot be a universal repair
even on these small inputs. A repair must sometimes move to a different
forward meeting point.

The inverse-word proof uses that c is an ordinary integer, sign separation,
and zero's unique integer predecessor. The analogous positive-sign argument
also works for powers of five under 5x+1; this is an obstruction to a supplier,
not a convergence theorem. With 3x-1, the even-last shadow is -1 and the
positivity deduction does not apply. The finite checks do not extend the
odd-letter bound.
