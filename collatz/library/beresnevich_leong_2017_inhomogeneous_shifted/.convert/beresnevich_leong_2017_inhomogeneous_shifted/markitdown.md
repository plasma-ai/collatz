7
1
0
2

c
e
D
1
1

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
8
5
7
3
0
.
2
1
7
1
:
v
i
X
r
a

Sums of reciprocals and the three distance
theorem

Victor Beresnevich∗

Nicol Leong

Abstract

In this paper we investigate the sums of reciprocals to an arithmetic
progression taken modulo one, that is sums of {nα − γ}−1, where α and
γ are real parameters and { · } is the fractional part of a real number.
Bounds for these sums have been studied for a long while in connection
with various applications. In this paper we develop an alternative tech-
nique for obtaining upper bounds for the sums and obtain new eﬃcient
and fully explicit results. The technique uses the so-called three distance
theorem.

1

Introduction

Throughout, given an x ∈ R, we write [x] for its integer part, {x} = x − [x]
for its fractional part and kxk for the distance of x from the nearest integer.
Throughout α, γ ∈ R and α is irrational. The key object of interest of this
paper is the following sum

TN (α, γ) :=

1
{nα − γ}

X0≤n≤N
n6=n′

where N ∈ N and 0 ≤ n′ ≤ N is an integer such that

{n′α − γ} = min
0≤n≤N

{nα − γ} .

(1)

(2)

Note that n′ depends on α, γ and N and, since α is irrational, n′ is unique. One
obvious reason for imposing the condition n 6= n′ in (1) is to avoid a vanishing
denominator. However, even if {n′α − γ} does not vanish the term {n′α − γ}−1
cannot be bounded by a function of N and α. This is because, for any given
N and α, the parameter γ can be arbitrarily close to one of the points {nα}
with 0 ≤ n ≤ N . Also in this paper, we shall consider the sums with {nα − γ}
replaced by knα − γk and the more general expression na{nα − γ}b – see the
last section.

∗

Supported by EPSRC grant EP/J018260/1

1

There are various applications of bounds on TN (α, γ), e.g.

for counting
lattice points in polygons, in the theory of uniform distribution, metric theory
of Diophantine approximation and so on. The above sums have therefore been
studied in depth for a long while and also recently, see, for example, [2], [3], [4],
[5], [9], [11], [12], [13], [15, pp. 108-110], [16], [17], [19], [24], [26], [32], [33].

The purpose of this paper is to introduce yet another technique for studying
the above sums and obtain new results as well as recover known bounds in
a more precise form. A detailed overview of previously obtained bounds for
the sums of reciprocals can be found in the recent paper [5]. The technique
we propose makes use of the so-called Three Distance Theorem, see §2. This
theorem relies on the theory of continued fractions. The facts from the theory
of continued fractions we use in this paper can be found in any textbook on the
topic, for example, [14], [18] or [23].

From now on, unless otherwise stated, [a0; a1, a2, . . . ] will denote the simple
continued fraction expansion of a ﬁxed real irrational number α, where the ak
are partial quotients. Thus, a0 ∈ Z, a1, a2, · · · ∈ N are the unique integers such
that

α = a0 +

1

.

a1 +

1
a2 + . . .

Further, pk/qk = [a0; a1, a2, . . . , ak] will denote the kth convergent to α. Recall
that the numbers pk and qk are coprime integers that satisfy the following
recurrence relations:

qk+1 = ak+1qk + qk−1,

pk+1 = ak+1pk + pk−1

(k ≥ 0)

(3)

with p0 = a0, p−1 = 1, q0 = 1, q−1 = 0, and

qk+1pk − qkpk+1 = (−1)k+1

(k ≥ −1).

(4)

Our key result concerting TN (α, γ) is the following.

Theorem 1. Let N ∈ N, α ∈ R\Q, pk/qk denote the convergents to α and
K = K(N, α) be the largest integer satisfying qK ≤ N . Further, let γ ∈ R and
n′ ∈ [0, N ] be an integer given by (2). Then

TN (α, γ) < 4N (log qK + 1) + 2qK+1

log

(cid:18)

(cid:18)

N
qK (cid:19)

+ 1

(cid:19)

and furthermore

n6≡n′

X0≤n≤N

(mod qK )

1
{nα − γ}

< 4N (log qK + 1) .

2

(5)

(6)

Remark 1. The sequence (qk)k≥1 of the denominators of the convergents to α
is the unique largest increasing sequence of positive integers such that kq1αk >
kq2αk > kq3αk > . . . . Since for any positive integer q we have that kq(−α)k =
kqαk, we have that qk(−α) = qk(α) for all α. Therefore Theorem 1 is applicable
to −α, resulting in the same bounds. Further for any real number x note that
kxk = min({x}, {−x}) and furthermore that 1
2 ≤ max({x}, {−x}) ≤ 1. Hence

