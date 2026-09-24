arXiv:1103.0567v1 [math.NT] 2 Mar 2011

DISTRIBUTION OF ELEMENTS OF COSETS OF SMALL SUBGROUPS AND APPLICATIONS

JEAN BOURGAIN, SERGEI KONYAGIN, AND IGOR SHPARLINSKI

Abstract. We obtain a series of estimates on the number of small integers and small order Farey fractions which belong to a given coset of a subgroup of order t of the group of units of the residue ring modulo a prime p, in the case when t is small compared to p. We give two applications of these results: to the simultaneous distribution of two high degree monomials xk

and xk

modulo p and to a question of J. Holden and P. Moree on ﬁxed points of the discrete logarithm.

2

1

1. Introduction

- 1.1. Estimates for the number of elements of small height in a coset of a small subgroup. We ﬁx a prime number p &gt; 2. By Fp we denote the ﬁeld of residues modulo p. For any element x ∈ Fp we deﬁne its integer height


|x| = min{|a| : a ∈ Z, a ≡ x (mod p)} and its rational height

x = min{max(|a|, b) : a ∈ Z, b ∈ N, a ≡ bx (mod p)}. Note that by pigeonhole principle,

√p.

|x| ≤ p/2, x ≤

Moreover, if x ≤ p/2 then the numbers a ∈ Z, b ∈ N with |a| ≤ x , b ≤ x , a ≡ bx (mod p) are uniquely deﬁned. Also, the rational

height is deﬁned for a rational number x as x = min{max(|a|, b) : a ∈ Z, b ∈ N, x = a/b}.

As usual, we use F∗p = Fp \ {0} to denote the multiplicative group of Fp.

Date: May 21, 2018. 2000 Mathematics Subject Classiﬁcation. Primary 11A15; Secondary 11L07,

11N25.

Key words and phrases. congruence, multiplicative group of residues, smooth number, discrete logarithm.

1

If t | p − 1 then there is a unique multiplicative subgroup G ⊆ F∗p. For a ∈ Fp we denote

aG = {ag : g ∈ G}. Our aim is to estimate the cardinality of the sets

- U(k, t, a) = {x : x ∈ aG, |x| ≤ k},
- V (k, t, a) = {x : x ∈ aG, x ≤ k}.


These quantities are important for estimates of exponential sums in Fp and for analysis of distribution of cosets of G in Fp. Estimates for

- #U(k, t, a) and for #V (k, t, a) have been obtained in [17] and [5] where the case of “large” t and k, that is, for log k ≍ log t ≍ log p (where A ≍ B means that A = O(B) and B = O(A)) has been studied. In this paper our main interest is related to the case of small G (log t = o(log p); in particular, log t ≍ log log p). It is proved in [3] that in a very general situation with rather small t and rather large k we have #U(k, t, a) = o(t). For smaller k (say, k ≤ p0.1) the problem is easier. In this paper we prove some explicit estimates of #U(k, t, a) and for #V (k, t, a) for such k and small G and apply these results to


the problem of simultaneous distribution of two powers in Fp (see [1]). If both parameters t and k are very small we establish some upper bounds for #U(k, t, a) and for #V (k, t, a), usually much better than the trivial estimates

#U(k, t, a) ≤ min{2k, t} and #V (k, t, a) ≤ min{2k2, t}.

These results are applied to estimation of ﬁxed points of the discrete logarithms.

We also noted that in the case when k and t are of about the same size one can estimate #U(k, t, a) by using the results and techniques of [7], based on [4, Theorem 1.1] that gives an explicit version of the sum-product theorem and of [8] which is based on estimates of [9] on the number of divisors in a short interval of an integer n

To formulate our results, we need some notation. Let x, y &gt; 0. A positive integer n is called y-smooth if it is composed

of prime numbers up to y. The Ψ(x, y) function is deﬁned as the number of y-smooth positive integers that are up to x.

As usual, we use (a, b) to denote the greatest common divisor of integers a and b (with a2 + b2 &gt; 0).

Finally, we also use pk to denote the kth prime.

We ﬁx a prime number p &gt; 2. For any positive integer 1 &lt; k &lt; p/2 we deﬁne the quantity

- (1.1) r0(k) =

log(p/2) log k

Furthermore, let t ∈ N be another parameter, then we deﬁne

- (1.2) s0(k, t) = max s :


r0(k) + s s ≤ t .

We observe that r0(k) decreases and s0(k, t) increases as k and t increase.

- Theorem 1. For any a ∈ F∗p we have #{|x| : x ∈ U(k, t, a)} ≤ Ψ(k, ps+1)

where s = s0(k, t).

- Theorem 2. Let a ∈ F∗p and x0 ∈ U(k, t, a) #{|x| : x ∈ U(k, t, a), (x, x0) = 1} ≤ Ψ(k, ps)


- where s = s0(k, t).


If the coset is G itself then we can take x0 = 1. Thus, we have the following estimate for the number of small elements in a subgroup. Corollary 3. We have

#{|x| : x ∈ U(k, t, 1)} ≤ Ψ(k, ps)

- where s = s0(k, t).


- Remark 1. If we are interested in counting the number of x such that x ∈ U(k, t, a) and 1 ≤ x ≤ k then sometimes it is possible to estimate this number slightly better than in Theorem 1 by replacing r0(k) in the deﬁnition of s0(k, t) with


log p log k

r0(k) =

. A similar improvement can be made for Theorem 2 as well.

To study elements of small rational height in cosets of subgroups, we also deﬁne

log(p/2) 2 log k

r1(k) = ⌊r0(k)/2⌋ =

.

If r1(k) ≥ 1 (that is, k ≤ (p/2)1/2) we also deﬁne s1(k, t) = max s :

r1(k) + s s ≤ t .

Next, we denote for s ∈ N

Φ(˜ k, s) =

s

i=0

s i

Ψ(k, pi)Ψ(k, ps−i).

Also, we consider that Φ(˜ k, 0) = 1.

- Theorem 4. For any a ∈ F∗p we have #{|x| : x ∈ V (k, t, a)} ≤ Φ(˜ k, s + 1)

where s = s1(k, t).

- Theorem 5. We have #{|x| : x ∈ V (k, t, 1)} ≤ Φ(˜ k, s)

where s = s1(k, t).

Theorems 1–5 can be useful only for very small k. For example, if k ≫ pδ with a ﬁxed δ &gt; 0 then the estimates given by these theorems are trivial. However, using ideas of their proofs we can estimate #V (k, t, a) non-trivially for very small subgroups G and and not too small k. In particular, if δ ∈ (0, 1/10) is ﬁxed and k ≍ pδ then the following theorem is nontrivial for a certain range of t. Denote

r2(k) =

log(p/2) 8 log k −

1 4

.

- Theorem 6. Let s ∈ N. For any a ∈ F∗p we have

#V (k, t, a) ≤ max 2Φ(˜ k2, s − 1),

- r + s
- s


−1

t

where r = r2(k). We also have:

- Theorem 7. Let s ∈ N. We have


−1

- r + s
- s


#V (k, t, 1) ≤ max 2Φ(˜ k, s − 1),

t

where r = r2(k).

We do not prove analogs of Theorem 6 and 7 for integer heights. However, notice that some estimates for #U(k, t, a) can be deduced using the trivial inequality #U(k, t, a) ≤ #V (k, t, a).

- 1.2. On solutions of systems of congruences. A general problem


is to estimate , for given r, ai, ki, li (i = 1, . . ., r), the number of solutions of a system of congruences

- (1.3) aixk

i

≡ li + yi (mod p) in the box

- (1.4) (x, y1, . . ., yr) ∈ Fp∗ ×

r

i=1

[1, Ni]. For integers 1 ≤ k1 &lt; . . . &lt; kr &lt; p − 1 which satisfy the conditions

