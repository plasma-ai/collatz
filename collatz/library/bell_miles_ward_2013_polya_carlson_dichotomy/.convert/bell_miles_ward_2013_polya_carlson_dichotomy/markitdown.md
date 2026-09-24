3
1
0
2

l
u
J

9

]
S
D
.
h
t
a
m

[

1
v
9
6
3
2
.
7
0
3
1
:
v
i
X
r
a

Towards a P´olya–Carlson dichotomy
for algebraic dynamics

Jason Bella, Richard Milesb, Thomas Wardc,∗

aDepartment of Pure Mathematics, University of Waterloo, ON, CANADA N2L 3G1
bSchool of Mathematics, University of East Anglia, NR4 7TJ, UK
cDepartment of Mathematical Sciences, Durham University, DH1 3LE, UK

Abstract

We present results and background rationale in support of a P´olya–Carlson di-
chotomy between rationality and a natural boundary for the analytic behaviour
of dynamical zeta functions of compact group automorphisms.

1. Introduction

Let θ : X
property that

→

X be a continuous map on a compact metric space with the

is ﬁnite for all n > 1. The associated dynamical zeta function

Fθ(n) =

x

|{

∈

X

|

θnx = x

}|

ζθ(z) = exp

Fθ(n)
n

zn

Xn>1
is an invariant of topological conjugacy for the map θ, and the analytic properties
of the zeta function and weighted versions of it may be used to study orbit-
growth and other properties of θ. In particular, for situations in which the zeta
function has a ﬁnite positive radius of convergence and a meromorphic extension
beyond the radius of convergence Tauberian methods may be used to relate
analytic properties of singularities of the zeta function to orbit-growth properties
of the map. For smooth maps with suﬃciently uniform hyperbolic behaviour,
the zeta function is rational (see Manning [9]), and in particular hyperbolic toral
automorphisms have this property. On the other hand, for some natural families
of dynamical systems the arithmetic and analytic properties of the zeta function
are known to be very diﬀerent. The third author [24], for a family of isometric
extensions of the full shift on p symbols (p a prime) parametrised by a probability
space, shows that with the possible exception of two values of p the dynamical
zeta function is not an algebraic function almost surely. Everest, Stangoe and

∗Corresponding author.

Preprint submitted to Elsevier

August 18, 2021

|

|

z

7→

= 1

2r on Z[ 1

the third author [5] studied the speciﬁc automorphism of a compact group dual
to the automorphism r
6 ], showing it to have a natural boundary
2 (we refer to Segal [22, Ch. 6] for a convenient introduction
on the circle
to the theory of complex functions with natural boundary). Buzzi [1] shows
In a
that a certain weighted random zeta function has a natural boundary.
diﬀerent direction, for dynamical systems with a polynomial growth bound on
the number of periodic orbits, a more natural complex function that captures all
the periodic point data is given by an orbit Dirichlet series, and many natural
examples are known to have inﬁnitely many singularities on the critical line
with no lower bound on their separation by work of Everest, Stevens et al. [4],
or even to have a natural boundary in calculations of Pakapongpun and the
third author [15].

One of the fundamental links between the arithmetic properties of the co-
eﬃcients of a complex power series and its analytic behaviour is given by the
P´olya–Carlson theorem [2], [16].

P´olya–Carlson Theorem. A power series with integer coeﬃcients and radius
of convergence 1 is either rational or has the unit circle as a natural boundary.

Unfortunately, while there are some natural group automorphisms whose
zeta function has radius of convergence 1, many do not – and for most (in
cardinality) it is not at all clear how to compute the radius of convergence
without reﬁned information about the arithmetic of linear recurrence sequences.
The suggestion we wish to explore here is that there is a P´olya–Carlson
dichotomy for group automorphisms in exactly the same sense: the zeta func-
tion of a compact group automorphism is either rational or admits a natural
boundary at its radius of convergence. We cannot prove this statement, but
will show it for a large class of automorphisms of connected ﬁnite-dimensional
groups (these groups are called solenoids). In addition, the arguments here do
we hope make this suggestion plausible, and clarify what sort of issues would
arise in attempting to prove the full statement.

In addition to the P´olya–Carlson theorem, we will make essential use of the

Hadamard quotient theorem (see van der Poorten [17] and Rumely [20]).

Hadamard Quotient Theorem. Let K be a ﬁeld of characteristic zero, and
n>1 cnzn in K[[z]] are expansions of rational
suppose that
functions. If there is a ﬁnitely-generated ring R over Z with an = bn
R for
n>0 anzn is also the expansion of a rational function.
all n > 1, then

n>0 bnzn and

cn ∈

P

P

P

Given the fact that there are well-known arithmetical constraints on the
possible sequences (Fθ(n)) of periodic point counts for any map (see Puri and
the third author [18]), and additional (less well-known) constraints in the case of
group automorphisms (see the thesis of Moss [13] for more details, or the survey
of Staines et al. [12] for an example of linear recurrent divisibility sequence that
counts periodic points for some map but that cannot be the periodic point count
for a group automorphism), we should point out that the suggested dichotomy
certainly cannot hold for all maps. To see this, notice for example that there is

2

a continuous map θ with Fθ(n) =
third author [18]) and so

2n
n

