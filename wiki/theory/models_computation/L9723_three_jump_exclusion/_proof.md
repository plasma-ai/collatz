---
name: theory/models_computation/L9723_three_jump_exclusion/_proof
title: "Proof of the three-jump exclusion"
desc: "Interval normal form, odd algebraic norm and an effective finite conductor comparison."
tags: []
sources: []
created: 2026-10-29T14:00:00Z
updated: 2026-10-29T14:00:00Z
---

# Proof of the three-jump exclusion

***

Author proof, with the finite reduction checked by exact integer arithmetic.
No independent verification or claim of novelty is attached. The only
published quantitative input is Rhin's 1987 Proposition, printed p. 160,
equation (7), as recorded in
[[../library/rhin_1987_pade_effective_measures/proposition|the checked published Proposition]]. Its printed
statement was checked against the page image; its proof is not rederived.

## Statement

Let a positive exponent word have length n, sum E, gcd(n,E)=1,
n<E<2n and D=2^E-3^n>1. Put

    A_j = a_1+...+a_j, A_0=0,
    N = sum_(0<=j<n) 3^(n-1-j) 2^A_j,
    r_j = jE modulo n,
    f(r_j) = A_j-floor(jE/n).

Extend f to integer arguments by f(r+n)=f(r)+1, and let J be the
number of nonzero jumps d_r=f(r)-f(r-1), 0<=r<n. Equivalently J is
the support size of (1-X) sum_r 2^f(r) X^r modulo X^n-1/2.