- (1.5) (ki, p − 1) &lt; p1−ε, 1 ≤ i ≤ r, and
- (1.6) (ki − kj, p − 1) &lt; p1−ε, 1 ≤ j &lt; i ≤ r, J. Bourgain [2] has established the following result.


Lemma 8. Given r ∈ N and ε &gt; 0, there is δ &gt; 0 depending only on r and ε, such that for a suﬃciently large prime p and 1 ≤ k1 &lt; . . . &lt; kr &lt; p − 1 satisfying (1.5) and (1.6), for (a1, . . ., ar) ∈ Fpr \ {0} the bound holds

max

(a1,...,ar)∈Fpr\{0}

exp

x∈Fp

2πi p

a1xk

1

+ . . . + arxk

r

&lt; p1−δ.

- Remark 2. The condition (1.6) is essential, as for instance the example


- x − x(p+1)/2 shows.


Using standard arguments, one can deduce from Lemma 8 the following.

Corollary 9. Given r ∈ N and ε &gt; 0, there are δ &gt; 0 and C, depending only on r and ε, with the following property. If p &gt; C is a prime and 1 ≤ k1 &lt; . . . &lt; kr &lt; p−1 satisfy (1.5) and (1.6) then for (a1, . . ., ar) ∈ Fpr \ {0}, l1, . . ., lr ∈ Fp, and N1, . . ., Nr ∈ N, N1, . . ., Nr ≤ p, the number N of solutions of the system of congruences (1.3) satisﬁes the inequalities

|N − N1 · · ·Nr/pr−1| &lt; p1−δ. In particular, we have nontrivial solutions if

N1 . . .Nr &gt; pr−δ.

In [1, Theorem 17] the existence of solutions is proved under weaker restrictions on diﬀerences ki − kj, namely

p B

(ki − kj, p − 1) &lt;

(1 ≤ j &lt; i ≤ r)

instead of (1.6), where B depends only on r and ε, which however are not enough for getting an upper estimate on the number of solutions of the same order N1 · · ·Nr/pr−1.

Furthermore, the estimates for the number of solutions of two congruences are given in [1, Theorem 19] in a more precise form under the conditions

- (1.7) (ki, p−1) &lt; p1−ε (i = 1, 2) and (k1−k2, p−1) &lt;

p − 1 2

. More precisely, for

- (1.8) a1, a2 ∈ F∗p, l1, l2 ∈ Fp, N1, N2 ∈ N, we deﬁne

I =

x ∈ F∗p : ∃(n1, n2) ∈ [1, N1] × [1, N2], ajxk

j

≡ lj + nj (mod p) (j = 1, 2)

.

Then by [1, Theorem 19], for every ε &gt; 0 there is η &gt; 0, such that the following holds. If k1, k2 satisfy (1.7) then for 1 ≤ N1, N2 ≤ p and any δ ∈ (0, η) we have

- (1.9) #I ≥

N1N2 p − Cp1−δ 1 − max

2(k1 − k2, p − 1) p − 1

, 5δ , where C &gt; 0 is an absolute constant.

- Remark 3. The estimate is nontrivial if δ &lt; 1/5 and N1N2 &gt; Cp2−δ.


Thus, the bound (1.9) gives a nontrivial estimate for the number of

solutions under very weak assumptions on k1 − k2. If (k1 − k2, p −1) is essentially smaller than p then we can get a better lower estimate.

- Theorem 10. There exists an absolute constant C &gt; 0, and for every


ε &gt; 0 there is η &gt; 0, such that the following holds. If ∆ ∈ N, k1, k2, η, satisfy (1.7) as well as

1 ≤ N1, N2 ≤ p, ∆ ≤ pη, then

- (1.10) #I ≥


N1N2 p − Cp∆−1 1 − t−1 max

#V (∆, t, a) , where

a∈Fp∗

p − 1 (k1 − k2, p − 1)

t =

,

Using Theorem 10 and Theorem 6 one can estimate the number of solutions of a system of two congruences from below. We give some related examples.

- 1.3. Fixed points of the discrete logarithms. We consider some exponential congruences which are related to studying ﬁxed points of the discrete logarithms in ﬁnite ﬁelds, see [6, 10, 14, 15, 16, 21]. For a prime p we denote by F(p) the number of solutions of the congruence

- (1.11) gh ≡ h (mod p), 1 ≤ g, h ≤ p − 1,

with arbitrary integers g and h. J. Holden and P. Moree [16] have conjectured that

- (1.12) F(p) = (1 + o(1))p.

It has been shown in [5] that F(p) = p + O(p4/5+ε) for a set of primes of relative density 1.

It is noted in [5, Bound (33)] that F(p) ≤ (p − 1)τ(p − 1), where τ(n) is the number of divisors of n ∈ N. Therefore

- (1.13) F(p) ≤ p exp

(log 2 + o(1)) log p log log p

.

We note that in (1.13) and everywhere else in the paper, the argument of iterated logarithms is always assumed to be large enough so that the function is well-deﬁned.

Towards the conjecture (1.12), here we prove the following upper estimate for F(p).

- Theorem 11. We have F(p) = O(p).


We remark that though obtaining an asymptotic formula for F(p) seems to be diﬃcult, rather elementary arguments imply the lower bound

- (1.14) F(p) ≥ p + O(p3/4+o(1)).


It is likely that the arguments of [5] can be used to get a better remainder term in (1.14); we do not try to optimise it in this paper.

- 1.4. Notation. We recall that U = O(V ), U ≪ V and V ≫ U are all equivalent to the statement that the inequality |U| ≤ c V holds with some constant c &gt; 0. Sometimes we write U = Oλ(V ), U ≪λ V and V ≫λ U to emphasise that the implied constant may depend on a certain parameter λ. We also write U ≍ V if U ≪ V ≪ U.


2. Distribution of Elements of Cosets of Small Subgroups

- 2.1. Proof of Theorem 1. Take a maximal possible set


{x0, x1, . . ., xℓ} ⊆ Z of multiplicatively independent elements of U(k, t, a). We claim that

- (2.1) ℓ ≤ s. Indeed, let

Y = {xu

0

0 xu

1

1 . . .xu

ℓ

ℓ ∈ Z : u0, . . ., uℓ ≥ 0, u0 + . . . + uℓ = r}

- where r = r0(k). For any y ∈ Y the exponents u0, . . ., uℓ are uniquely deﬁned due to


multiplicative independence of x0, . . ., xℓ. Therefore,

- (2.2) #Y =


r + ℓ ℓ

.

Next, for any y ∈ Y we have |y| ≤ kr &lt; p/2. Thus, diﬀerent elements of y ∈ Z are diﬀerent as elements of Fp as well. Finally, Y ⊆ aℓ+1G. Hence, #Y ≤ t. Comparing this inequality with (2.2) and recalling the deﬁnition (1.2) of s0(k, t) we get (2.1).

Take the largest possible n so that pn ≤ k and deﬁne the matrix A = (αi,j)01≤≤ij≤≤ℓn of exponents in the prime number factoizations

n

pαji,j, 0 ≤ i ≤ ℓ.

|xi| =

j=1

By the choice of x0, . . ., xs, the matrix A is of full rank ℓ + 1 and for any element

n

pαjj ∈ U(k, t, a)

x = ±

j=1

the vector (α1, . . ., αn) is a linear combination of rows of the matrix A with rational coeﬃcients. We take a non-singular (ℓ + 1) × (ℓ + 1) submatrix B of A. Let the columns of B correspond to prime numbers q1 &lt; . . . &lt; qℓ+1.

For any x ∈ U(k, t, a) we deﬁne b(x) = (β1, . . ., βℓ+1) by qjβj | x and qjβj+1 ∤ x, 1 ≤ j ≤ ℓ + 1.

