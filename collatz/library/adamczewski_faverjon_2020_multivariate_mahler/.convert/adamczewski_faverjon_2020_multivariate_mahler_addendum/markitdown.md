| ADDENDUM |           | TO:         | MAHLER’S |        | METHOD    |          | IN SEVERAL |     |
| -------- | --------- | ----------- | -------- | ------ | --------- | -------- | ---------- | --- |
|          | VARIABLES |             | AND      | FINITE |           | AUTOMATA |            |     |
|          | BORIS     | ADAMCZEWSKI |          |        | AND COLIN |          | FAVERJON   |     |
The aim of this note is to prove the following extension of one of the main
results of [2] concerning the algebraic independence of values of M-functions
at multiplicatively independent algebraic points. We retain the notations
| introduced | in [2]. |     |     |     |     |     |     |     |
| ---------- | ------- | --- | --- | --- | --- | --- | --- | --- |
Theorem A.1. Let r ≥ 1 be an integer and K ⊆ Q be a field. For every
integer i, 1 ≤ i ≤ r, we let q ≥ 2 be an integer, f (z) ∈ K[[z]] be an M -
|     |     |     | i   |     |     |     | i   | qi  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
K,
function, and α i ∈ 0 < |α i | < 1, be such that f i (z) is well-defined at
α . Let us assume that the numbers α ,...,α are pairwise multiplicatively
| i   |     |     |     |     | 1   | r   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
independent. Then f (α ),f (α ),...,f (α ) are algebraically independent
|                |     | 1       | 1 2     | 2   | r r |     |     |     |
| -------------- | --- | ------- | ------- | --- | --- | --- | --- | --- |
| over Q, unless | one | of them | belongs | to  | K.  |     |     |     |
Theorem A.1 strengthens part (i) of [2, Theorem 1.1] in which a stronger
conditionwasrequired: thepointsα hadtobe(globally)multiplicativelyin-
i
dependent and not just pairwise multiplicatively independent. For instance,
assuming that f 1 (z),f 2 (z) and f 3 (z) are M-functions that take transcen-
dental values at 1, 1 and 1 respectively, Theorem A.1 implies that these
|     |     | 2 5 | 10  |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
three numbers are algebraically independent, while [2, Theorem 1.1] could
not apply.
We deduce from Theorem A.1 the following generalization of [2, Theo-
rem 2.3].
Theorem A.2. Let r ≥ 1 be an integer. Let b ,...,b be pairwise multi-
|     |     |     |     |     |     | 1   | r   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
plicatively independent positive integers, and, for every i, 1 ≤ i ≤ r, let x i
be a real number that is automatic in base b . Then the numbers x ,...,x
|     |     |     |     |     | i   |     | 1   | r   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
Q,
| are algebraically |     | independent | over | unless |     | one of | them is rational. |     |
| ----------------- | --- | ----------- | ---- | ------ | --- | ------ | ----------------- | --- |
WeomittheproofofTheoremA.2asitcanbededucedfromTheoremA.1,
| just as [2, | Theorem | 2.3] | can be | deduced | from | [2, Theorem | 1.1]. |     |
| ----------- | ------- | ---- | ------ | ------- | ---- | ----------- | ----- | --- |
The rest of this note is devoted to the proof of Theorem A.1. As with
the proof of [2, Theorem 1.1], it mainly relies on some of the general results
concerning Mahler’s method in several variables proved in [2] (e.g., Corol-
lary 3.5, Corollary 3.9, and Theorem 5.9). The main novelty is the use of
a trick introduced by Loxton and van der Poorten [3] in this framework to
deal with values of Mahler functions at certain points with multiplicatively
| dependent | coordinates. |         |       |            |            |       |                    |     |
| --------- | ------------ | ------- | ----- | ---------- | ---------- | ----- | ------------------ | --- |
|           |              | 1.      | Proof | of Theorem |            | A.1   |                    |     |
| In order  | to prove     | Theorem |       | A.1, we    | first need | three | auxiliary results. |     |
This project has received funding from the European Research Council (ERC) under
theEuropeanUnion’sHorizon2020researchandinnovationprogrammeundertheGrant
| Agreement | No 648132. |     |     |     |     |     |     |     |
| --------- | ---------- | --- | --- | --- | --- | --- | --- | --- |
1

