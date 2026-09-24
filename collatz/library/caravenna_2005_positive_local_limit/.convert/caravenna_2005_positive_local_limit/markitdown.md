5
0
0
2

v
o
N
5

]

R
P
.
h
t
a
m

[

2
v
2
8
1
6
0
4
0
/
h
t
a
m
:
v
i
X
r
a

A LOCAL LIMIT THEOREM FOR RANDOM WALKS
CONDITIONED TO STAY POSITIVE

FRANCESCO CARAVENNA

Abstract. We consider a real random walk Sn = X1 + . . . + Xn attracted (without
centering) to the normal law: this means that for a suitable norming sequence an we
have the weak convergence Sn/an ⇒ ϕ(x)dx, ϕ(x) being the standard normal density. A
local reﬁnement of this convergence is provided by Gnedenko’s and Stone’s Local Limit
Theorems, in the lattice and nonlattice case respectively.

Now let Cn denote the event (S1 > 0, . . . , Sn > 0) and let S+

n denote the random
n /an ⇒ ϕ+(x)dx, where ϕ+(x) :=
variable Sn conditioned on Cn: it is known that S+
x exp(−x2/2)1(x≥0). What we establish in this paper is an equivalent of Gnedenko’s and
Stone’s Local Limit Theorems for this weak convergence. We also consider the particular
case when X1 has an absolutely continuous law: in this case the uniform convergence of
n /an towards ϕ+(x) holds under a standard additional hypothesis, in
the density of S+
analogy to the classical case. We ﬁnally discuss an application of our main results to the
asymptotic behavior of the joint renewal measure of the ladder variables process. Unlike
the classical proofs of the LLT, we make no use of characteristic functions: our techniques
are rather taken from the so–called Fluctuation Theory for random walks.

1. Introduction and results

1.1. The nonlattice case. Let Sn = X1 + . . . + Xn be a real random walk attracted
(without centering) to the normal law. This means that
is an IID sequence of real
random variables, and for a suitable norming sequence an we have the weak convergence

Xk}
{

Sn/an ⇒
This is the case for example when E(X1) = 0 and E(X 2
by the Central Limit Theorem.

ϕ(x) dx ,

ϕ(x) :=

e−x2/2 .

1
√2π
1 ) =: σ2

(1.1)

(0,

∈

∞

) with an := σ√n,

We recall that, by the standard theory of stability [10,

XVII.5], for equation
§
(1.1) to hold it is necessary and suﬃcient that E(X1) = 0, that the truncated variance
V (t) := E(X 2
for
every c > 0) and that the sequence an satisfy the condition a2

1 1(|X1|≤t)) be slowly varying at

→
nV (an) as n

