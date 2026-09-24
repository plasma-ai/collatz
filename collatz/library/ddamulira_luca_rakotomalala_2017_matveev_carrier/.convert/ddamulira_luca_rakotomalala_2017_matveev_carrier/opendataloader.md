arXiv:1707.07229v1 [math.NT] 22 Jul 2017

ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2

MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

Abstract. In this paper, we ﬁnd all all integers c having at least two representations as a diﬀerence between a Fibonacci number and a power of 2.

1. Introduction Let {Fn}n≥0 be the sequence of Fibonacci numbers given by F0 = 0, F1 = 1 and

Fn+2 = Fn+1 + Fn for all n ≥ 0. Its ﬁrst few terms are

1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,1597,2584,4181,... In 1936 (see [6, 7]), Pillai showed that if a and b are coprime then there exists c0(a,b) such that if c &gt; c0(a,b) is an integer, then the equation c = ax − by has at most one positive integer solution (x,y). In the special case (a,b) = (3,2) which was studied before Pillai by Herschfeld [3, 4], Pillai conjectured that the only integers c admitting two representations of the form 3x − 2y are given by

- 1 = 3 − 2 = 32 − 23, −5 = 3 − 23 = 33 − 25, −13 = 3 − 24 = 35 − 28.


This was conﬁrmed by R. J. Stroeker and Tijdeman in 1982 (see [8]). Here we study a related problem and ﬁnd all positive integers c admitting two representations of the form Fn − 2m for some positive integers n and m. We assume that representations with n ∈ {1,2} (for which F1 = F2) count as one representation just to avoid trivial “parametric families” such as 1−2m = F1−2m = F2 −2m, and so we always assume that n ≥ 2. Notice the solutions

1 = 5 − 4 = 3 − 2(= F5 − 22 = F4 − 21), −1 = 3 − 4 = 1 − 2(= F4 − 22 = F2 − 21), −3 = 5 − 8 = 1 − 4 = 13 − 16(= F5 − 23 = F2 − 22 = F7 − 24),

5 = 21 − 16 = 13 − 8(= F8 − 24 = F7 − 23),

- (1) 0 = 8 − 8 = 2 − 2(= F6 − 23 = F3 − 21), −11 = 21 − 32 = 5 − 16(= F8 − 25 = F5 − 24), −30 = 34 − 64 = 2 − 32(= F9 − 26 = F3 − 25)


85 = 4181 − 4096 = 89 − 4(= F19 − 212 = F11 − 22). We prove the following theorem.

- Theorem 1. The only integers c having at least two representations of the form


Fn−2m are c ∈ {0,1,−1,−3,5,−11,−30,85}. Furthermore, for each c in the above 1

set, all its representations of the form Fn−2m with integers n ≥ 2 and m ≥ 1 appear in the list (1).

2. A lower bound for a linear forms in logarithms of algebraic

numbers In this section, we state a result concerning lower bounds for linear forms in

logarithms of algebraic numbers, which will be used in the proof of our theorem.

Let η be an algebraic number of degree d, whose minimal polynomial over the integers is

d

(x − η(i)).

g(x) = a0

i=1

The logarithmic height of η is deﬁned as

1 d

h(η) =

log |a0| +

d

log max{|η(i)|,1} .

i=1

Let L be an algebraic number ﬁeld and dL be the degree of the ﬁeld L. Let η1,η2,...,ηl ∈ L not 0 or 1 and d1,...,dl be nonzero integers. We put

D = max{|d1|,...,|dl|,3}, and put

l

ηd

i − 1. Let A1,...,Al be positive integers such that

Λ =

i

i=1

Aj ≥ h′(ηj) := max{dLh(ηj),|log ηj|,0.16} for j = 1,...,l. The following result is due to Matveev [5].

- Theorem 2. If Λ = 0 and L ⊂ IR, then log |Λ| &gt; −1.4 · 30l+3l4.5d2L(1 + log dL)(1 + log D)A1A2 ···Al.


3. Proof of Theorem 1 Assume that (n,m) = (n1,m1) are such that

1 − 2m

Fn − 2m = Fn

.

1

