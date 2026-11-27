---
name: theory/models_computation/L9891_finite_lattice_obstructions/_proof
desc: "Author argument with literal-integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# theory/models_computation/L9891_finite_lattice_obstructions/_proof

***

## 1. Exact transport and inversion: proved

Put D_r F(n)=F(floor(n/r)), with F(0)=0. D_2 and D_3 commute and are locally
nilpotent on any fixed input. Thus every function R with R(0)=0 has the unique
locally finite representation

    delta=(I-D_2)(I-D_3)R,
    R(n)=sum_(a,b>=0) delta(floor(n/(2^a 3^b))).

For even n, shifting a gives R(n)-R(n/2)=S_3 delta(n). For odd n, and b>=1,

    floor((3n+1)/(2^(a+1) 3^b))
      =floor(n/(2^(a+1) 3^(b-1))).

To check the floor, write n modulo the denominator on the right. Its remainder
is odd and at most that even denominator minus one, so the added 1/3 cannot
cross the next multiple. Separating b=0 in R(Tn) proves exactly

    R(n)-R(Tn)=S_3 delta(n)-1_[n odd] S_2 delta(Tn).

This is an invertible representation of arbitrary R, not an existence theorem
for a paying R. Without a restricted construction principle, its existence
question is just the original rank problem.

## 2. Scope of the finite-support argument

### Arbitrary height coefficients do not obey the claimed mean asymptotic

Take the ONE FIXED nonnegative function

    delta(m)=2^H(m) if H(m) is a power of two, and 0 otherwise.

This is of the stated form phi(m mod 1,H(m)). On the dyadic shell of height
H=2^j, the height-H spike contributes 2^H to both S_3(n) and S_2(Tn), for every
odd n in the shell. The next lower spike has height H/2. Hence the odd drop is
O(H 2^(H/2))=o(2^H), while the asserted estimate
(log_3(2)-1) sum_h mean(phi(h)) has a nonzero leading coefficient times 2^H.
The assertion is false even where the sum of absolute height means is large.
This refutes that proposed mean estimate, not the existence of a paying
height-dependent reserve.

### Compact support is not fixed finite leading-digit information

Let R_4(n) count pairs (a,b) with floor(n/(2^a 3^b))=4. It jumps by one at
n=2^A 3^B, A>=2, B>=1: the interval (n/5,n/4] acquires the unique smooth
endpoint n/4 and loses none at n/5. By choosing A and B large, n-1 and n have
any prescribed finite number of common leading binary and ternary digits and
the same heights. The adjacent units n-1,n+1 give the same counterexample:
n+1 creates no further threshold here, and both are units. Explicit tests use
(A,B)=(21,17),(41,35), with eight common leading digits in each radix.

Therefore compactly supported delta does not reduce to degree zero of
Theorem G merely by asserting that it sees only the top digits.

### A correct, narrower compact-support obstruction

The PURE additive lattice function R_delta cannot be a strict unit rank for
any real delta of finite support, even with signed coefficients. This has a
separate proof. At sufficiently large n write

    S_3 delta(n)=A(log n),
    S_2 delta(n)=B(log n),

where A and B are finite-valued piecewise-constant periodic functions of
periods log 3 and log 2. Their normalized means are

    mean(A)=W/log 3, mean(B)=W/log 2,
    W=sum_m delta(m) log((m+1)/m).

Every continuity interval for A contains arbitrarily large even units, so
strict payment on even edges forces every value of A on those intervals to
be positive. In particular W>0. The two log phases
(log n mod log 3, log n+log(3/2) mod log 2) are dense: irrational rotation
supplies arbitrarily large real logarithms in each open phase rectangle,
and the corresponding exponentially wide intervals contain odd units.
The O(1/n) correction from Tn leaves any chosen continuity rectangle intact.
Thus odd payment forces A(u)>B(v) for every pair of continuity cells. Averaging
would give W/log 3>W/log 2, impossible for W>0. There are finitely many cell
values, so strict signs cannot be lost in this averaging.

This proof concerns the pure additive R_delta. It does not exclude arbitrary
local corrections, nonlinear functions of several R_m, or height-dependent
delta. Those need separate arguments.


## 3. An exact finite-vector return

Use q and f=(q,H,v2(n),v2(n+1),v2(n+10)) from
[[theory/models_computation/L9883_local_feature_circulation/_index|L9883's complete terminal machine]].
Let lambda also include ternary length L, the first six ternary digits,
and the transient transition path before entry into the class reachable
from reset state 41. Define R_m(n)=#{(a,b)>=0:floor(n/(2^a3^b))=m}.

The exact input `lattice_return.json` in the shared evidence assets gives
positive units n,m with m=T^1054(n). The word contains 665 odd letters.
Both endpoints have f=(94,1119,0,1,0), L=706, leading word 210001 and
the same transient path. They also have equal R_1 through R_256.
The checker replays all 1054 parity, unit and halt guards, computes
canonical words, and independently recomputes every lattice coordinate.
It does not use a stored equality flag as evidence.

Every function of this complete returned data has equal values at the
endpoints. Strict decrease on every native edge, scalar or finite
lexicographic, would force a strict endpoint decrease. This contradiction
requires no regularity or lower bound on the function. It does not apply
to larger supports whose coordinates were not returned, arbitrary extra
leading information, or the entire height-indexed profile.

The pure additive obstruction in Section 2 applies to every fixed finite
support, but allows no arbitrary local correction. The finite-vector
return allows arbitrary nonlinear local correction, but only for the
specified returned 256-coordinate data. These are different scopes.
