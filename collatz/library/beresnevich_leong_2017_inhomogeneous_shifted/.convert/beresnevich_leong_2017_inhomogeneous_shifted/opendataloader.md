arXiv:1712.03758v1 [math.NT] 11 Dec 2017

Sums of reciprocals and the three distance theorem

Victor Beresnevich∗ Nicol Leong

Abstract

In this paper we investigate the sums of reciprocals to an arithmetic progression taken modulo one, that is sums of {nα − γ}−1, where α and γ are real parameters and { ·} is the fractional part of a real number. Bounds for these sums have been studied for a long while in connection with various applications. In this paper we develop an alternative technique for obtaining upper bounds for the sums and obtain new eﬃcient and fully explicit results. The technique uses the so-called three distance theorem.

# 1 Introduction

Throughout, given an x ∈ R, we write [x] for its integer part, {x} = x − [x] for its fractional part and x for the distance of x from the nearest integer. Throughout α,γ ∈ R and α is irrational. The key object of interest of this paper is the following sum

1 {nα − γ}

TN(α,γ) :=

0≤n≤N n =n′

(1)

where N ∈ N and 0 ≤ n′ ≤ N is an integer such that {n′α − γ} = min

{nα − γ}. (2)

0≤n≤N

Note that n′ depends on α, γ and N and, since α is irrational, n′ is unique. One obvious reason for imposing the condition n = n′ in (1) is to avoid a vanishing denominator. However, even if {n′α−γ} does not vanish the term {n′α−γ}−1 cannot be bounded by a function of N and α. This is because, for any given N and α, the parameter γ can be arbitrarily close to one of the points {nα} with 0 ≤ n ≤ N. Also in this paper, we shall consider the sums with {nα − γ} replaced by nα − γ and the more general expression na{nα − γ}b – see the last section.

∗Supported by EPSRC grant EP/J018260/1

There are various applications of bounds on TN(α,γ), e.g. for counting lattice points in polygons, in the theory of uniform distribution, metric theory of Diophantine approximation and so on. The above sums have therefore been studied in depth for a long while and also recently, see, for example, [2], [3], [4], [5], [9], [11], [12], [13], [15, pp.108-110], [16], [17], [19], [24], [26], [32], [33].

The purpose of this paper is to introduce yet another technique for studying the above sums and obtain new results as well as recover known bounds in a more precise form. A detailed overview of previously obtained bounds for the sums of reciprocals can be found in the recent paper [5]. The technique we propose makes use of the so-called Three Distance Theorem, see §2. This theorem relies on the theory of continued fractions. The facts from the theory of continued fractions we use in this paper can be found in any textbook on the topic, for example, [14], [18] or [23].

From now on, unless otherwise stated, [a0;a1,a2,... ] will denote the simple continued fraction expansion of a ﬁxed real irrational number α, where the ak are partial quotients. Thus, a0 ∈ Z, a1,a2,··· ∈ N are the unique integers such that

1 a1 +

.

α = a0 +

1 a2 + ...

Further, pk/qk = [a0;a1,a2,... ,ak] will denote the kth convergent to α. Recall that the numbers pk and qk are coprime integers that satisfy the following recurrence relations:

qk+1 = ak+1qk + qk−1, pk+1 = ak+1pk + pk−1 (k ≥ 0) (3) with p0 = a0, p−1 = 1, q0 = 1, q−1 = 0, and

qk+1pk − qkpk+1 = (−1)k+1 (k ≥ −1). (4) Our key result concerting TN(α,γ) is the following.

Theorem 1. Let N ∈ N, α ∈ R\Q, pk/qk denote the convergents to α and K = K(N,α) be the largest integer satisfying qK ≤ N. Further, let γ ∈ R and n′ ∈ [0,N] be an integer given by (2). Then

TN(α,γ) &lt; 4N (log qK + 1) + 2qK+1 log

N qK

+ 1 (5)

and furthermore

1 {nα − γ}

&lt; 4N (log qK + 1) . (6)

0≤n≤N n ≡n′ (mod qK)

- Remark 1. The sequence (qk)k≥1 of the denominators of the convergents to α is the unique largest increasing sequence of positive integers such that q1α &gt;


q2α &gt; q3α &gt; ... . Since for any positive integer q we have that q(−α) = qα , we have that qk(−α) = qk(α) for all α. Therefore Theorem 1 is applicable

to −α, resulting in the same bounds. Further for any real number x note that x = min({x},{−x}) and furthermore that 12 ≤ max({x},{−x}) ≤ 1. Hence

