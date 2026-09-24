DISTRIBUTION OF ELEMENTS OF COSETS OF SMALL SUBGROUPS AND APPLICATIONS

JEAN BOURGAIN, SERGEI KONYAGIN, AND IGOR SHPARLINSKI

Abstract. We obtain a series of estimates on the number of small integers and small order Farey fractions which belong to a given coset of a subgroup of order t of the group of units of the residue ring modulo a prime p, in the case when t is small compared to

p. We give two applications of these results: to the simultaneous distribution of two high degree monomials x
k 1and xk2modulo p and to a question of J. Holden and P. Moree on fixed points of the discrete logarithm.

1. Introduction
1.1. Estimates for the number of elements of small height in a coset of a small subgroup. We fix a prime number p > 2. By Fp we denote the field of residues modulo p. For any element x ∈ Fpwe define its integer height
|x| = min{|a| : a ∈ Z, a ≡ x (mod p)}

## and its rational height

‖x‖ = min{max(|a|, b) : a ∈ Z, b ∈ N, a ≡ bx (mod p)}.

Note that by pigeonhole principle, √ |x| ≤ p/2, ‖x‖ ≤ p.

# arXiv:1103.0567v1 [math.NT] 2 Mar 2011

√ Moreover, if ‖x‖ ≤ p/2 then the numbers a ∈ Z, b ∈ N with |a| ≤ ‖x‖, b ≤ ‖x‖, a ≡ bx (mod p) are uniquely defined. Also, the rational height is defined for a rational number x as

‖x‖ = min{max(|a|, b) : a ∈ Z, b ∈ N, x = a/b}.

As usual, we use F ∗ p = Fp\ {0} to denote the multiplicative group of Fp.

Date: May 21, 2018. 2000 Mathematics Subject Classification. Primary 11A15; Secondary 11L07,

|2000 Mathematics|Subject Classification.|Primary|
|---|---|---|
|11N25.|||
|Key words and phrases. number, discrete logarithm.|congruence, multiplicative group of residues, smooth||
|||1|

2 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

If t | p − 1 then there is a unique multiplicative subgroup G ⊆ F ∗ p. For a ∈ Fpwe denote

aG = {ag : g ∈ G}.

Our aim is to estimate the cardinality of the sets

U (k, t, a) = {x : x ∈ aG, |x| ≤ k},

V (k, t, a) = {x : x ∈ aG, ‖x‖ ≤ k}.

These quantities are important for estimates of exponential sums in Fpand for analysis of distribution of cosets of G in Fp. Estimates for #U (k, t, a) and for #V (k, t, a) have been obtained in [17] and [5] where the case of “large” t and k, that is, for log k ≍ log t ≍ log p (where A≍B means that A = O(B) and B = O(A)) has been studied. In this paper our main interest is related to the case of small G (log t = o(log p); in particular, log t ≍ log log p). It is proved in [3] that in a very general situation with rather small t and rather large k we have #U (k, t, a) = o(t). For smaller k (say, k ≤ p

0.1 ) the problem is
easier. In this paper we prove some explicit estimates of #U (k, t, a) and for #V (k, t, a) for such k and small G and apply these results to the problem of simultaneous distribution of two powers in Fp(see [1]). If both parameters t and k are very small we establish some upper bounds for #U (k, t, a) and for #V (k, t, a), usually much better than the trivial estimates

2 #U (k, t, a) ≤ min{2k, t} and #V (k, t, a) ≤ min{2k, t}.

These results are applied to estimation of fixed points of the discrete logarithms. We also noted that in the case when k and t are of about the same size one can estimate #U (k, t, a) by using the results and techniques of [7], based on [4, Theorem 1.1] that gives an explicit version of the sum-product theorem and of [8] which is based on estimates of [9] on the number of divisors in a short interval of an integer n To formulate our results, we need some notation. Let x, y > 0. A positive integer n is called y-smooth if it is composed of prime numbers up to y. The Ψ(x, y) function is defined as the number of y-smooth positive integers that are up to x. As usual, we use (a, b) to denote the greatest common divisor of integers a and b (with a² + b² > 0). Finally, we also use pkto denote the kth prime.

ELEMENTS OF COSETS OF SMALL SUBGROUPS 3

We fix a prime number p > 2. For any positive integer 1 < k < p/2 we define the quantity ⌊ ⌋ log(p/2) (1.1) r₀(k) = log k Furthermore, let t ∈ N be another parameter, then we define { ()} r₀(k) + s (1.2) s₀(k, t) = max s : ≤ t. s

We observe that r₀(k) decreases and s₀(k, t) increases as k and t increase. ∗ Theorem 1. For any a ∈ F we have p #{|x| : x ∈ U (k, t, a)} ≤ Ψ(k, ps+1)

where s = s₀(k, t). ∗ Theorem 2. Let a ∈ F and x₀ ∈ U (k, t, a) p #{|x| : x ∈ U (k, t, a), (x, x₀) = 1} ≤ Ψ(k, ps)

## where s = s₀(k, t).

If the coset is G itself then we can take x₀ = 1. Thus, we have the following estimate for the number of small elements in a subgroup.

Corollary 3. We have

#{|x| : x ∈ U (k, t, 1)} ≤ Ψ(k, ps)

## where s = s₀(k, t).

Remark 1. If we are interested in counting the number of x such that x ∈ U (k, t, a) and 1 ≤ x ≤ k then sometimes it is possible to estimate this number slightly better than in Theorem 1 by replacing r₀(k) in the definition of s₀(k, t) with ⌊ ⌋ log p r˜0(k) =. log k A similar improvement can be made for Theorem 2 as well.

To study elements of small rational height in cosets of subgroups, we also define ⌊ ⌋ log(p/2) r₁(k) = ⌊r₀(k)/2⌋ =. 2 log k 1/2 If r₁(k) ≥ 1 (that is, k ≤ (p/2)) we also define { ()} r₁(k) + s s₁(k, t) = max s : ≤ t. s

Next, we denote for s ∈ N

∑ s s

( )
Φ( ˜ k, s) = Ψ(k, p i )Ψ(k, ps−i). i i=0

Also, we consider that Φ( ˜ k, 0) = 1.

Theorem 4. For any a ∈ F ∗ p we have

#{|x| : x ∈ V (k, t, a)} ≤ Φ( ˜ k, s + 1)

## where s = s₁(k, t).

Theorem 5. We have

#{|x| : x ∈ V (k, t, 1)} ≤ Φ( ˜ k, s)

## where s = s₁(k, t).

Theorems 1–5 can be useful only for very small k. For example, if k ≫ p δ with a fixed δ > 0 then the estimates given by these theo- rems are trivial. However, using ideas of their proofs we can estimate #V (k, t, a) non-trivially for very small subgroups G and and not too small k. In particular, if δ ∈ (0, 1/10) is fixed and k ≍ p δ then the following theorem is nontrivial for a certain range of t. Denote ⌊ ⌋ log(p/2) 1 r₂(k) = −. 8 log k 4

Theorem 6. Let s ∈ N. For any a ∈ F ∗ pwe have ( () ) −1 2 r + s #V (k, t, a) ≤ max 2Φ( ˜ k, s − 1), t s

## where r = r₂(k).

## We also have:

Theorem 7. Let s ∈ N. We have ( () ) −1 r + s #V (k, t, 1) ≤ max 2Φ( ˜ k, s − 1), t s

## where r = r₂(k).

We do not prove analogs of Theorem 6 and 7 for integer heights. However, notice that some estimates for #U (k, t, a) can be deduced using the trivial inequality #U (k, t, a) ≤ #V (k, t, a).

1.2. On solutions of systems of congruences. A general problem is to estimate, for given r, ai, ki, li(i = 1,..., r), the number of solutions of a system of congruences (1.3) aix
k i ≡ li+ yi(mod p)

