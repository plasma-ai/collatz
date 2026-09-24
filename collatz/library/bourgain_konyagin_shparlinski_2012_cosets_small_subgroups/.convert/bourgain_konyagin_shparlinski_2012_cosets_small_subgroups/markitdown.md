1
1
0
2

r
a

M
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
7
6
5
0
.
3
0
1
1
:
v
i
X
r
a

DISTRIBUTION OF ELEMENTS OF COSETS OF
SMALL SUBGROUPS AND APPLICATIONS

JEAN BOURGAIN, SERGEI KONYAGIN, AND IGOR SHPARLINSKI

Abstract. We obtain a series of estimates on the number of small
integers and small order Farey fractions which belong to a given
coset of a subgroup of order t of the group of units of the residue
ring modulo a prime p, in the case when t is small compared to
p. We give two applications of these results: to the simultaneous
distribution of two high degree monomials xk1 and xk2 modulo p
and to a question of J. Holden and P. Moree on ﬁxed points of the
discrete logarithm.

1. Introduction

1.1. Estimates for the number of elements of small height in
a coset of a small subgroup. We ﬁx a prime number p > 2. By Fp
we denote the ﬁeld of residues modulo p. For any element x
Fp we
deﬁne its integer height

∈

x
|

|

= min

a
|

{|

: a

∈

Z, a

≡

x (mod p)

}

and its rational height

= min

max(

, b) : a

k

∈
{
Note that by pigeonhole principle,

|

x
k

a
|

Z, b

∈

N, a

≡

bx (mod p)

.

}

x

p/2,

x

| ≤

|
p/2 then the numbers a

k ≤

k

√p.

| ≤
bx (mod p) are uniquely deﬁned. Also, the rational

∈

∈

|

Z, b

N with

a

Moreover, if
x
k

x
k

≤ k

, b

x
k
, a

k ≤
≡

p
k
height is deﬁned for a rational number x as

x
a
= min
max(
{
k
k
|
As usual, we use F∗
p = Fp \ {

|

0

}

, b) : a

Z, b

∈

N, x = a/b
}

.

∈

to denote the multiplicative group of

Fp.

Date: May 21, 2018.
2000 Mathematics Subject Classiﬁcation. Primary 11A15; Secondary 11L07,

11N25.

Key words and phrases. congruence, multiplicative group of residues, smooth

number, discrete logarithm.

1

2

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

If t
For a

|
∈

1 then there is a unique multiplicative subgroup G

p
Fp we denote

−

F∗
p.

⊆

aG =

ag : g

{

G

.

}

∈

Our aim is to estimate the cardinality of the sets

U(k, t, a) =

x : x

{

aG,

x

| ≤

|

k

,

}

∈

V (k, t, a) =

x : x

{

aG,

x

k ≤

k

k

.

}

∈

≍

≍

≍

log t

These quantities are important for estimates of exponential sums in
Fp and for analysis of distribution of cosets of G in Fp. Estimates for
#U(k, t, a) and for #V (k, t, a) have been obtained in [17] and [5] where
the case of “large” t and k, that is, for log k
log p (where
B means that A = O(B) and B = O(A)) has been studied. In
A
this paper our main interest is related to the case of small G (log t =
o(log p); in particular, log t
It is proved in [3] that in
a very general situation with rather small t and rather large k we
p0.1) the problem is
have #U(k, t, a) = o(t). For smaller k (say, k
easier. In this paper we prove some explicit estimates of #U(k, t, a)
and for #V (k, t, a) for such k and small G and apply these results to
the problem of simultaneous distribution of two powers in Fp (see [1]).
If both parameters t and k are very small we establish some upper
bounds for #U(k, t, a) and for #V (k, t, a), usually much better than
the trivial estimates

log log p).

≍

≤

#U(k, t, a)

min

2k, t
}

{

≤

and

#V (k, t, a)

min

2k2, t
}

.

{

≤

These results are applied to estimation of ﬁxed points of the discrete
logarithms.

We also noted that in the case when k and t are of about the same
size one can estimate #U(k, t, a) by using the results and techniques
of [7], based on [4, Theorem 1.1] that gives an explicit version of the
sum-product theorem and of [8] which is based on estimates of [9] on
the number of divisors in a short interval of an integer n

To formulate our results, we need some notation.
Let x, y > 0. A positive integer n is called y-smooth if it is composed
of prime numbers up to y. The Ψ(x, y) function is deﬁned as the
number of y-smooth positive integers that are up to x.

As usual, we use (a, b) to denote the greatest common divisor of

integers a and b (with a2 + b2 > 0).

Finally, we also use pk to denote the kth prime.

ELEMENTS OF COSETS OF SMALL SUBGROUPS

3

We ﬁx a prime number p > 2. For any positive integer 1 < k < p/2

we deﬁne the quantity

(1.1)

r0(k) =

log(p/2)
log k

(cid:23)

(cid:22)

Furthermore, let t

∈

N be another parameter, then we deﬁne

r0(k) + s
s

≤

.

t
(cid:27)

(1.2)

s0(k, t) = max

s :

(cid:18)
We observe that r0(k) decreases and s0(k, t) increases as k and t

(cid:26)

(cid:19)

increase.

Theorem 1. For any a

#
where s = s0(k, t).

{|

x
|

F∗

p we have
U(k, t, a)

∈
: x

∈

Ψ(k, ps+1)

} ≤

Theorem 2. Let a

x
|
where s = s0(k, t).

#

{|

∈
: x

U(k, t, a)

F∗
p and x0 ∈
U(k, t, a), (x, x0) = 1
∈

Ψ(k, ps)

} ≤

If the coset is G itself then we can take x0 = 1. Thus, we have the

following estimate for the number of small elements in a subgroup.

Corollary 3. We have

where s = s0(k, t).

#

x
|

: x

∈

U(k, t, 1)

} ≤

Ψ(k, ps)

{|

U(k, t, a) and 1

Remark 1. If we are interested in counting the number of x such that
x
k then sometimes it is possible to estimate
this number slightly better than in Theorem 1 by replacing r0(k) in the
deﬁnition of s0(k, t) with

≤

≤

∈

x

A similar improvement can be made for Theorem 2 as well.

r0(k) =

log p
log k

.

(cid:23)

(cid:22)

e

To study elements of small rational height in cosets of subgroups, we

also deﬁne

If r1(k)

≥

1 (that is, k

≤

r1(k) =

log(p/2)
r0(k)/2
2 log k
⌊
(p/2)1/2) we also deﬁne

=

(cid:22)

⌋

.

(cid:23)

s1(k, t) = max

s :

(cid:26)

r1(k) + s
s

(cid:18)

.

t
(cid:27)

≤

(cid:19)

4

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

Next, we denote for s

N

∈
˜Φ(k, s) =

s

(cid:19)
Also, we consider that ˜Φ(k, 0) = 1.

i=0 (cid:18)
X

s
i

Ψ(k, pi)Ψ(k, ps−i).

Theorem 4. For any a

F∗

p we have

∈
: x

V (k, t, a)

∈

} ≤

˜Φ(k, s + 1)

#

{|

x
|

where s = s1(k, t).

Theorem 5. We have

#

{|

x
|

: x

∈

V (k, t, 1)

} ≤

˜Φ(k, s)

where s = s1(k, t).

≫

Theorems 1–5 can be useful only for very small k. For example, if
pδ with a ﬁxed δ > 0 then the estimates given by these theo-
k
rems are trivial. However, using ideas of their proofs we can estimate
#V (k, t, a) non-trivially for very small subgroups G and and not too
pδ then the
small k. In particular, if δ
following theorem is nontrivial for a certain range of t. Denote

(0, 1/10) is ﬁxed and k

≍

∈

r2(k) =

(cid:22)

log(p/2)
8 log k −

1
4

.

(cid:23)
p we have

F∗

Theorem 6. Let s

N. For any a

∈

∈

#V (k, t, a)

≤

max

2 ˜Φ(k2, s

1),

−

r + s
s

(cid:18)

(cid:19)

−1

t
!

where r = r2(k).

We also have:

Theorem 7. Let s

N. We have

∈

#V (k, t, 1)

≤

max

2 ˜Φ(k, s

1),

−

r + s
s

(cid:18)

(cid:19)

−1

t
!

where r = r2(k).

We do not prove analogs of Theorem 6 and 7 for integer heights.
However, notice that some estimates for #U(k, t, a) can be deduced
using the trivial inequality #U(k, t, a)

#V (k, t, a).

≤

ELEMENTS OF COSETS OF SMALL SUBGROUPS

5

1.2. On solutions of systems of congruences. A general problem
is to estimate , for given r, ai, ki, li (i = 1, . . . , r), the number of
solutions of a system of congruences

(1.3)

in the box

(1.4)

aixki

≡

li + yi

(mod p)

(x, y1, . . . , yr)

∗

Fp

∈

×

For integers 1

(1.5)

and

≤

k1 < . . . < kr < p
1) < p1−ε,
(ki, p

−

−

r

[1, Ni].

i=1
Y

1

r,

i

≤

≤

1 which satisfy the conditions

(1.6)

−
J. Bourgain [2] has established the following result.

≤

1) < p1−ε,

