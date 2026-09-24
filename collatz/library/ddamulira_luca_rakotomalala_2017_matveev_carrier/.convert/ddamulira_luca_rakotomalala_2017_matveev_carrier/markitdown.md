7
1
0
2

l
u
J

2
2

]
T
N
.
h
t
a
m

[

1
v
9
2
2
7
0
.
7
0
7
1
:
v
i
X
r
a

ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS
AND POWERS OF 2

MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

Abstract. In this paper, we ﬁnd all all integers c having at least two repre-
sentations as a diﬀerence between a Fibonacci number and a power of 2.

1. Introduction

Let

Fn

{

}

n≥0 be the sequence of Fibonacci numbers given by F0 = 0, F1 = 1 and

Fn+2 = Fn+1 + Fn

for all n

0.

≥

Its ﬁrst few terms are

1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, . . .

In 1936 (see [6, 7]), Pillai showed that if a and b are coprime then there exists
c0(a, b) such that if c > c0(a, b) is an integer, then the equation c = ax
by has at
most one positive integer solution (x, y). In the special case (a, b) = (3, 2) which was
studied before Pillai by Herschfeld [3, 4], Pillai conjectured that the only integers
c admitting two representations of the form 3x

2y are given by

−

1 = 3

2 = 32

23,

−

−

5 = 3

−

−

23 = 33

−

13 = 3

−

−

24 = 35

28.

−

This was conﬁrmed by R. J. Stroeker and Tijdeman in 1982 (see [8]). Here we study
a related problem and ﬁnd all positive integers c admitting two representations of
2m for some positive integers n and m. We assume that representa-
the form Fn
(for which F1 = F2) count as one representation just to avoid
tions with n
1, 2
2m, and so we always
trivial “parametric families” such as 1
assume that n

2m = F2 −

2m = F1 −

−
∈ {

}

−
25,

≥

1 = 5

1 = 3

−

−

3 = 5

−
5 = 21

−

−

4 = 3

−
2. Notice the solutions
2(= F5 −
2(= F4 −
4 = 13
−
8(= F8 −

16 = 13

4 = 1

8 = 1

−

−

−

−

22 = F4 −
22 = F2 −
16(= F5 −

21),
21),
23 = F2 −
23),

(1)

−

−

0 = 8

−
11 = 21

8 = 2

−
32 = 5

−

30 = 34

−
85 = 4181

64 = 2

−
4096 = 89

−

23 = F3 −

24 = F7 −
21),
25 = F5 −
26 = F3 −

−
2(= F6 −
−

16(= F8 −
32(= F9 −
−

4(= F19 −

24),
25)
212 = F11 −

22 = F7 −

24),

22).

We prove the following theorem.
Theorem 1. The only integers c having at least two representations of the form
. Furthermore, for each c in the above
30, 85
Fn
}
1

2m are c

0, 1,

3, 5,

∈ {

11,

1,

−

−

−

−

−

2

MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

set, all its representations of the form Fn
in the list (1).

−

2m with integers n

2 and m

≥

≥

1 appear

2. A lower bound for a linear forms in logarithms of algebraic

numbers

In this section, we state a result concerning lower bounds for linear forms in

logarithms of algebraic numbers, which will be used in the proof of our theorem.

Let η be an algebraic number of degree d, whose minimal polynomial over the

integers is

d

g(x) = a0

The logarithmic height of η is deﬁned as

i=1
Y

η(i)).

(x

−

h(η) =

1
d

log

a0|

|

d

+

log max

η(i)

, 1

.

|

}!

