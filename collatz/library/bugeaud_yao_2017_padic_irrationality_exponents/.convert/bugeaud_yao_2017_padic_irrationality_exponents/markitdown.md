Hankel determinants, Pad´e approximations,
and irrationality exponents for p-adic numbers

Yann BUGEAUD and Jia-Yan YAO

Abstract. The irrationality exponent of an irrational p-adic number ξ, which measures
the approximation rate of ξ by rational numbers, is in general very diﬃcult to compute
explicitly. In this work, we shall show that the irrationality exponents of large classes
of automatic p-adic numbers and Mahler p-adic numbers (which are transcendental)
are exactly equal to 2. Our classes contain the Thue–Morse–Mahler p-adic numbers,
the regular paperfolding p-adic numbers, the Stern p-adic numbers, among others.

1. Introduction and results

By Roth’s Theorem the irrationality exponent of any irrational alge-
braic real number is equal to 2. However, it is in general a very diﬃcult
problem to determine the irrationality exponent of a given transcendental
real number, unless its continued fraction expansion is known. Recently,
a method based on Pad´e approximants was developed in [Bu11] and gen-
eralized in several subsequent works; see [BHWY15] and the references
given therein. In the present work we shall show that this method can
be also used to estimate the irrationality exponent of special classes of
transcendental p-adic numbers.

Fix p a prime number. We denote by Q

p the ﬁeld of p-adic numbers,
and by | · |p the p-adic absolute value normalized such that |p|p = 1/p
(for basic properties about p-adic numbers, see for example [Sc06]). The
irrationality exponent of a p-adic irrational number ξ, denoted by µ(ξ), is
the supremum of the real numbers µ such that the inequality

(cid:12)
(cid:12)
(cid:12)
(cid:12)

ξ −

r
s

(cid:12)
(cid:12)
(cid:12)
(cid:12)p

<

1
(H(r, s))µ

has inﬁnitely many solutions in integers r, s with s > 0, where we have
set H(r, s) = max{|r|, |s|}. It follows from a p-adic version of Dirichlet’s
theorem that the irrationality exponent of any irrational element of Q
p
is at least equal to 2. By the p-adic analogue of Roth’s theorem (see
for example [Ma61]), the irrationality exponent of any irrational algebraic
p-adic number is equal to 2.

Key words and phrases. Hankel determinant, automatic sequence, Thue-Morse se-
quence, periodicity, regular paperfolding sequence, Stern sequence, irrationality expo-
nent

Mathematics Subject Classiﬁcations. 05A10, 05A15, 11B50, 11B85, 11J72, 11J82.

1

In the real case one can easily construct, by means of the theory of
continued fractions, explicit examples of real numbers with any given ir-
rationality exponent greater than or equal to 2. However, it seems that
such constructions cannot be transposed to the p-adic setting. So, we have
to use metric Diophantine approximation to prove that there exist p-adic
numbers with any prescribed irrationality exponent greater than or equal
to 2; see Section 9.3 of [Bu04]. When one looks for explicit examples, it
is tempting to consider, for any real number c ≥ 2, the p-adic number

ξc =

(cid:88)

k≥1

p(cid:98)ck(cid:99),

where (cid:98)·(cid:99) denotes the integer part function. By truncating the expansion
of ξc, one can easily get that µ(ξc) ≥ c. And triangle inequalities show
5)/2. In the real case,
that this inequality is indeed an equality if c ≥ (3+
a similar example has been considered in [Bu08] (see also Section 7.6 in
[Bu12]), where continued fractions are used to prove that the irrationality
exponent of (cid:80)
k≥1 2−(cid:98)ck(cid:99) (which can be viewed as the real analogue of ξc)
is equal to c for any c ≥ 2. As far as we are aware, the exact value of µ(ξc)
is not yet known when c satisﬁes 2 ≤ c < (3 +

5)/2.

√

√

Actually, there are very few concrete examples of transcendental p-adic
numbers whose irrationality exponent is known. One can mention Matala-
Aho’s paper [Mata93]: the numbers

RR(p) =

∞
(cid:89)

k=0

(1 − p5k+2)(1 − p5k+3)
(1 − p5k+1)(1 − p5k+4)

he considers have irrationality exponent equal to 2, however, they are not
proved to be transcendental. For more examples on p-adic numbers with
irrationality exponent equal to 2, the reader can consult the work [MM09]
of Matala-Aho and Merila.

The goal of the present paper is to present explicit examples of tran-
scendental p-adic numbers whose irrationality exponent is equal to 2, with
a special attention to automatic p-adic numbers.

A p-adic number ξ is automatic if there exist two integers k, b ≥ 2
such that the b-adic expansion of ξ is k-automatic, where b = pw and w
is a positive integer. This means that, if we write ξ = (cid:80)
a(n)bn with
n≥0

a(n) ∈ Z (n ≥ 0) and 0 ≤ a(n) < b (n ≥ 0), then the set of subsequences

(cid:110)(cid:0)a(krn + s)(cid:1)

n≥0 | r ≥ 0, 0 ≤ s < kr(cid:111)

is ﬁnite (For more on automatic sequences, see for example Allouche [Al87]
and also the book of Allouche and Shallit [AS03]). By following the proof

2

of Theorem 6 in [AB07], one can show that an automatic p-adic number
is either rational or transcendental. We have thus a large family of “sim-
ple” transcendental p-adic numbers, and one can then try to determine
their irrationality exponents. In the present paper we do not restrict our
attention to automatic numbers and take a more general point of view.

Mahler’s method [Ma29, Ma30a, Ma30b] is a method in transcendence
theory whereby one uses a function F (z) ∈ Z[[z]] that satisﬁes a functional
equation of the form

n
(cid:88)

Pi(z)F (zdi

) = 0,

i=0

for some integers n ≥ 1 and d ≥ 2, and polynomials P0(z), . . . , Pn(z)
in Z[x] with P0(z)Pn(z) (cid:54)= 0, to give results about the nature of the p-
adic numbers F (b), where, as above, b is an integer power of p. We refer
to such numbers F (b) as Mahler p-adic numbers. It is well known that
automatic p-adic numbers are special cases of Mahler p-adic numbers (see
for example [Be94, Theorem 1]).

From now on, we concentrate our attention on a special type of Mahler
equation. Let d ≥ 2 be an integer, (cm)m≥0 an integer sequence, and set

f (z) =

cmzm.

(cid:88)

m≥0

Suppose that there exist A(z), B(z), C(z), D(z) ∈ Z[z] such that

(1.1)

f (z) =

A(z)
B(z)

+

C(z)
D(z)

f (zd).

Under various assumptions on these polynomials, we shall show that, for
every integer w ≥ 1, the irrationality exponent of the p-adic number f (pw)
is equal to 2. A precise statement is given in Theorem 3.1. We display
several consequences of this result in Section 4. Among them is Theorem
1.1 below, which is the p-adic analogue of the main result of [Bu11].

Recall here that the Thue–Morse sequence (tn)n≥0 on {0, 1} is deﬁned
recursively by t0 = 0, t2n = tn, and t2n+1 = 1−tn for all integers n ≥ 0. It
is 2-automatic but not ultimately periodic (see for example [AS03]), thus
all the p-adic numbers (cid:80)
n≥0

tnpwn are transcendental.

Theorem 1.1. Let (tn)n≥0 denote the Thue–Morse sequence over {0, 1}.
Let p be a prime number and w a positive integer. Then, the irrationality
exponent of the p-adic number (cid:80)
n≥0

tnpwn is equal to 2.

The proofs of our theorems essentially follow the same lines as the
proofs of the corresponding statements in the real case (see [BHWY15]).

3

However, there is an extra diﬃculty to overcome, since we do not know
the exact degrees of the polynomials giving the Pad´e approximants to the
power series f which satisﬁes (1.1).

2. Auxiliary results

The following result is the p-adic analogue of Lemma 4.1 in [AR09].

Lemma 2.1. Let ξ be an element of Q
p. Let λ, κ, and θ be real numbers
such that 0 < λ ≤ κ and θ ≥ 1. Suppose that there exist a sequence
(rn/sn)n≥1 of rational numbers and positive numerical constants c0, c1, c2
such that, for all integers n ≥ 1, we have

H(rn, sn) < H(rn+1, sn+1) ≤ c0(H(rn, sn))θ,
c1
(H(rn, sn))1+κ ≤

c2
(H(rn, sn))1+λ .

(cid:12)
(cid:12)
(cid:12)ξ −

rn
sn

(cid:12)
(cid:12)
(cid:12)p

≤

Then we have µ(ξ) ≤ (1 + κ)θ/λ.

Proof. Let r/s be a rational number with H(r, s) large enough. Then
there exists a unique integer n = n(r, s) ≥ 2 such that

H(rn−1, sn−1) < (4c2H(r, s))1/λ ≤ H(rn, sn).

If r

s (cid:54)= rn
sn

, then we obtain

(cid:12)
(cid:12)
(cid:12)ξ −

r
s

(cid:12)
(cid:12)
(cid:12)p

≥

≥

≥

=

−

(cid:12)
(cid:12)
(cid:12)

−

r
s

(cid:12)
(cid:12)
(cid:12)p

rn
sn
1
|rsn − srn|

(cid:12)
(cid:12)
(cid:12)ξ −

≥

rn
sn

(cid:12)
(cid:12)
(cid:12)p
c2
(H(rn, sn))1+λ

−

|rsn − srn|p
|ssn|p

−

c2
(H(rn, sn))1+λ

1
2H(r, s)H(rn, sn)
1
4H(r, s)H(rn, sn)

−

1
4H(r, s)H(rn, sn)

,

for we have H(rn, sn) ≥ (4c2H(r, s))1/λ. But

(2.1)

H(rn, sn) ≤ c0(H(rn−1, sn−1))θ < c0(4c2)θ/λ(H(r, s))θ/λ,

thus, by using that 0 < λ ≤ κ and θ ≥ 1, we obtain

(cid:12)
(cid:12)
(cid:12)ξ −

r
s

(cid:12)
(cid:12)
(cid:12)p

≥

1
c3(H(r, s))1+θ/λ

≥

1
c3(H(r, s))(1+κ)θ/λ

,

where we have put c3 = 4c0(4c2)θ/λ.

4

If r

s = rn
sn
(cid:12)
r
(cid:12)
(cid:12)ξ −
s

, then we deduce from (2.1) that

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)p
(cid:12)p
1 c1+κ
where we have set c4 = c−1
0