1

j < i

(ki −

kj, p

r,

≤

Lemma 8. Given r
r and ε, such that for a suﬃciently large prime p and 1
kr < p
bound holds

N and ε > 0, there is δ > 0 depending only on
k1 < . . . <
r
0
the

1 satisfying (1.5) and (1.6), for (a1, . . . , ar)

≤
Fp

\ {

−

∈

∈

}

(cid:19)
(cid:1)

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

2πi
p

a1xk1 + . . . + arxkr

exp

(cid:18)

< p1−δ.

max
(a1,...,ar)∈Fp

r\{0} (cid:12)
(cid:12)
Xx∈Fp
(cid:12)
(cid:12)
(cid:12)
(cid:12)

(cid:0)
Remark 2. The condition (1.6) is essential, as for instance the example
x

−
Using standard arguments, one can deduce from Lemma 8 the fol-

x(p+1)/2 shows.

lowing.

∈

Corollary 9. Given r
N and ε > 0, there are δ > 0 and C, depending
only on r and ε, with the following property. If p > C is a prime and
1 satisfy (1.5) and (1.6) then for (a1, . . . , ar)
k1 < . . . < kr < p
1
∈
−
p, the
Fp, and N1, . . . , Nr ∈
, l1, . . . , lr ∈
Fp
number N of solutions of the system of congruences (1.3) satisﬁes the
inequalities

N, N1, . . . , Nr ≤

\ {

≤
r

0

}

−
In particular, we have nontrivial solutions if

|

|

N

N1 · · ·

Nr/pr−1

< p1−δ.

N1 . . . Nr > pr−δ.
In [1, Theorem 17] the existence of solutions is proved under weaker
kj, namely

restrictions on diﬀerences ki −
1) <

kj, p

(ki −

−

p
B

(1

≤

j < i

r)

≤

6

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

instead of (1.6), where B depends only on r and ε, which however are
not enough for getting an upper estimate on the number of solutions
of the same order N1 · · ·
Furthermore, the estimates for the number of solutions of two con-
gruences are given in [1, Theorem 19] in a more precise form under the
conditions

Nr/pr−1.

(1.7) (ki, p

−

1) < p1−ε

(i = 1, 2)

and

(k1−

k2, p

−

1) <

p

1

.

−
2

More precisely, for

(1.8)

we deﬁne

a1, a2 ∈

F∗
p,

l1, l2 ∈

Fp, N1, N2 ∈

N,

I =

F∗

p :

x

∈

(cid:26)

(n1, n2)
∃
ajxkj

≡

[1, N1]

[1, N2],

∈
lj + nj

×
(mod p) (j = 1, 2)

.

(cid:27)

Then by [1, Theorem 19], for every ε > 0 there is η > 0, such that the
following holds. If k1, k2 satisfy (1.7) then for 1
p and any
δ

N1, N2 ≤

(0, η) we have

≤

∈

(1.9) #I

≥

N1N2

p −

Cp1−δ

max

1

−

(cid:19) (cid:18)

2(k1 −
p

k2, p
1

−

(cid:18)

1)

−

, 5δ

,

(cid:19)(cid:19)

(cid:18)

where C > 0 is an absolute constant.

Remark 3. The estimate is nontrivial if δ < 1/5 and N1N2 > Cp2−δ.

Thus, the bound (1.9) gives a nontrivial estimate for the number of
1) is

solutions under very weak assumptions on k1 −
−
essentially smaller than p then we can get a better lower estimate.

k2. If (k1 −

k2, p

Theorem 10. There exists an absolute constant C > 0, and for every
ε > 0 there is η > 0, such that the following holds. If ∆
N, k1, k2,
η, satisfy (1.7) as well as

∈

1

N1, N2 ≤

≤

p, ∆

pη,

≤

N1N2

≥

(cid:18)

p −

Cp∆−1

1
(cid:19) (cid:18)

−

t−1 max
a∈Fp

∗ #V (∆, t, a)

,

(cid:19)

then

(1.10)

#I

where

t =

p
1
−
k2, p
(k1 −

−

,

1)

Using Theorem 10 and Theorem 6 one can estimate the number of
solutions of a system of two congruences from below. We give some
related examples.

ELEMENTS OF COSETS OF SMALL SUBGROUPS

7

1.3. Fixed points of the discrete logarithms. We consider some
exponential congruences which are related to studying ﬁxed points of
the discrete logarithms in ﬁnite ﬁelds, see [6, 10, 14, 15, 16, 21]. For a
prime p we denote by F (p) the number of solutions of the congruence

(1.11)

gh

≡

h (mod p),

1

g, h

1,

p

−

≤

≤

with arbitrary integers g and h. J. Holden and P. Moree [16] have
conjectured that

(1.12)

F (p) = (1 + o(1))p.

It has been shown in [5] that F (p) = p + O(p4/5+ε) for a set of primes
of relative density 1.

It is noted in [5, Bound (33)] that

where τ (n) is the number of divisors of n

F (p)

(p

−

≤

1)τ (p

1),

N. Therefore

−

∈

(1.13)

F (p)

≤

p exp

(cid:18)

(log 2 + o(1)) log p
log log p

.

(cid:19)

We note that in (1.13) and everywhere else in the paper, the argument
of iterated logarithms is always assumed to be large enough so that the
function is well-deﬁned.

Towards the conjecture (1.12), here we prove the following upper

estimate for F (p).

Theorem 11. We have

F (p) = O(p).

We remark that though obtaining an asymptotic formula for F (p)
seems to be diﬃcult, rather elementary arguments imply the lower
bound

(1.14)

F (p)

≥

p + O(p3/4+o(1)).

It is likely that the arguments of [5] can be used to get a better remain-
der term in (1.14); we do not try to optimise it in this paper.

1.4. Notation. We recall that U = O(V ), U
≪
equivalent to the statement that the inequality
some constant c > 0. Sometimes we write U = Oλ(V ), U
V
certain parameter λ. We also write U

U are all
≫
c V holds with
≪λ V and
≫λ U to emphasise that the implied constant may depend on a

V and V
U

V if U

| ≤

U.

V

|

≍

≪

≪

Y =

0 xu1
xu0
where r = r0(k).
For any y

{

∈

8

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

2. Distribution of Elements of Cosets of Small

Subgroups

2.1. Proof of Theorem 1. Take a maximal possible set

x0, x1, . . . , xℓ} ⊆
of multiplicatively independent elements of U(k, t, a). We claim that

Z

{

(2.1)

Indeed, let

s.

ℓ

≤

1 . . . xuℓ

ℓ ∈

Z : u0, . . . , uℓ ≥

0, u0 + . . . + uℓ = r

}

Y the exponents u0, . . . , uℓ are uniquely deﬁned due to

multiplicative independence of x0, . . . , xℓ. Therefore,

(2.2)

#Y =

r + ℓ
ℓ

.
(cid:19)

(cid:18)

Y we have

| ≤
Z are diﬀerent as elements of Fp as well. Finally, Y

kr < p/2. Thus, diﬀerent elements
aℓ+1G.
t. Comparing this inequality with (2.2) and recalling the

Next, for any y
of y
∈
Hence, #Y
deﬁnition (1.2) of s0(k, t) we get (2.1).

⊆

≤

∈

y

|

Take the largest possible n so that pn ≤
A = (αi,j)1≤j≤n
0≤i≤ℓ

k and deﬁne the matrix

of exponents in the prime number factoizations

=

xi|

|

n

pαi,j
j

,

j=1
Y

0

i

≤

≤

ℓ.

x =

±

pαj
j ∈

U(k, t, a)

n

j=1
Y

By the choice of x0, . . . , xs, the matrix A is of full rank ℓ + 1 and for
any element

the vector (α1, . . . , αn) is a linear combination of rows of the matrix
A with rational coeﬃcients. We take a non-singular (ℓ + 1)
(ℓ + 1)
submatrix B of A. Let the columns of B correspond to prime numbers
q1 < . . . < qℓ+1.
For any x

U(k, t, a) we deﬁne b(x) = (β1, . . . , βℓ+1) by

×

∈
qβj
j

x

and

|
We denote the rows of B by

qβj+1
j

∤ x,

1

j

≤

≤

ℓ + 1.

bi = (βi,1, . . . , βi,ℓ+1),

0

i

≤

≤

ℓ.

ELEMENTS OF COSETS OF SMALL SUBGROUPS

9

So,

We see that bi = b(xi).

B = (βi,j)1≤j≤ℓ+1

0≤i≤ℓ

.

We claim that diﬀerent elements

U(k, t, a) deﬁne diﬀer-
|
ent vectors b(x). Indeed, the vector b(x) determines rational numbers
u0, . . . , uℓ so that

with x

x
|

∈

Then

ℓ

b(x) =

uibi.

i=0
X

ℓ

i=0
Y
is also uniquely determined by b(x).

=

x
|

|

ui

xi|

|

It suﬃces to estimate the number of possible vectors b(x) with x

U(k, t, a). We note that

s+1

s+1

∈

pβj(x)
j

≤

j=1
Y
We now see that diﬀerent elements
ent pℓ+1-smooth numbers, thus

j=1
Y

qβj(x)
j

x

| ≤

k

≤ |

with x

x
|

|

∈

U(k, t, a) deﬁne diﬀer-

#U(k, t, a)

Using (2.1) completes the proof.

Ψ(k, pℓ+1).

≤

2.2. Proof of Theorem 2. Now we take a maximal possible set
x1, . . . , xℓ} ⊆
of multiplicatively independent elements of U(k, t, a) with (x0, xj) = 1
for j = 1, . . . , ℓ. The inequality (2.1) can be proved in a similar way. If
y = xu0
u0 is determined as the largest
dividing y. The exponents u1, . . . , uℓ are uniquely deﬁned
power of
due to multiplicative independence of x1, . . . , xℓ and the equality