{|

i=1
X
Let L be an algebraic number ﬁeld and dL be the degree of the ﬁeld L. Let
η1, η2, . . . , ηl

L not 0 or 1 and d1, . . . , dl be nonzero integers. We put

∈

and put

D = max

, . . . ,

d1|

{|

dl

, 3

,

}

|

|

l

Λ =

i=1
Y

ηdi
i −

1.

Let A1, . . . , Al be positive integers such that
h′(ηj) := max

dLh(ηj ),

Aj

log ηj

≥

{

|

The following result is due to Matveev [5].

Theorem 2. If Λ

= 0 and L

IR, then

, 0.16

|

}

for

j = 1, . . . , l.

log

>

Λ

|

|

−

1.4

·

L(1 + log dL)(1 + log D)A1A2 · · ·

Al.

⊂
30l+3l4.5d2

3. Proof of Theorem 1

Assume that (n, m)

= (n1, m1) are such that
2m1.
2m = Fn1 −
If m = m1, then Fn = Fn1 and since min
n, n1} ≥
{
(n, m) = (n1, m1), which is not the case. Thus, m
m > m1. Since

Fn

−

2, we get that n = n1 = 2, so
= m1, and we may assume that

(2)

Fn

−

Fn1 = 2m

2m1,

−

and the right–hand side is positive, we get that the left–hand side is also positive
and so n > n1. Thus, n

2. We use the Binet formula

≥

Fk =

3 and n1 ≥
βk
αk
−
β
α
−

for all

0,

k

≥

6
6
6
ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2

3

where (α, β) = ((1 + √5)/2, (1
x2

x

−

−

−

1 = 0 of the Fibonacci sequence. It is well-known that
αk−1

αk−2

for all

1.

k

Fk

√5)/2) are the roots of the characteristic equation

≤

≤

≥

In (2) we have

(3)

therefore

αn−4
αn−1

≤

≥

Fn

Fn−2 ≤
Fn > Fn

−

Fn1 = 2m

−
Fn1 = 2m

−

2m1 < 2m,
2m−1,

−
2m1

≥

(4) n

4 < c1m and n

1 > c1(m

1), where

c1 = log 2/ log α = 1.4402 . . . .

−

−

−

If n < 400, then m < 300. We ran a computer program for 2
and 1
n

400
m1 < m < 300 and found only the solutions from list (1). From now, on,

400. By the above inequality (4), we get that n > m. Thus, we get
αn1

n1 < n

βn1

≥

≤

≤

≤

αn
√5 −

(cid:12)
(cid:12)
(cid:12)
(cid:12)

2m

=

(cid:12)
(cid:12)
(cid:12)
(cid:12)

≤

+

βn
√5
(cid:12)
2αn1
(cid:12)
(cid:12)
(cid:12)
√5

−
√5

2m1

−

αn1 + 2
√5

+ 2m1

+ 2m1 < 2 max
{

≤

(cid:12)
(cid:12)
(cid:12)
αn1, 2m1
(cid:12)

.

}

Dividing by 2m we get

−1

(5)

√5

αn2−m

αn1
2m , 2m1−m
where for the last right–most inequality above we used (3) and the fact that 2 < α2.
For the left–hand side above, we use Theorem 2 with the data

αn1−n+6, 2m1−m+1

< max
{

< 2 max

−

(cid:26)

(cid:27)

(cid:12)
(cid:12)
(cid:12)

(cid:12)
(cid:12)
(cid:12)

1

}

,

l = 3, η1 = √5, η2 = α, η3 = 2, d1 =

1, d2 = n, d3 =

m.

−

−

We take L = Q(√5) for which dL = 2. Then we can take A1 = 2h(η1) = log 5,
A2 = 2h(η2) = log α, A3 = 2h(η3) = 2 log 2. We take D = n. We have

Λ = √5
= 0, for if Λ = 0, then α2n

αn2−m
Q, which is false. The left–hand side of (6)

1.

−

−1

∈

22(1 + log 2)(1 + log n)(log 5)(2 log α)(2 log 2).

×

Clearly, Λ
is bounded, by Theorem 2, as
34.5

−
Comparing with (5), we get

306

1.4

log

×

×

>

Λ

|

|

min
{

which gives

(n

n1 −

−

6) log α, (m

m1 −

−

1) log 2

< 1.1

}

×

1012(1 + log n),

−
Now the argument splits into two cases.

−

min
{

(n

n1) log α, (m

m1) log 2

< 1.2

}

×

1012(1 + log n).

Case 1. min
{
In this case, we rewrite (2) as

n1) log α, (m

(n

−

m1) log 2

= (n

}

−

−

n1) log α.

(cid:12)
(cid:12)
(cid:12)
(cid:12)

so

(6)

(αn−n1
√5

−

1)

αn1

−

2m

=

(cid:12)
(cid:12)
(cid:12)
(cid:12)
−

1

(cid:12)
(cid:12)
(cid:12)
(cid:12)

(cid:19)

βn

βn1

−
√5

−

αn1 2−m

1

−

2m1+1,

≤

2m1

< 2m1 + 1

(cid:12)
(cid:12)
(cid:12)
(cid:12)

< 2m1−m−1.

(cid:12)
(cid:12)
(cid:12)
(cid:12)

αn−n1
√5

(cid:18)

(cid:12)
(cid:12)
(cid:12)
(cid:12)

6
2αn1−n+4 < αn1−n+6.

4

MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

Case 2. min
{
In this case, we rewrite (2) as

n1) log α, (m

(n

−

m1) log 2

= (m

}

−

−

m1) log 2.

αn
√5 −

(cid:12)
(cid:12)
(cid:12)
(cid:12)

so
(7)

2m1(2m−m1

βn + αn1
√5

−

=

−

1)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

(cid:12)
(cid:12)
(cid:12)
(cid:12)

1))−1αn2−m1