for all n > 1 (by work of Puri and the

(cid:0)
(cid:1)
Fθ(n)zn =

Xn>1

1

−

√1

1.

4z −

In the parameter space of all compact abelian group automorphisms over
which we are suggesting the dichotomy holds, the results below are restricted in
three diﬀerent ways. Removing the assumption of connectedness — or at least
dealing with the totally disconnected case — is likely to be relatively straight-
forward because of the additional information available about the arithmetic
properties of linear recurrence sequences over ﬁnite ﬁelds, and it is expected
that the most interesting arithmetic questions occur in the connected setting
considered here. The bound on the topological dimension of the compact group
is needed to avoid Salem numbers, the familiar bane of several investigations
in arithmetic and dynamics. Removing this bound on the face of it would in-
volve subtle Diophantine problems involving linear forms in logarithms. The
third way in which we restrict the cases we deal with concerns a subset S of a
countable collection P of places of a number ﬁeld. We are able to handle the
situations in which S is ﬁnite or inﬁnite but extremely thin, and the case in
which P
S is ﬁnite. Understanding the general case seems to require diﬀerent
techniques.

\

2. One-dimensional solenoids

b

∈

=

→

A one-dimensional solenoid X has a Pontryagin dual group isomorphic to
a subgroup of Q. Given an automorphism θ : X
X of a one-dimensional
solenoid, the dual group naturally carries the structure of a module over a ring
of the form Z[r±1], where r
Q× and multiplication by r corresponds to appli-
θ. To avoid trivial (from a dynamical point of
cation of the dual automorphism
view, non-ergodic) automorphisms, we assume r
1 throughout. For a more
detailed account of these systems, we refer to the papers of Chothi, Everest
and the third author [3] and the recent survey by Staines et al. [12]. Relevant
background and references for all the results we will need on linear recurrence
sequences may be found in the monograph of Everest, van der Poorten, Shpar-
linski and the third author [6].

There is a convenient formula for Fθ(n), which we shall use as the basis for
our discussion. Since there may be uncountably many non-conjugate automor-
phisms of one-dimensional solenoids that share the same zeta function (we refer
to Miles [11, Ex. 1] for an example), this not only avoids complex classiﬁcation
problems for these systems but has the added advantage that no background in
algebraic dynamics is needed to access the main results of this section; instead
the formula (1) below serves as a starting point.

±

(Q) denote the set of rational primes. For any x
Let
P
write
|S =
x
|
of primes T

(Q),
|p. Miles [11, Th. 3.1] shows that there is a distinguished set
x
|p = 1

p∈S |
(Q) such that Fθ(n) =

−1
T , for all n > 1, and that

Q and S

Q
⊂ P

⊂ P

rn

−

∈

1

r

|

|

|

3

6
T (see Miles [11, Rmk. 1]). Therefore, by the Artin product formula
for all p
(see Weil [25, Sec. IV.4] for a complete treatment of the valuation theory of
number ﬁelds used here) we have

∈

(1)

S.

∈

Fθ(n) =

|
T . Furthermore,

rn

1

| · |

−

rn

1

|S,

−

where S =

(Q)

P

\

= 1 necessarily implies that p

r

|

|p 6

If T = ∅, then we obtain the trivial sequence (1, 1, . . . ), so we assume
that T
= ∅ throughout. In this section, we do not discuss further the problem
of determining which dynamical systems give rise to the same formula (1), it
r
is suﬃcient to note that for any r
|p = 1 for
|
rx on the ring R = Z[ 1
all p
S]
p : p
∈

±
S, the automorphism x

1 and any S

dualizes to an automorphism θ of the solenoid X =
R, and its sequence of
periodic point counts is given by (1). We refer to [3] for further details of this
construction.

(Q) with

⊂ P

∈ P

(Q)

7→

=

\

b

Q
1

is ﬁxed and consider the se-
From now on, we assume that r
1
∈
\ {±
rn
rn
|S for n > 1 that arise by
1
quences (fS) deﬁned by fS(n) =
−
| · |
n>1 fS(n)zn for the associated ordi-
varying the set S. We also write FS(z) =
nary generating function. We are able to concentrate on the ordinary generating
function rather than the zeta function (and hence have more ready access to
the theory of linear recurrence sequences) because of the following fundamental
relationship.

}
−

P

|

Fθ(n)zn. If ζθ is rational then F is rational. If ζθ
Lemma 1. Let F (z) =
has analytic continuation beyond its circle of convergence, then so too does F .
In particular, the existence of a natural boundary at the circle of convergence
for F implies the existence of a natural boundary for ζθ.

n>1

P

Proof. This follows from the fact that F (z) = zζ′

θ(z)/ζθ(z).

(cid:3)

|

|

r

1

−

|p when

In order to handle the sequence fS = (fS(n)) more easily, we need a way
rn
to evaluate expressions of the form
|p = 1. To this end, the
following lemma is useful, and we state this in the more general setting of
number ﬁelds, since this will be needed in the next section. Moreover, it will be
necessary to deal with number ﬁelds of unknown degree for the putative linear
recurrence sequences that arise inside arguments by contradiction. Let K be
(K) denote the set of places of K. For a
an algebraic number ﬁeld, and let
|v = 1, let Kv denote the residue class ﬁeld, let mv denote
place v
the multiplicative order of the image of ξ in K×
v , and let ̺v denote the residue
| · |v is normalized so that the Artin product formula
degree. We assume that
holds (we refer to Ramakrishnan and Valenza [19] or Weil [25, Sec. IV.4] for the
details).

(K) with

∈ P

P

ξ

|

Lemma 2. Let p be the characteristic of Kv. There exists a non-negative integer
constant Dv > 0 and a rational constant Cv > 0, such that for any n

N,

∈

ξn

|

1

|v =

−

1
Cv|

̺v
p

n

|

(cid:26)

if mv ∤ n,
if mv |

n and ordp(n) > Dv,

4

6
6
and

ξn

|

1

|v assumes at most ﬁnitely many values otherwise.

−

Proof. See [10, Lem. 4.9], for example.

(cid:3)

Remark 3. The proof of [10, Lem. 4.9] shows in fact that Dv is the least
positive integer D such that

ξmppD+1

|

1

|v =

p

|

|v|

−

ξmppD

1

|v,

−

and also that

|
Furthermore, in the particular case K = Q, Dp = 0 when p > 2, and Dp ∈ {
when p = 2.

−

|

|

0, 1

}

Cv =

p

−Dv
v

ξmppDv

1

|v.

We begin by establishing precisely when FS is rational.

Theorem 4. The function FS is rational if and only if

= 1 for all p

S.

∈

Proof. Let S′ =

p

{

∈

S :

r

|p = 1
|
fS(n) =

and S′′ =

p

{

∈

S :

|

. Then

}

}
rn

|

1

r

|

||

−

n
S′′ f (n),

r

|p 6
|
|p > 1
r

where f (n) =
|
assume that a >

rn
b

|S′.

1
because ζθ = ζθ−1 . Then

If r = a/b, then without loss of generality we can

1

r

|

||

−

n
S′′ = an

bn

−

⇒

fS(n) = (an

bn)f (n),

−

(2)

and this shows immediately that FS is rational if S′ = ∅.

To prove the converse, we assume that S′

= ∅ and aim to show that the
sequence fS does not satisfy a linear recurrence over Q, which will in turn imply
that FS is irrational.

To begin with, assume that S is ﬁnite, so the sequence f = (f (n)) lies in a
ﬁnitely generated extension of Z. For a contradiction, assume that fS is given
by a linear recurrence relation. Then, using (2) and the Hadamard quotient
theorem, it follows that f also satisﬁes a linear recurrence relation. Let q be a
rational prime not in S, and deﬁne

n(e) = qe

mppDp ,

Yp∈S′

where Dp is as in Lemma 2 and e > 1. Applying Lemma 2, we see that

f (kn(e)) = f (n(e))

whenever k is coprime to n(e). Hence the sequence f assumes inﬁnitely many
values inﬁnitely often, and so it cannot satisfy a linear recurrence by a result of
Myerson and van der Poorten [14, Prop. 2], giving a contradiction.

5

−
|

|
rn

|

6
Now assume that S is inﬁnite and recall that S

=

product formula and (2), if T =

(Q)

S′, then

(Q). Using the Artin

P

fS(n)fT (n) =

rn

|

−

1

||

rn

|

1

r

|

||

−

n
S′′ = an

−

bn.

P
rn

\
|S′′ =
1

−

Note that both fS and fT are positive integer sequences and the product se-
quence fSfT satisﬁes a linear recurrence over Q. Moreover, by the Hadamard
quotient theorem, fS satisﬁes a linear recurrence over Q if and only if fT satisﬁes
a linear recurrence over Q.

Hence, if either fS or fT satisﬁes a linear recurrence, it follows that for n

suﬃciently large we have

and

fS(n) =

Pi(n)αn
i

d

i=1
X

e

fT (n) =

Qj(n)βn
j ,

j=1
X

(3)

(4)

for some natural numbers d and e and rational polynomials

P1, . . . , Pd, Q1, . . . , Qe,

and algebraic numbers α1, . . . , αd, β1, . . . , βe. Let N be a nonzero natural num-
ber with the property that N Pi and N Qj are integer polynomials and N αi
. We let N ′
and N βj are algebraic integers for i, j
denote the product of the norms of α1, . . . , αd and β1, . . . , βe.

1, . . . , d

1, . . . , e

} × {

∈ {

}

Let p be a prime number that does not divide abN N ′. We may then re-
gard α1, . . . , αd, β1, . . . , βe as elements of the algebraic closure Qp, and since p
does not divide N , we have that

|
1, . . . , e

6 1

|

βj|

αi|p,
. Moreover, since p does not divide N ′, we

for (i, j)
have

∈ {

1, . . . , d

} × {

}
αi|p =
}

