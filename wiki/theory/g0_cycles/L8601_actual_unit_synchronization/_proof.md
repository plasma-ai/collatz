---
name: theory/g0_cycles/L8601_actual_unit_synchronization/_proof
desc: "Actual signed normalizers force a literal lower word and an original-pair projection. Author argument."
tags: []
sources: []
created: 2026-10-28T11:08:15Z
updated: 2026-10-28T11:08:15Z
---

# theory/g0_cycles/L8601_actual_unit_synchronization/_proof

***

For a nonzero rational z write N(z)=|z|2^-v2(z)3^-v3(z). A strict
ordinary pair has N(x_i-x_j)<1. The literal recurrence is
x_(i+1)=(3*x_i+1)/2^e_i with e_i=v2(3*x_i+1).

Let x_i be one literal odd rational orbit, with common denominator D prime
to 6 and odd numerators. Let gamma=(g_a,g_b,g_c) be a primitive integer
zero-sum vector, with g_a odd. Suppose two original forms have exactly this
ordered vector on labels (a,b,c) and (a',b',c'). Suppose the two upper
segments b to b' and c to c' are the same word w of length r and exponent
sum f, with affine map

```text
T_w(x)=P*x+C,  P=3^r/2^f.
```

Orient the comparison so b' >= b. Let u1,u2 be the ACTUAL signed normalizing
units, so u_i*T_i=N(T_i). Assume u2/u1=1/P. Then

```text
Z=N(T1)-N(T2)=(u1*g_a/P)*(x_(a+r)-x_a'),             (SYN)
```

and the lower orbit really follows w from a to a+r.

Proof. Write u_i=sign(T_i)*2^-s_i*3^-t_i. Every zero-sum original form has
even numerator, hence s2>=1. The unit ratio forces s1=s2+f>=f+1.
An exact odd valuation word of total exponent f is one residue class modulo
2^(f+1) in the odd 2-adics. Both x_b and x_c lie in that class. Since
T1 is zero modulo 2^(f+1), g_a+g_b+g_c=0, and g_a is odd, x_a lies in the
same class. Thus its ACTUAL next r steps are w, not just a congruence path.
Apply T_w to x_a,x_b,x_c and use zero sum to cancel its constant C. This
gives (SYN).

The extra binary digit is necessary. Divisibility only by 2^f would allow a
larger final valuation; s2>=1 supplies exactness. No independence of the
normalizers or of overlapping congruence windows is used.

The scalar eta=u1*g_a/P belongs to Z[1/6], and N(eta)=strip23(|g_a|)>=1.
For a distinct close gap, D*Z is nonzero even and |Z|<2, so N(Z)<1.
Multiplicativity in (SYN) therefore gives N(x_(a+r)-x_a')<1: an ORIGINAL
ordinary pair is strict. If its two indices coincide, Z=0 instead.

**Standing: proved at author scope.** In the strict-or-close assembly,
this entire class is redundant on the no-strict event. The projected pair
may use a label outside the original six-label support; this does not assume
the support-local projection contradicted by the retained obstruction.
No SU3 premise is needed for the deterministic implication.