(cid:12)
(cid:12)
(cid:12)ξ −

c1
(H(rn, sn))1+κ ≥
(4c2)(1+κ)θ/λ.

rn
sn

=

≥

1
c4(H(r, s))(1+κ)θ/λ

,

By the deﬁnition of µ(ξ), we obtain ﬁnally µ(ξ) ≤ (1 + κ)θ/λ.

Below we summarize several basic facts on Pad´e approximation. For

more details, we refer the reader to [Br80, BG96].

Let F be a ﬁeld and z be an indeterminate over F. For any sequence
cmzm, and call it

c = (cm)m≥0 of elements in F, we put f = f (z) = (cid:80)

m≥0

the generating function of c. For all integers n ≥ 1 and k ≥ 0, the Hankel
determinant of the power series f (or of the sequence c) is deﬁned by

H(k)

n (f ) :=

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

ck
ck+1
...
ck+n−1

ck+1
ck+2
...
ck+n

. . .
. . .
. . .
. . .

ck+n−1
ck+n

...
ck+2n−2

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

∈ F.

By convention, we put H(k)
n ≥ 0, write Hn(f ) := H(0)
called the sequence of the Hankel determinants of f .

0 (f ) = 1, for all integers k ≥ 0. For all integers
n (f ). The sequence H(f ) := (Hn(f ))n≥0 is

Let r, s ≥ 0 be integers. By deﬁnition, the Pad´e approximant [r/s]f (z)

to f is the rational fraction P (z)/Q(z) in F[[z]] such that

deg(P ) ≤ r, deg(Q) ≤ s, and f (z) −

P (z)
Q(z)

= O(zr+s+1).

The pair (P, Q) has no reason to be unique, but the fraction P (z)/Q(z)
is unique (see [Br80, p. 35]). Moreover, if we assume that P and Q are
coprime, then we have Q(0) (cid:54)= 0.

If there exists an integer k ≥ 1 such that Hk(f ) is nonzero, then we

know that the Pad´e approximant [k − 1/k]f (z) exists and we have

f (z) − [k − 1/k]f (z) =

Hk+1(f )
Hk(f )

z2k + O(z2k+1).

This formula is of little help if Hk+1(f ) = 0. But even in this case, we
still have the following fundamental result (for the proof, see [BHWY15]).

Theorem 2.2. With the same notation as above, suppose that there exist
two integers (cid:96), k such that (cid:96) > k ≥ 1 and H(cid:96)(f )Hk(f ) (cid:54)= 0. Then the Pad´e
approximant [k−1/k]f (z) exists, and there exist a nonzero element hk in F
and an integer k(cid:48) such that k ≤ k(cid:48) < (cid:96) and

f (z) − [k − 1/k]f (z) = hk zk+k(cid:48)

+ O(zk+k(cid:48)+1).

5

3. Irrationality exponent with Hankel determinants

In this section, we shall use Hankel determinants to bound from above
the irrationality exponent of p-adic transcendental numbers, which are
values at integer powers of p of power series satisfying a functional equation
of a special type.

Theorem 3.1. Let p be a prime number, w a positive integer, and b = pw.

Let (cm)m≥0 be an integer sequence and f (z) =
there exist an integer d ≥ 2 and A(z), B(z), C(z), D(z) ∈ Z[z] such that

cmzm. Suppose that

+∞
(cid:80)
m=0

(3.1)

f (z) =

A(z)
B(z)

+

C(z)
D(z)

