## Sums of reciprocals and the three distance theorem

#### Victor Beresnevich

∗ Nicol Leong

Abstract

In this paper we investigate the sums of reciprocals to an arithmetic progression taken modulo one, that is sums of {nα − γ} −1, where α and γ are real parameters and { · } is the fractional part of a real number. Bounds for these sums have been studied for a long while in connection with various applications. In this paper we develop an alternative tech- nique for obtaining upper bounds for the sums and obtain new efficient and fully explicit results. The technique uses the so-called three distance theorem.

### 1 Introduction

Throughout, given an x ∈ R, we write [x] for its integer part, {x} = x − [x] for its fractional part and ‖x‖ for the distance of x from the nearest integer. Throughout α, γ ∈ R and α is irrational. The key object of interest of this paper is the following sum

∑ 1 TN (α, γ) := (1) {nα − γ} 0≤n≤N n6=n′

where N ∈ N and 0 ≤ n ′ ≤ N is an integer such that

{n α − γ} = ′ min {nα − γ}. (2)

# arXiv:1712.03758v1 [math.NT] 11 Dec 2017

0≤n≤N

Note that n ′ depends on α, γ and N and, since α is irrational, n ′ is unique. One obvious reason for imposing the condition n 6= n ′ in (1) is to avoid a vanishing denominator. However, even if {n ′ α − γ} does not vanish the term {n ′ α − γ} −1

cannot be bounded by a function of N and α. This is because, for any given N and α, the parameter γ can be arbitrarily close to one of the points {nα} with 0 ≤ n ≤ N. Also in this paper, we shall consider the sums with {nα − γ} replaced by ‖nα − γ‖ and the more general expression n a {nα − γ} b – see the last section. ∗ Supported by EPSRC grant EP/J018260/1

There are various applications of bounds on TN (α, γ), e.g. for counting lattice points in polygons, in the theory of uniform distribution, metric theory of Diophantine approximation and so on. The above sums have therefore been studied in depth for a long while and also recently, see, for example, [2], [3], [4], [5], [9], [11], [12], [13], [15, pp. 108-110], [16], [17], [19], [24], [26], [32], [33].

The purpose of this paper is to introduce yet another technique for studying the above sums and obtain new results as well as recover known bounds in a more precise form. A detailed overview of previously obtained bounds for the sums of reciprocals can be found in the recent paper [5]. The technique we propose makes use of the so-called Three Distance Theorem, see §2. This theorem relies on the theory of continued fractions. The facts from the theory of continued fractions we use in this paper can be found in any textbook on the topic, for example, [14], [18] or [23].

From now on, unless otherwise stated, [a₀; a₁, a₂,.. .] will denote the simple continued fraction expansion of a fixed real irrational number α, where the ak are partial quotients. Thus, a₀ ∈ Z, a₁, a₂, · · · ∈ N are the unique integers such that 1 α = a₀ +. 1 a₁ + a₂ +. ..

Further, pk/qk= [a₀; a₁, a₂,..., ak] will denote the kth convergent to α. Recall that the numbers pkand qkare coprime integers that satisfy the following recurrence relations:

q k+1= ak+1qk+ qk−1, pk+1= ak+1pk+ pk−1(k ≥ 0) (3)

with p₀ = a₀, p−1= 1, q₀ = 1, q−1= 0, and

q k+1pk− qkpk+1= (−1) k+1 (k ≥ −1). (4)

Our key result concerting TN (α, γ) is the following.

Theorem 1. Let N ∈ N, α ∈ R\Q, pk/qkdenote the convergents to α and K = K(N, α) be the largest integer satisfying qK≤ N. Further, let γ ∈ R and n ′ ∈ [0, N] be an integer given by (2). Then ( ()) N TN (α, γ) < 4N (log qK+ 1) + 2qK+1log + 1 (5) q K

and furthermore

∑ 1 < 4N (log qK+ 1). (6) {nα − γ} 0≤n≤N n6≡n′(mod qK)

Remark 1. The sequence (qk)k≥1of the denominators of the convergents to α is the unique largest increasing sequence of positive integers such that ‖q₁α‖ > ‖q₂α‖ > ‖q₃α‖ >.. .. Since for any positive integer q we have that ‖q(−α)‖ = ‖qα‖, we have that qk(−α) = qk(α) for all α. Therefore Theorem 1 is applicable to −α, resulting in the same bounds. Further for any real number x note that ‖x‖ = min({x}, {−x}) and furthermore that 1 2 ≤ max({x}, {−x}) ≤ 1. Hence