1 {x}

+

1 &lt;

1 {−x}

−

1 x

≤ 2. (7)

We shall use the above observations to prove the following

Corollary 1. Let N, α, pk/qk and K be the same as in Theorem 1. Further, let γ ∈ R and n∗ ∈ [0,N] be an integer such that

n∗α − γ = min

0≤n≤N

nα − γ .

Then

1 nα − γ

0≤n≤N n =n∗

≤ 8N(log qK + 1) + 4qK+1 log

N qK

+ 2 . (8)

Proof. Let n′ be the same as in Theorem 1 and similarly let n′′ be the unique integer in [0,N] such that {n′′(−α) + γ} = min0≤n≤N{n(−α) + γ}. Then, by

- Theorem 1 and inequalities (7), we have that


1 {nα − γ}

1 {−(nα − γ)}

1 nα − γ

≤

+

0≤n≤N n =n′

0≤n≤N n =n′′

0≤n≤N n =n′,n′′

N qK

+ 1 . (9)

≤ 8N (log qK + 1) + 4qK+1 log

Note that n∗ is either n′ or n′′. If n′ = n′′ then we also have that n′α−n′′α ≥ qKα since qK is the largest best approximation ≤ N and 1 ≤ |n′ − n′′| ≤ N.

Therefore, the max{ n′α − γ , n′′α − γ } ≥ 21 qKα ≥ 1/(4qK+1). Hence min

1 n′′α − γ

1 n′α − γ

,

≤ 4qK+1

and combining this with (9) completes the proof.

# 2 The Three Distance Theorem

The main question we discuss in this section is the following: given an N ∈ N and α ∈ R, what can we say about the distribution of the points

{α},{2α},... ,{Nα} (10)

in the unit interval [0,1)? Equivalently this question can be posed using circle rotations on identifying [0,1) with the unit circle in the usual way via the map α  → e2πiα. The following statement conjectured by Hugo Steinhaus is widely known as the three distance theorem or three gaps theorem.

- Theorem 2 (The Three Distance Theorem). For any α ∈ R\Q and any integer N ≥ 1 the points (10) partition [0,1] into N + 1 intervals which lengths take at most 3 diﬀerent values δA, δB and δC with δC = δA + δB.

There are various generalisations of the above fact and several independent proofs, in particular in [10, 20, 21, 27, 28, 29, 30, 31]. Remarkably, the length of the gaps as well as the number of gaps of every length can be exactly speciﬁed using the continued fraction expansion of α. Within this paper we will use an even more reﬁned statement which in addition speciﬁes the order in which the intervals of each length appear. The theorem will require the theory of continued fractions. Some basic notation and facts of this theory have already been recalled in the introduction above. In addition, for k ≥ 0, we deﬁne the following quantities, which measure how the kth convergent approximates α:

Dk = qkα − pk. (11) By (3) and the deﬁnition of Dk, we clearly have that

ak+1Dk = Dk+1 − Dk−1 (k ≥ 1). (12)

The following well known statement, that can be found in [18], reveals the approximation properties of the convergents to α:

Lemma 1. The sequence of even convergents p2k/q2k is strictly increasing, the sequence of odd convergents p2k+1/q2k+1 is strictly decreasing. Both converge to α and furthermore we have that

- 1

- 2qk+1


&lt;

1 qk+1 + qk

&lt; |Dk| &lt;

1 qk+1

. (13)

Since qk ≥ 2 for k ≥ 2, we have from the above lemma that Dk = (−1)k qkα for all k ≥ 1. Also we have that Dk alternates the sign, that is

DkDk+1 &lt; 0 (k ≥ 0). (14) In particular, in view of (12) and (14) we have that

ak+1|Dk| + |Dk+1| = |Dk−1| (k ≥ 1). (15)

We are now ready to state the full version of the three distance theorem that we will use in this paper.

- Theorem 3. Let α ∈ R\Q, [a0;a1,a2,... ] be the continued fraction expansion of α, pk/qk be the convergents to α and Dk = qkα − pk. Then for any N ∈ N there exists a unique integer k ≥ 0 such that


qk + qk−1 ≤ N &lt; qk+1 + qk (16)

and unique integers r and s satisfying

N = rqk + qk−1 + s, 1 ≤ r ≤ ak+1, 0 ≤ s ≤ qk − 1, (17) such that the points {α},{2α},... ,{Nα} split [0,1] into N +1 intervals, namely J0 := 0,{n1α} , J1 := {n1α},{n2α} , . . . , JN := {nNα},1 , (18)