We denote the rows of B by bi = (βi,1, . . ., βi,ℓ+1), 0 ≤ i ≤ ℓ.

So,

B = (βi,j)10≤≤ji≤≤ℓℓ+1. We see that bi = b(xi).

We claim that diﬀerent elements |x| with x ∈ U(k, t, a) deﬁne diﬀerent vectors b(x). Indeed, the vector b(x) determines rational numbers u0, . . ., uℓ so that

ℓ

b(x) =

uibi. Then

i=0

ℓ

|xi|u

|x| =

i

i=0

is also uniquely determined by b(x). It suﬃces to estimate the number of possible vectors b(x) with x ∈

- U(k, t, a). We note that


s+1

pjβj(x) ≤

j=1

s+1

qjβj(x) ≤ |x| ≤ k

j=1

We now see that diﬀerent elements |x| with x ∈ U(k, t, a) deﬁne diﬀerent pℓ+1-smooth numbers, thus

#U(k, t, a) ≤ Ψ(k, pℓ+1). Using (2.1) completes the proof.

- 2.2. Proof of Theorem 2. Now we take a maximal possible set {x1, . . ., xℓ} ⊆ Z


- of multiplicatively independent elements of U(k, t, a) with (x0, xj) = 1 for j = 1, . . ., ℓ. The inequality (2.1) can be proved in a similar way. If


- y = xu


0 xu

1 . . .xu

s then the number |x0|u

is determined as the largest power of |x0| dividing y. The exponents u1, . . ., uℓ are uniquely deﬁned due to multiplicative independence of x1, . . ., xℓ and the equality

0

1

s

0

1 . . .xu

ℓ = ±yx−u

xu

0 . The matrix

ℓ

0

1

A = (αi,j)11≤≤ij≤≤ℓn is deﬁned by the equalities

pαji,j, 1 ≤ i ≤ ℓ. The rest of the proof is the same as in Theorem 1.

|xi| =

j

- 2.3. Proof of Theorem 4. Similarly to the proof of Theorem 1 we take a maximal possible set

{x0, x1, . . ., xℓ} ∈ Q

- of multiplicatively independent elements of V (k, t, a). Now we have to verify that


- (2.3) ℓ ≤ s = s1(k, t). To do so, we deﬁne


Y = {xu

0

0 xu

1

1 . . .xu

ℓ

ℓ ∈ Q : u0, . . ., uℓ ≥ 0, u0 + . . . + us = r}

- where r = r1(k). The proof of (2.3) follows the proof of (2.1). The distinction is that now for any y ∈ Y we have y ≤ kr &lt; p/2, and thus diﬀerent rational values of y with this condition get reduced to diﬀerent elements of Fp.


We also choose prime numbers q1 &lt; . . . &lt; qℓ+1 as in the proof of Theorem 1. Now we have to estimate the number of rational numbers of the form

m =

s+1

j=1

qjβj ∈ Q : m ≤ k. Denote

J+ = {j : βj ≥ 0}, m+ =

j∈J+

qjβj ∈ N,

J− = {j : βj &lt; 0}, m− =

j∈J+

qj−βj ∈ N.

So, m = m+/m−, m+ ≤ k, m− ≤ k. For a ﬁxed i = #J+ there are ℓ+1i ways to select J+ ⊆ 1, . . ., ℓ + 1. As J+ and J− have been chosen, there are at most Ψ(k, pi) possible values for m+ and at most Ψ(k, pℓ−i+1) possible values for m−. Combining these estimates we complete the proof.

- 2.4. Proof of Theorem 5. We follow the proof of Theorem 4. Now we

take a maximal possible set {x1, . . ., xs} of multiplicatively independent elements of V (k, t, 1) and deﬁne

Y = {xu

1

1 . . .xu

ℓ

ℓ ∈ Q : u1, . . ., uℓ ≥ 0, u1 + . . . + uℓ ≤ r}.

- 2.5. Proof of Theorems 6 and 7. We prove Theorems 6 and 7 simultaneously.


We take a maximal possible set {x1, . . ., xℓ} of multiplicatively independent elements of V (k, t, 1). We consider separately two cases.

Case of ℓ &lt; s. Assume that V (k, t, a) = ∅ and ﬁx y0 ∈ V (k, t, a). Then for any y ∈ V (k, t, a) we have y = xy0 for some x ∈ V (k2, t, 1). By the arguments from the proof of Theorem 6 the number of elements x satisfying these conditions is at most 2Φ(˜ k2, ℓ) ≤ 2Φ(˜ k2, s − 1) as desired for Theorem 6. If a = 1 we take y0 = 1 and we have x = y ∈

- V (k, t, 1). This gives the bound #V (k, t, 1) ≤ 2Φ(˜ k, s − 1) as desired for Theorem 7.


Case of ℓ ≥ s. Take the largest possible n so that pn ≤ k. Deﬁne the matrix

A = (αi,j)11≤≤ij≤≤ℓn by equalities

n

pαji,j, 1 ≤ i ≤ ℓ. By the choice of x1, . . ., xs, the matrix A has rank ℓ and for any element x = ±

|xi| =

j=1

n

pαjj ∈ V (k, t, 1)

j=1

the vector a(x) = (α1, . . ., αn) is a rational linear combination of rows of the matrix A. Equivalently, the vector (α1, . . ., αn) belongs to the linear subspace Y over Q generated by a(xj), j = 1, . . ., ℓ. We now assume that the elements x1, . . ., xn are chosen so that the parallelepiped P(x1, . . ., xℓ) with edges a(xj), j = 1, . . ., ℓ has a maximal volume.

We claim that for any integer vector (u1, . . ., uℓ) = 0 we have

- (2.4) x &gt; k1/2, x =


ℓ

xujj ∈ Q.

j=1

Indeed, assume that (2.4) does not hold. Without loss of generality, we can assume that |u1| = 0. We consider a new system of multiplicatively independent elements of V (k, t, 1) obtained by replacing a number x1 in the system (x1, . . ., xℓ) by x2. Then the volume of P(x2, x2, . . ., xℓ) is the volume of P(x1, . . ., xℓ) multiplied by 2|u1| &gt; 1. This does not agree with the choice of (x1, . . ., xℓ). So, (2.4) holds.

Now we consider the set Y =

ℓ

xj4ujy : u0,. . ., uℓ ≥ 0,

j=1

u0 + . . . + uℓ ≤ r, y ∈ V (k, t, 1) ⊆ Q,

- where r = r2(k). Using (2.4) and the inequality y1/y2 ≤ k2 for y1, y2 ∈ V (k, t, 1), we deduce that diﬀerent vectors (u1, . . ., uℓ, y) deﬁne diﬀerent elements of y. Therefore,


r2 + ℓ ℓ

#V (k, t, 1). Next, for any y ∈ Y we have y ≤ k4r

- (2.5) #Y =


0+1 &lt; p/2. Thus, diﬀerent rational values of y with this condition get reduced to diﬀerent elements of Fp. Finally, Y ⊆ aG. Hence, #Y ≤ t. Comparing this inequality with (2.5) we get

- r2 + s
- s


r2 + ℓ ℓ

#V (k, t, 1) ≥

t ≥

#V (k, t, 1). This completes the proof.

3. Estimates for sets of smooth numbers

We need several estimates for Ψ(x, y). If y is small, we use the following result, see [13, Theorem 1.4]:

Lemma 12. Uniformly for x ≥ y ≥ 2, we have log Ψ(x, y) = Z 1 + O

1 log log x

1 log y

, where

+

- log x

- log y


y log y

y log x

log x y

Z =

. In particular, we have, see [13, Equation (1.14)]:

+

log 1 +

log 1 +