0 xu1
1 . . . xus
s
x0|

then the number

x0|

Z

{

|

|

The matrix

1 . . . xuℓ
xu1

ℓ =

yx−u0
0

±

.

A = (αi,j)1≤j≤n
1≤i≤ℓ

is deﬁned by the equalities
xi|

|

=

pαi,j
j

,

1

i

≤

≤

ℓ.

j
Y

The rest of the proof is the same as in Theorem 1.

10

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

2.3. Proof of Theorem 4. Similarly to the proof of Theorem 1 we
take a maximal possible set

x0, x1, . . . , xℓ} ∈
of multiplicatively independent elements of V (k, t, a). Now we have to
verify that

Q

{

(2.3)

To do so, we deﬁne

s = s1(k, t).

ℓ

≤

1 . . . xuℓ

0 xu1
xu0
{

Y =

ℓ ∈

Q : u0, . . . , uℓ ≥
where r = r1(k). The proof of (2.3) follows the proof of (2.1). The
distinction is that now for any y
p/2, and
∈
thus diﬀerent rational values of y with this condition get reduced to
diﬀerent elements of Fp.

0, u0 + . . . + us = r

Y we have

kr <

k ≤

p

}

k

y

We also choose prime numbers q1 < . . . < qℓ+1 as in the proof of
Theorem 1. Now we have to estimate the number of rational numbers
of the form

Denote

m =

s+1

j=1
Y

qβj
j ∈

Q :

m

k ≤

k

k.

J+ =

j : βj ≥

{

0

}

, m+ =

J− =

{

j : βj < 0

, m− =

}

qβj
j ∈

N,

Yj∈J+

q−βj
j

N.

∈

j∈J+
Y

k, m− ≤

So, m = m+/m−, m+ ≤
1, . . . , ℓ + 1. As J+ and J− have been chosen, there
ways to select J+ ⊆
(cid:1)
are at most Ψ(k, pi) possible values for m+ and at most Ψ(k, pℓ−i+1)
possible values for m−. Combining these estimates we complete the
proof.

k. For a ﬁxed i = #J+ there are

(cid:0)

ℓ+1
i

2.4. Proof of Theorem 5. We follow the proof of Theorem 4. Now we
x1, . . . , xs}
take a maximal possible set
of multiplicatively independent
elements of V (k, t, 1) and deﬁne
1 . . . xuℓ
xu1

Q : u1, . . . , uℓ ≥
2.5. Proof of Theorems 6 and 7. We prove Theorems 6 and 7 si-
multaneously.

0, u1 + . . . + uℓ ≤

ℓ ∈

Y =

{

{

}

r

.

We take a maximal possible set

of multiplicatively inde-

pendent elements of V (k, t, 1). We consider separately two cases.

x1, . . . , xℓ}

{

ELEMENTS OF COSETS OF SMALL SUBGROUPS

11

∈

=

and ﬁx y0 ∈
V (k, t, a) we have y = xy0 for some x
∈
2 ˜Φ(k2, s

Case of ℓ < s. Assume that V (k, t, a)
V (k, t, a). Then
V (k2, t, 1). By
for any y
the arguments from the proof of Theorem 6 the number of elements
x satisfying these conditions is at most 2 ˜Φ(k2, ℓ)
1) as
desired for Theorem 6. If a = 1 we take y0 = 1 and we have x = y
V (k, t, 1). This gives the bound #V (k, t, 1)
for Theorem 7.

∈
1) as desired