βj|p = 1
∈

|

∈ {

1, . . . , d

|
for (i, j)
Q[x] be the monic polynomial
. Let G
of smallest degree that has α1, . . . , αd, β1, . . . , βe as zeros. Then, by construc-
tion, G has no coeﬃcients with denominators divisible by p when written in
lowest terms. We note that G modulo p splits in some extension Fq of Fp, so
there is some k > 0 such that

1, . . . , e

} × {

and

αpk
i −

|

αi|p < 1

βpk
j −

|

βj|p < 1

6

6
for (i, j)

1, . . . , d

1, . . . , e

.

In particular, we have

∈ {
1, . . . , d
}

} × {
j

βpk−1

and

|

1

−
Pi(pk

|

}
|p < 1 for j
Pi(
1)

−

−

1, . . . , e

}

∈ {

1)

|p < 1

−

for i

∈ {

and

αpk−1
i
−
. We also have

|

1

|p < 1

Qj(pk

1)

Qj(

1)

|p < 1

−

∈ {

1, . . . , d

|
1, . . . , e
for (i, j)
nomials). It follows from (3) and (4) that p divides fS(pk
divides
Since fS(pk
P

−
(simply because Pi and Qj are integral poly-
1) if and only if p
e
1).
j=1 Qi(

1) and p divides fT (n) if and only if p divides
bpk−1

0 (mod p), we see that

−
1)fT (pk

1) = apk−1

d
i=1 Pi(

} × {

P

−

−

−

}

−

−

−

≡

d

e

Pi(

−

1)

i=1
X

! 


j=1
X

Qi(

−

1)



≡

0 (mod p)


for all suﬃciently large primes p. Hence one of

must be zero. Without loss of generality, assume that
means that p divides fS(pk
In particular, p

S for any such prime p.

P

−

P

e
j=1 Qj(
1) = 0. This
P
−
1) for every prime p that does not divide abN N ′.

1) and
−
d
i=1 Pi(

d
i=1 Pi(

1)

−

Thus we may assume that S is ﬁnite and non-empty, and this case has been
(cid:3)

handled already.

6∈

We record two curious consequences for the special case of one-dimensional

solenoids.

Corollary 5. The function FS is rational if and only if the associated zeta
function is rational.

Proof. The proof above shows that if FS is rational then fS(n) = an
with a >
by Lemma 1.

bn
1−az . The other implication is covered
(cid:3)

> 1, in which case ζθ(z) = 1−bz

−

b

|

|

Corollary 6. If FS has radius of convergence 1, then FS has the unit circle as
a natural boundary.

Proof. The theorem above shows that if FS is rational, then fS(n) = an
bn,
a < 1. Thus, FS having
where a >
radius of convergence 1 implies that FS is irrational, and the result follows from
(cid:3)
the P´olya–Carlson Theorem itself.

> 1, so FS has radius of convergence 1

−

b

|

|

As an example of Corollary 6, consider the case where

S is ﬁnite and
non-empty, so fS(n) grows polynomially in n (as fS corresponds to a sequence
of periodic point counts for a system of ﬁnite combinatorial rank [4]), and FS
has radius of convergence 1. Then the corollary shows that FS has a natural

(Q)

P

\

7

boundary. Corollary 6 also applies to many of the cases where S is inﬁnite, but
it is not straightforward to exibit examples.

We now turn our attention to ﬁnite S, for which the radius of convergence
of FS is always strictly less than 1. It will be useful to consider certain rational
functions that arise from congruence conditions, especially for our subsequent
work involving Lambert series. The following (a generating function analogue of
the Euler product construction for certain Dirichlet series) is readily established
using a simple application of the inclusion-exclusion principle.

Lemma 7. For a ﬁnite set of rational primes S, the function HS(z) =
where n runs over all positive integers with p ∤ n for all p
function of the form

n>1 zn,
S, is a rational
P

∈

dI zkI
zkI
1

−

,

XI∈I

where
divisible only by primes appearing in S.

(S) is a ﬁnite indexing set, dI ∈ {−

=

I

I

1, 1

, and each kI ∈

}

N is

For a singleton set, we write more brieﬂy H{p} = Hp. Thus, for example,

H3(z) =

1

z −

1

z

−

z3

−

z3 .

The next example is a simpliﬁed account of the case considered by Everest,
Stangoe and the third author [5]. It gives a simple illustration of the irrational
case in Theorem 4, and the functional equation found may be used to show the
existence of a natural boundary in this case.

Example 8. For r = 2, consider F{2,3}, which is the ordinary generating func-
6 ]. For
tion for the periodic point sequence for the map dual to x
this simple example, we can establish a functional equation to show that F{2,3}
has a natural boundary. Let

