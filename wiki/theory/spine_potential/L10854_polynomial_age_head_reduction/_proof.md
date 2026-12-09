---
name: theory/spine_potential/L10854_polynomial_age_head_reduction/_proof
desc: "Polynomial age retains exact outgoing boundaries and converts a source-priced two-window defect bound into the complete Green estimate. Complete argument."
tags: []
sources: []
created: 2026-10-29T00:04:10Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L10854_polynomial_age_head_reduction/_proof

***

Use the positive shortcut map T(x)=x/2 for even x and (3x+1)/2
for odd x; lambda_t(z)=3^o_t(z)/2^t. Put sigma=7/20,
w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)), and
W_H=sum_(B_H)w. Let ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
and tau_g(z) be its actual successive sample times. Set

```text
gamma(z)=min{g>=1:R^g(z)<=z/2}, infinity allowed,
p_g(z)=1_(g<gamma(z))lambda_tau_g(z)^sigma,
a(z)=sum_(g>=3)p_g(z),
V_(H,g,q)=sum_(z in B_H)w(z)p_g(z)^q.
```

The threshold belongs to the original z. Every source keeps its complete
actual future; an infinite head and its cycle tail are not removed.

Put theta_g=((g+64)/64)^2 and c=4/5. Shift the first term of
sum_(g<N)theta_(g+2)(V_(g+2)-c V_g) by two indices. This gives
exactly the displayed identity, including both outgoing terms and also
N=0,1 when some indices coincide. Furthermore

```text
theta_(g+2)/theta_g<=1089/1024,
theta_g-c*theta_(g+2)>=(191/1280)*theta_g.
```

Dropping the two nonpositive boundary terms and retaining only the
positive aggregated defects proves the inequality. The positive part is
after the complete original-band sum, never before it.

For each fixed original z, Holder gives at finite N

```text
(sum_(3<=g<N)p_g(z))^q
 <= [sum_(g>=3)theta_g^(-1/(q-1))]^(q-1)
      sum_(g<N)theta_g p_g(z)^q.
```

The reciprocal sum is at most 65 for q=2 and at most 197/5 for q=7/4,
by bounding the complete sum from g=0 by one plus the corresponding
integral. Sum against ORIGINAL w(z); monotone convergence then applies.
No finiteness or termination of a head was assumed.

To bound the actual first window at q=7/4, use Holder exponents 9/8 and 9.
The source moment satisfies

```text
sum_(B_H)w(z)^(9/8)<=C*2^(-31H/32).
```

Indeed w(z)^(9/8)=2^((63/40)v_3(z+1))/(z+1)^(63/32).
For each relevant j, the divisor count is at most 2^H/3^j+1, which is
at most 3*2^H/3^j since 3^j<=2^(H+1). The resulting geometric series
converges because 2^63<3^40. The denominator supplies 2^(-63H/32).

The first H parity bits biject with residues modulo 2^H: extending a
prefix picks one of the two lifts of its residue, since its odd multiplier
is invertible modulo 2. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus every positive band B_H gives the exact count

```text
sum_(B_H)lambda_H(z)^s=2^H*phi(s)^H,
phi(s)=(2^(-s)+(3/2)^s)/2.
```

For H>=1 the first window has length H. Discarding only its survival
indicator and combining these two bounds, with r=sigma*q, gives

```text
V_1 <= C*2^(-3H/4)*phi(9r)^(H/9)
    <= C'*W_H*phi(9r)^(H/9).
```

The lower bound W_H>=2^(-7/4)2^(-3H/4) justifies the last inequality.
At q=7/4, r=49/80; exact radical brackets prove
phi(441/80)<2^(9/4), yielding the stated exponent 1/4. H=0 is a finite
case absorbed in the constant. No independence of source valuations and
parity was assumed: Holder keeps every actual first member.

Under the proposed Q bound, the finite identity and Holder estimate give

```text
M_(H,7/4)<=C*2^((4/7)max(1/4,beta)H).
```

This is HEAD_(7/4) with the displayed delta. All roots below 4096 enter
1 by the exact finite-core replay; their full contracting 1,2 tails pay
the finitely many lower bands. The [[theory/spine_potential/L10851_head_moment_decoupling/_index|head-moment reduction]] then
gives a summable O(2^(-delta H)) cost for b*a, D finite, and the held L529
consumer. Beta<=1/4 permits delta=1/28. This is a conditional implication;
the needed Q estimate is not a conclusion of the identity.

Every fixed contracting positive cycle has a finite polynomial-age
energy. Native minus has R_-(10)=10 and multiplier 9/8, so its energy
and defects diverge. Native five loses the initial source margin:
phi_5(441/80)^16>2^45, so its corresponding exponent exceeds 5/16.
The integer source, threshold and full cycle tail remain present.
