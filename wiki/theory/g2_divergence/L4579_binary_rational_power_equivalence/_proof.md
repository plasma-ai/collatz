---
name: theory/g2_divergence/L4579_binary_rational_power_equivalence/_proof
title: "Proof: Binary integer orbits and a rational-power window"
desc: "A positive growing binary residue orbit is equivalent to a nearest-integer rational-power window, with its boundary cases explicit."
tags: []
sources: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T11:54:18Z
---

# Proof: Binary integer orbits and a rational-power window

***

Put r=q/p. For an integral binary orbit,

    q u_(n+1)=p u_n+d_n, d_n=s_n-s_(n+1).

Its normalized sequence has a limit xi by summing the bounded
perturbations. Since y_(n+1)-1>=lambda(y_n-1), we have
xi>= (y_0-1)/q>0. Summing the recurrence from n onward gives

    eps_n=xi lambda^n-u_n
         =sum_(j>=0) d_(n+j) q^j/p^(j+1)
         =[s_n-(1-r)sum_(j>=1)s_(n+j)r^(j-1)]/p.

Thus |eps_n|<=1/p, with negative sign for s_n=0 and positive
sign for s_n=1 unless the future is constant. A constant future
would give q^k|(y_n-s_n) for every k, forcing y_n=s_n in {0,1},
impossible here. Hence eps_n is nonzero. Since q/p<1, its sign
gives y_n=ceil(q xi lambda^n), with no integer ceiling argument.

Conversely take xi>0 in the stated window, and let u_n be the
unique nearest integer; p>=3 makes uniqueness immediate. Then
d_n=q u_(n+1)-p u_n is integral and has absolute value at most
1+q/p<2. It lies in {-1,0,1}. If consecutive nonzero digits d_n
and d_m were both +1, then

    eps_m=1/p+r eps_(m+1)>=(1-r)/p>0,
    eps_n=1/p+r^(m-n) eps_m>1/p,

a contradiction. The negative case is identical. Nonzero digits
therefore alternate. They are infinite: an eventual recurrence
q u_(n+1)=p u_n forces every tail u_n divisible by every power of
q, hence zero, which contradicts xi>0.

There is consequently a binary sequence s with
d_n=s_n-s_(n+1). Set y_n=q u_n+s_n. Direct substitution gives the
asserted integer orbit and legal residue. Since xi>0, u_n>=0,
so y_n>=0. The fixed states 0 and 1 cannot occur in this orbit,
since they would force the future fixed and xi=0. Thus y_n>=2.
The same tail identity proves the sign and ceiling formulas.

At p=243,q=128, the original Collatz coordinate adds the independent
arithmetic condition y_0=107 modulo 115, with
z_0=(36y_0-172)/115. The equivalence does not prove that no xi
exists with this original-class condition. At p=3,q=2 every
positive integer y_0>=2 has a legal growing orbit, while y_0=1 is
fixed. Thus the rational-power window alone is not an exclusion
argument. Signed cycles likewise cannot be excluded by this
positive-growing binary hypothesis without an extraction theorem.