2x on Z[ 1

7→

F (z) =

2n

|

1

|3zn,

−

Xn>1

F (z). Since F has radius of convergence 1, showing
so that F{2,3}(z) = F (2z)
that the unit circle is a natural boundary for F is enough to prove that the
circle

= 1

−

z

|

|

2 is a natural boundary for F{2,3}. Since
1
3

|3zn +

F (z) =

n

|

zn,

X2∤n
3 G(z2) + H2(z), where G(z) =

X2|n

we have F (z) = 1
since H2 is rational, it is enough to show that G has the natural boundary
to establish this for F . Writing n = 3ek, where e > 0 and 3 ∤ k, gives

|3zn. Furthermore,
= 1

n>1 |

P

n

z

|

|

G(z) =

1
3e

Xe>0

z3ek =

X3∤k

Xe>0

1

3e H3(z3e

) = H3(z) +

1

3e H3(z3e+1

).

1
3

Xe>0

8

It follows that G(z) = H3(z) + 1
3 G(z3). Using this functional equation in-
ductively, we deduce that there are dense singularites of G on the unit circle,
occuring at 3e-th roots of unity, e

N.

∈

In general, it is diﬃcult to establish functional equations of the same sort to
demonstrate a natural boundary. However, for ﬁnite sets S, we are nonetheless
able to identify distinguished singularites on the circle of convergence for FS
that lead to a natural boundary, by means of the following calculation.

S, and let F (z) =

Theorem 9. Let S be a ﬁnite set of rational primes such that
rn
all p
such that for any q
many values of δ,

|p = 1 for
|Szn. Then there is a constant E(S) > 0
−
Z[1/q], with the possible exception of ﬁnitely

n>1 |
S and any δ
P

∈

∈

∈

1

r

|

as λ

→

1− whenever

δ

|

F (λ exp(2πδi))

| → ∞

|
|q > qE(S).

Proof. Let mp denote the multiplicative order of r modulo p for any prime p
n by Lemma 2. Let T
in S, and note that
comprise the set of primes in S together with all those that divide mp for
some p

= 1 if and only if mp |

S. Choose δ

Z[1/q] with

|p 6

rn

−

1

|

∈

∈

ordq(δ) > E(S) = 1 + max
{

−

ordt(mp) : t

T, p

S

}

∈

∈

and set E =

ordq(δ)

−

−

1. We wish to consider the behaviour of F (z) when

z = λ exp(2πδi)

and λ
Let

→

1−. To do this, we will split up the sum deﬁning F as follows.

J =

p∈T pep : 0 6 ep < E for all p

J, let N (j) denote the set of positive integers n such that

nQ

T

∈

o

and for any j

∈

ordp(n) = ordp(j)

for all p
partition of N. Notice that

j and ordp(n) > E for all p

|

T with p ∤ j, so that

N (j)

}j∈J forms a

{

∈

n for some n

mp |
S. Furthermore, if we deﬁne

N (j)

∈

⇐⇒

for any p

∈

then by Lemma 2, for all n

S(j) =

p

{

∈

S : p ∤ j and mp |
N (j),

∈

mp |

n for all n

N (j)

∈

n for some n

N (j)
}

,

∈

rn

|

1

|S = cj|

n

|S(j)

−

9

for some non-negative rational constant cj. Hence, we can write

F (z) =

=

Xj∈J Xn∈N (j)
cj

Xj:S(j)6=∅

n

cj|

|S(j)zn

n

|S(j)zn

|

+

cj

zn.

Xj:S(j)=∅

Xn∈N (j)

Xn∈N (j)
G(z)

|

{z

}

The second series on the right-hand side (given by summands for which S(j)
is empty) is a rational function with radius of convergence 1 by Lemma 7,
so has only ﬁnitely many singularities on the circle of convergence
= 1.
Therefore, for all but ﬁnitely many choices of δ
Z[1/q], this second series is
1−. From now on assume that δ has been chosen so as to avoid
bounded as λ
these singularities. To demonstrate the required conclusion of the theorem, it
1−. For ease of notation, we now
is suﬃcient to show that
as λ
omit the clause S(j)
J, let

→
| → ∞
= ∅ when writing G(z).

For any j

G(z)

→

∈

z

|

|

|

∈

U (j) =

p∈S(j) pep : ep > E for all p

and

nQ

∈

S(j)

,

o

j′ = j

pE.

Yp∈T \S(j):p∤j

N (j) can be written uniquely in the form n = uj′k with u

Note that any n
in U (j) and p ∤ k for all p

∈

S′(j) = S(j)

∈

G(z) =

j
X

Xu∈U(j)

∪ {
cj
u

j

. Hence,

}
|
k,
zuj

′

p : p

Xk

(5)

S′(j). Consider
where k runs through all positive integers with p ∤ k for all p
k
ﬁrst the terms in the series for which ordq(uj) > E. In this case, zuj
1−.
and the inner sum comprises strictly positive real terms, and diverges as λ
To complete the proof, we will show that the sum of the remaining terms in the
series for G(z) is bounded. For these terms, we have ordq(uj) 6 E.

k = λuj

→

∈

First suppose q ∤ uj, so q

S′(j).
Using Lemma 7 for the corresponding terms of G(z), the inner sum in (5) may
be written as HS′(j)(zuj
). Moreover, the rational expression given in Lemma 7
shows that

S(j) and q ∤ j, which implies that q

6∈

6∈

′

′

′

HS′(j)(zuj

|

6

′

)
|

1
zuj′kI

1

,

(6)

|
S′(j), ordq(uj′kI ) = ordq(uj′) = E. Thus there is a con-

XI∈I(S′(j))

−

|

and since q
6∈
stant M (δ, j) > 0 such that

1

|

−

′

kI

zuj

|

> M (δ, j).

10

6
Therefore, using (5) and (6), the sum of terms of G(z) for which q ∤ uj is
bounded in absolute value by

(S′(j))
cj|I
|
M (δ, j)u

=

j
X

j
X

Xu∈U(j)

cj|I

(S′(j))
|

M (δ, j)

pE(1

1

−

.

1/p)

Yp∈S(j)

It remains to consider the terms of G(z) for which 0 < ordq(uj) < E. In
, and

S′(j). Let S′′(j) = S′(j)

q

this case, ordq(uj) = ordq(j) > 0, so q
notice that we may write

∈

\ {

}

HS′(j)(w) = HS′′(j)(w)

−

HS′′(j)(wq)
wkI

wqkI

Once again, for the terms of G(z) with 0 < ordq(uj) < E, the inner sum

=

=

XI∈I(S′′(j))

dI

dI

XI∈I(S′′(j))
(S′′(j)).

∈ I

1

wkI −

1

−

−
wkI + w2kI +

wqkI

(cid:19)

+ w(q−1)kI

· · ·
wqkI

1

−

(cid:18)

(cid:18)

(7)

,

(cid:19)

), and using (7) we obtain the bound