f (zd)

)C(bdm

and B(bdm
) (cid:54)= 0, for all integers m ≥ 0. If there exists an
increasing sequence of positive integers (ni)i≥0 such that Hni(f ) (cid:54)= 0 for
all integers i ≥ 0, then, setting

)D(bdm

ρ := lim sup

i→∞

ni+1
ni

,

the p-adic number f (b) is transcendental, and we have

µ(cid:0)f (b)(cid:1) ≤ (1 + ρ)ρ3 min{ρ4, d}.

In particular, the irrationality exponent of f (b) is equal to 2 if ρ = 1.

Theorem 3.1 is the p-adic analogue of Theorem 4.1 in [BHWY15] and
their proofs essentially follow the same lines. Observe, however, that the
dependence on ρ in the upper bound for the irrationality exponent of f (b)
is much worse in Theorem 3.1 than in its real counterpart. This is due
to the fact that we have to control the degrees of the polynomials giving
the Pad´e approximants to f (z). Such a control was not needed in the real
case. Anyway, in both the real and the p-adic settings, we have established
that the irrationality exponent of f (b) is equal to 2 when ρ = 1.

Proof. Since there exists an increasing sequence of positive integers (ni)i≥0
such that Hni(f ) (cid:54)= 0 for all integers i ≥ 0, we know by Kronecker’s
theorem (see [Sa63, p. 5]) that f (z) is not a rational function, thus it is
transcendental over Q(z) by Fatou’s theorem (see [Fa06]). But f (z) has
integer coeﬃcients, so it is also transcendental over Cp(z) (see [SW88]),
where Cp is the topological completion of a ﬁxed algebraic closure of Q
p.
Then from the equation (3.1) and the fact that B(bdm
) (cid:54)= 0
for all integers m ≥ 0, we deduce immediately that f (b) is transcendental
(see for example [WX06, p. 464]).

)D(bdm

)C(bdm

6

In the following we shall only consider the case that ρ < +∞.
By iteration of the formula (3.1), we have, for all integers m ≥ 1,

(3.2)

f (z) =

Am(z)
Bm(z)

+

Cm(z)
Dm(z)

f (zdm

),

where we have set Cm(z) =

m−1
(cid:81)
j=0

C(zdj

), Dm(z) =

m−1
(cid:81)
j=0

D(zdj

), and

Bm(z) = Dm−1(z)

m−1
(cid:89)

j=0

B(zdj

), Am(z) =

m−1
(cid:88)

j=0

Cj(z)A(zdj

) ·

Bm(z)
Dj(z)B(zdj )

,

with C0(z) = D0(z) = 1. Since Bm, B; Cm, C; and Dm, D share the
same properties, we can always assume d > ρ (otherwise everything which
follows holds with d being replaced by dk, where k ≥ 1 is the smallest
integer such that dk > ρ).

Put α = deg(A(z)), β = deg(B(z)), γ = deg(C(z)), δ = deg(D(z)).

Then, as proved in [BHWY15], we have:

deg(Am(z)) ≤ (α + β + γ + δ)dm,
deg(Bm(z)) ≤ (δ + β)dm,
deg(Cm(z)) ≤ γdm,
deg(Dm(z)) ≤ δdm.

i (ni ≤ n(cid:48)

Let i ≥ 0 be an integer. By virtue of Theorem 2.2, we can ﬁnd an in-
i < ni+1), hi ∈ Q \ {0}, and Pi(z), Qi(z) ∈ Z[z] with
teger n(cid:48)
deg(Pi(z)) ≤ ni − 1, deg(Qi(z)) ≤ ni, and Qi(0) (cid:54)= 0 (see [BHWY15])
such that we have the following equality

(3.3)

f (z) −

Pi(z)
Qi(z)

= hizni+n(cid:48)

iSi(z),

where Si(z) = 1 +

+∞
(cid:80)
j=1

j zj, with s(i)
s(i)

j ∈ Q for all integers j ≥ 1. Thus for

all integers m ≥ 1, we have

f (zdm

) −

Pi(zdm
)
Qi(zdm )

= hiz(ni+n(cid:48)

i)dm

Si(zdm

).

Combined with the formula (3.2), this gives

f (z) −

Am(z)
Bm(z)

−

Cm(z)
Dm(z)

·

Pi(zdm
)
Qi(zdm)

= hiz(ni+n(cid:48)

i)dm Cm(z)
Dm(z)

Si(zdm

).

7

To simplify the notation, we deﬁne

Pi,m(z) = Am(z)Dm(z)Qi(zdm
Qi,m(z) = Bm(z)Dm(z)Qi(zdm

) + Bm(z)Cm(z)Pi(zdm
).

),

Since C(z)D(z) (cid:54)= 0, then we can write

C(z) = cηzη(1 + z ˜C(z)), D(z) = dιzι(1 + z ˜D(z))

with η, ι ≥ 0 integers, cη, dι ∈ Z \ {0}, and ˜C(z), ˜D(z) ∈ Q[z]. Note that
˜C(z), ˜D(z) are bounded on the closed unit disk Zp, thus there exists an
integer j0 > 0 such that for all integers j ≥ j0, we have |bdj ˜C(bdj
)|p < 1
)|p = 1 and |1 + bdj ˜D(bdj
and |bdj ˜D(bdj
)|p = 1,
from which we obtain, for all integers m > j0,

)|p < 1, hence |1 + bdj ˜C(bdj

σ :=

τ :=

j0
(cid:89)

j=0

j0
(cid:89)

j=0

(cid:12)
(cid:12)1 + bdj ˜C(bdj

)(cid:12)
(cid:12)p =

(cid:12)
(cid:12)1 + bdj ˜D(bdj

)(cid:12)
(cid:12)p =

(cid:12)
(cid:12)
(cid:12)

(cid:12)
(cid:12)
(cid:12)

Cm(b)

η(dm−1)
d−1

cm
η b

Dm(b)

ι(dm−1)
d−1

dm
ι b

(cid:12)
(cid:12)
(cid:12)p

,

(cid:12)
(cid:12)
(cid:12)p

.

Note that Qi(0) (cid:54)= 0, so Qi(z) is diﬀerent from zero in a neighborhood of
zero in Q
p, on which Si(z) converges by virtue of (3.3). Hence we can ﬁnd
an integer N0,i > j0 (which depends only on i) such that for all integers
j ≥ N0,i we have Qi(bdj
) − Si(0)|p < 1, for z (cid:55)→ Si(z)
is continuous at the point z = 0. Thus |Si(bdj
)|p = |Si(0)|p = 1. Note
also that, by assumption, we have B(bdj
)C(bdj
)D(bdj
) (cid:54)= 0 for all integers
j ≥ 0. Hence στ (cid:54)= 0, and for all integers m > N0,i, we have

) (cid:54)= 0 and |Si(bdj

(cid:12)
(cid:12)
(cid:12)f (b) −

Pi,m(b)
Qi,m(b)

(cid:12)
(cid:12)
(cid:12)p

(3.4)

=

=

(cid:12)
(cid:12)hib(ni+n(cid:48)
(cid:12)
(cid:12)
cη
σ
(cid:12)
(cid:12)
dι
τ

|hi|p

i)dm Cm(b)
Dm(b)
(ni+n(cid:48)
|b|
p

m

(cid:12)
(cid:12)
(cid:12)

p

Si(bdm

(cid:12)
(cid:12)
)
(cid:12)p
i)dm+ (η−ι)(dm−1)

d−1

.

Unlike in the real case, we need control the degrees of Pi(z) and Qi(z).
Note that, for all integers i ≥ 2, we have

f (z) −

Pi−1(z)
Qi−1(z)
Pi(z)
Qi(z)

f (z) −

= hi−1zni−1+n(cid:48)

i−1(cid:0)1 + O(z)(cid:1),

= hizni+n(cid:48)

i(cid:0)1 + O(z)(cid:1) = zni−1+n(cid:48)

i−1O(z),

8

from which we deduce immediately that Pi−1(z)
Qi(z) . However, Pi−1(z)
Qi−1(z)
is the Pad´e approximant [ni−1 − 1/ni−1]f (z) to f . Then, by the unicity
of Pad´e approximant (see [Br80, p. 35]), we deduce that Pi(z)
Qi(z) is not the
Pad´e approximant [ni−1 − 1/ni−1]f (z) to f , thus we have

Qi−1(z) (cid:54)= Pi(z)

(3.5)

deg(Pi(z)) ≥ ni−1

or deg(Qi(z)) > ni−1.

This simple observation is crucial in the remaining part of the proof.

Recall that Qi(bdj

) (cid:54)= 0 for all integers j ≥ N0,i. Recall also that, by
assumption, we have B(bdm
) (cid:54)= 0 for all integers m ≥ 0.
Thus we can ﬁnd two constants α1,i, α2,i > 0 (which depend only on i)
such that for all integers m ≥ 0, we have

)D(bdm

)C(bdm

(3.6)






)| ≤ α2,ibdmdeg(A),
)| ≤ α2,ibdmdeg(Pi),