1 1 1 1 < + − ≤ 2. (7) {x} {−x} ‖x‖

We shall use the above observations to prove the following

Corollary 1. Let N, α, pk/qkand K be the same as in Theorem 1. Further, let γ ∈ R and n ∗ ∈ [0, N] be an integer such that

∗ ∥ ‖n α − γ‖ = min ∥nα − γ‖. 0≤n≤N

Then ( ()) ∑ 1 N ≤ 8N (log qK+ 1) + 4qK+1log + 2. (8) ‖nα − γ‖ qK 0≤n≤N n6=n∗

Proof. Let n ′ be the same as in Theorem 1 and similarly let n ′′ be the unique integer in [0, N] such that {n ′′ (−α) + γ} = min0≤n≤N{n(−α) + γ}. Then, by Theorem 1 and inequalities (7), we have that

∑ 1 ∑ 1 ∑ 1 ≤ + ‖nα − γ‖ {nα − γ} {−(nα − γ)} 0≤n≤N 0≤n≤N 0≤n≤N n6=n′,n′′n6=n′n6=n′′ ( ()) N ≤ 8N (log qK+ 1) + 4qK+1log + 1. (9) q K

Note that n ∗ is either n ′ or n ′′. If n ′ 6= n ′′ then we also have that ‖n ′ α − n ′′ α‖ ≥ ‖qKα‖ since qKis the largest best approximation ≤ N and 1 ≤ |n ′ − n ′′ | ≤ N. Therefore, the max{‖n ′ α − γ‖, ‖n ′′ α − γ‖} ≥ 2 1 ‖qKα‖ ≥ 1/(4qK+1). Hence {} 1 1 min ′, ′′ ≤ 4qK+1 ‖n α − γ‖ ‖n α − γ‖

and combining this with (9) completes the proof.

### 2 The Three Distance Theorem

The main question we discuss in this section is the following: given an N ∈ N and α ∈ R, what can we say about the distribution of the points

{α}, {2α},..., {N α} (10)

in the unit interval [0, 1)? Equivalently this question can be posed using circle rotations on identifying [0, 1) with the unit circle in the usual way via the map α 7→ e 2πiα. The following statement conjectured by Hugo Steinhaus is widely known as the three distance theorem or three gaps theorem.

Theorem 2 (The Three Distance Theorem). For any α ∈ R\Q and any integer N ≥ 1 the points (10) partition [0, 1] into N + 1 intervals which lengths take at most 3 different values δA, δBand δCwith δC= δA+ δB.

There are various generalisations of the above fact and several independent proofs, in particular in [10, 20, 21, 27, 28, 29, 30, 31]. Remarkably, the length of the gaps as well as the number of gaps of every length can be exactly specified using the continued fraction expansion of α. Within this paper we will use an even more refined statement which in addition specifies the order in which the intervals of each length appear. The theorem will require the theory of continued fractions. Some basic notation and facts of this theory have already been recalled in the introduction above. In addition, for k ≥ 0, we define the following quantities, which measure how the kth convergent approximates α:

Dk= qkα − pk. (11)

By (3) and the definition of Dk, we clearly have that

ak+1Dk= Dk+1− Dk−1(k ≥ 1). (12)

The following well known statement, that can be found in [18], reveals the approximation properties of the convergents to α:

Lemma 1. The sequence of even convergents p2k/q2kis strictly increasing, the sequence of odd convergents p2k+1/q2k+1is strictly decreasing. Both converge to α and furthermore we have that

1 1 1 < < |Dk| <. (13) 2qk+1qk+1+ qkqk+1

Since qk≥ 2 for k ≥ 2, we have from the above lemma that Dk= (−1) k ‖qkα‖ for all k ≥ 1. Also we have that Dkalternates the sign, that is DkDk+1< 0 (k ≥ 0). (14)

In particular, in view of (12) and (14) we have that

ak+1|Dk| + |Dk+1| = |Dk−1| (k ≥ 1). (15)

We are now ready to state the full version of the three distance theorem that we will use in this paper.

Theorem 3. Let α ∈ R \ Q, [a₀; a₁, a₂,.. .] be the continued fraction expansion of α, pk/qkbe the convergents to α and Dk= qkα − pk. Then for any N ∈ N there exists a unique integer k ≥ 0 such that

q k+ qk−1≤ N < qk+1+ qk(16)

and unique integers r and s satisfying

N = rqk+ qk−1+ s, 1 ≤ r ≤ ak+1, 0 ≤ s ≤ qk− 1, (17)