of which

- NA := N + 1 − qk are of length δA := |Dk|, (19)
- NB := s + 1 are of length δB := |Dk+1| + (ak+1 − r)|Dk|, (20)
- NC := qk − s − 1 are of length δC := δA + δB. (21)


Furthermore, the unique permutation (n1,... ,nN) of (1,... ,N) such that

0 &lt; {n1α} &lt; {n2α} &lt; ... &lt; {nN−1α} &lt; {nNα} &lt; 1 (22) can be found by setting n0 := 0 and then deﬁning

ni+1 := ni + ∆i for i = 0,... ,N − 1, (23) where

 

(−1)kqk if ni ∈ A, (−1)k−1 qk−1 + rqk if ni ∈ B , (−1)k−1 qk−1 + (r − 1)qk if ni ∈ C

(24)

∆i :=



and

- A := n ∈ Z ∩ [0,N] : 0 ≤ n + (−1)kqk ≤ N ,
- B := n ∈ Z ∩ [0,N] : 0 ≤ n + (−1)k−1 qk−1 + rqk ≤ N ,
- C := n ∈ Z ∩ [0,N] : n ∈/ (A ∪ B)


(25)

are disjoint subsets of integers; the length of the intervals (18) is given by

|Ji| =   

- δA if ni ∈ A,
- δB if ni ∈ B,
- δC if ni ∈ C.


(26)

- Remark 2. Strictly speaking Theorem 3 is not new and can be assembled from published results. The closest versions can be found in [1]. However, given that Theorem 3 underpins our approach, in §2.1 we present a complete yet short proof of the result, which also makes this paper self-contained.
- Remark 3. Throughout this paper the length of the interval Ji will be referred to as the ith gap. It is clear from (13) that |Dk+1| &lt; |Dk|. Hence, δB &lt; δA if and only if r = ak+1, and if r = ak+1, δA will be the smallest (of δA, δB and δC) gap.
- Remark 4. As α is irrational, δA, δB and δC are distinct. In fact, while the two gaps δA and δB always appear, δC-gaps exist if and only if s &lt; qk − 1. There are inﬁnitely many integers N for which there are only two gaps. The structure and the transformation rules for partitioning intervals are studied in details in [21]. Other in-depth studies involving the two-gaps case can be found in [6, 7, 8, 22, 25].


## 2.1 Proof of Theorem 3

Observe that (qk +qk−1)k≥0 is a strictly increasing sequence of integers starting from q0 + q−1 = 1, whence the existence of k satisfying (16) readily follows. Next, observe that qk ≤ N −qk−1 &lt; qk+1 +qk −qk−1 = (ak+1 +1)qk. Therefore, by division with remainder, r and s satisfying (17) exist and are unique.

Now we verify that A ∩ B = ∅. Indeed, if there existed n ∈ A ∩B, then for even k we would have that

s&lt;qk

n∈B

n∈A

rqk + qk−1

≤ n

≤ N − qk = rqk + qk−1 + s − qk

&lt; rqk + qk−1 , while for odd k we would have that

qk

n∈A

≤ n

n∈B

≤ N − (rqk + qk−1) = s &lt; qk.

In both instances we would get a contradiction. In addition, note that C is disjoint from A and from B simply by its deﬁnition.

Now we show that

0 ≤ ni ≤ N for all 0 ≤ i ≤ N . (27)

We use induction on i. Clearly, n0 = 0 satisﬁes the inequalities. Now assuming that i &lt; N and 0 ≤ ni ≤ N we shall verify that 0 ≤ ni+1 ≤ N. Indeed, if ni ∈ A ∪ B this claim follows immediately from the deﬁnitions of A and B and

- (23). Thus we only need to consider ni ∈ C. First assume that k is even. Then, since ni  ∈ A, we have that ni &gt; N − qk and therefore


ni+1 (23)= ni − qk−1 + (r − 1)qk ≥ N − qk − qk−1 + (r − 1)qk (17)= rqk + qk−1 + s − qk − qk−1 + (r − 1)qk = s ≥ 0

while clearly ni+1 &lt; ni ≤ N as required. Now assume that k is odd. Then, since ni  ∈ A, we have that ni &lt; qk and therefore

ni+1 (23)= ni + qk−1 + (r − 1)qk &lt; qk + qk−1 + (r − 1)qk (17)= N − s ≤ N