|A(bdm
|Pi(bdm
α1,ibdmdeg(B) ≤ |B(bdm
α1,ibdmdeg(C) ≤ |C(bdm
α1,ibdmdeg(D) ≤ |D(bdm
α1,ibdmdeg(Qi) ≤ |Qi(bdm

)| ≤ α2,ibdmdeg(B),
)| ≤ α2,ibdmdeg(C),
)| ≤ α2,ibdmdeg(D),
)| ≤ α2,ibdmdeg(Qi),

where the last one only holds for m ≥ N0,i. For all integers i, m ≥ 1, put

qi,m = |Qi,m(b)|,

pi,m = Pi,m(b)sgn(Qi,m(b)),

Ti,m = max(deg(Qi,m), deg(Pi,m))

and ti,m = max(|pi,m|, |qi,m|, 1).

We note that qi,m and pi,m are integers. Fix ε ∈ (0, 1
that d

10 ) small enough such
ni = +∞, there exists an integer N1 ≥ 1 such

ρ > 1+ε

1−2ε . Since lim
i→+∞
that for all integers i ≥ N1, we have

(3.7)

α + β + γ + δ + η + ι <

εni
4

.

From the deﬁnition of Pi,m, Qi,m and the formula (3.7), we obtain that
for all integers i > N1 and m ≥ 1, we have

Ti,m ≤ (1 +

ε
2

)nidm.

It then follows from the deﬁnition of ti,m and the formula (3.6), that there
exists an integer N1,i ≥ N0,i such that for all integers m ≥ N1,i, we have

ti,m ≤ b(1+ε)nidm

.

9

To get a lower bound for ti,m with i > N1, we distinguish two cases:
Case I: deg(Qi(z)) ≥ (1 − ε

Ti,m ≥ deg(Qi,m) ≥ deg(Qi(zdm

2 )ni−1. Then, for all integers m ≥ 1, we
ε
2

)ni−1dm.

)) ≥ (1 −

have

It then follows from the deﬁnition of ti,m and the formula (3.6) that there
exists an integer N2,i ≥ N1,i such that, for all integers m > N2,i, we have

ti,m ≥ qi,m ≥ b(1−ε)ni−1dm

.

Case II: deg(Qi(z)) ≤ (1 − ε

2 )ni−1. Then it follows from the formula

(3.5) that deg(Pi(z)) ≥ ni−1, and for all integers m ≥ 1, we have

Ti,m ≥ deg(Pi,m) = deg(Bm(z)Cm(z)Pi(zdm

)) ≥ ni−1dm.

At the same time, from the deﬁnition of ti,m and the formula (3.6), we can
ﬁnd an integer N3,i ≥ N1,i such that for all integers m > N3,i, we have

ti,m ≥ |pi,m| ≥ b(1−ε)ni−1dm

.

Hence for all integers i > N1 and m > max(N2,i, N3,i), we always have

(3.8)

b(1−ε)ni−1dm

≤ ti,m ≤ b(1+ε)nidm

.

Similarly by (3.4) and (3.7), there exists an integer N4,i > max(N2,i, N3,i)
such that for all integers i > N1 and m ≥ N4,i, we have

(3.9)

1
i)(1+ε)dm ≤

b(ni+n(cid:48)

(cid:12)
(cid:12)
(cid:12)f (b) −

pi,m
qi,m

(cid:12)
(cid:12)
(cid:12)p

≤

1
i)(1−ε)dm ,

b(ni+n(cid:48)

and by the formula (3.8), we obtain also

(3.10)

−

(ni+n(cid:48)
i
ni−1(1−ε)

)(1+ε)

i,m

t

≤

(cid:12)
(cid:12)
(cid:12)f (b) −

pi,m
qi,m

(cid:12)
(cid:12)
(cid:12)p

≤ t

(ni+n(cid:48)
i
ni(1+ε)

)(1−ε)

−
i,m

.

By the deﬁnition of ρ, there exists an integer i0 > N1 such that for all
integers i ≥ i0, we have ni+1
ni

< ρ + ε ≤ ρ(1 + ε), and

(3.11)






(ni + n(cid:48)

i)(1 + ε)

ni−1(1 − ε)

(ni + n(cid:48)

i)(1 − ε)

ni(1 + ε)

≤ (1 + ρ)ρ(1 + 3ε),

≥ 2(1 − 3ε).

10

In particular, for all integers i > i0 and for all integers m ≥ N4,i, we have

(3.12)

(3.13)

(3.14)

bnidm(1−2ε)/ρ ≤ ti,m ≤ bnidm(1+ε),

d(1−2ε)
ρ(1+ε)
i,m

ti,m < t
t−(1+ρ)ρ(1+3ε)
i,m

≤

≤ ti,m+1 ≤ t
pi,m
qi,m

(cid:12)
(cid:12)
(cid:12)f (b) −

(cid:12)
(cid:12)
(cid:12)p

ρd(1+ε)
1−2ε

,

i,m
≤ t−2(1−3ε)
i,m

.

Applying Lemma 2.1 with (3.13) and (3.14), we obtain

µ(f (b)) ≤

(1 + ρ)ρ(1 + 3ε)
2(1 − 3ε) − 1

·

ρd(1 + ε)
1 − 2ε

.

Since ε is positive and can be chosen arbitrarily small, we get

(3.15)

µ(f (b)) ≤ d(1 + ρ)ρ2.

√
In the following, we assume ρ < 3

d and choose ε > 0 small enough
√
d − ε. Fix (cid:96) > 1 an integer such that d(cid:96)−1 > ni0+1.
such that ρ < 3
Let i1 > i0 be the smallest integer such that ni1 ∈ [d(cid:96)−1, d(cid:96) − 1] (such an
integer exists maybe not for all (cid:96), but at least for inﬁnitely many (cid:96)). Then
ni1−1 ≤ d(cid:96)−1 − 1, and thus we have

d(cid:96)−1 ≤ ni1 < (ρ + ε)ni1−1 ≤ (ρ + ε)(d(cid:96)−1 − 1).

Since ni1+1 < (ρ + ε)ni1, we can ﬁnd an integer i2 > i1 such that

ni2 < (ρ + ε)ni1 ≤ ni2+1.

So ni2+1 < (ρ + ε)ni2 < (ρ + ε)3(d(cid:96)−1 − 1) ≤ d(cid:96) − 1. Set i3 = i2 + 1,

A(cid:96) = {ni1 , ni2, ni3} ∪ {nj ∈ [d(cid:96)−1, d(cid:96) − 1] | j > i3},

and denote the elements of A(cid:96) as ni1 < ni2 < · · · < niω . Then ω ≥ 3 and
we have d(cid:96) ≤ niω+1 < (ρ + ε)niω . Set

M(cid:96) = max
1≤i≤iω

N4,i.

We arrange the integers til,m (1 ≤ l ≤ ω and m ≥ M(cid:96)) as an increasing
sequence, denoted by (r(cid:96),j)j≥0.

Fix j ≥ 0, and write r(cid:96),j = til,m with 1 ≤ l ≤ ω. By (3.12), we have

bnil dm(1−2ε)/ρ ≤ til,m ≤ bnil dm(1+ε).

11

We distinguish below two cases:
Case I: niω > ρnil (1 + ε)/(1 − 2ε). Since ρ ≥ 1, we have iω > il and

thus there exists a smallest integer v such that l < v ≤ ω such that

niv > ρnil

1 + ε
1 − 2ε

.

Consequently we have tiv,m ≥ bniv dm(1−2ε)/ρ > bnil dm(1+ε) ≥ til,m and

log tiv,m
log til,m

≤

ρniv (1 + ε)
nil (1 − 2ε)

.

By the minimality of of v, we obtain

niv < (ρ + ε)niv−1 ≤ (ρ + ε)ρnil

1 + ε
1 − 2ε

,

from which we deduce directly

1 <

log r(cid:96),j+1
log r(cid:96),j

≤

log tiv,m
log til,m

<

ρ2(ρ + ε)(1 + ε)2
(1 − 2ε)2

.

Case II: niω ≤ ρnil (1 + ε)/(1 − 2ε). Since niω < d(cid:96) ≤ dni1 , we get
dni1/niω > 1 and we obtain, for all ε > 0 small enough and by our choice
of i3, that

ρniω

1 + ε
1 − 2ε

< (ρ + ε)dni1 ≤ dni3,

as

ρ(1+ε)

(1−2ε)(ρ+ε) converges to 1 when ε tends to 0. Then we get

log ti3,m+1
log til,m

≥

ni3d(1 − 2ε)
ρnil (1 + ε)

>

niω
nil

≥ 1.

Moreover, from niω ≤ ρnil (1 + ε)/(1 − 2ε), we obtain also

log ti3,m+1
log til,m

≤

ρdni3(1 + ε)
nil (1 − 2ε)

≤

ρ2dni3 (1 + ε)2
niω (1 − 2ε)2 .

Note that niω > d(cid:96)

ρ+ε and ni3 = ni2+1 < (ρ + ε)3(d(cid:96)−1 − 1), hence

dni3
niω

< (ρ + ε)4 d(d(cid:96)−1 − 1)

d(cid:96)

< (ρ + ε)4,

12

and then we deduce

1 <

log ti3,m+1
log til,m
Since ρ ≥ 1, thus for all integers j ≥ 0, we have in both cases

ρ2(ρ + ε)4(1 + ε)2
(1 − 2ε)2

log r(cid:96),j+1
log r(cid:96),j

<

≤

.

(3.16)

1 <

log r(cid:96),j+1
log r(cid:96),j

<

ρ2(ρ + ε)4(1 + ε)2
(1 − 2ε)2

.

Once again applying Lemma 2.1 with (3.14) and (3.16), we get

µ(f (b)) ≤

(1 + ρ)ρ(1 + 3ε)
2(1 − 3ε) − 1

·

ρ2(ρ + ε)4(1 + ε)2
(1 − 2ε)2

.

Since ε is positive and can be chosen arbitrarily small, hence we have

(3.17)

µ(f (b)) ≤ (1 + ρ)ρ7.

The bounds (3.15) and (3.17) are obtained under the assumption that
d > ρ. As noticed previously, we can remove this assumption by replacing
d with dk, where k is the smallest integer such that dk > ρ. In particular,
we have dk ≤ dρ. Consequently, we have shown that

µ(f (b)) ≤ (1 + ρ)ρ3d

and, under the assumption ρ < dk/3,

µ(f (b)) ≤ (1 + ρ)ρ7,

from which we deduce the desired result by noting that min{d, ρ4} = d
when ρ ≥ dk/3.
In particular, if ρ = 1, then f (b) ≤ 2. But f (b) is
transcendental, thus its irrationality exponent is equal to 2.

In the statement of Theorem 3.1, if we replace b = pw by
Remark.
b = rpw/s, where r, s are coprime integers such that r (cid:54)= 0, s > 0 and
p does not divide rs, then the same reason (see [WX06, p. 464]) yields
that the p-adic number f (rpw/s) is transcendental. Moreover, with slight
modiﬁcations, we can also show that

(cid:16)

µ

f

(cid:16) rpw
s

(cid:17)(cid:17)

≤

w
2w − logp max{rpw, s}

(1 + ρ)ρ3 min{ρ4, d},

if max{rpw, s} < p2w. The veriﬁcation is slightly technical, but direct and
routine. In the real case, an analogous result was given in [BHWY15]. See
also Dubickas [Dub14] for the irrationality exponent of the Thue–Morse
power series evaluated at the rational number a/b with a2 < b.

If the sequence (cj)j≥0 takes only ﬁnitely many integer values, then the

conditions in Theorem 3.1 can be simpliﬁed as follows.

13

Theorem 3.2. Let p be a prime number, w a positive integer, and b = pw.
Let (cm)m≥0 be an integer sequence taking only ﬁnitely many values,

and set f (z) =

+∞
(cid:80)
j=0

cjzj. Suppose that there exist an integer d ≥ 2 and

A(z), B(z), C(z), D(z) ∈ Z[z] such that C(bdm

) (cid:54)= 0 for all m ≥ 0, and

f (z) =

A(z)
B(z)

+

C(z)
D(z)

f (zd).

If there exists an increasing sequence of positive integers (ni)i≥0 such that
= 1, then the p-adic
Hni(f ) (cid:54)= 0 for all integers i ≥ 0 and lim sup

ni+1
ni

i→∞

number f (b) is transcendental and its irrationality exponent is equal to 2.

Proof. Since the sequence (cj)j≥0 is bounded, we can ﬁnd an integer
(cid:96) > 2 such that |cj| < bd(cid:96)−1, for all integers j ≥ 0. As in the proof of
Theorem 3.1, we know also that f (z) is not rational, and there exist A(cid:96)(z),
B(cid:96)(z), C(cid:96)(z), and D(cid:96)(z) in Z[z] such that

(3.18)

f (z) =

A(cid:96)(z)
B(cid:96)(z)

+

C(cid:96)(z)
D(cid:96)(z)

f (zd(cid:96)

).

Moreover C(cid:96)(bdm
integers m ≥ 0. Without loss of generality, we can also suppose that

) (cid:54)= 0 for all integers m ≥ 0, since C(bdm

) (cid:54)= 0 for all

gcd(A(cid:96)(z), B(cid:96)(z)) = 1 and gcd(C(cid:96)(z), D(cid:96)(z)) = 1.

We argue by contradiction. Suppose that there is an integer m ≥ 0 such
that B(cid:96)(bdm

) = 0. Then we can write

)D(cid:96)(bdm

B(cid:96)(z) = (z − bdm

)sE(z), D(cid:96)(z) = (z − bdm

)tF (z),

where E(z), F (z) ∈ Q[z] are not equal to zero at z = bdm
integers such that max{s, t} ≥ 1.

If s > t, then from the formula (3.18), we obtain

, and s, t ≥ 0 are

(z − bdm

)tf (z) −

C(cid:96)(z)
F (z)

f (zd(cid:96)

) =

A(cid:96)(z)
(z − bdm )s−tE(z)

.

The left hand side is regular at z = bdm
us the required contradiction.

, while the right side is not, giving

If s ≤ t, then from the formula (3.18), we have

(z − bdm

)tf (z) −

(z − bdm

)t−sA(cid:96)(z)

E(z)

14

=

C(cid:96)(z)
F (z)

f (zd(cid:96)

).

Hence f (bdm+(cid:96)
) is a rational number. But (cj)j≥0 is the sequence of coeﬃ-
cients of this rational number in its base-bdm+(cid:96)
expansion and it is bounded
by bd(cid:96)−1. Thus, the sequence (cj)j≥0 is ultimately periodic. This gives
again a contradiction since f (z) is not rational.

To conclude, it suﬃces to apply Theorem 3.1 to the formula (3.18).

4. Some applications

All the results in the real case presented in [BHWY15] have corre-
In this section we only summarize the main

sponding p-adic versions.
applications of Theorem 3.1.

We begin with the p-adic analogue of Theorem 6.1 from [BHWY15].

Theorem 4.1. Let f (z) ∈ Z[[z]] be a power series such that

(4.1)

A(z) + B(z)f (z) + C(z)f (z2) = 0,

where A(z), B(z), and C(z) are integer polynomials satisfying one of the
following conditions:

(i) B(0) ≡ 1, C(0) ≡ 0 (mod 2),
(ii) A(0) ≡ 0, B(0) ≡ 1, C(0) ≡ 1 (mod 2).

)C(b2m

Let p be a prime number, w a positive integer, and b = pw such that
B(b2m
) (cid:54)= 0 for all integers m ≥ 0. If f (z) (mod 2) is not a rational
function, then the p-adic number f (b) is transcendental and its irrational-
ity exponent is equal to 2.
Proof. Put F (z) = f (z) (mod 2) ∈ F2[[z]]. By the formula (4.1), we obtain

A(z) + B(z)F (z) + C(z)F (z)2 = 0.

By Theorem 5.2 in [BHWY15] (with conditions (i) and (iii), respectively)
the sequence H(F ) of Hankel determinants of F is ultimately periodic
over F2. Since F (z) is not a rational function in F2[[z]], there exists an
increasing sequence of positive integers (ni)i≥0 such that Hni(F ) (cid:54)= 0 for
all i ≥ 0 and lim
i→∞

= 1. The conclusion comes from Theorem 3.1.

ni+1
ni

Theorem 1.1 can be deduced immediately from Theorem 4.1.

Proof of Theorem 1.1. Put f (z) = (cid:80)
n≥0

tnzn. Then

z − (1 − z2)f (z) + (1 − z2)(1 − z)f (z2) = 0.

But the Thue-Morse sequence (tn (mod 2))n≥0 is not ultimately periodic,
thus by Theorem 4.1 (ii), we obtain the desired result.

15

For all integers n ≥ 0 with binary expansion n = (cid:80)k

nj = 0, 1 (0 ≤ j ≤ k), put s2(n) = (cid:80)k
digits of n. One checks that s2(n) ≡ tn (mod 2), for all integers n ≥ 0.

j=0 nj2j where
j=0 nj, called the sum of the binary

Inspired by the above proof and also by the recent work [Co15] of Coons,

we obtain the following result.

Theorem 4.2. Let p be a prime number and w a positive integer. Then,
the p-adic number (cid:80)
s2(n)pwn is transcendental, and its irrationality
n≥0
exponent is equal to 2.
Proof. Indeed if we put f (z) = (cid:80)
n≥0

s2(n)zn, then

z − (1 − z2)f (z) + (1 − z2)(1 + z)f (z2) = 0.

To conclue, it suﬃces to proceed as for the proof of Theorem 1.1.

Theorem 4.3. Let f (z) ∈ Z[[z]] be the power series deﬁned by

(4.2)

f (z) =

(cid:89)

(cid:16)

1 + uz2n

n≥0

+ 2z2n+1 C(z2n
)
D(z2n )

(cid:17)

,

with u ∈ Z, C(z), D(z) ∈ Z[z] and D(0) = 1. Let p be a prime number, w
a positive integer, and b = pw such that D(b2m
) (cid:54)= 0 for all integers
m ≥ 0. If f (z) (mod 4) is not a rational function, then the p-adic number
f (b) is transcendental and its irrationality exponent is equal to 2.

)f (b2m

Proof. We proceed exactly as in the proof of Theorem 2.2 of [BHWY15] to
show that there exists an increasing sequence of positive integers (ni)i≥0
= 1. We conclude
such that Hni(f ) (cid:54)= 0 for all integers i ≥ 0 and lim
i→∞
by applying Theorem 3.1.

ni+1
ni

Remark. Note that Theorem 4.3 can not be deduced from Theorem 4.1,
for f (z) (mod 2) is a rational function.

Theorem 1.1 is also a direct consequence of Theorem 4.3.

Another proof of Theorem 1.1. Put f (z) = (cid:80)
n≥0

(1 − 2tn)zn. Then we have

f (z) =

(cid:89)

(1 − z2n

).

n≥0

Applying Theorem 4.3 with C(z) = 0, D(z) = 1, and u = −1, we obtain
1−b − 2 (cid:80)
that µ(f (b)) = 2. But f (b) = 1

tnbn, hence

n≥0

(cid:16)(cid:88)

µ

tnbn(cid:17)

n≥0

= µ(f (b)) = 2.

16

For all integers α, β ≥ 0, deﬁne the functions

Fα,β(z) =

1
z2α

∞
(cid:88)

n=0

Gα,β(z) =

1
z2α

∞
(cid:88)

n,j≥0

z2n+α
1 + z2n+β =
z2n+α
1 − z2n+β =

∞
(cid:88)

n=0

(−1)jz(j2β−α+1)2n+α−2α

,

∞
(cid:88)

n,j≥0

z(j2β−α+1)2n+α−2α

.

It is shown in [BHWY15] that Gα,β(z) is rational if β = α + 1, and
Gα,β(z) (mod 2) is not a rational function if β (cid:54)= α + 1. The sequence of
coeﬃcients of G0,0(z) is usually called the Gros sequence [Gr72, HKMP13].

For β (cid:54)= α + 1, we have the following result.

Theorem 4.4. Let α, β ≥ 0 be integers such that β (cid:54)= α + 1. Let p be
a prime number, w a positive integer, and set b = pw. Then, the p-adic
numbers Fα,β(b) and Gα,β(b) are transcendental and their irrationality
exponents are equal to 2.

Proof. From the deﬁnition, we know directly that Fα,β(z) and Gα,β(z)
have integer coeﬃcients in power series expansion. Moreover we have also

(4.5)

(4.6)

− 1 + (1 + z2β
− 1 + (1 − z2β

)Fα,β(z) − z2α
)Gα,β(z) − z2α

(1 + z2β
(1 − z2β

)Fα,β(z2) = 0,
)Gα,β(z2) = 0.

Note that Fα,β(z) (mod 2) = Gα,β(z) (mod 2) is not rational over F2. To
conclude, it suﬃces to apply Theorem 4.1 (i).

Recall here that the regular paperfolding sequence (un)n≥0 on {0, 1} is
deﬁned recursively by u4n = 1, u4n+2 = 0, and u2n+1 = un, for all integers
n ≥ 0. The p-adic regular paperfolding numbers are deﬁned by

fRP F (b) :=

unbn,

(cid:88)

n≥0

where p is a prime number, w a positive integer, and b = pw. Recall also
that the regular paperfolding sequence is 4-automatic but not ultimately
periodic (see for example [AS03]), thus all the regular paperfolding p-adic
numbers fRP F (b) are transcendental.

Theorem 4.5. Let p be a prime number, w a positive integer, and b = pw.
Then, the irrationality exponent of the regular paperfolding p-adic number
fRP F (b) is equal to 2

Proof. It suﬃces to apply Theorem 4.4 to G0,2(z).

17

Stern’s sequence (an)n≥0 and its twisted version (bn)n≥0 (see [BV13,

Ba10, St58]) are deﬁned respectively by

(cid:26) a0 = 0, a1 = 1,

a2n = an, a2n+1 = an + an+1 (n ≥ 1),

and

(cid:26) b0 = 0, b1 = 1,

b2n = −bn, b2n+1 = −(bn + bn+1) (n ≥ 1).

Put S(z) =

∞
(cid:80)
n=0

an+1zn and T (z) =

∞
(cid:80)
n=0

bn+1zn. Our next result gives the

exact irrationality exponent of the p-adic (twisted) Stern numbers.

Theorem 4.6. Let p be a prime number, w a positive integer, and b = pw.
Then, the p-adic numbers S(b) and T (b) are transcendental and their
irrationality exponents are equal to 2.

Proof. From the above deﬁnitions, we obtain (see also [BV13])

S(z) = (1 + z + z2)S(z2), T (z) = 2 − (1 + z + z2)T (z2).

Han has recently shown in [H15b] that for all integers n ≥ 2, we have

Hn(S)
2n−2 ≡

Hn(T )
2n−2 ≡

(cid:26) 0,
1,

if n ≡ 0, 1 (mod 4),
if n ≡ 2, 3 (mod 4).

Hence there exists an increasing sequence of positive integers (ni)i≥0 such
= 1. The rest
that Hni(S)Hni (T ) (cid:54)= 0 for all integers i ≥ 0, and lim
i→∞
follows from Theorem 3.1.

ni+1
ni

Theorem 4.7. Let f (z) ∈ Z[[z]] be a power series deﬁned by

(4.7)

f (z) =

∞
(cid:89)

n=0

C(z3n
)
D(z3n )

,

with D(z), C(z) ∈ Z[z] such that C(0) = D(0) = 1. Let p be a prime
number, w a positive integer, and b = pw such that C(b3m
) (cid:54)= 0 for
all integers m ≥ 0. If f (z) (mod 3) is not a rational function, then f (b) is
transcendental and its irrationality exponent is equal to 2.
Proof. Over the ﬁnite ﬁeld F3, the power series F (z) = f (z) (mod 3)
satisﬁes the quadratic equation −D(z) + C(z)F (z)2 = 0. Consequently by
Theorem 5.2 (iv) in [BHWY15], the sequence H(F ) is ultimately periodic.
Since F (z) is not a rational function in F3[[z]], there exists an increasing

)D(b3m

18

sequence of positive integers (ni)i≥0 such that Hni(F ) (cid:54)= 0 for all integers
i ≥ 0 and lim
i→∞

= 1. The conclusion follows from Theorem 3.1.

ni+1
ni

Letting C(z) = 1 − z (resp. C(z) = 1 ± z − z2) and D(z) = 1 in
Theorem 4.7, we obtain at once the following corollary. The underlying
Hankel determinants are evaluated in [H15a].

Corollary 4.8. Let p be a prime number, w a positive integer, and b =
pw. Then, the p-adic numbers

(cid:89)

(1 − b3k

) and

(cid:89)

(1 ± b3k

− b2·3k

)

k≥0

k≥0

are transcendental and their irrationality exponents are equal to 2.

The Cantor sequence (vn)n≥0 on {0, 1} is deﬁned as follows:

for all
integers n ≥ 0, we have vn = 1 if and only if the ternary expansion of n
does not contain the digit 1. The Cantor p-adic numbers take the form

fC(b) :=

vnbn,

(cid:88)

n≥0

where p is a prime number, w a positive integer, and b = pw. Recall
also that the Cantor sequence is 3-automatic but not ultimately periodic
(see for example [AS03]), thus all the p-adic Cantor numbers fC(b) are
transcendental. Note ﬁnally that fC(z) = (1 + z2)fC(z3).
Theorem 4.9. Let p be a prime number, w a positive integer, and b = pw.
Then, the irrationality exponent of the Cantor p-adic number fC(b) is
equal to 2.

Proof. Apply Theorem 4.7 with C(z) = 1 + z2 and D(z) = 1.

We give below further concrete examples of transcendental numbers

with irrationality exponent equal to 2.

In [Va15], V¨a¨an¨anen studied the following two power series

L(z) =

∞
(cid:88)

j=0

z2j
i=0 (1 − z2i)

(cid:81)j−1

, M (z) =

∞
(cid:88)

j=0

(−1)jz2j
i=0 (1 − z2i)

(cid:81)j−1

,

which satisfy, respectively, the functional equations

z(z − 1) + (1 − z)L(z) − L(z2) = 0,
z(z − 1) + (1 − z)M (z) + M (z2) = 0.

One can check directly that neither L(z) nor M (z) is rational modulo 2.

19

Theorem 4.10. Let p be a prime number, w a positive integer, and
b = pw. Then, the p-adic numbers L(b) and M (b) are transcendental and
their irrationality exponents are equal to 2.

Proof. It suﬃces to apply Theorem 4.1 (ii).

Fu and Han [FH16] studied the Hankel determinants of the following

power series F5, F11, F13, F17A, and F17B, satisfying the equations

F5(z) = (1 − z − z2 − z3 + z4) F5(z5),
F11(z) = (1 − z − z2 + z3 − z4 + z5 + z6 + z7 + z8 − z9 − z10) F11(z11),
F13(z) = (1 − z − z2 + z3 − z4 − z5 − z6 − z7 − z8

+ z9 − z10 − z11 + z12) F13(z13)

F17A(z) = (1 − z − z2 + z3 − z4 + z5 + z6 + z7 + z8 + z9

+ z10 + z11 − z12 + z13 − z14 − z15 + z16) F17A(z17),

F17B(z) = (1 − z − z2 − z3 + z4 + z5 − z6 + z7 + z8 + z9

− z10 + z11 + z12 − z13 − z14 − z15 + z16) F17B(z17)

and established that they verify the following relations

Hn(F5)/2n−1 ≡ Hn(F11)/2n−1 ≡ Hn(F13)/2n−1 ≡ 1
Hn(F17A)/2n−1 ≡ Hn(F17B)/2n−1 ≡ 1

(mod 2).

(mod 2),

All these power series satisfy the conditions of Theorem 3.1, thus we obtain
the following result.

Theorem 4.11. Let p be a prime number, w a positive integer, and
b = pw. Then, all the p-adic numbers F5(b), F11(b), F13(b), F17A(b),
F17B(b) are transcendental and their irrationality exponents are equal to 2.

Acknowledgment This work started as the ﬁrst author visited Tsinghua
University. He thanks warmly his colleagues for their hospitality. Jia-
Yan YAO would like to thank the National Natural Science Foundation of
China (Grants no. 10990012 and 11371210) for partial ﬁnancial support.
The authors are also grateful to Keijo V¨a¨an¨anen for having informed them
on Matala-Aho’s paper [Mata93]. Finally they would like to thank heartily
the anonymous referee for pertinent comments and valuable suggestions.

References

[AB07] Adamczewski, B.; Bugeaud, Y. — On the complexity of algebraic numbers.
I. Expansions in integer bases, Ann. of Math., 165 (), pp. 547–565.

20

[AR09] Adamczewski, B.; Rivoal, T. — Irrationality measures for some automatic
real numbers, Math. Proc. Cambridge Philos. Soc., 147 (), pp. 659–678.
[Al87] Allouche, J.-P. — Automates ﬁnis en th´eorie des nombres, Exposition. Math.,

5 (), pp. 239–266.

[AS03] Allouche, J.-P.; Shallit, J.. — Automatic sequences. Theory, applications,
generalizations, Cambridge University Press, Cambridge, . xvi+571 pages.
[Ba10] Bacher, R. — Twisting the Stern sequence, arxiv.org/abs/1005.5627, ,

19 pages.

[BG96] Baker, G. A. Jr.; Graves-Morris, P. — Pad´e approximants, Second edition.
Encyclopedia of Mathematics and its Applications, 59. Cambridge University
Press, Cambridge, . xiv+746 pages.

[Be94] Becker, P.-G. — k-regular power series and Mahler-type functional equations,

J. Number Theory, 49 (), pp. 269-286.

[Br80] Brezinski, C. — Pad´e-type approximation and general orthogonal polynomials,
International Series of Numerical Mathematics, 50. Birkh¨auser Verlag, .
250 pages.

[Bu04] Bugeaud, Y. — Approximation by algebraic numbers, Cambridge Tracts in
Mathematics, 160. Cambridge University Press, Cambridge, . xvi+274
pages.

[Bu08] Bugeaud, Y. — Diophantine approximation and Cantor sets, Math. Ann, 341

(), pp. 677–684.

[Bu11] Bugeaud, Y. — On the rational approximation to the Thue-Morse-Mahler num-

bers, Ann. Inst. Fourier (Grenoble), 61 (), pp. 2065–2076.

[Bu12] Bugeaud, Y. — Distribution modulo one and Diophantine approximation, Cam-
bridge Tracts in Mathematics, 193. Cambridge University Press, Cambridge,
. xvi+300 pages.

[BHWY15] Bugeaud, Y.; Han, G.-N.; Wen, Z.-Y.; Yao, J.-Y. — Hankel determinants,
Pad´e approximations, and irrationality exponents, Int. Mat. Res. Not. IMRN,
2016 (), pp. 1467–1496.

[BV13] Bundschuh, P.; V¨a¨an¨anen, K. — Algebraic independence of the generating
functions of Stern’s sequence and of its twist, J. Th´eor. Nombres Bordeaux, 25
(), pp. 43–57.

[Co15] Coons, M. — Addendum to: On the rational approximation of the sum of the

reciprocals of the Fermat numbers, Ramanujan J., 37 (), pp. 109–111.

[Dub14] Dubickas, A. — On the approximation of the Thue–Morse generating sequence,

Bull. Math. Soc. Sci. Math. Roumanie, 57 (), pp. 59–71.

[Fa06] Fatou, P. — S´eries trigonom´etriques et s´eries de Taylor, Acta Math., 30 (),

pp. 335–400.

[FH16] Fu, H.; Han, G.-N. — Computer assisted proof for Apwenian sequences related
to Hankel determinants, ISSAC 2016 Conference, Waterloo, Ontario, Canada,
, 8 pages.

[Gr72] Gros, Luc-Agathon-Louis. — Th´eorie du baguenodier par un clerc de notaire

lyonnais, Imprimerie d’Aim´e Vingtrinier, .

[H15a] Han, G.-N. — Hankel determinant calculus for the Thue-Morse and related

sequences, J. Number Theory, 147 (), pp. 374-395.

[H15b] Han, G.-N. — Hankel continued fraction and its applications,
http://arxiv.org/abs/1406.1593, , 22 pages.

[HKMP13] Hinz, A. M.; Klavˇzar, S.; Milutinovi´c, U.; Petr, C. — The tower of

Hanoi—myths and maths, Birkh¨auser/Springer Basel AG, Basel, .
[Ma29] Mahler, K. — Arithmetische Eigenschaften der L¨osungen einer Klass von Funk-

tionalgleichungen, Math. Ann., 101 (), pp. 342-366.

[Ma30a] Mahler, K. — Arithmetische Eigenschaften einer Klasse transzendental-transzendenter

Funktionen, Math. Z., 32 (), pp. 545–585.

[Ma30b] Mahler, K. — ¨Uber das Verschwinden von Potenzreihen mehrerer Ver¨anderlichen

in speziellen Punktfolgen, Math. Ann., 103 (), pp. 573–587.

[Ma61] Mahler, K. — Lectures on diophantine approximation, Notre Dame University,

21

. xi+188 pages.

[Mata93] Matala-Aho, T. — On Diophantine approximations of the Rogers–Ramanujan

continued fraction, J. Number Theory, 45 (), pp. 215–227.

[MM09] Matala-Aho, T.; Meril¨a V. — On Diophantine approximations of Ramanujan

type q-continued fraction, J. Number Theory, 129 (), pp. 1044–1055.

[Sa63] Salem, R. — Algebraic numbers and Fourier analysis, D. C. Heath and Co.,

Boston, Mass., . x+68 pages.

[St58] Stern, M. A. — ¨Uber eine zahlentheoretische Funktion, J. Reine Angew. Math.,

55 (), pp. 193–220.

[SW88] Sharif, H.; Woodcock, C. F. — Algebraic functions over a ﬁeld of posi-
tive characteristic and Hadamard products, J. London Math. Soc., 37 (),
pp. 395–403.

[Sc06] Schikhof, W. H. — Ultrametric Calculus, Cambridge University Press, .

xii+306 pages.

[Va15] V¨a¨an¨anen, K. — On rational approximations of certain Mahler functions with
a connection to the Thue–Morse sequence, Int. J. Number Theory, 11 (),
pp. 487–493.

[WX06] Wang, T.-Q; Xu, G.-S. — p-adic transcendence measures for the values of
functions satisfying algebraic functional equation of Mahler type, Adv. Math.
(China), 35 (), pp. 463–475.

Yann BUGEAUD, I.R.M.A., Universit´e de Strasbourg et CNRS, 7, rue
Ren´e-Descartes, 67084 Strasbourg, France, bugeaud@math.unistra.fr

Jia-Yan YAO, Department of Mathematics, Tsinghua University, Beijing
100084, China, jyyao@math.tsinghua.edu.cn

22