Corollary 13. For any α &gt; 1 we have Ψ(x, (log x)α) = x1−1/α+o(1) (x → ∞).

Moreover, for very small y the asymptotic formula for Ψ(x, y) is known, see [13, Theorem 1.5]: Lemma 14. Uniformly for 2 ≤ y ≤ (log x)1/2, we have

y2 (log x) log y

log x log pj

1 π(y)! p

.

1 + O

Ψ(x, y) =

j≤y

Therefore: Corollary 15. For any s ∈ N and x ≥ exp(p2s) we have Ψ(x, ps) ≪ (log x)s.

For large y we know the following estimate for Ψ(x, y), see [13, Corollary 1.3]:

- Lemma 16. Let x ≥ y ≥ 2 and u = (log x)/ log y. For any ﬁxed ε &gt; 0 we have

Ψ(x, y) = xu−(1+o(1))u, as y and u tend to inﬁnity, uniformly in the range y ≥ (log x)1+ε.

Moreover, in a smaller range an asymptotic formula for Ψ(x, y) is known, see [13, Theorem 1.1 and Corollary 2.3].

- Lemma 17. Let x ≥ y ≥ 2 and u = (log x)/ log y. For any ﬁxed ε &gt; 0 we have

Ψ(x, y) = xρ(u) 1 + O

log(1 + u) log y

, uniformly in the range

y ≥ exp (log log x)(5/3)+ε , where

ρ(u) = exp(−u(log u + log log(u + 2)) + O(1)). is the Dickman function.

4. On solutions of systems of congruences

4.1. Discrepancy and exponential sums. We recall the notion of discrepancy which for a sequence of H points

- (4.1) Γ = (γ1,x, . . . , γm,x)Hx=1 in the m-dimensional unit cube, is deﬁned as


∆Γ = sup

B⊆[0,1)m

TΓ(B) H − |B| ,

where TΓ(B) is the number of points of the sequence Γ in the box

B = [α1, β1) × . . . × [αm, βm) ⊆ [0, 1)m of volume |B| and the supremum is taken over all such boxes. tablished independently by Koksma [18] and Sz¨usz [20], see also [11, Theorem 1.21].

- A link between the discrepancy and exponential sums has been es-


- Lemma 18. For any integer L &gt; 1 and sequence Γ of H points (4.1) the following bound holds


1 L

∆Γ ≪m

m

1 H λ

+

j=1

1,...λm∈Z 0&lt;|λ1|+...+|λm|≤L

1 |λj| + 1

H

m

exp 2πi

λjγj,x .

x=1

j=1

- 4.2. The proof of Theorem 10. Let d = (k1 − k2, p − 1) and t = (p − 1)/d.


If (k1 − k2, p − 1) &lt; p1−ε/2 then the result follows from Corollary 9. So we assume that

d ≥ p1−ε/2. Write x = ytz. For any z ∈ F∗p we denote

Iz = {y ∈ F∗p : ytz ∈ I}. Then

- (4.2) #I =

1 p − 1 z∈F

∗ p

#Iz.

Fix z. Since yk

1t ≡ yk

2t (mod p), the condition x ∈ I can be written as

- (4.3) ajyk

1tzk

j

≡ lj + nj (mod p), nj ∈ [1, Nj], j = 1, 2. Now we denote

Z = {z ∈ Fp∗ : a2zk

2−k1/a1 &gt; ∆}. To get a lower estimate for #I we take a sum over only z ∈ Z. First we estimate #Z. The multiset {zk

1−k2} is the subgroup G of Fp∗ of order t, and each element of G has multiplicity d. Therefore,

- (4.4) #Z = 1 − t−1|V (∆, t, a2/a1)| (p − 1).


Next, we estimate #Iz for z ∈ Z. We note that the condition z ∈ Z implies that

2−k1  ≡ 0 (mod p) for 0 &lt; max(|λ1|, |λ2|) ≤ ∆. By Lemma 8 we have

λ1a1 + λ2a2zk

exp

y∈Fp∗

2πi p

2−k1) ≤ p1−δ