2 BORISADAMCZEWSKIANDCOLINFAVERJON
1.1. Auxiliary results. Our first auxiliary result is a lemma concerning
algebraic numbers, on which Loxton and van der Poorten’s trick is based.
LemmaA.3. Letα ,...,α ∈ Qbealgebraicnumberssuchthat0 < |α | < 1
1 r i
for every i, 1 ≤ i ≤ r. Then there exist multiplicatively independent algebraic
numbers β ,...,β ∈ Q, 0 < |β | < 1, 1 ≤ j ≤ t, roots of unity ζ ,...,ζ ,
1 t j 1 r
and nonnegative integers µ , 1 ≤ i ≤ r, 1 ≤ j ≤ t, such that
i,j
t
α = ζ
(cid:89)
β
µi,j,
∀i, 1 ≤ i ≤ r.
i i j
j=1
Proof. This is [3, Lemma 3] (see also [4, Lemma 3.4.9]). □
Our second auxiliary result is the following result about M-functions.
Lemma A.4. Let q ≥ 2 be an integer, f(z) be an M -function and ζ be a
q
root of unity. Then f(ζz) is also an M -function.
q
Proof. WefirstrecallthatthesetofM -functionsisaringcontainingQ(z)∩
q
Q[[z]]andthat, givenanypositiveintegerℓ, apowerseriesisanM -function
q
if and only if it is an M -function. Let k be such that ζ := ζqk has order
qℓ 0
coprime with q. Then there exists a positive integer ℓ such that
ζqℓ
= ζ .
0 0
Since f(z) is also an M -function, we deduce that f(ζ z) is an M -function
qℓ 0 qℓ
andhenceanM -function. Thesameargumentappliestoanypowerofζ ,so
q 0
thatf(ζiz)isanM -functionforeveryintegeri ≥ 0. Givenapositiveinteger
0 q
j, substituting z with zqjk and taking i := qk(j−1), we thus deduce that
f((ζz)qjk) is an M -function. Now, substituting ζz to z in the minimal qk-
q
Mahlerequationsatisfiedbyf(z),wecanwritef(ζz)asalinearcombination
over Q(z) of the series f((ζz)qjk), j ∈ {1,...,r}, where r is the order of this
minimal equation. Since f(ζz) is a power series, we can ensure that f(ζz)
can in fact be written as a linear combination over Q(z)∩Q[[z]] of some M -
q
functions. It therefore follows that f(ζz) is an M -function, as wanted. □
q
Our third auxiliary result is about algebraic independence of power series.
Lemma A.5. Let r and t be two positive integers, µ ,...,µ ∈ Nt be vectors
1 r
that are pairwise linearly independent over Q, and, for every i, 1 ≤ i ≤ r, let
m beapositiveintegerandf (z),...,f (z) ∈ Q[[z]]. Letz := (z ,...,z )
i i,1 i,mi 1 t
be a vector of indeterminates. Then
tr.deg
Q(z)
(f
i,j
(zµ i) : 1 ≤ i ≤ r, 1 ≤ j ≤ m
i
)
r
(cid:88)
= tr.deg (f (z) : 1 ≤ j ≤ m ).
Q(z) i,j i
i=1
We recall that zµ j := (cid:81)t z µi,j. In order to prove Lemma A.5, we first
i=1 i
need to establish a simple result about cones in Rt. We define the convex
cone C spanned by some vectors µ ,...,µ ∈ Rt as the set
1 r
C := {a µ +···+a µ : a ,...,a ∈ R }.
1 1 r r 1 r ≥0
A basis of C is a minimal set of vectors in Rt such that the convex cone
spanned by these vectors is C.