while clearly 0 ≤ ni &lt; ni+1. This completes the proof of (27). The disjointness of A, B and C together with (27) imply that ni given by (23) is well deﬁned.

Next, by (19), (20), (21) and (25), we have that

NA = #A, NB = #B, NC = #C and NA + NB + NC = N + 1. (28) Furthermore,

NAδA + NBδB + NCδC = (N − s)δA + qkδB

= (rqk + qk−1)|Dk| + qk(|Dk+1| + (ak+1 − r)|Dk|)

= ak+1qk + qk−1 |Dk| + qk|Dk+1| (3)= qk+1|Dk| + qk|Dk+1|

(14)= |qk+1Dk − qkDk+1| (11)= | − qk+1pk + qkpk+1| (4)= 1. (29)

In particular, it means that δA, δB and δC are all strictly less than 1, except when N = 1 in which case NC = 0 and δC = 1.

Next we will show that for 0 ≤ i &lt; N

{(ni+1 − ni)α} =   

- δA if ni ∈ A,
- δB if ni ∈ B,
- δC if ni ∈ C.


(30)

We shall use (23) and (24). In the case ni ∈ A we have that {(ni+1 − ni)α} = {(−1)kqkα} = {(−1)k(qkα − pk)} = {|Dk|} = {δA} = δA ,

- since 0 &lt; δA &lt; 1. In the case ni ∈ B we have that {(ni+1 − ni)α} = {(−1)k−1 qk−1 + rqk α} (3)= {(−1)k−1 qk+1 − (ak+1 − r)qk α}

= {(−1)k−1 qk+1α − pk+1 − (ak+1 − r)(qkα − pk) }

= {|Dk+1| + (ak+1 − r)|Dk|} = {δB} = δB ,

- since 0 &lt; δB &lt; 1. Finally, in the case ni ∈ C we have that {(ni+1 − ni)α} = {(−1)k−1 qk−1 + (r − 1)qk α}


(3)= {(−1)k−1 qk+1 − (ak+1 + 1 − r)qk α}

= {(−1)k−1 qk+1α − pk+1 − (ak+1 + 1 − r)(qkα − pk) }

= {|Dk+1| + (ak+1 + 1 − r)|Dk|} = {δC} = δC , since in this case NC = 0 and so 0 &lt; δC &lt; 1.

Now, we prove (22). First of all note that 0 &lt; {n1α} since α is irrational. The proof continues by induction. Suppose that 1 ≤ i &lt; N and that 0 &lt; {n1α} &lt; ··· &lt; {niα}. This means that n0,n1,... ,ni are all diﬀerent. Therefore, by (30) and the disjointness of A, B and C, we get that

- i
- j=0


{(nj+1 − nj)α} &lt; NAδA + NBδB + NCδC (29)= 1. (31)

Therefore,

- i
- j=0{(nj+1 − nj)α} = { ij=0(nj+1 − nj)α} = {(ni+1 − n0)α} = {ni+1α}.


Similarly, ij−=01{(nj+1 − nj)α} = {niα} and thus {ni+1α} = {(ni+1 − ni)α} + {niα} &gt; {niα}. (32)

This completes the proof of (22). Furthermore, since n0 = 0, by (22) and(27), we have that (n1,... ,nN) is the required permutation of (1,... ,N).

Finally, (30) and (32) verify (26) for 0 ≤ i ≤ N − 1, while the facts that n0,... ,nN are all diﬀerent and lie in the disjoint sets A, B and C put together with (29) implies (26) for i = N. In turn, (19), (20) and (21) are a consequence of (26) and (28), namely that NA = #A, NB = #B, NC = #C. The proof of

- Theorem 3 is thus complete. ⊠


- Remark 5. Since 0 ≤ nN ≤ N, one can formally deﬁne nN+1 using (23) and


- (24). This number is easy to compute since amongst ∆0,... ,∆N there are clearly NA values of (−1)kqk, NB values of (−1)k−1 qk−1 +rqk and NC values of (−1)k−1 qk−1 + (r − 1)qk . Hence, nN+1 is exactly


(−1)kqkNA + (−1)k−1 qk−1 + rqk NB + (−1)k−1 qk−1 + (r − 1)qk NC .

Substituting the values for NA, NB and NC into the above expression and also taking into account that N = rqk + qk−1 + s one readily veriﬁes that

nN+1 = 0.

This means that the sequence ni can be continued for i beyond N and that it will always be well deﬁned and cyclic. Furthermore it will satisfy the property that

ni = nj ⇐⇒ i ≡ j (mod N + 1).

