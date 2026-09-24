# Recurrence function on Sturmian words: a probabilistic study

#### V. Berthe´1, E. Cesaratto2, P. Rotondo3, B. Valle´e4, and A. Viola3

- 1 LIAFA, CNRS UMR 7089, Univ. Paris Diderot, France
- 2 Conicet and Univ. Nac. of Gral. Sarmiento, Argentina 3 Universidad de la Rep´ublica,Uruguay


4 GREYC, CNRS UMR 6072, Univ. de Caen, France

Abstract. This paper is a ﬁrst attempt to describe the probabilistic behaviour of a random Sturmian word. It performs the probabilistic analysis of the recurrence function which provides precise information on the structure of such a word. With each Sturmian word of slope α, we associate particular sequences of factor lengths which have a given “position” with respect to the sequence of continuants of α, we then let α to be uniformly drawn inside the unit interval [0, 1]. This probabilistic model is well-adapted to better understand the role of the position in the recurrence properties.

## 1 Introduction

The recurrence function measures the “complexity” of an inﬁnite word and describes the possible occurrences of ﬁnite factors inside it together with the maximal gaps between successive occurrences. This recurrence function is thus widely studied, notably in the case of Sturmian words (see [3,9]) which are in a precise sense the simplest inﬁnite words which are not eventually periodic (see e.g. [8]). With each Sturmian word is associated an irrational number α, and many of its characteristics depend on the continued fraction expansion of α. This is in particular the case for the recurrence function n  → Rα(n), where the integer Rα(n) is the length of the smallest “window” which is needed for discovering the set Lα(n) of all the ﬁnite factors of length n inside α. As this set Lα(n) is widely used in many applications of Sturmian words (for instance quasicrystals, or digital geometry), the function n  → Rα(n) thus intervenes very often as a pre-computation cost, and it is important to better understand this function “on average”, when the real α is randomly chosen in the unit interval. Most of the classical studies on the recurrence function deal with a ﬁxed α, and the usual focus is put on extremal behaviours of the recurrence function. Here, we adopt a “dual” approach which is probabilistic: with each α, we associate particular sequences of indices n (i.e., factor lengths), which have a given “position” with respect to the sequence of continuants (qk(α))k, we then let α be uniformly drawn inside the unit interval, and we perform a probabilistic study to better understand the role of the position in the recurrence function. The expression of the recurrence function is recalled in Section 2. Our viewpoint and our main results are given in Section 3. Proofs are provided in Section 4.

## 2 The recurrence function of Sturmian words

Notation. In the sequel ϕ = (√5 − 1)/2 = 0.6180339... stands for the inverse of the golden ratio, and for two integers a,b, the set of integers n that satisfy a ≤ n ≤ b is denoted by [[a,b]] := [a,b] ∩ N.

We consider a ﬁnite set A of symbols, called alphabet. Let u = (un)n∈N be an inﬁnite word in AN. A ﬁnite word w of length n is a factor of u if there exists an index m for which w = um ...um+n−1. Let Lu(n) stand for the set of factors of length n of u. Two functions describe the set Lu(n) inside the word u, namely the complexity and the recurrence function. The (factor) complexity function of the inﬁnite word u is deﬁned as the sequence n  → pu(n) := |Lu(n)|. The eventually periodic words are the simplest ones, in terms of the complexity function, and satisfy pu(n) ≤ n for some n. The simplest words that are not eventually periodic satisfy the equality pu(n) = n+1 for each n ≥ 0. Such words do exist, they are called Sturmian words. Moreover, Morse and Hedlund provided a powerful arithmetic description of Sturmian words (see also [8] for more on Sturmian words).

- Proposition 1. [Morse and Hedlund][9] Associate with a pair (α,β) ∈ [0,1]2 the two inﬁnite words S(α,β) and S(α,β) whose n-th symbols are respectively