such that the points {α}, {2α},..., {N α} split [0, 1] into N +1 intervals, namely [] [] [] J₀ := 0, {n₁α}, J₁ := {n₁α}, {n₂α} ,..., JN := {nNα}, 1, (18)

of which

NA := N + 1 − qkare of length δA:= |Dk|, (19) NB := s + 1 are of length δB:= |Dk+1| + (ak+1− r)|Dk|, (20) NC := qk− s − 1 are of length δC:= δA+ δB. (21)

Furthermore, the unique permutation (n₁,..., nN) of (1,..., N) such that

0 < {n₁α} < {n₂α} <... < {nN −1α} < {nNα} < 1 (22)

can be found by setting n₀ := 0 and then defining

ni+1:= ni+ ∆ifor i = 0,..., N − 1, (23)  where  (−1)kq kif ni∈ A,  () ∆i:= (−1) k−1 q k−1+ rqkif ni∈ B, (24)  k−1 () (−1) qk−1+ (r − 1)qkif ni∈ C

and { k } A := n ∈ Z ∩ [0, N] : 0 ≤ n + (−1) qk≤ N, { k−1 ()} B := n ∈ Z ∩ [0, N] : 0 ≤ n + (−1) qk−1+ rqk≤ N, (25) {} C := n ∈ Z ∩ [0, N] : n /∈ (A ∪ B )

are disjoint subsets of integers; the length of the intervals (18) is given by 

| δ|if n|∈ A,|
|---|---|---|
||J | = |δ if n δ if n|∈ B, ∈ C.|

A i i B i(26) C i

Remark 2. Strictly speaking Theorem 3 is not new and can be assembled from published results. The closest versions can be found in [1]. However, given that Theorem 3 underpins our approach, in §2.1 we present a complete yet short proof of the result, which also makes this paper self-contained. Remark 3. Throughout this paper the length of the interval Jiwill be referred to as the ith gap. It is clear from (13) that |Dk+1| < |Dk|. Hence, δB< δAif and only if r = ak+1, and if r 6= ak+1, δAwill be the smallest (of δA, δBand δ

C) gap. Remark 4. As α is irrational, δA, δBand δCare distinct. In fact, while the two gaps δAand δBalways appear, δC-gaps exist if and only if s < qk− 1. There are infinitely many integers N for which there are only two gaps. The structure and the transformation rules for partitioning intervals are studied in details in [21]. Other in-depth studies involving the two-gaps case can be found in [6, 7, 8, 22, 25].

#### 2.1 Proof of Theorem 3

Observe that (qk+ qk−1)k≥0is a strictly increasing sequence of integers starting from q₀ + q−1= 1, whence the existence of k satisfying (16) readily follows. Next, observe that qk≤ N − qk−1< qk+1+ qk− qk−1= (ak+1+ 1)qk. Therefore, by division with remainder, r and s satisfying (17) exist and are unique.

Now we verify that A ∩ B = ∅. Indeed, if there existed n ∈ A ∩ B, then for even k we would have that n∈B n∈A s<qk rqk+ qk−1≤ n ≤ N − qk= rqk+ qk−1+ s − qk< rqk+ qk−1,

while for odd k we would have that n∈A n∈B q k≤ n ≤ N − (rqk+ qk−1) = s < qk.

In both instances we would get a contradiction. In addition, note that C is disjoint from A and from B simply by its definition.

Now we show that

0 ≤ ni≤ N for all 0 ≤ i ≤ N. (27)

We use induction on i. Clearly, n₀ = 0 satisfies the inequalities. Now assuming that i < N and 0 ≤ ni≤ N we shall verify that 0 ≤ ni+1≤ N. Indeed, if ni∈ A ∪ B this claim follows immediately from the definitions of A and B and (23). Thus we only need to consider ni∈ C. First assume that k is even. Then, since ni6∈ A, we have that ni> N − qkand therefore

(23)() () ni+1= ni− qk−1+ (r − 1)qk≥ N − qk− qk−1+ (r − 1)qk (17)() = rqk+ qk−1+ s − qk− qk−1+ (r − 1)qk= s ≥ 0

while clearly ni+1< ni≤ N as required. Now assume that k is odd. Then, since ni6∈ A, we have that ni< qkand therefore

(23)() ()(17) ni+1= ni+ qk−1+ (r − 1)qk< qk+ qk−1+ (r − 1)qk= N − s ≤ N

while clearly 0 ≤ ni< ni+1. This completes the proof of (27). The disjointness of A, B and C together with (27) imply that nigiven by (23) is well defined.