(that is V (ct)/V (t)

IX.8 &
§

1 as t

→ ∞

∞

.

n ∼

→ ∞

For the moment we assume that the law of X1 is nonlattice, that is not supported in
R, c > 0. Then a local reﬁnement of (1.1) is provided by Stone’s Local

(b + cZ) for any b
Limit Theorem [16, 17], that in our notations reads as (cf. [2,

∈

8.4])
§
(n

→ ∞

) ,

(1.2)

an P

Sn ∈

[x, x + h)

= h ϕ(x/an) + o(1)

uniformly for x

(cid:1)
In this paper we consider the asymptotic behavior of the random walk

R and h in compact sets in R+.

∈

(cid:0)

to stay positive. More precisely, let

Sn}
{
Cn := (S1 > 0, . . . , Sn > 0) and let S+

conditioned
n denote the

2000 Mathematics Subject Classiﬁcation. 60G50, 60F05, 60K05.
Key words and phrases. Local Limit Theorem, Random Walks, Renewal Theory, Fluctuation Theory.
1

2

FRANCESCO CARAVENNA

random variable Sn under the conditional probability P(
an analogous weak convergence result for S+
n /an, namely
ϕ+(x) := x e−x2/2 1(x≥0) .

ϕ+(x) dx ,

S+
n /an ⇒

· | Cn): if (1.1) holds then one has

(1.3)

This is an immediate consequence of the fact [13, 3, 6] that, whenever (1.1) holds, the
to the standard
whole process
Brownian meander process

S⌊nt⌋/an}t∈[0,1] under P(
{
t }t∈[0,1], and ϕ+(x) dx is the law of B+
B+
{

· | Cn) converges weakly as n

→ ∞
1 , cf. [15].

Our main result is an analogue of Stone’s LLT for the weak convergence (1.3).

Theorem 1. If X1 is nonlattice and (1.1) holds, then

an P

[x, x + h)

Sn ∈
R and h in compact sets in R+.
(cid:12)
(cid:0)
(cid:12)

Cn

(cid:1)

= h ϕ+(x/an) + o(1)

uniformly for x

∈

(n

) ,

→ ∞

(1.4)

The main diﬃculty with respect to the classical case is given by the fact that under
the conditional probability P(
are no longer inde-
· | Cn) the increments of the walk
pendent. This is a major point in that the standard proof of Stone’s LLT relies heavily
on characteristic functions methods. As a matter of fact, we make no use of characteristic
functions: our methods are rather of combinatorial nature, and we make an essential use of
the so–called Fluctuation Theory for random walks. The core of our proof consists in ex-
pressing the law of Sn under P(
Sk}0≤k≤n under
{
the unconditioned measure P, to which Stone’s LLT can be applied. Thus our “Positive
LLT” is in a sense directly derived from Stone’s LLT.

· | Cn) as a suitable mixture of the laws of

Xk}
{

We point out that our methods may in principle be applied to the case when the random
walk is attracted to a generic stable law (the analogue of (1.3) in this case is also provided
by [6]), so that it should be possible to obtain an equivalent of Theorem 1 in this general
setting.

an
c

1.2. The lattice case. Let us consider now the lattice case: we assume that X1 is sup-
ported in (b + cZ), for the least such c. In this case the local version of (1.1) is given by
Gnedenko’s Local Limit Theorem [2,

8.4], which says that
§

P

Sn = bn + cx

= ϕ

(bn + cx)/an

+ o(1)

(n

) ,

→ ∞

(1.5)

uniformly for x

(cid:0)
Z.

∈

(cid:1)

(cid:0)

(cid:1)

We can derive the local version of (1.3) also in this setting.

Theorem 2. If X1 is lattice with span 1 and (1.1) holds, then

an
c

P

Sn = bn + cx

uniformly for x

Z.

(cid:0)
∈

= ϕ+

(bn + cx)/an

+ o(1)

(n

) ,

→ ∞

(cid:0)

(cid:1)

Cn

(cid:1)

(cid:12)
(cid:12)

The proof is omitted since it can be recovered from the proof of Theorem 1 with only

slight modiﬁcations (some steps are even simpler).

LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

3

1.3. The density case. When the law of X1 is absolutely continuous with respect to
Lebesgue measure and (1.1) holds, one may ask whether the density of Sn/an converges
to ϕ(x) in some pointwise sense. However, it is easy to build examples [11,
46] satisfying
§
(1.1), such that for every n the density of Sn/an is unbounded in any neighborhood of 0:
therefore without some extra–assumption one cannot hope for convergence to hold at each
point. Nevertheless, if one looks for the uniform convergence of the density, then there is
a simple condition which turns out to be necessary and suﬃcient.

Assumption 1. The law of X1 is absolutely continuous, and for some k
fk(x) of Sk is essentially bounded: fk(x)

L∞(R, dx).

∈

N the density

∈

It is easy to see that if this assumption holds, then for large n the density fn(x) ad-
mits a bounded and continuous version. A proof that Assumption 1 yields the uniform
convergence of the (continuous versions of the) density of Sn/an towards ϕ(x), namely

sup
x∈R

anfn(anx)

ϕ(x)

−

0

→

(n

) ,

→ ∞

can be found in [11,
convergence to hold is evident.

46]. On the other side, the necessity of Assumption 1 for the above
§

(cid:12)
(cid:12)

(cid:12)
(cid:12)

We can derive a completely analogous result for S+
n .

Theorem 3. Assume that X1 satisﬁes Assumption 1, and that (1.1) holds. Then:

(1) S+

n has an absolutely continuous law, whose density f +
uous (except at x = 0) for large n;

n (x) is bounded and contin-

(2) the (continuous version of the) density of S+
anf +

ϕ+(x)

n (anx)

n /an converges uniformly to ϕ+(x):
0

(n

) .

−

→

→ ∞

sup
x∈R

(cid:12)
This Theorem can be proved following very closely the proof of Theorem 1: in fact
(cid:12)
n (x), that can be shown

equation (3.1) in Section 3 provides an explicit expression for f +
to converge to ϕ+(x) with the very same arguments given in Section 4.

(cid:12)
(cid:12)

1.4. Asymptotic behavior of the ladder renewal measure. As a by–product of the
Local Limit Theorems described above, we have a result on the asymptotic behavior of
the renewal measure of the ladder variables process. For simplicity we take the arithmetic
setting, assuming that X1 is supported by Z and it is aperiodic, but everything works
similarly in the general lattice and nonlattice cases. The renewal mass function u(n, x) of
the ladder variables process is deﬁned for n
∞

N, x

Z by

∈

∈

u(n, x) :=

P

Tr = n, Hr = x

= P

n is a ladder epoch, Sn = x

,

(1.6)

r=0
X

(cid:0)

(cid:1)

(cid:0)

(cid:1)

(Tk, Hk)
}
{

where
is the (strict, ascending) ladder variables process associated to the ran-
dom walk (the deﬁnitions are given in Section 2). Generalizing some earlier result of [14],
in [1] it has been shown that, for

0,

xn}
{
1)
U (xn −

∼

such that xn/an →
1
Sn = xn
n

P

U (xn −

1)

(n

) ,

→ ∞

(1.7)

r=0 P(Hr ≤

where U (x) :=
x) is the distribution function of the renewal measure
associated to the ladder heights process (as a matter of fact, the proof of (1.7) given in [1]
is carried out under the assumption that E(X 2
, but it can be easily extended to the
general case).

1 ) <

P

∞

(cid:0)

(cid:1)

u(n, xn)

∼

1
√2π n an
∞

4

FRANCESCO CARAVENNA

With the methods of the present paper we are able to show that the same relation is

valid for x = O(an), with no further restriction on X1 other than the validity of (1.1).

∈

1
n

Theorem 4. Let X1 be arithmetic with span 1 and such that equation (1.1) holds. Then
for x

Z

u(n, x) =

P

Sn = x

U (x

1)

1 + o(1)

−

(n

) ,

→ ∞

(1.8)

uniformly for x/an ∈

[ε, 1/ε], for every ﬁxed ε > 0.

(cid:0)

(cid:1)

(cid:0)

(cid:1)

The proof of this theorem is a direct consequence of Theorem 2: the details are worked

out in Section 2.5.

as n

Notice that in the r.h.s. of (1.8) we could as well write U (x) instead of U (x

x
→ ∞
has the stronger result that equation (1.8) holds uniformly for x/an ∈
ﬁxed K > 0.

1), since
. Also observe that putting together equation (1.7) with Theorem 4 one
[0, K], for every

→ ∞

−

We point out that Theorem 4 has been obtained also in [4], where the authors study

random walks conditioned to stay positive in a diﬀerent sense.

1.5. Outline of the paper. The exposition is organized as follows: in Section 2 we recall
some basic facts on Fluctuation Theory and stable laws, and we set the relative notation;
we also give the proof of Theorem 4. The rest of the paper is devoted to the proof of
Theorem 1, which has been split in two parts. The ﬁrst one, in Section 3, contains the
core of the proof: using Fluctuation Theory we obtain an alternative expression for the
law of S+
n , see equation (3.1), and we prove a crucial weak convergence result connected
to the renewal measure of the ladder variables process. Then in Section 4 we apply these
preliminary results, together with Stone’s LLT, to complete the proof. Finally, some minor
points have been deferred to the appendix.

2. Fluctuation Theory and some applications

In this section we are going to recall some basic facts about Fluctuation Theory for
random walks, especially in connection with the theory of stable laws, and to derive some
preliminary results. Standard references on the subject are [10] and [2].

1 as n

Ln nα as n

2.1. Regular variation. A positive sequence dn is said to be regularly varying of index
R (we denote this by dn ∈
, where Ln is slowly varying
α
∈
at
= 0, up to
in that L⌊tn⌋/Ln →
∞
asymptotic equivalence we can (and will) always assume [2, Th.1.5.3] that dn = d(n), with
) a continuous, strictly monotone function, whose inverse will be denoted by d−1(
d(
).
·
·
Observe that if dn ∈

, for every t > 0. If dn ∈

Rα) if dn ∼
→ ∞

R1/α and 1/dn ∈

Let us recall two basic facts on regularly varying sequences that will be used a number
of times in the sequel. The ﬁrst one is a uniform convergence property [2, Th.1.2.1]: if
dn ∈

Rα then d−1(n)

Rα with α

Rα, then

R−α.

→ ∞

(2.1)
(n
[ε, 1/ε], for every ﬁxed ε > 0. The second basic fact [2, Prop.1.5.8] is

1 + o(1)

→ ∞

) ,

d⌊tn⌋ = tα dn

∈

(cid:0)

(cid:1)

uniformly for t
that if dn ∈

∈

Rα with α >

ndn
α + 1

(n

) .

→ ∞

(2.2)

1, then
n

−

dk ∼

Xk=1

6
LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

5

2.2. Ladder variables and stability. The ﬁrst (strict ascending) ladder epoch T1 of a
random walk Sn = X1 + . . . + Xn is the ﬁrst time the random walk enters the positive half
line, and the corresponding ladder height H1 is the position of the walk at that time:

T1 := inf

n > 0 : Sn > 0
}
{

H1 := ST1 .

Iterating these deﬁnitions one gets the following ladder variables: more precisely, for k > 1
one deﬁnes inductively

Tk := inf

n > Tk−1 : Sn > Hk−1}
{

Hk := STk ,

and for convenience we put (T0, H0) := (0, 0). The weak ascending ladder variables are
deﬁned in a similar way, just replacing > by
in the relations (Sn > 0) and (Sn > Hk−1)
≥
above. In the following we will rather consider the weak descending ladder variables
(T k, H k), which are by deﬁnition the weak ascending ladder variables of the walk
.
Sn}
{−
Observe that, by the strong Markov property, both
}k are bidi-
mensional renewal processes, that is random walks on R2 with step law supported in the
ﬁrst quadrant.

(T k, H k)
{

(Tk, Hk)
{

}k and

It is known that X1 is in the domain of attraction (without centering) of a stable law if
and only if (T1, H1) lies in a bivariate domain of attraction, cf. [12, 7, 8]. This fact will play
a fundamental role in our derivation: let us specialize it to our setting. By hypothesis X1
is attracted to the normal law, that is Sn/an ⇒
ϕ(x) dx, so that by the standard theory
of stability an ∈

R1/2. We deﬁne two sequences bn, cn by
∞

cn := a(bn) ,

(2.3)

log

=

n
√2

m
bn

e−

ρm
m

m=1
X
R2, cn ∈
Z

∈

(dx, dy)

where ρm := P(Sm > 0): then bn ∈
Hn
P
cn (cid:19)

Tn
bn

Z ,

⇒

(cid:18)

,

(cid:1)
where δ1(dy) denotes the Dirac measure at y = 1.

(cid:0)

R1 and we have the weak convergence

=

e−1/2x
√2π x3/2

1(x≥0) dx

·

δ1(dy) ,

(2.4)

Thus the ﬁrst ladder epoch T1 is attracted to the positive stable law of index 1/2, as

for the simple random walk case:

Y,

Tn
bn ⇒

e−1/2x
√2π x3/2
one has a generalized law of large numbers, with norming sequence cn:
8.8]).
§