# 3 Proof of Theorem 1

## 3.1 Semi-homogeneous case

We begin by establishing Theorem 1 in the case {n′α − γ} = 0. Without loss of generality we may assume that γ = n′α. In what follows we will use the following basic estimate

T

1 t

t=1

≤ 1 +

T

dt t

= log T + 1. (33)

1

Let (ni)i≥0 be the sequence deﬁned by (23) and (24) extended to all i as described in Remark 5. Then, there exists a unique integer ℓ ∈ [0,N] such that nℓ = n′. By Theorem 3 and Remark 5, (nℓ,... ,nℓ+N) is the permutation of integers (0,... ,N) such that

0 = {(nℓ − n′)α} &lt; {(nℓ+1 − n′)α} &lt; ··· &lt; {(nℓ+N − n′)α} &lt; 1. (34) Hence

N

1 {(nℓ+j − n′)α}

1 {(n − n′)α}

=

, (35)

j=1

0≤n≤N n =n′

where the sum on the right of (35) is of decreasing terms. We shall be considering two cases depending on the relative size of δA and δB.

- Case (i): δA &lt; δB. Note that this means that r = ak+1 and that K = k, where k is as in Theorem 3 and K is as in Theorem 1. Given an index j with ℓ ≤ j ≤


ℓ + N, let hj denote the largest integer such that 0 ≤ hj ≤ max{0,ℓ + N − j} and

{(nj+i − n′)α} − {(nj+i−1 − n′)α} = δA for all i with 1 ≤ i ≤ hj. (36)

By (23) and (24), we have that {(nj+i − n′)α} − {(nj+i−1 − n′)α} = δA if and only if nj+i − nj+i−1 = (−1)kqk. Hence nj+hj = nj + hj(−1)kqk. Now, since 0 ≤ nj+hj,nj ≤ N, we must have that

(−1)k(nj+hj − nj) qk

hj =

=

|nj+hj − nj| qk

≤

N qk

=: H . (37)

Hence, by (33) and the fact that δA = |Dk|, we have that the ﬁrst H terms on the right of (35) in total give us at most

H

1 jδA

j=1

&lt;

1 |Dk|

(log H + 1)

(13)

&lt; 2qk+1 log

N qk

+ 1 (38)

which is the right most term in (5), since k = K.

Now consider the remaining terms of (35): Nj=H+1{(nℓ+j − n′)α}−1. By (37), amongst any H + 1 consecutive gaps in (34), there will be at least one of length δB or δC. Therefore, writing j by division with remainder as t(H +1)+u with 0 ≤ u ≤ H we get that

j

{(nℓ+j − n′)α} =

i=1

{(nℓ+i − n′)α} − {(nℓ+i−1 − n′)α} gaps

≥ t(δB + HδA).

Observe that

j H + 1

N [N/qk] + 1

t =

≤ qk and that t ≥ 1 if and only if j ≥ H + 1. Then

≤

N

1 {(nℓ+j − n′)α}

j=H+1

qk

≤

t=1

H

1 t(δB + HδA)

≤

u=0

qk

H + 1 δB + HδA

t=1

1 t

. (39)

Note that r = [(N − qk−1)/qk] ≤ H. Then, using the explicit values for δA and δB given in Theorem 3 and inequalities (13), we get that

H + 1 δB + HδA

≤

H + 1 (ak+1 + H − r)|Dk|

≤

H + 1 ak+1|Dk|

≤

(qk+1 + qk)(H + 1) ak+1

. (40)

By (3), we have that

qk+1 + qk ak+1

= qk +

1 ak+1

(qk + qk−1). (41)

Since r = ak+1 we must have that ak+1 ≥ 2 and since qk−1 &lt; qk we then conclude that (41) is bounded above by 2qk. Putting this together with (40) and the facts that H ≤ N/qk and qk ≤ N we get that

H + 1 δB + HδA

≤ 2qk(N/qk + 1) ≤ 4N . (42)

This together with (39) and (33) gives the left most term on the right of (5) and thus completes the proof of (5).

- Case (ii): δA &gt; δB. Note that this means that r = ak+1 and that K = k + 1. Since in this case δB = |Dk+1| is the smallest gap, we have that


1 {(nℓ+1 − n′)α}

≤

(13)

1 δB

≤ 2qk+2 = 2qK+1 ≤ 2qK+1 log

N qK

+ 1 , (43)

which gives the right most term in (5). Now consider the remaining terms of

(35), namely Nj=2{(nℓ+j − n′)α}−1.