HS′(j)(zuj

|

6

′

)
|

1
−
zuj′qkI

q

1

|

−

.

|

XI∈I(S′′(j))

ordq(uj′qkI ) = 1 + ordq(uj) 6 E,

(8)

where, q ∤ kI for all I

′

in (5) is HS′(j)(zuj

Furthermore, since

> M (δ, j). Just as before
there is a constant M (δ, j) > 0 such that
we can use (5) and (8), to obtain a bound for the remaining terms of G(z). (cid:3)

−

1

|

|

′

qkI

zuj

Corollary 10. If S is ﬁnite and FS is irrational, then the circle of convergence
of FS is a natural boundary for the function.

Proof. Exactly as in the proof of Theorem 4, and without loss of generality,
we can assume that fS(n) is given by (2). Then, as in Example 8, write

FS(z) = F (az)

F (bz),

−
where F is given by Theorem 9. Since a >
as a natural boundary, this shows that FS has the circle
boundary.

and since F has the unit circle
= 1
a as a natural
(cid:3)

z

b

|

|

|

|

In the next section we will give an alternative proof of Corollary 10 for
higher-dimensional solenoids based on the P´olya–Carlson Theorem. However,
this method does not explicitly reveal why the natural boundary occurs in the
way that Theorem 9 does.

To conclude this section, we consider the occurrence of natural boundaries
for certain inﬁnite sets of primes S. We begin with the following application of
Fabry’s gap Theorem (see Segal [7, Sec. 6.4]).

11

Lemma 11. Let a > 1 and let g(n) be an integer-valued sequence satisfy-
ing g(n) 6 an for all n > 1. Suppose that g(n) does not satisfy a linear
recurrence and suppose that for every real number s > 1 there is a sequence
such that g(n) < sn
of natural numbers n1 < n2 <
n>1 g(n)zn
for n
6∈ {
admits the circle

. Then there is some R
}
∈
= R as its natural boundary.
|

→ ∞
[ 1
a , 1] such that

n1, n2, . . .
z

with nj/j

· · ·

|

P

Proof. Let

R−1 = lim sup
n→∞

g(n)1/n

and notice that 1
a
mediately gives us the result. Let s
numbers n such that g(n) < sn, and write
in the natural numbers. By assumption nj/j

6 R 6 1. If R = 1, then the P´olya–Carlson theorem im-
R ), let N denote the set of natural
for the complement of N
n1, n2, . . .

}
. Let