(yk

1tzk

(λ1a1 + λ2a2zk

1

for some δ &gt; 0 that depends only on ε. Thus by Lemma 18, applied with m = 2 and L = ∆, we obtain

N1N2 p

+ O p/∆ + p1−δ (log ∆)2 . We observe that for η ≤ δ/2 and ∆ ≤ pη we have

#Iz =

p1−δ (log ∆)2 ≪ p/∆. Recalling (4.2) and the bound (4.4) we complete the proof.

- 4.3. Applications of Theorem 10: some examples. We consider


the cases when N1, N2 are comparable to p. In our examples we use notation from the statement of Theorem 10 .

- Corollary 19. For any A1 &gt; 0, A2 &gt; 0 there exists some B such that if

N1 ≥ A1p, N2 ≥ A1p, t ≤

A2 log p log log p

then

#I ≥

N1N2 p

1 −

B t

.

Indeed, we assume that p is large enough. We take ∆ = [(log p)2]. To estimate #V (∆, t, a) we apply Theorem 6 with s = 1.

- Corollary 20. For any l ∈ N, A1 &gt; 0, A2 &gt; 0 there exists some B such that if

N1 ≥ A1p, N2 ≥ A1p, t ≥

A2(log p)l log log p

then

#I ≥

N1N2 p

1 −

B(log log p)l (log p)l

.

Indeed, we assume that p is large enough. We take ∆ = [(log p)l+1]. To estimate #V (∆, t, a) we apply Theorem 6 with s = l observing that, due to Corollary 15, we have Φ(˜ x, s − 1) ≪s (log x)s−1 for x ≥ 2.

If t is large one can use the following estimate.

- Corollary 21. For any η ∈ (0, 1/2], ε &gt; 0, A1 &gt; 0, A2 &gt; 0 there exists some B such that if t ≤ pη and


N1 ≥ A1p, N2 ≥ A1p then

log p + t(1+ε)/l t

N1N2 p

#I ≥

1 − B

where l = ⌊1/(2η)⌋. Proof. Again, we assume that p is large enough. We take ∆ = [t/2] and denote

A = {(u/v) : u ∈ Z, v ∈ N, |u| ≤ ∆, v ≤ ∆, ∃x ∈ aG vx ≡ u (mod p)}.

By the deﬁnition of V (∆, t, a), we can associate with any element x ∈ V (∆, t, a) a rational number u/v ∈ A such that vx ≡ u (mod p). Thus,

- (4.5) #A ≤ #V (∆, t, a). Actually, the equality in (4.5) holds since ∆ ≤ p/2.

Now consider the set

A (l) = {a1 . . .al : a1 . . ., al ∈ A }. By [5, Corollary 3] we have

- (4.6) #A (l) ≫ #A l−ε

where the implied constant in ≫ depends on l and ε. On the other hand, any element of A (l) has the form u/v, u ∈ Z, v ∈ N, |u| ≤ ∆l, v ≤ ∆l. Since ∆l ≤ p/2, distinct element of A (l) are distinct as elements of Fp as well. Considering A (l) as a subset of Fp we see that

- A (l) ⊆ alG. Therefore,


- (4.7) #A (l) ≤ t. Inequalities (4.5), (4.6) and (4.7) imply


#V (∆, t, a) ≪ t(1+ε)/l. The corollary follows from this estimate and Theorem 10.

5. Fixed points of the discrete logarithms

- 5.1. Preparations. For any divisor d of p − 1 and k = (p − 1)/d we deﬁne the sets


X∗(k, p) = x : 1 ≤ x ≤ k, (x, k) = 1, xk ≡ (−k)k (mod p) , X(k, p) = x : 1 ≤ x ≤ k, xk ≡ (−k)k (mod p) ,

Let

T(d, p) = #X∗(k, p). It is known that

- (5.1) F(p) =


dT(d, p),

d|p−1

see [16, Equation (5)].

- Lemma 22. We have


T((p − 1)/h, p) ≤ #X(k, p).

h|k

Proof. For h | k we deﬁne the set

k h

X∗(h, p). Clearly,

X(k, h, p) =

- (5.2) #X(k, h, p) = #X∗(h, p) = T((p − 1)/h, p). For x ∈ X∗(h, p) we have


k

k

k

kx h

k h

k h

xh k/h ≡

(−h)h k/h = (−k)k (mod p).

=

Therefore, the sets X(k, h, p) are subsets of X(k, p). Moreover, these sets are disjoint since for x ∈ X(k, h, p) we have (x, k) = h/k. Applying

- (5.2) we complete the proof.

We use the following estimate for T(d, p), see [5, Bound (39)] with ν = 3. Lemma 23. We have

T(d, p) ≤ d−4/3p + (p/d)1/3 (p/d)o(1). Following [5] we denote

D = p exp −4

log p log log p

(we always assume that p is large enough). Then we have

- (5.3)

d|p−1, d≤D

dT(d, p) = p + o(p),

as p → ∞, see [5, Section 5]. It is convenient for us to take a sum over k. The identity (5.1) can be rewritten as

- (5.4) F(p) = (p − 1)


T((p − 1)/k, p) k

.

k|p−1

We now deﬁne the sums

T((p − 1)/k, p) k

Sp(K, L) =

.

k|p−1, K≥k&gt;L

and denote

- K1 = exp 4

log p log log p

,

- K2 = exp log p)0.4 ,
- K3 = exp (log log p)7


So we see from (5.4) that F(p) = (p − 1)(Sp(p − 1, K1)+Sp(K1, K2)

- (5.5)

Inequality (5.3) immediately implies

- (5.6) Sp(p − 1, K1) = 1 + o(1), as p → ∞. So, to prove Theorem 11 we have to estimate the sums

- Sp(K1, K2), Sp(K2, K3) and Sp(K3, 0). Our main tools are Theorem 2 and estimates for sets of smooth


numbers. Besides, for the sum Sp(K3, 0) we use some arguments which stem from functional analysis.

- 5.2. Preliminary estimates. We recall the deﬁnitions (1.1) and (1.2)


of the functions r0(k) and s0(k, t). By Lemma 22, Theorem 2 in this case can be rewritten as follows:

Corollary 24. We have

h|k

T((p − 1)/h, p) ≤ #X(k, p) ≤ Ψ(k, ps)

where s = s0(k, k). By the prime number theorem we have

- (5.7)


+ Sp(K2, K3) + Sp(K3, 0)).

pj log pj

j log j

.

= j + O

It is easy to estimate the number of small divisors of a positive integer in terms of the Ψ(x, y) function. Moreover, we need to estimate the number of products of a small divisor of a ﬁxed number by a small smooth number. For m ∈ N, m ≥ 2, y &gt; 0, and z &gt; 0 by τ(m, y, z) we denote the number of numbers dl ≤ z where d is a divisor of m and l is an y-smooth number. Several estimates on τ(m, 1, z) have recently been given in [12]. In particular our next estimate for y = 1 is essentially [12, Bound (7)].

Lemma 25. We have τ(m, y, z) ≤ Ψ(z, q) where q is the largest prime number with

ℓ ≤ m.

y&lt;ℓ≤q ℓ prime

Proof. Let D be the set of divisors d of m such that all prime divisors of d are greater than y. Thus, we have to estimate the number of numbers dl ≤ z where d ∈ D and l is an y-smooth number. Let q1 &lt; q2 &lt; · · · &lt; qJ be the prime divisors of m that are greater than y, and let p˜1 &lt; p˜2 &lt; . . . be the primes greater than y. We associate with any number dl where l is y-smooth, d ∈ D and

J

qjαj the number

d =

j=1

J

p˜αjj ≤ dl,

l

j=1

which is clearly q-smooth. Since this map is injection, the result now follows.

Corollary 26. We have τ(m, 1, z) ≤ Ψ(z, q) where q is the largest prime number with

ℓ ≤ m.

ℓ≤q ℓ prime

- 5.3. Some tools from functional analysis. Finally, we also need the following statement which is essentially based on linear algebra. Let X


be a linear space of real sequences x = (xq)q∈P, ﬁnitely supported on the set of primes P.

Deﬁne

H(x) =

|xq| log q.

q∈P

Also for a set Q ⊆ P we use πQ to denote the coordinate restriction on the sequences of X, that is for x = (xq)q∈P ∈ X we have

πQ(x) = (xq)q∈Q. We have the following:

- Lemma 27. Let F ⊆ X be a ﬁnite whose elements have integer coordinates. Let a positive integers s, L, M be such that L ≥ M;


- (i) all elements of F generate a linear subspace  F  of X of dimension dim F  ≤ s;


- (ii) H(x) &lt; L for x ∈ F;
- (iii) for any subset Q ⊆ P with


- (5.8)

q∈Q

log q &lt; M

the sequences πP\Q is one-to-one on F. Then

#F &lt; (cL/M)s for some absolute constant c. Proof. We take a suﬃciently large prime q0 and let X0 be (a ﬁnitely dimensional) space of all real sequences x = (xq)q∈P

0

where P0 = {q ∈ P, q ≤ q0}. We require that q0 is so large that all elements of F are supported on P0. Thus, we can consider F as a subset of X0. Reduction the lemma to a ﬁnite dimensional subspace is caused by the using of the Hahn-Banach separation theorem which has a simpler form in the ﬁnite dimensional case.

Denote

B = {B ⊆ P0 : #B ≤ s, πB is one-to-one on F} We see from the condition (i) that B = ∅. Moreover if Q ⊆ P satisﬁes (5.8) then there exists B ∈ B with B ∩ Q = ∅. Indeed, by (iii), πP\Q is one-to-one map from F to G = πP\Q(F). Since by (i) the linear subspace  G  = πP\Q( F ) of X0 is of dimension at most s, there is B ⊆ P \ Q with #B ≤ s and such that πB is one-to-one on  G . Hence πB is one-to-one on G and F.

Let conv B be the convex hull in X0 of characteristic functions of all possible sets treated as elements of B ∈ B.

We claim that there exists an element β = (βq)q∈P ∈ conv B such that

- (5.9) 0 ≤ βq &lt; 2


s M

log q, q ∈ P. Indeed, assume that it is false. Deﬁne another convex subset of X0: A = {(xq)q∈P,q≤q

s M

log q}.

: xq &lt; 2

0

By our assumption, the convex sets A and conv B are disjoint; also, A is an open set. Therefore, we can apply the Hahn-Banach separation theorem, see [19], and conclude the existence of a nonzero sequence (µq)q∈P such that

S = sup

µqxq

(xq)∈A q∈P

satisﬁes

µqxq ≤ inf

sup

(xq)∈conv B

(xq)∈A q∈P

q∈P

µqxq.

and in particular is ﬁnite. Furthermore, since S is ﬁnite we also see that µq ≥ 0 for all q. Hence

s M q∈P

S = 2

µq log q &gt; 0.

Now we deﬁne a nonnegative sequence

(λq) = (µq/S)q∈P . Then we have

- (5.10)

q∈P

λq log q ≤

M 2s

and

- (5.11) min


B∈B

q∈B

λq ≥ 1.

We now take

- 1

- 2s


Q = q ∈ P : |λq| &gt; for which by (5.10) we have (5.8). Thus there exists B ∈ B with

- B ∩ Q = ∅. We have


- 1

- 2s


- 1

- 2


|λq| ≤

#B ≤

q∈B

contradicting (5.11). This proves the existence of β = (βq)q∈P ∈ convB satisfying (5.9).

It follows from the condition (ii) and the inequality (5.9) that

s M q∈P |xq| log q ≤ 2

sL M

|xq|βq &lt; 2

.

q∈P

Therefore

sL M

|xq|βq &lt; 2

#F.

x∈F q∈P

Since β ∈ convB, by the convexity there is B ∈ B with

sL M

#F.

|xq| &lt; 2

x∈F q∈B

Hence there is a set F0 ⊆ F such that

- (5.12) #F0 ≥

- 1

- 2


#F and for every x ∈ F0 we have

- (5.13)


4SL M

|xq| ≤

.

q∈P

Since B ∈ B, the map πB is one-to-one on F0. Moreover, xq ∈ Z for x ∈ F. Therefore, from (5.12) and (5.13) we derive

#F ≤ 2#F0 = 2πB(F0) &lt; 2 ⌈4sL/M⌉ + s

s and the result follows.

- 5.4. Estimating Sp(K1, K2).


- Lemma 28. We have Sp(K1, K2) = o(1),


as p → ∞ Proof. By Lemma 23, we have

(5.14)

T((p − 1)/k, p) k

k|p−1, K2&lt;k≤K1

k1/3+o(1)p−1/3 +

k−2/3+o(1).

≤

k|p−1, K2&lt;k≤K1

k|p−1, K2&lt;k≤K1

The ﬁrst sum can be estimated trivially:

(5.15)

Next,

k1/3+o(1)p−1/3

k1/3+o(1)p−1/3 ≤

K2&lt;k≤K1

k|p−1, K2&lt;k≤K1

≤ K1(4/3)+o(1)p−1/3 = o(1).

k−2/3+o(1) ≪

k−0.65

k|p−1,

k|p−1, K2&lt;k≤K1

- K2&lt;k≤K1


k−0.65(τ(p − 1, k) − τ(p − 1, k − 1)).

=

K2&lt;k≤K1

By partial summation,

k−2/3+o(1)

k|p−1, K2&lt;k≤K1

- (5.16)

Deﬁne q as the largest prime q so that

- (5.17)

ℓ≤q ℓ prime

ℓ ≤ p − 1.

By (5.7) we have

- (5.18) q = log p + o(log p).

Therefore, q ≤ (log k)2.6 for k &gt; K2. Using Lemma 26 and Corollary 13 we get

τ(p − 1, k) ≪ k0.62 (k &gt; K2). Plugging in this estimate to (5.16) we conclude that

- (5.19)

k|p−1, K2&lt;k≤K1

k−2/3+o(1) = o(1).

Now the result follows from (5.14), (5.15) and (5.19). 5.5. Estimating Sp(K2, K3). Lemma 29. We have

Sp(K2, K3) = o(1),

as p → ∞ Proof. For any integer K ∈ (K3, K2] we estimate

- (5.20) S(K) =

k|p−1, K/e&lt;k≤K

T((p − 1)/k, p) k

.

By Corollaries 24 and 26, we have

- (5.21) S(K) ≤ 2Ψ(K, ps)Ψ(K, q)/K.

where r = r0(K), s = s0(K, K) and the prime q is deﬁned by (5.17). To estimate s we use a simple inequality

- (5.22)


k−1.65τ(p − 1, k) + K1−0.65τ(p − 1, K1).

≪

K2&lt;k≤K1

- r + s
- s ≥ (r/s)s.


For K ≤ K2 we have r ≫ (log p)0.6. Take s0 = ⌊(log p)0.4⌋. Then we have, by (5.22),

- r + s0
- s0 ≥ (log p)0.2+o(1)(logp)


0.4

&gt; K.

Consequently, s ≤ s0 = o(r) and

- (5.23)

- r + s
- s


= (r/s)s+o(s) and

- r + s + 1
- s + 1


= (r/s)s+o(s)

Since r/s0 ≤ r0/s ≤ r we have

log(r/s) ≍ log r ≍ log((log p)/ log K), and thus we get the order for s

s ≍

log K log((log p)/ log K)

Thus, for K ≤ K2 we have

log(r/s) = log r − log s = (1 + o(1)) (log log p − 2 log log K) . Hence, from (5.23) and the inequalities

- r + s
- s ≤ K &lt;


- r + s + 1
- s + 1


we obtain an asymptotic formula for s:

- (5.24) s =


log K log log p − 2 log log K

(1 + o(1)) + O(1) as K ≤ K2.

(Note the term O(1) is included to have a uniform estimate for 2 ≤ K ≤ K2, rather than only in the range K3 &lt; K ≤ K2).

Using that log(1 + α) ≤ α for any α &gt; 0, and that s → ∞ for K ≥ K3, we now conclude from Lemma 12 that

ps log ps

log K ps

log Ψ(K, ps) ≤ (1 + o(1))

. Next, by (5.24),

1 + log 1 +

log K ps ≤

log K

s ≤ (1 + o(1)) loglog log p thus, by the prime number theorem,

ps log ps

= s + o(s).

Using (5.24) again, we deduce log Ψ(K, ps) ≤ (1 + o(1))

log K log log p − 2 log log K

log log log p

- (5.25)

Using Lemma 16 and (5.18) we get log Ψ(K, q) ≤ log K − (1 + o(1))

log K log log p

log

log K log log p

. Thus, for K ≥ K3 we have the inequality

- (5.26) log Ψ(K, q) ≤ log K − (1 + o(1))

6 log K log log p

log log log p. Combining (5.25) and (5.26) gives

log Ψ(K, ps) + log Ψ(K, q) ≤ log K − (1 + o(1))

log K log log p

log log log p

≤ log K − (1 + o(1))

log K3 log log p

log log log p ≤ log K − (1 + o(1))(log log p)6 log log log p.

Therefore, by (5.21), S(K) ≪ (log p)−2. Observing that the sum Sp(K2, K3) does not exceed the sum of O(log p) of sums Sp(K) with K3 &lt; K ≤ K2, we complete the proof.

5.6. Estimating Sp(K3, 0). Lemma 30. We have

Sp(K3, 0) = O(1).

Proof. Since X(k, p) = ∅ for kk &lt; p/2 we can always assume that k is large enough.

For K ≤ K3 we estimate the following sums similar to ones given by (5.20):

- (5.27) S(K) =

k|p−1, K/V &lt;k≤K

T((p − 1)/k, p) k

,

where

- (5.28) V = (log p)0.01. As before, we put s = s0(K, K).


5 log K log log p

≤ (1 + o(1))

log log log p.

By (5.24), we have log s ≤ log log K − 1. Also, log r ≥ log log p − log log K − 2. Therefore,

log K log log p − 2 log log K

s ≤

- (5.29)

where

- (5.30) u˜ =

log K log log p

. Identify an integer x given by its prime number factorisation x =

q∈P

qσ

q

with the sequence (σq)q∈P. Then the set X(k, p) becomes a subset F of X of Section 5.3. As can be seen from the proof of Theorem 1 (see (2.1)) it satisﬁes the condition (i) of Lemma 27. Clearly, it also satisﬁes the condition (ii) of Lemma 27 with L = log K.

We now ﬁx some M with 1 &lt; M &lt; log K (to be chosen later). Let Kg be the set of “good” k ≤ K for which the condition (iii) of Lemma 27 also holds for X(k, p).

Then the bound of Lemma 27 yields that for k ∈ Kg we have

- (5.31) #X(k, p) ≤ c

log K M

s

for some absolute constant c &gt; 0.

Let Kb be the set of the remaining “bad” k ≤ K for which the condition (iii) of Lemma 27 fails.

Now we deﬁne a list (a multiset) L of integers m ∈ (K/V, K]. For any k ∈ (K/V, K] and for any l ≤ K/k we write kl as many as T((p − 1)/k, p) times. Thus, we have

#L =

k|p−1, K/V &lt;k≤K

T((p − 1)/k, p)

K k

.

Hence,

- (5.32)


log log log p log log p

≤ u˜ 1 + O

+ O(1),

T((p − 1)/k, p) k ≤ 2K−1#L.

k|p−1, K/V &lt;k≤K

For any m ≤ K the number of occurrences of m in L is, by Lemma 22,

T((p − 1)/k, p) ≤ #X ((p − 1, m), p).

k|(p−1,m), K/V &lt;k≤K

We say that m is “good” if (p − 1, m) is “good”, and m is “bad” if (p − 1, m) is “bad”. We split L into the sublists Lg and Lb formed by “good” and “bad” elements, respectively.

We have

#Lb =

#X(k, p)

k|p−1, K/V &lt;k≤K, k∈Kb

K k

.

Therefore,

- (5.33) #Lb ≤ KΣb(K), where

Σb(K) =

k|p−1, K/V &lt;k≤K k∈Kb

#X(k, p) k

.

We now estimate Σb(K).

We assume that k ∈ Kb. Then for some set Q ⊆ P satisfying (5.8) and distinct integers x1, x2 ∈ X(k, p) for the rational number γ = x1/x2 we have

- (5.34) γ =

q∈Q

qσ

q

, σq ∈ Z.

Since x1, x2 ∈ [1, k] ⊆ [1, K], we have

- (5.35)


|σq| log q ≤ 2 logK.

q∈Q

Fix an arbitrary set Q satisfying (5.8) and estimate the number N of rational numbers γ satisfying (5.34) and (5.35).

For some real parameter τ &gt; 0 we partition Q as Q = Q1∪Q2 where Q1 = Q ∩ [1, eτ]. A crude estimate gives the bound

N ≤ N1N2

where

- N1 = # (σq)q∈Q

1

:

q∈Q1

|σq| ≤ 2 log K ;

- N2 = # (σq)q∈Q


2

:

2 log K τ

|σq| ≤

q∈Q2

.

Since, trivially, #Q1 ≤ eτ and by (5.8) we also have #Q2 &lt; M/τ, we derive

M/τ

log K τ

τ

N ≤ (4 log K + 1)e

4

+ 1

. Taking τ = 0.6 log M we obtain

N &lt; (log K)2M/logM, provided that K is large enough.

Clearly, there are at most eM possible sets Q satsifying (5.8). Therefore, we see that there is a ﬁnite set U ⊆ Q (independent of k ≤ K) of cardinality

#U ≤ eM(log K)2M/logM

such that if k ∈ Kb then there are two distinct integers x1, x2 ∈ X(k, p) with x1/x2 ∈ U.

Let r be the multiplicative order of x1/x2 modulo p. Since p | xr1−xr2 and 1 ≤ x1, x2 ≤ k we derive p ≤ kr. Hence for k ≤ K ≤ K3 we have

log p log k

&gt; (log p)1/2.

r ≥

Let R be the subset of all multiplicative orders modulo p that are greater than (log p)1/2 of all rational number γ ∈ U. Clearly

- (5.36) #R ≤ #U ≤ eM(log K)2M/logM.


From the deﬁnition of X(k, p) we see that xk1 ≡ xk2 (mod p). So if r is the multiplicative order of x1/x2 then r | k.

Thus if k ∈ Kb then k ≡ 0 (mod r) for some r ∈ R. Thus, the contribution Σb(K) to S(K) from “bad” k is

#X(k, p) k

#X(k, p) k ≤

.

Σb(K) =

r∈R k|p−1,

k|p−1, K/V &lt;k≤K k∈Kb

K/V &lt;k≤K r|k

Applying Corollary 24 and then Corollary 26, we derive Σb(K) ≤

V Ψ(K, ps) K r∈R

τ((p − 1)/r, K/r)

r|p−1

- (5.37)

where, as before, the prime q is deﬁned by (5.17).

As we have noticed, only the values of k with kk ≥ p/2 are of interest. So we can always assume that

K ≥

log p 2 log log p

. In particular for the parameter u˜ given by (5.30) we have u˜ ≫ 1. We also see from (5.29) that ps log ps ≤ u˜ 1 + O

1 log(˜u + 1)

.

So, to estimate Ψ(K, ps) we use Lemma 12, where we see that the corresponding values of Z satisﬁes the inequality

Z ≤

ps log ps

1 + log 1 +

log K ps

. We also note that

log K ps ≫

log K u˜ log(˜u + 1)

=

log log p log(˜u + 1) ≫

log log p log log log p

. Therefore

Z ≤

ps log ps

1 + log

log K ps

+ o(1)

= u˜ 1 + O

1 log(˜u + 1)

log

log K u˜ log(˜u + 1)

+ O(1)

= u˜ 1 + O

1 log(˜u + 1)

log

log log p log(˜u + 1)

+ O(1) . We now see from Lemma 12 that

log Ψ(K, ps) ≤ u˜ 1 + O

1 log(˜u + 1)

log

log log p log(˜u + 1)

+ O(1) . from which we derive

- (5.38) log Ψ(K, ps) ≤ u˜ log


V Ψ(K, ps) K r∈R

≤

Ψ(K/r, q)

r|p−1

log log log p log(˜u + 1)

log log p log(˜u + 1)

+ O

.

To estimate Ψ(K/r, q) for r ≥ r0 where r0 = (log p)1/2 we write

Ψ(K/r, q) ≤ Ψ(K/r0, q). Then, using (5.18), for

log(K/r0) log q

u =

, we obtain

u = u˜ − 1/2 + o(1). Now Lemma 17 yields the estimate

K r0

K r0

u˜−u˜. Substituting (5.38) and (5.39) in (5.37), we derive

ρ(˜u − 1/2 + o(1)) ≪

- (5.39) Ψ(K/r, q) ≤ Ψ(K/r0, q) ≪


V #R r0

Σb(K) ≤

exp(ξ) where

log log log p log(˜u + 1)

log log p log(˜u + 1) − log(˜u + 1) + O

ξ = u˜ log

log log p u˜ log(˜u + 1)

log log log p log(˜u + 1)

= u˜ log

.

+ O

Considering the cases u˜ ≤ (log log p)1/3 and u˜ &gt; (log log p)1/3 separately, we see that

log log log p log(˜u + 1)

= O (log log p)1/2 + u˜ . Thus

u˜

- (5.40)


Σb(K) ≤ V #R(log p)−1/2+o(1) exp u ˜ log

log log p u˜ log(˜u + 1)

+ C

for some absolute constant C &gt; 1. Considering the cases u˜ ≤ U1, U1 &lt; u˜ ≤ U2 and u˜ &gt; U2 separately, where

log log p (log log log p)2

log log p log log log p

and U2 = e2C

U1 =

, we see that

log log p log log log log p log log log p

log log p u˜ log(˜u + 1)

+ C ≪

= o(log log p).

u˜ log

So inserting this bound in (5.40) and recalling (5.28) and (5.36) we arrive to the estimate

Σb(K) ≤ eM(log K)2M/logM(log p)−0.49+o(1) Taking

- (5.41) M = 10−2 log log p and recallinq (5.33) we ﬁnally derive
- (5.42) #Lb ≪ K(log p)−1/3.

To estimate #Lg we observe that for any “good” m the number of occurencies of m in L is estimated by the bound (5.31) which with M given by (5.41) becomes

#X ((p − 1, m), p) ≤ (c0u˜)s where c0 = 100c.

The multiset L contains only elements from the set

L = {dl ≤ K : d | p − 1, l ≤ V }. Hence,

- (5.43) #Lg ≤ (c0u˜)s#L. We can estimate #L by Lemma 25 as
- (5.44) #L ≤ Ψ(K, q∗), where q∗ is the largest prime number with


ℓ ≤ p − 1.

V &lt;ℓ≤q∗ ℓ prime

By the prime number theorem,

ℓ ≤ peO(V).

ℓ≤q∗ ℓ prime

Using the pirme number theorem again and (5.28) we get q∗ ≤ (1 + o(1))log peO(V) = (1 + o(1))log p.

By Lemma 17 we have Ψ(K, q∗) ≪ Kρ(w)

= K exp(−w(log(w + 1) + log log(w + 2) + O(1))), where

log K log q∗

= u˜(1 + o(1/ log log p)) = u˜(1 + o(˜u−1/6)).

w = u˜ =

Therefore, Ψ(K, q∗) ≪ Kρ(w) = K exp (−u˜(log(˜u + 1) + log log(˜u + 2) + O(1))). Combining this inequality with (5.43) and (5.44) we get

- (5.45) #Lg ≪ K exp −

- 1

- 2


u˜ log log(˜u + 2) . We now see from (5.32), (5.42), and (5.45) that

k|p−1, K/V &lt;k≤K

T((p − 1)/k, p) k ≪ (log p)−1/3 + exp −

- 1

- 2


u˜ log log(˜u + 2) .

Taking the sum over K = (log p)ν/100, 100 ≤ ν ≤ 100(loglog p)6 with u˜ = ν/100 and for K = K3 with u˜ = (log log p)6 we conclude the proof.

- 5.7. Proof of Theorem 11. Theorem 11 follows immediately from the equation (5.5), the asymptotic formula (5.6) and Lemmas 28, 29 and 30.
- 5.8. Lower bound. To prove (1.14) we recall that for any d | p − 1 we have


T(d, p) =

1 d

ϕ

p − 1 d

+ O p1/2+o(1) ,

where ϕ(k) is the Euler function, see [16, Proposition 4.3(a)]. Thus for any D, we derive from (5.1) that

- (5.46) F(p) ≥

d|p−1 d≤D

dT(d, p) =

d|p−1 d≤D

ϕ

p − 1 d

+ O Dp1/2+o(1) .

Using the trivial bound ϕ(k) ≤ k we now obtain

- (5.47)

d|p−1 d≤D

ϕ

p − 1 d

=

d|p−1

ϕ

p − 1 d

+ O p1+o(1)D−1 .

Also, it is known that

- (5.48)


p − 1 d

ϕ

d|p−1

= p − 1.

Taking D = p1/4, we see that (5.46), (5.47) and (5.48) imply (1.14).

- 5.9. Estimates for almost all primes. Take an arbitrary increasing


function g : R+ → R+ such that g(u) → ∞ as u → ∞. It is easy to see from the proof of Lemma 30 that

S(K3, K4) = o(1) where

K4 = (log p)g(p)/3. Combining this with Lemmas 28 and 29, we get

T((p − 1)/k, p) k

= 1 + o(1).

k|p−1, k&gt;K4

Therefore, taking

K4 = (log x)g(x)/3 for a suﬃciently large x, by the arguments from [1, Section 5] we conclude that the conjecture (1.12) of J. Holden and P. Moree [16] holds for all but at most

1 ≪ K43 = (log x)g(x)

E(x) ≤

k≤ K4 j≤k p|kk−(−j)k

primes p ≤ x, which substantially improves the bound E(x) ≪ exp 12

log x log log x

. from [5, Section 5].

Acknowledgement

The research was carried out while the second author was visiting the Institute for Advanced Study; the hospitality and excellent working conditions of this institution are gratefully appreciated.

The research of S. K. was supported in part by Grant N. 11-01-00329 from the Russian Fund of Basic Researches and that of I. S. by ARC grant DP1092835.

References

- [1] E. Bombieri, J. Bourgain and S. V. Konyagin, Roots of polynomials in sub-

groups of Fp∗ and applications to congruences, Int. Math. Res. Notices, 2009

(2009), Art. ID rnn 802, 1–33.

- [2] J. Bourgain, Mordell’s exponential sum estimate revisited, J. Amer. Math. Soc. 18 (2005), 477–479.
- [3] J. Bourgain, On the distribution of the residues of small multiplicative subgroups of Fp, Israel J. Math. 172 (2009), 61–74.


- [4] J. Bourgain and M. Z. Garaev, On a variant of sum-product estimates and explicit exponential sum bounds in prime ﬁelds, Math. Proc. Cambridge Phil. Soc., 146 (2009), 1–21.
- [5] J. Bourgain, S. V. Konyagin and I. E. Shparlinski, Product sets of rationals, multiplicative translates of subgroups in residue rings and ﬁxed points of the discrete logarithms, Int. Math. Res. Notices, 2008 (2008), Art. ID rnn 090, 1–29.
- [6] M. Campbell and C. Pomerance, Explicit estimates on some problems concerning primitive roots, Preprint, 2002.
- [7] T. H. Chan and I. E. Shparlinski, On the concentration of points on modular hyperbolas and exponential curves, Acta Arith., 142 (2010), 59–66.
- [8] J. Cilleruelo and M. Z. Garaev, Concentration of points on two and three dimensional modular hyperbolas and applications, Preprint, 2010 (available from http://arxiv.org/abs/1007.1526).
- [9] J. Cilleruelo and J. Jim´enez Urroz, The hyperbola xy = N, J. Th´eorie des Nombres of Bordeaux, 12 (2000), 87–92.
- [10] C. Cobeli and A. Zaharescu, An exponential congruence with solutions in primitive roots, Rev. Roumaine Math. Pures Appl., 44 (1999), 15–22.
- [11] M. Drmota and R. Tichy, Sequences, discrepancies and applications, SpringerVerlag, Berlin, 1997.
- [12] D. Grigoriev and G. Tenenbaum, A low complexity probabilistic test for integer multiplication, J. Complexity, 26 (2010), 263–267.
- [13] A. Hildebrand and G. Tenenbaum, Integers without large prime factors, J. Th´eorie des Nombres de Bordeaux, 5 (1993), no. 2, 411–484.
- [14] J. Holden, Fixed points and two cycles of the discrete logarithm, Lect. Notes in Comp. Sci., Springer–Verlag, Berlin, 2369 (2002), 405–416.
- [15] J. Holden and P. Moree, New conjectures and results for small cycles of the discrete logarithm, High Primes and Misdemeanours: Lectures in Honour of the 60th Birthday of Hugh Cowie Williams, Fields Institute Communications, 41 (2004), Amer. Math. Soc., 245–254.
- [16] J. Holden, P. Moree, Some heuristics and results for small cycles of the discrete logarithm, Math. Comp. 75 (2006), 419–449.
- [17] S. V. Konyagin and I. E. Shparlinski, Character sums with exponential functions and their applications, Cambridge Univ. Press, Cambridge, 1999.
- [18] J. F. Koksma, Some theorems on diophantine inequalities, Math. Centrum Scriptum no. 5, Amsterdam, 1950.
- [19] W. Rudin, Functional analysis, McGraw-Hill Science/Engineering/Math, 1991.
- [20] P. Sz¨usz, On a problem in the theory of uniform distribution, Comptes Rendus Premier Congr`es Hongrois, Budapest, 1952, 461–472 (in Hungarian).
- [21] W. P. Zhang, On a problem of Brizolis, Pure Appl. Math., 11 (1995), suppl., 1–3 (in Chinese).


School of Mathematics, Institute for Advanced Study, Princeton,

NJ 08540, USA E-mail address: bourgain@math.ias.edu Steklov Mathematical Institute, 8, Gubkin Street, Moscow, 119991,

Russia E-mail address: konyagin@mi.ras.ru Department of Computing, Macquarie University, North Ryde, Syd-

ney, NSW 2109, Australia E-mail address: igor.shparlinski@mq.edu.au