Given an index j with ℓ ≤ j ≤ ℓ + N, let hj denote the largest integer such that 0 ≤ hj ≤ max{0,ℓ + N − j} and

{(nj+i − n′)α} − {(nj+i−1 − n′)α} = δB for all i with 1 ≤ i ≤ hj. (44)

By (23) and (24), we have that {(nj+i−n′)α}−{(nj+i−1−n′)α} = δB if and only if nj+i − nj+i−1 = (−1)k−1 qk−1 +rqk . Hence nj+hj = nj +hj(−1)k−1 qk−1 + rqk . Now, since 0 ≤ nj+hj,nj ≤ N, we must have that

(−1)k(nj+hj − nj) qk−1 + rqk

=

hj =

|nj+hj − nj| qk−1 + rqk

≤

N qk−1 + rqk

(17)= 1. (45)

Hence, there may not be two consecutive δB-gaps in (34) and every other gap in there is of length at least δA. Therefore, writing j by division with remainder as 2t + u with 0 ≤ u ≤ 1 we get that

j

{(nℓ+j − n′)α} =

i=1

{(nℓ+i − n′)α} − {(nℓ+i−1 − n′)α} gaps

≥ t(δB + δA).

Observe that

j 2

N 2

qk+1 + qk 2

t =

&lt; qk+1 = qK and that t ≥ 1 if and only if j ≥ 2. Then

≤

≤

N

1 {(nℓ+j − n′)α}

j=2

qK

≤

t=1

1

1 t(δB + δA)

≤

u=0

qK

2 δB + δA

t=1

1 t

. (46)

Then, using the explicit values for δA and δB given in Theorem 3 and inequalities

(13), we get that

2 δB + δA

≤

2 |Dk| + |Dk+1|

≤

2 |Dk|

(13)

≤ 2(qk+1 + qk). (47)

Since r = ak+1 we must have that N = rqk + qk−1 + s ≥ qk+1. Putting this together with (47) we get that

2

≤ 4N . (48)

This together with (46) and (33) gives the left most term on the right of (5) and thus completes the proof of (5) in Case (ii).

Finally, note that the condition n ≡ n′ (mod qK) excludes the terms contributing to the right most term of (5). Hence (6) follows and the proof of Theorem 1 is complete in the semi-homogeneous case.

## 3.2 The case of arbitrary γ

Without loss of generality assume that 0 &lt; γ &lt; 1 (the case when γ = 0 is covered by the semi-homogeneous case). Then,

{nα − γ} =

{nα} − γ if {nα} ≥ γ , {nα} − γ + 1 if {nα} &lt; γ .

(49)

Let ℓ be the largest integer in the range 0 ≤ ℓ ≤ N such that {nℓα} &lt; γ. Since {0α} = 0 &lt; γ, ℓ does exist. First assume that ℓ &lt; N. Set n′ = nℓ+1. Then, if ℓ + 1 ≤ i ≤ N we get that

{niα − γ} (49)= {niα} − γ ≥ {niα} − {nℓ+1α} = {(ni − n′)α}, while if 0 ≤ i ≤ ℓ we get that

{niα − γ} (49)= {niα} − γ + 1 ≥ {niα} − {nℓ+1α} + 1 = {(ni − n′)α}. Now assume that ℓ = N. Deﬁne n′ = 0. Then for all 0 ≤ i ≤ N

{niα − γ} (49)= {niα} − γ + 1 ≥ {niα} = {(ni − n′)α}.

In either case we have that TN(α,γ) ≤ TN(α,{n′α}) with appropriately deﬁned n′ and therefore we ﬁnish the proof of the general case of Theorem 1 by appealing to the semi-homogeneous case that we have already considered in §3.1.

# 4 Generalisations

The proof of Theorem 1 given above can be easily generalised to give a bound on the following more general sum:

1 {nα − γ}b

TNb (α,γ) :=

.

0≤n≤N n =n′

- Theorem 4. Let N ∈ N, α ∈ R\Q, pk/qk denote the convergents to α and K = K(N,α) be the largest integer satisfying qK ≤ N. Further, let γ ∈ R and n′ ∈ [0,N] be an integer given by (2). Then


TNb (α,γ) ≤   

21+bζ(b)Nb + 2bζ(b)qKb +1 if b &gt; 1

21+b 1−b N + 12−bbqKb +1(N/qK)1−b if b &lt; 1,

where ζ(b) = ∞j=1 j−b.