≤
2 ˜Φ(k, s

−

−

≤

∅

Case of ℓ
matrix

≥

s. Take the largest possible n so that pn ≤
A = (αi,j)1≤j≤n
1≤i≤ℓ

k. Deﬁne the

by equalities

By the choice of x1, . . . , xs, the matrix A has rank ℓ and for any element

n

pαi,j
j

,

=

xi|

|

1

i

≤

≤

ℓ.

j=1
Y

n

j=1
Y

x =

±

pαj
j ∈

V (k, t, 1)

the vector a(x) = (α1, . . . , αn) is a rational linear combination of rows
of the matrix A. Equivalently, the vector (α1, . . . , αn) belongs to the
linear subspace Y over Q generated by a(xj), j = 1, . . . , ℓ. We now as-
sume that the elements x1, . . . , xn are chosen so that the parallelepiped
P(x1, . . . , xℓ) with edges a(xj), j = 1, . . . , ℓ has a maximal volume.

We claim that for any integer vector (u1, . . . , uℓ)

= 0 we have

ℓ

(2.4)

> k1/2,

x =

x
k

k

xuj
j ∈

Q.

j=1
Y

u1| 6

Indeed, assume that (2.4) does not hold. Without loss of generality, we
can assume that
= 0. We consider a new system of multiplicatively
independent elements of V (k, t, 1) obtained by replacing a number x1
in the system (x1, . . . , xℓ) by x2. Then the volume of P(x2, x2, . . . , xℓ)
is the volume of P(x1, . . . , xℓ) multiplied by 2
> 1. This does not
agree with the choice of (x1, . . . , xℓ). So, (2.4) holds.

u1|

|

|

Now we consider the set

Y =

ℓ

(

j=1
Y

x4uj
j y : u0, . . . , uℓ ≥

0,

u0 + . . . + uℓ ≤

r, y

∈

V (k, t, 1)

Q,

) ⊆

6
6
12

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

k2 for
V (k, t, 1), we deduce that diﬀerent vectors (u1, . . . , uℓ, y) deﬁne

where r = r2(k). Using (2.4) and the inequality
y1, y2 ∈
diﬀerent elements of y. Therefore,

y1/y2k ≤

k

(2.5)

#Y =

#V (k, t, 1).

r2 + ℓ
ℓ

(cid:19)

(cid:18)
Y we have

Next, for any y
p/2. Thus, diﬀerent
k ≤
rational values of y with this condition get reduced to diﬀerent elements
t. Comparing this inequality
of Fp. Finally, Y
with (2.5) we get

aG. Hence, #Y

p

⊆

≤

k4r0+1 <

∈

k

y

t

#V (k, t, 1)

r2 + ℓ
ℓ

≥
This completes the proof.

(cid:18)

(cid:19)

r2 + s
s

(cid:19)

≥

(cid:18)

#V (k, t, 1).

3. Estimates for sets of smooth numbers

We need several estimates for Ψ(x, y).
If y is small, we use the following result, see [13, Theorem 1.4]:

Lemma 12. Uniformly for x

y

2, we have

log Ψ(x, y) = Z

≥

≥
1 + O

where

(cid:18)

(cid:18)

1
log y

+

1
log log x

,

(cid:19)(cid:19)

Z =

log x
log y

log

1 +

(cid:18)

y
log x

(cid:19)

+

y
log y

log

1 +

(cid:18)

log x
y

.

(cid:19)

In particular, we have, see [13, Equation (1.14)]:

Corollary 13. For any α > 1 we have

Ψ(x, (log x)α) = x1−1/α+o(1)

(x

).

→ ∞

Moreover, for very small y the asymptotic formula for Ψ(x, y) is

known, see [13, Theorem 1.5]:

Lemma 14. Uniformly for 2

y

(log x)1/2, we have

Ψ(x, y) =

1
π(y)!

pj≤y
Y

Therefore:

≤

≤
log x
log pj (cid:18)

1 + O

y2
(log x) log y

(cid:18)

.

(cid:19)(cid:19)

Corollary 15. For any s

N and x

exp(p2

s) we have

∈
Ψ(x, ps)

≥
(log x)s.

≪

ELEMENTS OF COSETS OF SMALL SUBGROUPS

13

For large y we know the following estimate for Ψ(x, y), see [13, Corol-

lary 1.3]:

Lemma 16. Let x
we have

y

≥

2 and u = (log x)/ log y. For any ﬁxed ε > 0

≥
Ψ(x, y) = xu−(1+o(1))u,

as y and u tend to inﬁnity, uniformly in the range y

(log x)1+ε.

Moreover, in a smaller range an asymptotic formula for Ψ(x, y) is

known, see [13, Theorem 1.1 and Corollary 2.3].

≥

Lemma 17. Let x
we have

y

≥

≥

2 and u = (log x)/ log y. For any ﬁxed ε > 0

Ψ(x, y) = xρ(u)

1 + O

uniformly in the range

(cid:18)

(cid:18)

log(1 + u)
log y

,

(cid:19)(cid:19)

exp

(log log x)(5/3)+ε

,

y

≥

(cid:0)

(cid:1)

ρ(u) = exp(

u(log u + log log(u + 2)) + O(1)).

where

−
is the Dickman function.

4. On solutions of systems of congruences

4.1. Discrepancy and exponential sums. We recall the notion of
discrepancy which for a sequence of H points
Γ = (γ1,x, . . . , γm,x)H
x=1
in the m-dimensional unit cube, is deﬁned as

(4.1)

∆Γ = sup

TΓ(B)

H − |

B

|

,

where TΓ(B) is the number of points of the sequence Γ in the box
. . .

B = [α1, β1)

[αm, βm)

B⊆[0,1)m (cid:12)
(cid:12)
(cid:12)
(cid:12)

×

×

(cid:12)
(cid:12)
(cid:12)
(cid:12)
[0, 1)m

⊆

|

|

of volume

B

and the supremum is taken over all such boxes.

A link between the discrepancy and exponential sums has been es-
tablished independently by Koksma [18] and Sz¨usz [20], see also [11,
Theorem 1.21].

Lemma 18. For any integer L > 1 and sequence Γ of H points (4.1)
the following bound holds

∆Γ ≪m

1
L

+

1
H

m

Xλ1,...λm∈Z
0<|λ1|+...+|λm|≤L

j=1
Y

|

H

x=1
X

1
λj|
+ 1 (cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

m

exp

2πi

λjγj,x

j=1
X

.

!(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

14

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

4.2. The proof of Theorem 10. Let

d = (k1 −
If (k1 −
−
we assume that

k2, p

k2, p

−

1)

and

t = (p

1)/d.

−

1) < p1−ε/2 then the result follows from Corollary 9. So

Write x = ytz. For any z

∈
Iz =

Then

(4.2)

≥

p1−ε/2.
d
F∗
p we denote
p : ytz
F∗

y

{

∈

I

.

}

∈

#I =

1

−

p

1

z∈F∗
p
X

#Iz.

Fix z. Since yk1t
as

≡

yk2t (mod p), the condition x

I can be written

∈

lj + nj

(mod p), nj ∈

[1, Nj], j = 1, 2.

(4.3)

ajyk1tzkj

Now we denote

≡

=

Fp

∗ :

z

{

∈

a2zk2−k1/a1k

k

> ∆
}

.

Z

To get a lower estimate for #I we take a sum over only z

First we estimate #
∗ of order t, and each element of G has multiplicity d. Therefore,

. The multiset

Z

{

}

zk1−k2

∈
is the subgroup G of

Z.

Fp

(4.4)

#

=

1

Z

t−1

|

−

Next, we estimate #Iz for z

(cid:0)

V (∆, t, a2/a1)

(p

1).

−
. We note that the condition z

|

(cid:1)

∈ Z

Z

∈

implies that

for 0 < max(

,

λ1|

|

|

λ1a1 + λ2a2zk2−k1
λ2|

(mod p)
6≡
∆. By Lemma 8 we have

≤

0

)

exp

2πi
p

(cid:18)

(yk1tzk1(λ1a1 + λ2a2zk2−k1)

p1−δ

≤

(cid:12)
(cid:12)
(cid:19)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

for some δ > 0 that depends only on ε. Thus by Lemma 18, applied
with m = 2 and L = ∆, we obtain

∗

(cid:12)
(cid:12)
Xy∈Fp
(cid:12)
(cid:12)
(cid:12)
(cid:12)

We observe that for η

≤

#Iz =

N1N2
p

+ O

p/∆ + p1−δ (log ∆)2

.

pη we have

(cid:1)

(cid:0)

δ/2 and ∆
≤
p1−δ (log ∆)2

p/∆.

≪

Recalling (4.2) and the bound (4.4) we complete the proof.

ELEMENTS OF COSETS OF SMALL SUBGROUPS

15

4.3. Applications of Theorem 10: some examples. We consider
the cases when N1, N2 are comparable to p. In our examples we use
notation from the statement of Theorem 10 .

Corollary 19. For any A1 > 0, A2 > 0 there exists some B such that
if

N1 ≥

A1p,

N2 ≥

A1p,

A2 log p
log log p

t

≤

then

#I

N1N2
p

≥

B
t

1

−

.

(cid:18)
Indeed, we assume that p is large enough. We take ∆ = [(log p)2].

(cid:19)

To estimate #V (∆, t, a) we apply Theorem 6 with s = 1.

Corollary 20. For any l
such that if

∈

N, A1 > 0, A2 > 0 there exists some B

then

N1 ≥

A1p,

N2 ≥

A1p,

A2(log p)l
log log p

t

≥

#I

N1N2
p

≥

1

−

(cid:18)

B(log log p)l
(log p)l

.

(cid:19)

Indeed, we assume that p is large enough. We take ∆ = [(log p)l+1].
To estimate #V (∆, t, a) we apply Theorem 6 with s = l observing that,
due to Corollary 15, we have ˜Φ(x, s

1)

2.

≪s (log x)s−1 for x

≥

−

If t is large one can use the following estimate.

Corollary 21. For any η
(0, 1/2], ε > 0, A1 > 0, A2 > 0 there
∈
pη and
exists some B such that if t
≤
A1p, N2 ≥
N1 ≥

A1p

then

#I

≥

N1N2
p

where l =

1/(2η)

.
⌋

⌊

B

1

−

log p + t(1+ε)/l
t

(cid:18)

(cid:19)

Proof. Again, we assume that p is large enough. We take ∆ = [t/2]
and denote
A =

(u/v) : u

∆, v

Z, v

∆,

N,

u

{

∈

∈

|

∃

| ≤
x

≤
aG vx

∈

u (mod p)

.

}

≡

16

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

By the deﬁnition of V (∆, t, a), we can associate with any element x
V (∆, t, a) a rational number u/v
Thus,

A such that vx

∈
u (mod p).

≡

∈

(4.5)

#A

≤

#V (∆, t, a).

Actually, the equality in (4.5) holds since ∆

Now consider the set
A (l) =

{
By [5, Corollary 3] we have

a1 . . . al

p/2.

≤

p
A
: a1 . . . , al ∈

.

}

(4.6)

#A (l)

#A l−ε

≫

depends on l and ε. On the other
where the implied constant in
hand, any element of A (l) has the form u/v, u
∆l,
Z, v
∈
p/2, distinct element of A (l) are distinct as
v
elements of Fp as well. Considering A (l) as a subset of Fp we see that
A (l)

∆l. Since ∆l

| ≤

≫

p

N,

≤

≤

∈

u

alG. Therefore,

|

⊆

(4.7)

≤
Inequalities (4.5), (4.6) and (4.7) imply

#A (l)

t.

The corollary follows from this estimate and Theorem 10.

#V (∆, t, a)

t(1+ε)/l.

≪

(cid:3)

5. Fixed points of the discrete logarithms

5.1. Preparations. For any divisor d of p
deﬁne the sets
X ∗(k, p) =

k, (x, k) = 1, xk

x : 1

x

1 and k = (p

1)/d we

−

−

≤

≤
x : 1

x

≤

≤

k, xk

(

≡

−

(

k)k

−

(mod p)

,

(mod p)

,

(cid:9)

≡
k)k

(cid:8)

T (d, p) = #X ∗(k, p).

(cid:9)

(cid:8)
X(k, p) =

Let

It is known that

(5.1)

F (p) =

dT (d, p),

Xd|p−1

see [16, Equation (5)].

Lemma 22. We have

T ((p

−

1)/h, p)

≤

#X(k, p).

Xh|k

ELEMENTS OF COSETS OF SMALL SUBGROUPS

17

Proof. For h

|

k we deﬁne the set

X(k, h, p) =

k
h

X ∗(h, p).

Clearly,

(5.2)

For x

∈
kx
h

#X(k, h, p) = #X ∗(h, p) = T ((p

1)/h, p).

−

X ∗(h, p) we have

k

=

k
h

k

k/h

xh

k
h

k

(

−

≡

h)h

k/h

= (

k)k

(mod p).

−

(cid:18)

(cid:19)

(cid:19)

(cid:18)

(cid:19)
Therefore, the sets X(k, h, p) are subsets of X(k, p). Moreover, these
X(k, h, p) we have (x, k) = h/k. Applying
sets are disjoint since for x
∈
(cid:3)
(5.2) we complete the proof.

(cid:18)

(cid:0)

(cid:1)

(cid:1)

(cid:0)

We use the following estimate for T (d, p), see [5, Bound (39)] with

ν = 3.

Lemma 23. We have

T (d, p)

≤
Following [5] we denote

(cid:0)

d−4/3p + (p/d)1/3

(p/d)o(1).

(cid:1)

D = p exp

log p
log log p

4
−

(cid:18)

(cid:19)

(we always assume that p is large enough). Then we have

(5.3)

dT (d, p) = p + o(p),

Xd|p−1,
d≤D

as p
k. The identity (5.1) can be rewritten as

→ ∞

, see [5, Section 5]. It is convenient for us to take a sum over

(5.4)

F (p) = (p

1)

−

Xk|p−1

T ((p

1)/k, p)
−
k

.

We now deﬁne the sums

Sp(K, L) =

Xk|p−1,
K≥k>L

T ((p

1)/k, p)
−
k

.

18

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

and denote

K1 = exp

K2 = exp

K3 = exp

,

log p
4
log log p
(cid:18)
log p)0.4
,
(log log p)7

(cid:1)

(cid:0)

(cid:19)

So we see from (5.4) that

(cid:0)

(cid:1)

(5.5)

F (p) = (p

1)(Sp(p

−

−

1, K1)+Sp(K1, K2)

+ Sp(K2, K3) + Sp(K3, 0)).

Inequality (5.3) immediately implies

(5.6)

Sp(p

−

1, K1) = 1 + o(1),

as p
Sp(K1, K2), Sp(K2, K3) and Sp(K3, 0).

→ ∞

. So, to prove Theorem 11 we have to estimate the sums

Our main tools are Theorem 2 and estimates for sets of smooth
numbers. Besides, for the sum Sp(K3, 0) we use some arguments which
stem from functional analysis.

5.2. Preliminary estimates. We recall the deﬁnitions (1.1) and (1.2)
of the functions r0(k) and s0(k, t). By Lemma 22, Theorem 2 in this
case can be rewritten as follows:

Corollary 24. We have

T ((p

Xh|k
where s = s0(k, k).

1)/h, p)

−

≤

#X(k, p)

Ψ(k, ps)

≤

By the prime number theorem we have

(5.7)

pj
log pj

= j + O

j
log j

.

(cid:19)

(cid:18)

It is easy to estimate the number of small divisors of a positive integer
in terms of the Ψ(x, y) function. Moreover, we need to estimate the
number of products of a small divisor of a ﬁxed number by a small
2, y > 0, and z > 0 by τ (m, y, z)
smooth number. For m
we denote the number of numbers dl
z where d is a divisor of m
and l is an y-smooth number. Several estimates on τ (m, 1, z) have
recently been given in [12]. In particular our next estimate for y = 1
is essentially [12, Bound (7)].

N, m

≥

≤

∈

ELEMENTS OF COSETS OF SMALL SUBGROUPS

19

Lemma 25. We have τ (m, y, z)
number with

≤

Ψ(z, q) where q is the largest prime

m.

ℓ

≤

Yy<ℓ≤q
ℓ prime

Proof. Let D be the set of divisors d of m such that all prime divisors
of d are greater than y. Thus, we have to estimate the number of
numbers dl
D and l is an y-smooth number. Let
≤
< qJ be the prime divisors of m that are greater than y,
q1 < q2 <
and let ˜p1 < ˜p2 < . . . be the primes greater than y. We associate with
any number dl where l is y-smooth, d

z where d

D and

· · ·

∈

the number

∈
qαj
j

d =

J

j=1
Y

J

l

j=1
Y

˜pαj
j ≤

dl,

which is clearly q-smooth. Since this map is injection, the result now
(cid:3)
follows.

Corollary 26. We have τ (m, 1, z)
prime number with

≤

Ψ(z, q) where q is the largest

m.

ℓ

≤

Yℓ≤q
ℓ prime

5.3. Some tools from functional analysis. Finally, we also need the
following statement which is essentially based on linear algebra. Let
X
be a linear space of real sequences x = (xq)q∈P, ﬁnitely supported on
the set of primes

.

Deﬁne

P

Also for a set
on the sequences of

Q ⊆ P
X

(x) =

H

log q.

xq|

|

q∈P
X
we use πQ to denote the coordinate restriction
, that is for x = (xq)q∈P ∈ X
πQ(x) = (xq)q∈Q.

we have

We have the following:

Lemma 27. Let
dinates. Let a positive integers s, L, M be such that L

be a ﬁnite whose elements have integer coor-

F ⊆ X

(i) all elements of
mension dim

generate a linear subspace
s;

F
hF i ≤

M;
of

≥
hF i

of di-

X

20

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

(x) < L for x

(ii)
(iii) for any subset

H

;

∈ F
Q ⊆ P

with

log q < M

the sequences πP\Q is one-to-one on

Xq∈Q

.

F

(5.8)

Then

#
for some absolute constant c.

F

< (cL/M)s

, q

q0}