Next, by (19), (20), (21) and (25), we have that

NA = #A, NB = #B, NC = #C and NA + NB + NC = N + 1. (28)

Furthermore,

NAδA+ NB δB+ NC δC= (N − s)δA+ qkδB

= (rqk+ qk−1)|Dk| + qk(|Dk+1| + (ak+1− r)|Dk|) ()(3) = ak+1qk+ qk−1|Dk| + qk|Dk+1| = qk+1|Dk| + qk|Dk+1| (14) (11) (4) = |qk+1Dk− qkDk+1| = | − qk+1pk+ qkpk+1| = 1. (29)

In particular, it means that δA, δBand δCare all strictly less than 1, except when N = 1 in which case NC = 0 and δC= 1.

Next we will show that for 0 ≤ i < N   δAif ni∈ A, {(ni+1− ni)α} = δBif ni∈ B, (30)  δ Cif ni∈ C.

We shall use (23) and (24). In the case ni∈ A we have that

{(ni+1− ni)α} = {(−1) k q kα} = {(−1) k (qkα − pk)} = {|Dk|} = {δA} = δA,

since 0 < δA< 1. In the case ni∈ B we have that

k−1 ()(3) k−1 () {(ni+1− ni)α} = {(−1) qk−1+ rqkα} = {(−1) qk+1− (ak+1− r)qkα} k−1 () = {(−1) qk+1α − pk+1− (ak+1− r)(qkα − pk) }

= {|Dk+1| + (ak+1− r)|Dk|} = {δB} = δB,

since 0 < δB< 1. Finally, in the case ni∈ C we have that k−1 () {(ni+1− ni)α} = {(−1) qk−1+ (r − 1)qkα}

(3) k−1() = {(−1) qk+1− (ak+1+ 1 − r)qkα} k−1
() = {(−1) qk+1α − pk+1− (ak+1+ 1 − r)(qkα − pk) }

= {|Dk+1| + (ak+1+ 1 − r)|Dk|} = {δC} = δC,

since in this case NC 6= 0 and so 0 < δC< 1.

Now, we prove (22). First of all note that 0 < {n₁α} since α is irra- tional. The proof continues by induction. Suppose that 1 ≤ i < N and that 0 < {n₁α} < · · · < {niα}. This means that n₀, n₁,..., niare all different. Therefore, by (30) and the disjointness of A, B and C, we get that

∑ i (29) {(nj+1− nj)α} < NAδA+ NB δB+ NC δC= 1. (31) j=0 Therefore, ∑ i ∑ i j=0 {(nj+1− nj)α} = { j=0 (nj+1− nj)α} = {(ni+1− n₀)α} = {ni+1α}. ∑ i−1 Similarly, j=0 {(nj+1− nj)α} = {niα} and thus

{ni+1α} = {(ni+1− ni)α} + {niα} > {niα}. (32)

This completes the proof of (22). Furthermore, since n₀ = 0, by (22) and(27), we have that (n₁,..., nN) is the required permutation of (1,..., N).

Finally, (30) and (32) verify (26) for 0 ≤ i ≤ N − 1, while the facts that n₀,..., nNare all different and lie in the disjoint sets A, B and C put together with (29) implies (26) for i = N. In turn, (19), (20) and (21) are a consequence of (26) and (28), namely that NA = #A, NB = #B, NC = #C. The proof of Theorem 3 is thus complete. ⊠

Remark 5. Since 0 ≤ nN≤ N, one can formally define nN +1using (23) and (24). This number is easy to compute since amongst ( ∆0,..., ) ∆Nthere are clearly NA (values of (−1) k q k ), NB values of (−1) k−1 q k−1+ rqkand NC values of (−1) k−1 q k−1+ (r − 1)qk. Hence, nN +1is exactly

k k−1 () k−1 () (−1) qkNA + (−1) qk−1+ rqkNB + (−1) qk−1+ (r − 1)qkNC.

Substituting the values for NA, NB and NC into the above expression and also taking into account that N = rqk+ qk−1+ s one readily verifies that

#### nN +1= 0.

This means that the sequence nican be continued for i beyond N and that it will always be well defined and cyclic. Furthermore it will satisfy the property that ni= nj⇐⇒ i ≡ j (mod N + 1).

### 3 Proof of Theorem 1

#### 3.1 Semi-homogeneous case

We begin by establishing Theorem 1 in the case {n ′ α − γ} = 0. Without loss of generality we may assume that γ = n ′ α. In what follows we will use the following basic estimate

∑ T 1 ∫ T dt ≤ 1 + = log T + 1. (33) t1t t=1