|     | ADDENDUM |     | TO: | MAHLER’S |     | METHOD | IN SEVERAL |     | VARIABLES | 3   |
| --- | -------- | --- | --- | -------- | --- | ------ | ---------- | --- | --------- | --- |
|     |          |     |     |          | Nt  |        |            |     |           | Q   |
Lemma A.6. Let µ ,...,µ ∈ be pairwise linearly independent over
|     |     |     | 1   | r   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and C denote the convex cone spanned by µ ,...,µ . Let us assume that
|     |     |     |     |     |     |     | 1   | r   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
{µ ,...,µ } is a basis of C, for some 1 ≤ s ≤ r. Then, µ does not belong
| 1   |     | s   |     |     |     |     |     |     | 1   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
to the convex cone C◦ spanned by µ ,...,µ . Furthermore, for any λ ∈ Nt
|         |        |     |     |         |              | 2        | r   |     |     |     |
| ------- | ------ | --- | --- | ------- | ------------ | -------- | --- | --- | --- | --- |
| and any | finite | set | Γ ⊂ | Nt, the | intersection |          |     |     |     |     |
|         |        |     |     | (λ+Nµ   |              | )∩(Γ+C◦) |     |     |     |     |
1
is finite.
Proof. Let us start with the first part of the proof. We first note that,
since the vector µ ,...,µ are pairwise linearly independent over Q, µ
|     |     |     | 1   | r   |     |     |     |     |     | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
is a nonzero vector. By assumption, for every i, s < i ≤ r, there exist
| nonnegative |     | real | numbers | λ   | , 1 ≤ | j ≤ s, | such that |     |     |     |
| ----------- | --- | ---- | ------- | --- | ----- | ------ | --------- | --- | --- | --- |
i,j
s
(cid:88)
| (1.1) |     |     |     |     | µ = | λ   | µ . |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|       |     |     |     |     | i   | i,j | j   |     |     |     |
j=1
Let us assume by contradiction that µ belongs to the convex cone spanned
1
by µ ,...,µ . Then, there exist nonnegative real numbers θ ,...,θ such
|     | 2   | r   |     |     |     |     |     |     | 2 r |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
that
r
(cid:88)
| (1.2) |     |     |     |     | µ = | θ   | µ . |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|       |     |     |     |     | 1   | j   | j   |     |     |     |
j=2
| We deduce |     | from | (1.1)    | and (1.2) | that     |          |          |          |          |     |
| --------- | --- | ---- | -------- | --------- | -------- | -------- | -------- | -------- | -------- | --- |
|           |     |      | s        |           | r        | s        |          |          |          |     |
|           |     |      | (cid:88) |           | (cid:88) | (cid:88) |          |          |          |     |
|           | µ   | =    |          | θ µ +     |          | θ λ      | µ        |          |          |     |
|           |     | 1    |          | j j       |          | i        | i,j j    |          |          |     |
|           |     |      | j=2      |           | i=s+1    | j=1      |          |          |          |     |
|           |     |      | (cid:32) |           | (cid:33) |          | (cid:32) |          | (cid:33) |     |
|           |     |      |          | r         |          | s        |          | r        |          |     |
|           |     |      | (cid:88) |           |          | (cid:88) |          | (cid:88) |          |     |
|           |     | =    |          | θ λ       | µ        | +        | θ +      |          | θ λ µ    |     |
|           |     |      |          | i         | i,1      | 1        | j        |          | i i,j j  |     |
|           |     |      | i=s+1    |           |          | j=2      |          | i=s+1    |          |     |
and hence
|     |     | (cid:32) | r        | (cid:33) |     | s (cid:32) |       | r        | (cid:33) |     |
| --- | --- | -------- | -------- | -------- | --- | ---------- | ----- | -------- | -------- | --- |
|     |     |          | (cid:88) |          |     | (cid:88)   |       | (cid:88) |          |     |
|     |     | 1−       |          | θ λ      | µ = |            | θ +   | θ        | λ µ .    |     |
|     |     |          |          | i i,1    | 1   |            | j     |          | i i,j j  |     |
|     |     |          | i=s+1    |          |     | i=2        | i=s+1 |          |          |     |
On the one hand, if 1 − (cid:80)r θ λ > 0, then µ would belong to the
|     |     |     |     |     |     | i i,1 |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
i=s+1
convex cone generated by µ ,...,µ , which would contradict the fact that
|     |     |     |     | 2   |     | s   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:80)r
{µ ,...,µ } is a basis of C. On the other hand, if 1− θ i λ i,1 < 0,
| 1   |     | s   |     |     |     |     |     |     | i=s+1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
since µ ̸= 0, at least one of the coordinates of µ would be negative, which
|     | 1   |     |     |     |     |     |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:80)r
| is impossible. |     | Hence | 1−  |       | θ   | λ = | 0 and | we deduce | that |     |
| -------------- | --- | ----- | --- | ----- | --- | --- | ----- | --------- | ---- | --- |
|                |     |       |     | i=s+1 | j   | i,1 |       |           |      |     |
r
(cid:88)
| (1.3) |     |     | θ + |     | θ λ   | = 0, | ∀j, 2 | ≤ j ≤ | s.  |     |
| ----- | --- | --- | --- | --- | ----- | ---- | ----- | ----- | --- | --- |
|       |     |     | j   |     | i i,j |      |       |       |     |     |
i=s+1
Since all these numbers are nonnegative, we first observe that θ j = 0, for
every j ∈ {2,...,s}. Since µ is nonzero, we infer from (1.2) the existence of
1
i > s such that θ ̸= 0. Then, we deduce from (1.3) that λ = 0 for every
| 0   |     |     | i0  |     |     |     |     |     | i0,j |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- |
j ∈ {2,...,s}. Thus, it follows from (1.1) that µ = λ µ , providing a
|     |     |     |     |     |     |     |     | i0  | i0,1 1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- |
contradiction with the fact that µ ,...,µ are pairwise linearly independent
|     |     |     |     |     | 1   | r   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Q.
| over | This | concludes |     | the first | part | of the | proof. |     |     |     |
| ---- | ---- | --------- | --- | --------- | ---- | ------ | ------ | --- | --- | --- |