(1, 1

∈

{

→ ∞

and

G(z) =

g(n)zn

Xn>1

GN (z) =

g(n)zn.

Then GN has radius of convergence at least 1
s , which is strictly greater than R.
GN (z) that lie on the circle of radius R
Hence the set of singularities of G(z)
is identical to the set of singularities of G(z) on the circle of radius R. However

−

Xn∈N

G(z)

−

GN (z) =

g(nj)znj

j
X

has the circle of radius R as its natural boundary by Fabry’s gap Theorem. (cid:3)
|p = 1. Then there is an

Lemma 12. Let p be a rational prime such that
integer constant A depending only on r such that

r

|

rn

|

1

|

−

−1
p <

(cid:18)

log(n)
n

+

ℓp log(A)
n

n

,

(cid:19)

where ℓp denotes the smallest natural number n for which

|p < 1
2 .
−
|p < 1, so ℓp = mp,
1
Proof. First note that if p > 2,
where mp is as in Lemma 2, but this is not the case if p = 2. If n is not a
−1
p 6 2, by Lemma 2 and Remark 3, so the result
multiple of ℓp, then
is immediate. For n a multiple of ℓp, write n = ℓppek where p ∤ k and e > 0.
Then, by Lemma 2 and Remark 3,

|p < 1/2

⇐⇒ |

|
1

rn

rn

rn

rn

−

−

−

1

1

|

|

|

1

rn

p 6 ℓp|
where A is the height of r (so A is an integer constant depending only on r and
is independent of p). Furthermore,

−1
p pe 6 Aℓp pe,

−1
p =

rℓp

−

−

−

−1

1

1

|

|

|

|

|

rℓppek

Aℓp pe =

(cid:18)

e log(p) + ℓp log(A)
n

n

,

(cid:19)

12

giving the desired result since e log(p) 6 log(n).

(cid:3)

Theorem 13. Let S be a set of primes such that
is inﬁnite and satisﬁes

P

(Q)

\

S =

{

p1 < p2 <

· · · }

−→ ∞
. Then FS admits some circle of radius R 6 1 as its natural boundary.

as n

→ ∞

log(pn+1)
pn

Proof. Let T =
on S,
r
product formula.

(Q)
|p = 1 for all p

P

|

\
∈

p1 < p2 < . . .
S =
T . Furthermore fS(n) =

. By our earlier assumptions
−1
T by the Artin

rn

1

{

}

|

−

|

Let s > 1 and let C be a natural number with 2 log(A)/C < log(s)/2,
where A is the constant appearing in Lemma 12. For each k, we let ℓk denote
|pj < 1/2. Note that Aℓk > pk
the smallest natural number such that
and so ℓk > log(pk). On the other hand, ℓk 6 pk −

1, when pk 6

= 2. Since

rℓk

−

1

|

pk = o(log(pk+1))

.
and ℓk+1 > log(pk+1), we see that ℓk+1/ℓk → ∞

Assume that k is large enough to ensure that ℓi > Cℓi−1 for i > k and

ℓk−1 > max

Cℓ1, . . . , Cℓk−2}
1

.

{
ℓk−1, . . . , ℓk −
{
rn
|
−
rn

Let n be a natural number in
Then we have fS(n) =
Note that if n is not a multiple of ℓi then
of ℓi then
Hence

.
}
−1
pi , since pi cannot divide fS(n) for i > k.
i<k |
−1
> 1/2; if n is a multiple
pi
|
i , where si 6 log(n)/n + ℓi log(A)/n, by Lemma 12.

that is not in

Q
6 sn

ℓk−1j : j 6 C

−1
pi

rn

−

−

1

}

{

1

1

|

|

|

log(fS(n))
n

6

log(n)
n

+

ℓi log(A)
n

6

k log(n)
n

+

ℓi log(A)
n

.

Xi<k (cid:18)
, we see that for n suﬃciently large we must have

Xi<k

(cid:19)

Since ℓi/ℓi−1 → ∞
log(fS(n))
n

k log(n)/n + 2ℓk−1 log(a)/n
k log(n)/n + o(1)

n,
if ℓk−1 |
if ℓk−1 ∤ n.

<

(cid:26)

If n is a multiple of ℓk−1 then we must have n > Cℓk−1 by construction, and
hence in either case we have

log(fS(n))
n

<

k log(n)
n

+

log(s)
2

for k suﬃciently large. We claim that k = o(n/ log(n)). To see this, it is
suﬃcient to show that n = o(k log(k)). But n > ℓk−1 and ℓk−1 > log(pk−1);
moreover, by assumption, log(log(pk−1))) > pk−3 for k suﬃciently large and
since pk−3 is necessarily greater than k for k large, we have

n > ℓk−1 > log(pk−1) > exp(k)

13

for k large, giving the claim. It follows that for k suﬃciently large there are at
for which we have fS(n) > sn. Hence
most C values of n
1
there is some constant B such that

ℓk−1, . . . , ℓk −

∈ {

}

n < ℓk+1 : fS(n) > sn

6 Ck + B.

}|