Let (ni)i≥0be the sequence defined by (23) and (24) extended to all i as de- scribed in Remark 5. Then, there exists a unique integer ℓ ∈ [0, N] such that nℓ= n ′. By Theorem 3 and Remark 5, (nℓ,..., nℓ+N) is the permutation of integers (0,..., N) such that

0 = {(nℓ− n ′ )α} < {(nℓ+1− n ′ )α} < · · · < {(nℓ+N− n ′ )α} < 1. (34)

Hence ∑ 1 ∑ N 1 ′ = ′, (35) {(n − n)α} {(nℓ+j− n)α} 0≤n≤N j=1 n6=n′

where the sum on the right of (35) is of decreasing terms. We shall be consid- ering two cases depending on the relative size of δAand δB.

Case (i): δA< δB. Note that this means that r 6= ak+1and that K = k, where k is as in Theorem 3 and K is as in Theorem 1. Given an index j with ℓ ≤ j ≤ ℓ + N, let hjdenote the largest integer such that 0 ≤ hj≤ max{0, ℓ + N − j} and

{(nj+i− n ′ )α} − {(nj+i−1− n ′ )α} = δAfor all i with 1 ≤ i ≤ hj. (36)

By (23) and (24), we have that {(nj+i− n ′ )α} − {(nj+i−1− n ′ )α} = δAif and only if nj+i− nj+i−1= (−1) k q

k. Hence nj+hj= nj+ hj(−1)
k q

k. Now, since
0 ≤ nj+h j, nj≤ N, we must have that

k [] (−1) (nj+h j − nj) |nj+h j − nj| N hj= = ≤ =: H. (37) q kqkqk

Hence, by (33) and the fact that δA= |Dk|, we have that the first H terms on the right of (35) in total give us at most

∑ H 1 1(13)N ( ()) < (log H + 1) < 2qk+1log + 1 (38) jδA|D |kqk j=1

which is the right most term in (5), since k = K. ∑ N ′ −1 Now consider the remaining terms of (35): j=H+1 {(nℓ+j− n)α}. By (37), amongst any H + 1 consecutive gaps in (34), there will be at least one of length δBor δC. Therefore, writing j by division with remainder as t(H + 1)+ u with 0 ≤ u ≤ H we get that

∑ j() {(nℓ+j− n ′ )α} = {(nℓ+i− n ′ )α} − {(nℓ+i−1− n ′ )α} ≥ t(δB+ HδA). i=1︸ ︷︷ ︸ gaps

Observe that [] [] j N t = ≤ ≤ qk H + 1 [N/qk] + 1

and that t ≥ 1 if and only if j ≥ H + 1. Then

|q H|q|
|---|---|
|′ t=1 u=0 B|B A t=1|

∑ N 1 ∑k∑ 1 H + 1 ∑k 1 ≤ ≤. (39) {(nℓ+j− n)α} t(δ + HδA) δ + Hδ t j=H+1

Note that r = [(N − qk−1)/qk] ≤ H. Then, using the explicit values for δAand δ Bgiven in Theorem 3 and inequalities (13), we get that

H + 1 H + 1 H + 1 (qk+1+ qk)(H + 1) ≤ ≤ ≤. (40) δ B+ HδA(ak+1+ H − r)|Dk| ak+1|Dk| ak+1

By (3), we have that

q k+1+ qk1 = qk+ (qk+ qk−1). (41) ak+1ak+1

Since r 6= ak+1we must have that ak+1≥ 2 and since qk−1< qkwe then conclude that (41) is bounded above by 2qk. Putting this together with (40) and the facts that H ≤ N/qkand qk≤ N we get that

H + 1 ≤ 2qk(N/qk+ 1) ≤ 4N. (42) δ B+ HδA

This together with (39) and (33) gives the left most term on the right of (5) and thus completes the proof of (5).

Case (ii): δA> δB. Note that this means that r = ak+1and that K = k + 1. Since in this case δB= |Dk+1| is the smallest gap, we have that ( ()) 1 1(13)N ′ ≤ ≤ 2qk+2= 2qK+1≤ 2qK+1log + 1, (43) {(nℓ+1− n)α} δBqK

which gives the right most term in (5). Now consider the remaining terms of ∑ N ′ −1 (35), namely j=2 {(nℓ+j− n)α}.

Given an index j with ℓ ≤ j ≤ ℓ + N, let hjdenote the largest integer such that 0 ≤ hj≤ max{0, ℓ + N − j} and