| 4   |     | BORISADAMCZEWSKIANDCOLINFAVERJON |     |     |     |     |     |     |     |     |
| --- | --- | -------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Nt
We now turn to the second part. Let λ ∈ and Γ be a finite subset of
Nt. Let d := inf |µ −κ| denote the distance between µ and C◦. Since
|     |     | κ∈C◦ | 1   |     |     |     |     |     | 1   |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
we just proved that µ does not belong to C◦, we easily deduce that d > 0.
1
Set
|         |      |      | B         | := max{|γ|+|λ| |         |     | : γ ∈ Γ}. |     |     |     |
| ------- | ---- | ---- | --------- | -------------- | ------- | --- | --------- | --- | --- | --- |
| Let k ∈ | N be | such | that λ+kµ |                | ∈ Γ+C◦. |     | Then      |     |     |     |
1
|     |     |     |     | λ+kµ |     | = γ | +µ, |     |     |     |
| --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
1
|                |       |       |          | C◦.    |      |             | C◦,          |             |     |     |
| -------------- | ----- | ----- | -------- | ------ | ---- | ----------- | ------------ | ----------- | --- | --- |
| for some       | γ ∈   | Γ and | µ ∈      | Since  | µ/k  | ∈           | it follows   | that        |     |     |
|                |       |       | B        | |γ     | −λ|  | (cid:12)    | µ(cid:12)    |             |     |     |
|                |       |       |          | ≥      |      | = (cid:12)µ | − (cid:12) ≥ | d           |     |     |
|                |       |       |          |        |      | (cid:12)    | 1 k(cid:12)  |             |     |     |
|                |       |       | k        |        | k    |             |              |             |     |     |
| and hence      | k ≤   | B/d.  | We       | deduce | that |             |              |             |     |     |
|                | (λ+Nµ |       | )∩(Γ+C◦) |        | ⊂    | {λ+kµ       | : 0          | ≤ k ≤ B/d}. |     |     |
|                |       |       | 1        |        |      |             | 1            |             |     |     |
| In particular, |       | it is | a finite | set.   |      |             |              |             |     | □   |
Proof of Lemma A.5. We argue by induction on r. When r = 1, there is
nothing to prove. We now assume that r ≥ 2 and that the result is proven
for r−1. Up to reordering the indices, we can assume that {µ ,...,µ } is
|     |     |     |     |     |     |     |     |     | 1   | s   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a basis of the cone C spanned by µ ,...,µ , for some s ≤ r. According to
|               |     |             |     |         |      | 1   | r          |     |     |     |
| ------------- | --- | ----------- | --- | ------- | ---- | --- | ---------- | --- | --- | --- |
| our induction |     | hypothesis, |     | we only | have | to  | prove that |     |     |     |
(zµ
| tr.deg | Q(z) (f | i,j | i) : 1   | ≤ i ≤ | r, 1 | ≤ j ≤ | m i )     |     |     |     |
| ------ | ------- | --- | -------- | ----- | ---- | ----- | --------- | --- | --- | --- |
|        |         |     | = tr.deg |       | (f   | (z)   | : 1 ≤ j ≤ | m ) |     |     |
|        |         |     |          | Q(z)  | 1,j  |       |           | 1   |     |     |
(zµ
|     |     |     |     | +tr.deg |      | (f  | i) : | 2 ≤ i ≤ | r, 1 ≤ j ≤ | m ). |
| --- | --- | --- | --- | ------- | ---- | --- | ---- | ------- | ---------- | ---- |
|     |     |     |     |         | Q(z) | i,j |      |         |            | i    |
We are going to prove the following stronger fact: for any g (z),...,g (z) ∈
|              |             |          |             |              |      |      |             |              | 1       | m   |
| ------------ | ----------- | -------- | ----------- | ------------ | ---- | ---- | ----------- | ------------ | ------- | --- |
| Q[[z]] that  | are         | linearly | independent |              |      | over | Q(z), the   | power series |         |     |
|              |             |          | g           | (zµ 1),...,g |      | (zµ  | 1) ∈ Q[[z]] |              |         |     |
|              |             |          | 1           |              |      | m    |             |              |         |     |
|              |             |          |             |              |      | A    | Q[[zµ       |              |         |     |
| are linearly | independent |          |             | over the     | ring | :=   |             | 2,...,zµ     | r]][z]. |     |
|              |             |          |             | Q[[z]]       |      |      |             |              | Q(z)    |     |
Let g 1 (z),...,g m (z) ∈ be linearly independent over and let
us assume by contradiction that the series g (zµ 1),...,g (zµ 1) are linearly
|                 |     |     |       |             |     |           | 1   | m     |             |      |
| --------------- | --- | --- | ----- | ----------- | --- | --------- | --- | ----- | ----------- | ---- |
| dependentoverA. |     |     |       |             |     |           |     | A,    |             |      |
|                 |     |     | Then, | thereexisth |     | (z),...,h |     | (z) ∈ | notallzero, | such |
|                 |     |     |       |             |     | 1         | m   |       |             |      |
that
| (1.4) |     | h   | (z)g | (zµ 1)+···+h |     |     | (z)g (zµ | 1) = 0. |     |     |
| ----- | --- | --- | ---- | ------------ | --- | --- | -------- | ------- | --- | --- |
|       |     |     | 1 1  |              |     | m   | m        |         |     |     |
| C◦    |     |     |      |              |     |     |          |         |     | A,  |
Let denote the convex cone spanned by µ ,...,µ . By definition of
|     |     |     |     |     |     |     | 2   | r   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
thereexistsafinitesetΓ ⊂ Nt suchthatthesupportofeachh (z)isincluded
i
Γ+C◦.
| in  | Thus, | we  | can   | write    |     |     |      |          |     |     |
| --- | ----- | --- | ----- | -------- | --- | --- | ---- | -------- | --- | --- |
|     |       |     |       | (cid:88) |     | zκ, |      |          |     |     |
|     |       | h   | (z) = |          | h   |     | ∀i,1 | ≤ i ≤ m. |     |     |
|     |       |     | i     |          | i,κ |     |      |          |     |     |
κ∈Γ+C◦
Γ+C◦.
We also set h i,κ := 0 when κ ∈/ Considering the equivalence relation
on Nt defined by λ ∼ λ if λ −λ ∈ Zµ , we can defined a set Λ ⊂ Nt
|     |     |     | 1   | 2   | 1   | 2   | 1   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Nt
by picking the vector of smallest norm in each equivalence class, so that
can be written as the disjoint union (cid:70) (λ+Nµ ). For every λ ∈ Λ, set
1
λ∈Λ
Γ := (Γ+C◦)∩(λ+Nµ ). It follows from Lemma A.6 that all the sets
| λ   |     |     |     | 1   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
C◦,
Γ λ are finite. Since the sets Γ λ , λ ∈ Λ, form a partition of Γ + and

