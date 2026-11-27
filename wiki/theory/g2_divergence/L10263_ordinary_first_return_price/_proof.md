---
name: theory/g2_divergence/L10263_ordinary_first_return_price/_proof
title: Proof of L10263
desc: |
  Complete author argument, original-source accounting and scope limits.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L10263

***

**Standing.** Author-recorded proof, without independent review or Lean
verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence/_index|The finite checks]] support the
stated identities and examples, not an infinite exclusion.


## Prefixes and the general coset

Write E(y)=3y/2 for even shifted y and C(y)=(y+1)/2 for odd shifted y.
The ordinary shortcut orbit is shifted by z=n+1. Its literal prefixes obey
P_0=(1,0), P_(t+1)=3P_t on E and P_(t+1)=P_t+(0,2^t) on C.
Both coordinates are nonnegative and nondecreasing. All a_t are odd powers of
three. No freely chosen parity word replaces this fixed ordinary source.

At y=2^e q the actual first return to an even state is E^e C^K,
with the parameters in the statement. The next letter is E.
[[theory/g2_divergence/L4915_unweighted_actual_first_return_images/_index|L4915 supplies a paid original preimage]]
of the primitive direction (1,2^N-z) with an odd scalar J and an odd initial
root. Its native evaluation unit is 2^(T+e) for K=1 (target quotient 2),
and 2^N for K>=2 (target quotient 1). Multiply the row by m/gcd(m,J),
which is odd. Its output scalar is then an odd multiple of m, so it belongs
to the specified coset. This proves nonemptiness without a fixed-template
occurrence assumption.

Every F_1 leading column is divisible by m. Its leading coefficient is odd
because the coefficient sum is odd. The coset forces F_1(z) to be nonzero
with valuation exactly N and divisible by m. Thus the full output gcd g is
odd and divisible by m. Dividing both original coordinates by g leaves
precision N. With M=N+1,

    a_M=3^(e+1)a_T,
    height(F_1/g) <= (a_M+E_M)B_T/m = 3^e(1+C_M)B_T.

The endpoint identity a_M z+E_M=3*2^N w gives exactly

    2^N/[3^e(1+C_M)B_T]
      = (a_T/(w B_T)) (z+C_M)/(1+C_M).

Also 2^N m<=|F_1(z)|<=B_T(a_M z+E_M), hence B_T>=a_T/w.
For the fixed z the remaining factor lies between 1 and z. The coordinate
ratio C_M cannot be silently dropped; the endpoint identity eliminates it
only through this coupled expression. The row gcd is a separate operation
and need not preserve the prescribed coset.

## The complete K=1 kernel and its price

Put a=a_T, E=E_T, c=3^(e-1), m=3a and C=2bq-1=4w-3.
The local prefixes before the return are (3^j,0) for j<e and
(b,2^j-2^e) for e<=j<=e+1. An initial root has local leading
coefficient s. Comparing its leading coefficient and its value gives

    c_(e+1)=-s q, c_e=r,
    sum_(j<e) 3^j c_j = S=s(1+bq)-br.

Conversely these equations give every integral root. The original leading
coefficient is a*s, so an odd root means s odd. Put

    U=s-2c r, V=r-3q s.

The original output is

    F_1=(m U,3E U+2^(T+e)V),
    F_1(z)=-2^(T+e)C r.

Here gcd(C,m)=1. Therefore the specified nonzero coset is exactly r=2m t
with t odd, and its complete content is

    gcd(F_1)=m*gcd(U,Ct), U=s-4cm t.

This includes both original coordinates: the second is -zmU-2^N mCt.

To minimize the early price, reduce each low ternary digit to {-1,0,1}
and carry into the next place. For a digit d and its balanced residue d',
|d|>=|d'|+|(d-d')/3|. The triangle inequality shows that carrying cannot
increase total l1 price. The last coefficient is unrestricted, so this
proves the truncated balanced representation attains m_e(S). It also gives

    |S|/c <= m_e(S) <= |S|/c+e.

The exact minimum B_T follows. Odd s,t give B_T>=q+2m. For the upper bound
choose t=1 and s nearest odd to 2bm/(1+bq), so |S|<=1+bq and
q|s|<=2m+q. Then m_e(S)<=1+3q+e, proving the upper bound.
In particular a/(w B_T)<=1/(6w). On a hypothetical divergent source this
price-only proxy tends to zero along K=1 anchors. This is a limitation of
this triangle estimate, not a refutation of a conditional contradiction
argument whose antecedent is itself open.

## Explicit higher precision with complete content

For u odd, d>0 and gcd(u,d)=1, put

    h=gcd(C,d), delta=C/h, t=d/h,
    s=delta*u+4cm*t, r=2m*t.

The preceding equations give the exact output

    F_1=m*delta*(u,-2^N d-z u).

The target is primitive; its value is -2^N d. Thus its complete content is
m*delta and its precision is N+v2(d). If d is odd the row is in the
prescribed coset; otherwise it is a valid row at higher precision outside it.
Odd multiples of (s,t), with minimal balanced early digits, form a paid
family. An optimum within this family only needs odd multipliers eta up to
B_1/(q|s|+2m|t|), by the obvious lower price.

This family is not necessarily the whole native scalar family. In fact the
complete native image in (leading coefficient, value) coordinates is

    m Z x 2^(N-1) C Z.

The leading generator is m(1,0); the r generator has leading coefficient
an even multiple of m, which can be canceled. Consequently the least scalar
for the displayed primitive target is

    lcm(m/gcd(m,u), C/gcd(C,d)).

For example z=2,T=0,u=3,d=1 gives m=3,C=5,N=2. The row (30,2,-9)
has F_0=9Z-18 and F_1=(15,-50)=5(3,-10), whereas the canonical family
starts at scalar 15. No claimed native minimum is inferred from that family.

At a fixed eligible anchor take d=2^j and u nearest odd to -2^(N+j)/z.
For the canonical multiplier eta=1 put

    s_*=(2^N-4bE)/z,
    B_*=q|s_*|+2m+|2w*s_*-2bm|/c >0.

Since s=2^j s_*+C*(u+2^(N+j)/z) and the parenthetical error has magnitude
at most 1, the preceding bounds on m_e give

    |B-2^j B_*| <= qC+2wC/c+e,
    B/2^(N+j) -> B_*/2^N.

The full scalar mC is fixed and the coefficient gcd divides it. This
construction supplies arbitrarily high precision with linear price, and its
primitive quality tends to z, not infinity. It does not exhaust growing
windows.

## A paid K>=2 construction

Set L=2w-1 and choose v odd nearest 2m/L. Put
rho=2m-Lv, c0=(v+rho)/2, u=rho+2c0. Use coefficients at e,e+1,k-1,k

    2rho L+2c0, -rho L-c0, -2rho(w-1)-2c0, c0,

adding entries at coincident positions. Substitution in the actual local
prefixes, or the explicit lift in L4915, gives an odd initial root and
F_1(z)=2^N[Lc0-(w-1)rho]=2^N m. Its leading coefficient is b a_T u,
so gcd(F_1)=m: the value has no odd factor beyond m and the leading entry
is odd and divisible by m. The row price is at most

    (8w-5)|rho|+6|c0|
      <=(8w-2)L+6m/L+3 <=16w^2+6m/w+3.

This is a feasible price, not a subcritical cofinal estimate. Signed 9Z at
z=0 vanishes and remains excluded from the nonzero consumer. On the native
quinary lattice z=3x+1 the analogous K=1 content factor is 8w-5 and m=5a;
the coset forces price at least 10a. It does not imply an exclusion there.
