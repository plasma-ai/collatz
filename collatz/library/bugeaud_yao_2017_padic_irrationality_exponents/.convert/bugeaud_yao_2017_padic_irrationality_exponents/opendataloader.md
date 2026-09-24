# Hankel determinants, Pad´e approximations, and irrationality exponents for p-adic numbers

## Yann BUGEAUD and Jia-Yan YAO

Abstract. The irrationality exponent of an irrational p-adic number ξ, which measures the approximation rate of ξ by rational numbers, is in general very diﬃcult to compute explicitly. In this work, we shall show that the irrationality exponents of large classes of automatic p-adic numbers and Mahler p-adic numbers (which are transcendental) are exactly equal to 2. Our classes contain the Thue–Morse–Mahler p-adic numbers, the regular paperfolding p-adic numbers, the Stern p-adic numbers, among others.

# 1. Introduction and results

By Roth’s Theorem the irrationality exponent of any irrational algebraic real number is equal to 2. However, it is in general a very diﬃcult problem to determine the irrationality exponent of a given transcendental real number, unless its continued fraction expansion is known. Recently, a method based on Pade´ approximants was developed in [Bu11] and generalized in several subsequent works; see [BHWY15] and the references given therein. In the present work we shall show that this method can be also used to estimate the irrationality exponent of special classes of transcendental p-adic numbers.

Fix p a prime number. We denote by Qp the ﬁeld of p-adic numbers, and by | · |p the p-adic absolute value normalized such that |p|p = 1/p (for basic properties about p-adic numbers, see for example [Sc06]). The irrationality exponent of a p-adic irrational number ξ, denoted by µ(ξ), is the supremum of the real numbers µ such that the inequality

- r

- s p


ξ −

&lt;

1 (H(r,s))µ

has inﬁnitely many solutions in integers r,s with s &gt; 0, where we have set H(r,s) = max{|r|,|s|}. It follows from a p-adic version of Dirichlet’s theorem that the irrationality exponent of any irrational element of Qp is at least equal to 2. By the p-adic analogue of Roth’s theorem (see for example [Ma61]), the irrationality exponent of any irrational algebraic p-adic number is equal to 2.

Key words and phrases. Hankel determinant, automatic sequence, Thue-Morse sequence, periodicity, regular paperfolding sequence, Stern sequence, irrationality exponent

Mathematics Subject Classiﬁcations. 05A10, 05A15, 11B50, 11B85, 11J72, 11J82.

In the real case one can easily construct, by means of the theory of continued fractions, explicit examples of real numbers with any given irrationality exponent greater than or equal to 2. However, it seems that such constructions cannot be transposed to the p-adic setting. So, we have to use metric Diophantine approximation to prove that there exist p-adic numbers with any prescribed irrationality exponent greater than or equal to 2; see Section 9.3 of [Bu04]. When one looks for explicit examples, it is tempting to consider, for any real number c ≥ 2, the p-adic number

k

p c

ξc =

,

k≥1

where  ·  denotes the integer part function. By truncating the expansion of ξc, one can easily get that µ(ξc) ≥ c. And triangle inequalities show that this inequality is indeed an equality if c ≥ (3+√5)/2. In the real case, a similar example has been considered in [Bu08] (see also Section 7.6 in [Bu12]), where continued fractions are used to prove that the irrationality exponent of k≥1 2− c

k

(which can be viewed as the real analogue of ξc) is equal to c for any c ≥ 2. As far as we are aware, the exact value of µ(ξc) is not yet known when c satisﬁes 2 ≤ c &lt; (3 + √5)/2.

Actually, there are very few concrete examples of transcendental p-adic numbers whose irrationality exponent is known. One can mention MatalaAho’s paper [Mata93]: the numbers

RR(p) =

∞

k=0

(1 − p5k+2)(1 − p5k+3) (1 − p5k+1)(1 − p5k+4)

he considers have irrationality exponent equal to 2, however, they are not proved to be transcendental. For more examples on p-adic numbers with irrationality exponent equal to 2, the reader can consult the work [MM09] of Matala-Aho and Merila.

The goal of the present paper is to present explicit examples of transcendental p-adic numbers whose irrationality exponent is equal to 2, with a special attention to automatic p-adic numbers.

A p-adic number ξ is automatic if there exist two integers k,b ≥ 2 such that the b-adic expansion of ξ is k-automatic, where b = pw and w is a positive integer. This means that, if we write ξ =

a(n)bn with a(n) ∈ Z (n ≥ 0) and 0 ≤ a(n) &lt; b (n ≥ 0), then the set of subsequences

n≥0

a(krn + s) n≥0 | r ≥ 0, 0 ≤ s &lt; kr

is ﬁnite (For more on automatic sequences, see for example Allouche [Al87] and also the book of Allouche and Shallit [AS03]). By following the proof

of Theorem 6 in [AB07], one can show that an automatic p-adic number is either rational or transcendental. We have thus a large family of “simple” transcendental p-adic numbers, and one can then try to determine their irrationality exponents. In the present paper we do not restrict our attention to automatic numbers and take a more general point of view.

Mahler’s method [Ma29, Ma30a, Ma30b] is a method in transcendence theory whereby one uses a function F(z) ∈ Z[[z]] that satisﬁes a functional equation of the form

n

i

Pi(z)F(zd

) = 0,

i=0

for some integers n ≥ 1 and d ≥ 2, and polynomials P0(z),...,Pn(z) in Z[x] with P0(z)Pn(z) = 0, to give results about the nature of the padic numbers F(b), where, as above, b is an integer power of p. We refer to such numbers F(b) as Mahler p-adic numbers. It is well known that automatic p-adic numbers are special cases of Mahler p-adic numbers (see for example [Be94, Theorem 1]).

From now on, we concentrate our attention on a special type of Mahler equation. Let d ≥ 2 be an integer, (cm)m≥0 an integer sequence, and set

cmzm.

f(z) =

m≥0

Suppose that there exist A(z), B(z), C(z), D(z) ∈ Z[z] such that

C(z) D(z)

- A(z)

- B(z)


f(zd).

+

- (1.1) f(z) =


Under various assumptions on these polynomials, we shall show that, for every integer w ≥ 1, the irrationality exponent of the p-adic number f(pw) is equal to 2. A precise statement is given in Theorem 3.1. We display several consequences of this result in Section 4. Among them is Theorem 1.1 below, which is the p-adic analogue of the main result of [Bu11].

Recall here that the Thue–Morse sequence (tn)n≥0 on {0,1} is deﬁned recursively by t0 = 0, t2n = tn, and t2n+1 = 1−tn for all integers n ≥ 0. It is 2-automatic but not ultimately periodic (see for example [AS03]), thus all the p-adic numbers

tnpwn are transcendental.

n≥0