|     | ADDENDUM |     | TO: MAHLER’S |     | METHOD | IN  | SEVERAL | VARIABLES |     | 5   |
| --- | -------- | --- | ------------ | --- | ------ | --- | ------- | --------- | --- | --- |
N,
since every element of Γ λ can be written λ+nµ for some n ∈ we have
1
| a decomposition |     |     | of the form |     |     |     |     |     |     |     |
| --------------- | --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- |
(cid:88)
|     |     |     | h (z) = | zλa | (zµ 1), | ∀i,1 | ≤   | i ≤ m, |     |     |
| --- | --- | --- | ------- | --- | ------- | ---- | --- | ------ | --- | --- |
|     |     |     | i       |     | i,λ     |      |     |        |     |     |
λ∈Λ
(cid:80)∞
| where | a   | (z) := | h   |        | zn. Since | all | the  | sets Γ | are finite, | the |
| ----- | --- | ------ | --- | ------ | --------- | --- | ---- | ------ | ----------- | --- |
|       | i,λ |        | n=0 | i,λ+nµ |           |     |      | λ      |             |     |
|       |     |        |     |        | 1         |     | λ+Nµ |        |             |     |
a i,λ (z) are in fact polynomials. Since the sets , λ ∈ Λ, are disjoint,
1
| identifying |     | the powers | of  | z that | belong | to λ+Nµ |     | in (1.4) leads | to  |     |
| ----------- | --- | ---------- | --- | ------ | ------ | ------- | --- | -------------- | --- | --- |
1
m
(cid:88)
|     |     |     | a   | i,λ (z)g | i (z) = 0, |     | ∀λ ∈ | Λ.  |     |     |
| --- | --- | --- | --- | -------- | ---------- | --- | ---- | --- | --- | --- |
i=1
Q(z),
Since the power series g 1 (z),...,g m (z) are linearly independent over
we deduce that a (z) = 0 for every pair (i,λ) ∈ {1,...,m} ×Λ. Hence
i,λ
□
| h (z) | = 0 | for all | i ∈ {1,...,m}, |     | which provides |     | a contradiction. |     |     |     |
| ----- | --- | ------- | -------------- | --- | -------------- | --- | ---------------- | --- | --- | --- |
i
1.2. ExistenceofasuitablelinearMahlersystem. Thefollowingpropo-
sition ensures the existence of suitable linear Mahler systems in several vari-
ables that will be used to deduce Theorem A.1 from the main results of
[2].
Q
Proposition A.7. Let q ≥ 2 be an integer, α 1 ,...,α r ∈ be pairwise
multiplicatively independent, 0 < |α | < 1 and, for every i, 1 ≤ i ≤ r,
i
Q[[z]]
f (z) ∈ be an M -function that is well defined at α . Then there exist
| i   |     |     | q   |     |     |     |     | i   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Qt
apositiveintegert, apositiveintegerℓ, apointβ ∈ , amatrixT ∈ M (N),
t
Nt,
some vectors µ ,...,µ ∈ and for every i, 1 ≤ i ≤ r, roots of unity ζ i , a
|     |     | 1   | r   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
positive integer m and some M -functions g (z),...,g (z) ∈ Q[[z]] such
|      |               |       | i              |     | q     | i,1   |     | i,mi |     |     |
| ---- | ------------- | ----- | -------------- | --- | ----- | ----- | --- | ---- | --- | --- |
| that | the following |       | hold.          |     |       |       |     |      |     |     |
|      | (a) For       | every | i ∈ {1,...,r}, |     | α = ζ | βµ i. |     |      |     |     |
|      |               |       |                |     | i i   |       |     |      |     |     |
(βµ
|     | (b) For | every | i ∈ {1,...,r}, |     | f i (α i ) = | g i,1 | i). |     |     |     |
| --- | ------- | ----- | -------------- | --- | ------------ | ----- | --- | --- | --- | --- |
(c) For every i ∈ {1,...,r}, g (z),...,g (z) are related by a qℓ-
|     |     |     |     |     | i,1 |     | i,mi |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
βµ
|     | Mahler | system | and | i   | is regular | w.r.t. | this | system. |     |     |
| --- | ------ | ------ | --- | --- | ---------- | ------ | ---- | ------- | --- | --- |
(d) The functions g (zµ i), 1 ≤ i ≤ r, 1 ≤ j ≤ m are related by a T-
|     |        |         | i,j   |     |             |     |             | i                  |     |     |
| --- | ------ | ------- | ----- | --- | ----------- | --- | ----------- | ------------------ | --- | --- |
|     | Mahler | system, | where | z   | = (z ,...,z | )   | is a vector | of indeterminates. |     |     |
|     |        |         |       |     | 1           | t   |             |                    |     |     |
(e) The pair (T,β) is admissible and the point β is regular w.r.t. this
system.
qℓ.
|     | (f) The | spectral | radius   | of T | is equal     | to       |     |             |         |     |
| --- | ------- | -------- | -------- | ---- | ------------ | -------- | --- | ----------- | ------- | --- |
|     | (g) The | vectors  | µ ,...,µ |      | are pairwise | linearly |     | independent | over Q. |     |
|     |         |          | 1        | r    |              |          |     |             |         |     |
Proof. We first infer from Lemma A.3 the existence of a positive integer
t, multiplicatively independent algebraic numbers β ,...,β , 0 < |β | < 1,
|     |     |     |     |     |     |     |     | 1 t | j   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1 ≤ j ≤ t, roots of unity ζ 1 ,...,ζ r and nonnegative integers µ i,j , 1 ≤ i ≤ r,
| 1 ≤ | j ≤ t, | such that |     |     |     |     |     |     |     |     |
| --- | ------ | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
t
(cid:89)
µi,j,
|     |     |     | α i = | ζ i | β   | ∀i, 1 | ≤ i ≤ | r.  |     |     |
| --- | --- | --- | ----- | --- | --- | ----- | ----- | --- | --- | --- |
j
j=1
Settingβ := (β 1 ,...,β t )andµ := (µ i,1 ,...,µ i,t ),wegetthat(a)issatisfied.
i
By Lemma A.4, each f (ζ z) is an M -function. Applying [2, Lemma 11.1]
|     |     |     | i   | i   | q   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
to the functions f (ζ z) and the points ζ −1α = βµ i, we can find, for ev-
|     |     |     | i i |     |     | i   | i   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ery i ∈ {1,...,r}, some M q -functions g i,1 (z),...,g i,mi (z) related by some