**Theorem.** If J=3 then D does not divide N. Thus no positive ordinary
3x+1 cycle with coprime odd/even counts has J=3. The one-jump and two-jump cases are treated separately in
[[theory/models_computation/L9696_word_level_relations/_index|L9696's word-level relations]].
The statement does not bound J for a general hypothetical cycle and does
not cover a primitive word whose counts have gcd greater than one.

## 1. Exactly three jumps have an interval normal form

Put r0=E-n, so 0<r0<n. The word's positivity is equivalent to

    f(r+r0)-f(r) >= 0                       (all integer r).

Indeed the exponent leaving phase r is 1+f(r+r0)-f(r), and the
coprimality hypothesis makes the temporal phases visit every residue r.
The left side is the sum of the jumps in a circular interval of r0
consecutive positions. Every such interval therefore has nonnegative sum.
The sum of all n jumps is one.

For any two distinct positions on an n-circle and 0<r0<n, some
r0-position interval contains the first and excludes the second. This
follows, for example, by sliding the interval: the proper consecutive
set of starting positions covering one point differs from its translate
covering the other.

When exactly three jumps are nonzero, they cannot all be positive or
all negative, since they are nonzero integers with sum one. If there
were only one positive jump, an interval containing a negative jump
and excluding that positive jump would have negative sum. Thus the
jumps are p,q,-s with p,q,s positive. An interval containing -s and
excluding q must contain p and gives p>=s; likewise q>=s.
Since p+q-s=1, necessarily p=q=s=1.

Rotation of the original exponent word rotates these jump positions.
More explicitly, a temporal rotation through k positions, with phase
q=kE modulo n, replaces f by

    f_new(r)=f(r+q)-f(q),

using the extended f. Because gcd(n,E)=1, any circular shift can be
obtained. Choose the positive jump immediately following the negative
jump as position zero. The profile becomes

    f(r)=1 for u<=r<v;  f(r)=0 otherwise,
    0<u<v<n.

This interval must satisfy **u>=2n-E**. To see necessity, suppose
u<n-r0 and put r=min(v-1,n-r0-1). Then r belongs to the interval,
r+r0<n, and r+r0>=v; hence f(r+r0)-f(r)=-1, a forbidden zero
exponent. Conversely u>=n-r0 makes every step leaving the raised
interval wrap around the circle, and positivity holds. Thus the exact
normal form is

    2n-E <= u < v < n.

This classification is a proof, not an inference from the finite test.

## 2. Ordinary integrality forces an odd algebraic norm divisor

Choose integers a,b with aE+bn=1 and set g=3^a 2^b modulo D.
Then g^n=2 and g^E=3. Put h=g^(-1). Termwise substitution in N gives

    N = g^(E(n-1)) P(h) modulo D,
    P(X)=sum_(0<=r<n) 2^f(r) X^r.

Both 1-h and 2 are units modulo D: (g-1)(1+...+g^(n-1))=1.
For the interval normal form,

    2(1-h)P(h) = 1+2h^u-2h^v
                = 1+g^(n-u)-g^(n-v) modulo D.

Consequently D|N would imply S(g)=0, where

    S(T)=1+T^(n-u)-T^(n-v).

Let theta^n=2 and let B be the integer matrix of multiplication by
S(theta) on the basis 1,theta,...,theta^(n-1). Write H=|det B|.
The polynomial T^n-2 is Eisenstein at two; S has smaller degree, so
H is a nonzero positive integer. Modulo two, theta is nilpotent and
S(theta) has constant term one, so H is odd.

Evaluation at g is the row vector e=(1,g,...,g^(n-1)) modulo D.
If S(g)=0 then eB=0. Multiplying by the adjugate gives (det B)e=0;
its first coordinate is det B, hence **D|H**. This works for a
composite conductor and requires no field or squarefree hypothesis.

## 3. Positivity supplies the norm bound

In column j of B the three nonzero entries have magnitudes:

- 1,1,1 when 0<=j<u;
- 1,2,1 when u<=j<v;
- 1,2,2 when v<=j<n.

The positions are distinct because 0<n-v<n-u<n. Hadamard's inequality
therefore gives

    H^2 <= 3^u 6^(v-u) 9^(n-v)
         = 3^(2n-u) (2/3)^(v-u)
         < 3^(2n-u) <= 3^E.

The final inequality is precisely where positive exponents, via
u>=2n-E, enter. Thus **D^2>=3^E excludes D|N** for every J=3 word.
The bound is restricted to three jumps; an unrestricted class minimum
need not have this profile.

## 4. An effective finite reduction for the conductor comparison

The imported published result is

    |u0+u1 ln 2+u2 ln 3| >= H0^(-13.3),
    H0=max(|u1|,|u2|)>=2.

Apply it to (u0,u1,u2)=(0,E,-n). With Delta=E ln 2-n ln 3>0,

    D=3^n (exp(Delta)-1) > 3^n Delta
      >=3^n E^(-13.3) > 3^n (2n)^(-13.3).

For n>=600 split into two cases.

If E>=5n/3, then (32/27)^(n/3)>2, because n>=15 and
32^5>2*27^5. Hence D>3^n>3^(E/2).

If E<5n/3, use

    3^(n/6) > (2n)^13.3                  (n>=600).

At n=600 the thirtieth powers are the exactly checked inequality
3^3000>1200^399. The logarithmic difference has derivative
ln(3)/6-13.3/n>1/6-13.3/600>0 on n>=600. Thus

    D > 3^n (2n)^(-13.3) > 3^(5n/6) > 3^(E/2).

No decimal approximation enters this reduction. For 3<=n<600,
n<E<2n and D>1, exact integer enumeration of D^2<=3^E yields only

    (n,E,D) = (3,5,5), (5,8,13), (10,16,6487).

The last type has gcd(n,E)=2 and is outside the theorem. At (3,5),
the sole interval is (u,v)=(1,2), with H=9, not divisible by 5.
At (5,8) the three intervals (2,3),(2,4),(3,4) have H=35,37,3,
respectively, none divisible by 13. This completes the proof.

## Standing and use

The exact finite reduction, the four exceptional norms, the interval
classification on small words, and the matrix inequalities are checked
by [the exact finite certificate](evidence/main.py). The checker may
equivalently multiply S(theta) by theta^v, obtaining
theta^v+2 theta^(v-u)-2; its norm is 2^v H, so its odd part is H.
The conceptual classification and norm
argument are supplied above. The published logarithm theorem is an
explicit dependency, not an independently re-proved premise.

This proves the proposed low-complexity exclusion, not ordinary-source
coverage. [[research/models_computation/native_offset_descent/closed_decoders/class_minima/_index|Proper-divisor class minima]]
of larger phase complexity remain, including partial prime powers. A universal ordinary supplier or a theorem forcing an
ordinary source into this three-jump class has not been supplied.

The hypotheses use the ordinary condition D|N. Positive 3x-1 cycles
have the opposite conductor sign, and replacing three by five changes
the norm, the growth comparison and the admissible exponent range. This
argument does not transport to exclude either altered-map control.