1 <

1
{x}

+

1
{−x}

−

1
kxk

≤ 2 .

(7)

We shall use the above observations to prove the following

Corollary 1. Let N , α, pk/qk and K be the same as in Theorem 1. Further,
let γ ∈ R and n∗ ∈ [0, N ] be an integer such that

Then

kn∗α − γk = min
0≤n≤N

nα − γk.

(cid:13)
(cid:13)

1
knα − γk

X0≤n≤N
n6=n∗

≤ 8N (log qK + 1) + 4qK+1

log

(cid:18)

(cid:18)

N
qK (cid:19)

+ 2

.

(8)

(cid:19)

Proof. Let n′ be the same as in Theorem 1 and similarly let n′′ be the unique
integer in [0, N ] such that {n′′(−α) + γ} = min0≤n≤N {n(−α) + γ}. Then, by
Theorem 1 and inequalities (7), we have that

1
knα − γk

≤

1
{nα − γ}

+

X0≤n≤N
n6=n′′

X0≤n≤N
n6=n′

X0≤n≤N
n6=n′,n′′

1
{−(nα − γ)}

≤ 8N (log qK + 1) + 4qK+1

log

(cid:18)

(cid:18)

N
qK (cid:19)

+ 1

.

(9)

(cid:19)

Note that n∗ is either n′ or n′′. If n′ 6= n′′ then we also have that kn′α − n′′αk ≥
kqKαk since qK is the largest best approximation ≤ N and 1 ≤ |n′ − n′′| ≤ N .
Therefore, the max{kn′α − γk, kn′′α − γk} ≥ 1

2 kqKαk ≥ 1/(4qK+1). Hence

min

1
kn′α − γk

,

1
kn′′α − γk

(cid:26)
(cid:27)
and combining this with (9) completes the proof.

≤ 4qK+1

2 The Three Distance Theorem

The main question we discuss in this section is the following: given an N ∈ N
and α ∈ R, what can we say about the distribution of the points

{α}, {2α}, . . . , {N α}

(10)

3

in the unit interval [0, 1)? Equivalently this question can be posed using circle
rotations on identifying [0, 1) with the unit circle in the usual way via the map
α 7→ e2πiα. The following statement conjectured by Hugo Steinhaus is widely
known as the three distance theorem or three gaps theorem.

Theorem 2 (The Three Distance Theorem). For any α ∈ R\Q and any integer
N ≥ 1 the points (10) partition [0, 1] into N + 1 intervals which lengths take at
most 3 diﬀerent values δA, δB and δC with δC = δA + δB.

There are various generalisations of the above fact and several independent
proofs, in particular in [10, 20, 21, 27, 28, 29, 30, 31]. Remarkably, the length of
the gaps as well as the number of gaps of every length can be exactly speciﬁed
using the continued fraction expansion of α. Within this paper we will use
an even more reﬁned statement which in addition speciﬁes the order in which
the intervals of each length appear. The theorem will require the theory of
continued fractions. Some basic notation and facts of this theory have already
been recalled in the introduction above. In addition, for k ≥ 0, we deﬁne the
following quantities, which measure how the kth convergent approximates α:

Dk = qkα − pk.

By (3) and the deﬁnition of Dk, we clearly have that

ak+1Dk = Dk+1 − Dk−1

(k ≥ 1).

(11)

(12)

The following well known statement, that can be found in [18], reveals the
approximation properties of the convergents to α:

Lemma 1. The sequence of even convergents p2k/q2k is strictly increasing, the
sequence of odd convergents p2k+1/q2k+1 is strictly decreasing. Both converge
to α and furthermore we have that

1
2qk+1

<

1
qk+1 + qk

< |Dk| <

1
qk+1

.

(13)

Since qk ≥ 2 for k ≥ 2, we have from the above lemma that Dk =
(−1)kkqkαk for all k ≥ 1. Also we have that Dk alternates the sign, that
is

In particular, in view of (12) and (14) we have that

DkDk+1 < 0

(k ≥ 0).

ak+1|Dk| + |Dk+1| = |Dk−1|

(k ≥ 1).

(14)

(15)

We are now ready to state the full version of the three distance theorem that
we will use in this paper.

Theorem 3. Let α ∈ R \ Q, [a0; a1, a2, . . . ] be the continued fraction expansion
of α, pk/qk be the convergents to α and Dk = qkα − pk. Then for any N ∈ N
there exists a unique integer k ≥ 0 such that

qk + qk−1 ≤ N < qk+1 + qk

(16)

4

and unique integers r and s satisfying

N = rqk + qk−1 + s,

1 ≤ r ≤ ak+1,

0 ≤ s ≤ qk − 1,

(17)

such that the points {α}, {2α}, . . . , {N α} split [0, 1] into N +1 intervals, namely

J0 :=

0, {n1α}

,

J1 :=