Proof. We take a suﬃciently large prime q0 and let
dimensional) space of all real sequences x = (xq)q∈P0 where

X0 be (a ﬁnitely
q
P0 =
∈
{
. We require that q0 is so large that all elements of
are
F
P
≤
supported on
X0. Reduction
the lemma to a ﬁnite dimensional subspace is caused by the using of
the Hahn-Banach separation theorem which has a simpler form in the
ﬁnite dimensional case.

P0. Thus, we can consider

as a subset of

F

Denote

B =

{B ⊆ P0 : #

B ≤

s, πB is one-to-one on

F }

We see from the condition (i) that B
ﬁes (5.8) then there exists
πP\Q is one-to-one map from
ear subspace

B ∈
F
) of

= πP\Q(

G

hF i

hGi
with #
B ⊆ P \ Q
πB is one-to-one on

B ≤
G

Let conv B be the convex hull in
possible sets treated as elements of

F

=
satis-
. Moreover if
Q ⊆ P
B with
=
. Indeed, by (iii),
∅
to
). Since by (i) the lin-
X0 is of dimension at most s, there is
. Hence

∅
B ∩ Q
F

= πP\Q(

s and such that πB is one-to-one on
and

.

hGi

X0 of characteristic functions of all
B ∈
conv B such

B.

We claim that there exists an element β = (βq)q∈P ∈

that

(5.9)

βq < 2

0

≤

s
M

log q,

q

.

∈ P

Indeed, assume that it is false. Deﬁne another convex subset of

=

(xq)q∈P,q≤q0

: xq < 2

log q

.

{

A
By our assumption, the convex sets
A
is an open set. Therefore, we can apply the Hahn-Banach separation
theorem, see [19], and conclude the existence of a nonzero sequence
(µq)q∈P such that

}
and conv B are disjoint; also,

A

s
M

X0:

S = sup
(xq)∈A

µqxq

Xq∈P

6
ELEMENTS OF COSETS OF SMALL SUBGROUPS

21

satisﬁes

sup
(xq)∈A

µqxq ≤

inf
(xq)∈conv B

µqxq.

q∈P
X

q∈P
X

and in particular is ﬁnite. Furthermore, since S is ﬁnite we also see
that µq ≥

0 for all q. Hence

S = 2

s
M

µq log q > 0.

q∈P
X

Now we deﬁne a nonnegative sequence

Then we have

(5.10)

and

(5.11)

We now take

(λq) = (µq/S)q∈P .

λq log q

M
2s

≤

Xq∈P

min
B∈B

q∈B
X

λq ≥

1.

q
(cid:26)
for which by (5.10) we have (5.8). Thus there exists

λq|

∈ P

Q

>

=

(cid:27)

|

:

1
2s

B ∩ Q

=

∅

. We have

λq| ≤

|

1
2s

#

B ≤

1
2

Xq∈B

B with

B ∈

contradicting (5.11). This proves the existence of β = (βq)q∈P ∈
satisfying (5.9).
It follows from the condition (ii) and the inequality (5.9) that

conv B

Therefore

Since β

∈

βq < 2

xq|

|

s
M

Xq∈P

Xq∈P

log q

xq|

|

≤

2

sL
M

.

βq < 2

xq|

|

sL
M

#

.

F

x∈F Xq∈P
X
conv B, by the convexity there is

B with

B ∈

< 2

xq|

|

sL
M

x∈F Xq∈B
X

.

#

F

(5.13)

Since
x

∈ F

22

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

Hence there is a set

F0 ⊆ F

(5.12)

such that
1
2

F0 ≥

#

#

F

and for every x

∈ F0 we have

xq| ≤

|

4SL
M

.

Xq∈P

Z for

(cid:3)

B, the map πB is one-to-one on

B ∈
. Therefore, from (5.12) and (5.13) we derive

F0. Moreover, xq ∈

#

F ≤

2#

F0 = 2πB(

F0) < 2

4sL/M
⌈
s

⌉

(cid:18)

+ s

(cid:19)

and the result follows.

5.4. Estimating Sp(K1, K2).

Lemma 28. We have

Sp(K1, K2) = o(1),

as p

→ ∞

Proof. By Lemma 23, we have

T ((p

1)/k, p)
−
k

(5.14)

Xk|p−1,
K2<k≤K1

≤

Xk|p−1,
K2<k≤K1

k1/3+o(1)p−1/3 +

k−2/3+o(1).

Xk|p−1,
K2<k≤K1

The ﬁrst sum can be estimated trivially:

(5.15)

Xk|p−1,
K2<k≤K1

Next,

k−2/3+o(1)

Xk|p−1,
K2<k≤K1

≪

=

k1/3+o(1)p−1/3

k1/3+o(1)p−1/3

XK2<k≤K1
K (4/3)+o(1)

1

p−1/3 = o(1).

≤

≤

k−0.65

Xk|p−1,
K2<k≤K1

k−0.65(τ (p

1, k)

τ (p

−

−

1, k

−

1)).

−

XK2<k≤K1

ELEMENTS OF COSETS OF SMALL SUBGROUPS

23

By partial summation,

k−2/3+o(1)

(5.16)

Xk|p−1,
K2<k≤K1

k−1.65τ (p

−

1, k) + K −0.65

1

τ (p

1, K1).

−

≪

XK2<k≤K1

Deﬁne q as the largest prime q so that

(5.17)

By (5.7) we have

(5.18)

Therefore, q
we get

≤

ℓ

1.

p

−

≤

Yℓ≤q
ℓ prime

q = log p + o(log p).

(log k)2.6 for k > K2. Using Lemma 26 and Corollary 13

Plugging in this estimate to (5.16) we conclude that

τ (p

1, k)

−

≪

k0.62

(k > K2).

(5.19)

k−2/3+o(1) = o(1).

Xk|p−1,
K2<k≤K1

Now the result follows from (5.14), (5.15) and (5.19).

(cid:3)

5.5. Estimating Sp(K2, K3).

Lemma 29. We have

Sp(K2, K3) = o(1),

as p

→ ∞

Proof. For any integer K

∈

(5.20)

S(K) =

By Corollaries 24 and 26, we have

Xk|p−1,
K/e<k≤K

(K3, K2] we estimate
T ((p

1)/k, p)
−
k

.

(5.21)

S(K)

2Ψ(K, ps)Ψ(K, q)/K.

≤

where r = r0(K), s = s0(K, K) and the prime q is deﬁned by (5.17).
To estimate s we use a simple inequality

(5.22)

r + s
s

(cid:18)

≥

(cid:19)

(r/s)s.

24

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

For K
≤
have, by (5.22),

K2 we have r

≫

(log p)0.6. Take s0 =

(log p)0.4
⌊

. Then we
⌋

(log p)0.2+o(1)(log p)0.4

> K.

r + s0
s0 (cid:19)
s0 = o(r) and

≥

(cid:18)

≤

Consequently, s

(5.23)

(cid:18)
Since r/s0 ≤

r + s
s

(cid:19)
r0/s

≤

r we have

= (r/s)s+o(s)

and

r + s + 1
s + 1

(cid:19)

(cid:18)

= (r/s)s+o(s)

log(r/s)

log r

≍

≍

log((log p)/ log K),

and thus we get the order for s

log K
log((log p)/ log K)

s

≍

Thus, for K

K2 we have

≤
log(r/s) = log r

log s = (1 + o(1)) (log log p

2 log log K) .

−

−

Hence, from (5.23) and the inequalities

(cid:18)
we obtain an asymptotic formula for s:

(cid:18)

(cid:19)

r + s
s

K <

≤

r + s + 1
s + 1

(cid:19)

log K

−

(5.24)

s =

log log p

2 log log K

(1 + o(1)) + O(1) as K

K2.

≤

(Note the term O(1) is included to have a uniform estimate for 2
K

K2, rather than only in the range K3 < K

K2).

≤
Using that log(1 + α)

α for any α > 0, and that s

≤

≤

for

≤
K3, we now conclude from Lemma 12 that

→ ∞

K

≥

log Ψ(K, ps)

(1 + o(1))

≤

ps
log ps (cid:18)

1 + log

1 +

(cid:18)

log K
ps (cid:19)(cid:19)

.

Next, by (5.24),

log K

log K

ps ≤

s ≤

(1 + o(1)) log log log p

thus, by the prime number theorem,

ps
log ps

= s + o(s).

ELEMENTS OF COSETS OF SMALL SUBGROUPS

25

Using (5.24) again, we deduce

log Ψ(K, ps)

(1 + o(1))

≤

(5.25)

Using Lemma 16 and (5.18) we get

≤

log K

log log p

−

(1 + o(1))

2 log log K
5 log K
log log p

log log log p

log log log p.

log Ψ(K, q)

log K

≤

−

(1 + o(1))

log K
log log p

log

log K
log log p

.

Thus, for K

≥

K3 we have the inequality

(5.26)

log Ψ(K, q)

log K

≤

−

(1 + o(1))

6 log K
log log p

log log log p.

Combining (5.25) and (5.26) gives

log Ψ(K, ps) + log Ψ(K, q)

log K

≤

−

(1 + o(1))

log K
log log p

log log log p

log K

log K

≤

≤

−

−

(1 + o(1))

log K3
log log p

log log log p

(1 + o(1))(log log p)6 log log log p.

Therefore, by (5.21), S(K)

(log p)−2. Observing that the sum
Sp(K2, K3) does not exceed the sum of O(log p) of sums Sp(K) with
(cid:3)
K3 < K

K2, we complete the proof.

≪

≤

5.6. Estimating Sp(K3, 0).

Lemma 30. We have

Sp(K3, 0) = O(1).

Proof. Since X(k, p) =
large enough.

∅

for kk < p/2 we can always assume that k is

For K
by (5.20):

≤

K3 we estimate the following sums similar to ones given

(5.27)

S(K) =

where

(5.28)

T ((p

1)/k, p)
−
k

,

Xk|p−1,
K/V <k≤K

V = (log p)0.01.

As before, we put s = s0(K, K).

26

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

By (5.24), we have log s

log log K

−

2. Therefore,

log log K

−

≤

1. Also, log r

log log p

−

≥

log K

s

(5.29)

where

(5.30)

≤

log log p

−

≤

˜u

1 + O

(cid:18)

(cid:18)

2 log log K
log log log p
log log p

+ O(1),

(cid:19)(cid:19)

˜u =

log K
log log p

.

Identify an integer x given by its prime number factorisation

x =

qσq

q∈P
Y
with the sequence (σq)q∈P. Then the set X(k, p) becomes a subset
of Section 5.3. As can be seen from the proof of Theorem 1
F
(see (2.1)) it satisﬁes the condition (i) of Lemma 27. Clearly, it also
satisﬁes the condition (ii) of Lemma 27 with L = log K.

of

X

We now ﬁx some M with 1 < M < log K (to be chosen later). Let

Kg
K for which the condition (iii) of Lemma 27

be the set of “good” k
also holds for X(k, p).

≤

Then the bound of Lemma 27 yields that for k

(5.31)

#X(k, p)

log K
M

s

(cid:19)

≤

c
(cid:18)

for some absolute constant c > 0.

∈ Kg we have

Let

Kb be the set of the remaining “bad” k

condition (iii) of Lemma 27 fails.

K for which the

≤

Now we deﬁne a list (a multiset)
(K/V, K] and for any l

any k
1)/k, p) times. Thus, we have