in the box ∏ r ∗ (1.4) (x, y₁,..., yr)∈Fp× [1, Ni]. i=1 For integers 1 ≤ k₁ <... < kr< p − 1 which satisfy the conditions

(1.5) (ki, p − 1) < p 1−ε, 1 ≤ i ≤ r,

and

(1.6) (ki− kj, p − 1) < p 1−ε, 1 ≤ j < i ≤ r,

J. Bourgain [2] has established the following result. Lemma 8. Given r ∈ N and ε > 0, there is δ > 0 depending only on r and ε, such that for a sufficiently large prime p and 1 ≤ k₁ <... <
r kr< p − 1 satisfying (1.5) and (1.6), for (a₁,..., ar)∈Fp\ {0} the bound holds ∣ ∣ ∣ ()∣ ∣ ∑ 2πi () ∣ max r ∣∣ exp a₁x k 1 +... + arx k r ∣∣ < p1−δ. (a1,...,ar)∈Fp \{0} ∣ p ∣ x∈Fp

Remark 2. The condition (1.6) is essential, as for instance the example x − x (p+1)/2 shows.

Using standard arguments, one can deduce from Lemma 8 the fol- lowing.

Corollary 9. Given r ∈ N and ε > 0, there are δ > 0 and C, depending only on r and ε, with the following property. If p > C is a prime and 1 ≤ k₁ <... < kr< p − 1 satisfy (1.5) and (1.6) then for (a₁,..., ar) ∈ r Fp\ {0}, l₁,..., lr∈ Fp, and N₁,..., Nr∈ N, N₁,..., Nr≤ p, the number N of solutions of the system of congruences (1.3) satisfies the inequalities |N − N₁ · · · Nr/p r−1 | < p 1−δ.

In particular, we have nontrivial solutions if

N₁... Nr> p r−δ.

In [1, Theorem 17] the existence of solutions is proved under weaker restrictions on differences ki− kj, namely p (ki− kj, p − 1) < (1 ≤ j < i ≤ r) B

instead of (1.6), where B depends only on r and ε, which however are not enough for getting an upper estimate on the number of solutions of the same order N₁ · · · Nr/p r−1. Furthermore, the estimates for the number of solutions of two con- gruences are given in [1, Theorem 19] in a more precise form under the conditions 1−ε p − 1 (1.7) (ki, p−1) < p (i = 1, 2) and (k₁−k₂, p−1) <. 2 More precisely, for ∗ (1.8) a₁, a₂ ∈ Fp, l₁, l₂ ∈ Fp, N₁, N₂ ∈ N,

we define {} x ∈ F ∗ p : ∃(n₁, n₂) ∈ [1, N₁] × [1, N₂], I =k j. ajx ≡ lj+ nj(mod p) (j = 1, 2)

Then by [1, Theorem 19], for every ε > 0 there is η > 0, such that the following holds. If k₁, k₂ satisfy (1.7) then for 1 ≤ N₁, N₂ ≤ p and any δ ∈ (0, η) we have ()( ()) N₁N₂ 1−δ 2(k₁ − k₂, p − 1) (1.9) #I ≥ − Cp 1 − max, 5δ, p p − 1

where C > 0 is an absolute constant.

Remark 3. The estimate is nontrivial if δ < 1/5 and N₁N₂ > Cp 2−δ.

Thus, the bound (1.9) gives a nontrivial estimate for the number of solutions under very weak assumptions on k₁ − k₂. If (k₁ − k₂, p − 1) is essentially smaller than p then we can get a better lower estimate.

Theorem 10. There exists an absolute constant C > 0, and for every ε > 0 there is η > 0, such that the following holds. If ∆ ∈ N, k₁, k₂, η, satisfy (1.7) as well as

1≤N₁, N₂ ≤ p, ∆ ≤ p η,

then ()() N₁N₂ −1 −1 (1.10) #I ≥ − Cp∆ 1 − t max ∗ #V (∆, t, a), p a∈Fp

where p − 1 t =, (k₁ − k₂, p − 1)

Using Theorem 10 and Theorem 6 one can estimate the number of solutions of a system of two congruences from below. We give some related examples.

|1.3. Fixed points of the discrete logarithms.||||We consider some|
|---|---|---|---|---|
|exponential congruences which are related to studying fixed points of|||||
|the discrete logarithms in finite fields, see [6, 10, 14, 15, 16, 21]. For a|||||
|prime p we denote by F (p) the number of solutions of the congruence|||||
|(1.11)|g ≡ h|(mod p),|1 ≤ g, h ≤ p − 1,||
|with arbitrary integers g and h. conjectured that|||J. Holden and P. Moree [16] have||
|(1.12)||F (p) = (1 + o(1))p.|||
|It has been shown in [5] that F (p) = p + O(p||||) for a set of primes|

h

4/5+ε

of relative density 1. It is noted in [5, Bound (33)] that

F (p) ≤ (p − 1)τ (p − 1),

where τ (n) is the number of divisors of n ∈ N. Therefore () (log 2 + o(1)) log p (1.13) F (p) ≤ p exp. log log p

We note that in (1.13) and everywhere else in the paper, the argument of iterated logarithms is always assumed to be large enough so that the function is well-defined. Towards the conjecture (1.12), here we prove the following upper estimate for F (p).

Theorem 11. We have

## F (p) = O(p).

We remark that though obtaining an asymptotic formula for F (p) seems to be difficult, rather elementary arguments imply the lower bound

(1.14) F (p) ≥ p + O(p 3/4+o(1) ).

It is likely that the arguments of [5] can be used to get a better remain- der term in (1.14); we do not try to optimise it in this paper.

1.4. Notation. We recall that U = O(V), U ≪ V and V ≫ U are all equivalent to the statement that the inequality |U | ≤ c V holds with some constant c > 0. Sometimes we write U = Oλ(V), U ≪λV and V ≫λU to emphasise that the implied constant may depend on a certain parameter λ. We also write U ≍ V if U ≪ V ≪ U.

2. Distribution of Elements of Cosets of Small
Subgroups

2.1. Proof of Theorem 1. Take a maximal possible set
{x₀, x₁,..., xℓ} ⊆ Z

of multiplicatively independent elements of U (k, t, a). We claim that

## (2.1) ℓ ≤ s.

Indeed, let u₀ u₁ uℓ Y = {x₀ x₁... x ℓ ∈ Z : u₀,..., uℓ≥ 0, u₀ +... + uℓ= r}

where r = r₀(k). For any y ∈ Y the exponents u₀,..., uℓare uniquely defined due to multiplicative independence of x₀,..., xℓ. Therefore, () r + ℓ (2.2) #Y =. ℓ

Next, for any y ∈ Y we have |y| ≤ k r < p/2. Thus, different elements of y ∈ Z are different as elements of Fpas well. Finally, Y ⊆ a ℓ+1

G.
Hence, #Y ≤ t. Comparing this inequality with (2.2) and recalling the definition (1.2) of s₀(k, t) we get (2.1). Take the largest possible n so that pn≤ k and define the matrix 1≤j≤n A = (αi,j) 0≤i≤ℓ of exponents in the prime number factoizations ∏ n αi,j |xi| = p j, 0 ≤ i ≤ ℓ. j=1 By the choice of x₀,..., xs, the matrix A is of full rank ℓ + 1 and for any element ∏ n αj x = ± p j ∈ U (k, t, a) j=1 the vector (α₁,..., αn) is a linear combination of rows of the matrix A with rational coefficients. We take a non-singular (ℓ + 1) × (ℓ + 1) submatrix B of A. Let the columns of B correspond to prime numbers q₁ <... < qℓ+1. For any x ∈ U (k, t, a) we define b(x) = (β₁,..., βℓ+1) by β jβj+1 qj| x and qj∤ x, 1 ≤ j ≤ ℓ + 1.