{n1α}, {n2α}

, . . . ,

JN :=

{nN α}, 1

,

(18)

of which

(cid:2)

(cid:3)

(cid:2)

(cid:3)

(cid:2)

(cid:3)

NA := N + 1 − qk
NB := s + 1
NC := qk − s − 1

are of length δA := |Dk|,
are of length δB := |Dk+1| + (ak+1 − r)|Dk|,
are of length δC := δA + δB.

(19)

(20)

(21)

Furthermore, the unique permutation (n1, . . . , nN ) of (1, . . . , N ) such that

0 < {n1α} < {n2α} < . . . < {nN −1α} < {nN α} < 1

(22)

(23)

(24)

can be found by setting n0 := 0 and then deﬁning

ni+1 := ni + ∆i

for i = 0, . . . , N − 1,

where

and

(−1)kqk
(−1)k−1
(−1)k−1

∆i := 



n ∈ Z ∩ [0, N ]

A :=

B :=

(cid:8)

n ∈ Z ∩ [0, N ]

qk−1 + rqk
qk−1 + (r − 1)qk

(cid:1)

(cid:0)
(cid:0)

(cid:1)

: 0 ≤ n + (−1)kqk ≤ N
: 0 ≤ n + (−1)k−1

if ni ∈ A ,
if ni ∈ B ,
if ni ∈ C

,

qk−1 + rqk
(cid:9)

≤ N

,

(25)

C :=

n ∈ Z ∩ [0, N ]

(cid:8)

: n /∈ (A ∪ B)

(cid:0)

(cid:1)

(cid:9)

are disjoint subsets of integers; the length of the intervals (18) is given by

(cid:8)

(cid:9)

δA if ni ∈ A,
δB if ni ∈ B,
δC if ni ∈ C.

|Ji| =




(26)



Remark 2. Strictly speaking Theorem 3 is not new and can be assembled from
published results. The closest versions can be found in [1]. However, given that
Theorem 3 underpins our approach, in §2.1 we present a complete yet short
proof of the result, which also makes this paper self-contained.
Remark 3. Throughout this paper the length of the interval Ji will be referred
to as the ith gap. It is clear from (13) that |Dk+1| < |Dk|. Hence, δB < δA if
and only if r = ak+1, and if r 6= ak+1, δA will be the smallest (of δA, δB and
δC ) gap.
Remark 4. As α is irrational, δA, δB and δC are distinct. In fact, while the
two gaps δA and δB always appear, δC -gaps exist if and only if s < qk − 1.
There are inﬁnitely many integers N for which there are only two gaps. The
structure and the transformation rules for partitioning intervals are studied in
details in [21]. Other in-depth studies involving the two-gaps case can be found
in [6, 7, 8, 22, 25].

5

2.1 Proof of Theorem 3

Observe that (qk + qk−1)k≥0 is a strictly increasing sequence of integers starting
from q0 + q−1 = 1, whence the existence of k satisfying (16) readily follows.
Next, observe that qk ≤ N − qk−1 < qk+1 + qk − qk−1 = (ak+1 + 1)qk. Therefore,
by division with remainder, r and s satisfying (17) exist and are unique.

Now we verify that A ∩ B = ∅. Indeed, if there existed n ∈ A ∩ B, then for

even k we would have that

n∈B

rqk + qk−1

≤ n

n∈A
≤ N − qk = rqk + qk−1 + s − qk

s<qk

< rqk + qk−1 ,

while for odd k we would have that

n∈A

n∈B

qk

≤ n

≤ N − (rqk + qk−1) = s < qk.

In both instances we would get a contradiction.
disjoint from A and from B simply by its deﬁnition.

In addition, note that C is

Now we show that

0 ≤ ni ≤ N

for all 0 ≤ i ≤ N .

(27)

We use induction on i. Clearly, n0 = 0 satisﬁes the inequalities. Now assuming
that i < N and 0 ≤ ni ≤ N we shall verify that 0 ≤ ni+1 ≤ N . Indeed, if
ni ∈ A ∪ B this claim follows immediately from the deﬁnitions of A and B and
(23). Thus we only need to consider ni ∈ C. First assume that k is even. Then,
since ni 6∈ A, we have that ni > N − qk and therefore

ni+1

(23)
= ni −

qk−1 + (r − 1)qk

≥ N − qk −

qk−1 + (r − 1)qk

(17)
= rqk + qk−1 + s − qk −

(cid:0)

(cid:1)
qk−1 + (r − 1)qk

(cid:0)

= s ≥ 0

(cid:1)

(cid:0)
while clearly ni+1 < ni ≤ N as required. Now assume that k is odd. Then,
since ni 6∈ A, we have that ni < qk and therefore

(cid:1)

ni+1

(23)
= ni +

qk−1 + (r − 1)qk

< qk +

qk−1 + (r − 1)qk