un = α(n + 1) + β − αn + β , un = α(n + 1) + β − αn + β . Then a word u ∈ {0,1}N is Sturmian if and only if it equals S(α,β) or S(α,β) for a pair (α,β) formed with an irrational α ∈]0,1[ and a real β ∈ [0,1[.

It is also important to study where ﬁnite factors occur inside the inﬁnite word u. An inﬁnite word u ∈ AN is uniformly recurrent if every factor of u appears inﬁnitely often and with bounded gaps. More precisely, denote by wu(q,n) the minimal number of symbols uk with k ≥ q which have to be inspected for discovering the whole set Lu(n) from the index q. Then,the integer wu(q,n) is a sort of “waiting time”. Then u is uniformly recurrent if each set {wu(q,n); q ∈ N} is bounded, and the recurrence function n  → Ru(n) is deﬁned as

Ru(n) := max{wu(q,n); q ∈ N}. We then recover the usual deﬁnition: Any factor of length Ru(n) of u contains all the factors of length n of u, and the length Ru(n) is the smallest integer which satisﬁes this property. The inequality Ru(n) ≥ pu(n) + n − 1 thus holds. Any Sturmian word is uniformly recurrent. Its recurrence function only depends on the slope α and is thus denoted by n  → Rα(n). Moreover, it only depends on α via its continuants. We now recall this notion which plays a central role in the paper. Consider the continued fraction expansion of the irrational α

1 m1 +

α =

= [m1,m2,...,mk,...].

1

1 mk +

... +

1 ...

The positive integers mk are called the partial quotients. The truncated expansion [m1,...,mk] at depth k deﬁnes a rational, and the continuant qk(α) is the denominator of this rational. The continuant sequence satisﬁes q−1 = 0,q0 = 1 and for any k ≥ 1 the recurrence qk = mkqk−1 + qk−2 for all k. The following result due to Morse and Hedlund relates the recurrence function Rα(n) and the sequence k  → qk(α).

- Proposition 2. [Morse and Hedlund] [9] For any Sturmian word of slope α, the recurrence function n  → Rα(n) is piecewise aﬃne and satisﬁes

Rα(n) = n − 1 + qk(α) + qk−1(α), for any n ∈ [[qk−1(α),qk(α) − 1]].

2 4 6 8 10 12

0 n

5

10

15

20

25

30

- R (n)


q0 1 q1 2 q2 3 q3 5 q4 8 q5 13 5 10 15

0 n

10

20

30

40

R (n)

q0 1 q1 2 q2 3 q3 8 q4 11 q5 19

- Fig. 1. Two instances of recurrence functions n  → Rα(n) associated with α = ϕ2 (left) and α = 1/e (right), with ϕ = (√5 − 1)/2 being the inverse of the golden ratio.


It is thus natural to study the quotient S(α,n) := (Rα(n)+1)/n. When n belongs to the interval [[qk−1(α),qk(α)−1]], this quotient depends itself on two quotients: the quotient xk(α) := qk−1(α)/qk(α), and the quotient yk(α) := n/qk(α), and

S(α,n) :=

Rα(n) + 1 n

= 1 +

1 + xk(α) yk(α)

. (1) As yk(α) belongs to the interval [xk(α),1], the following bounds hold

2 + xk(α) ≤

Rα(n) + 1 n ≤ 2 +

1 xk(α)

(2)

(the lower bound holds for n close to qk(α) whereas the upper bound is attained for n = qk−1(α)). The ratio xk(α) belongs to ]0,1], and the Borel-Bernstein Theorem (see e.g. [6]) proves that liminfk→∞ xk(α) = 0 for almost any irrational α. More precisely:

- Proposition 3. (i) For any irrational real α, one has


Rα(n) n ≤ 3. (ii) [Morse and Hedlund] [9] For almost any irrational α, one has

liminf

n→∞

Rα(n) nlog n

Rα(n) n(log n)1+ε

= +∞, and limsup

limsup

= 0 for ε &gt; 0.

n→∞

n→∞

## 3 Probabilistic model and main results

The two extreme bounds in Eq.(2) may be very diﬀerent, notably when xk(α) is small. We wish to study the behaviour of the ratio S(α,n) when n is any integer in [[qk−1(α),qk(α) − 1]]. Eq.(1) shows the role of the quotient n/qk (called yk(α) there) and leads to the notion of position.

### 3.1 Position.

We consider a ﬁxed sequence (µk)k with values in [0,1[, and for each α ∈ I := [0,1], and each k ∈ N, we consider the real number at (barycentric) position µk inside the interval [[qk−1(α),qk(α) − 1]], namely

n k µk (α) := qk−1(α) + µk(qk(α) − qk−1(α)), together with its integer part (which belongs to [[qk−1(α),qk(α) − 1]]),

n k µk (α) = n k µk (α) = qk−1(α) + µk(qk(α) − qk−1(α)) .

The subsequence (n k µk (α))k is the subsequence associated with the positions µk. We are interested in the subsequence of n  → S(α,n) associated with the subse-

quence {n k µk (α), k ∈ N}, and we then let S k µk (α) := S(α,n k µk (α)), namely

qk−1(α) + qk(α) n k µk (α)

qk−1(α) + qk(α) qk−1(α) + µk(qk(α) − qk−1(α)

S k µk (α) = 1 +

= 1 +

. (3)

If we drop the integer part in the expression of S k µk , we deal with the sequence

- S k µk (α) := S(α, n k µk (α)), namely,


qk−1(α) + qk(α) n k µk (α)

S k µk (α) = 1 +

qk−1(α) + qk(α) qk−1(α) + µk(qk(α) − qk−1(α))

= 1 +

, (4)

which is expressed with the two sequences (xk(α))k and (µk) as

1 + x x + µ(1 − x)

S k µk (α) = fµ

(xk(α)) with fµ(x) := 1 +

. (5)

k

The study of the function fµ provides a precise knowledge on the sequence S k µk (α), that may be “tranfered” to the sequence S k µk (α) since the two sequences are “close enough”. The following result provides such a ﬁrst instance of this strategy:

- Proposition 4. Consider a sequence (µk)k with µk ∈ [0,1], and let α ∈ [0,1]\Q.


- (i) Denote by mk the k-th partial quotient of α. Then, xk(α) ≤ 1/(mk + 1) and


mk + 2 µkmk + 1

mk + 2 µkmk + 1

,3 or S k µk (α) ∈ 3,1 +

S k µk (α) ∈ 1 +

depending whether µk ∈ [1/2,1] or µk ∈ [0,1/2].

- (ii) The sequence S k µk (α) is bounded if α has bounded partial quotients or if the sequence (µk) admits a strictly positive lower bound.


Proof. The map fµ : [0,1] → R is strictly decreasing when µ ∈]0,1/2[, and strictly increasing when µ ∈]1/2,1[. This is the constant function equal to 3 when µ = 1/2. For any a ∈]0,1[, the image fµ([a,1]) is the interval with endpoints 3 and fµ(a). This proves Assertion (i). With the two inequalities

n k µ ≥ n k µ ≥ qk−1 ≥ ϕ1−k, 0 ≤ n k µ − n k µ ≤ 1, we obtain the inequality

qk + qk−1 n k µ · n k µ

0 ≤ S k µ − S k µ =

( n k µ − n k µ ) ≤

and we apply (i).

1 qk−1

qk + qk−1 n k µ

≤ ϕk−1 S k µ , (6)

### 3.2 Probabilistic model

Let us describe now our probabilistic model. We choose a sequence (µk)k of positions that will be ﬁxed. This deﬁnes, for each real α, a sequence of indices

nk := n k µk , and then a sequence of real numbers k  → S k µk (α). When the real α is random, and uniformly drawn in the unit interval I = [0,1], the sequence

k  → S k µk becomes a sequence of random variables, and we study the mean value and the distribution of the sequence k  → S k µk for k → ∞. For any position, the index n k µk belongs to the interval [[qk−1,qk − 1]]. Then, as the expectations for α ∈ [0,1] of the two extreme sequences k  → log qk−1(α), k  → log qk(α) satisfy the same estimates (see [7]), it is also the case for the expectation for α ∈ [0,1] of the sequence k  → log n k µk (α). It thus satisﬁes

π2 12log 2

E[log n k µk ] =

k + O(1), (7)

and it is of linear growth with respect to k.

### 3.3 Results for a constant position µ

We ﬁrst consider the case where the sequence (µk)k is a constant sequence that takes a ﬁxed value µ, and we study the expectation and the distribution of the

sequence k  → S k µ of random variables, when k → ∞, as a function of the position µ. Theorem 1 below shows that there are two main cases:

- (a) the case when µ = 0; here, the expectations are inﬁnite, but the functions k  → S k 0 admit a limit density;
- (b) the case when µ = 0; here, both the expectations and the densities have a ﬁnite limit; the case µ = 1/2 is particular, as the limit density is a Dirac measure, concentrated at the value 3.


For indices n associated with parameters µ satisfying µ ≥ µ0 &gt; 0, we exhibit a behaviour for the sequence n  → Rα(n) which is thus “linear on average”; the “log n” behaviour of Proposition 3 does not occur in this case.

- Theorem 1. [Fixed position µ] Let ϕ = (√5 − 1)/2 &lt; 1. The following holds for the random variables S k µ .


- (i) [Expectations] For each µ ∈]0,1], their expected values E[S k µ ] satisfy

E[S k µ ] = 1 +

1 log 2

|log µ| 1 − µ

+ O

ϕ2k µ

+ O ϕk |log µ| 1 − µ

, (8) with the constants in the O–term being uniform with respect to µ and k.

- (ii) [Limit density] For each µ ∈ [0,1] with µ = 1/2, they admit a limit density s µ equal to


1 log 2

1 (x − 1)|x(1 − µ) + µ − 2|

s µ (x) =

### 1I

µ

where Iµ is the real interval with endpoints 3 and 1 + 1/µ. More precisely, for any b ∈ Iµ, one has

b

1 b

P S k µ ≤ b =

s µ (x) dx +

O ϕk ,

0

(x), (9)

where the constant of the O–term is uniform with respect to b and k. It is also uniform with respect to µ when µ satisﬁes |µ−1/2| ≥ µ0 for any µ0 &gt; 0.

lim k S k µ

5

4.5

4

3.5

3

2.5

µ

0 0.2 0.4 0.6 0.8 1

- Fig. 2. On the left, the graph of limk→∞ E[S k µ ] as a function of µ. On the right, the graph of the density s 0 .
- 3.4 Results when the sequence µk → 0


We now focus on the diﬃcult case, when the sequence (µk)k is no longer constant, and we consider a sequence (µk)k of positions which tends to 0. We ﬁrst consider in Theorem 2 below sequences (µk)k which tend exponentially fast to 0, and we observe that the expectations are of order k. We then consider general sequences (µk)k which tend to 0, and we show that the associated random variables admit a limit density, with a speed of convergence which depends on the sequence (µk)k.

- Theorem 2. [Sequence µk → 0] The following holds for the random variables S k µ associated with a sequence µk → 0.


- (i) [Expectations] Consider the sequence µk = τk, with τ ∈ [ϕ2,1[. Then

E[S τ

k

k ] = k|log τ|

log 2

+ O(1), (10)

where the constant hidden in the O–term is uniform with respect to τ and k. For any α, and for each τ ∈ [ϕ2,1[, there exists an increasing subsequence N(α,τ) of indices n for which

E

Rα(n) n −

12|log τ| π2

log n = O(1) (n → ∞). (11)

For any τ &lt; 1, if µk is drawn uniformly in [0,1], the conditional expectation with respect to the event [µk ≥ τk] satisﬁes

lim

k→∞

E S k µk [µk ≥ τk] = 1 +

π2 6log 2

.

- (ii) [Limit density] For any sequence µk → 0, the random variables S k µk admit as limit density the density s 0 equal to


1 log 2

1 (x − 1)(x − 2)

s 0 (x) =

1[3,∞](x).

More precisely, for any b ≥ 3, the probability P[S k µk ≥ b] satisﬁes

- b − 1

- b − 2


1 b

1 log 2

P[S k µk ≥ b] =

O ϕk ,

log

+ O(µk) +

where the constants hidden in the O–term are uniform to respect to b and k. If now the sequences (bk)k and (µk)k satisfy the following three conditions (bk → ∞, µk → 0 with bkµk → 0), then

1 log 2

bk · P S k µk ≥ bk =

lim

.

k→∞

Remark 1. The estimate (7) together with (10) yields (11). We have then exhibited a log n behaviour “on average” for the ratio Rα(n)/n for (an inﬁnity of) particular subsequences n (which depend on α). On the contrary, when the position is not too small, the ratio Rα(n)/n remains bounded (on average).

## 4 Strategy for the proofs.

We begin with Theorem 1 which deals with a ﬁxed position µ. There are three main steps in the proof of Theorem 1.

- (i) We drop the integer part in the expression of S k µ and deal with the sequence

S k µ (α) that can be written as fµ(xk(α)) (see (5))). This is an instance of a smooth sequence (as deﬁned in Section 4.1 below). We express its mean value

and its distribution with the k-th iterate of the Perron Frobenius operator H.

- (ii) With the spectral properties of the operator H (described in Section 4.2), when acting on the Banach space BV (I) of the functions of bounded variation on the unit interval I, we obtain the asymptotics of the expectations and the expression of the limit distribution, always for the sequence S k µ .
- (iii) We return to the initial sequence S k µ with the following estimates


ϕk b

E[S k µ ] = E[ S k µ ] 1 + O(ϕk) , P[S k µ ≤ b]−P[ S k µ ≤ b] = O

, (12) which are reﬁnements of Eq.(6) and will be proven in an extended version.

Since the probabilistic estimates obtained in Theorem 1 are uniform with respect to µ and k, we may extend them to the case where µ depends on k, and we may study the interesting case where the sequence (µk)k tends to 0 for k → ∞. We then obtain the results of Theorem 2.

Remark 2. There are two error terms in the asymptotic estimates (8) of the expectations. The ﬁrst one comes from the spectral gap of the Perron-Frobenius operator and the second one arises when one takes into account integer parts in

the deﬁnition of S k µ .

### 4.1 Smooth sequences

The sequence S k µ provides an instance of a smooth sequence, deﬁned as follows: Deﬁnition 1. A sequence of random variables (Tk) deﬁned on the unit interval I = [0,1] is a smooth sequence if there exists a function f ∈ BV (I) for which

qk−1(α) qk(α)

for all α ∈ I.

Tk(α) = f(xk(α)) with xk(α) =

Here, we deal with the function fµ deﬁned in (5), whose inverse map gµ is gµ : fµ(I)  → [0,1], gµ(x) = −1 − µ + µx 2 − µ − x(1 − µ)

.

For µ ∈]0,1[, the function fµ is integrable on I, and its L1–norm satisﬁes

1 − 2µ (1 − µ)2|log µ|, f1 L1 = 5/2.

1 1 − µ

fµ L1 = 1 +

+

Moreover, always for µ ∈]0,1[, the function fµ is monotonic and thus of bounded variation, with a total variation equal to (1/µ)|1−2µ|, hence fµ BV = O(1/µ). Remark that f0 does not belong to BV (I).

We now recall some basic facts on the underlying dynamical system, together with the Perron-Frobenius operator, that will be useful in the sequel.

### 4.2 The dynamical system and the Perron-Frobenius operator

The underlying dynamical system. We consider the dynamical system (I,V ) associated with the unit interval I and the Gauss map V , deﬁned by

1 x −

1 x

1 x

V (x) =

=

for x = 0, V (0) = 0.

The map V builds the continued fraction expansion of α, via the function m(α) := 1/α , as

α = [m1,m2,...,mk,...] with mk+1(α) = m(V k(α)) for all k ≥ 0. The inverse branches of V belong to the set

1 m + x

H := hm : x  →

; m ≥ 1 ,

and the inverse branches of V k belong to the set Hk = {hm

1 ◦ hm

2 ◦ ... ◦ hm

: m1,...,mk ≥ 1} . For a k-uple m = (m1,m2,...,mk), let hm := hm

k

1 ◦ hm

2 ◦ ... ◦ hm

. The linear fractional transformation hm is expressed with two sequences of continuants (pk)k,(qk)k under the form

k

1 ◦ hm

2 ◦ ... ◦ hm

hm(x) = hm

k

1 m1 +

=

(x) =

1

1 mk + x

... +

pk−1 x + pk qk−1 x + qk

.

Remark that the continuants qk,pk which are just deﬁned only depend on the k-uple m = (m1,m2,...,mk). However, there is no conﬂict with our previous deﬁnition of the sequence qk(α) given in Section 2, since, for any α which belongs to the interval hm(I), the equality qk(α) = qk(m) holds.

The mirror property (described for instance in [1]) relates the coeﬃcients of h = hm

1 ◦ hm

2 ◦ ... ◦ hm

k ◦ hm

k−1 ◦ ... ◦ hm

and those of its mirror h := hm

:

1

k

pk−1y + qk−1 pky + qk

pk−1y + pk qk−1y + qk

=⇒ h(y) =

.

h(y) =

Perron-Frobenius operator. When the unit interval is endowed with a density f, after one iteration of V , it is endowed with the density

|h (x)| · f ◦ h(x),

H[f](x) :=

h∈H

and after k iterations of V , with the density

Hk[f](x) =

|h (x)| · f ◦ h(x).

h∈Hk

The operator H is called the Perron Frobenius operator.

Now, at x = 0, the two maps h and h satisfy |h (0)| = | h (0)| = 1/qk2, and the equality qk−1/qk = h(0) holds. With this remark, the k-th iterate Hk generates the continuants qk,

1 qk2

Hk[f](0) =

f

h∈Hk

pk qk

1 qk2

f

=

h∈Hk

qk−1 qk

. (13)

We now summarize some classical spectral properties of the operator H (see e.g. [6] or [2]). When acting on the Banach space BV (I) of functions of bounded variation, the operator H admits a unique dominant eigenvalue λ = 1, with an eigenfunction proportional to ψ(x) = 1/(1 + x), and it has a subdominant spectral radius equal to ϕ2. Moreover, the adjoint H∗ has an eigenmeasure proportional to the Lebesgue measure. Then, for any g ∈ BV (I), the iterate Hk[g] decomposes as

Hk[g](x) =

1 1 + x ·

1 log 2

g(x)dx + O(ϕ2k) g BV . (14)

I

### 4.3 Smooth random variables and Perron-Frobenius operator

- We now perform Step (i) in the proof of Theorem 1. The following lemma (inspired by [5]) expresses the expectation and distribution of smooth sequences in terms of the Perron-Frobenius operator H.


- Lemma 1. Assume that (Tk) is a smooth sequence associated with the function f. Then, the expected value E[Tk] and the distribution of the random variable (Tk) are both expressed with the k-th iterate of the Perron-Frobenius operator H:


1 1 + x

E[Tk] = Hk f(x) ·

1 1 + x

(0), P[Tk ∈ J] = Hk 1J ◦ f(x) ·

(0),

where J is a subinterval of I.

Proof. For each index k, consider the family of linear fractional transformations h ∈ Hk. The intervals h(I) form a partition of the interval I, and the length of the interval h(I) is expressed as a function of the continuants qk, as

  .

  

1 qk2

1 qk(qk + qk−1)

1 1 +

|h(I)| =

=

qk−1 qk

Moreover Tk(α) is constant on the interval h(I), and equal to f(qk−1/qk). Finally

qk−1 qk

1 1 + x

1 qk2

E[Tk] :=

Tk(α)dα =

with (x) =

f(x).

I

h∈Hk

With Relation (13), the last expression is exactly Hk[ ](0). We now consider, for any J ⊂ R, the probability P[Tk ∈ J] = E[1J ◦ Tk]. Using the same transforms as above (now applied to the function 1J ◦ f(x)) yields

1 1 + x

P[Tk ∈ J] = Hk 1J ◦ f(x) ·

(0).

### 4.4 Asymptotic study of smooth variables

- We now perform Step (ii) in the proof of Theorem 1. Since the probabilistic


characteristics of the random variable Tk are expressed with the k-th iterate of the Perron Frobenius operator H, their asymptotics will be related to the dominant spectral properties of this operator when it acts on the Banach space BV (I) of the functions of bounded variation on the unit interval, and we use the decomposition (14).

- Lemma 2. The following asymptotics hold, for any smooth sequence (Tk) relative to a function f ∈ BV (I):

E[Tk] =

1 log 2 I

f(x) ·

1 1 + x

dx + O(ϕ2k f BV ),

P[Tk ∈ J] =

1 log 2 I

1J ◦ f(x) ·

1 1 + x

dx + O(ϕ2k),

where J is a subinterval of I. If moreover the function f is of class C1 and monotonic, with an inverse function g, the random variable Tk admits a limit density; for any interval [a,b] ⊂ f(I), one has

P[Tk ∈ [a,b]] =

1 log 2

b

a

|g (u)| 1 + g(u)

du + O(ϕ2k) =

1 log 2

log

- 1 + g(a)

- 1 + g(b)


+ O(ϕ2k).

Proof. This is just an easy application of the decomposition (14). For the distribution, the norm 1J ◦ f · ψ BV admits an upper bound which neither depend on the function f nor on the interval J.

The previous lemma entails the following asymptotics for the probabilistic characteristics of the sequence S k µ . Recall that the density s µ is deﬁned in (9).

- Lemma 3. For µ ∈]0,1], the two following asymptotic estimates, namely


ϕ2k µ

|log µ| 1 − µ

1 log 2

, P S k µ ∈ J =

E[ S k µ ] = 1+

s µ (x)dx+O(ϕ2k).

+O

J

The second estimate also holds for µ = 0. Proof. This is just the application of the previous lemma for f := fµ. The function fµ belongs to BV (I) for µ &gt; 0, with norm fµ BV = O(1/µ).

This ends Step (ii) of the proof of Theorem 1. The estimates (12) needed in Step (iii) will be proven in the extended version, together with some hints for Theorem 2.

## 5 Conclusion

With a Sturmian word of slope α, and a sequence (µk), we have associated a sequence of indices nk (lengths of factors) deﬁned by their barycentric position µk inside [[qk−1(α),qk(α) − 1]]. We then have elucidated the role played by the position in the behaviour of the recurrence of a random Sturmian word. We plan to extend our probabilistic study in three directions, and consider three probabilistic models. The ﬁrst two models were already dealt with in [4] for the study of Kronecker sequences, and the last one has been considered in [11].

Reals with bounded partial quotients. This type of slope α gives rise to Sturmian words whose recurrence function is proven to be linear (see Lemma 4). For a bound M, we restrict α to the set R[M] of numbers whose partial quotients are at most M, endowed with the Hausdorﬀ measure, and we wish to observe the transition when M → ∞.

Rational numbers. This type of slope α gives rise to periodic words, and occurs for Christoﬀel words. For a bound N, we restrict α to the set Q[N] of rationals with denominator at most N, endowed with the uniform distribution, and we wish to observe the transition when N → ∞. This will explain how a periodic word “becomes” Sturmian.

Quadratic irrationals. This type of slope α occurs for substitutive Sturmian words. There is a natural notion of size associated with such numbers α, closely related to the period of their continued fraction expansion, and we wish to observe the transition when the size tends to ∞.

## References

- 1. B. Adamczewski and J.-P. Allouche, Reversals and palindromes in continued fractions, heoret. Comput. Sci. 380 (2007), 220–237.
- 2. J. Bourdon, B. Daireaux and B. Valle´e, Dynamical analysis of α-Euclidean Algorithms, Journal of Algorithms 44 (2002), 246–285.
- 3. J. Cassaigne, Limit values of the recurrent quotient of Sturmian sequences, Theoret. Comput. Sci. 218 (1999), 3–12.
- 4. E. Cesaratto and B. Vall´ee, Pseudo-randomness of a random Kronecker sequence. An instance of dynamical analysis, to appear as a chapter in the book Combinatorics, Words and Symbolic Dynamics, (ed : Vale´rie Berth´e and Michel Rigo).
- 5. P. Flajolet and B. Vall´ee, Continued fraction algorithms, functional operators, and structure constants, Theoret. Comput. Sci. 94 (1998), 1–34.
- 6. M. Iosifescu and C. Kraaikamp, Metrical Theory of Continued Fractions, Collection Mathematics and Its Applications, Vol 547, Kluwer Academic Press, 2002.
- 7. P. Le´vy, Sur le d´eveloppement en fraction continue d’un nombre choisi au hasard, Compositio Mathematica 3 (1936), 286–303.
- 8. Lothaire, M., Algebraic Combinatorics on Words, vol. 90, Encyclopedia of Mathematics and Its Applications. Cambridge University Press, 2002.
- 9. M. Morse and G. Hedlund, Symbolics dynamics II. Sturmian trajectories, American Journal of Mathematics 62 (1940), 1–42.
- 10. B. Vall´ee, Dynamique des fractions continues a` contraintes pe´riodiques, Journal of Number Theory 72 (1998), no. 2, 183–235.


##### 11. B. Vall´ee, Dynamique des fractions continues a` contraintes pe´riodiques, Journal of Number Theory 72 (1998), no. 2, 183–235.