- Theorem 1.1. Let (tn)n≥0 denote the Thue–Morse sequence over {0,1}. Let p be a prime number and w a positive integer. Then, the irrationality


tnpwn is equal to 2.

exponent of the p-adic number

n≥0

The proofs of our theorems essentially follow the same lines as the proofs of the corresponding statements in the real case (see [BHWY15]).

However, there is an extra diﬃculty to overcome, since we do not know the exact degrees of the polynomials giving the Pad´e approximants to the power series f which satisﬁes (1.1).

2. Auxiliary results The following result is the p-adic analogue of Lemma 4.1 in [AR09].

Lemma 2.1. Let ξ be an element of Qp. Let λ, κ, and θ be real numbers such that 0 &lt; λ ≤ κ and θ ≥ 1. Suppose that there exist a sequence

(rn/sn)n≥1 of rational numbers and positive numerical constants c0,c1,c2 such that, for all integers n ≥ 1, we have

H(rn,sn) &lt; H(rn+1,sn+1) ≤ c0(H(rn,sn))θ, c1 (H(rn,sn))1+κ ≤ ξ −

rn sn p

c2 (H(rn,sn))1+λ

≤

.

Then we have µ(ξ) ≤ (1 + κ)θ/λ. Proof. Let r/s be a rational number with H(r,s) large enough. Then there exists a unique integer n = n(r,s) ≥ 2 such that

H(rn−1,sn−1) &lt; (4c2H(r,s))1/λ ≤ H(rn,sn). If rs = r

sn, then we obtain

n

|rsn − srn|p |ssn|p

- r

- s p


- r

- s −


rn sn p

rn sn p

ξ −

≥

− ξ −

≥

−

c2 (H(rn,sn))1+λ

1 |rsn − srn|

−

≥

1 2H(r,s)H(rn,sn) −

1 4H(r,s)H(rn,sn)

≥

1 4H(r,s)H(rn,sn)

=

,

c2 (H(rn,sn))1+λ

for we have H(rn,sn) ≥ (4c2H(r,s))1/λ. But

- (2.1) H(rn,sn) ≤ c0(H(rn−1,sn−1))θ &lt; c0(4c2)θ/λ(H(r,s))θ/λ, thus, by using that 0 &lt; λ ≤ κ and θ ≥ 1, we obtain


1 c3(H(r,s))(1+κ)θ/λ

- r

- s p


1 c3(H(r,s))1+θ/λ ≥

ξ −

≥

,

where we have put c3 = 4c0(4c2)θ/λ.

## If rs = r

sn, then we deduce from (2.1) that ξ −

n

rn sn p

- r

- s p


c1 (H(rn,sn))1+κ ≥

1 c4(H(r,s))(1+κ)θ/λ

= ξ −

≥

,

where we have set c4 = c−1 1c1+0 κ(4c2)(1+κ)θ/λ. By the deﬁnition of µ(ξ), we obtain ﬁnally µ(ξ) ≤ (1 + κ)θ/λ. Below we summarize several basic facts on Pad´e approximation. For

| |
|---|


more details, we refer the reader to [Br80, BG96].

Let F be a ﬁeld and z be an indeterminate over F. For any sequence c = (cm)m≥0 of elements in F, we put f = f(z) =

cmzm, and call it

m≥0

the generating function of c. For all integers n ≥ 1 and k ≥ 0, the Hankel determinant of the power series f (or of the sequence c) is deﬁned by

ck ck+1 ... ck+n−1 ck+1 ck+2 ... ck+n

Hn(k)(f) :=

∈ F.

... . ck+n−1 ck+n ... ck+2n−2

. .

By convention, we put H0(k)(f) = 1, for all integers k ≥ 0. For all integers n ≥ 0, write Hn(f) := Hn(0)(f). The sequence H(f) := (Hn(f))n≥0 is called the sequence of the Hankel determinants of f.

Let r,s ≥ 0 be integers. By deﬁnition, the Pad´e approximant [r/s]f(z) to f is the rational fraction P(z)/Q(z) in F[[z]] such that

- P(z)

- Q(z)


= O(zr+s+1).

deg(P) ≤ r, deg(Q) ≤ s, and f(z) −

The pair (P,Q) has no reason to be unique, but the fraction P(z)/Q(z) is unique (see [Br80, p. 35]). Moreover, if we assume that P and Q are coprime, then we have Q(0) = 0.

If there exists an integer k ≥ 1 such that Hk(f) is nonzero, then we know that the Pade´ approximant [k − 1/k]f(z) exists and we have

f(z) − [k − 1/k]f(z) = Hk+1(f) Hk(f)

z2k + O(z2k+1).

This formula is of little help if Hk+1(f) = 0. But even in this case, we still have the following fundamental result (for the proof, see [BHWY15]).

- Theorem 2.2. With the same notation as above, suppose that there exist two integers  ,k such that &gt; k ≥ 1 and H (f)Hk(f) = 0. Then the Pad´e approximant [k−1/k]f(z) exists, and there exist a nonzero element hk in F and an integer k such that k ≤ k &lt; and


f(z) − [k − 1/k]f(z) = hk zk+k + O(zk+k +1).

# 3. Irrationality exponent with Hankel determinants

In this section, we shall use Hankel determinants to bound from above the irrationality exponent of p-adic transcendental numbers, which are values at integer powers of p of power series satisfying a functional equation of a special type.

- Theorem 3.1. Let p be a prime number, w a positive integer, and b = pw.


+∞

cmzm. Suppose that there exist an integer d ≥ 2 and A(z),B(z),C(z),D(z) ∈ Z[z] such that

Let (cm)m≥0 be an integer sequence and f(z) =

m=0

C(z) D(z)

- A(z)

- B(z)


f(zd)

+

- (3.1) f(z) =


m

m

m

and B(bd

)C(bd

)D(bd

) = 0, for all integers m ≥ 0. If there exists an increasing sequence of positive integers (ni)i≥0 such that Hni

(f) = 0 for all integers i ≥ 0, then, setting

ni+1 ni

ρ := limsup

,

i→∞

the p-adic number f(b) is transcendental, and we have µ f(b) ≤ (1 + ρ)ρ3 min{ρ4,d}. In particular, the irrationality exponent of f(b) is equal to 2 if ρ = 1.

Theorem 3.1 is the p-adic analogue of Theorem 4.1 in [BHWY15] and their proofs essentially follow the same lines. Observe, however, that the dependence on ρ in the upper bound for the irrationality exponent of f(b) is much worse in Theorem 3.1 than in its real counterpart. This is due to the fact that we have to control the degrees of the polynomials giving the Pad´e approximants to f(z). Such a control was not needed in the real case. Anyway, in both the real and the p-adic settings, we have established that the irrationality exponent of f(b) is equal to 2 when ρ = 1.

Proof. Since there exists an increasing sequence of positive integers (ni)i≥0 such that Hni