(17)
= N − s ≤ N

while clearly 0 ≤ ni < ni+1. This completes the proof of (27). The disjointness
of A, B and C together with (27) imply that ni given by (23) is well deﬁned.

(cid:0)

(cid:1)

(cid:0)

(cid:1)

Next, by (19), (20), (21) and (25), we have that

NA = #A, NB = #B, NC = #C and NA + NB + NC = N + 1.

(28)

Furthermore,

NAδA + NBδB + NCδC = (N − s)δA + qkδB

= (rqk + qk−1)|Dk| + qk(|Dk+1| + (ak+1 − r)|Dk|)

=

ak+1qk + qk−1

|Dk| + qk|Dk+1|

(3)
= qk+1|Dk| + qk|Dk+1|

(14)
= |qk+1Dk − qkDk+1|

(cid:0)

(cid:1)

(11)
= | − qk+1pk + qkpk+1|

(4)
= 1 .

(29)

6

In particular, it means that δA, δB and δC are all strictly less than 1, except
when N = 1 in which case NC = 0 and δC = 1.

Next we will show that for 0 ≤ i < N

{(ni+1 − ni)α} =

δA if ni ∈ A,
δB if ni ∈ B,
δC if ni ∈ C.




(30)

We shall use (23) and (24). In the case ni ∈ A we have that


{(ni+1 − ni)α} = {(−1)kqkα} = {(−1)k(qkα − pk)} = {|Dk|} = {δA} = δA ,

since 0 < δA < 1. In the case ni ∈ B we have that

{(ni+1 − ni)α} = {(−1)k−1
= {(−1)k−1

(cid:0)

qk−1 + rqk

α}

(3)
= {(−1)k−1

qk+1 − (ak+1 − r)qk

α}

qk+1α − pk+1 − (ak+1 − r)(qkα − pk)

(cid:1)

(cid:0)

}

(cid:1)

= {|Dk+1| + (ak+1 − r)|Dk|} = {δB} = δB ,

(cid:0)

(cid:1)

since 0 < δB < 1. Finally, in the case ni ∈ C we have that

{(ni+1 − ni)α} = {(−1)k−1

qk−1 + (r − 1)qk

α}

(3)
= {(−1)k−1
(cid:0)

qk+1 − (ak+1 + 1 − r)qk

(cid:1)

α}

= {(−1)k−1

qk+1α − pk+1 − (ak+1 + 1 − r)(qkα − pk)
(cid:0)

(cid:1)

}

= {|Dk+1| + (ak+1 + 1 − r)|Dk|} = {δC } = δC ,

(cid:0)

(cid:1)

since in this case NC 6= 0 and so 0 < δC < 1.

Now, we prove (22). First of all note that 0 < {n1α} since α is irra-
tional. The proof continues by induction. Suppose that 1 ≤ i < N and that
0 < {n1α} < · · · < {niα} . This means that n0, n1, . . . , ni are all diﬀerent.
Therefore, by (30) and the disjointness of A, B and C, we get that

i

{(nj+1 − nj)α} < NAδA + NBδB + NCδC

(29)
= 1 .

(31)

j=0
X

Therefore,

i
j=0{(nj+1 − nj)α} = {

i
j=0(nj+1 − nj)α} = {(ni+1 − n0)α} = {ni+1α} .

Similarly,

P

i−1
j=0{(nj+1 − nj)α} = {niα} and thus

P

P

{ni+1α} = {(ni+1 − ni)α} + {niα} > {niα}.

(32)

This completes the proof of (22). Furthermore, since n0 = 0, by (22) and(27),
we have that (n1, . . . , nN ) is the required permutation of (1, . . . , N ).

Finally, (30) and (32) verify (26) for 0 ≤ i ≤ N − 1, while the facts that
n0, . . . , nN are all diﬀerent and lie in the disjoint sets A, B and C put together
with (29) implies (26) for i = N . In turn, (19), (20) and (21) are a consequence
of (26) and (28), namely that NA = #A, NB = #B, NC = #C. The proof of
Theorem 3 is thus complete.
⊠

7

Remark 5. Since 0 ≤ nN ≤ N , one can formally deﬁne nN +1 using (23) and
(24). This number is easy to compute since amongst ∆0, . . . , ∆N there are
clearly NA values of (−1)kqk, NB values of (−1)k−1
and NC values
of (−1)k−1

qk−1 + rqk

qk−1 + (r − 1)qk

. Hence, nN +1 is exactly
(cid:0)
NB + (−1)k−1

(cid:1)
qk−1 + rqk

(cid:1)

qk−1 + (r − 1)qk

NC .

(−1)kqkNA + (−1)k−1

(cid:0)

Substituting the values for NA, NB and NC into the above expression and also
taking into account that N = rqk + qk−1 + s one readily veriﬁes that

(cid:0)

(cid:1)

(cid:0)