≤

∈

L

of integers m

(K/V, K]. For

K/k we write kl as many as T ((p

∈

−

=

#

L

Xk|p−1,
K/V <k≤K

T ((p

−

1)/k, p)

K
k

.

(cid:23)

(cid:22)

T ((p

1)/k, p)
−
k

≤

2K −1#

L

.

Xk|p−1,
K/V <k≤K

Hence,

(5.32)

ELEMENTS OF COSETS OF SMALL SUBGROUPS

27

For any m

≤

K the number of occurrences of m in

is, by Lemma 22,

L

T ((p

−

1)/k, p)

≤

#X ((p

−

1, m), p) .

Xk|(p−1,m),
K/V <k≤K

We say that m is “good” if (p
(p
“good” and “bad” elements, respectively.

1, m) is “bad”. We split

−
into the sublists

1, m) is “good”, and m is “bad” if
Lb formed by
Lg and

−

L

We have

Therefore,

(5.33)

where

Lb =
#

Xk|p−1,
K/V <k≤K,
k∈Kb

#X(k, p)

K
k

.

(cid:23)

(cid:22)

#

Lb ≤

KΣb(K),

#X(k, p)
k

.

Σb(K) =

Xk|p−1,
K/V <k≤K
k∈Kb

We now estimate Σb(K).
We assume that k