|{

be those natural numbers with the property that fS(n) > sn;
Let n1 < n2 <
that is, fS(n) > sn if and only if n = ni for some i. Then, given a natural
number i, there is some k such that Ck + B < i 6 C(k + 1) + B. By the remarks
above we have ni > ℓk+1. Thus

· · ·

ni
i

>

ℓk+1

Ck + B + C → ∞

→ ∞

, since we have shown that ℓk > exp(k) for k suﬃciently large. The
as k
result now follows from Lemma 11, taking g(n) = fS(n) and noting that g(n)
(cid:3)
does not satisfy a non-trivial linear recurrence by Theorem 4.

3. Higher-dimensional groups

b

A compact connected abelian group X of dimension d > 1 has a Pontryagin
X that is a subgroup of Qd. For an automorphism θ : X
dual group
X, we
→
use the following periodic point counting formula, taken from [11, Th. 1.1]. As
before, Fθ(n) denotes the number of points ﬁxed by the automorphism θn,
(K)
denotes the set of places of the number ﬁeld K, and for any set of places S
in

|v.
x
Q
Proposition 14. If θ : X
X is an ergodic automorphism of a ﬁnite di-
mensional compact connected abelian group, then there exist algebraic number
Kj, no one
ﬁelds K1, . . . , Kk, sets of ﬁnite places Tj ⊂ P
of which is a root of unity for j = 1, . . . , k, such that

(Kj) and elements ξj ∈

(K), we write

|S =
x

v∈S |

→

P

P

|

Fθ(n) =

k

j=1
Y

ξn
j −

|

1

|

−1
Tj .

(9)

The ﬁelds Kj and sets of places Tj appearing above depend only on X and θ,
and are obtained by considering
X as a module over the Laurent polynomial
ring Z[t±1], where the module structure is given by identifying multiplication
θ (a standard procedure for the study
by t with the application of the dual map
of automorphisms of compact abelian groups, see Schmidt [21] for an overview).
The precise method for obtaining the formula is constructive and is described
in [11, Sec. 4]; it is useful to note from this that Kj = Q(ξj), j = 1, . . . , k. As
in the one-dimensional case, applying the Artin product formula to (9) gives

b

b

Fθ(n) =

k

j=1
Y

ξn
j −

|

1

j ∪Sj ,

|P ∞

14

(10)

j denotes the set of inﬁnite places of Kj and Sj =

where P ∞
worth noting that [11, Rmk. 1] implies that
as θ is an automorphism. The main result of this section is the following.

P
ξj |v = 1 for all v

Tj. It is also
Tj, j = 1, . . . , k,

(Kj)

∈

\

|

Theorem 15. Under the assumptions of Proposition 14, suppose that the prod-
= 1 for all v
uct in (10) only involves ﬁnitely many places and that
ξj|v 6
in P ∞
and j = 1, . . . , k. Then ζθ is either rational or has a natural bound-
ary at its circle of convergence, and the latter occurs if and only if
ξj|v = 1 for
some v

Sj, 1 6 j 6 k.

|

|

j

∈

|

ξj|v 6

= 1 for all v

The condition that

j , j = 1, . . . , k, is equivalent to
the statement that none of the ξj have algebraic conjugates on the unit circle.
Hence, for example, the theorem applies if each ξj is a Pisot number. We
remark that we do not believe the avoidance of conjugates on the unit circle is
necessary for the dichotomy stated in the theorem, but it is essential in the proof
we provide. Nonetheless, we obtain the following generalization of Corollary 10.

∈

P ∞

Corollary 16. If the dimension of X is at most 3 and the product in (10)
comprises ﬁnitely many places, then ζθ is rational or has a natural boundary at
the circle of convergence.

Q
Proof. If the dimension of X is at most 3 then each of the ﬁeld extensions Kj|
has degree at most 3. Therefore, if any algebraic conjugate of any ξj lies on the
unit circle then ξj must be a root of unity. However, this is precluded by the
(cid:3)
hypothesis of Proposition 14.

For the proof of Theorem 15 we use the following.

Lemma 17. Let S be a ﬁnite list of places of algebraic number ﬁelds and, for
each v
S, let ξv be a non-unit root in the appropriate number ﬁeld such
that

∈

ξv|v = 1. Then the function

|

F (z) =

f (n)zn,

Xn>1

1

ξn
v −

v∈S |

where f (n) =

|v for n > 1, has the unit circle as a natural boundary.
Proof. We will use the notation of Lemma 2. First note that F has radius of
convergence 1. For any function G that is analytic inside the unit circle and
which can be analytically continued beyond it, both G′ and z
zG′(z) can
also be analytically continued beyond it.

7−→

Q

Assume, for the purposes of a contradiction, that F has analytic continu-
v∈S ̺v be the sum of all the residue
ation beyond the unit circle. Let ̺ =
degrees, and repeat the process of diﬀerentiating then multiplying by z pre-
cisely ̺ times, beginning with the function F and ﬁnally obtaining the func-
n>1 n̺f (n)zn, which by construction is analytic in a region strictly con-
tion
taining the open unit disc (by our initial observation). So too then is the func-
tion G deﬁned by

P

P

G(z) = C

n̺f (n)zn,

Xn>1

15

where C =

v∈S C−1

v , the constant Cv being given by Remark 3. Note that

Q

lim sup
n→∞

(n̺f (n))1/n = 1,

so G also has radius of convergence 1.

|

1

−

ξn

v n̺v

We claim that Cn̺f (n) is a positive integer for all n > 1. To see this, it is
enough to notice that C−1
|v is a positive integer for all n > 1, which
is shown by Lemma 2. Since G has integer coeﬃcients, radius of convergence 1
and analytic continuation beyond the unit circle, it is a rational function by the
n>1 n̺zn deﬁnes a rational
P´olya–Carlson Theorem. Furthermore, H(z) = C
function, and F is the Hadamard quotient of G by H. Since the sequence of coef-
ﬁcients f = (f (n)) is drawn from a ﬁnitely generated ring over Z, the Hadamard
quotient theorem implies that F is also a rational function. Therefore, f is given
by a linear recurrence sequence.

P

Let pv denote the characteristic of the residue ﬁeld Kv and let q be a rational
S. Proceeding as in the proof of Theo-
prime coprime to all pv for each v
v∈S mvpDv
rem 4, deﬁne n(e) = qe
N.
Then f (kn(e)) = f (n(e)) whenever k is coprime to n(e). Hence, the sequence f
takes on inﬁnitely many values inﬁnitely often, which is not possible for a lin-
ear recurrence sequence by the result of Myerson and van der Poorten [14].
This contradiction means that the assumption that F has analytic continuation
(cid:3)
beyond the unit circle is untenable.

v , where Dv is given by Lemma 2 and e

Q

∈

∈

Proof (of Theorem 15). Let S′

j =

v

{

∈

Sj :

ξj |v 6

|

= 1

}

, let

and let

f (n) =

g(n) =

ξn
j −

|

1

|Sj\S′

j

,

k

j=1
Y

k

ξn
j −

|

1

j .
j ∪S′

|P ∞

j=1
Y

So, Fθ(n) = f (n)g(n) by (10). By the ultrametric property

ξj |

|

n
S′′
j |

ξn
j −

1

|P ∞

j

,

k

g(n) =

j=1
Y
ξj|v > 1

v

{

Sj :

j =

where S′′
. Extending the method of Smale [23] for
toral automorphisms, we can expand the product over inﬁnite places using an
appropriate symmetric polynomial (see for example [10, Lem. 4.1]) to obtain an
expression of the form

∈

}

|

g(n) =

dI wn
I ,

(11)

where

XI∈I
is a ﬁnite indexing set, dI ∈ {−

1, 1

I

and wI ∈

}

C.

16

Yv∈P ∞

j ∪P(Kj )

j=1
Y
wJ |

|

f (n)(wI z)n
n

.



Moreover, since

= 1 for all v

|
term wJ in the expansion (11), for which

∈

ξj|v 6

P ∞

j , j = 1, . . . , k, there is a dominant

k

k

=

wJ |

|

ξj |S′′

j

|

Yv∈P ∞

j

max

ξj|v, 1

}

{|

=

and
given by [8]). Furthermore, by (11),

for all I

wJ |

>

|

|