(cid:1)

nN +1 = 0 .

This means that the sequence ni can be continued for i beyond N and that it
will always be well deﬁned and cyclic. Furthermore it will satisfy the property
that

ni = nj ⇐⇒ i ≡ j

(mod N + 1) .

3 Proof of Theorem 1

3.1 Semi-homogeneous case

We begin by establishing Theorem 1 in the case {n′α − γ} = 0. Without loss
of generality we may assume that γ = n′α.
In what follows we will use the
following basic estimate

1
t

T

t=1
X

≤ 1 +

T

dt
t

1
Z

= log T + 1 .

(33)

Let (ni)i≥0 be the sequence deﬁned by (23) and (24) extended to all i as de-
scribed in Remark 5. Then, there exists a unique integer ℓ ∈ [0, N ] such that
nℓ = n′. By Theorem 3 and Remark 5, (nℓ, . . . , nℓ+N ) is the permutation of
integers (0, . . . , N ) such that

0 = {(nℓ − n′)α} < {(nℓ+1 − n′)α} < · · · < {(nℓ+N − n′)α} < 1 .

(34)

Hence

1
{(n − n′)α}

=

N

j=1
X

X0≤n≤N
n6=n′

1
{(nℓ+j − n′)α}

,

(35)

where the sum on the right of (35) is of decreasing terms. We shall be consid-
ering two cases depending on the relative size of δA and δB.

Case (i): δA < δB. Note that this means that r 6= ak+1 and that K = k, where
k is as in Theorem 3 and K is as in Theorem 1. Given an index j with ℓ ≤ j ≤
ℓ + N , let hj denote the largest integer such that 0 ≤ hj ≤ max{0, ℓ + N − j}
and

{(nj+i − n′)α} − {(nj+i−1 − n′)α} = δA for all i with 1 ≤ i ≤ hj.

(36)

8

By (23) and (24), we have that {(nj+i − n′)α} − {(nj+i−1 − n′)α} = δA if and
only if nj+i − nj+i−1 = (−1)kqk. Hence nj+hj = nj + hj(−1)kqk. Now, since
0 ≤ nj+hj , nj ≤ N , we must have that

hj =

(−1)k(nj+hj − nj)
qk

=

|nj+hj − nj|
qk

≤

N
qk (cid:21)

(cid:20)

=: H .

(37)

Hence, by (33) and the fact that δA = |Dk|, we have that the ﬁrst H terms on
the right of (35) in total give us at most

H

j=1
X

1
jδA

<

1
|Dk|

(log H + 1)

(13)
< 2qk+1

log

(cid:18)

(cid:18)

N
qk (cid:19)

+ 1

(cid:19)

(38)

which is the right most term in (5), since k = K.

Now consider the remaining terms of (35):

N
j=H+1{(nℓ+j − n′)α}−1. By
(37), amongst any H + 1 consecutive gaps in (34), there will be at least one of
length δB or δC. Therefore, writing j by division with remainder as t(H + 1)+ u
with 0 ≤ u ≤ H we get that

P

{(nℓ+j − n′)α} =

j

{(nℓ+i − n′)α} − {(nℓ+i−1 − n′)α}
(cid:17)

gaps

i=1 (cid:16)
X

≥ t(δB + HδA).

Observe that

|

t =

{z

}

j
H + 1

(cid:20)

≤

(cid:21)

(cid:20)

N
[N/qk] + 1

(cid:21)

≤ qk

and that t ≥ 1 if and only if j ≥ H + 1. Then

N

j=H+1
X

1
{(nℓ+j − n′)α}

≤

qk

H

t=1
X

u=0
X

1
t(δB + HδA)

≤

H + 1
δB + HδA

1
t

.

qk

t=1
X

(39)

Note that r = [(N − qk−1)/qk] ≤ H. Then, using the explicit values for δA and
δB given in Theorem 3 and inequalities (13), we get that

H + 1
δB + HδA

≤

H + 1
(ak+1 + H − r)|Dk|

≤

H + 1
ak+1|Dk|

≤

(qk+1 + qk)(H + 1)
ak+1

.

(40)

By (3), we have that

qk+1 + qk
ak+1

= qk +

1
ak+1

(qk + qk−1) .

(41)

Since r 6= ak+1 we must have that ak+1 ≥ 2 and since qk−1 < qk we then
conclude that (41) is bounded above by 2qk. Putting this together with (40)
and the facts that H ≤ N/qk and qk ≤ N we get that

H + 1
δB + HδA

≤ 2qk(N/qk + 1) ≤ 4N .

(42)

9

This together with (39) and (33) gives the left most term on the right of (5)
and thus completes the proof of (5).

Case (ii): δA > δB. Note that this means that r = ak+1 and that K = k + 1.
Since in this case δB = |Dk+1| is the smallest gap, we have that

1
{(nℓ+1 − n′)α}