Proof. The arguments are similar to the proof of Theorem 1. We therefore only describe the relevant changes in the calculations made in the proof of Theorem 1. To begin with, note that the general case is again reduced to the semi-homogeneous case. First, assume that b &gt; 1. Then, in Case (i), inequalities (38) will be replaced by

H

- j=1

1 {(nℓ+j − n′)α}b

≤

H

j=1

1 (jδA)b

&lt;

1 |Dk|b

H

j=1

j−b &lt; ζ(b)(2qK+1)b = 2bζ(b)qKb +1 ,

while (39) will be replaced by

N

j=H+1

1 {(nℓ+j − n′)α}b

≤

qk

t=1

H

u=0

1 (t(δB + HδA))b

≤ ζ(b)

H + 1 (δB + HδA)b

= ζ(b)

H + 1 (δB + HδA)

b

(H + 1)1−b

(42)

≤ ζ(b)(4N)b(H + 1)1−b

(∗) ≤ ζ(b)(4N)b(N/qK)1−b

= 4bζ(b)NqKb−1

qK≤N

≤ 4bζ(b)Nb , where (∗) is due to the inequalities b &gt; 1 and H + 1 = [N/qK] + 1 ≥ N/qK. In Case (ii), (43) will be replaced by

1 {(nℓ+1 − n′)α}b

≤ (2qK+1)b ≤ 2bζ(b)qKb +1 , since ζ(b) &gt; 1, while (46) will be replaced by

N

- j=2


1 {(nℓ+j − n′)α}

qK

≤

t=1

1

1 (t(δB + δA))b

u=0

= 21−bζ(b)

2

2 (δB + δA)b

≤ ζ(b)

b (48)

≤ 21−bζ(b)(4N)b = 21+bζ(b)Nb .

Now assume that b &lt; 1. In this case we will use the following inequality instead of (33)

T

1 tb

≤ 1 +

t=1

T

dt tb

=

1

T1−b − b 1 − b

≤

T1−b 1 − b

.

Then, in Case (i), (38) will be replaced by

H

1 {(nℓ+j − n′)α}b

≤

j=1

H

1 (jδA)b

j=1

=

1 |Dk|b

H

1 1 − b

(2qK+1)b(N/qK)1−b ,

j−b &lt;

j=1

while (39) will be replaced by

N

1 {(nℓ+j − n′)α}b

j=H+1

qk

≤

t=1

H

1 (t(δB + HδA))b

u=0

≤

H + 1 (δB + HδA)

b

qK1−b 1 − b

(H + 1)1−b

qK1−b 1 − b

≤ (4N)b(2N/qK)1−b

=

21+b 1 − b

N .

In Case (ii), (43) will be replaced by 1 {(nℓ+1 − n′)α}b

≤ (2qK+1)b ≤

1 1 − b

(2qK+1)b(N/qK)1−b ,

while (46) will be replaced by

N

1 {(nℓ+j − n′)α}

j=2

qK

≤

t=1

1

1 (t(δB + δA))b

u=0

qK1−b 1 − b

≤ 21−b(4N)b

=

21+b 1 − b

≤ 21−b

2 δB + δA

b qK1−b 1 − b

21+b 1 − b

NbqK1−b ≤

N .

- Remark 6. Using the same argument as in Corollary 1 one can easily get an analogue of Theorem 4 for sums that involve the distance to the nearest integer. Finally, note that using the partial summation formula (see for example [5]) an interested reader can readily deduce upper bounds for the even more general sums of the form


1 na{nα − γ}b

and

1 na nα − γ b

,

where a ≥ 0 and b &gt; 0.

# References

