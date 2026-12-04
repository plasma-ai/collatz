---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/retained_interfaces
desc: "Self-contained repunit and synchronization lemmas, with separate H/H and probability hypotheses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:12:38Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/retained_interfaces

***

Standing: author-recorded. The repunit classification and actual-unit
synchronization are retained below with their full arguments. The H/H
classification and the probability interfaces are explicit conditional
inputs to the indicated deductions; no broader theorem is asserted here.

## Repunit classification (L8571 interface)

For integers a|n, 1<=a<=n, put Q(n,a)=(2^n-1)/(2^a-1). The case a=n is Q=1.

**Proved, author, elementary with a bounded exact enumeration.** If
Q(n,a)/Q(m,b) is a power of three, its exponent has absolute value at most
two. The complete possibilities, apart from identical parameters, are:

* Both Q values are one.
* One is one and the other is Q(2,1)=3 or Q(6,3)=9.
* n=m, and the distinct divisors {a,b} are {1,2} or {3,6}.
* Unequal nontrivial lengths: Q(2,1),Q(6,3), or any two different-length
  entries in {Q(3,1)=7,Q(6,2)=21,Q(6,1)=63}.

Only the cases whose divisors divide the common n are admitted in the third
item. Overlap between items is harmless.

Here is the finite reduction, without a primitive-divisor theorem. Write
U_j=2^j-1, and suppose first n>m and a<n,b<m. Let d=gcd(n,m). The identity

    gcd(U_n,U_m)=U_d

implies U_n/U_d and U_m/U_d are coprime. Equality of the prime-to-three parts
of U_n U_b and U_m U_a therefore implies

    strip3(U_n/U_d) divides U_a.

The elementary valuation formula v3(U_n)=0 for odd n and
v3(U_n)=1+v3(n/2) for even n follows by factoring the initial even exponent
and applying the binomial expansion to powers of three. In particular
3^v3(U_n)<=3n. It follows that

    2^(n-d-a) < 3n.                                   (Q1)

Both d and a are proper divisors of n. Unless a=d=n/2, their sum is at most
5n/6, so Q1 gives 2^(n/6)<3n. This is false for every n>=64: it fails at 64,
and 2^(n/6)/n is increasing thereafter. Thus n<=63.

If a=d=n/2, U_n/U_d=2^(n/2)+1 is coprime to U_a. Its prime-to-three part
must be one, so it is a power of three. The only positive exponents j with
2^j+1 a power of three are j=1,3. Indeed even j gives no divisibility by
three; for odd j>=3 reduction modulo eight makes the exponent of three
even, and factoring 3^(2r)-1 gives two powers of two differing by two,
namely two and four. Thus n=2 or 6, also below 64.

It remains to check all 1<=m<n<=63 and all proper divisors. Grouping Q values
by their prime-to-three part gives exactly the unequal-length entries in the
list. The complete enumerator is repunit_check(63) in
evidence/util/repunit_certificate.py. It checks every admissible pair, not a sampled
coefficient range. There are 42 distinct same-group pairs in that finite
check. The only unequal-length pairs are (3,9), (7,63), (7,21).

For n=m and a!=b, the equation reduces to U_b/U_a being a positive power of
three, after choosing b>a. Then U_a divides U_b, hence a divides b. A
geometric repunit Q(b,a)>1 is a pure power of three only when (b,a)=(2,1)
or (6,3). For completeness: if a is even, its ternary valuation is v3(b/a),
so Q(b,a)<=b/a would be necessary, contradicting its size. If a is odd,
b/a must be even. Factor off 2^a+1; the remaining geometric sum in 2^(2a)
again cannot be a power of three unless it has one term. The preceding
2^a+1 calculation finishes. This also treats the Q=1 cases.


## Actual-unit synchronization (L8601 interface)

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
## Focused genuine H/H interface

For two actual genuine canonical triangles, each having one low label and
two high labels, suppose all three higher formal coefficients A2,A1,B1
in quiet_clusters.md (HP) agree. The focused H/H input asserts eventual
zero gap or an original strict pair for a distinct close residual, with
the actual primitive divisors and signed units retained. Its proof uses
literal virtual upper returns and the BOD minimum and word-density bounds.
Only this genuine H/H assertion is used as a conditional input here.
The proposed mixed H/L virtual-word extension is unproved and is not used.
The separate L8607 proof provides the available mixed conclusion.

## Probability interfaces, separate from deterministic reductions

The LOW carrier input is stated in the proof of L10885: for every fixed b>0,
all nonaligned LOW forms have actual s+log2(3)*t<=b*h with probability
1-o(1). Its broader carrier theorem is not reconstructed here.
For the long-cluster consequences, assume a simultaneous actual content
bound O(log K), a simultaneous block-type density event, and the quiet
response inequalities (Q) of the proof of L10886. To conclude probability
coverage for pairs, additionally assume that the union of nonquiet recipes
and quiet bottom-separated recipes has probability o(1). These are
explicit hypotheses, not conclusions of the deterministic cluster algebra.
Their inherited names are L8585, L8599 and L2322 respectively; naming them
does not strengthen their author scope or supply omitted proofs.

The S-unit and logarithmic-form hypotheses are stated at their consumption
sites. None of these rational-law inputs supplies a literal integral full
return certificate or proves L526.