≤

1
δB

(13)
≤ 2qk+2 = 2qK+1 ≤ 2qK+1

log

(cid:18)

(cid:18)

N
qK (cid:19)

+ 1

,

(43)

(cid:19)

which gives the right most term in (5). Now consider the remaining terms of
(35), namely

N
j=2{(nℓ+j − n′)α}−1.

Given an index j with ℓ ≤ j ≤ ℓ + N , let hj denote the largest integer such

P

that 0 ≤ hj ≤ max{0, ℓ + N − j} and

{(nj+i − n′)α} − {(nj+i−1 − n′)α} = δB for all i with 1 ≤ i ≤ hj.

(44)

By (23) and (24), we have that {(nj+i−n′)α}−{(nj+i−1−n′)α} = δB if and only
if nj+i − nj+i−1 = (−1)k−1
qk−1 +
rqk

. Now, since 0 ≤ nj+hj , nj ≤ N , we must have that

. Hence nj+hj = nj + hj(−1)k−1

qk−1 + rqk

(cid:0)

(cid:1)

hj =

(−1)k(nj+hj − nj)
qk−1 + rqk

=

(cid:0)

(cid:1)
|nj+hj − nj|
qk−1 + rqk

≤

N
qk−1 + rqk (cid:21)

(cid:20)

(17)
= 1 .

(45)

Hence, there may not be two consecutive δB-gaps in (34) and every other gap
in there is of length at least δA. Therefore, writing j by division with remainder
as 2t + u with 0 ≤ u ≤ 1 we get that

{(nℓ+j − n′)α} =

j

{(nℓ+i − n′)α} − {(nℓ+i−1 − n′)α}
(cid:17)

gaps

i=1 (cid:16)
X

≥ t(δB + δA).

Observe that

t =

|

≤

j
2

{z

}

N
2

≤

qk+1 + qk
2

< qk+1 = qK

(cid:21)

(cid:20)
and that t ≥ 1 if and only if j ≥ 2. Then

(cid:21)

(cid:20)

(cid:21)

(cid:20)

N

j=2
X

1
{(nℓ+j − n′)α}

≤

qK

1

t=1
X

u=0
X

1
t(δB + δA)

≤

2
δB + δA

1
t

.

qK

t=1
X

(46)

Then, using the explicit values for δA and δB given in Theorem 3 and inequalities
(13), we get that

2
δB + δA

≤

2
|Dk| + |Dk+1|

≤

2
|Dk|

(13)
≤ 2(qk+1 + qk).

(47)

Since r = ak+1 we must have that N = rqk + qk−1 + s ≥ qk+1. Putting this
together with (47) we get that

2
δB + δA

≤ 4N .

10

(48)

This together with (46) and (33) gives the left most term on the right of (5)
and thus completes the proof of (5) in Case (ii).

Finally, note that the condition n ≡ n′ (mod qK) excludes the terms con-
tributing to the right most term of (5). Hence (6) follows and the proof of
Theorem 1 is complete in the semi-homogeneous case.

3.2 The case of arbitrary γ

Without loss of generality assume that 0 < γ < 1 (the case when γ = 0 is
covered by the semi-homogeneous case). Then,

{nα − γ} =

{nα} − γ

if {nα} ≥ γ ,