(f) = 0 for all integers i ≥ 0, we know by Kronecker’s theorem (see [Sa63, p. 5]) that f(z) is not a rational function, thus it is transcendental over Q(z) by Fatou’s theorem (see [Fa06]). But f(z) has integer coeﬃcients, so it is also transcendental over Cp(z) (see [SW88]), where Cp is the topological completion of a ﬁxed algebraic closure of Qp. Then from the equation (3.1) and the fact that B(bd

m

m

m

)C(bd

)D(bd

) = 0 for all integers m ≥ 0, we deduce immediately that f(b) is transcendental (see for example [WX06, p. 464]).

In the following we shall only consider the case that ρ &lt; +∞. By iteration of the formula (3.1), we have, for all integers m ≥ 1,

- (3.2) f(z) =

Am(z) Bm(z)

+

Cm(z) Dm(z)

f(zd

m

),

where we have set Cm(z) =

m−1

j=0

C(zd

j

), Dm(z) =

m−1

j=0

D(zd

j

), and

Bm(z) = Dm−1(z)

m−1

j=0

B(zd

j

), Am(z) =

m−1

j=0

Cj(z)A(zd

j

) ·

Bm(z) Dj(z)B(zdj)

,

with C0(z) = D0(z) = 1. Since Bm,B; Cm,C; and Dm,D share the same properties, we can always assume d &gt; ρ (otherwise everything which follows holds with d being replaced by dk, where k ≥ 1 is the smallest integer such that dk &gt; ρ).

Put α = deg(A(z)), β = deg(B(z)), γ = deg(C(z)), δ = deg(D(z)). Then, as proved in [BHWY15], we have:

deg(Am(z)) ≤ (α + β + γ + δ)dm, deg(Bm(z)) ≤ (δ + β)dm, deg(Cm(z)) ≤ γdm, deg(Dm(z)) ≤ δdm.

Let i ≥ 0 be an integer. By virtue of Theorem 2.2, we can ﬁnd an integer n i (ni ≤ n i &lt; ni+1), hi ∈ Q \ {0}, and Pi(z),Qi(z) ∈ Z[z] with deg(Pi(z)) ≤ ni − 1, deg(Qi(z)) ≤ ni, and Qi(0) = 0 (see [BHWY15]) such that we have the following equality

- (3.3) f(z) −


Pi(z) Qi(z)

= hizn

i+n iSi(z),

+∞

s(ji)zj, with s(ji) ∈ Q for all integers j ≥ 1. Thus for all integers m ≥ 1, we have

where Si(z) = 1 +

j=1

m

Pi(zd

) Qi(zdm)

i+n i)dmSi(zd

m

m

= hiz(n

f(zd

) −

).

Combined with the formula (3.2), this gives

m

Pi(zd

Am(z) Bm(z) −

Cm(z) Dm(z) ·

) Qi(zdm)

i+n i)dm Cm(z) Dm(z)

m