We denote the rows of B by

bi= (βi,1,..., βi,ℓ+1), 0 ≤ i ≤ ℓ.

So, 1≤j≤ℓ+1 B = (βi,j) 0≤i≤ℓ.

We see that bi= b(xi). We claim that different elements |x| with x ∈ U (k, t, a) define differ- ent vectors b(x). Indeed, the vector b(x) determines rational numbers u₀,..., uℓso that ∑ ℓ b(x) = uibi. i=0 Then ∏ ℓ |x| = |xi| u i i=0 is also uniquely determined by b(x). It suffices to estimate the number of possible vectors b(x) with x ∈ U (k, t, a). We note that

∏ s+1 β (x) ∏ s+1 β (x) j j p j ≤ q j ≤ |x| ≤ k j=1 j=1

We now see that different elements |x| with x ∈ U (k, t, a) define differ- ent pℓ+1-smooth numbers, thus

#U (k, t, a) ≤ Ψ(k, pℓ+1).

## Using (2.1) completes the proof.

2.2. Proof of Theorem 2. Now we take a maximal possible set
{x₁,..., xℓ} ⊆ Z

of multiplicatively independent elements of U (k, t, a) with (x₀, xj) = 1 for j = 1,..., ℓ. The inequality (2.1) can be proved in a similar way. If u₀ u₁ us u₀ y = x₀ x₁... x s then the number |x₀| is determined as the largest power of |x₀| dividing y. The exponents u₁,..., uℓare uniquely defined due to multiplicative independence of x₁,..., xℓand the equality u₁ uℓ−u₀ x₁... x ℓ = ±yx₀.

The matrix 1≤j≤n A = (αi,j) 1≤i≤ℓ is defined by the equalities ∏ αi,j |xi| = p j, 1 ≤ i ≤ ℓ. j

The rest of the proof is the same as in Theorem 1.

2.3. Proof of Theorem 4. Similarly to the proof of Theorem 1 we take a maximal possible set
{x₀, x₁,..., xℓ} ∈ Q

of multiplicatively independent elements of V (k, t, a). Now we have to verify that

(2.3) ℓ ≤ s = s₁(k, t).

To do so, we define u₀ u₁ uℓ Y = {x₀ x₁... x ℓ ∈ Q : u₀,..., uℓ≥ 0, u₀ +... + us= r}

where r = r₁(k). The proof of (2.3) follows the proof of √(2.1). The distinction is that now for any y ∈ Y we have ‖y‖ ≤ k r < p/2, and thus different rational values of y with this condition get reduced to different elements of Fp. We also choose prime numbers q₁ <... < qℓ+1as in the proof of Theorem 1. Now we have to estimate the number of rational numbers of the form ∏ s+1 β j m = q j ∈ Q : ‖m‖ ≤ k. j=1 Denote ∏ β j J+= {j : βj≥ 0}, m+= q j ∈ N, j∈J+ ∏ −βj J−= {j : βj< 0}, m−= q j ∈ N. j∈J+ ( ℓ+1 ) So, m = m+/m−, m+≤ k, m−≤ k. For a fixed i = #J+there are i ways to select J+⊆ 1,..., ℓ + 1. As J+and J−have been chosen, there are at most Ψ(k, pi) possible values for m+and at most Ψ(k, pℓ−i+1) possible values for m−. Combining these estimates we complete the proof.

2.4. Proof of Theorem 5. We follow the proof of Theorem 4. Now we take a maximal possible set {x₁,..., xs} of multiplicatively independent elements of V (k, t, 1) and define
u₁ uℓ Y = {x₁... x ℓ ∈ Q : u₁,..., uℓ≥ 0, u₁ +... + uℓ≤ r}.

2.5. Proof of Theorems 6 and 7. We prove Theorems 6 and 7 si- multaneously. We take a maximal possible set {x₁,..., xℓ} of multiplicatively inde- pendent elements of V (k, t, 1). We consider separately two cases.

Case of ℓ < s. Assume that V (k, t, a) 6= ∅ and fix y₀ ∈V(k, t, a). Then for any y ∈ V (k, t, a) we have y = xy₀ for some x ∈ V (k², t, 1). By the arguments from the proof of Theorem 6 the number of elements x satisfying these conditions is at most 2Φ( ˜ k², ℓ) ≤ 2Φ( ˜ k², s − 1) as desired for Theorem 6. If a = 1 we take y₀ = 1 and we have x = y ∈ V (k, t, 1). This gives the bound #V (k, t, 1) ≤ 2Φ( ˜ k, s − 1) as desired for Theorem 7.

Case of ℓ ≥ s. Take the largest possible n so that pn≤ k. Define the matrix 1≤j≤n A = (αi,j) 1≤i≤ℓ by equalities ∏ n αi,j |xi| = p j, 1 ≤ i ≤ ℓ. j=1 By the choice of x₁,..., xs, the matrix A has rank ℓ and for any element

∏ n αj x = ± p j ∈V(k, t, 1) j=1

the vector a(x) = (α₁,..., αn) is a rational linear combination of rows of the matrix A. Equivalently, the vector (α₁,..., αn) belongs to the linear subspace Y over Q generated by a(xj), j = 1,..., ℓ. We now as- sume that the elements x₁,..., xnare chosen so that the parallelepiped P (x₁,..., xℓ) with edges a(xj), j = 1,..., ℓ has a maximal volume. We claim that for any integer vector (u₁,..., uℓ) 6= 0 we have

∏ ℓ u 1/2 j (2.4) ‖x‖ > k, x = x j ∈ Q. j=1

Indeed, assume that (2.4) does not hold. Without loss of generality, we can assume that |u₁| 6= 0. We consider a new system of multiplicatively independent elements of V (k, t, 1) obtained by replacing a number x₁ in the system (x₁,..., xℓ) by x². Then the volume of P (x², x₂,..., xℓ) is the volume of P (x₁,..., xℓ) multiplied by 2|u₁| > 1. This does not agree with the choice of (x₁,..., xℓ). So, (2.4) holds. Now we consider the set { ∏ ℓ 4uj Y = x j y : u₀,..., uℓ≥ 0, j=1 }

u₀ +... + uℓ≤ r, y ∈ V (k, t, 1) ⊆ Q,

where r = r₂(k). Using (2.4) and the inequality ‖y₁/y₂‖ ≤ k² for y₁, y₂ ∈V(k, t, 1), we deduce that different vectors (u₁,..., uℓ, y) define different elements of y. Therefore, () r₂ + ℓ (2.5) #Y = #V (k, t, 1). ℓ √ Next, for any y ∈ Y we have ‖y‖ ≤ k 4r0+1 < p/2. Thus, different rational values of y with this condition get reduced to different elements of Fp. Finally, Y ⊆ aG. Hence, #Y ≤ t. Comparing this inequality with (2.5) we get () () r₂ + ℓ r₂ + s t ≥ #V (k, t, 1) ≥ #V (k, t, 1). ℓ s

## This completes the proof.

3. Estimates for sets of smooth numbers
We need several estimates for Ψ(x, y). If y is small, we use the following result, see [13, Theorem 1.4]:

Lemma 12. Uniformly for x ≥ y ≥ 2, we have ( ()) 1 1 log Ψ(x, y) = Z 1 + O +, log y log log x

where () () log x y y log x Z = log 1 + + log 1 +. log y log x log y y

In particular, we have, see [13, Equation (1.14)]:

Corollary 13. For any α > 1 we have

Ψ(x, (log x) α ) = x 1−1/α+o(1) (x → ∞).

Moreover, for very small y the asymptotic formula for Ψ(x, y) is known, see [13, Theorem 1.5]:

Lemma 14. Uniformly for 2 ≤ y ≤ (log x) 1/2, we have ( ( 2 )) 1 ∏ log x y Ψ(x, y) = 1 + O. π(y)! log pj(log x) log y p j ≤y

Therefore:

Corollary 15. For any s ∈ N and x ≥ exp(p² s ) we have

Ψ(x, ps) ≪ (log x) s.

For large y we know the following estimate for Ψ(x, y), see [13, Corol- lary 1.3]:

Lemma 16. Let x ≥ y ≥ 2 and u = (log x)/ log y. For any fixed ε > 0 we have Ψ(x, y) = xu −(1+o(1))u, as y and u tend to infinity, uniformly in the range y ≥ (log x) 1+ε.

Moreover, in a smaller range an asymptotic formula for Ψ(x, y) is known, see [13, Theorem 1.1 and Corollary 2.3].

Lemma 17. Let x ≥ y ≥ 2 and u = (log x)/ log y. For any fixed ε > 0 we have ( ()) log(1 + u) Ψ(x, y) = xρ(u) 1 + O, log y uniformly in the range ( (5/3)+ε ) y ≥ exp (log log x),

where ρ(u) = exp(−u(log u + log log(u + 2)) + O(1)). is the Dickman function.

4. On solutions of systems of congruences
4.1. Discrepancy and exponential sums. We recall the notion of discrepancy which for a sequence of H points
H (4.1) Γ = (γ1,x,..., γm,x) x=1 in the m-dimensional unit cube, is defined as ∣ ∣ ∣ TΓ(B) ∣ ∆Γ= sup ∣∣ − |B|∣∣, B⊆[0,1)m H

where TΓ(B) is the number of points of the sequence Γ in the box

B = [α₁, β₁) ×... × [αm, βm) ⊆ [0, 1) m

of volume |B| and the supremum is taken over all such boxes. A link between the discrepancy and exponential sums has been es- tablished independently by Koksma [18] and Sz¨usz [20], see also [11, Theorem 1.21].

Lemma 18. For any integer L > 1 and sequence Γ of H points (4.1) the following bound holds ∣ ()∣ ∑ ∏ m∣H ∑ m∣ 1 1 1 ∣∑ ∣ ∆Γ≪m+ ∣ exp 2πi λ γj,x∣. L H |λj| + 1 ∣ ∣

|λ₁,...λ|∈Z j=1|j=1 j|
|---|---|---|
|0<|λ₁|+...+|λ||≤L||

mx=1 m

4.2. The proof of Theorem 10. Let
d = (k₁ − k₂, p − 1) and t = (p − 1)/d.

If (k₁ − k₂, p − 1) < p 1−ε/2 then the result follows from Corollary 9. So we assume that d ≥ p 1−ε/2. Write x = y t

z. For any z ∈ F
∗ p we denote

Iz= {y ∈ F ∗ p: y t z ∈ I}.

Then 1 ∑ (4.2) #I = #Iz. p − 1 ∗ z∈Fp

Fix z. Since y k 1 t ≡ y k 2 t (mod p), the condition x ∈ I can be written as

(4.3) ajy k 1 t z k j ≡ lj+ nj(mod p), nj∈ [1, Nj], j = 1, 2.

Now we denote ∗ k₂−k₁ Z = {z ∈ Fp: ‖a₂z /a₁‖ > ∆}.

To get a lower estimate for #I we take a sum over only z ∈ Z. First we estimate #Z. The multiset {z k 1 −k2 } is the subgroup G of ∗ Fpof order t, and each element of G has multiplicity d. Therefore, ( −1 ) (4.4) #Z = 1 − t |V (∆, t, a₂/a₁)| (p − 1).

Next, we estimate #Izfor z ∈ Z. We note that the condition z ∈ Z implies that λ₁a₁ + λ₂a₂z k 2 −k1 6≡ 0 (mod p) for 0 < max(|λ₁|, |λ₂|) ≤ ∆. By Lemma 8 we have ∣ ∣ ∣ ()∣ ∣ ∑ 2πi ∣ ∣ exp (y k 1 t z k 1 (λ₁a₁ + λ₂a₂z k 2 −k1 ) ∣ ≤ p1−δ ∣ p ∣ ∣ y∈Fp ∗∣

for some δ > 0 that depends only on ε. Thus by Lemma 18, applied with m = 2 and L = ∆, we obtain N₁N₂ ( 1−δ 2 ) #Iz= + O p/∆ + p (log ∆). p

We observe that for η ≤ δ/2 and ∆ ≤ p η we have 1−δ 2 p (log ∆) ≪ p/∆.

Recalling (4.2) and the bound (4.4) we complete the proof.

4.3. Applications of Theorem 10: some examples. We consider the cases when N₁, N₂ are comparable to p. In our examples we use notation from the statement of Theorem 10. Corollary 19. For any A₁ > 0, A₂ > 0 there exists some B such that if
A₂ log p N₁ ≥ A₁p, N₂ ≥ A₁p, t ≤ log log p then () N₁N₂ B #I ≥ 1 −. p t

Indeed, we assume that p is large enough. We take ∆ = [(log p) 2]. To estimate #V (∆, t, a) we apply Theorem 6 with s = 1.

Corollary 20. For any l ∈ N, A₁ > 0, A₂ > 0 there exists some B such that if

A₂(log p) l N₁ ≥ A₁p, N₂ ≥ A₁p, t ≥ log log p

then ( l ) N₁N₂ B(log log p) #I ≥ 1 − l. p (log p)

Indeed, we assume that p is large enough. We take ∆ = [(log p) l+1]. To estimate #V (∆, t, a) we apply Theorem 6 with s = l observing that, due to Corollary 15, we have Φ( ˜ x, s − 1) ≪ s(log x) s−1 for x ≥ 2. If t is large one can use the following estimate.

Corollary 21. For any η ∈ (0, 1/2], ε > 0, A₁ > 0, A₂ > 0 there exists some B such that if t ≤ p η and

## N₁ ≥ A₁p, N₂ ≥ A₁p

then ( (1+ε)/l ) N₁N₂ log p + t #I ≥ 1−B p t

## where l = ⌊1/(2η)⌋.

Proof. Again, we assume that p is large enough. We take ∆ = [t/2] and denote

A = {(u/v) : u ∈ Z, v ∈ N, |u| ≤ ∆, v ≤ ∆,

∃x ∈ aG vx ≡ u (mod p)}.

By the definition of V (∆, t, a), we can associate with any element x ∈ V (∆, t, a) a rational number u/v ∈ A such that vx ≡ u (mod p). Thus,

(4.5) #A ≤ #V (∆, t, a). √ Actually, the equality in (4.5) holds since ∆ ≤ p/2. Now consider the set

A

(l) = {a₁... al: a₁..., al∈ A}.
By [5, Corollary 3] we have

(4.6) #A

(l) ≫ #A
l−ε

where the implied constant in ≫ depends on l and ε. On the other hand, any element of A √

(l) has the form u/v, u ∈ Z, v ∈ N, |u| ≤ ∆
l, v ≤ ∆ l. Since ∆ l ≤ p/2, distinct element of A

(l) are distinct as
elements of Fpas well. Considering A

(l) as a subset of Fpwe see that
A

(l) ⊆ a l
G. Therefore,
(4.7) #A

(l) ≤ t.
## Inequalities (4.5), (4.6) and (4.7) imply

#V (∆, t, a) ≪ t (1+ε)/l.

The corollary follows from this estimate and Theorem 10.