{(nj+i− n ′ )α} − {(nj+i−1− n ′ )α} = δBfor all i with 1 ≤ i ≤ hj. (44)

By (23) and (24), we have that ( {(nj+i−)n ′ )α}−{(nj+i−1−n ′ )α} = δBif and only ( if n)j+i− nj+i−1= (−1) k−1 q k−1+ rqk. Hence nj+hj= nj+ hj(−1) k−1 q k−1+ rqk. Now, since 0 ≤ nj+hj, nj≤ N, we must have that

k [] (−1) (nj+h j − nj) |nj+hj− nj| N (17) hj= = ≤ = 1. (45) q k−1+ rqkqk−1+ rqkqk−1+ rqk

Hence, there may not be two consecutive δB-gaps in (34) and every other gap in there is of length at least δA. Therefore, writing j by division with remainder as 2t + u with 0 ≤ u ≤ 1 we get that

∑ j() {(nℓ+j− n ′ )α} = {(nℓ+i− n ′ )α} − {(nℓ+i−1− n ′ )α} ≥ t(δB+ δA). i=1︸ ︷︷ ︸ gaps

Observe that [] [] [] j N qk+1+ qk t = ≤ ≤ < qk+1= qK 2 2 2

and that t ≥ 1 if and only if j ≥ 2. Then

|q 1|q|
|---|---|
|′ t=1 u=0 B|B A t=1|

∑ N 1 ∑K∑ 1 2 ∑ K 1 ≤ ≤. (46) {(nℓ+j− n)α} t(δ + δA) δ + δ t j=2

Then, using the explicit values for δAand δBgiven in Theorem 3 and inequalities (13), we get that

2 2 2(13) ≤ ≤ ≤ 2(qk+1+ qk). (47) δ B+ δA|Dk| + |Dk+1| |Dk|

Since r = ak+1we must have that N = rqk+ qk−1+ s ≥ qk+1. Putting this together with (47) we get that

2 ≤ 4N. (48) δ B+ δA

This together with (46) and (33) gives the left most term on the right of (5) and thus completes the proof of (5) in Case (ii).

Finally, note that the condition n ≡ n ′ (mod qK) excludes the terms con- tributing to the right most term of (5). Hence (6) follows and the proof of Theorem 1 is complete in the semi-homogeneous case.

#### 3.2 The case of arbitrary γ