= hiz(n

Si(zd

f(z) −

## ).

To simplify the notation, we deﬁne

m

m

Pi,m(z) = Am(z)Dm(z)Qi(zd

) + Bm(z)Cm(z)Pi(zd

## ), Qi,m(z) = Bm(z)Dm(z)Qi(zd

m

). Since C(z)D(z) = 0, then we can write

C(z) = cηzη(1 + zC˜(z)), D(z) = dιzι(1 + zD˜(z))

with η,ι ≥ 0 integers, cη,dι ∈ Z \ {0}, and C˜(z),D˜(z) ∈ Q[z]. Note that C˜(z),D˜(z) are bounded on the closed unit disk Zp, thus there exists an integer j0 &gt; 0 such that for all integers j ≥ j0, we have |bd

jC˜(bd

j

)|p &lt; 1 and |bd

j

jD˜(bd

j

jD˜(bd

j

jC˜(bd

)|p &lt; 1, hence |1 + bd

)|p = 1 and |1 + bd

)|p = 1, from which we obtain, for all integers m &gt; j0,

j0

σ :=

j=0

j

jC˜(bd

1 + bd

) p =

j0

τ :=

j=0

j

jD˜(bd

1 + bd

) p =

Cm(b) cmη b

,

η(dm−1)

d−1 p

Dm(b) dmι b

.

ι(dm−1)

d−1 p

Note that Qi(0) = 0, so Qi(z) is diﬀerent from zero in a neighborhood of zero in Qp, on which Si(z) converges by virtue of (3.3). Hence we can ﬁnd an integer N0,i &gt; j0 (which depends only on i) such that for all integers j ≥ N0,i we have Qi(bd

j

j

) = 0 and |Si(bd

## ) − Si(0)|p &lt; 1, for z  → Si(z) is continuous at the point z = 0. Thus |Si(bd

j

## )|p = |Si(0)|p = 1. Note also that, by assumption, we have B(bd

j

j

j

)C(bd

)D(bd

) = 0 for all integers j ≥ 0. Hence στ = 0, and for all integers m &gt; N0,i, we have

- (3.4)


i+n i)dm Cm(b) Dm(b)

Pi,m(b) Qi,m(b) p

m

= hib(n

Si(bd

f(b) −

)

p

m−1)

m p

σ τ |hi|p

cη dι

m+ (η−ι)(d

|b|(ni+n i)d

p d−1 .

=

Unlike in the real case, we need control the degrees of Pi(z) and Qi(z). Note that, for all integers i ≥ 2, we have

Pi−1(z) Qi−1(z)

= hi−1zn

i−1+n i−1 1 + O(z) ,

f(z) −

Pi(z) Qi(z)

= hizn

i+n i 1 + O(z) = zn

i−1+n i−1O(z),

f(z) −

## from which we deduce immediately that P

i−1(z)

Qi(z). However, P

i−1(z)

Qi−1(z) = P

i(z)

Qi−1(z) is the Pade´ approximant [ni−1 − 1/ni−1]f(z) to f. Then, by the unicity of Pad´e approximant (see [Br80, p. 35]), we deduce that P

i(z)

Qi(z) is not the Pad´e approximant [ni−1 − 1/ni−1]f(z) to f, thus we have

- (3.5) deg(Pi(z)) ≥ ni−1 or deg(Qi(z)) &gt; ni−1.

This simple observation is crucial in the remaining part of the proof. Recall that Qi(bd

j

) = 0 for all integers j ≥ N0,i. Recall also that, by assumption, we have B(bd

m

)C(bd

m

)D(bd

m

) = 0 for all integers m ≥ 0. Thus we can ﬁnd two constants α1,i,α2,i &gt; 0 (which depend only on i) such that for all integers m ≥ 0, we have

- (3.6)







|A(bd

m

)| ≤ α2,ibd

mdeg(A), |Pi(bd

m

)| ≤ α2,ibd

mdeg(Pi), α1,ibd

mdeg(B) ≤ |B(bd

m

)| ≤ α2,ibd

mdeg(B), α1,ibd

mdeg(C) ≤ |C(bd

m

)| ≤ α2,ibd

mdeg(C), α1,ibd

mdeg(D) ≤ |D(bd

m

)| ≤ α2,ibd

mdeg(D), α1,ibd

mdeg(Qi) ≤ |Qi(bd

m

)| ≤ α2,ibd

mdeg(Qi),

where the last one only holds for m ≥ N0,i. For all integers i,m ≥ 1, put qi,m = |Qi,m(b)|, pi,m = Pi,m(b)sgn(Qi,m(b)), Ti,m = max(deg(Qi,m),deg(Pi,m)) and ti,m = max(|pi,m|,|qi,m|,1).

We note that qi,m and pi,m are integers. Fix ε ∈ (0, 101 ) small enough such that dρ &gt; 11+−2εε. Since lim

i→+∞

ni = +∞, there exists an integer N1 ≥ 1 such that for all integers i ≥ N1, we have

- (3.7) α + β + γ + δ + η + ι &lt;


εni 4

.

From the deﬁnition of Pi,m,Qi,m and the formula (3.7), we obtain that for all integers i &gt; N1 and m ≥ 1, we have

ε 2

)nidm.

Ti,m ≤ (1 +

It then follows from the deﬁnition of ti,m and the formula (3.6), that there

- exists an integer N1,i ≥ N0,i such that for all integers m ≥ N1,i, we have


idm.

ti,m ≤ b(1+ε)n

To get a lower bound for ti,m with i &gt; N1, we distinguish two cases: Case I: deg(Qi(z)) ≥ (1 − 2ε)ni−1. Then, for all integers m ≥ 1, we

have

ε 2

m

)ni−1dm. It then follows from the deﬁnition of ti,m and the formula (3.6) that there

Ti,m ≥ deg(Qi,m) ≥ deg(Qi(zd

)) ≥ (1 −

- exists an integer N2,i ≥ N1,i such that, for all integers m &gt; N2,i, we have


i−1dm.

ti,m ≥ qi,m ≥ b(1−ε)n

Case II: deg(Qi(z)) ≤ (1 − 2ε)ni−1. Then it follows from the formula

- (3.5) that deg(Pi(z)) ≥ ni−1, and for all integers m ≥ 1, we have


m

Ti,m ≥ deg(Pi,m) = deg(Bm(z)Cm(z)Pi(zd

)) ≥ ni−1dm.

At the same time, from the deﬁnition of ti,m and the formula (3.6), we can ﬁnd an integer N3,i ≥ N1,i such that for all integers m &gt; N3,i, we have

i−1dm.

ti,m ≥ |pi,m| ≥ b(1−ε)n

## Hence for all integers i &gt; N1 and m &gt; max(N2,i,N3,i), we always have

- (3.8) b(1−ε)n

i−1dm ≤ ti,m ≤ b(1+ε)n

idm.

Similarly by (3.4) and (3.7), there exists an integer N4,i &gt; max(N2,i,N3,i) such that for all integers i &gt; N1 and m ≥ N4,i, we have

- (3.9)

1 b(n

i+n i)(1+ε)dm ≤ f(b) −

pi,m qi,m p

≤

1 b(n

i+n i)(1−ε)dm , and by the formula (3.8), we obtain also

- (3.10) t

− (nni+n i)(1+ε)

i−1(1−ε)

i,m ≤ f(b) −

pi,m qi,m p

≤ t−

(ni+n

i

)(1−ε) ni(1+ε)

i,m .

By the deﬁnition of ρ, there exists an integer i0 &gt; N1 such that for all integers i ≥ i0, we have n

i+1

ni &lt; ρ + ε ≤ ρ(1 + ε), and

- (3.11)


 

(ni + n i)(1 + ε)

ni−1(1 − ε) ≤ (1 + ρ)ρ(1 + 3ε), (ni + n i)(1 − ε)



ni(1 + ε) ≥ 2(1 − 3ε).

In particular, for all integers i &gt; i0 and for all integers m ≥ N4,i, we have

- (3.12) bn

idm(1−2ε)/ρ ≤ ti,m ≤ bn

idm(1+ε),

- (3.13) ti,m &lt; t

d(1−2ε) ρ(1+ε)

i,m ≤ ti,m+1 ≤ t

ρd(1+ε) 1−2ε

i,m ,

- (3.14) t−i,m(1+ρ)ρ(1+3ε) ≤ f(b) −

pi,m qi,m p

≤ t−i,m2(1−3ε).

Applying Lemma 2.1 with (3.13) and (3.14), we obtain

µ(f(b)) ≤

(1 + ρ)ρ(1 + 3ε) 2(1 − 3ε) − 1 ·

ρd(1 + ε) 1 − 2ε

.

Since ε is positive and can be chosen arbitrarily small, we get

- (3.15) µ(f(b)) ≤ d(1 + ρ)ρ2.


√

In the following, we assume ρ &lt; 3

d and choose ε &gt; 0 small enough such that ρ &lt; 3

√

d − ε. Fix &gt; 1 an integer such that d −1 &gt; ni

0+1. Let i1 &gt; i0 be the smallest integer such that ni

1 ∈ [d −1,d − 1] (such an integer exists maybe not for all , but at least for inﬁnitely many ). Then

1−1 ≤ d −1 − 1, and thus we have d −1 ≤ ni

- ni


1−1 ≤ (ρ + ε)(d −1 − 1). Since ni

&lt; (ρ + ε)ni

1

1+1 &lt; (ρ + ε)ni

## , we can ﬁnd an integer i2 &gt; i1 such that ni

1

1 ≤ ni

2+1. So ni

&lt; (ρ + ε)ni

2

## &lt; (ρ + ε)3(d −1 − 1) ≤ d − 1. Set i3 = i2 + 1, A = {ni

2+1 &lt; (ρ + ε)ni

2

3} ∪ {nj ∈ [d −1,d − 1] | j &gt; i3}, and denote the elements of A as ni

## ,ni

,ni

1

2

. Then ω ≥ 3 and we have d ≤ ni

## &lt; ··· &lt; ni

## &lt; ni

1

2

ω

ω+1 &lt; (ρ + ε)ni

## . Set M = max

ω

N4,i.

1≤i≤iω

l,m (1 ≤ l ≤ ω and m ≥ M ) as an increasing sequence, denoted by (r ,j)j≥0.

We arrange the integers ti

Fix j ≥ 0, and write r ,j = ti

l,m with 1 ≤ l ≤ ω. By (3.12), we have bn

ildm(1+ε).

ildm(1−2ε)/ρ ≤ ti

l,m ≤ bn

We distinguish below two cases: Case I: ni

(1 + ε)/(1 − 2ε). Since ρ ≥ 1, we have iω &gt; il and thus there exists a smallest integer v such that l &lt; v ≤ ω such that

&gt; ρni

ω

l

1 + ε 1 − 2ε

ni

&gt; ρni

.

v

l

ildm(1+ε) ≥ ti

ivdm(1−2ε)/ρ &gt; bn

v,m ≥ bn

Consequently we have ti

l,m and log ti

ρni

(1 + ε) ni

v,m log ti

v

≤

.

(1 − 2ε)

l,m

l

By the minimality of of v, we obtain

v−1 ≤ (ρ + ε)ρni

ni

&lt; (ρ + ε)ni

v

l

from which we deduce directly

1 + ε 1 − 2ε

,

log r ,j+1 log r ,j ≤

log ti

v,m log ti

1 &lt;

&lt;

l,m

ρ2(ρ + ε)(1 + ε)2 (1 − 2ε)2

.

ω ≤ ρni

(1 + ε)/(1 − 2ε). Since ni

&lt; d ≤ dni

, we get dni

Case II: ni

ω

1

l

&gt; 1 and we obtain, for all ε &gt; 0 small enough and by our choice of i3, that

/ni

1

ω

1 + ε 1 − 2ε

1 ≤ dni

ρni

&lt; (ρ + ε)dni

,

ω

3

as (1−ρ2(1+ε)(ρε)+ε) converges to 1 when ε tends to 0. Then we get

log ti

3,m+1 log ti

≥

l,m

d(1 − 2ε) ρni

ni

3

&gt;

(1 + ε)

l

ni

ω

≥ 1.

ni

l

ω ≤ ρni

(1 + ε)/(1 − 2ε), we obtain also

Moreover, from ni

l

log ti

3,m+1 log ti

≤

l,m

ρ2dni

(1 + ε)2 ni

ρdni

(1 + ε) ni

3

3

(1 − 2ε) ≤

.

(1 − 2ε)2

ω

l

Note that ni

ω

&gt; ρd+ε and ni

3

2+1 &lt; (ρ + ε)3(d −1 − 1), hence

= ni

d(d −1 − 1) d

dni

&lt; (ρ + ε)4

&lt; (ρ + ε)4,

3

ni

ω

and then we deduce 1 &lt;

ρ2(ρ + ε)4(1 + ε)2 (1 − 2ε)2

log r ,j+1 log r ,j ≤

log ti

3,m+1 log ti

. Since ρ ≥ 1, thus for all integers j ≥ 0, we have in both cases

&lt;

l,m

- (3.16) 1 &lt;

log r ,j+1 log r ,j

&lt;

ρ2(ρ + ε)4(1 + ε)2 (1 − 2ε)2

.

Once again applying Lemma 2.1 with (3.14) and (3.16), we get

µ(f(b)) ≤

(1 + ρ)ρ(1 + 3ε) 2(1 − 3ε) − 1 ·

ρ2(ρ + ε)4(1 + ε)2 (1 − 2ε)2

. Since ε is positive and can be chosen arbitrarily small, hence we have

- (3.17) µ(f(b)) ≤ (1 + ρ)ρ7.


The bounds (3.15) and (3.17) are obtained under the assumption that d &gt; ρ. As noticed previously, we can remove this assumption by replacing d with dk, where k is the smallest integer such that dk &gt; ρ. In particular, we have dk ≤ dρ. Consequently, we have shown that

µ(f(b)) ≤ (1 + ρ)ρ3d and, under the assumption ρ &lt; dk/3,

µ(f(b)) ≤ (1 + ρ)ρ7,

from which we deduce the desired result by noting that min{d,ρ4} = d when ρ ≥ dk/3. In particular, if ρ = 1, then f(b) ≤ 2. But f(b) is transcendental, thus its irrationality exponent is equal to 2.

| |
|---|


Remark. In the statement of Theorem 3.1, if we replace b = pw by b = rpw/s, where r,s are coprime integers such that r = 0, s &gt; 0 and p does not divide rs, then the same reason (see [WX06, p. 464]) yields that the p-adic number f(rpw/s) is transcendental. Moreover, with slight modiﬁcations, we can also show that

rpw s ≤

w 2w − logp max{rpw,s}

(1 + ρ)ρ3 min{ρ4,d},

µ f

if max{rpw,s} &lt; p2w. The veriﬁcation is slightly technical, but direct and routine. In the real case, an analogous result was given in [BHWY15]. See also Dubickas [Dub14] for the irrationality exponent of the Thue–Morse power series evaluated at the rational number a/b with a2 &lt; b.

If the sequence (cj)j≥0 takes only ﬁnitely many integer values, then the conditions in Theorem 3.1 can be simpliﬁed as follows.

- Theorem 3.2. Let p be a prime number, w a positive integer, and b = pw. Let (cm)m≥0 be an integer sequence taking only ﬁnitely many values,


+∞

cjzj. Suppose that there exist an integer d ≥ 2 and

and set f(z) =

j=0

- A(z),B(z), C(z),D(z) ∈ Z[z] such that C(bd

m

) = 0 for all m ≥ 0, and

f(z) =

- A(z)

- B(z)


+

C(z) D(z)

f(zd).

If there exists an increasing sequence of positive integers (ni)i≥0 such that Hni

(f) = 0 for all integers i ≥ 0 and limsup

i→∞

ni+1

ni = 1, then the p-adic number f(b) is transcendental and its irrationality exponent is equal to 2. Proof. Since the sequence (cj)j≥0 is bounded, we can ﬁnd an integer

&gt; 2 such that |cj| &lt; bd −1, for all integers j ≥ 0. As in the proof of

- Theorem 3.1, we know also that f(z) is not rational, and there exist A (z),


- B (z),C (z), and D (z) in Z[z] such that


A (z) B (z)

- (3.18) f(z) =


+

C (z) D (z)

f(zd ).

m

m

Moreover C (bd

) = 0 for all integers m ≥ 0, since C(bd

) = 0 for all

- integers m ≥ 0. Without loss of generality, we can also suppose that gcd(A (z),B (z)) = 1 and gcd(C (z),D (z)) = 1.


We argue by contradiction. Suppose that there is an integer m ≥ 0 such that B (bd

m

m

)D (bd

## ) = 0. Then we can write B (z) = (z − bd

m

m

## )tF(z), where E(z),F(z) ∈ Q[z] are not equal to zero at z = bd

)sE(z), D (z) = (z − bd

m

, and s,t ≥ 0 are integers such that max{s,t} ≥ 1.

If s &gt; t, then from the formula (3.18), we obtain

C (z) F(z)

A (z) (z − bdm)s−tE(z)

m

f(zd ) =

(z − bd

)tf(z) −

.

m

The left hand side is regular at z = bd

, while the right side is not, giving us the required contradiction.

If s ≤ t, then from the formula (3.18), we have

m

)t−sA (z) E(z)

(z − bd

C (z) F(z)

m

(z − bd

)tf(z) −

f(zd ).

=

m+

Hence f(bd

) is a rational number. But (cj)j≥0 is the sequence of coeﬃcients of this rational number in its base-bd

m+

expansion and it is bounded

by bd −1. Thus, the sequence (cj)j≥0 is ultimately periodic. This gives again a contradiction since f(z) is not rational.

| |
|---|


To conclude, it suﬃces to apply Theorem 3.1 to the formula (3.18).

# 4. Some applications

All the results in the real case presented in [BHWY15] have corresponding p-adic versions. In this section we only summarize the main applications of Theorem 3.1.

We begin with the p-adic analogue of Theorem 6.1 from [BHWY15].

- Theorem 4.1. Let f(z) ∈ Z[[z]] be a power series such that


- (4.1) A(z) + B(z)f(z) + C(z)f(z2) = 0,


where A(z), B(z), and C(z) are integer polynomials satisfying one of the following conditions:

- (i) B(0) ≡ 1, C(0) ≡ 0 (mod2),
- (ii) A(0) ≡ 0, B(0) ≡ 1, C(0) ≡ 1 (mod2).


Let p be a prime number, w a positive integer, and b = pw such that B(b2

m

m

)C(b2

) = 0 for all integers m ≥ 0. If f(z)(mod2) is not a rational function, then the p-adic number f(b) is transcendental and its irrationality exponent is equal to 2.

Proof. Put F(z) = f(z)(mod2) ∈ F2[[z]]. By the formula (4.1), we obtain A(z) + B(z)F(z) + C(z)F(z)2 = 0.

By Theorem 5.2 in [BHWY15] (with conditions (i) and (iii), respectively) the sequence H(F) of Hankel determinants of F is ultimately periodic over F2. Since F(z) is not a rational function in F2[[z]], there exists an increasing sequence of positive integers (ni)i≥0 such that Hni

(F) = 0 for all i ≥ 0 and lim

ni+1

| |
|---|


ni = 1. The conclusion comes from Theorem 3.1. Theorem 1.1 can be deduced immediately from Theorem 4.1.

i→∞

Proof of Theorem 1.1. Put f(z) =

tnzn. Then

n≥0

z − (1 − z2)f(z) + (1 − z2)(1 − z)f(z2) = 0.

But the Thue-Morse sequence (tn (mod2))n≥0 is not ultimately periodic, thus by Theorem 4.1 (ii), we obtain the desired result.

| |
|---|


For all integers n ≥ 0 with binary expansion n = kj=0 nj2j where

- nj = 0,1 (0 ≤ j ≤ k), put s2(n) = kj=0 nj, called the sum of the binary digits of n. One checks that s2(n) ≡ tn (mod2), for all integers n ≥ 0.


Inspired by the above proof and also by the recent work [Co15] of Coons, we obtain the following result.

- Theorem 4.2. Let p be a prime number and w a positive integer. Then,


s2(n)pwn is transcendental, and its irrationality

the p-adic number

n≥0

exponent is equal to 2. Proof. Indeed if we put f(z) =

s2(n)zn, then z − (1 − z2)f(z) + (1 − z2)(1 + z)f(z2) = 0. To conclue, it suﬃces to proceed as for the proof of Theorem 1.1.

n≥0

| |
|---|


- Theorem 4.3. Let f(z) ∈ Z[[z]] be the power series deﬁned by


n

n+1 C(z2

) D(z2n)

n

1 + uz2

+ 2z2

(4.2) f(z) =

,

n≥0

with u ∈ Z, C(z),D(z) ∈ Z[z] and D(0) = 1. Let p be a prime number, w

m

m

- a positive integer, and b = pw such that D(b2


)f(b2

) = 0 for all integers

- m ≥ 0. If f(z)(mod4) is not a rational function, then the p-adic number f(b) is transcendental and its irrationality exponent is equal to 2.


Proof. We proceed exactly as in the proof of Theorem 2.2 of [BHWY15] to show that there exists an increasing sequence of positive integers (ni)i≥0 such that Hni

ni+1

(f) = 0 for all integers i ≥ 0 and lim

ni = 1. We conclude

i→∞

| |
|---|


by applying Theorem 3.1. Remark. Note that Theorem 4.3 can not be deduced from Theorem 4.1, for f(z)(mod2) is a rational function.

Theorem 1.1 is also a direct consequence of Theorem 4.3. Another proof of Theorem 1.1. Put f(z) =

(1 − 2tn)zn. Then we have

n≥0

n

(1 − z2

f(z) =

).

n≥0

Applying Theorem 4.3 with C(z) = 0, D(z) = 1, and u = −1, we obtain that µ(f(b)) = 2. But f(b) = 1−1b − 2

tnbn, hence

n≥0

tnbn = µ(f(b)) = 2.

| |
|---|


µ

n≥0

For all integers α,β ≥ 0, deﬁne the functions

- Fα,β(z) =

1 z2α

∞

n=0

z2

n+α

1 + z2n+β

=

∞

n,j≥0

(−1)jz(j2

β−α+1)2n+α−2α,

- Gα,β(z) =


1 z2α

∞

n+α

z2

1 − z2n+β

n=0

∞

=

n,j≥0

β−α+1)2n+α−2α.

z(j2

It is shown in [BHWY15] that Gα,β(z) is rational if β = α + 1, and Gα,β(z)(mod2) is not a rational function if β = α + 1. The sequence of coeﬃcients of G0,0(z) is usually called the Gros sequence [Gr72, HKMP13].

For β = α + 1, we have the following result.

- Theorem 4.4. Let α,β ≥ 0 be integers such that β = α + 1. Let p be

- a prime number, w a positive integer, and set b = pw. Then, the p-adic


numbers Fα,β(b) and Gα,β(b) are transcendental and their irrationality exponents are equal to 2.

Proof. From the deﬁnition, we know directly that Fα,β(z) and Gα,β(z) have integer coeﬃcients in power series expansion. Moreover we have also

- (4.5) − 1 + (1 + z2

β

)Fα,β(z) − z2

α

(1 + z2

β

)Fα,β(z2) = 0,

- (4.6) − 1 + (1 − z2


β

)Gα,β(z) − z2

α

(1 − z2

β

)Gα,β(z2) = 0.

Note that Fα,β(z)(mod2) = Gα,β(z)(mod2) is not rational over F2. To conclude, it suﬃces to apply Theorem 4.1 (i).

| |
|---|


Recall here that the regular paperfolding sequence (un)n≥0 on {0,1} is deﬁned recursively by u4n = 1, u4n+2 = 0, and u2n+1 = un, for all integers

- n ≥ 0. The p-adic regular paperfolding numbers are deﬁned by


fRPF(b) :=

n≥0

unbn,

where p is a prime number, w a positive integer, and b = pw. Recall also that the regular paperfolding sequence is 4-automatic but not ultimately periodic (see for example [AS03]), thus all the regular paperfolding p-adic numbers fRPF(b) are transcendental.

- Theorem 4.5. Let p be a prime number, w a positive integer, and b = pw. Then, the irrationality exponent of the regular paperfolding p-adic number fRPF(b) is equal to 2 Proof. It suﬃces to apply Theorem 4.4 to G0,2(z).


| |
|---|


Stern’s sequence (an)n≥0 and its twisted version (bn)n≥0 (see [BV13, Ba10, St58]) are deﬁned respectively by

a0 = 0, a1 = 1,

- a2n = an, a2n+1 = an + an+1 (n ≥ 1),

and

b0 = 0, b1 = 1,

- b2n = −bn, b2n+1 = −(bn + bn+1) (n ≥ 1).


∞

∞

bn+1zn. Our next result gives the exact irrationality exponent of the p-adic (twisted) Stern numbers.

an+1zn and T(z) =

Put S(z) =

n=0

n=0

- Theorem 4.6. Let p be a prime number, w a positive integer, and b = pw. Then, the p-adic numbers S(b) and T(b) are transcendental and their irrationality exponents are equal to 2. Proof. From the above deﬁnitions, we obtain (see also [BV13])

S(z) = (1 + z + z2)S(z2), T(z) = 2 − (1 + z + z2)T(z2). Han has recently shown in [H15b] that for all integers n ≥ 2, we have Hn(S) 2n−2 ≡

Hn(T) 2n−2 ≡

- 0, if n ≡ 0,1 (mod 4),
- 1, if n ≡ 2,3 (mod 4).


Hence there exists an increasing sequence of positive integers (ni)i≥0 such that Hni

(S)Hni

(T) = 0 for all integers i ≥ 0, and lim

i→∞

ni+1

ni = 1. The rest follows from Theorem 3.1.

| |
|---|


- Theorem 4.7. Let f(z) ∈ Z[[z]] be a power series deﬁned by


∞

n

C(z3

) D(z3n)

- (4.7) f(z) =


,

n=0

with D(z),C(z) ∈ Z[z] such that C(0) = D(0) = 1. Let p be a prime number, w a positive integer, and b = pw such that C(b3

m

m

)D(b3

) = 0 for all integers m ≥ 0. If f(z)(mod3) is not a rational function, then f(b) is transcendental and its irrationality exponent is equal to 2.

Proof. Over the ﬁnite ﬁeld F3, the power series F(z) = f(z)(mod3) satisﬁes the quadratic equation −D(z)+C(z)F(z)2 = 0. Consequently by

- Theorem 5.2 (iv) in [BHWY15], the sequence H(F) is ultimately periodic. Since F(z) is not a rational function in F3[[z]], there exists an increasing


sequence of positive integers (ni)i≥0 such that Hni

(F) = 0 for all integers i ≥ 0 and lim

ni+1

| |
|---|


ni = 1. The conclusion follows from Theorem 3.1.

i→∞

Letting C(z) = 1 − z (resp. C(z) = 1 ± z − z2) and D(z) = 1 in Theorem 4.7, we obtain at once the following corollary. The underlying Hankel determinants are evaluated in [H15a].

Corollary 4.8. Let p be a prime number, w a positive integer, and b = pw. Then, the p-adic numbers

k

(1 − b3

k≥0

) and

k

(1 ± b3

k≥0

k

− b2·3

)

are transcendental and their irrationality exponents are equal to 2. The Cantor sequence (vn)n≥0 on {0,1} is deﬁned as follows: for all

- integers n ≥ 0, we have vn = 1 if and only if the ternary expansion of n does not contain the digit 1. The Cantor p-adic numbers take the form


vnbn,

fC(b) :=

n≥0

where p is a prime number, w a positive integer, and b = pw. Recall also that the Cantor sequence is 3-automatic but not ultimately periodic (see for example [AS03]), thus all the p-adic Cantor numbers fC(b) are transcendental. Note ﬁnally that fC(z) = (1 + z2)fC(z3).

- Theorem 4.9. Let p be a prime number, w a positive integer, and b = pw.


Then, the irrationality exponent of the Cantor p-adic number fC(b) is equal to 2.

Proof. Apply Theorem 4.7 with C(z) = 1 + z2 and D(z) = 1.

| |
|---|


We give below further concrete examples of transcendental numbers with irrationality exponent equal to 2.

In [Va15], V¨a¨an¨anen studied the following two power series

∞

L(z) =

j=0

∞

j

z2

, M(z) =

j−1 i=0(1 − z2i)

j=0

j

(−1)jz2

,

j−1 i=0(1 − z2i)

which satisfy, respectively, the functional equations z(z − 1) + (1 − z)L(z) − L(z2) = 0,

z(z − 1) + (1 − z)M(z) + M(z2) = 0. One can check directly that neither L(z) nor M(z) is rational modulo 2.

- Theorem 4.10. Let p be a prime number, w a positive integer, and

b = pw. Then, the p-adic numbers L(b) and M(b) are transcendental and

their irrationality exponents are equal to 2. Proof. It suﬃces to apply Theorem 4.1 (ii).

| |
|---|


Fu and Han [FH16] studied the Hankel determinants of the following power series F5, F11, F13, F17A, and F17B, satisfying the equations

F5(z) = (1 − z − z2 − z3 + z4)F5(z5), F11(z) = (1 − z − z2 + z3 − z4 + z5 + z6 + z7 + z8 − z9 − z10)F11(z11), F13(z) = (1 − z − z2 + z3 − z4 − z5 − z6 − z7 − z8

+ z9 − z10 − z11 + z12)F13(z13)

- F17A(z) = (1 − z − z2 + z3 − z4 + z5 + z6 + z7 + z8 + z9

+ z10 + z11 − z12 + z13 − z14 − z15 + z16)F17A(z17),

- F17B(z) = (1 − z − z2 − z3 + z4 + z5 − z6 + z7 + z8 + z9 − z10 + z11 + z12 − z13 − z14 − z15 + z16)F17B(z17)


and established that they verify the following relations

Hn(F5)/2n−1 ≡ Hn(F11)/2n−1 ≡ Hn(F13)/2n−1 ≡ 1 (mod 2), Hn(F17A)/2n−1 ≡ Hn(F17B)/2n−1 ≡ 1 (mod 2).

All these power series satisfy the conditions of Theorem 3.1, thus we obtain the following result.

- Theorem 4.11. Let p be a prime number, w a positive integer, and


- b = pw. Then, all the p-adic numbers F5(b), F11(b), F13(b), F17A(b), F17B(b) are transcendental and their irrationality exponents are equal to 2.


Acknowledgment This work started as the ﬁrst author visited Tsinghua University. He thanks warmly his colleagues for their hospitality. JiaYan YAO would like to thank the National Natural Science Foundation of China (Grants no. 10990012 and 11371210) for partial ﬁnancial support. The authors are also grateful to Keijo V¨a¨an¨anen for having informed them on Matala-Aho’s paper [Mata93]. Finally they would like to thank heartily the anonymous referee for pertinent comments and valuable suggestions.

# References

[AB07] Adamczewski, B.; Bugeaud, Y. — On the complexity of algebraic numbers.

I. Expansions in integer bases, Ann. of Math., 165 (), pp. 547–565.

- [AR09] Adamczewski, B.; Rivoal, T. — Irrationality measures for some automatic real numbers, Math. Proc. Cambridge Philos. Soc., 147 (), pp. 659–678.

[Al87] Allouche, J.-P. — Automates ﬁnis en the´orie des nombres, Exposition. Math.,

5 (), pp. 239–266.

- [AS03] Allouche, J.-P.; Shallit, J.. — Automatic sequences. Theory, applications, generalizations, Cambridge University Press, Cambridge, . xvi+571 pages.


[Ba10] Bacher, R. — Twisting the Stern sequence, arxiv.org/abs/1005.5627, , 19 pages.

[BG96] Baker, G. A. Jr.; Graves-Morris, P. — Pade´ approximants, Second edition. Encyclopedia of Mathematics and its Applications, 59. Cambridge University Press, Cambridge, . xiv+746 pages.

[Be94] Becker, P.-G. — k-regular power series and Mahler-type functional equations, J. Number Theory, 49 (), pp. 269-286.

[Br80] Brezinski, C. — Pade´-type approximation and general orthogonal polynomials, International Series of Numerical Mathematics, 50. Birkh¨auser Verlag, . 250 pages.

[Bu04] Bugeaud, Y. — Approximation by algebraic numbers, Cambridge Tracts in Mathematics, 160. Cambridge University Press, Cambridge, . xvi+274 pages.

[Bu08] Bugeaud, Y. — Diophantine approximation and Cantor sets, Math. Ann, 341 (), pp. 677–684.

- [Bu11] Bugeaud, Y. — On the rational approximation to the Thue-Morse-Mahler numbers, Ann. Inst. Fourier (Grenoble), 61 (), pp. 2065–2076.
- [Bu12] Bugeaud, Y. — Distribution modulo one and Diophantine approximation, Cambridge Tracts in Mathematics, 193. Cambridge University Press, Cambridge, . xvi+300 pages.


[BHWY15] Bugeaud, Y.; Han, G.-N.; Wen, Z.-Y.; Yao, J.-Y. — Hankel determinants, Pade´ approximations, and irrationality exponents, Int. Mat. Res. Not. IMRN, 2016 (), pp. 1467–1496.

[BV13] Bundschuh, P.; Va¨an¨ anen,¨ K. — Algebraic independence of the generating functions of Stern’s sequence and of its twist, J. The´or. Nombres Bordeaux, 25 (), pp. 43–57.

[Co15] Coons, M. — Addendum to: On the rational approximation of the sum of the reciprocals of the Fermat numbers, Ramanujan J., 37 (), pp. 109–111. [Dub14] Dubickas, A. — On the approximation of the Thue–Morse generating sequence, Bull. Math. Soc. Sci. Math. Roumanie, 57 (), pp. 59–71. [Fa06] Fatou, P. — Se´ries trigonome´triques et se´ries de Taylor, Acta Math., 30 (), pp. 335–400.

[FH16] Fu, H.; Han, G.-N. — Computer assisted proof for Apwenian sequences related to Hankel determinants, ISSAC 2016 Conference, Waterloo, Ontario, Canada, , 8 pages.

[Gr72] Gros, Luc-Agathon-Louis. — The´orie du baguenodier par un clerc de notaire lyonnais, Imprimerie d’Aime´ Vingtrinier, .

- [H15a] Han, G.-N. — Hankel determinant calculus for the Thue-Morse and related sequences, J. Number Theory, 147 (), pp. 374-395.
- [H15b] Han, G.-N. — Hankel continued fraction and its applications, http://arxiv.org/abs/1406.1593, , 22 pages.


[HKMP13] Hinz, A. M.; Klavˇzar, S.; Milutinovic,´ U.; Petr, C. — The tower of Hanoi—myths and maths, Birkh¨auser/Springer Basel AG, Basel, .

- [Ma29] Mahler, K. — Arithmetische Eigenschaften der L¨osungen einer Klass von Funktionalgleichungen, Math. Ann., 101 (), pp. 342-366.
- [Ma30a] Mahler, K. — Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen, Math. Z., 32 (), pp. 545–585.


[Ma30b] Mahler, K. — Uber¨ das Verschwinden von Potenzreihen mehrerer Ver¨anderlichen in speziellen Punktfolgen, Math. Ann., 103 (), pp. 573–587. [Ma61] Mahler, K. — Lectures on diophantine approximation, Notre Dame University,

. xi+188 pages. [Mata93] Matala-Aho, T. — On Diophantine approximations of the Rogers–Ramanujan continued fraction, J. Number Theory, 45 (), pp. 215–227. [MM09] Matala-Aho, T.; Merila¨ V. — On Diophantine approximations of Ramanujan type q-continued fraction, J. Number Theory, 129 (), pp. 1044–1055. [Sa63] Salem, R. — Algebraic numbers and Fourier analysis, D. C. Heath and Co., Boston, Mass., . x+68 pages. [St58] Stern, M. A. — Uber¨ eine zahlentheoretische Funktion, J. Reine Angew. Math.,

55 (), pp. 193–220.

[SW88] Sharif, H.; Woodcock, C. F. — Algebraic functions over a ﬁeld of positive characteristic and Hadamard products, J. London Math. Soc., 37 (), pp. 395–403.

[Sc06] Schikhof, W. H. — Ultrametric Calculus, Cambridge University Press, . xii+306 pages.

[Va15] Va¨an¨ anen,¨ K. — On rational approximations of certain Mahler functions with a connection to the Thue–Morse sequence, Int. J. Number Theory, 11 (), pp. 487–493.

[WX06] Wang, T.-Q; Xu, G.-S. — p-adic transcendence measures for the values of functions satisfying algebraic functional equation of Mahler type, Adv. Math. (China), 35 (), pp. 463–475.

Yann BUGEAUD, I.R.M.A., Universite´ de Strasbourg et CNRS, 7, rue Ren´e-Descartes, 67084 Strasbourg, France, bugeaud@math.unistra.fr

Jia-Yan YAO, Department of Mathematics, Tsinghua University, Beijing 100084, China, jyyao@math.tsinghua.edu.cn