5. Fixed points of the discrete logarithms
5.1. Preparations. For any divisor d of p − 1 and k = (p − 1)/d we define the sets ∗
{ k k } X (k, p) = x : 1 ≤ x ≤ k, (x, k) = 1, x ≡ (−k) (mod p), { k k } X (k, p) = x : 1 ≤ x ≤ k, x ≡ (−k) (mod p), Let T (d, p) = #X ∗ (k, p). It is known that ∑ (5.1) F (p) = dT (d, p), d|p−1

## see [16, Equation (5)].

Lemma 22. We have ∑ T ((p − 1)/h, p) ≤ #X (k, p). h|k

Proof. For h | k we define the set

k ∗ X (k, h, p) = X (h, p). h

Clearly,

(5.2) #X (k, h, p) = #X ∗ (h, p) = T ((p − 1)/h, p).

For x ∈ X ∗ (h, p) we have ()k()k()k kx k ( h )k/h k ( h )k/h k = x ≡ (−h) = (−k) (mod p). h h h

Therefore, the sets X (k, h, p) are subsets of X (k, p). Moreover, these sets are disjoint since for x ∈ X (k, h, p) we have (x, k) = h/k. Applying (5.2) we complete the proof.

We use the following estimate for T (d, p), see [5, Bound (39)] with ν = 3.

Lemma 23. We have ( −4/3 1/3 ) o(1) T (d, p) ≤ d p + (p/d) (p/d).

Following [5] we denote () log p D = p exp −4 log log p

(we always assume that p is large enough). Then we have ∑ (5.3) dT (d, p) = p + o(p), d|p−1, d≤D

as p → ∞, see [5, Section 5]. It is convenient for us to take a sum over

k. The identity (5.1) can be rewritten as
∑ T ((p − 1)/k, p) (5.4) F (p) = (p − 1). k k|p−1

We now define the sums ∑ T ((p − 1)/k, p) Sp(K, L) =. k k|p−1, K≥k>L

and denote () log p K₁ = exp 4, log log p (

0.4 )
K₂ = exp log p), ( 7 ) K₃ = exp (log log p)

So we see from (5.4) that

F (p) = (p − 1)(Sp(p − 1, K₁)+Sp(K₁, K₂) (5.5) + Sp(K₂, K₃) + Sp(K₃, 0)).

Inequality (5.3) immediately implies

(5.6) Sp(p − 1, K₁) = 1 + o(1),

as p → ∞. So, to prove Theorem 11 we have to estimate the sums Sp(K₁, K₂), Sp(K₂, K₃) and Sp(K₃, 0). Our main tools are Theorem 2 and estimates for sets of smooth numbers. Besides, for the sum Sp(K₃, 0) we use some arguments which stem from functional analysis.

5.2. Preliminary estimates. We recall the definitions (1.1) and (1.2) of the functions r₀(k) and s₀(k, t). By Lemma 22, Theorem 2 in this case can be rewritten as follows: Corollary 24. We have
∑ T ((p − 1)/h, p) ≤ #X (k, p) ≤ Ψ(k, ps) h|k

## where s = s₀(k, k).

By the prime number theorem we have () pjj (5.7) = j + O. log pjlog j

It is easy to estimate the number of small divisors of a positive integer in terms of the Ψ(x, y) function. Moreover, we need to estimate the number of products of a small divisor of a fixed number by a small smooth number. For m ∈ N, m ≥ 2, y > 0, and z > 0 by τ (m, y, z) we denote the number of numbers dl ≤ z where d is a divisor of m and l is an y-smooth number. Several estimates on τ (m, 1, z) have recently been given in [12]. In particular our next estimate for y = 1 is essentially [12, Bound (7)].

Lemma 25. We have τ (m, y, z) ≤ Ψ(z, q) where q is the largest prime number with ∏ ℓ ≤ m. y<ℓ≤q ℓ prime

Proof. Let D be the set of divisors d of m such that all prime divisors of d are greater than y. Thus, we have to estimate the number of numbers dl ≤ z where d ∈ D and l is an y-smooth number. Let q₁ < q₂ < · · · < qJbe the prime divisors of m that are greater than y, and let p˜1< p˜2<... be the primes greater than y. We associate with any number dl where l is y-smooth, d ∈ D and

∏ J αj d = q j j=1 the number ∏ J αj l p˜ j ≤ dl, j=1 which is clearly q-smooth. Since this map is injection, the result now follows.

Corollary 26. We have τ (m, 1, z) ≤ Ψ(z, q) where q is the largest prime number with ∏ ℓ ≤ m. ℓ≤q ℓ prime

5.3. Some tools from functional analysis. Finally, we also need the following statement which is essentially based on linear algebra. Let X be a linear space of real sequences x = (xq)q∈P, finitely supported on the set of primes P. Define ∑
H(x) = |xq| log q. q∈P Also for a set Q ⊆ P we use πQto denote the coordinate restriction on the sequences of X, that is for x = (xq)q∈P∈ X we have

## πQ(x) = (xq)q∈Q.

## We have the following:

Lemma 27. Let F ⊆ X be a finite whose elements have integer coor- dinates. Let a positive integers s, L, M be such that L ≥ M;

(i) all elements of F generate a linear subspace 〈F 〉 of X of di- mension dim〈F 〉 ≤ s;

(ii) H(x) < L for x ∈ F; (iii) for any subset Q ⊆ P with ∑ (5.8) log q < M q∈Q

the sequences πP\Qis one-to-one on F. Then #F < (cL/M) s

## for some absolute constant c.

Proof. We take a sufficiently large prime q₀ and let X₀ be (a finitely dimensional) space of all real sequences x = (xq)q∈P0where P₀ = {q ∈ P, q ≤ q₀}. We require that q₀ is so large that all elements of F are supported on P₀. Thus, we can consider F as a subset of X₀. Reduction the lemma to a finite dimensional subspace is caused by the using of the Hahn-Banach separation theorem which has a simpler form in the finite dimensional case. Denote