Without loss of generality assume that 0 < γ < 1 (the case when γ = 0 is covered by the semi-homogeneous case). Then, { {nα} − γ if {nα} ≥ γ, {nα − γ} = (49) {nα} − γ + 1 if {nα} < γ.

Let ℓ be the largest integer in the range 0 ≤ ℓ ≤ N such that {nℓα} < γ. Since {0α} = 0 < γ, ℓ does exist. First assume that ℓ < N. Set n ′ = nℓ+1. Then, if ℓ + 1 ≤ i ≤ N we get that

(49) ′ {niα − γ} = {niα} − γ ≥ {niα} − {nℓ+1α} = {(ni− n)α},

while if 0 ≤ i ≤ ℓ we get that

(49) ′ {niα − γ} = {niα} − γ + 1 ≥ {niα} − {nℓ+1α} + 1 = {(ni− n)α}.

Now assume that ℓ = N. Define n ′ = 0. Then for all 0 ≤ i ≤ N

(49) ′ {niα − γ} = {niα} − γ + 1 ≥ {niα} = {(ni− n)α}.

In either case we have that TN (α, γ) ≤ TN (α, {n ′ α}) with appropriately de- fined n ′ and therefore we finish the proof of the general case of Theorem 1 by appealing to the semi-homogeneous case that we have already considered in §3.1.

### 4 Generalisations

The proof of Theorem 1 given above can be easily generalised to give a bound on the following more general sum:

∑ 1 TN b (α, γ) := b. {nα − γ} 0≤n≤N n6=n′

Theorem 4. Let N ∈ N, α ∈ R\Q, pk/qkdenote the convergents to α and K = K(N, α) be the largest integer satisfying qK≤ N. Further, let γ ∈ R and n ′ ∈ [0, N] be an integer given by (2). Then  1+b b b b  2 ζ(b)N + 2 ζ(b)qK+1if b > 1 TN b (α, γ) ≤  2 1+b2b b 1−b 1−b N + 1−b q K+1 (N/qK) if b < 1, ∑ ∞ −b where ζ(b) = j=1

j.
Proof. The arguments are similar to the proof of Theorem 1. We therefore only describe the relevant changes in the calculations made in the proof of Theorem 1. To begin with, note that the general case is again reduced to the semi-homogeneous case. First, assume that b > 1. Then, in Case (i), inequalities (38) will be replaced by

∑ H 1 ∑ H 1 1 ∑ H ≤ < j −b < ζ(b)(2q) b = 2 ζ(b)q b b, ′ b b b K+1 K+1 {(nℓ+j− n)α} (jδA) |D |k j=1 j=1 j=1

while (39) will be replaced by

∑ N 1 ∑ q k∑H 1 H + 1 ′ b ≤ b ≤ ζ(b) b {(nℓ+j− n)α} (t(δB+ HδA)) (δB+ HδA) j=H+1 t=1 u=0 ()b H + 11−b = ζ(b) (H + 1) (δB+ HδA)

(42) ≤ ζ(b)(4N) b (H + 1) 1−b

(∗) ≤ ζ(b)(4N)
b (N/qK) 1−b

q K≤N = 4 b ζ(b)N q K b−1 ≤ 4 b ζ(b)N b,

where (∗) is due to the inequalities b > 1 and H + 1 = [N/qK] + 1 ≥ N/qK.

In Case (ii), (43) will be replaced by

1b b b ′ b ≤ (2qK+1) ≤ 2 ζ(b)qK+1, {(nℓ+1− n)α}

since ζ(b) > 1, while (46) will be replaced by

∑ N 1 ∑ q K∑1 1 2 ′ ≤ b ≤ ζ(b) b {(nℓ+j− n)α} (t(δB+ δA)) (δB+ δA) j=2 t=1 u=0 ()b 1−b2 (48) 1−b b 1+b b = 2 ζ(b) ≤ 2 ζ(b) (4N) = 2 ζ(b)N. δ B+ δA

Now assume that b < 1. In this case we will use the following inequality instead of (33)

∑ T 1 ∫ T dt T 1−b − b T 1−b b ≤ 1 + b = ≤. t1t 1 − b 1 − b t=1

Then, in Case (i), (38) will be replaced by

∑ H 1 ∑ H 1 1 ∑ H 1 ≤ = j −b < (2q) (N/q b ) 1−b, ′ b b b K+1 K {(nℓ+j− n)α} (jδA) |D |k1 − b j=1 j=1 j=1

while (39) will be replaced by

∑ N 1 ∑ q k∑H 1 ′ b ≤ b {(nℓ+j− n)α} (t(δB+ HδA)) j=H+1 t=1 u=0 ()b 1−b H + 11−bq K ≤ (H + 1) (δB+ HδA) 1 − b

b 1−b q K 1−b 2 1+b ≤ (4N) (2N/qK) = N. 1 − b 1 − b

In Case (ii), (43) will be replaced by

1b1b 1−b ′ b ≤ (2qK+1) ≤ (2qK+1) (N/qK), {(nℓ+1− n)α} 1 − b

while (46) will be replaced by

∑ N 1 ∑ q K∑1 1 2 b q 1−b () ≤ ≤ 2 1−b K {(nℓ+j− n ′ )α} (t(δB+ δA)) b δ B+ δA1 − b j=2 t=1 u=0

1−b b q K 1−b 2 1+b b 1−b2 1+b ≤ 2 (4N) = N q K ≤ N. 1 − b 1 − b 1 − b

Remark 6. Using the same argument as in Corollary 1 one can easily get an analogue of Theorem 4 for sums that involve the distance to the nearest integer. Finally, note that using the partial summation formula (see for example [5]) an interested reader can readily deduce upper bounds for the even more general sums of the form ∑ 1 ∑ 1 a b and a b, n {nα − γ} n ‖nα − γ‖

where a ≥ 0 and b > 0.

### References

[1] P. Alessandri, V. Berth´e, Three distance theorems and combinatorics on words, Enseignement Math´ematique 44 (1998), 103-132. [2] J. Beck, Probabilistic Diophantine approximation I: Kronecker sequences, Ann. of Math. (2) 140 (1994), no. 2, 449–502.

[3] J. Beck, Probabilistic Diophantine approximation: Randomness in Lat- tice Point Counting, Springer Monographs in Mathematics, 2014. [4] H. Behnke, Zur theorie der diophantischen approximationen, Abh. Math. Sem. Univ. Hamburg 3 (1924), no. 1, 261–318.

[5] V. Beresnevich, A. Haynes, S. Velani, Sums of reciprocals of frac- tional parts and multiplicative Diophantine approximation, Mem. Amer. Math. Soc. (to appear), arXiv:1511.06862.

[6] N. Chevallier, Distances dans la suite des multiples d’un point du tore `a deux dimensions, Acta Arith. 74 (1996), 47-59. [7] N. Chevallier, Meilleures approximations d’un ´el´ement du tore T² et g´eom´etrie de la suite des multiples de cet ´el´ement, Acta Arith. 78 (1996), 19-35.

[8] N. Chevallier, G´eom´etrie des suites de Kronecker, Manuscripta Mathe- matica 94, no. 1 (1997), 231-241. [9] S. D. Chowla, Some problems of diophantine approximation (I), Math.

Z., 33 (1931), no. 1, 544-563.
[10] J. H. Halton, The distribution of the sequence {nξ} (n = 0, 1, 2,.. .), Proc. Cambridge Phil. Soc. 71 (1965), 665-670. [11] G. Hardy, J. Littlewood, Some problems of diophantine approxima- tion: The lattice-points of a right-angled triangle, Proc. London Math. Soc.

(2) 20 (1922), 15-36.
[12] G. Hardy, J. Littlewood, Some problems of diophantine approxima- tion: The lattice-points of a right-angled triangle (second memoir), Ab- handlungen aus dem Mathematischen Seminar der Hamburgischen Uni- versit¨at 9 (1922), 212-249.

[13] G. Hardy, J. Littlewood, Some problems of diophantine approxima- tion: a series of cosecants, Bull. Calcutta Math. Soc. 20 (1930), 251-266. [14] A. Y. Khintchine, Continued fractions. Dover Publications, 1997.

[15] J. F. Koksma, Diophantische Approximationen. (German) Reprint. Springer-Verlag, Berlin-New York, 1974. [16] L. Kuipers, H. Niederreiter, Uniform distribution of sequences. Wiley- Interscience, John Wiley & Sons, New York-London-Sydney, 1974. ∑ N −s −t [17] A. H. Kruse, Estimates of k=1 k 〈kx〉. Acta Arith. 12 (1966/1967), 229-261. [18] S. Lang, Introduction to Diophantine Approximations, Springer Science & Business Media, 1995.

[19] T. H. Lˆe, J. D. Vaaler, Sums of products of fractional parts. Proc. Lond. Math. Soc. (3) 111 (2015), no. 3, 561-590.

[20] M. Mayero, The three gap theorem (Steinhaus Conjecture), Types for Proofs and Programs, Springer Berlin Heidelberg, 2000, 162-173.

[21] T. Ravenstein, The three gap theorem (Steinhaus Conjecture), J. Aus- tralian Math. Soc. (Series A) 45 (1988), no. 3, 360-370.

[22] T. Ravenstein, G. Winley, K. Tognetti, Characteristics and the three gap theorem, Fibonacci Quarterly 28 (1990), no. 3, 204-214.

[23] A. Rockett, P. Szusz ¨, Continued Fractions, World Scientific, Singapore,

1992.
[24] W. M. Schmidt, Metrical theorems on fractional parts of sequences, Trans. Amer. Math. Soc. 110 (1964), 493-518.

[25] A. Siegel, Th´eor`eme des trois longueurs et suites sturmiennes: mots d’agencement des longueurs, Acta Arith 97 (2001), no. 3, 195-210.

[26] Y. Sinai, and C. Ulcigrai, Estimates from above of certain double trigonometric sums. J. Fixed Point Theory Appl. 6 (2009), no. 1, 93-113.

[27] N. B. Slater, Gaps and steps for the sequence nθ mod 1, Proc. Cambridge Phil. Soc. 73 (1967), 1115-1122.

[28] V. T. Sos ´, On the theory of diophantine approximations. I, Acta Math. Acad. Sci. Hungar. 8 (1957), 461-472.

[29] V. T. Sos ´, On the distribution mod 1 of the sequence nα, Ann. Univ. Sci. Budapest. E¨otv¨os Sect. Math. 1 (1958), 127-134.

[30] J. Suranyi ´, Uber die Anordnung der Vielfachen einer reelen Zahl mod 1, ¨ Ann. Univ. Sci. Budapest. E¨otv¨os Sect. Math. 1 (1958), 107-111.

[31] S. Swierckowski ´, On successive settings of an arc on the circumference of a circle, Fund. Math. 46 (1958), 187-189.

[32] A. Walfisz, Uber einige trigonometrische ¨ Summen. (German) Math. Z. 33 (1931), no. 1, 564-601.

[33] A. Walfisz, Uber ¨ einige trigonometrische Summen II. (German) Math.

Z. 35 (1932), no. 1, 774-788.