= J (note that log

j=1
Y
wI |

max

{|

ξj|v, 1

}

,

is the topological entropy, as

ζθ(z) = exp

dI

Xn>1





XI∈I

S′
If Sj \
that ζθ is rational.

j = ∅ for all j = 1, . . . , k, then f (n)



1, and it follows immediately

≡

Now suppose that Sj \

S′
j 6

only exhibit a natural boundary at the circle of convergence for

= ∅ for some j. As noted in Lemma 1, we need

dI

f (n)(wI z)n

Xn>1
to exibit one for ζθ(z). Moreover, lim supn→∞ f (n)1/n = 1, so for each I
the series

XI∈I

,

∈ I

f (n)(wI z)n

Xn>1
−1, and since

has radius of convergence
this means that it suﬃces to show that the circle of convergence
is a natural boundary for
when
already been dealt with by Lemma 17.

= J,
−1
wJ |
n>1 f (n)(wI z)n. But this is the case precisely
n>1 f (n)zn has the unit circle as a natural boundary, and this has
(cid:3)

−1 for all I
=
z

−1 <

wJ |

wI |

wI |

P

|

|

|

|

|

|

P

We conclude with the following example.

b

b

→

→

X ֒

Q2. Consider
X dual to multiplication by the matrix A = ( 2 1
1 1 )
X. In the case X = T2, θ is the well-known cat map which has dynamical

Example 18. Suppose X is a two dimensional solenoid, so
an automorphism θ : X
on
zeta function

ζθ(z) =

(1
−
ξz)(1
−
where ξ = (3 + √5)/2 and η = ξ−1 = (3
√5)/2. More generally, the
method of [11, Sec. 4] shows that there are natural Z[ξ±1]-module embed-
dings Z[ξ±1 ] ֒
X is considered as a Z[ξ±1]-module by
identifying multiplication by A with multiplication by ξ. Dynamically, this
means that the cat map on T2 is always an algebraic factor of (X, θ). Further-
b
more, the places appearing in (10) are a subset of
(Q(ξ)) and, by
expanding the product over inﬁnite places, this formula simpliﬁes to

Q(ξ), where

∞(Q(ξ))

(12)

X ֒

∪ P

z)2

ηz)

→

→

(1

−

−

P

b

,

Fθ(n) = (ξn + ηn

ξn

2)
|

1

|S,

−

−

17

6
6
X under
where S is the set of places v
∈ P
the natural embedding
Q(ξ). In the case S = ∅, ζθ is given by (12). In
X ֒
any other case when S is ﬁnite, ζθ is shown to have a natural boundary on the
circle

|·|v is unbounded on

= η by Theorem 15.

(Q(ξ)) for which

→

b

z

b

|

|

References

[1] J. Buzzi, ‘Some remarks on random zeta functions’, Ergodic Theory Dynam.

Systems 22 (2002), no. 4, 1031–1040.

[2] F. Carlson, ‘ ¨Uber ganzwertige Funktionen’, Math. Z. 11 (1921), no. 1-2,

1–23.

[3] V. Chothi, G. Everest, and T. Ward, ‘S-integer dynamical systems: peri-

odic points’, J. Reine Angew. Math. 489 (1997), 99–132.

[4] G. Everest, R. Miles, S. Stevens, and T. Ward, ‘Dirichlet series for ﬁnite
combinatorial rank dynamics’, Trans. Amer. Math. Soc. 362 (2010), no. 1,
199–227.

[5] G. Everest, V. Stangoe, and T. Ward, ‘Orbit counting with an isometric
direction’, in Algebraic and topological dynamics, in Contemp. Math. 385,
pp. 293–302 (Amer. Math. Soc., Providence, RI, 2005).

[6] G. Everest, A. van der Poorten, I. Shparlinski, and T. Ward, Recurrence
sequences, in Mathematical Surveys and Monographs 104 (American Math-
ematical Society, Providence, RI, 2003).

[7] F. Grunewald and D. Segal, ‘Decision problems concerning S-arithmetic

groups’, J. Symbolic Logic 50 (1985), no. 3, 743–772.

[8] D. A. Lind and T. Ward, ‘Automorphisms of solenoids and p-adic entropy’,

Ergodic Theory Dynam. Systems 8 (1988), no. 3, 411–419.

[9] A. Manning, ‘Axiom A diﬀeomorphisms have rational zeta functions’, Bull.

London Math. Soc. 3 (1971), 215–220.

[10] R. Miles, ‘Zeta functions for elements of entropy rank-one actions’, Ergodic

Theory Dynam. Systems 27 (2007), no. 2, 567–582.

[11] R. Miles,

‘Periodic points of endomorphisms on solenoids and related

groups’, Bull. Lond. Math. Soc. 40 (2008), no. 4, 696–704.

[12] R. Miles, M. Staines, and T. Ward, Dynamical invariants for group auto-

morphisms. http://arxiv.org/abs/1306.6030.

[13] P. Moss, The arithmetic of realizable sequences (Ph.D. thesis, Univ. of East

Anglia, 2003).

18

[14] G. Myerson and A. J. van der Poorten, ‘Some problems concerning recur-
rence sequences’, Amer. Math. Monthly 102 (1995), no. 8, 698–705.

[15] A. Pakapongpun and T. Ward, ‘Orbits for products of maps’, Thai J. Math.

(2013). To appear.

[16] G. P´olya, ‘ ¨Uber gewisse notwendige Determinantenkriterien f¨ur die Fort-
setzbarkeit einer Potenzreihe’, Math. Ann. 99 (1928), no. 1, 687–706.

[17] A. J. v. d. Poorten, ‘Solution de la conjecture de Pisot sur le quotient de
Hadamard de deux fractions rationnelles’, C. R. Acad. Sci. Paris S´er. I
Math. 306 (1988), no. 3, 97–102.

[18] Y. Puri and T. Ward, ‘Arithmetic and growth of periodic orbits’, J. Integer

Seq. 4 (2001), no. 2, Article 01.2.1, 18 pp.

[19] D. Ramakrishnan and R. J. Valenza, Fourier analysis on number ﬁelds, in

Graduate Texts in Mathematics 186 (Springer-Verlag, New York, 1999).

[20] R. Rumely, ‘Notes on van der Poorten’s proof of the Hadamard quotient
theorem. I, II’, in S´eminaire de Th´eorie des Nombres, Paris 1986–87, in
Progr. Math. 75, pp. 349–382, 383–409 (Birkh¨auser Boston, Boston, MA,
1988).

[21] K. Schmidt, Dynamical systems of algebraic origin, in Progress in Mathe-

matics 128 (Birkh¨auser Verlag, Basel, 1995).

[22] S. L. Segal, Nine introductions in complex analysis, in North-Holland Math-
ematics Studies 208 (Elsevier Science B.V., Amsterdam, revised ed., 2008).

[23] S. Smale, ‘Diﬀerentiable dynamical systems’, Bull. Amer. Math. Soc. 73

(1967), 747–817.

[24] T. Ward, ‘Dynamical zeta functions for typical extensions of full shifts’,

Finite Fields Appl. 5 (1999), no. 3, 232–239.

[25] A. Weil, Basic number theory, in Die Grundlehren der mathematischen
Wissenschaften, Band 144 (Springer-Verlag New York, Inc., New York,
1967).

19