| 6          |     |        | BORISADAMCZEWSKIANDCOLINFAVERJON |         |     |          |     |                |           |      |
| ---------- | --- | ------ | -------------------------------- | ------- | --- | -------- | --- | -------------- | --------- | ---- |
| qℓi-Mahler |     |        |                                  |         |     |          | βµ  |                |           |      |
|            |     | system | with                             | respect |     | to which |     | i is a regular | point and | such |
that g (βµ i) = f (α ), so that (b) holds. Iterating each one of these sys-
|     | i,1 |     | i   | i   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
tems an appropriate number of times if necessary, we can further assume
that the integers ℓ , 1 ≤ i ≤ r, are all equal to some common integer, say
i
ℓ. Hence (c) is satisfied. Let A (z),...,A (z) denote the matrices asso-
|     |     |     |     |     |     | 1   | r   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ciated with each of these Mahler systems. Let z := (z 1 ,...,z t ) be a vec-
tor of indeterminates and let B(z) denote the block-diagonal matrix with
blocks A (zµ 1),...,A (zµ r). Set T := qℓI . By construction, the functions
|     |     | 1   |     | r   |     |     | t   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
g (zµ i), 1 ≤ i ≤ r, 1 ≤ j ≤ m , are related by the T-Mahler system as-
| i,j |     |     |     |     |     | i   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
sociated with the matrix B(z), which proves (d). Since, for every i, βµ i is
qℓ-Mahler
regular w.r.t. the system associated with the matrix A i (z), the
point β is regular w.r.t. the T-Mahler system with matrix B(z). Further-
more, since the coordinates of β are multiplicatively independent and of
modulus smaller that 1, it follows from [2, Theorem 5.9] that (T,β) is ad-
missible, hence (e) is satisfied. Since T = qℓI , (f) also holds true. Finally,
t
since the numbers α 1 ,...,α r are pairwise multiplicatively independent, so
are the numbers βµ 1,...,βµ r. Thus, the vectors µ ,...,µ are pairwise
|          |     |             |     |      |       |        |      | 1   | r   |     |
| -------- | --- | ----------- | --- | ---- | ----- | ------ | ---- | --- | --- | --- |
|          |     |             |     | Q,   |       |        |      |     |     | □   |
| linearly |     | independent |     | over | which | proves | (g). |     |     |     |
1.3. Proof of Theorem A.1. We are now ready to prove our main result.
We assume that none of the complex numbers f (α ),...,f (α ) belongs to
|     |     |     |     |     |     |     |     | 1 1 | r r |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
K, so that it remains to prove that they are algebraically independent over
Q. We first notice that, according to [1, Corollaire 1.8], this assumption
| implies |     | that the | numbers | f   | 1 (α 1 ),...,f |     | r (α r ) are | all transcendental. |     |     |
| ------- | --- | -------- | ------- | --- | -------------- | --- | ------------ | ------------------- | --- | --- |
Let us divide the natural numbers 1,...,r into s classes I ,...,I , such
|     |     |     |     |     |     |     |     |     | 1   | s   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
that i and j belong to the same class if and only if q and q are multiplica-
|     |     |     |     |     |     |     |     | i   | j   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
tively dependent. Since an M -function is also an M -function for every in-
|     |     |     |     |     | q   |     |     | qk  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
teger k ≥ 1, we can assume without any loss of generality that q = q := ρ
|     |     |     |     |     |     |     |     |     | i   | j k |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
whenever i and j belong to the same class I k . Set E := {f 1 (α 1 ),...,f r (α r )}
| and | E   | := {f (α | ) : i | ∈ I }, | 1 ≤ | k ≤ s. |     |     |     |     |
| --- | --- | -------- | ----- | ------ | --- | ------ | --- | --- | --- | --- |
|     | k   | i        | i     | k      |     |        |     |     |     |     |
For each k ∈ {1,...,s}, we consider the Mahler system given by Propo-
sition A.7 when applied with q = ρ k and with the pairs (f i (z),α i ), i ∈ I k .
| Let | β ,(µ | )     | ,T ,z | ,(g   | (z)) |         | and | B (z ) denote, | respectively, |     |
| --- | ----- | ----- | ----- | ----- | ---- | ------- | --- | -------------- | ------------- | --- |
|     | k     | i i∈I | k     | k i,j | i∈I  | ,1≤j≤mi |     | k k            |               |     |
|     |       |       | k     |       |      | k       |     |                |               |     |
the corresponding algebraic point, vectors of nonnegative integers, transfor-
mation, vector of indeterminates, family of M -functions and matrix asso-
ρ
k
ciated with the corresponding T -Mahler system. Proposition A.7 ensures
k
that each pair (T k ,β ) is admissible and that the point β is regular w.r.t.
|     |     |     |     | k   |     |     |     |     | k   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
theT -MahlersystemassociatedwiththematrixB (z ). Sincethenumbers
|     | k   |     |     |     |     |     |     | k k |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ρ ,...,ρ are pairwise multiplicatively independent, Condition (f) of Propo-
| 1   |     | s   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
sition A.7 further implies that the spectral radii of T ,...,T are pairwise
|     |     |     |     |     |     |     |     | 1   | s   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
multiplicatively independent. Thus, we can apply [2, Corollary 3.9] to these
| s   | Mahler | systems. | We  | deduce | that |     |     |     |     |     |
| --- | ------ | -------- | --- | ------ | ---- | --- | --- | --- | --- | --- |
s
(cid:88)
| (1.5) |     |     |     | tr.deg | (E) | =   | tr.deg | (E ). |     |     |
| ----- | --- | --- | --- | ------ | --- | --- | ------ | ----- | --- | --- |
|       |     |     |     |        | Q   |     |        | Q k   |     |     |
k=1
µ
Now, let us fix k ∈ {1,...,s} and set F := {g (β i) : i ∈ I , 1 ≤ j ≤ m }
|     |     |     |     |     |     |     | k   | i,j k | k   | i   |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- |
and
µ
|     |     |     | F k,i | := {(g | i,j (β | i) : 1 | ≤ j ≤ | m i }, i ∈ | I k . |     |
| --- | --- | --- | ----- | ------ | ------ | ------ | ----- | ---------- | ----- | --- |
k

|     | ADDENDUM |     | TO: | MAHLER’S |     | METHOD | IN SEVERAL | VARIABLES |     | 7   |
| --- | -------- | --- | --- | -------- | --- | ------ | ---------- | --------- | --- | --- |
Applying [2, Corollary 3.5] to the T k -Mahler system associated with the
| matrix | B   | (z ), | we obtain | that |     |     |     |     |     |     |
| ------ | --- | ----- | --------- | ---- | --- | --- | --- | --- | --- | --- |
k k
µ
|     | tr.deg |     | (F ) = | tr.deg | (g    | (z i) | : i ∈ | I , 1 ≤ j ≤ | m ). |     |
| --- | ------ | --- | ------ | ------ | ----- | ----- | ----- | ----------- | ---- | --- |
|     |        | Q   | k      |        | Q(z ) | i,j k |       | k           | i    |     |
k
Since Condition (g) of Proposition A.7 ensures that the vectors µ , i ∈ I k ,
i
are pairwise linearly independent over Q, it follows from Lemma A.5 that
| tr.deg |     | (g  | (z µ i) | : i ∈ | I , 1 ≤ | j ≤ m | )   |     |     |     |
| ------ | --- | --- | ------- | ----- | ------- | ----- | --- | --- | --- | --- |
|        | Q(z | i,j |         |       | k       |       | i   |     |     |     |
|        |     | k ) | k       |       |         |       |     |     |     |     |
(cid:88)
|     |     |     |     |     |     | = tr.deg | Q(z) | (g i,j (z) : | 1 ≤ j ≤ | m i ). |
| --- | --- | --- | --- | --- | --- | -------- | ---- | ------------ | ------- | ------ |
i∈I k
For each i ∈ I , we infer from Condition (c) of Proposition A.7 that we can
k
apply [2, Corollary 3.5] to the Mahler system connecting g (z),...,g (z)
|     |     |     |     |     |     |     |     | i,1 |     | i,mi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
µ
| at the | regular | point | β   | i. We | obtain | that |     |     |     |     |
| ------ | ------- | ----- | --- | ----- | ------ | ---- | --- | --- | --- | --- |
k
|           |     | tr.deg |       | (g (z)      | : 1 | ≤ j ≤ m  | ) = tr.deg | (F    | ).  |     |
| --------- | --- | ------ | ----- | ----------- | --- | -------- | ---------- | ----- | --- | --- |
|           |     |        | Q(z)  | i,j         |     |          | i          | Q k,i |     |     |
| Combining |     | these  | three | identities, | we  | get that |            |       |     |     |
(cid:88)
| (1.6) |     |     | tr.deg |     | (F ) = | tr.deg | (F  | ).  |     |     |
| ----- | --- | --- | ------ | --- | ------ | ------ | --- | --- | --- | --- |
|       |     |     |        | Q   | k      |        | Q   | k,i |     |     |
i∈I
k
We infer from Condition (b) of Proposition A.7 that f i (α i ) ∈ F , so that
k,i
F = ∪ F and E = ∪ f (α ). Then, it follows from [2, Lemma 10.3]
| k   | i∈I   | k,i  | k   | i∈I | i   | i   |     |     |     |     |
| --- | ----- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |       | k    |     |     | k   |     |     |     |     |     |
| and | (1.6) | that |     |     |     |     |     |     |     |     |
(cid:88)
|     |     |     | tr.deg | (E  | ) = | tr.deg | (f (α | )). |     |     |
| --- | --- | --- | ------ | --- | --- | ------ | ----- | --- | --- | --- |
|     |     |     |        | Q   | k   |        | Q i   | i   |     |     |
i∈I
k
Since f (α ) is transcendental for all i, we have tr.deg (f (α )) = 1 and we
|     | i   | i   |     |     |     |     |     | Q i | i   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
deduce that tr.deg (E ) = Card(I ). Then, it follows from (1.5) that
|     |     |     | Q   | k   | k   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
s
(cid:88)
|     |     |     |     | tr.deg | (E) = | Card(I | ) = | r.  |     |     |
| --- | --- | --- | --- | ------ | ----- | ------ | --- | --- | --- | --- |
|     |     |     |     | Q      |       |        | k   |     |     |     |
k=1
Q,
Hence the numbers f (α ),...,f (α ) are algebraically independent over
|      |       |         | 1   | 1   | r   | r   |     |     |     |     |
| ---- | ----- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
| just | as we | wanted. |     |     |     |     |     |     |     | □   |
References
[1] B. Adamczewski et C. Faverjon, Méthode de Mahler: relations linéaires, transcen-
dance et applications aux nombres automatiques, Proc. London Math. Soc. 115
|     | (2017), | 55–90. |     |     |     |     |     |     |     |     |
| --- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
[2] B. Adamczewski, C. Faverjon, Mahler’s method in several variables and finite au-
|     | tomata, | to appear | in  | Ann. of | Math. | (2024), 66 | pp. |     |     |     |
| --- | ------- | --------- | --- | ------- | ----- | ---------- | --- | --- | --- | --- |
[3] J. H. Loxton and A. J. van der Poorten, Algebraic independence properties of the
|     | Fredholm | series, | J. Austral. |     | Math. Soc. | 26 (1978), | 31–45. |     |     |     |
| --- | -------- | ------- | ----------- | --- | ---------- | ---------- | ------ | --- | --- | --- |
[4] Ku. Nishioka, Mahler functions and transcendence, Lecture Notes in Math. 1631,
|     | Springer-Verlag, |     | Berlin, | 1997. |     |     |     |     |     |     |
| --- | ---------------- | --- | ------- | ----- | --- | --- | --- | --- | --- | --- |
Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut
| Camille | Jordan,  |     | F-69622                        | Villeurbanne |     | Cedex, | France |     |     |     |
| ------- | -------- | --- | ------------------------------ | ------------ | --- | ------ | ------ | --- | --- | --- |
| Email   | address: |     | boris.adamczewski@math.cnrs.fr |              |     |        |        |     |     |     |
Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut
| Camille | Jordan,  |     | F-69622                   | Villeurbanne |     | Cedex, | France |     |     |     |
| ------- | -------- | --- | ------------------------- | ------------ | --- | ------ | ------ | --- | --- | --- |
| Email   | address: |     | colin.faverjon@riseup.net |              |     |        |        |     |     |     |