and distinct integers x1, x2 ∈
we have

∈ Kb. Then for some set

satisfying (5.8)
Q ⊆ P
X(k, p) for the rational number γ = x1/x2

(5.34)

γ =

qσq,

Yq∈Q

σq ∈

Z.

Since x1, x2 ∈

[1, k]

⊆

[1, K], we have

(5.35)

log q

σq|

|

≤

2 log K.

q∈Q
X

Fix an arbitrary set

satisfying (5.8) and estimate the number N

Q
of rational numbers γ satisfying (5.34) and (5.35).
as
[1, eτ ]. A crude estimate gives the bound

For some real parameter τ > 0 we partition

Q

Q1 =

Q ∩

=

Q1 ∪Q2 where

Q

N

≤

N1N2

28

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

where

N1 = #

(σq)q∈Q1

(

N2 = #

(σq)q∈Q2

q∈Q1
X

:

:

σq| ≤

|

2 log K

;

)

σq| ≤

|

2 log K

.

τ )

(

Xq∈Q2
eτ and by (5.8) we also have #

Since, trivially, #
derive

Q1 ≤

Q2 < M/τ , we

(4 log K + 1)eτ

N

≤

4

log K
τ

(cid:18)

M/τ

+ 1

.

(cid:19)

Taking τ = 0.6 log M we obtain

N < (log K)2M/ log M ,

provided that K is large enough.

Clearly, there are at most eM possible sets

fore, we see that there is a ﬁnite set
cardinality

U ⊆

satsifying (5.8). There-
K) of

Q (independent of k

Q

≤

#

eM (log K)2M/ log M
∈ Kb then there are two distinct integers x1, x2 ∈
.
Let r be the multiplicative order of x1/x2 modulo p. Since p

U ≤

X(k, p)

such that if k
with x1/x2 ∈ U
x1, x2 ≤
and 1

≤

xr
xr
2
1 −
|
K3 we have

K

≤

≤

k we derive p

kr. Hence for k

≤
log p
log k

r

≥

> (log p)1/2.

Let

be the subset of all multiplicative orders modulo p that are

greater than (log p)1/2 of all rational number γ

. Clearly

R

(5.36)

#

R ≤

#

U ≤

∈ U
eM (log K)2M/ log M .

From the deﬁnition of X(k, p) we see that xk

xk
2 (mod p). So if r

is the multiplicative order of x1/x2 then r
∈ Kb then k

contribution Σb(K) to S(K) from “bad” k is

Thus if k

≡

|

k.

0 (mod r) for some r

1 ≡

. Thus, the

∈ R

Σb(K) =

Xk|p−1,
K/V <k≤K
k∈Kb

#X(k, p)
k

≤

r∈R
X

Xk|p−1,
K/V <k≤K
r|k

#X(k, p)
k

.

ELEMENTS OF COSETS OF SMALL SUBGROUPS

29

Applying Corollary 24 and then Corollary 26, we derive
V Ψ(K, ps)
K

1)/r, K/r)

Σb(K)

τ ((p

−

≤

(5.37)

Xr∈R
r|p−1

V Ψ(K, ps)
K

≤

Ψ(K/r, q)

r∈R
X
r|p−1

where, as before, the prime q is deﬁned by (5.17).
As we have noticed, only the values of k with kk

So we can always assume that

p/2 are of interest.

≥

≥
In particular for the parameter ˜u given by (5.30) we have ˜u

K

log p
2 log log p

.

We also see from (5.29) that

1.

≫

ps

log ps ≤

˜u

1 + O

1
log(˜u + 1)

.

(cid:18)
So, to estimate Ψ(K, ps) we use Lemma 12, where we see that the

(cid:19)(cid:19)

(cid:18)

corresponding values of Z satisﬁes the inequality
ps
log ps (cid:18)

log K
ps (cid:19)(cid:19)

1 + log

1 +

≤

(cid:18)

Z

We also note that

.

log K

ps ≫

log K
˜u log(˜u + 1)

=

log log p
log(˜u + 1) ≫

log log p
log log log p

.

Therefore

Z

≤

ps
log ps (cid:18)
1 + O

= ˜u

(cid:18)

(cid:18)

= ˜u

1 + O

(cid:18)

(cid:18)

1 + log

log K
ps

1
log(˜u + 1)
1
log(˜u + 1)

+ o(1)

(cid:19)
log

log

(cid:19)(cid:19) (cid:18)

(cid:19)(cid:19) (cid:18)

log K
˜u log(˜u + 1)
log log p
log(˜u + 1)

+ O(1)

+ O(1)

(cid:19)
.

(cid:19)

We now see from Lemma 12 that
1
log(˜u + 1)

log Ψ(K, ps)

1 + O

˜u

≤

(cid:18)
from which we derive

(cid:18)

log

(cid:19)(cid:19) (cid:18)

log log p
log(˜u + 1)

+ O(1)

.

(5.38)

log Ψ(K, ps)

≤

˜u

log

(cid:18)

log log p
log(˜u + 1)

+ O

log log log p
log(˜u + 1)

(cid:18)

(cid:19)(cid:19)

(cid:19)

.

30

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

To estimate Ψ(K/r, q) for r

≥
Ψ(K/r, q)

Then, using (5.18), for

r0 where r0 = (log p)1/2 we write

Ψ(K/r0, q).

≤

u =

log(K/r0)
log q

,

we obtain

u = ˜u

Now Lemma 17 yields the estimate

1/2 + o(1).

−

(5.39) Ψ(K/r, q)

Ψ(K/r0, q)

≤

K
r0

ρ(˜u

−

≪

1/2 + o(1))

K
r0

≪

˜u−˜u.

Substituting (5.38) and (5.39) in (5.37), we derive

Σb(K)

V #
r0

R

≤

exp(ξ)

where

ξ = ˜u

log

(cid:18)

= ˜u

log

(cid:18)

log log p
log(˜u + 1) −
log log p
˜u log(˜u + 1)

log(˜u + 1) + O

(cid:18)
log log log p
log(˜u + 1)

.

(cid:19)(cid:19)

+ O

(cid:18)

log log log p
log(˜u + 1)

(cid:19)(cid:19)

Considering the cases ˜u
rately, we see that

≤

(log log p)1/3 and ˜u > (log log p)1/3 sepa-

Thus

(5.40)

≤

U1 =

we see that

˜u

log log log p
log(˜u + 1)

= O

(log log p)1/2 + ˜u

.

(cid:0)

(cid:1)

Σb(K)

V #

R

≤

(log p)−1/2+o(1)

exp

˜u

log

log log p
˜u log(˜u + 1)

+ C

(cid:19)(cid:19)
for some absolute constant C > 1. Considering the cases ˜u
U1 < ˜u

U2 and ˜u > U2 separately, where

(cid:18)

(cid:18)

U1,

≤

log log p
(log log log p)2

and

U2 = e2C log log p
log log log p

,

log log p
˜u log(˜u + 1)

+ C

˜u

log

(cid:18)

≪

(cid:19)

log log p log log log log p
log log log p

= o(log log p).

ELEMENTS OF COSETS OF SMALL SUBGROUPS

31

So inserting this bound in (5.40) and recalling (5.28) and (5.36) we
arrive to the estimate

Taking

(5.41)

Σb(K)

≤

eM (log K)2M/ log M (log p)−0.49+o(1)

M = 10−2 log log p

and recallinq (5.33) we ﬁnally derive

(5.42)

To estimate #
occurencies of m in
given by (5.41) becomes

L

#

Lb ≪

K(log p)−1/3.

Lg we observe that for any “good” m the number of
is estimated by the bound (5.31) which with M

#X ((p

−

1, m), p)

(c0 ˜u)s

≤

contains only elements from the set
L =

K : d

1, l

dl

V

p

.

{

≤

|

−

≤

}

where c0 = 100c.
The multiset

L

Hence,

(5.43)