Hk}
{
1 (that is H1 is relatively stable, cf. [2,

1(x≥0) dx ,

dx

P

=

∈

Y

(cid:0)

(cid:1)

while for
Hn/cn ⇒

We stress that we choose the sequence an to be increasing, and by (2.3) bn and cn
are increasing too. We also recall that the norming sequence bn is sharply linked to the
probability tail of the random variable T1, by the relation

P

T1 > bn

∼ r

2
π

1
n

.

(2.5)

Y , cf. [10,

(cid:1)
In fact, this condition is necessary and suﬃcient in order that a sequence bn be such that
Tn/bn ⇒
Remark 1. It has already been noticed that when the step X1 has ﬁnite (nonzero) variance
and zero mean,

XIII.6].
§

(cid:0)

E

X1

= 0

E

X 2
1

=: σ2

(0,

) ,

∞

∈

(cid:0)

(cid:1)

(cid:0)

(cid:1)

6

FRANCESCO CARAVENNA

by the Central Limit Theorem one can take an = σ√n in order that equation (1.1) holds.
In other words, X1 is in the normal domain of attraction of the normal law. In this case
the ﬁrst ladder height H1 is integrable [5] and the behavior of the tail of T1 is given by
2 E(H1)
σ√2π

1
√n

T1 > n

→ ∞

(n

) ,

P

∼

(cid:0)

XII.7 & Th.1 in
§

cf. [10, Th.1 in
normal domain of attraction of their respective limit law, and one can take
E(H1)2
σ2

cn = E(H1) n

(cid:1)
XVIII.5]. This means that also T1 and H1 belong to the
§

bn =

n2

in order that (2.4) holds (we have used the law of large numbers for H1 and relation (2.5)
for T1).

2.3. An asymptotic result. As an application of the results exposed so far, we derive
the asymptotic behavior of P(
, which will be needed in the sequel. The
connection with Fluctuation Theory is given by the fact that

Cn) as n

→ ∞

Cn :=

S1 > 0, . . . , Sn > 0

=

T 1 > n

.

In analogy to what we have seen for T1, the fact that the random walk is attracted to the
normal law implies that T 1 lies in the domain of attraction of the positive stable law of
index 1/2. Therefore P(
tT 1)) the Laplace
transform of T 1, by standard Tauberian theorems [10, Ex.(c) in

R−1/2, and denoting by ψ(t) := E(exp(

Cn)

−

∈

(cid:0)

(cid:1)

(cid:0)

(cid:1)

P(

Cn)

∼

1
√π

1

−

ψ(1/n)

(n

→ ∞

XIII.5] we have that
§
) .

Now, for ψ(t) we have the following explicit expression [10, Th.1 in
∞
∞

(cid:1)

(cid:0)

ρm
m

e−mt =

log(1

−

−

e−t)

−

log(1

−
−
where ρm := P(Sm ≤

ψ(t)) =

m=1
X

XII.7]:
§
ρm
m

e−mt ,

m=1
X

0). A look to (2.3) then yields the desired asymptotic behavior:

P(

Cn)

∼

1
√2π

b−1(n)
n

(n

) .

→ ∞

(2.6)

2.4. Two combinatorial identities. The power of Fluctuation Theory for the study
of random walks is linked to some fundamental identities. The most famous one is the
so-called Duality Lemma [10,

XII] which can be expressed as
§

P

n is a ladder epoch, Sn ∈
,
(2.7)
where by (n is a ladder epoch) we mean of course the disjoint union
∪k≥0(Tk = n), and
(cid:1)
(cid:0)
by P(A, Z
B). A second important
identity, recently discovered by Alili and Doney [1], will play a fundamental role for us:

(cid:1)
dx) we denote the ﬁnite measure B

Cn, Sn ∈

P(A, Z

dx

dx

7→

∈

∈

(cid:0)

= P

P

Tk = n, Hk ∈
(cid:0)

dx

=

k
n

P

Hk−1 < Sn ≤

Hk, Sn ∈

dx

.

(2.8)

(cid:0)
We point out that both the above identities are of purely combinatorial nature, in the
sense that they can be proved by relating the events on the two sides with suitable one to
one, measure preserving transformations on the sample paths space.

(cid:1)

(cid:1)

LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

7

2.5. Proof of Theorem 4. We recall that by hypothesis ε is a ﬁxed positive number.
We start from the deﬁnition (1.6) of u(n, x): applying the Duality Lemma (2.7) we get

Observe that

u(n, x) = P

Cn, Sn = x

= P

Cn

P

Sn = x

(cid:0)

inf
z∈[ε,1/ε]

(cid:1)

ϕ+(z) > 0

(cid:1)

(cid:0)
inf
z∈[ε,1/ε]

(cid:12)
(cid:0)
(cid:12)
ϕ(z) > 0 ,

.

Cn

(cid:1)

(2.9)

which implies that both Theorem 2 and Gnedenko’s LLT (1.5) hold also in a ratio sense,
namely

P

Sn = x

=

Cn

(cid:0)

P

(cid:12)
(cid:12)
Sn = x

(cid:1)

=

1
an
1
an

ϕ+(x/an)

1 + o(1)

ϕ (x/an)

(cid:0)
1 + o(1)

(cid:1)

(n

)

→ ∞

(n

) ,

→ ∞

P

Sn = x

Cn
(cid:1)
[ε, 1/ε].

(cid:12)
(cid:12)

uniformly for x/an ∈

(cid:0)
[ε, 1/ε]. Since ϕ+(z) = √2π z ϕ(z) for z > 0, it follows that

(cid:1)

(cid:0)

(cid:1)

= √2π

x
an

P

Sn = x

1 + o(1)

(n

) ,

→ ∞

(2.10)

(cid:0)

uniformly for x/an ∈
(2.10) and (2.9) we are left with proving that

The asymptotic behavior of P(

(cid:1)
Cn) is given by (2.6), and comparing equation (1.8) with

(cid:1) (cid:0)

(cid:0)

U (x) = x

b−1(n)
a(n)

1 + o(1)

(n

) ,

→ ∞

uniformly for x/an ∈
renewal measure associated to the ladder height process
1 as n
since Hn/cn ⇒
x
→ ∞

[ε, 1/ε]. We recall that U (x) is the distribution function of the
, which is relatively stable,
c−1(x) as

. Then Theorem 8.8.1 in [2] gives that U (x)

, hence it rests to show that

Hk}
{

→ ∞

∼

(cid:0)

(cid:1)

x
c−1(x)

b−1(n)
a(n) →

1

(n

) ,

→ ∞

uniformly for x/an ∈

[ε, 1/ε], or equivalently, setting x = z an, that

uniformly for z

∈

z b−1(n)

c−1(z a(n)) →
[ε, 1/ε]. However, as c−1(
)
·
z c−1(a(n))
c−1(z a(n))

∈

∼

1

(n

) ,

→ ∞

(n

) ,

→ ∞

R1, by (2.1) we have that

uniformly for z
by the deﬁnition (2.3) of cn.

∈

[ε, 1/ε], and the proof is completed observing that c−1(a(n)) = b−1(n),
(cid:3)

3. Proof of Theorem 1: first part

3.1. A fundamental expression. We are going to use Fluctuation Theory to express
the law of S+

n in a more useful way. For x > 0 and n > 1 we have

n P

(cid:0)

dx

Cn, Sn ∈
n P
=

∞

(2.7)
= n P

n is a ladder epoch, Sn ∈
(cid:1)
(cid:0)
Tr = n, Sn ∈

(2.8)
=

r P

(cid:1)
Hr−1 < x
≤

dx

dx

∞

r=1
X

(cid:0)

(cid:1)

r=1
X

(cid:0)

Hr, Sn ∈

dx

,

(cid:1)

8

FRANCESCO CARAVENNA

where we have used both the combinatorial identities (2.7), (2.8). With a simple manipu-
lation we get

∞

r=1
X

r P

Hr−1 < x

Hr, Sn ∈

≤

(cid:0)

∞

∞

=

P

Hr−1 < x

Xk=0
and using the Markov property

Xr=k+1

(cid:0)

∞

r−1

dx

=

P

Hr−1 < x

r=1
X
(cid:1)
Hr, Sn ∈

Xk=0
dx

≤

∞

(cid:0)
=

Xk=0

(cid:1)

Hr, Sn ∈

≤

dx

(cid:1)

P

Hk < x, Sn ∈

dx

,

(cid:0)

(cid:1)

n−1

dx

=

P

Hk < x, Sn ∈
(cid:0)

Xm=0 Z[0,x)

(cid:0)

(cid:1)

P

Tk = m, Hk ∈

dz

P

Sn−m ∈
(cid:0)

(cid:1)

dx

−

z

.

(cid:1)

In conclusion we obtain the following relation (which is essentially the same as equa-
tion (10) in [1]):
Sn/an ∈

dx

P

∞

P

(cid:0)

=

(cid:12)
1
(cid:12)
nP(
Cn)
b−1(n)
nP(
Cn)
where µn is the ﬁnite measure on [0, 1)

m=0 Z[0,anx)
X

Z[0,1)×[0,x)

=

Xk=0
dµn(α, β) P

(cid:0)

Tk = m, Hk ∈
S⌊n(1−α)⌋
an

(cid:18)

dz

!

(cid:1)
dx

∈

−

) deﬁned by

P

Sn−m ∈

andx

z

−

(cid:0)
β

,

(cid:19)

(cid:1)

(3.1)

Cn
n−1
(cid:1)

Tk
n

,

Hk
an (cid:19)

∈

µn(A) :=

A

,

(3.2)

∈

N and for any Borel set A

(cid:18)(cid:18)
Xk=0
for n
). Notice that µn is nothing but a suitable
[0,
×
rescaling of the renewal measure associated to the ladder variables process. Also observe
k for
that the sum deﬁning µn can be stopped at k = n
every k; hence µn is indeed a ﬁnite measure.

1, since by deﬁnition Tk ≥

[0, 1)

∞

−

⊆

(cid:19)

Before proceeding, we would like to stress the importance of equation (3.1), which is
in a sense the core of our proof. The reason is that in the r.h.s. the conditioning on
Cn
has disappeared: we are left with a mixture, governed by the measure µn, of the laws of
S⌊n(1−α)⌋}α∈[0,1) without conditioning, and the asymptotic behavior of these laws can be
{
controlled with Stone’s Local Limit Theorem (1.2) (if we exclude the values of α close
to 1).

In the following subsection we study the asymptotic behavior of the sequence of measures
, and in the next section we put together these preliminary results to conclude the
µn}
{
proof of Theorem 1.

×

[0,
∞

∞

P

1
b−1(n)

3.2. A weak convergence result. We are going to show that as n
converges weakly to the ﬁnite measure µ deﬁned by
of measure

µn}
{

µ(A) :=

dα dβ

ZA

β
√2π α3/2

e−β2/2α ,

the sequence

→ ∞

(3.3)

for any Borel set A
) (it is easy to check that µ is really a ﬁnite measure, see
below). Since we are not dealing with probability measures, we must be most precise: we
mean weak convergence with respect to the class Cb of bounded and continuous functions

[0, 1)

[0,

∞

⊆

×

LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

9

on R2: µn ⇒
functions Fn, F of the measures µn, µ:
R

h dµn →

µ iﬀ

Fn(a, b) := µn

R
[0, a]

then proving that µn ⇒
[0,
every (a, b)
∞
∈
ﬁxed).

[0, 1]

×

h dµ for every h

Cb. If we introduce the distribution

∈

[0, b]

×

F (a, b) := µ

[0, a]

[0, b]

,

×

µ as n

(cid:0)

→ ∞

] (notice that

is equivalent to showing that Fn(a, b)

F (a, b) for
(cid:1)
is included, because the total mass of µn is not

→

(cid:0)

(cid:1)

Proposition 5. The sequence of measures

µn}
{

converges weakly to the measure µ.

Proof. We start checking the convergence of the total mass:

Fn(1,

) =

∞

1
b−1(n)

P

Tk ≤

n

=:

1
b−1(n)

G(n) ,

(cid:0)
where G(n) is the distribution function of the renewal measure associated to the ladder
epochs process
of
G(n) and that of P(T1 > n), given by [10, Lem. in

. There is a sharp link between the asymptotic behavior as n

Tk}
{

→ ∞

(cid:1)

XIV.3]:
§

G(n)

2
π

1
P(T1 > n)

∼

Since from relation (2.5) we have that

(n

) .

→ ∞

(3.4)

∞

∞

Xk=0

P

T1 > n

2
π

1
b−1(n)

∼ r

(n

) ,

→ ∞

→ ∞

. On the other hand, the check that F (1,

) =

∞

it follows that Fn(1,
2/π is immediate:

∞

)

→

(cid:1)

2/π as n

(cid:0)

p
1

p

F (1,

) =

∞

1
√2π

dα

1
α3/2

∞

dβ β e−β2/2α =

1
√2π

1

dα

1
√α

2
π

.

=

r

0
Z
Since the total mass converges, we claim that it suﬃces to show that

Z

Z

0

0

lim inf
n→∞

µn

(a1, a2]

×

(b1, b2]

≥

µ

(a1, a2]

(b1, b2]

×

(3.5)

(cid:0)
for all 0 < a1 < a2 < 1, 0 < b1 < b2 <
(simple) proof of this claim can be found in Appendix A.

∞

(cid:0)

(cid:1)
, and weak convergence will be proved. The

(cid:1)

Directly from the deﬁnition of µn we have
∞

µn

(a1, a2]

(b1, b2]

=

×

1
b−1(n)

P

Tk
n ∈

(a1, a2],

Hk
an ∈

(cid:0)

(cid:1)
We simply restrict the sum to the set of k such that k/b−1(n)
small ﬁxed positive number, getting

∈

Xk=0

(cid:18)

(b1, b2]

.

(cid:19)
(b1 + ε, b2 −

ε], ε being a

µn

(a1, a2]

(b1, b2]

×

≥

(cid:0)

(cid:1)

1
b−1(n)

Z
Xs∈
b−1(n)

∩(b1+ε,b2−ε]

ξn(s) ,

(3.6)

where

ξn(s) := P

T⌊sb−1(n)⌋
n

∈

(cid:18)

(a1, a2],

H⌊sb−1(n)⌋
an

∈

(b1, b2]

.

(cid:19)

10

FRANCESCO CARAVENNA

By the deﬁnition (2.3) of cn, we have that an = c(b−1(n)): then, using the weak convergence
(2.4) and the uniform convergence property of regularly varying sequences (2.1), it is not
diﬃcult to check that

uniformly for s

ξn(s)

P

Y

→

(cid:18)
ε].
(b1 + ε, b2 −

∈

a1
s2 ,

a2
s2

∈

(cid:18)

(cid:21)(cid:19)

=: ξ(s)

(n

) ,

→ ∞

Observe that the term in the r.h.s. of (3.6) is a Riemann sum of the function ξn(s)
is clearly
over the bounded interval (b1 + ε, b2 −
equibounded and converges uniformly to ξ(s), it is immediate to check that the r.h.s.
of (3.6) does converge to the integral of ξ(s) over (b1 + ε, b2 −

ε]. Since the sequence of functions

ε]. Therefore

ξn(s)
}
{

lim inf
n→∞

µn

(a1, a2]

×

(b1, b2]

(cid:0)
b2−ε

=

ds

a2/s2

(cid:1)
dz

Z
= µ

b1+ε
Z
(a1, a2]

a1/s2
(b1 + ε, b2 −

×

0 relation (3.5) follows.

(cid:0)

b2−ε

b1+ε

≥
Z
e−1/2z
√2π z3/2
,

ε]

ds P

Y

(cid:18)
b2−ε

=

∈

(cid:18)

ds

a1
s2 ,

a2
s2

a2

dt

b1+ε

Z

a1

Z

(cid:21)(cid:19)
s e−s2/2t
√2π t3/2

(cid:1)

(cid:3)

and letting ε

→

4. Proof of Theorem 1: second part

4.1. General strategy. Now we are ready to put together the results obtained in the last
section. We start by rephrasing relation (1.4), which is our ﬁnal goal, in terms of Sn/an,
a form that is more convenient for our purposes: we have to prove that

K > 0

∀

lim sup
n→∞

an

sup
x∈R+, h≤K/an

(cid:20)

P

Sn/an ∈

x + Ih

Cn

−

where Ih := [0, h), and x + Ih := [x, x + h).

(cid:0)

(cid:12)
(cid:12)
(cid:12)

h ϕ+(x)

= 0 ,

(4.1)

(cid:21)

(cid:12)
(cid:12)
(cid:12)

(cid:12)
(cid:12)

(cid:1)

Altough the idea behind the proof is quite simple, our arguments depend on an approx-
imation parameter ε and there are a number of somewhat technical points. In order to
keep the exposition as transparent as possible, it is convenient to introduce the following
N,
notation: given two real functions f (n, x, h, ε) and g(n, x, h, ε) of the variables n
x

(0, 1), we say that f

g if and only if

R+ and ε

R+, h

∈

∈

∈

∈

⋆
∼

K > 0

∀

lim sup
ε→0

lim sup
n→∞

an

sup
x∈R+, h≤K/an

f (n, x, h, ε)

−

(cid:20)

(cid:12)
(cid:12)
With this terminology we can reformulate (4.1) as

g(n, x, h, ε)

= 0 .

(cid:21)

(cid:12)
(cid:12)

Cn
(cid:12)
To obtain a more explicit expression of the l.h.s. of (4.2), we resort to equation (3.1):
(cid:12)

(cid:1)

(cid:0)

P

Sn/an ∈

x + Ih

(4.2)

h ϕ+(x) .

⋆
∼

with an easy integration we get

P

=

x + Ih

Sn/an ∈
(cid:0)
where we have introduced the notation Db
S⌊n(1−α)⌋
an

n (α, β) := P

Gx,h

Cn

(cid:12)
(cid:12)

(cid:1)

(cid:18)

b−1(n)
nP(
Cn)
ZD
a := [0, a)

dµn(α, β)

Gx,h

n (α, β) ,

(4.3)

x+h
1

[0, b), and

b

×

(x

−

∈

β) + Ih

(cid:8)

[0,

∩

∞

.

)
(cid:19)

(cid:9)

(4.4)

b

(4.5)

(4.6)

LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

11

In order to determine the asymptotic behavior of the r.h.s. of (4.3), we recall that:

from (2.6) we have

Cn) →
from Proposition 5 we have that µn ⇒
from Stone’s LLT (1.2) it follows that, for large n,

µ;

b−1(n)
nP(

√2π ;

Gx,h

n (α, β) is close to

•

•
•

x,h(α, β) := h

−
−
α an as n
In fact, the rest of this section is devoted to showing that

G
where we have used that an(1−α) ∼

−
√1

√1

−

(cid:18)

ϕ

α

1

x
√1

β
b
α

,

(cid:19)

, by (2.1).

→ ∞

P

Sn/an ∈

x + Ih

Cn

(cid:0)

(cid:1)

(cid:12)
(cid:12)

√2π

⋆
∼

ZDx

1

dµ(α, β)

G

x,h(α, β) .

It may not be a priori obvious whether this coincides with our goal (4.2), that is whether

ϕ+(x) = √2π

dµ(α, β)

ZDx

1

1

√1

α

−

ϕ

(cid:18)

x
√1

β
α

−
−

.

(cid:19)

(4.7)

Indeed this relation holds true: in fact (4.6) implies the weak convergence of Sn/an under
P(
· | Cn) towards a limiting law with the r.h.s. of (4.7) as density, and we already know
· | Cn) converges weakly to ϕ+(x) dx. Anyway, a more
from (1.3) that Sn/an under P(
direct veriﬁcation of (4.7) is also given in Appendix B.

Thus we are left with proving (4.6), or equivalently

dµn(α, β)

Gx,h

n (α, β) ⋆
∼

dµ(α, β)

x,h(α, β) .

x+h
1

ZDx
is an equivalence relation, this will be done through a sequence of intermediate

ZD

b

1

G

Since ⋆
∼
equivalences:

dµn

Gx,h
n

⋆
∼

. . .

⋆
∼

. . .

⋆
∼

. . .

⋆
∼

x+h
1

ZD

x,h ,

dµ

G

ZDx

1

and for ease of exposition the proof has been accordingly split in four steps. The idea is
quite simple: we ﬁrst restrict the domain from Dx+h
to Dx
1−ε (steps 1–2), then we will be
x,h, µ) (step 3),
able to apply Stone’s LLT and Proposition 5 to pass from (
and ﬁnally we come back to the domain Dx

n , µn) to (

Gx,h

G

b

1

1 (step 4).
Before proceeding, we deﬁne a slight variant Gx,h
n
S⌊n(1−α)⌋
an

n (α, β) := P

Gx,h

∈

(cid:18)

of

b
Gx,h
n :

(x

b
−

β) + Ih

(cid:19)

(4.8)

(notice that we have simply removed the set [0,
nary lemma.
Lemma 6. For every K > 0 there exists a positive constant C = C(K) such that

), see (4.4)) and we establish a prelimi-

∞

Gx,h

n (α, β)

C

≤

a⌊(1−α)n⌋

N,

n

∀

∈

x, β

∀

∈

R,

α

∀

∈

[0, 1),

h

∀

≤

K/an ,

and the same relation holds also for

Gx,h

n (α, β).

b

12

FRANCESCO CARAVENNA

n (α, β), it suﬃces to prove the relation for Gx,h
Proof. Since by deﬁnition
n .
However, this is a simple consequence of Stone’s LLT (1.2), that we can rewrite in terms
of Sn/an as

n (α, β)

Gx,h

Gx,h

≤

b

K > 0

∀

lim sup
l→∞

al

sup
y∈R, h′≤K/al

(cid:20)

P

Sl/al ∈

y + Ih′

−

h′ ϕ(y)

= 0 .

(4.9)

In fact from this relation, using the triangle inequality and the fact that supx∈R
it follows easily that for every K > 0

al P

K/al ,
≤
for some positive constant C = C(K). Now it suﬃces to observe that Gx,h
(cid:1)
n
as

Sl/al ∈

y + Ih′

≤

∈

∈

∀

∀

∀

y

(cid:0)

l

R,

h′

N,

(cid:0)

(cid:12)
(cid:12)
(cid:12)

C

(cid:1)

(cid:21)

(cid:12)
(cid:12)
(cid:12)

Gx,h

n (α, β) = P

S⌊n(1−α)⌋
a⌊n(1−α)⌋ ∈

(cid:18)

an
a⌊n(1−α)⌋
α)
⌋

(x

−

β) + I

a

h an
⌊n(1−α)⌋ (cid:19)

so that we can apply (4.10) with l =

and analogous substitutions.

−
4.2. First step. In the ﬁrst intermediate equivalence we pass from the domain Dx+h
Dx+h

1−ε , that is we are going to show that

1

n(1
⌊

(cid:3)

to

ϕ(x)
|
|

<

,

∞

(4.10)

can be written

,

(4.11)

dµn

Gx,h
n

⋆
∼

x+h
1

ZD

x+h
1−ε

ZD

dµn

Gx,h
n .

This means by deﬁnition that for every K > 0

b

b

lim sup
ε→0

lim sup
n→∞

Rε

n = 0 ,

(4.12)

where Rε

n := sup{x∈R+, h≤K/an} rε

n(x, h) and

rε
n(x, h) := an

Z[1−ε,1)×[0,x+h)

dµn(α, β)

Gx,h

n (α, β) .

Applying Lemma 6 and enlarging the domain of integration, we get

b

Rε

n ≤

C an

dµn(α, β)

1
a⌊(1−α)n⌋

Z[1−ε,1)×[0,∞)
n−1

= C an

Xm=⌊(1−ε)n⌋ "
an
b−1(n)

n−1

= C

Xm=⌊(1−ε)n⌋

u(m)
an−m

,

1
b−1(n)

∞

P

Tk = m

Xk=0

(cid:0)

1
an−m

#
(cid:1)

(4.13)

where in the second line we have applied the deﬁnition (3.2) of µn, and in the third line
∞
k=0 P(Tk = m), which is the mass function of the renewal
we have introduced u(m) :=
. In the proof of Proposition 5 we have
measure associated to the ladder epochs process
n
encountered the asymptotic behavior of the distribution function G(n) :=
m=1 u(m),
see (3.4). The corresponding local asymptotic behavior for u(m) follows since the sequence
u(m) is decreasing in m (this is a simple consequence of the Duality Lemma (2.7), see
also [9, Th.4]): hence

Tk}
{

P

P

u(m)

1
π

∼

1

mP(T1 > m) ∼

1
√2π

b−1(m)
m

(m

) ,

→ ∞

LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

13

having used (2.5). It follows that u(m)
constant C1. Recalling that b−1(
) is increasing, from (4.13) we get
·
an
b−1(n)

b−1(m)
m an−m

C C1

n ≤

Rε

n−1

≤

C1 b−1(m)/m for every m, for some positive

Xm=⌊(1−ε)n⌋
⌊εn⌋
1
ak ≤

ε)n

an

CC1

≤

(1
⌊

CC1C2

ε

1

ε

an
a⌊εn⌋

,

Xk=1
for some positive constant C2: in the last inequality we have used (2.2), since an ∈
Now from (2.1) we have that an/a⌊εn⌋ →

1/√ε as n

, hence

→ ∞

−

−

⌋

R1/2.

with C := CC1C2, and (4.12) follows.

lim sup
n→∞

Rε

n ≤

C

√ε
ε
1

−

,

4.3. Second step. Now we show that we can restrict the domain from Dx+h

1−ε to Dx

1−ε:

dµn

Gx,h
n

⋆
∼

x+h
1−ε

ZD

ZDx

1−ε

dµn

Gx,h

n =

ZDx

1−ε

dµn Gx,h
n ,

where the equality simply follows from the fact that by deﬁnition (see (4.4) and (4.8))

b

b

Gx,h

n (α, β) = Gx,h

n (α, β)

for β

x .

≤

We have to show that for every K > 0

b

lim sup
ε→0

lim sup
n→∞

Qε

n = 0 ,

(4.14)

where Qε

n := sup{x∈R+, h≤K/an} qε

n(x, h) and

qε
n(x, h) := an

Z[0,1−ε)×[x,x+h)

dµn(α, β)

Gx,h

n (α, β) .

From Lemma 6 and from the fact that an is increasing we easily get
C an
a⌊εn⌋

qε
n(x, h)

[x, x + h)

[0, 1

µn

ε)

≤

−

×

.

b

As an ∈
ﬁnd a positive constant C1 = C1(ε) such that for all n

R1/2, we have an/a⌊εn⌋ →

→ ∞

(cid:0)
1/√ε as n

by (2.1), hence for ﬁxed ε > 0 we can

(cid:1)

.

N

∈
[x, x + h)

qε
n(x, h)

≤

C C1 µn

[0, 1

ε)

−

×

However the term in the r.h.s. can be easily estimated: using the deﬁnition (3.2) of µn, for
h

K/an we get

(cid:0)

(cid:1)

≤

µn

[0, 1

ε)

−

×

[x, x + h)

=

(cid:0)

1
b−1(n)

≤

∞

Xk=0

P

(cid:1)
Hk ∈
(cid:0)

∞

1
b−1(n)

Xk=0

(cid:0)
[anx, anx + K)

P

Tk < (1

ε)n, Hk ∈

−

[anx, anx + anh)

1
b−1(n)

≤

sup
z∈R+

U

[z, z + K)

,

(cid:0)

(cid:1)

(cid:1)

(cid:1)

14

FRANCESCO CARAVENNA

where U (dx) :=
process

Hk}
{

P

∞

k=0 P(Hk ∈

, that we have already encountered in the proof of Theorem 4. Notice that

dx) is the renewal measure associated to the ladder heights

K > 0

∀
Hk}
{

sup
z∈R+

U

[z, z + K)

=: C2 <

,

∞

is a transient random walk, cf. [10, Th.1 in

(cid:0)

(cid:1)

VI.10]. Thus for
§

which holds whenever
every ﬁxed ε > 0

Qε

n =

sup
x∈R+, h≤K/an

qε
n(x, h)

≤

CC1C2

1

b−1(n) →

0

(n

) ,

→ ∞

and (4.14) follows.

4.4. Third step. This is the central step: we prove that

dµn Gx,h
n

⋆
∼

x,h ,

dµ

G

ZDx

1−ε

ZDx

1−ε

that is for every K > 0

lim sup
ε→0

lim sup
n→∞

sup
x∈R+, h≤K/an

By the triangle inequality

dµn Gx,h

n −

x,h

dµ

G

ZDx

1−ε

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

= 0 .

(4.15)

an

dµn Gx,h

n −

dµ

G

ZDx

1−ε

ZDx

1−ε

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

an

dµn G
and we study separately the two terms in the r.h.s. above.

n − G

ZDx

ZDx

dµn

1−ε

1−ε

≤

(cid:12)
(cid:12)

(cid:12)
(cid:12)

Gx,h

x,h

x,h

First term. With a rough estimate we have

an

ZDx

1−ε

dµn

Gx,h

n − G

x,h

sup
n∈N

≤

(cid:20)

(cid:12)
(cid:12)
µn

D∞
1

(cid:12)
(cid:12)

(cid:21)

(cid:1)

(cid:0)

and notice the prefactor in the r.h.s. is bounded since µn(D∞
1 )
ing term, we use the triangle inequality and the deﬁnition (4.5) of

→

sup
(α,β)∈D∞

1−ε

an

n (α, β)

− G

Gx,h
(cid:12)
(cid:12)
(cid:12)

x,h

dµ

G

−

ZDx

1−ε

,

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

(4.16)

(4.17)

,

!

x,h(α, β)
(cid:12)
(cid:12)
1 ). For the remain-
(cid:12)
x,h, getting

µ(D∞

G

an

(cid:12)
(cid:12)
(cid:12)

Gx,h

n (α, β)

x,h(α, β)
(cid:12)
(cid:12)
(cid:12)

− G
an
a⌊(1−α)n⌋ (cid:19)

≤

(cid:18)

a⌊(1−α)n⌋

n (α, β)

Gx,h
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:18)

h an
a⌊(1−α)n⌋

−

ϕ

(cid:18)

β)

an (x
−
a⌊(1−α)n⌋ (cid:19)(cid:12)
(cid:12)
β
x
(cid:12)
.
(cid:12)
√1
α

+ (h an)

an (x
−
a⌊(1−α)n⌋ (cid:19)
Let us look at the ﬁrst term in the r.h.s. above: by the by the uniform convergence

(cid:12)
(cid:12)
(cid:12)
(cid:12)
property of regularly varying sequences (2.1) we have

an
a⌊(1−α)n⌋

(cid:19)(cid:12)
(cid:12)
(cid:12)
(cid:12)

−
−

√1

β)

−

−

(cid:18)

ϕ

ϕ

α

1

(4.18)

sup
α∈(0,1−ε) (cid:12)
(cid:12)
(cid:12)
(cid:12)

an

a⌊(1−α)n⌋ −

√1

1

−

α (cid:12)
(cid:12)
(cid:12)
(cid:12)

0

→

(n

) ,

→ ∞

(4.19)

ZDx

1−ε

an

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
x,h

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
+ an

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

15

hence the prefactor is uniformly bounded. For the remaining part, from the expression
(4.11) for Gx,h
n

it is clear that one can apply Stone’s LLT, see (4.9), yielding

as n

.

→ ∞

sup

(α,β)∈D∞

1−ε, x∈R+, h≤K/an

a⌊(1−α)n⌋

Gx,h

n (α, β)

h an
a⌊(1−α)n⌋

−

ϕ

(cid:18)

β)

an (x
−
a⌊(1−α)n⌋ (cid:19)(cid:12)
(cid:12)
(cid:12)
(cid:12)

0

→

(cid:12)
(cid:12)
(cid:12)
(cid:12)

For the second term in the r.h.s. of (4.18), notice that the prefactor (h an) gives no
K/an in our limit. On the other hand, it is easily seen that the absolute
problem since h
R+: this is thanks
D∞
value is vanishing as n
to relation (4.19) and to the fact that the function ϕ(x) is uniformly continuous. Coming
back to equation (4.17), we have shown that

, uniformly for (α, β)

1−ε and for x

→ ∞

≤

∈

∈

lim sup
n→∞

sup
x∈R+, h≤K/an

an

ZDx

1−ε

dµn

Gx,h

n − G

x,h

= 0 .

(cid:12)
(cid:12)

(cid:12)
(cid:12)

(4.20)

Second term. Using the deﬁnition (4.5) of
(4.16) can be written as

G

x,h, the second term in the r.h.s. of equation

an

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

x,h

dµn G

dµ

G

−

ZDx

1−ε

ZDx

1−ε

x,h

= (h an)

dµn Ψ(α, x

−

ZD∞

1−ε

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
β)

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

(4.21)

dµ Ψ(α, x

β)

−

−

ZD∞

1−ε

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

where we have introduced the shorthand
1
√1

Ψ(s, t) :=

s

ϕ

(cid:18)

√1

−

t

−

1(t≥0) .

s

(cid:19)

≤

As usual, for us (h an)

1−ε is bounded, and continuous except on the line β = x: since µn ⇒

K and we can thus concentrate on the absolute value in the
β) on the
r.h.s. of (4.21). Observe that, for ﬁxed x
domain D∞
µ, it
. However, we would like
follows that for ﬁxed x the r.h.s. of (4.21) is vanishing as n
R+: this stronger result holds true too, as one can
the convergence to be uniform in x
verify by approximating Ψ with a sequence of uniformly continuous functions (the details
are carried out in Appendix C). The net result is

0, the function (α, β)

Ψ(α, x

→ ∞

7→

≥

−

∈

lim sup
n→∞

sup
x∈R+, h≤K/an

an

x,h

dµn G

ZDx

1−ε

−

ZDx

1−ε

x,h

dµ

G

= 0 .

(4.22)

Putting together relations (4.16), (4.20) and (4.22) it is easily seen that (4.15) holds

(even without taking the limit in ε), and the step is completed.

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

4.5. Fourth step. We ﬁnally show that

that is, for every K > 0

dµ

x,h ⋆
∼

G

x,h ,

dµ

G

ZDx

1

ZDx

1−ε

lim sup
ε→0

lim sup
n→∞

sup
x∈R+, h≤K/an

an

Z[1−ε,1)×[0,x)

dµ(α, β)

G

x,h(α, β) = 0 .

(4.23)

16

FRANCESCO CARAVENNA

This is very easy: observe that

x,h(α, β)

G

≤

h
√2π √1

,

α

as one can check from the explicit expressions for

an

Z[1−ε,1)×[0,x)

dµ(α, β)

x,h(α, β)

G

≤

and (4.23) follows, because the function

−
x,h (4.5) and ϕ(x) (1.1). Hence

Z[1−ε,1)×[0,∞)

dµ(α, β)

1

−

,

α

√1

G
(han)
√2π

as on can easily verify. This completes the proof of Theorem 1.
(cid:1)

(cid:8)

(cid:9)

(cid:0)

(α, β)

(1

−

7→

α)−1/2

∈

L1

D∞

1 , dµ

,

Appendix A. An elementary fact

(b1, b2]

∞
(b1, b2]

(cid:1)

(cid:1)

(cid:0)

(cid:0)

(A.1)

(A.2)

(y1, y2]

×

(A.3)

We prove the claim stated in the proof of Proposition 5, in a slightly more general
), with

context. Namely, let µn, µ be ﬁnite measures on the domain D := [0, 1)
µ(∂D) = 0. Assume that µn(D)

µ(D) as n

, and that

[0,

∞

×

×
for all 0 < a1 < a2 < 1, 0 < b1 < b2 <

(cid:0)

lim inf
n→∞

µn

→
(a1, a2]

→ ∞
µ

≥

(a1, a2]

×

(b1, b2]

,

. What we are going to show is that

(cid:1)

×
∃
for all 0 < a1 < a2 < 1, 0 < b1 < b2 <

(cid:0)

lim
n→∞

µn

(a1, a2]

= µ

(a1, a2]

(b1, b2]

,

×

, and this implies that µn ⇒

∞

(cid:1)
µ.

Suppose that (A.2) does not hold: then for some rectangle Q := (x1, x2]

contained in the interior of D and for some ε > 0 one has

lim sup
n→∞

µn(Q)

≥

µ(Q) + ε .

We introduce for η
suﬃciently small we can assume that W

∈

(0, 1/2) the rectangle W := (η, 1

Q and that

µ(D)

ε/2

−

⊇

≥

µ(W )

η]

−

×

(η, 1/η]: by choosing η

(A.4)

(we recall that by hypothesis µ(∂D) = 0). The rectangle W can be easily written as a
disjoint union

where the rectangles Qi (whose exact deﬁnition however is immaterial) are deﬁned by

W = Q

∪

4

Qi ,

[i=1

Q1 := (η, 1
Q3 := (x2, 1

−
−
Now, on the one hand we have

η]
η]

(η, y1]
(y1, y2]

×
×

Q2 := (η, x1]
Q4 := (η, 1

−

×
η]

(y1, y2]

(y2, 1/η] .

×

lim sup
n→∞

µn(W )

lim sup
n→∞

≤

µn(D) = µ(D) ,

LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

17

but on the other hand

lim sup
n→∞

µn(W ) = lim sup
n→∞

µ(Q) + ε +

4

Xi=1

µ(D) + ε/2 ,

(A.3)

≥

(A.4)

≥

4

µn

Q

(cid:18)

∪

[i=1

Qi

lim inf
n→∞

µn(Qi)

≥

(cid:19)
(A.1)

≥

lim sup
n→∞

µn(Q) + lim inf
n→∞

µn

4

4

Qi

(cid:18)

[i=1

(cid:19)

µ(Q) + ε +

µ(Qi) = ε + µ(W )

Xi=1

which evidently is absurd, hence (A.2) holds true.

Appendix B. An integral

We are going to give a more direct proof of relation (4.7): substituting the explicit
expressions for ϕ(x), ϕ+(x), µ given in equations (1.1), (1.3), (3.3) and performing an
elementary change of variable, we can rewrite it as

x e−x2/2 =

x2
√2π

1

0

dw

Z

0
Z

1

dz

z3/2(1

w

−

z)1/2 e−

x2
2

z + (1−w)2
w2
(1−z)

.

(B.1)

(cid:2)

(cid:3)

Altough it is possible to perform explicitly the integration in the r.h.s. above, it is
be a standard Brownian motion and let
Bt}
{

easier to proceed in a diﬀerent way. Let
Ta := inf

t : Bt = a
be its ﬁrst passage time: then the law of Ta is given by
}
{
Ta ∈

= g(a, t) dt ,

g(a, t) :=

dt

P

e−a2/2t .

a
√2π t3/2
(0, 1) we have the equality in law

(cid:0)

(cid:1)

By the strong Markov property, for x > 0 and w
Tx ∼

∈

Twx + T(1−w)x , where we mean that Twx and T(1−w)x are independent. Therefore

1

and integrating over w

0

Z
(0, 1) we get
1

1

∈

g(x, 1) =

dz g

wx, z

g

(1

w)x, 1

z

,

−

−

(cid:0)

(cid:1)

(cid:0)

(cid:1)

g(x, 1) =

dw

dz g

wx, z

g

(1

(cid:0)
Now observe that relation (B.1) can be written as
1

(cid:0)

(cid:1)

1

0

Z

0
Z

w)x, 1

z

.

−

−

(cid:1)

(B.2)

g(x, 1) =

dw

dz

0
Z

1

0

Z

1

=

dw

dz

z
w

1
1
z
w

−
−
g

g

wx, z

g

(1

w)x, 1

z

−

−

(cid:0)
wx, z

(cid:1)
(1

g

(cid:0)

−

(cid:1)

w)x, 1

z

,

−

(cid:1)

0
Z
and comparing with (B.2) we are left with showing that

Z

(cid:0)

(cid:1)

(cid:0)

0

0
Z
(cid:1)
However, the l.h.s. above can be decomposed in

(cid:18)

(cid:19)

Z

(cid:0)

0

g

wx, z

g

(1

w)x, 1

−

−

z

= 0

(cid:1)

1

1

dw

dz

1

z
w

−

1

dw

1

w

dz

. . .

+

0
Z

Z

1

0

Z

(cid:0)

w

0
Z

dw

dz

. . .

=: I1 + I2 ,

and with a change of variable one easily veriﬁes that I1 =

(cid:0)

(cid:1)

(cid:0)

I2.

(cid:1)
−

18

FRANCESCO CARAVENNA

Appendix C. A uniformity result

We are going to show that

dµn Ψ(α, x

β)

−

−

ZD∞
1−ε

dµ Ψ(α, x

β)

−

= 0 ,

(C.1)

lim sup
n→∞

sup
x∈R+ (cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

ZD∞
1−ε
a := [0, a)

×

Ψ(s, t) :=

where we recall that Db

[0, b) and the function Ψ is deﬁned by

1
√1

ϕ

s

t

√1

s

1(t≥0) .

(cid:19)
R. Here the function Ψ is bounded,
Let us consider the ﬁxed domain T := [0, 1
−
k∞,T = 1/√2πε, and continuous except on the line t = 0. We can easily build a family
of Ψ that are bounded and uniformly continuous on the whole T ,

×

−

−

ε]

(cid:18)

Ψ
k
of approximations
setting for δ > 0

Ψδ}
{

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

Ψ(s, t)
Ψδ(s, t) := 
Ψ(s, 0)

0

·

(1 + t/δ)

t
t
t

0
≥
δ, 0]
[
−
∈
δ
≤ −

.

Ψ
k



k∞,T , and that for (s, t)
Ψ
Ψδ(s, t)
Ψ(s, t)

T

∈
k∞,T 1[−δ,0](t) .

−

≤ k

(cid:12)
(cid:12)

Notice that

Ψδk∞,T =
k

(C.2)

Let us introduce for short the notation Ψx(α, β) := Ψ(α, x

(cid:12)
(cid:12)

From the triangle inequality we get

β), and analogously for Ψδ.

−

dµn Ψx

−

+

ZD∞

1−ε

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

dµ Ψx

ZD∞

1−ε

dµ

ZD∞

1−ε

(cid:12)
(cid:12)

≤

ZD∞

1−ε

Ψx
δ

+

(cid:12)
(cid:12)
(cid:12)
(cid:12)
Ψx
(cid:12)
−

(cid:12)
(cid:12)

dµn

Ψx

Ψx
δ

−

(cid:12)
(cid:12)

ZD∞

1−ε

(cid:12)
(cid:12)
dµn Ψx
δ −

dµ Ψx
δ

ZD∞

1−ε

(C.3)

.

Using relation (C.2), the ﬁrst two terms in the r.h.s. above can be estimated by

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

Ψ
k

k∞,T

µn

[0, 1

ε]

−

×

[x, x + δ]

+ µ

[0, 1

ε]

−

×

[x, x + δ]

.

Since µ is an absolutely continuous and ﬁnite measure, its distribution function is uniformly
continuous: therefore for every η > 0 we can take δ0 suﬃciently small so that

(cid:0)

(cid:16)

(cid:0)

(cid:1)(cid:17)

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

(cid:1)

sup
x∈R+

µ

[0, 1

ε]

−

×

[x, x + δ0]

On the other hand, we know that for every x

(cid:0)

(cid:1)

0

≥

µn

[0, 1

ε]

[x, x + δ0]

µ

[0, 1

ε]

→
−
and this convergence is uniform for x
triangle inequality we can choose n0 so large that

×

−

∈

(cid:0)

(cid:1)

×

η
Ψ
4
k

k∞,T

.

≤

[x, x + δ0]

(n

) ,

→ ∞

R+, as it can be easily checked. Hence by the
(cid:0)

(cid:1)

sup
n≥n0

sup
x∈R+

µn

[0, 1

ε]

−

×

[x, x + δ0]

≤

(cid:1)
Finally, observe that for ﬁxed δ0 the family of functions
equicontinuous: since µn ⇒

µ, from a classical result [10, Cor. in

(cid:0)

.

k∞,T

η
Ψ
2
k
Ψx
δ0}x∈R+ is equibounded and
{
VIII.1] we have that the
§

LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE

19

third term in the r.h.s. of (C.3) with δ = δ0 is vanishing as n
Therefore we can assume that n0 has been chosen so large that

→ ∞

uniformly for x

R+.

∈

dµn Ψx

δ0 −

ZD∞

1−ε

ZD∞

1−ε

dµ Ψx

sup
n≥n0

sup
x∈R+ (cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

η
4

.

≤

δ0 (cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

Applying the preceding bounds to equation (C.3) with δ = δ0, we have shown that for

every η > 0 we can ﬁnd n0 such that for every n

n0

≥

sup
x∈R+ (cid:12)
(cid:12)
(cid:12)
and equation (C.1) is proved.
(cid:12)
(cid:12)

ZD∞

1−ε

dµn Ψx

dµ Ψx

−

ZD∞

1−ε

η ,

≤

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

Acknowledgments

I’m grateful to my Ph.D. supervisor Giambattista Giacomin for his help and suggestions
and to Paolo Lorenzoni and Lorenzo Zambotti for their comments on the manuscript. After
the submission of this paper I received reference [4] from Ron A. Doney and I would like
to thank him for that. I also want to express all my gratitude to the referee for a number
of important remarks that led to the improvement of several results.

References

[1] L. Alili and R. A. Doney (1999), Wiener-Hopf factorization revisited and some applications, Stoc.

Stoc. Rep. 66, 87–102.

[2] N. H. Bingham, C. H. Goldie and J. L. Teugels (1989), Regular variation, Cambridge University Press.
[3] E. Bolthausen (1976), On a functional central limit theorem for random walks conditioned to stay

positive, Ann. Prob. 4, No. 3, 480–485.

[4] A. Bryn–Jones and R. A. Doney (2004), A functional central limit theorem for random walks condi-

tional to stay non-negative, M.C.S.S. report.

[5] R. A. Doney (1980), Moments of ladder heights in random walks, J. Appl. Prob. 17, 248–252.
[6] R. A. Doney (1985), Conditional Limit Theorems for Asymptotically Stable Random Walks,

Z. Wahrscheinlichkeitstheorie verw. Gebiete 70, 351–360.

[7] R. A. Doney and P. E. Greenwood (1993), On the joint distribution of ladder variables of random

walks, Prob. Theory Rel. Fields 94, 457–472.

[8] R. A. Doney (1995), Spitzer’s condition and ladder variables in random walks, Prob. Theory

Rel. Fields 101, 577–580.

[9] R. A. Doney (1997), One–sided local large deviation and renewal theorems in the case of inﬁnite mean,

Prob. Theory Rel. Fields 107, 451–465.

[10] W. Feller (1971), An Introduction to Probability Theory and Its Applications, vol. 2, 2nd ed., John

Wiley and Sons, New York.

[11] B. V. Gnedenko and A. N. Kolmogorov (1954), Limit distributions for sums of independent random

variables (Transl. by K. L. Chung), Addison-Wesley.

[12] P. E. Greenwood, E. Omey and J. L. Teugels (1982), Harmonic renewal measures and bivariate

domains of attraction in ﬂuctuation theory, J. Aust. Math. Soc., Ser. A 32, 412–422.

[13] D. L. Iglehart (1974), Functional central limit theorems for random walks conditioned to stay positive,

Ann. Prob. 2, 608–619.

[14] R. W. Keener (1992), Limit theorems for random walks conditioned to stay positive, Ann. Probab. 20,

801–824.

[15] D. Revuz and M. Yor (1994), Continuous martingales and Brownian motion, 3rd ed., Springer-Verlag,

Berlin.

[16] C. Stone (1965), A local limit theorem for nonlattice multi-dimensional distribution functions, Ann.

Math. Stat. 36, 546–551.

20

FRANCESCO CARAVENNA

[17] C. Stone (1967), On local and ratio limit theorems, in Proc. Fifth Berkeley Symposium Math. Stat.

Prob. (ed. J. Neyman), vol. II, part 2, pp. 217–224, Univ. Calif. Press, Berkeley, Ca.

Universit`a di Milano-Bicocca, Dipartimento di Matematica e Applicazioni, Edificio U5,

via Cozzi 53, 20125 Milano, Italy

and
Laboratoire de Probabilit´es de P 6 & 7 and Universit´e Paris 7, U.F.R. Mathematiques,

Case 7012, 2 place Jussieu, 75251 Paris cedex 05, France
Home page: http://www.matapp.unimib.it/~fcaraven/
E-mail address: f.caravenna@sns.it