- [1] P. Alessandri, V. Berth´e, Three distance theorems and combinatorics on words, Enseignement Mathe´matique 44 (1998), 103-132.
- [2] J. Beck, Probabilistic Diophantine approximation I: Kronecker sequences, Ann. of Math. (2) 140 (1994), no. 2, 449–502.
- [3] J. Beck, Probabilistic Diophantine approximation: Randomness in Lattice Point Counting, Springer Monographs in Mathematics, 2014.
- [4] H. Behnke, Zur theorie der diophantischen approximationen, Abh. Math. Sem. Univ. Hamburg 3 (1924), no. 1, 261–318.
- [5] V. Beresnevich, A. Haynes, S. Velani, Sums of reciprocals of fractional parts and multiplicative Diophantine approximation, Mem. Amer. Math. Soc. (to appear), arXiv:1511.06862.
- [6] N. Chevallier, Distances dans la suite des multiples d’un point du tore `a deux dimensions, Acta Arith. 74 (1996), 47-59.
- [7] N. Chevallier, Meilleures approximations d’un e´le´ment du tore T2 et ge´ome´trie de la suite des multiples de cet e´le´ment, Acta Arith. 78 (1996), 19-35.
- [8] N. Chevallier, Ge´ome´trie des suites de Kronecker, Manuscripta Mathematica 94, no. 1 (1997), 231-241.
- [9] S. D. Chowla, Some problems of diophantine approximation (I), Math. Z., 33 (1931), no. 1, 544-563.
- [10] J. H. Halton, The distribution of the sequence {nξ} (n = 0,1,2,...), Proc. Cambridge Phil. Soc. 71 (1965), 665-670.
- [11] G. Hardy, J. Littlewood, Some problems of diophantine approximation: The lattice-points of a right-angled triangle, Proc. London Math. Soc.

(2) 20 (1922), 15-36.

- [12] G. Hardy, J. Littlewood, Some problems of diophantine approximation: The lattice-points of a right-angled triangle (second memoir), Abhandlungen aus dem Mathematischen Seminar der Hamburgischen Universita¨t 9 (1922), 212-249.
- [13] G. Hardy, J. Littlewood, Some problems of diophantine approximation: a series of cosecants, Bull. Calcutta Math. Soc. 20 (1930), 251-266.
- [14] A. Y. Khintchine, Continued fractions. Dover Publications, 1997.
- [15] J. F. Koksma, Diophantische Approximationen. (German) Reprint. Springer-Verlag, Berlin-New York, 1974.
- [16] L. Kuipers, H. Niederreiter, Uniform distribution of sequences. WileyInterscience, John Wiley &amp; Sons, New York-London-Sydney, 1974.
- [17] A. H. Kruse, Estimates of Nk=1 k−s kx −t. Acta Arith. 12 (1966/1967), 229-261.
- [18] S. Lang, Introduction to Diophantine Approximations, Springer Science &amp; Business Media, 1995.


- [19] T. H. Lˆe, J. D. Vaaler, Sums of products of fractional parts. Proc. Lond. Math. Soc. (3) 111 (2015), no. 3, 561-590.
- [20] M. Mayero, The three gap theorem (Steinhaus Conjecture), Types for Proofs and Programs, Springer Berlin Heidelberg, 2000, 162-173.
- [21] T. Ravenstein, The three gap theorem (Steinhaus Conjecture), J. Australian Math. Soc. (Series A) 45 (1988), no. 3, 360-370.
- [22] T. Ravenstein, G. Winley, K. Tognetti, Characteristics and the three gap theorem, Fibonacci Quarterly 28 (1990), no. 3, 204-214.
- [23] A. Rockett, P. Szusz¨ , Continued Fractions, World Scientiﬁc, Singapore, 1992.
- [24] W. M. Schmidt, Metrical theorems on fractional parts of sequences, Trans. Amer. Math. Soc. 110 (1964), 493-518.
- [25] A. Siegel, The´ore`me des trois longueurs et suites sturmiennes: mots d’agencement des longueurs, Acta Arith 97 (2001), no. 3, 195-210.
- [26] Y. Sinai, and C. Ulcigrai, Estimates from above of certain double trigonometric sums. J. Fixed Point Theory Appl. 6 (2009), no. 1, 93-113.
- [27] N. B. Slater, Gaps and steps for the sequence nθ mod 1, Proc. Cambridge Phil. Soc. 73 (1967), 1115-1122.
- [28] V. T. Sos´ , On the theory of diophantine approximations. I, Acta Math. Acad. Sci. Hungar. 8 (1957), 461-472.
- [29] V. T. Sos´ , On the distribution mod 1 of the sequence nα, Ann. Univ. Sci. Budapest. Eo¨tv¨os Sect. Math. 1 (1958), 127-134.
- [30] J. Suranyi´ , Uber¨ die Anordnung der Vielfachen einer reelen Zahl mod 1, Ann. Univ. Sci. Budapest. Eo¨tv¨os Sect. Math. 1 (1958), 107-111.
- [31] S. Swierckowski´ , On successive settings of an arc on the circumference of a circle, Fund. Math. 46 (1958), 187-189.
- [32] A. Walfisz, Uber¨ einige trigonometrische Summen. (German) Math. Z. 33 (1931), no. 1, 564-601.
- [33] A. Walfisz, Uber¨ einige trigonometrische Summen II. (German) Math. Z. 35 (1932), no. 1, 774-788.