and since min{n,n1} ≥ 2, we get that n = n1 = 2, so (n,m) = (n1,m1), which is not the case. Thus, m = m1, and we may assume that

- If m = m1, then Fn = Fn


1

- m &gt; m1. Since


= 2m − 2m

,

- (2) Fn − Fn


1

1

and the right–hand side is positive, we get that the left–hand side is also positive and so n &gt; n1. Thus, n ≥ 3 and n1 ≥ 2. We use the Binet formula

αk − βk α − β

Fk =

for all k ≥ 0,

√5)/2) are the roots of the characteristic equation x2 − x − 1 = 0 of the Fibonacci sequence. It is well-known that

where (α,β) = ((1+√5)/2,(1−

αk−2 ≤ Fk ≤ αk−1 for all k ≥ 1. In (2) we have

αn−4 ≤ Fn−2 ≤ Fn − Fn

- (3) &lt; 2m,

αn−1 ≥ Fn &gt; Fn − Fn

1

= 2m − 2m

1

≥ 2m−1, therefore

- (4) n−4 &lt; c1m and n−1 &gt; c1(m−1), where c1 = log 2/ logα = 1.4402 ....

If n &lt; 400, then m &lt; 300. We ran a computer program for 2 ≤ n1 &lt; n ≤ 400 and 1 ≤ m1 &lt; m &lt; 300 and found only the solutions from list (1). From now, on, n ≥ 400. By the above inequality (4), we get that n &gt; m. Thus, we get

αn √5 − 2m =

βn √5

+

αn

1

− βn

1

√5 − 2m

1

≤

αn

1

+ 2 √5

+ 2m

1

≤

2αn

1

√5

+ 2m

1

&lt; 2 max{αn

1

,2m

1

}. Dividing by 2m we get

- (5)

√

5−1αn2−m − 1 &lt; 2 max

αn

- 1

- 2m


,2m

1−m &lt; max{αn

1−n+6,2m

1−m+1},

where for the last right–most inequality above we used (3) and the fact that 2 &lt; α2. For the left–hand side above, we use Theorem 2 with the data

l = 3, η1 =

√

5, η2 = α, η3 = 2, d1 = −1, d2 = n, d3 = −m.

We take L = Q(√5) for which dL = 2. Then we can take A1 = 2h(η1) = log 5, A2 = 2h(η2) = log α, A3 = 2h(η3) = 2 log 2. We take D = n. We have

Λ =

√

5−1αn2−m − 1.

Clearly, Λ = 0, for if Λ = 0, then α2n ∈ Q, which is false. The left–hand side of (6) is bounded, by Theorem 2, as

log |Λ| &gt; −1.4 × 306 × 34.5 × 22(1 + log 2)(1 + log n)(log 5)(2 logα)(2 log 2). Comparing with (5), we get

min{(n − n1 − 6)log α,(m − m1 − 1)log 2} &lt; 1.1 × 1012(1 + log n), which gives

min{(n − n1)log α,(m − m1)log 2} &lt; 1.2 × 1012(1 + log n).

Now the argument splits into two cases. Case 1. min{(n − n1)log α,(m − m1)log 2} = (n − n1)log α. In this case, we rewrite (2) as

(αn−n

1

− 1) √5

αn

1

− 2m =

βn − βn

1

√5 − 2m

1

&lt; 2m

1

+ 1 ≤ 2m

1+1, so

- (6)


= 2m − 2m

1

1

αn−n

− 1 √5

1

1−m−1.

2−m − 1 &lt; 2m

αn

1

Case 2. min{(n − n1)log α,(m − m1)log 2} = (m − m1)log 2. In this case, we rewrite (2) as

− βn

βn + αn

αn √5 − 2m

αn

+ 2 √5

1

1

1

(2m−m

&lt; αn

√5

− 1) =

, so

&lt;

1

1

1

- (7)

(

√

5(2m−m

1

− 1))−1αn2−m

1

− 1 &lt;

αn

1

2m − 2m1

≤

2αn

1

2m ≤ 2αn

1−n+4 &lt; αn

1−n+6.

Inequalities (6) and (7) suggest studying lower bounds for the absolute values of

Λ1 =

αn−n

1

− 1 √5

αn

1

2−m − 1 and Λ2 = (

√

5(2m−m

1

− 1))−1αn2−m

1

− 1.

We apply again Theorem 2. We take in both cases l = 3, η2 = α, η3 = 2. For Λ1, we have d2 = n1, d3 = −m, while for Λ2 we have d2 = n, d3 = −m1. In both cases we take D = n. We take

η1 =

αn−n

1

− 1 √5

, or η1 =

√

5(2m−m

1

− 1),

according to whether we work with Λ1 or Λ2, respectively. For Λ1 we have d1 = 1 and for Λ2 we have d1 = −1. In both cases L = Q(√5) for which dL = 2. The minimal polynomial of η1 divides

5X2 − 5Fn−n

1

X − ((−1)n−n

1

+ 1 − Ln−n

1

) or X2 − 5(2m−m

1

− 1)2,

respectively, where {Lk}k≥0 is the Lucas companion sequence of the Fibonacci sequence given by L0 = 2, L1 = 1, Lk+2 = Lk+1 + Lk for k ≥ 0 for which its Binet formula of the general term is

Lk = αk + βk for all k ≥ 0. Thus,

- (8) h(η1) ≤

- 1

- 2


log 5 + log

αn−n

1

+ 1 √5

or log(

√

5(2m−m

1

− 1), respectively. In the ﬁrst case,

- (9) h(η1) &lt;

- 1

- 2


log(2

√

5αn−n

1

) &lt;

- 1

- 2


(n − n1 + 4)log α &lt; 7 × 1011(1 + log n), and in the second case

h(η1) &lt; log(8 × 2m−m

1

) = (m − m1 + 3)log 2 &lt; 1.3 × 1012(1 + log n).

So, in both cases, we can take A1 = 2.6 × 1012(1 + log n). We have to justify that Λi = 0 for i = 1,2. But Λ1 = 0 means

(αn−n

1

− 1)αn

1

=

√

5 × 2m. Conjugating this relation in Q, we get that

- (10) (αn−n


− 1)βn

= −(βn−n

− 1)αn

. The absolute value of the left-hand side is at least αn − αn

1

1

1

1

≥ αn−2 ≥ α398, while the absolute value of the right–hand side is at most (|β|n−n

1

+1)|β|n

&lt; 2, which is

1

1

a contradiction. As for Λ2, note that Λ2 = 0 implies α2n ∈ Q, which is not possible. We then get that

log |Λi| &gt; −1.4×306×34.5×22(1+log 2)(1+log n)(2.6×1012(1+log n))2(log 2)log α, for i = 1,2. Thus,

log |Λi| &gt; −1.7 × 1024(1 + log n)2 for i = 1,2. Comparing these with (6) and (7), we get that

(m−m1−1)log 2 &lt; 1.7×1024(1+logn)2, (n−n1−6)logα &lt; 1.7×1024(1+logn)2, according to whether we are in Case 1 or in Case 2. Thus, in both Case 1 and Case

- 2, we have min{(n − n1)log α,(m − m1)log 2} &lt; 1.2 × 1012(1 + log n)


- (11) max{(n − n1)log α,(m − m1)log 2} &lt; 1.8 × 1024(1 + log n)2. We now ﬁnally rewrite equation (2) as


(αn−n

βn − βn

− 1) √5

1 αn1

1

1

(2m−m

− 2m

αn

&lt; |β|n

√5

− 1) =

=

. We divide both sides above by 2m − 2m

1

1

1

1

getting αn−n

1

1 αn1(2m − 2m1) ≤

− 1 √5(2m−m1

2 αn12m

1

2−m

αn

− 1 &lt;

1

1

− 1)

- (12) ≤ α4−n,


≤ 2α4−n−n

1

≥ α2 &gt; 2. To ﬁnd a lower-bound on the left–hand side above, we use again Theorem 2 with the data l = 3, η1 =

because αn

1

αn−n

− 1 √5(2m−m1

1

, η2 = α, η3 = 2, d1 = 1, d2 = n1, d3 = −m1, D = n.

− 1)

We have L = Q(√5) with dL = 2. Using that h(x/y) ≤ h(x) + h(y) for any two nonzero algebraic numbers x and y, we have

√

αn−n

− 1 √5

1

+ h(2m−m

) + log(2m−m

5αn−n

+ 1) &lt; log(2

+ 1) ≤ (n − n1)log α + (m − m1)log 2 + log(2

h(η1) ≤ h

1

1

1

√

5) + 1 &lt; 2 × 1024(1 + log n)2,

where in the above chain of inequalities we used the arguments from (8) and (9) as well as the bound (11). So, we can take A1 = 4 × 1024(1 + log n)2 and certainly A2 = log α and A3 = 2 log2. We need to show that if we put

(αn−n

− 1) √5

1

(2m−m

− 2m

αn

Λ3 =

− 1), then Λ3 = 0. But Λ3 = 0 leads to

1

1

1

√

− 1)αn

(αn−n

5(2m − 2m

=

), which upon conjugation in L leads to (10), which we have seen that it is impossible. Thus, Λ3 = 0. Theorem 2 gives log |Λ3| &gt; −1.4×306×34.5×22(1+log2)(1+logn)(4×1024(1+logn)2)2(log 2)log α, which together with (12) gives

1

1

1

(n − 3)log α &lt; 3 × 1036(1 + log n)3,

leading to n &lt; 7 × 1042.

Now we need to reduce the bound. To do so, we make use several times of the following result, which is a slight variation of a result due to Dujella and Peth˝o which itself is a generalization of a result of Baker and Davenport [1]. For a real number x, we put ||x|| = min{|x − n| : n ∈ ZZ} for the distance from x to the nearest integer.

Lemma 3. Let M be a positive integer, let p/q be a convergent of the continued fraction of the irrational τ such that q &gt; 6M, and let A,B,µ be some real numbers with A &gt; 0 and B &gt; 1. Let ε := ||µq|| − M||τq||. If ε &gt; 0, then there is no solution to the inequality

0 &lt; mτ − n + µ &lt; AB−k, in positive integers m,n and k with

log(Aq/ε) log B

.

m ≤ M and k ≥

We return ﬁrst to (5) and put Γ = n logα − mlog 2 − log

√

5.

Assume that min{n − n1,m − m1} ≥ 20 and we go to (5). This is not a very restrictive assumption since, as we shall see immediately, if this condition fails then we do the following:

- (i) if n − n1 &lt; 20 but m − m1 ≥ 20, we go to (6);
- (ii) if n − n1 ≥ 20 but m − m1 &lt; 20, we go to (7);
- (iii) if both n − n1 &lt; 20 and m − m1 &lt; 20, we go to (12).


In (5), since |eΓ − 1| = |Λ| &lt; 1/4, we get that |Γ| &lt; 1/2. Since |x| &lt; 2|ex − 1| holds for all x ∈ (−1/2,1/2), we get that

1−m+2}. Assume Γ &gt; 0. Then

1−n+6,2m−m

1+1} ≤ max{αn

1−n+8,2m

|Γ| &lt; 2 max{αn

log(1/√5) log 2

α8 (log 2)αn−n1

log α log 2 − m +

4 (log 2)2m−m1

. We apply Lemma 3 with

0 &lt; n

,

&lt; max

log(1/√5) log 2

log α log 2

, µ =

, (A,B) = (68,α) or (6,2).

τ =

We let τ = [a0,a1,a2,...] = [0,1,2,3,1,2,3,2,4,...] be the continued fraction of τ. We take M = 7 × 1042. We take

- p

- q


- p149

- q149


= 75583009274523299909961213530369339183941874844471761873846700783141852920

=

108871285052861946543251595260369738218462010383323482629611084407107090003 where q &gt; 1074 &gt; 6M. We have ε &gt; 0.09, therefore either

log(6q/0.09) log 2

log(68q/0.09) log α

&lt; 369 or m − m1

&lt; 253.

n − n1 ≤

Thus we have that either n − n1 ≤ 368 or m − m1 ≤ 252. A similar conclusion is obtained when Γ &lt; 0.

In case n − n1 ≤ 368, we go to (6). There, we assume that m − m1 ≥ 20. We put

αn−n

− 1 √5

1

. Then (6) implies that

Γ1 = n1 log α − mlog 2 + log

4 2m−m1

|Γ1| &lt;

. Assume Γ1 &gt; 0. Then

− 1)/√5) log 2

log((αn−n

log α log 2 − m +

6 2m−m1

4 (log 2)2m−m1

1

0 &lt; n1

. We keep the same τ, M, q, (A,B) = (6,2) and put

&lt;

&lt;

log((αk − 1)/√5) log 2

, k = 1,2,...,368.

µk =

We have problems at k ∈ {4,12}. We discard these values and we will treat them later. For the remaining values of k, we get ε &gt; 0.001. Hence, by Lemma 3, we get

log(6q/0.001) log 2

m − m1 &lt;

&lt; 259.

Thus, n − n1 ≤ 368 implies m − m1 ≤ 258, unless n − n1 ∈ {4,12}. A similar conclusion is reached if Γ1 &lt; 0 with the same two exceptions for n − n1 ∈ {4,12}. The reason we have a problem at k ∈ {4,8} is because

α12 − 1 √5

α4 − 1 √5

= α2 and

= 23α6. So,

Γ1 = (n1 + 2)τ − m, or (n1 + 6)τ − (m − 3) when k = 4,12, respectively.

Thus we get that τ −

- m − 3

- n1 + 6


4 2m−m1(n1 + 2)

4 2m−m1(n1 + 6)

m n1 + 2

. Assume m − m1 &gt; 150. Then 2m−m

or τ −

&lt;

&lt;

&gt; 8 × (8 × 1042) &gt; 8 × (n1 + 6), therefore

1

4 2m−m1(n1 + 2)

4 2m−m1(n1 + 6)

1 2(n1 + 2)2

1 2(n1 + 6)2

and

.

&lt;

&lt;

By a criterion of Legendre, it follows that m/(n1 + 2) or (m + 3)/(n1 + 6) are convergents of τ, respectively. So, say one of m/(n1 + 2) or m/(n1 + 6) is of the form pk/qk for some k = 0,1,2,...,99. Here we use that q99 &gt; 8 × 1042 &gt; n1 + 6. Then

pk qk

1 (ak + 2)qk2

. Since max{ak : k = 0,...,99} = 134, we get that

&lt; τ −

1 136qk2

4 2m−m1qk

and qk divides one of {n1 + 2, n1 + 6}. Thus

&lt;

≤ 4 × 136(n1 + 6) &lt; 4 × 136 × 8 × 1042

2m−m

1

- giving m − m1 ≤ 151. Hence, even in the case n − n1 ∈ {4,12}, we still keep the conclusion that m − m1 ≤ 258.


Now let us assume that m − m1 ≤ 252. Then we go to (7). We write Γ2 = n log α − m1 log 2 + log(1/(

√

5(2m−m

− 1))). We assume that n − n1 ≥ 20. Then

1

2α6 αn−n1

|Γ2| &lt;

. Assuming Γ2 &gt; 0, we get

log(1/(√5(2m−m

2α6 (log 2)αn−n1

log α log 2 − m1 +

− 1))) log 2

52 αn−n1

1

0 &lt; n

. We apply again Lemma 3 with the same τ, q, M, (A,B) = (52,α) and

&lt;

&lt;

log(1/(√5(2k − 1)) log 2

µk =

for k = 1,2,...,252. We get ε &gt; 0.0005, therefore

log(52q/0.0005) log α

&lt; 379.

n − n1 &lt;

- A similar conclusion is reached when Γ2 &lt; 0. To conclude, we ﬁrst got that either n − n1 ≤ 368 or m − m1 ≤ 252. If n − n1 ≤ 368, then m − m1 ≤ 258, and if m− m1 ≤ 252, then n − n1 ≤ 378. In conclusion, we always have n − n1 &lt; 380 and m − m1 &lt; 260.

Finally we go to (12). We put Γ3 = n1 log α − m1 log 2 + log

αn−n

1

− 1 √5(2m−m1

− 1)

. Since n ≥ 400, (12) tells us that

|Γ| &lt;

2 αn−3

=

2α3 αn

. Assume that Γ3 &gt; 0. Then

0 &lt; n1

log α log 2 − m1 +

log((αk − 1)/√5(2ℓ − 1)) log 2

&lt;

2α3 (log 2)αn

&lt;

13 αn

where (k,l) := (n−n1,m−m1). We apply again Lemma 3 with the same τ, M, q, (A,B) = (13,α) and

µk,l =

log((αk − 1)/√5(2ℓ − 1)) log 2

for 1 ≤ k ≤ 379, 1 ≤ l ≤ 259.

We have a problem at (k,l) = (4,1), (12,1) (as for the case of (6)) and additionally for (k,l) = (8,2) since

α8 − 1 √5(22 − 1)

= α4.

We discard the cases (k,l) = (4,1), (12,1),(8,2) for the time being. For the remaining ones, we get ε &gt; 7 × 10−6, so we get

n ≤

log(13q/(7 × 10−6)) log α

&lt; 385.

- A similar conclusion is reached when Γ3 &lt; 0. Hence n &lt; 400. Now we look at the cases (k,l) = (4,1), (12,1), (8,2). The cases (k,l) = (4,1), (12,1) can be treated


as we did before when we showed that n − n1 ≤ 368 implies m − m1 ≤ 258. The case when (k,l) = (8,2) can be dealt with similarly as well. Namely, it gives

13 αn

. Hence

|(n1 + 4)τ − m1| &lt;

- m1

- n1 + 4


13 (n1 + 4)αn

- (13) τ −


&lt;

.

Since n ≥ 400, then αn &gt; 2×13×(8×1042) &gt; 2×13(n1+4), which shows that the right–hand side of inequality (13) is at most 2/(n1 + 4)2. By Legendre’s criterion, m/(n1 + 4) = pk/qk for some k = 0,1,...,99. We then get by an argument similar to a previous one that

αn ≤ 13 × 136 × (8 × 1042)

- giving n ≤ 220. So, the conclusion is that n &lt; 400 holds also in the case of the pair (k,l) = (8,2). However, this contradicts our working assumption that n ≥ 400.


Theorem 1 is therefore proved. ⊓⊔

Acknowledgements

We thank the referee for comments which improved the quality of this paper. We also thank J. J. Bravo for spotting a computational oversight in a previous version of this paper.

References

- [1] A. Baker and H. Davenport,“The equations 3x2 − 2 = y2 and 8x2 − 7 = z2”, Quart.J of Math. Ser.(2) 20 (1969), 129–137.
- [2] A. Dujella and A. Petho˝, “A generalization of a theorem of Baker and Davenport”, Quart. J. Math. Oxford Ser. (2) 49 (1998), 291–306.
- [3] A. Herschfeld, “The equation 2x − 3y = d”, Bull. Amer. Math. Soc. 41 (1935), 631.
- [4] A. Herschfeld, “The equation 2x − 3y = d”, Bull. Amer. Math. Soc. 42 (1936), 231–234.
- [5] E. M. Matveev, “An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers II”, Izv. Ross. Akad. Nauk Ser. Mat. 64 (2000), 125–180; translation in Izv. Math. 64 (2000), 1217–1269.
- [6] S. S. Pillai, “ On ax − by = c”, J. Indian math. Soc. (N.S.) 2 (1936), 119–122.
- [7] S. S. Pillai, “A correction to the paper On ax − by = c”, J. Indian math. Soc. 2 (1937), 215.
- [8] R. J. Stroeker and R. Tijdeman, “Diophantine equations”, in Computational methods in number theory, Part II, vol. 155 of Math. Centre Tracts, Math. Centrum, Amsterdam, 1982, 321369.


AIMS Ghana (Biriwa), P.O. Box DL 676, Adisadel, Cape Coast, Central Region, Ghana,

E-mail address: mahadi@aims.edu.gh, mihaja@aims.edu.gh

School of Mathematics, University of the Witwatersrand, Private Bag 3, Wits 2050, Johannesburg, South Africa,

E-mail address: Florian.Luca@wits.ac.za