−

−

1

<

αn1

2m

−

2m1 ≤

(√5(2m−m1
(cid:12)
(cid:12)
(cid:12)

(cid:12)
(cid:12)
(cid:12)

(cid:12)
(cid:12)
(cid:12)
(cid:12)
2αn1
2m ≤

βn1

<

αn1 + 2
√5

< αn1 ,

Inequalities (6) and (7) suggest studying lower bounds for the absolute values of

Λ1 =

αn−n1
√5

1

−

(cid:18)

(cid:19)

αn1 2−m

−

1 and Λ2 = (√5(2m−m1

1))−1αn2−m1

1.

−

−

We apply again Theorem 2. We take in both cases l = 3, η2 = α, η3 = 2. For Λ1,
we have d2 = n1, d3 =
m1. In both cases
−
we take D = n. We take

m, while for Λ2 we have d2 = n, d3 =

−

η1 =

αn−n1
√5

1

,

−

or

η1 = √5(2m−m1

1),

−

according to whether we work with Λ1 or Λ2, respectively. For Λ1 we have d1 = 1
1. In both cases L = Q(√5) for which dL = 2. The
and for Λ2 we have d1 =
minimal polynomial of η1 divides

−

5X 2

−

5Fn−n1 X

1)n−n1 + 1

((

−

−

Ln−n1) or X 2

5(2m−m1

1)2,

−

−

respectively, where
sequence given by L0 = 2, L1 = 1, Lk+2 = Lk+1 + Lk for k
formula of the general term is

k≥0 is the Lucas companion sequence of the Fibonacci
0 for which its Binet

≥

{

}

−
Lk

Lk = αk + βk

for all

0.

k

≥

Thus,

(8)

h(η1)

1
2

≤

log 5 + log

(cid:18)

αn−n1 + 1
√5

(cid:18)

(cid:19)(cid:19)

or

log(√5(2m−m1

1),

−

respectively. In the ﬁrst case,
1
2

h(η1) <

log(2√5αn−n1 ) <

(9)

1
2

(n

−

n1 + 4) log α < 7

×

1011(1 + log n),

and in the second case

h(η1) < log(8

×

2m−m1) = (m

−

So, in both cases, we can take A1 = 2.6
= 0 for i = 1, 2. But Λ1 = 0 means
Λi

×

m1 + 3) log 2 < 1.3

1012(1 + log n).

×

1012(1 + log n). We have to justify that

Conjugating this relation in Q, we get that

(αn−n1

1)αn1 = √5

−

2m.

×

(αn−n1
(10)
−
The absolute value of the left-hand side is at least αn
β
the absolute value of the right–hand side is at most (
|

1)αn1 =

(βn−n1

1)βn1 .
αn1
−
n−n1 + 1)
|
|

−

≥

−

|

αn−2
β

α398, while
n1 < 2, which is

≥

6
ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2

5

a contradiction. As for Λ2, note that Λ2 = 0 implies α2n
We then get that

∈

Q, which is not possible.

log

Λi

>

1.4

|

|

−

306

34.5

×

×

22(1+log 2)(1+log n)(2.6

×

1012(1+log n))2(log 2) log α,

×

for i = 1, 2. Thus,

log

Λi

>

1.7

1024(1 + log n)2

for

i = 1, 2.

|
Comparing these with (6) and (7), we get that

−

×

|

(m

m1−

−

×

1) log 2 < 1.7

1024(1+log n)2,

(n

6) log α < 1.7

1024(1+log n)2,

n1−

−

×

according to whether we are in Case 1 or in Case 2. Thus, in both Case 1 and Case
2, we have

(11)

min

(n

{

−

max

(n

n1) log α, (m
n1) log α, (m

−

m1) log 2
m1) log 2

−
We now ﬁnally rewrite equation (2) as

−

{

< 1.2

< 1.8

×

×

}

}

1012(1 + log n)
1024(1 + log n)2.

(αn−n1
√5

−

1)

αn1

−

2m1(2m−m1

(cid:12)
(cid:12)
(cid:12)
(cid:12)

(cid:12)
(cid:12)
(cid:12)
(cid:12)

(cid:18)

We divide both sides above by 2m
αn−n1
−
√5(2m−m1

−
αn1 2−m1

1)

1

−

(cid:19)

(12)
because αn1
again Theorem 2 with the data

≥

=

−

1)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

(cid:12)
(cid:12)
2m1 getting
(cid:12)
(cid:12)

1

−

(cid:12)
(cid:12)
(cid:12)
(cid:12)

<

≤

(cid:12)
(cid:12)
(cid:12)
(cid:12)

βn

βn1

−
√5

n1 =

<

β

|

|

1
αn1 .

1
αn1 (2m
−
2α4−n−n1

2m1) ≤
α4−n,

≤

2
αn1 2m

α2 > 2. To ﬁnd a lower-bound on the left–hand side above, we use

, η2 = α, η3 = 2, d1 = 1, d2 = n1, d3 =

m1, D = n.

−

1)

We have L = Q(√5) with dL = 2. Using that h(x/y)
nonzero algebraic numbers x and y, we have

h(x) + h(y) for any two

≤

+ h(2m−m1 + 1) < log(2√5αn−n1 ) + log(2m−m1 + 1)

l = 3, η1 =

αn−n1
−
√5(2m−m1

1

−

αn−n1
√5

1

−

(cid:19)

h(η1)

≤

h

(cid:18)
(n

≤

−

n1) log α + (m

m1) log 2 + log(2√5) + 1 < 2

1024(1 + log n)2,

−

×

where in the above chain of inequalities we used the arguments from (8) and (9)
1024(1 + log n)2 and certainly
as well as the bound (11). So, we can take A1 = 4
A2 = log α and A3 = 2 log 2. We need to show that if we put
(αn−n1
√5
= 0. But Λ3 = 0 leads to

2m1(2m−m1

Λ3 =

αn1

1),

1)

×

−

−

−

(αn−n1

1)αn1 = √5(2m
which upon conjugation in L leads to (10), which we have seen that it is impossible.
Thus, Λ3 6
>
Λ3|
log
|

1024(1+log n)2)2(log 2) log α,

22(1+log 2)(1+log n)(4

= 0. Theorem 2 gives

2m1),

34.5

306

1.4

×

×

×

−

−

−

×
which together with (12) gives

then Λ3 6

(n

−

3) log α < 3

×

1036(1 + log n)3,

6

MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

leading to n < 7

1042.

×

Now we need to reduce the bound. To do so, we make use several times of the
following result, which is a slight variation of a result due to Dujella and Peth˝o
which itself is a generalization of a result of Baker and Davenport [1]. For a real
for the distance from x to the
: n
number x, we put
nearest integer.

= min

ZZ

{|

−

∈

n

x

x

||

||

}

|

Lemma 3. Let M be a positive integer, let p/q be a convergent of the continued
fraction of the irrational τ such that q > 6M , and let A, B, µ be some real numbers
. If ε > 0, then there is no solution
M
with A > 0 and B > 1. Let ε :=
to the inequality

|| −

µq

τ q

||

||

||
n + µ < AB−k,

in positive integers m, n and k with

0 < mτ

−

m

≤

M

and

log(Aq/ε)
log B

.

k

≥

We return ﬁrst to (5) and put

Assume that min
20 and we go to (5). This is not a very
restrictive assumption since, as we shall see immediately, if this condition fails then
we do the following:

n1, m

−

−

n

{

Γ = n log α

m log 2

−

log √5.

−
m1} ≥

20, we go to (6);
m1 ≥
m1 < 20, we go to (7);

m1 < 20, we go to (12).

−

(i) if n
(ii) if n
(iii) if both n

−
−

In (5), since
holds for all x

Γ

|
Assume Γ > 0. Then

|

−
−

n1 < 20 but m
20 but m
n1 ≥
n1 < 20 and m
−
eΓ
|
(
∈
−
< 2 max
{

−
|
1/2, 1/2), we get that
αn1−n+6, 2m−m1+1

=

Λ

1

|

|

max
{

} ≤

αn1−n+8, 2m1−m+2

.

}

< 1/4, we get that

< 1/2. Since

Γ

|

|

x
|

|

< 2

ex

|

1

|

−

0 < n

log α
log 2

m +

−

log(1/√5)
log 2

< max

(cid:26)

α8
(log 2)αn−n1 ,

4
(log 2)2m−m1

.

(cid:27)

(cid:18)
We apply Lemma 3 with

(cid:19)

τ =

log α
log 2

, µ =

log(1/√5)
log 2

,

(A, B) = (68, α) or

(6, 2).

1042. We take

We let τ = [a0, a1, a2, . . .] = [0, 1, 2, 3, 1, 2, 3, 2, 4, . . .] be the continued fraction of τ .
We take M = 7
p
p149
q
q149
where q > 1074 > 6M . We have ε > 0.09, therefore either

108871285052861946543251595260369738218462010383323482629611084407107090003

75583009274523299909961213530369339183941874844471761873846700783141852920

×

=

=

log(68q/0.09)
log α

n

−

n1 ≤
Thus we have that either n
obtained when Γ < 0.

< 369 or m

n1 ≤

−

368 or m

−

log(6q/0.09)
log 2

< 253.

252. A similar conclusion is

m1

−
m1 ≤

ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2

7

In case n

put

n1 ≤

−

368, we go to (6). There, we assume that m

m1 ≥

−

20. We

Γ1 = n1 log α

−

m log 2 + log

αn−n1
√5

1

−

.

(cid:19)

(cid:18)

<

Γ1|

|

4
2m−m1 .

Then (6) implies that

Assume Γ1 > 0. Then

0 < n1

log α
log 2

(cid:18)

(cid:19)

m +

−

log((αn−n1

−
log 2

1)/√5)

<

4
(log 2)2m−m1 <

6
2m−m1 .

We keep the same τ, M, q, (A, B) = (6, 2) and put

µk =

log((αk

1)/√5)

−
log 2

,

k = 1, 2, . . . , 368.

We have problems at k
. We discard these values and we will treat them
later. For the remaining values of k, we get ε > 0.001. Hence, by Lemma 3, we get

4, 12

∈ {

}

n1 ≤

Thus, n
n1 ∈ {
−
conclusion is reached if Γ1 < 0 with the same two exceptions for n
The reason we have a problem at k

368 implies m

m1 ≤

4, 8

−

−

4, 12

. A similar
}
.
n1 ∈ {

4, 12

}

−

m

−

m1 <

log(6q/0.001)
log 2
258, unless n

< 259.

∈ {

= α2

and

1

α4

−
√5

is because
}
α12

1

−
√5

= 23α6.

So,

Γ1 = (n1 + 2)τ

−
Thus we get that

m,

or

(n1 + 6)τ

(m

−

−

3) when k = 4, 12,

respectively.

Assume m

(cid:12)
(cid:12)
(cid:12)
(cid:12)

τ

−

m
n1 + 2

<

4
2m−m1(n1 + 2)

or

−

m1 > 150. Then 2m−m1 > 8
4
2m−m1(n1 + 2)

1
2(n1 + 2)2

×
and

<

(cid:12)
(cid:12)
(cid:12)
(cid:12)

(cid:12)
(cid:12)
(8
(cid:12)
(cid:12)

τ

<

−

m
3
−
n1 + 6
1042) > 8
4
2m−m1(n1 + 6)

(cid:12)
(cid:12)
(cid:12)
(cid:12)

×

×

4
2m−m1(n1 + 6)
(n1 + 6), therefore

.

<

1
2(n1 + 6)2 .

By a criterion of Legendre, it follows that m/(n1 + 2) or (m + 3)/(n1 + 6) are
convergents of τ , respectively. So, say one of m/(n1 + 2) or m/(n1 + 6) is of the
1042 > n1 + 6.
form pk/qk for some k = 0, 1, 2, . . . , 99. Here we use that q99 > 8
Then

×

1
(ak + 2)q2
k
= 134, we get that

−

<

τ

(cid:12)
(cid:12)
(cid:12)
(cid:12)

.

pk
qk (cid:12)
(cid:12)
(cid:12)
(cid:12)

and qk divides one of

n1 + 2, n1 + 6

.

}

{

2m−m1
×
151. Hence, even in the case n

136(n1 + 6) < 4

×

≤

4

136

1042
8
×
×
4, 12
n1 ∈ {

}

−

, we still keep the

Since max

ak : k = 0, . . . , 99
{
1
136q2
k

4
2m−m1qk

<

}

Thus

m1 ≤
giving m
conclusion that m

−

m1 ≤

−

258.

8

MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

Now let us assume that m

We assume that n

20. Then

Γ2 = n log α
n1 ≥

−

−

252. Then we go to (7). We write

m1 ≤
−
m1 log 2 + log(1/(√5(2m−m1

1))).

−

<

Γ2|

|

2α6
αn−n1 .

Assuming Γ2 > 0, we get

0 < n

2α6
(log 2)αn−n1 <
We apply again Lemma 3 with the same τ, q, M , (A, B) = (52, α) and

log(1/(√5(2m−m1

log α
log 2

m1 +

log 2

1)))

−

−

<

(cid:18)

(cid:19)

52
αn−n1 .

µk =

log(1/(√5(2k

log 2

1))

−

for k = 1, 2, . . . , 252.

We get ε > 0.0005, therefore

n1 <

n

−

log(52q/0.0005)
log α

< 379.

A similar conclusion is reached when Γ2 < 0. To conclude, we ﬁrst got that either
258, and if
n
m
n1 < 380 and
m

252. If n
378. In conclusion, we always have n

n1 ≤
m1 ≤
m1 < 260.

368 or m
−
252, then n

m1 ≤
n1 ≤
−

m1 ≤
−

368, then m

n1 ≤

−
−
−
Finally we go to (12). We put

−

−

Since n

≥

Γ3 = n1 log α

−

m1 log 2 + log

400, (12) tells us that

αn−n1
−
√5(2m−m1

1

−

.

1)

(cid:19)

(cid:18)

<

Γ

|

|

2
αn−3 =

2α3
αn .

Assume that Γ3 > 0. Then

0 < n1

log α
log 2

(cid:18)

−

(cid:19)
n1, m

log((αk

m1 +

−

1)/√5(2ℓ
log 2

1))

−

<

2α3
(log 2)αn <

13
αn

m1). We apply again Lemma 3 with the same τ, M, q,

−

where (k, l) := (n
−
(A, B) = (13, α) and

µk,l =

log((αk

−

1)/√5(2ℓ
log 2

1))

−

for 1

k

≤

≤

379, 1

l

≤

≤

259.

We have a problem at (k, l) = (4, 1), (12, 1) (as for the case of (6)) and additionally
for (k, l) = (8, 2) since

−
We discard the cases (k, l) = (4, 1), (12, 1), (8, 2) for the time being. For the
remaining ones, we get ε > 7

10−6, so we get

1

α8
−
√5(22

1)

= α4.

×
log(13q/(7

×
log α

n

≤

10−6))

< 385.

A similar conclusion is reached when Γ3 < 0. Hence n < 400. Now we look at the
cases (k, l) = (4, 1), (12, 1), (8, 2). The cases (k, l) = (4, 1), (12, 1) can be treated

ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2

9

as we did before when we showed that n
case when (k, l) = (8, 2) can be dealt with similarly as well. Namely, it gives

368 implies m

m1 ≤

n1 ≤

−

−

258. The

Hence

(13)

|

τ

(n1 + 4)τ

m1|

−

<

13
αn .

<

13
(n1 + 4)αn .

−

m1
n1 + 4
(8

(cid:12)
(cid:12)
(cid:12)
×
(cid:12)

(cid:12)
(cid:12)
1042) > 2
(cid:12)
(cid:12)

≥

400, then αn > 2

Since n
13(n1 + 4), which shows that the
right–hand side of inequality (13) is at most 2/(n1 + 4)2. By Legendre’s criterion,
m/(n1 + 4) = pk/qk for some k = 0, 1, . . . , 99. We then get by an argument similar
to a previous one that

13

×

×

×

(8
220. So, the conclusion is that n < 400 holds also in the case of the pair

giving n
(k, l) = (8, 2). However, this contradicts our working assumption that n

136

13

≤

≤

×

×

×

1042)

αn

400.

≥

⊓⊔

Theorem 1 is therefore proved.

Acknowledgements

We thank the referee for comments which improved the quality of this paper. We
also thank J. J. Bravo for spotting a computational oversight in a previous version
of this paper.

References
[1] A. Baker and H. Davenport,“The equations 3x2 − 2 = y2 and 8x2 − 7 = z2”, Quart.J of

Math. Ser.(2) 20 (1969), 129–137.

[2] A. Dujella and A. Peth˝o, “A generalization of a theorem of Baker and Davenport”, Quart.

J. Math. Oxford Ser. (2) 49 (1998), 291–306.

[3] A. Herschfeld, “The equation 2x − 3y = d”, Bull. Amer. Math. Soc. 41 (1935), 631.
[4] A. Herschfeld, “The equation 2x − 3y = d”, Bull. Amer. Math. Soc. 42 (1936), 231–234.
[5] E. M. Matveev, “An explicit lower bound for a homogeneous rational linear form in the
logarithms of algebraic numbers II”, Izv. Ross. Akad. Nauk Ser. Mat. 64 (2000), 125–180;
translation in Izv. Math. 64 (2000), 1217–1269.

[6] S. S. Pillai, “ On ax − by = c”, J. Indian math. Soc. (N.S.) 2 (1936), 119–122.
[7] S. S. Pillai, “A correction to the paper On ax − by = c”, J. Indian math. Soc. 2 (1937), 215.
[8] R. J. Stroeker and R. Tijdeman, “Diophantine equations”, in Computational methods in
number theory, Part II, vol. 155 of Math. Centre Tracts, Math. Centrum, Amsterdam, 1982,
321369.

AIMS Ghana (Biriwa), P.O. Box DL 676, Adisadel, Cape Coast, Central Region,

Ghana,

E-mail address: mahadi@aims.edu.gh, mihaja@aims.edu.gh

School of Mathematics, University of the Witwatersrand, Private Bag 3, Wits 2050,

Johannesburg, South Africa,

E-mail address: Florian.Luca@wits.ac.za