B = {B ⊆ P₀ : #B ≤ s, πBis one-to-one on F }

We see from the condition (i) that B 6= ∅. Moreover if Q ⊆ P satis- fies (5.8) then there exists B ∈ B with B ∩ Q = ∅. Indeed, by (iii), πP\Qis one-to-one map from F to G = πP\Q(F). Since by (i) the lin- ear subspace 〈G〉 = πP\Q(〈F 〉) of X₀ is of dimension at most s, there is B ⊆ P \ Q with #B ≤ s and such that πBis one-to-one on 〈G〉. Hence πBis one-to-one on G and F. Let conv B be the convex hull in X₀ of characteristic functions of all possible sets treated as elements of B ∈ B. We claim that there exists an element β = (βq)q∈P∈ conv B such that s (5.9) 0 ≤ βq< 2 log q, q ∈ P. M Indeed, assume that it is false. Define another convex subset of X₀: s A = {(xq)q∈P,q≤q0: xq< 2 log q}. M By our assumption, the convex sets A and conv B are disjoint; also, A is an open set. Therefore, we can apply the Hahn-Banach separation theorem, see [19], and conclude the existence of a nonzero sequence (µq)q∈Psuch that ∑ S = sup µqxq (xq)∈A q∈P

satisfies ∑ ∑ sup µqxq≤ inf µqxq. (xq)∈A q∈P (xq)∈conv B q∈P

and in particular is finite. Furthermore, since S is finite we also see that µq≥ 0 for all q. Hence ∑ s S = 2 µqlog q > 0. M q∈P

## Now we define a nonnegative sequence

(λq) = (µq/S). q∈P

Then we have ∑ M (5.10) λqlog q ≤ 2s q∈P

and ∑ (5.11) min λq≥ 1. B∈B q∈B

We now take {} 1 Q = q ∈ P : |λq| > 2s for which by (5.10) we have (5.8). Thus there exists B ∈ B with B ∩ Q = ∅. We have ∑ 1 1 |λq| ≤ #B ≤ 2s 2 q∈B

contradicting (5.11). This proves the existence of β = (βq)q∈P∈ conv B satisfying (5.9). It follows from the condition (ii) and the inequality (5.9) that ∑ ∑ s sL |xq|βq< 2 |xq| log q ≤ 2. M M q∈P q∈P

Therefore ∑ ∑ sL |xq|βq< 2 #F. M x∈F q∈P Since β ∈ conv B, by the convexity there is B ∈ B with ∑ ∑ sL |xq|<2 #F. M x∈F q∈B

Hence there is a set F₀ ⊆ F such that 1 (5.12) #F₀ ≥ #F 2 and for every x ∈ F₀ we have ∑ 4SL (5.13) |xq| ≤. M q∈P

Since B ∈ B, the map πBis one-to-one on F₀. Moreover, xq∈ Z for x ∈ F. Therefore, from (5.12) and (5.13) we derive () ⌈4sL/M ⌉ + s #F ≤ 2#F₀ = 2πB(F₀)<2 s

## and the result follows.

5.4. Estimating Sp(K₁, K₂). Lemma 28. We have
Sp(K₁, K₂) = o(1),

## as p → ∞

Proof. By Lemma 23, we have ∑ T ((p − 1)/k, p) k k|p−1, K₂<k≤K₁ (5.14) ∑ ∑ 1/3+o(1) −1/3 −2/3+o(1) ≤ k p + k. k|p−1, k|p−1, K₂<k≤K₁ K₂<k≤K₁

The first sum can be estimated trivially: ∑ ∑ k 1/3+o(1) p −1/3 ≤ k 1/3+o(1) p −1/3

k|p−1, K₂<k≤K₁ (5.15)K 2 <k≤K1 (4/3)+o(1) −1/3 ≤ K₁ p = o(1).

Next, ∑ ∑ k −2/3+o(1) ≪ k −0.65

k|p−1, k|p−1, K₂<k≤K₁ K₂<k≤K₁ ∑ = k −0.65 (τ (p − 1, k) − τ (p − 1, k − 1)). K₂<k≤K₁

By partial summation, ∑ k −2/3+o(1)

k|p−1, (5.16) K2<k≤K1 ∑ ≪ k −1.65 τ (p − 1, k) + K 1−0.65 τ (p − 1, K₁). K₂<k≤K₁

Define q as the largest prime q so that ∏ (5.17) ℓ ≤ p − 1. ℓ≤q ℓ prime

By (5.7) we have

(5.18) q = log p + o(log p).

Therefore, q ≤ (log k)

2.6 for k > K₂. Using Lemma 26 and Corollary 13
we get τ (p − 1, k) ≪ k

0.62 (k > K₂).
Plugging in this estimate to (5.16) we conclude that ∑ (5.19) k −2/3+o(1) = o(1). k|p−1, K₂<k≤K₁

Now the result follows from (5.14), (5.15) and (5.19).

5.5. Estimating Sp(K₂, K₃). Lemma 29. We have
Sp(K₂, K₃) = o(1),

## as p → ∞

Proof. For any integer K ∈ (K₃, K₂] we estimate ∑ T ((p − 1)/k, p) (5.20) S(K) =. k k|p−1, K/e<k≤K

By Corollaries 24 and 26, we have

## (5.21) S(K) ≤ 2Ψ(K, ps)Ψ(K, q)/K.

where r = r₀(K), s = s₀(K, K) and the prime q is defined by (5.17). To estimate s we use a simple inequality () r + s s (5.22) ≥ (r/s). s

0.6 0.4
For K ≤ K₂ we have r ≫ (log p). Take s₀ = ⌊(log p) ⌋. Then we have, by (5.22), () r + s₀

0.2+o(1)(log p)0.4
≥ (log p) > K. s₀

Consequently, s ≤ s₀ = o(r) and () () r + s r + s + 1 s+o(s) s+o(s) (5.23) = (r/s) and = (r/s) s s + 1

Since r/s₀ ≤ r₀/s ≤ r we have

log(r/s) ≍ log r ≍ log((log p)/ log K),

and thus we get the order for s

log K s ≍ log((log p)/ log K)

Thus, for K ≤ K₂ we have

log(r/s) = log r − log s = (1 + o(1)) (log log p − 2 log log K).

Hence, from (5.23) and the inequalities () () r + s r + s + 1 ≤ K < s s + 1

we obtain an asymptotic formula for s:

log K (5.24) s = (1 + o(1)) + O(1) as K≤K₂. log log p − 2 log log K

(Note the term O(1) is included to have a uniform estimate for 2 ≤ K≤K₂, rather than only in the range K₃ < K ≤ K₂). Using that log(1 + α) ≤ α for any α > 0, and that s → ∞ for K≥K₃, we now conclude from Lemma 12 that ( ()) pslog K log Ψ(K, ps) ≤ (1 + o(1)) 1 + log 1 +. log psps

Next, by (5.24),

log K log K ≤ ≤ (1 + o(1)) log log log p pss

thus, by the prime number theorem, ps = s + o(s). log ps

## Using (5.24) again, we deduce

log K log Ψ(K, ps) ≤ (1 + o(1)) log log log p log log p − 2 log log K (5.25) 5 log K ≤ (1 + o(1)) log log log p. log log p

Using Lemma 16 and (5.18) we get

log K log K log Ψ(K, q) ≤ log K − (1 + o(1)) log. log log p log log p

Thus, for K ≥ K₃ we have the inequality

6 log K (5.26) log Ψ(K, q) ≤ log K − (1 + o(1)) log log log p. log log p

## Combining (5.25) and (5.26) gives

log K log Ψ(K, ps) + log Ψ(K, q) ≤ log K − (1 + o(1)) log log log p log log p log K₃ ≤ log K − (1 + o(1)) log log log p log log p ≤ log K − (1 + o(1))(log log p) 6 log log log p.

Therefore, by (5.21), S(K) ≪ (log p) −2. Observing that the sum Sp(K₂, K₃) does not exceed the sum of O(log p) of sums Sp(K) with K₃ < K ≤ K₂, we complete the proof.

5.6. Estimating Sp(K₃, 0). Lemma 30. We have
## Sp(K₃, 0) = O(1).

Proof. Since X (k, p) = ∅ for k k < p/2 we can always assume that k is large enough. For K ≤ K₃ we estimate the following sums similar to ones given by (5.20): ∑ T ((p − 1)/k, p) (5.27) S(K) =, k k|p−1, K/V <k≤K

where

(5.28) V = (log p)

0.01.
As before, we put s = s₀(K, K).

By (5.24), we have log s ≤ log log K − 1. Also, log r ≥ log log p − log log K − 2. Therefore,

log K s ≤ log log p − 2 log log K (5.29) ( ()) log log log p ≤ u˜ 1 + O + O(1), log log p

where

log K (5.30) u˜ =. log log p

Identify an integer x given by its prime number factorisation ∏ x = q σ q

q∈P

with the sequence (σq)q∈P. Then the set X (k, p) becomes a subset F of X of Section 5.3. As can be seen from the proof of Theorem 1 (see (2.1)) it satisfies the condition (i) of Lemma 27. Clearly, it also satisfies the condition (ii) of Lemma 27 with L = log K. We now fix some M with 1 < M < log K (to be chosen later). Let Kg be the set of “good” k ≤ K for which the condition (iii) of Lemma 27 also holds for X (k, p). Then the bound of Lemma 27 yields that for k ∈ Kgwe have ()s log K (5.31) #X (k, p) ≤ c M

for some absolute constant c > 0. Let Kbbe the set of the remaining “bad” k ≤ K for which the condition (iii) of Lemma 27 fails. Now we define a list (a multiset) L of integers m ∈ (K/V, K]. For any k ∈ (K/V, K] and for any l ≤ K/k we write kl as many as T ((p −

1)/k, p) times. Thus, we have
⌊ ⌋ ∑ K #L = T ((p − 1)/k, p). k k|p−1, K/V <k≤K

Hence, ∑ T ((p − 1)/k, p) −1 (5.32) ≤ 2K #L. k k|p−1, K/V <k≤K

For any m ≤ K the number of occurrences of m in L is, by Lemma 22, ∑ T ((p − 1)/k, p) ≤ #X ((p − 1, m), p). k|(p−1,m), K/V <k≤K

We say that m is “good” if (p − 1, m) is “good”, and m is “bad” if (p − 1, m) is “bad”. We split L into the sublists Lgand Lbformed by “good” and “bad” elements, respectively. We have ⌊ ⌋ ∑ K #Lb= #X (k, p). k k|p−1, K/V <k≤K, k∈Kb

Therefore,

(5.33) #Lb≤ KΣb(K),

where ∑ #X (k, p) Σb(K) =. k k|p−1, K/V <k≤K k∈Kb

We now estimate Σb(K). We assume that k ∈ Kb. Then for some set Q ⊆ P satisfying (5.8) and distinct integers x₁, x₂ ∈ X (k, p) for the rational number γ = x₁/x₂ we have ∏ (5.34) γ = q σ q, σq∈ Z. q∈Q

Since x₁, x₂ ∈ [1, k] ⊆ [1, K], we have ∑ (5.35) |σq| log q ≤ 2 log K. q∈Q

Fix an arbitrary set Q satisfying (5.8) and estimate the number N of rational numbers γ satisfying (5.34) and (5.35). For some real parameter τ > 0 we partition Q as Q = Q₁ ∪Q₂ where Q₁ = Q ∩ [1, e τ]. A crude estimate gives the bound

N≤N₁N₂

where {} ∑ N₁ = # (σq)q∈Q1: |σq| ≤ 2 log K; q∈Q₁ {} ∑ 2 log K N₂ = # (σq)q∈Q2: |σq| ≤. τ q∈Q₂

Since, trivially, #Q₁ ≤ e τ and by (5.8) we also have #Q₂ < M/τ, we derive ()M/τ e τ log K N ≤ (4 log K + 1) 4 + 1. τ

Taking τ = 0.6 log M we obtain

N < (log K) 2M/ log M,

provided that K is large enough. Clearly, there are at most e M possible sets Q satsifying (5.8). There- fore, we see that there is a finite set U ⊆ Q (independent of k ≤ K) of cardinality

#U ≤ e M (log K) 2M/ log M

such that if k ∈ Kbthen there are two distinct integers x₁, x₂ ∈ X (k, p) with x₁/x₂ ∈ U. Let r be the multiplicative order of x₁/x₂ modulo p. Since p | x r1 − x r2

and 1 ≤ x₁, x₂ ≤ k we derive p ≤ k r. Hence for k ≤ K ≤ K₃ we have

log p 1/2 r ≥ > (log p). log k

Let R be the subset of all multiplicative orders modulo p that are greater than (log p) 1/2 of all rational number γ ∈ U. Clearly

(5.36) #R ≤ #U ≤ e M (log K) 2M/ log M.

From the definition of X (k, p) we see that x k 1 ≡ x k 2 (mod p). So if r is the multiplicative order of x₁/x₂ then r | k. Thus if k ∈ Kbthen k ≡ 0 (mod r) for some r ∈ R. Thus, the contribution Σb(K) to S(K) from “bad” k is

∑ #X (k, p) ∑ ∑ #X (k, p) Σb(K) = ≤. k k k|p−1, r∈R k|p−1, K/V <k≤K K/V <k≤K k∈Kbr|k

Applying Corollary 24 and then Corollary 26, we derive V Ψ(K, ps) ∑ Σb(K) ≤ τ ((p − 1)/r, K/r) K r∈R r|p−1 (5.37) V Ψ(K, ps) ∑ ≤ Ψ(K/r, q) K r∈R r|p−1

where, as before, the prime q is defined by (5.17). As we have noticed, only the values of k with k k ≥ p/2 are of interest. So we can always assume that log p K ≥. 2 log log p In particular for the parameter u˜ given by (5.30) we have ˜u ≫ 1. We also see from (5.29) that ( ()) ps1 ≤ u˜ 1 + O. log pslog(˜u + 1)

So, to estimate Ψ(K, ps) we use Lemma 12, where we see that the corresponding values of Z satisfies the inequality ( ()) pslog K Z ≤ 1 + log 1 +. log psps

We also note that log K log K log log p log log p ≫ = ≫. psu˜ log(˜u + 1) log(˜u + 1) log log log p Therefore () pslog K Z ≤ 1 + log + o(1) log psps ( ())() 1 log K = ˜u 1 + O log + O(1) log(˜u + 1) u˜ log(˜u + 1) ( ())() 1 log log p = ˜u 1 + O log + O(1). log(˜u + 1) log(˜u + 1)

We now see from Lemma 12 that ( ())() 1 log log p log Ψ(K, ps) ≤ u˜ 1 + O log + O(1). log(˜u + 1) log(˜u + 1)

from which we derive ( ()) log log p log log log p (5.38) log Ψ(K, ps) ≤ u˜ log + O. log(˜u + 1) log(˜u + 1)

To estimate Ψ(K/r, q) for r ≥ r₀ where r₀ = (log p) 1/2 we write

## Ψ(K/r, q) ≤ Ψ(K/r₀, q).

Then, using (5.18), for log(K/r₀) u =, log q we obtain u = ˜u − 1/2 + o(1).

## Now Lemma 17 yields the estimate

K K −u˜ (5.39) Ψ(K/r, q) ≤ Ψ(K/r₀, q) ≪ ρ(˜u − 1/2 + o(1)) ≪ u˜. r₀ r₀

Substituting (5.38) and (5.39) in (5.37), we derive

V #R Σb(K) ≤ exp(ξ) r₀

where ( ()) log log p log log log p ξ = u˜ log − log(˜u + 1) + O log(˜u + 1) log(˜u + 1) ( ()) log log p log log log p = u˜ log + O. u˜ log(˜u + 1) log(˜u + 1)

Considering the cases u˜ ≤ (log log p) 1/3 and u˜ > (log log p) 1/3 sepa- rately, we see that

log log log p ( 1/2 ) u˜ = O (log log p) + ˜u. log(˜u + 1)

Thus

Σb(K ) ≤ V #R(log p) −1/2+o(1) ( ()) (5.40) log log p exp u˜ log + C u˜ log(˜u + 1)

for some absolute constant C > 1. Considering the cases u˜ ≤ U₁, U₁ < u˜≤U₂ and ˜u > U₂ separately, where

log log p 2C log log p U₁ = 2 and U₂ = e, (log log log p) log log log p

we see that () log log p log log p log log log log p u˜ log + C ≪ = o(log log p). u˜ log(˜u + 1) log log log p

So inserting this bound in (5.40) and recalling (5.28) and (5.36) we arrive to the estimate

Σb(K) ≤ e M (log K) 2M/ log M (log p) −0.49+o(1)

Taking

(5.41) M = 10 −2 log log p

## and recallinq (5.33) we finally derive

(5.42) #Lb≪ K(log p) −1/3.

To estimate #Lgwe observe that for any “good” m the number of occurencies of m in L is estimated by the bound (5.31) which with M given by (5.41) becomes s #X ((p − 1, m), p) ≤ (c₀u˜)

where c₀ = 100c. The multiset L contains only elements from the set

L={dl ≤ K : d | p − 1, l ≤ V}.

Hence, s (5.43) #Lg≤ (c₀u˜) #L.

We can estimate #L by Lemma 25 as

(5.44) #L ≤ Ψ(K, q∗),

where q∗ is the largest prime number with ∏ ℓ ≤ p − 1. V <ℓ≤q∗ ℓ prime By the prime number theorem, ∏ ℓ ≤ pe O(V). ℓ≤q∗ ℓ prime

Using the pirme number theorem again and (5.28) we get ( O(V) ) q∗ ≤ (1 + o(1)) log pe = (1 + o(1)) log p.

By Lemma 17 we have

Ψ(K, q∗) ≪ Kρ(w) = K exp (−w(log(w + 1) + log log(w + 2) + O(1))),

where log K −1/6 w = ˜u = = ˜u(1 + o(1/ log log p)) = ˜u(1 + o(˜u)). log q∗

Therefore,

Ψ(K, q∗) ≪ Kρ(w) = K exp (−u˜(log(˜u + 1) + log log(˜u + 2) + O(1))).

Combining this inequality with (5.43) and (5.44) we get () 1 (5.45) #Lg≪ K exp − u˜ log log(˜u + 2). 2

We now see from (5.32), (5.42), and (5.45) that () ∑ T ((p − 1)/k, p) 1 ≪ (log p) −1/3 + exp − u˜ log log(˜u + 2). k 2 k|p−1, K/V <k≤K

Taking the sum over K = (log p) ν/100, 100 ≤ ν ≤ 100(log log p) 6 with u˜ = ν/100 and for K = K₃ with u˜ = (log log p) 6 we conclude the proof.

5.7. Proof of Theorem 11. Theorem 11 follows immediately from the equation (5.5), the asymptotic formula (5.6) and Lemmas 28, 29 and 30.
5.8. Lower bound. To prove (1.14) we recall that for any d | p − 1 we have
() 1 p − 1 ( 1/2+o(1) ) T (d, p) = ϕ + O p, d d

where ϕ(k) is the Euler function, see [16, Proposition 4.3(a)]. Thus for any D, we derive from (5.1) that () ∑ ∑ p − 1 () 1/2+o(1) (5.46) F (p) ≥ dT (d, p) = ϕ + O Dp. d d|p−1 d|p−1 d≤D d≤D

Using the trivial bound ϕ(k) ≤ k we now obtain () () ∑ p − 1 ∑ p − 1 () 1+o(1) −1 (5.47) ϕ = ϕ + O p D. d d d|p−1 d|p−1 d≤D

Also, it is known that () ∑ p − 1 (5.48) ϕ = p − 1. d d|p−1

Taking D = p 1/4, we see that (5.46), (5.47) and (5.48) imply (1.14).

5.9. Estimates for almost all primes. Take an arbitrary increasing function g : R+→ R+such that g(u) → ∞ as u → ∞. It is easy to see from the proof of Lemma 30 that
## S(K₃, K₄) = o(1)

where g(p)/3 K₄ = (log p). Combining this with Lemmas 28 and 29, we get ∑ T ((p − 1)/k, p) = 1 + o(1). k k|p−1, k>K₄ Therefore, taking ˜g(x)/3 K4= (log x) for a sufficiently large x, by the arguments from [1, Section 5] we con- clude that the conjecture (1.12) of J. Holden and P. Moree [16] holds for all but at most ∑ ∑ ∑ ˜g(x) E(x) ≤ 1≪K = (log x) 43 k−(−j)k k≤K˜4j≤k p|k

primes p ≤ x, which substantially improves the bound () log x E(x) ≪ exp 12. log log x

## from [5, Section 5].

Acknowledgement

The research was carried out while the second author was visiting the Institute for Advanced Study; the hospitality and excellent working conditions of this institution are gratefully appreciated. The research of S. K. was supported in part by Grant N. 11-01-00329 from the Russian Fund of Basic Researches and that of I. S. by ARC grant DP1092835.

References

[1] E. Bombieri, J. Bourgain and S. V. Konyagin, Roots of polynomials in sub- groups of Fp ∗and applications to congruences, Int. Math. Res. Notices, 2009 (2009), Art. ID rnn 802, 1–33. [2] J. Bourgain, Mordell’s exponential sum estimate revisited, J. Amer. Math. Soc. 18 (2005), 477–479. [3] J. Bourgain, On the distribution of the residues of small multiplicative sub- groups of Fp, Israel J. Math. 172 (2009), 61–74.

[4] J. Bourgain and M. Z. Garaev, On a variant of sum-product estimates and explicit exponential sum bounds in prime fields, Math. Proc. Cambridge Phil. Soc., 146 (2009), 1–21. [5] J. Bourgain, S. V. Konyagin and I. E. Shparlinski, Product sets of rationals, multiplicative translates of subgroups in residue rings and fixed points of the discrete logarithms, Int. Math. Res. Notices, 2008 (2008), Art. ID rnn 090, 1–29. [6] M. Campbell and C. Pomerance, Explicit estimates on some problems concern- ing primitive roots, Preprint, 2002. [7] T. H. Chan and I. E. Shparlinski, On the concentration of points on modular hyperbolas and exponential curves, Acta Arith., 142 (2010), 59–66. [8] J. Cilleruelo and M. Z. Garaev, Concentration of points on two and three di- mensional modular hyperbolas and applications, Preprint, 2010 (available from [http://arxiv.org/abs/1007.1526](http://arxiv.org/abs/1007.1526)). [9] J. Cilleruelo and J. Jim´enez Urroz, The hyperbola xy = N, J. Th´eorie des Nombres of Bordeaux, 12 (2000), 87–92. [10] C. Cobeli and A. Zaharescu, An exponential congruence with solutions in prim- itive roots, Rev. Roumaine Math. Pures Appl., 44 (1999), 15–22. [11] M. Drmota and R. Tichy, Sequences, discrepancies and applications, Springer- Verlag, Berlin, 1997. [12] D. Grigoriev and G. Tenenbaum, A low complexity probabilistic test for integer multiplication, J. Complexity, 26 (2010), 263–267. [13] A. Hildebrand and G. Tenenbaum, Integers without large prime factors, J. Th´eorie des Nombres de Bordeaux, 5 (1993), no. 2, 411–484. [14] J. Holden, Fixed points and two cycles of the discrete logarithm, Lect. Notes in Comp. Sci., Springer–Verlag, Berlin, 2369 (2002), 405–416. [15] J. Holden and P. Moree, New conjectures and results for small cycles of the discrete logarithm, High Primes and Misdemeanours: Lectures in Honour of the 60th Birthday of Hugh Cowie Williams, Fields Institute Communications, 41 (2004), Amer. Math. Soc., 245–254. [16] J. Holden, P. Moree, Some heuristics and results for small cycles of the discrete logarithm, Math. Comp. 75 (2006), 419–449. [17] S. V. Konyagin and I. E. Shparlinski, Character sums with exponential func- tions and their applications, Cambridge Univ. Press, Cambridge, 1999. [18] J. F. Koksma, Some theorems on diophantine inequalities, Math. Centrum Scriptum no. 5, Amsterdam, 1950. [19] W. Rudin, Functional analysis, McGraw-Hill Science/Engineering/Math,

1991.
[20] P. Sz¨usz, On a problem in the theory of uniform distribution, Comptes Rendus Premier Congr`es Hongrois, Budapest, 1952, 461–472 (in Hungarian). [21] W. P. Zhang, On a problem of Brizolis, Pure Appl. Math., 11 (1995), suppl., 1–3 (in Chinese).

School of Mathematics, Institute for Advanced Study, Princeton, NJ 08540, USA E-mail address : bourgain@math.ias.edu

Steklov Mathematical Institute, 8, Gubkin Street, Moscow, 119991, Russia E-mail address : konyagin@mi.ras.ru

Department of Computing, Macquarie University, North Ryde, Syd- ney, NSW 2109, Australia E-mail address : igor.shparlinski@mq.edu.au