(

{nα} − γ + 1 if {nα} < γ .

(49)

Let ℓ be the largest integer in the range 0 ≤ ℓ ≤ N such that {nℓα} < γ.
Since {0α} = 0 < γ, ℓ does exist. First assume that ℓ < N . Set n′ = nℓ+1.
Then, if ℓ + 1 ≤ i ≤ N we get that

{niα − γ}

(49)
= {niα} − γ ≥ {niα} − {nℓ+1α} = {(ni − n′)α} ,

while if 0 ≤ i ≤ ℓ we get that

{niα − γ}

(49)
= {niα} − γ + 1 ≥ {niα} − {nℓ+1α} + 1 = {(ni − n′)α} .

Now assume that ℓ = N . Deﬁne n′ = 0. Then for all 0 ≤ i ≤ N

{niα − γ}

(49)
= {niα} − γ + 1 ≥ {niα} = {(ni − n′)α} .

In either case we have that TN (α, γ) ≤ TN (α, {n′α}) with appropriately de-
ﬁned n′ and therefore we ﬁnish the proof of the general case of Theorem 1 by
appealing to the semi-homogeneous case that we have already considered in
§3.1.

4 Generalisations

The proof of Theorem 1 given above can be easily generalised to give a bound
on the following more general sum:

T b
N (α, γ) :=

1
{nα − γ}b .

X0≤n≤N
n6=n′

11

Theorem 4. Let N ∈ N, α ∈ R\Q, pk/qk denote the convergents to α and
K = K(N, α) be the largest integer satisfying qK ≤ N . Further, let γ ∈ R and
n′ ∈ [0, N ] be an integer given by (2). Then

T b
N (α, γ) ≤

where ζ(b) =

∞
j=1 j−b.






21+bζ(b)N b + 2bζ(b)qb

K+1

if b > 1

21+b
1−b N + 2b

1−b qb

K+1(N/qK )1−b

if b < 1 ,

P

Proof. The arguments are similar to the proof of Theorem 1. We therefore
only describe the relevant changes in the calculations made in the proof of
Theorem 1. To begin with, note that the general case is again reduced to
the semi-homogeneous case. First, assume that b > 1. Then, in Case (i),
inequalities (38) will be replaced by

H

1
{(nℓ+j − n′)α}b ≤

H

1
(jδA)b <

j=1
X
while (39) will be replaced by

j=1
X

1
|Dk|b

H

j=1
X

j−b < ζ(b)(2qK+1)b = 2bζ(b)qb

K+1 ,

N

j=H+1
X

1
{(nℓ+j − n′)α}b ≤

qk

H

t=1
X

u=0
X

1

(t(δB + HδA))b ≤ ζ(b)

H + 1
(δB + HδA)b

= ζ(b)

H + 1
(δB + HδA)

(cid:18)

b

(cid:19)

(H + 1)1−b

(42)
≤ ζ(b)(4N )b(H + 1)1−b

(∗)
≤ ζ(b)(4N )b(N/qK )1−b

= 4bζ(b)N qb−1

K

qK ≤N

≤ 4bζ(b)N b ,

where (∗) is due to the inequalities b > 1 and H + 1 = [N/qK ] + 1 ≥ N/qK .

In Case (ii), (43) will be replaced by

1

{(nℓ+1 − n′)α}b ≤ (2qK+1)b ≤ 2bζ(b)qb

K+1 ,

since ζ(b) > 1, while (46) will be replaced by

N

j=2
X

1
{(nℓ+j − n′)α}

≤

qK

1

t=1
X

u=0
X

1

(t(δB + δA))b ≤ ζ(b)

2
(δB + δA)b

= 21−bζ(b)

b

2
δB + δA (cid:19)

(cid:18)

12

(48)
≤ 21−bζ(b) (4N )b = 21+bζ(b)N b .

Now assume that b < 1. In this case we will use the following inequality

instead of (33)

T

t=1
X

1
tb ≤ 1 +

1
Z

T

dt
tb =

T 1−b − b
1 − b

≤

T 1−b
1 − b

.

Then, in Case (i), (38) will be replaced by

1
{(nℓ+j − n′)α}b ≤

H

j=1
X

1
(jδA)b =

1
|Dk|b

H

j=1
X

j−b <

1
1 − b

H

j=1
X

(2qK+1)b(N/qK )1−b ,

while (39) will be replaced by

N

j=H+1
X

1
{(nℓ+j − n′)α}b ≤

qk

H

1
(t(δB + HδA))b

b

≤

t=1
X

u=0
X
H + 1
(δB + HδA)
≤ (4N )b(2N/qK )1−b q1−b

(cid:19)

(cid:18)

(H + 1)1−b q1−b
K
1 − b

K
1 − b

=

21+b
1 − b

N .

In Case (ii), (43) will be replaced by

1

{(nℓ+1 − n′)α}b ≤ (2qK+1)b ≤

1
1 − b

(2qK+1)b(N/qK )1−b ,

while (46) will be replaced by

N

j=2
X

1
{(nℓ+j − n′)α}

qK

1

≤

1

(t(δB + δA))b ≤ 21−b

t=1
X

u=0
X
≤ 21−b(4N )b q1−b
K
1 − b

=

21+b
1 − b

b q1−b
K
1 − b

(cid:18)

2
δB + δA (cid:19)
21+b
1 − b

N bq1−b

K ≤

N .

Remark 6. Using the same argument as in Corollary 1 one can easily get an
analogue of Theorem 4 for sums that involve the distance to the nearest integer.
Finally, note that using the partial summation formula (see for example [5]) an
interested reader can readily deduce upper bounds for the even more general
sums of the form

1
na{nα − γ}b

and

1
naknα − γkb ,

where a ≥ 0 and b > 0.

X

X

13

References

[1] P. Alessandri, V. Berth´e, Three distance theorems and combinatorics

on words, Enseignement Math´ematique 44 (1998), 103-132.

[2] J. Beck, Probabilistic Diophantine approximation I: Kronecker sequences,

Ann. of Math. (2) 140 (1994), no. 2, 449–502.

[3] J. Beck, Probabilistic Diophantine approximation: Randomness in Lat-

tice Point Counting, Springer Monographs in Mathematics, 2014.

[4] H. Behnke, Zur theorie der diophantischen approximationen, Abh. Math.

Sem. Univ. Hamburg 3 (1924), no. 1, 261–318.

[5] V. Beresnevich, A. Haynes, S. Velani, Sums of reciprocals of frac-
tional parts and multiplicative Diophantine approximation, Mem. Amer.
Math. Soc. (to appear), arXiv:1511.06862.

[6] N. Chevallier, Distances dans la suite des multiples d’un point du tore

`a deux dimensions, Acta Arith. 74 (1996), 47-59.

[7] N. Chevallier, Meilleures approximations d’un ´el´ement du tore T2 et
g´eom´etrie de la suite des multiples de cet ´el´ement, Acta Arith. 78 (1996),
19-35.

[8] N. Chevallier, G´eom´etrie des suites de Kronecker, Manuscripta Mathe-

matica 94, no. 1 (1997), 231-241.

[9] S. D. Chowla, Some problems of diophantine approximation (I), Math.

Z., 33 (1931), no. 1, 544-563.

[10] J. H. Halton, The distribution of the sequence {nξ} (n = 0, 1, 2, . . .),

Proc. Cambridge Phil. Soc. 71 (1965), 665-670.

[11] G. Hardy, J. Littlewood, Some problems of diophantine approxima-
tion: The lattice-points of a right-angled triangle, Proc. London Math. Soc.
(2) 20 (1922), 15-36.

[12] G. Hardy, J. Littlewood, Some problems of diophantine approxima-
tion: The lattice-points of a right-angled triangle (second memoir), Ab-
handlungen aus dem Mathematischen Seminar der Hamburgischen Uni-
versit¨at 9 (1922), 212-249.

[13] G. Hardy, J. Littlewood, Some problems of diophantine approxima-

tion: a series of cosecants, Bull. Calcutta Math. Soc. 20 (1930), 251-266.

[14] A. Y. Khintchine, Continued fractions. Dover Publications, 1997.

[15] J. F. Koksma, Diophantische Approximationen. (German) Reprint.

Springer-Verlag, Berlin-New York, 1974.

[16] L. Kuipers, H. Niederreiter, Uniform distribution of sequences. Wiley-

Interscience, John Wiley & Sons, New York-London-Sydney, 1974.

[17] A. H. Kruse, Estimates of

N
k=1 k−s hkxi−t. Acta Arith. 12 (1966/1967),

229-261.

P

[18] S. Lang, Introduction to Diophantine Approximations, Springer Science

& Business Media, 1995.

14

[19] T. H. Lˆe, J. D. Vaaler, Sums of products of fractional parts. Proc.

Lond. Math. Soc. (3) 111 (2015), no. 3, 561-590.

[20] M. Mayero, The three gap theorem (Steinhaus Conjecture), Types for

Proofs and Programs, Springer Berlin Heidelberg, 2000, 162-173.

[21] T. Ravenstein, The three gap theorem (Steinhaus Conjecture), J. Aus-

tralian Math. Soc. (Series A) 45 (1988), no. 3, 360-370.

[22] T. Ravenstein, G. Winley, K. Tognetti, Characteristics and the

three gap theorem, Fibonacci Quarterly 28 (1990), no. 3, 204-214.

[23] A. Rockett, P. Sz¨usz, Continued Fractions, World Scientiﬁc, Singapore,

1992.

[24] W. M. Schmidt, Metrical theorems on fractional parts of sequences,

Trans. Amer. Math. Soc. 110 (1964), 493-518.

[25] A. Siegel, Th´eor`eme des trois longueurs et suites sturmiennes: mots

d’agencement des longueurs, Acta Arith 97 (2001), no. 3, 195-210.

[26] Y. Sinai, and C. Ulcigrai, Estimates from above of certain double
trigonometric sums. J. Fixed Point Theory Appl. 6 (2009), no. 1, 93-113.

[27] N. B. Slater, Gaps and steps for the sequence nθ mod 1, Proc. Cambridge

Phil. Soc. 73 (1967), 1115-1122.

[28] V. T. S´os, On the theory of diophantine approximations. I, Acta Math.

Acad. Sci. Hungar. 8 (1957), 461-472.

[29] V. T. S´os, On the distribution mod 1 of the sequence nα, Ann. Univ. Sci.

Budapest. E¨otv¨os Sect. Math. 1 (1958), 127-134.

[30] J. Sur´anyi, ¨Uber die Anordnung der Vielfachen einer reelen Zahl mod 1,

Ann. Univ. Sci. Budapest. E¨otv¨os Sect. Math. 1 (1958), 107-111.

[31] S. ´Swierckowski, On successive settings of an arc on the circumference

of a circle, Fund. Math. 46 (1958), 187-189.

[32] A. Walfisz, ¨Uber einige trigonometrische Summen. (German) Math. Z.

33 (1931), no. 1, 564-601.

[33] A. Walfisz, ¨Uber einige trigonometrische Summen II. (German) Math.

Z. 35 (1932), no. 1, 774-788.

15