#

Lg ≤

(c0 ˜u)s#L.

We can estimate #L by Lemma 25 as
Ψ(K, q

#L

(5.44)

),

∗
is the largest prime number with

≤

where q

∗

ℓ

1.

p

−

≤

YV <ℓ≤q∗
ℓ prime

By the prime number theorem,

ℓ

peO(V ).

≤

Yℓ≤q∗
ℓ prime
Using the pirme number theorem again and (5.28) we get

(1 + o(1)) log

peO(V )

= (1 + o(1)) log p.

q

∗ ≤

By Lemma 17 we have

Ψ(K, q

)

∗

Kρ(w)
≪
= K exp (

(cid:0)

(cid:1)

w(log(w + 1) + log log(w + 2) + O(1))) ,

−

where

w = ˜u =

log K
log q

∗

= ˜u(1 + o(1/ log log p)) = ˜u(1 + o(˜u−1/6)).

32

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

Therefore,

Ψ(K, q

)

∗

≪

Kρ(w) = K exp (

˜u(log(˜u + 1) + log log(˜u + 2) + O(1))) .

−

Combining this inequality with (5.43) and (5.44) we get

(5.45)

#

Lg ≪

K exp

1
2

−

(cid:18)

˜u log log(˜u + 2)

.

(cid:19)

We now see from (5.32), (5.42), and (5.45) that

T ((p

1)/k, p)
−
k

≪

(log p)−1/3 + exp

1
2

−

(cid:18)

˜u log log(˜u + 2)

.

(cid:19)

Xk|p−1,
K/V <k≤K

Taking the sum over K = (log p)ν/100, 100
100(log log p)6 with
˜u = ν/100 and for K = K3 with ˜u = (log log p)6 we conclude the
(cid:3)
proof.

≤

≤

ν

5.7. Proof of Theorem 11. Theorem 11 follows immediately from
the equation (5.5), the asymptotic formula (5.6) and Lemmas 28, 29
and 30.

5.8. Lower bound. To prove (1.14) we recall that for any d
we have

|

1

p

−

T (d, p) =

1
d

ϕ

1

p

−
d

(cid:18)

(cid:19)

+ O

p1/2+o(1)

,

where ϕ(k) is the Euler function, see [16, Proposition 4.3(a)]. Thus for
any D, we derive from (5.1) that

(cid:0)

(cid:1)

(5.46)

F (p)

dT (d, p) =

≥

Xd|p−1
d≤D

1

p

−
d

ϕ

(cid:18)

(cid:19)

Xd|p−1
d≤D

+ O

Dp1/2+o(1)

.

(cid:0)

(cid:1)

Using the trivial bound ϕ(k)

k we now obtain

≤

(5.47)

1

p

−
d

ϕ

(cid:18)

=

ϕ

(cid:19)

Xd|p−1

(cid:18)

1

p

−
d

(cid:19)

Xd|p−1
d≤D

+ O

p1+o(1)D−1

.

(cid:0)

(cid:1)

Also, it is known that

(5.48)

ϕ

Xd|p−1

(cid:18)

1

p

−
d

(cid:19)

= p

1.

−

Taking D = p1/4, we see that (5.46), (5.47) and (5.48) imply (1.14).

ELEMENTS OF COSETS OF SMALL SUBGROUPS

33

5.9. Estimates for almost all primes. Take an arbitrary increasing
function g : R+ →
. It is easy to
see from the proof of Lemma 30 that

R+ such that g(u)

→ ∞

→ ∞

as u

where

S(K3, K4) = o(1)

K4 = (log p)g(p)/3.

Combining this with Lemmas 28 and 29, we get

T ((p

1)/k, p)
−
k

= 1 + o(1).

Xk|p−1,
k>K4

Therefore, taking

K4 = (log x)g(x)/3
for a suﬃciently large x, by the arguments from [1, Section 5] we con-
clude that the conjecture (1.12) of J. Holden and P. Moree [16] holds
for all but at most

e

E(x)

≤

e
Xk≤

K4 Xj≤k Xp|kk−(−j)k

K 3

4 = (log x)g(x)

1

≪

x, which substantially improves the bound

e

primes p

≤

from [5, Section 5].

E(x)

≪

exp

12

(cid:18)

log x
log log x

.

(cid:19)

Acknowledgement

The research was carried out while the second author was visiting
the Institute for Advanced Study; the hospitality and excellent working
conditions of this institution are gratefully appreciated.

The research of S. K. was supported in part by Grant N. 11-01-00329
from the Russian Fund of Basic Researches and that of I. S. by ARC
grant DP1092835.

References

[1] E. Bombieri, J. Bourgain and S. V. Konyagin, Roots of polynomials in sub-
∗ and applications to congruences, Int. Math. Res. Notices, 2009

groups of Fp
(2009), Art. ID rnn 802, 1–33.

[2] J. Bourgain, Mordell’s exponential sum estimate revisited, J. Amer. Math. Soc.

18 (2005), 477–479.

[3] J. Bourgain, On the distribution of the residues of small multiplicative sub-

groups of Fp, Israel J. Math. 172 (2009), 61–74.

34

J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

[4] J. Bourgain and M. Z. Garaev, On a variant of sum-product estimates and
explicit exponential sum bounds in prime ﬁelds, Math. Proc. Cambridge Phil.
Soc., 146 (2009), 1–21.

[5] J. Bourgain, S. V. Konyagin and I. E. Shparlinski, Product sets of rationals,
multiplicative translates of subgroups in residue rings and ﬁxed points of the
discrete logarithms, Int. Math. Res. Notices, 2008 (2008), Art. ID rnn 090,
1–29.

[6] M. Campbell and C. Pomerance, Explicit estimates on some problems concern-

ing primitive roots, Preprint, 2002.

[7] T. H. Chan and I. E. Shparlinski, On the concentration of points on modular

hyperbolas and exponential curves, Acta Arith., 142 (2010), 59–66.

[8] J. Cilleruelo and M. Z. Garaev, Concentration of points on two and three di-
mensional modular hyperbolas and applications, Preprint, 2010 (available from
http://arxiv.org/abs/1007.1526).

[9] J. Cilleruelo and J. Jim´enez Urroz, The hyperbola xy = N , J. Th´eorie des

Nombres of Bordeaux, 12 (2000), 87–92.

[10] C. Cobeli and A. Zaharescu, An exponential congruence with solutions in prim-

itive roots, Rev. Roumaine Math. Pures Appl., 44 (1999), 15–22.

[11] M. Drmota and R. Tichy, Sequences, discrepancies and applications, Springer-

Verlag, Berlin, 1997.

[12] D. Grigoriev and G. Tenenbaum, A low complexity probabilistic test for integer

multiplication, J. Complexity, 26 (2010), 263–267.

[13] A. Hildebrand and G. Tenenbaum, Integers without large prime factors, J.

Th´eorie des Nombres de Bordeaux, 5 (1993), no. 2, 411–484.

[14] J. Holden, Fixed points and two cycles of the discrete logarithm, Lect. Notes

in Comp. Sci., Springer–Verlag, Berlin, 2369 (2002), 405–416.

[15] J. Holden and P. Moree, New conjectures and results for small cycles of the
discrete logarithm, High Primes and Misdemeanours: Lectures in Honour of
the 60th Birthday of Hugh Cowie Williams, Fields Institute Communications,
41 (2004), Amer. Math. Soc., 245–254.

[16] J. Holden, P. Moree, Some heuristics and results for small cycles of the discrete

logarithm, Math. Comp. 75 (2006), 419–449.

[17] S. V. Konyagin and I. E. Shparlinski, Character sums with exponential func-
tions and their applications, Cambridge Univ. Press, Cambridge, 1999.
[18] J. F. Koksma, Some theorems on diophantine inequalities, Math. Centrum

Scriptum no. 5, Amsterdam, 1950.

[19] W. Rudin, Functional analysis, McGraw-Hill Science/Engineering/Math,

1991.

[20] P. Sz¨usz, On a problem in the theory of uniform distribution, Comptes Rendus

Premier Congr`es Hongrois, Budapest, 1952, 461–472 (in Hungarian).

[21] W. P. Zhang, On a problem of Brizolis, Pure Appl. Math., 11 (1995), suppl.,

1–3 (in Chinese).

ELEMENTS OF COSETS OF SMALL SUBGROUPS

35

School of Mathematics, Institute for Advanced Study, Princeton,

NJ 08540, USA

E-mail address: bourgain@math.ias.edu

Steklov Mathematical Institute, 8, Gubkin Street, Moscow, 119991,

Russia

E-mail address: konyagin@mi.ras.ru

Department of Computing, Macquarie University, North Ryde, Syd-

ney, NSW 2109, Australia

E-mail address: igor.shparlinski@mq.edu.au

