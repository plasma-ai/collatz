ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2

MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

Abstract. In this paper, we find all all integers c having at least two repre- sentations as a difference between a Fibonacci number and a power of 2.

1. Introduction
Let {Fn}n≥0be the sequence of Fibonacci numbers given by F₀ = 0, F₁ = 1 and

Fn+2= Fn+1+ Fnfor all n ≥ 0.

Its first few terms are

1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181,...

In 1936 (see [6, 7]), Pillai showed that if a and b are coprime then there exists c₀(a, b) such that if c > c₀(a, b) is an integer, then the equation c = a x − b y has at most one positive integer solution (x, y). In the special case (a, b) = (3, 2) which was studied before Pillai by Herschfeld [3, 4], Pillai conjectured that the only integers c admitting two representations of the form 3 x − 2 y are given by

1 = 3 − 2 = 3 2 − 2 3, −5 = 3 − 2 3 = 3 3 − 2 5, −13 = 3 − 2 4 = 3 5 − 2 8.

This was confirmed by R. J. Stroeker and Tijdeman in 1982 (see [8]). Here we study a related problem and find all positive integers c admitting two representations of the form Fn− 2 m for some positive integers n and m. We assume that representa- tions with n ∈ {1, 2} (for which F₁ = F₂) count as one representation just to avoid trivial “parametric families” such as 1 − 2 m = F₁ − 2 m = F₂ − 2 m, and so we always assume that n ≥ 2. Notice the solutions

1 = 5 − 4 = 3 − 2(= F − 2 2 = F − 2 ), 1

# arXiv:1707.07229v1 [math.NT] 22 Jul 20175 4

−1 = 3 − 4 = 1 − 2(= F₄ − 2 2 = F₂ − 2 1 ),

−3 = 5 − 8 = 1 − 4 = 13 − 16(= F₅ − 2 3 = F₂ − 2 2 = F₇ − 2 4 ),

5 = 21 − 16 = 13 − 8(= F₈ − 2 4 = F₇ − 2 3 ),

(1) 0 = 8 − 8 = 2 − 2(= F₆ − 2
3 = F₃ − 2 1 ),

−11 = 21 − 32 = 5 − 16(= F₈ − 2 5 = F₅ − 2 4 ),

−30 = 34 − 64 = 2 − 32(= F₉ − 2 6 = F₃ − 2 5 )

85 = 4181 − 4096 = 89 − 4(= F₁₉ − 2 12 = F₁₁ − 2 2 ).

## We prove the following theorem.

Theorem 1. The only integers c having at least two representations of the form Fn−2 m are c ∈ {0, 1, −1, −3, 5, −11, −30, 85}. Furthermore, for each c in the above

2 MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

set, all its representations of the form Fn−2 m with integers n ≥ 2 and m ≥ 1 appear in the list (1).

2. A lower bound for a linear forms in logarithms of algebraic
numbers

In this section, we state a result concerning lower bounds for linear forms in logarithms of algebraic numbers, which will be used in the proof of our theorem.

Let η be an algebraic number of degree d, whose minimal polynomial over the integers is ∏ d g(x) = a₀ (x − η

(i) ).
i=1 The logarithmic height of η is defined as ( d ) 1 ∑(i) h(η) = log |a₀| + log max{|η |, 1}. d i=1

Let L be an algebraic number field and dLbe the degree of the field L. Let η₁, η₂,..., ηl∈ L not 0 or 1 and d₁,..., dlbe nonzero integers. We put

D = max{|d₁|,..., |dl|, 3},

and put ∏ l Λ = ηid i − 1. i=1 Let A₁,..., Albe positive integers such that

Aj≥ h ′ (ηj) := max{dLh(ηj), | log ηj|, 0.16} for j = 1,..., l.

The following result is due to Matveev [5].

Theorem 2. If Λ 6= 0 and L ⊂ IR, then

log |Λ| > −1.4 · 30 l+3 l

4.5 d²L(1 + log dL)(1 + log D)A₁A₂ · · · Al.
3. Proof of Theorem 1
Assume that (n, m) 6= (n₁, m₁) are such that

Fn− 2 m = Fn1− 2 m1.

If m = m₁, then Fn= Fn1and since min{n, n₁} ≥ 2, we get that n = n₁ = 2, so (n, m) = (n₁, m₁), which is not the case. Thus, m 6= m₁, and we may assume that m > m₁. Since

(2) Fn− Fn1= 2
m − 2 m1,

and the right–hand side is positive, we get that the left–hand side is also positive and so n > n₁. Thus, n ≥ 3 and n₁ ≥ 2. We use the Binet formula

α k − β k Fk= for all k ≥ 0, α − β

ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2 3

√ √ where (α, β) = ((1 + 5)/2, (1 − 5)/2) are the roots of the characteristic equation x² − x − 1 = 0 of the Fibonacci sequence. It is well-known that

α k−2 ≤ Fk≤ α k−1 for all k ≥ 1.

In (2) we have

(3) α
n−4 ≤ Fn−2≤ Fn− Fn1= 2 m − 2 m1 < 2 m,

α n−1 ≥ Fn> Fn− Fn1= 2 m − 2 m1 ≥ 2 m−1,

therefore

(4) n−4 < c₁m and n−1 > c₁(m−1), where c₁ = log 2/ log α = 1.4402.... If n < 400, then m < 300. We ran a computer program for 2 ≤ n₁ < n ≤ 400 and 1 ≤ m₁ < m < 300 and found only the solutions from list (1). From now, on, n ≥ 400. By the above inequality (4), we get that n > m. Thus, we get ∣
n ∣ ∣ n n n ∣ n ∣ α m ∣ ∣ β α1− β1 m ∣ α1+ 2 m ∣ √ − 2 ∣ = ∣ √ + √ − 21∣ ≤ √ + 21 ∣ 5 ∣ ∣ 5 5 ∣ 5 2α n 1 m1 n1 m1 ≤ √ + 2 < 2 max{α, 2}. 5 Dividing by 2 m we get ∣√ −1 ∣ { αn1} ∣n −m∣m1−m n1−n+6 m1−m+1

(5) ∣ 5 α 2 − 1∣ < 2 max
m, 2 < max{α, 2}, 2

where for the last right–most inequality above we used (3) and the fact that 2 < α². For the left–hand side above, we use Theorem 2 with the data √ l = 3, η₁ = 5, η₂ = α, η₃ = 2, d₁ = −1, d₂ = n, d₃ = −m. √ We take L = Q( 5) for which dL= 2. Then we can take A₁ = 2h(η₁) = log 5, A₂ = 2h(η₂) = log α, A₃ = 2h(η₃) = 2 log 2. We take D = n. We have √−1 n −m Λ = 5 α 2 − 1.

Clearly, Λ 6= 0, for if Λ = 0, then α 2n ∈ Q, which is false. The left–hand side of (6) is bounded, by Theorem 2, as

log |Λ| > −1.4 × 30 6 × 3

4.5 × 2 2 (1 + log 2)(1 + log n)(log 5)(2 log α)(2 log 2).
## Comparing with (5), we get

min{(n − n₁ − 6) log α, (m − m₁ − 1) log 2} < 1.1 × 10 12 (1 + log n),

which gives

min{(n − n₁) log α, (m − m₁) log 2} < 1.2 × 10 12 (1 + log n).

Now the argument splits into two cases.

Case 1. min{(n − n₁) log α, (m − m₁) log 2} = (n − n₁) log α.

In this case, we rewrite (2) as ∣ n−n ∣ ∣ n n ∣ ∣ (α 1− 1) n m ∣ ∣ β − β1 m ∣ m m +1 ∣ √ α1− 2 ∣=∣ √ − 21∣<2 1+ 1 ≤ 21, ∣ 5 ∣ ∣ 5 ∣

so ∣( n−n ) ∣ ∣ α1− 1 n −m ∣ m −m−1

(6) ∣∣ √ α
1 2 − 1∣∣ < 2 1.

4 MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

Case 2. min{(n − n₁) log α, (m − m₁) log 2} = (m − m₁) log 2.

In this case, we rewrite (2) as ∣ n ∣ ∣ n n n ∣ n ∣ α m m−m ∣ ∣ β + α1− β1 ∣ α1+ 2 n ∣ √ − 21(21− 1)∣ = ∣ √ ∣ < √ < α1, ∣ 5 ∣ ∣ 5 ∣ 5 so

(7) ∣ √ ∣
α n 12αn1 ∣m−m1 −1 n −m1∣n1−n+4 n1−n+6 ∣( 5(2 − 1)) α 2 − 1∣ < m m1 ≤ m ≤ 2α < α. 2 − 2 2

Inequalities (6) and (7) suggest studying lower bounds for the absolute values of ( n−n1 ) α − 1n 1 −m √ m−m1 −1 n −m1 Λ₁ = √ α 2 − 1 and Λ₂ = ( 5(2 − 1)) α 2 − 1. 5

We apply again Theorem 2. We take in both cases l = 3, η₂ = α, η₃ = 2. For Λ₁, we have d₂ = n₁, d₃ = −m, while for Λ₂ we have d₂ = n, d₃ = −m₁. In both cases we take D = n. We take α n−n1 − 1 √m−m 1 η₁ = √, or η₁ = 5(2 − 1), 5 according to whether we work with Λ₁ or Λ₂, respectively. √ For Λ₁ we have d₁ = 1 and for Λ₂ we have d₁ = −1. In both cases L = Q( 5) for which dL= 2. The minimal polynomial of η₁ divides

5X² − 5Fn−n1X − ((−1) n−n1 + 1 − Ln−n1) or X² − 5(2 m−m1 − 1) 2,

respectively, where {Lk}k≥0is the Lucas companion sequence of the Fibonacci sequence given by L₀ = 2, L₁ = 1, Lk+2= Lk+1+ Lkfor k ≥ 0 for which its Binet formula of the general term is

Lk= α k + β k for all k ≥ 0.

Thus, ( ( n−n1 )) 1 α + 1 √m−m 1

(8) h(η₁) ≤ log 5 + log √ or log( 5(2 − 1),
2 5

respectively. In the first case, 1 √n−n 1 111

(9) h(η₁) < log(2 5α) < (n − n₁ + 4) log α < 7 × 10 (1 + log n),
2 2 and in the second case

h(η₁) < log(8 × 2 m−m1 ) = (m − m₁ + 3) log 2 < 1.3 × 10 12 (1 + log n).

So, in both cases, we can take A₁ = 2.6 × 10 12 (1 + log n). We have to justify that Λi6= 0 for i = 1, 2. But Λ₁ = 0 means n−n n √ m (α 1 − 1)α 1 = 5×2.

Conjugating this relation in Q, we get that

(10) (α n−n1 − 1)α n 1 = −(β n−n1 − 1)β n 1.

The absolute value of the left-hand side is at least α n − α n 1≥ αn−2≥ α³⁹⁸, while the absolute value of the right–hand side is at most (|β| n−n1 + 1)|β| n 1< 2, which is

a contradiction. As for Λ₂, note that Λ₂ = 0 implies α 2n ∈ Q, which is not possible. We then get that

log |Λi| > −1.4×30 6 ×3

4.5 ×2 2 (1+log 2)(1+log n)(2.6×10
12 (1+log n))2(log 2) log α,

for i = 1, 2. Thus,

log |Λi| > −1.7 × 10 24 (1 + log n) 2 for i = 1, 2.

Comparing these with (6) and (7), we get that

(m−m₁−1) log 2 < 1.7×10 24 (1+log n) 2, (n−n₁−6) log α < 1.7×10 24 (1+log n) 2,

according to whether we are in Case 1 or in Case 2. Thus, in both Case 1 and Case 2, we have

min{(n − n₁) log α, (m − m₁) log 2} < 1.2 × 10 12 (1 + log n)

(11) max{(n − n₁) log α, (m − m₁) log 2} < 1.8 × 10 24 (1 + log n) 2.

We now finally rewrite equation (2) as ∣ n−n ∣ ∣ n n ∣ ∣ (α 1− 1) n m m−m ∣ ∣ β − β1 ∣ n1 ∣ √ α1− 21(21− 1)∣ = ∣ √ ∣ < |β| 1=. ∣ 5 ∣ ∣ 5 ∣ αn1

We divide both sides above by 2 m − 2 m1 getting ∣( n−n ) ∣ ∣ α1− 1 n −m ∣ 1 2 ∣ √ α121− 1∣ < ≤ ∣ 5(2m−m1− 1) ∣ αn1(2m− 2m1) αn12m

(12) ≤ 2α 4−n−n1 ≤ α 4−n,

because α n 1≥ α² > 2. To find a lower-bound on the left–hand side above, we use again Theorem 2 with the data

α n−n1 − 1 l = 3, η₁ = √, η₂ = α, η₃ = 2, d₁ = 1, d₂ = n₁, d₃ = −m₁, D = n. 5(2m−m1− 1) √ We have L = Q( 5) with dL= 2. Using that h(x/y) ≤ h(x) + h(y) for any two nonzero algebraic numbers x and y, we have ( n−n1 ) α − 1m−m 1 √ n−n1 m−m1 h(η₁) ≤ h √ + h(2 + 1) < log(2 5α) + log(2 + 1) 5 √ 24 2 ≤ (n − n₁) log α + (m − m₁) log 2 + log(2 5) + 1 < 2 × 10 (1 + log n),

where in the above chain of inequalities we used the arguments from (8) and (9) as well as the bound (11). So, we can take A₁ = 4 × 10 24 (1 + log n) 2 and certainly A₂ = log α and A₃ = 2 log 2. We need to show that if we put

(α n−n1 − 1)n 1 m1 m−m1 Λ₃ = √ α − 2 (2 − 1), 5 then Λ₃ 6= 0. But Λ₃ = 0 leads to n−n n √ m m (α 1 − 1)α 1 = 5(2 − 2 1 ),

which upon conjugation in L leads to (10), which we have seen that it is impossible. Thus, Λ₃ 6= 0. Theorem 2 gives

log |Λ₃| > −1.4×30 6 ×3

4.5 ×2 2 (1+log 2)(1+log n)(4×10
24 (1+log n) 2

)2(log 2) log α,
## which together with (12) gives

(n − 3) log α < 3 × 10 (1 + log n),

6 MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

leading to n < 7 × 10 42.

Now we need to reduce the bound. To do so, we make use several times of the following result, which is a slight variation of a result due to Dujella and Peth˝o which itself is a generalization of a result of Baker and Davenport [1]. For a real number x, we put ||x|| = min{|x − n| : n ∈ ZZ} for the distance from x to the nearest integer.

Lemma 3. Let M be a positive integer, let p/q be a convergent of the continued fraction of the irrational τ such that q > 6M, and let A, B, µ be some real numbers with A > 0 and B > 1. Let ε := ||µq|| − M ||τ q||. If ε > 0, then there is no solution to the inequality 0 < mτ − n + µ < AB −k,

in positive integers m, n and k with

log(Aq/ε) m ≤ M and k ≥. log B

We return first to (5) and put √ Γ = n log α − m log 2 − log 5.

Assume that min{n − n₁, m − m₁} ≥ 20 and we go to (5). This is not a very restrictive assumption since, as we shall see immediately, if this condition fails then we do the following:

(i) if n − n₁ < 20 but m − m₁ ≥ 20, we go to (6); (ii) if n − n₁ ≥ 20 but m − m₁ < 20, we go to (7);
(iii) if both n − n₁ < 20 and m − m₁ < 20, we go to (12).

In (5), since |e Γ − 1| = |Λ| < 1/4, we get that |Γ| < 1/2. Since |x| < 2|e x − 1| holds for all x ∈ (−1/2, 1/2), we get that

|Γ| < 2 max{α n 1 −n+6, 2 m−m1+1 } ≤ max{α n 1 −n+8, 2 m1−m+2 }.

Assume Γ > 0. Then () √ { 8 } log α log(1/ 5) α 4 0 < n − m + < max n−n1, m−m1. log 2 log 2 (log 2)α (log 2)2

We apply Lemma 3 with √ log α log(1/ 5) τ =, µ =, (A, B) = (68, α) or (6, 2). log 2 log 2

We let τ = [a₀, a₁, a₂,.. .] = [0, 1, 2, 3, 1, 2, 3, 2, 4,.. .] be the continued fraction of τ. We take M = 7 × 10 42. We take p p₁₄₉ 75583009274523299909961213530369339183941874844471761873846700783141852920 = = q q₁₄₉ 108871285052861946543251595260369738218462010383323482629611084407107090003

where q > 10 74 > 6M. We have ε > 0.09, therefore either

log(68q/0.09) log(6q/0.09) n − n₁ ≤ < 369 or m − m₁ < 253. log α log 2

Thus we have that either n − n₁ ≤ 368 or m − m₁ ≤ 252. A similar conclusion is obtained when Γ < 0.

In case n − n₁ ≤ 368, we go to (6). There, we assume that m − m₁ ≥ 20. We put () α n−n1 − 1 Γ₁ = n₁ log α − m log 2 + log √. 5 Then (6) implies that 4 |Γ₁| < m−m1. 2 Assume Γ₁ > 0. Then () n−n1 √ log α log((α − 1)/ 5) 4 6 0 < n₁ − m + < m−m1 < m−m1. log 2 log 2 (log 2)2 2

We keep the same τ, M, q, (A, B) = (6, 2) and put k √ log((α − 1)/ 5) µk=, k = 1, 2,..., 368. log 2 We have problems at k ∈ {4, 12}. We discard these values and we will treat them later. For the remaining values of k, we get ε > 0.001. Hence, by Lemma 3, we get log(6q/0.001) m − m₁ < < 259. log 2 Thus, n − n₁ ≤ 368 implies m − m₁ ≤ 258, unless n − n₁ ∈ {4, 12}. A similar conclusion is reached if Γ₁ < 0 with the same two exceptions for n − n₁ ∈ {4, 12}. The reason we have a problem at k ∈ {4, 8} is because

α⁴ − 12α¹² − 13 6 √ = α and √ = 2 α. 5 5 So,

Γ₁ = (n₁ + 2)τ − m, or (n₁ + 6)τ − (m − 3) when k = 4, 12, respectively.

Thus we get that ∣ ∣ ∣ ∣ ∣ m ∣ 4 ∣ m − 3 ∣ 4 ∣τ − ∣ < or ∣τ − ∣ <. ∣ n₁ + 2 ∣ 2m−m1(n₁ + 2) ∣ n₁ + 6 ∣ 2m−m1(n₁ + 6)

Assume m − m₁ > 150. Then 2 m−m1 >8× (8 × 10 42

) > 8 × (n₁ + 6), therefore
4 1 4 1 m−m1 < 2 and m−m1 < 2. 2 (n₁ + 2) 2(n₁ + 2) 2 (n₁ + 6) 2(n₁ + 6)

By a criterion of Legendre, it follows that m/(n₁ + 2) or (m + 3)/(n₁ + 6) are convergents of τ, respectively. So, say one of m/(n₁ + 2) or m/(n₁ + 6) is of the form pk/qkfor some k = 0, 1, 2,..., 99. Here we use that q₉₉ >8× 10 42 > n₁ + 6. Then ∣ ∣ 1 ∣∣ pk∣∣ 2 < ∣ τ − ∣. (ak+ 2)q k q k Since max{ak: k = 0,..., 99} = 134, we get that 1 4 2 < m−m1 and qkdivides one of {n₁ + 2, n₁ + 6}. 136q k 2 qk

Thus 2 m−m1 ≤4× 136(n₁ + 6) < 4 × 136 × 8 × 10 42

giving m − m₁ ≤ 151. Hence, even in the case n − n₁ ∈ {4, 12}, we still keep the conclusion that m − m₁ ≤ 258.

8 MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA

Now let us assume that m − m₁ ≤ 252. Then we go to (7). We write √ m−m Γ₂ = n log α − m₁ log 2 + log(1/( 5(2 1 − 1))).

We assume that n − n₁ ≥ 20. Then

2α⁶ |Γ₂| < n−n1. α Assuming Γ₂ > 0, we get () √ m−m1 6 log α log(1/( 5(2 − 1))) 2α 52 0 < n − m₁ + < n−n1 < n−n1. log 2 log 2 (log 2)α α

We apply again Lemma 3 with the same τ, q, M, (A, B) = (52, α) and √ k log(1/( 5(2 − 1)) µk= for k = 1, 2,..., 252. log 2 We get ε > 0.0005, therefore

log(52q/0.0005) n − n₁ < < 379. log α A similar conclusion is reached when Γ₂ < 0. To conclude, we first got that either n − n₁ ≤ 368 or m − m₁ ≤ 252. If n − n₁ ≤ 368, then m − m₁ ≤ 258, and if m − m₁ ≤ 252, then n − n₁ ≤ 378. In conclusion, we always have n − n₁ < 380 and m − m₁ < 260.

Finally we go to (12). We put ( n−n1 ) α − 1 Γ₃ = n₁ log α − m₁ log 2 + log √. 5(2m−m1− 1)

Since n ≥ 400, (12) tells us that

2 2α³ |Γ| < n−3 = n. α α Assume that Γ₃ > 0. Then () k √ ℓ 3 log α log((α − 1)/ 5(2 − 1)) 2α 13 0 < n₁ − m₁ + < n < n log 2 log 2 (log 2)α α

where (k, l) := (n − n₁, m − m₁). We apply again Lemma 3 with the same τ, M, q, (A, B) = (13, α) and k √ ℓ log((α − 1)/ 5(2 − 1)) µk,l= for 1 ≤ k ≤ 379, 1 ≤ l ≤ 259. log 2

We have a problem at (k, l) = (4, 1), (12, 1) (as for the case of (6)) and additionally for (k, l) = (8, 2) since α⁸ − 14 √ = α. 5(22− 1) We discard the cases (k, l) = (4, 1), (12, 1), (8, 2) for the time being. For the remaining ones, we get ε > 7 × 10 −6, so we get

log(13q/(7 × 10 −6 )) n ≤ < 385. log α A similar conclusion is reached when Γ₃ < 0. Hence n < 400. Now we look at the cases (k, l) = (4, 1), (12, 1), (8, 2). The cases (k, l) = (4, 1), (12, 1) can be treated

as we did before when we showed that n − n₁ ≤ 368 implies m − m₁ ≤ 258. The case when (k, l) = (8, 2) can be dealt with similarly as well. Namely, it gives 13 |(n₁ + 4)τ − m₁| < n. α Hence ∣ ∣ ∣ m₁ ∣ 13 (13) ∣∣τ − ∣∣ < n. n₁ + 4 (n₁ + 4)α

Since n ≥ 400, then α n > 2 × 13 × (8 × 10 42

) > 2 × 13(n₁+ 4), which shows that the
right–hand side of inequality (13) is at most 2/(n₁ + 4) 2. By Legendre’s criterion, m/(n₁ + 4) = pk/qkfor some k = 0, 1,..., 99. We then get by an argument similar to a previous one that α n ≤ 13 × 136 × (8 × 10 42 ) giving n ≤ 220. So, the conclusion is that n < 400 holds also in the case of the pair (k, l) = (8, 2). However, this contradicts our working assumption that n ≥ 400.

## Theorem 1 is therefore proved. ⊓⊔

Acknowledgements

We thank the referee for comments which improved the quality of this paper. We also thank J. J. Bravo for spotting a computational oversight in a previous version of this paper.

References

[1] A. Baker and H. Davenport,“The equations 3x² − 2 = y² and 8x² − 7 = z²”, Quart.J of Math. Ser.(2) 20 (1969), 129–137. [2] A. Dujella and A. Peth˝o, “A generalization of a theorem of Baker and Davenport”, Quart.

J. Math. Oxford Ser. (2) 49 (1998), 291–306.
[3] A. Herschfeld, “The equation 2x− 3y= d”, Bull. Amer. Math. Soc. 41 (1935), 631. [4] A. Herschfeld, “The equation 2x− 3y= d”, Bull. Amer. Math. Soc. 42 (1936), 231–234. [5] E. M. Matveev, “An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers II”, Izv. Ross. Akad. Nauk Ser. Mat. 64 (2000), 125–180; translation in Izv. Math. 64 (2000), 1217–1269. [6] S. S. Pillai, “ On ax− by= c”, J. Indian math. Soc. (N.S.) 2 (1936), 119–122. [7] S. S. Pillai, “A correction to the paper On ax− by= c”, J. Indian math. Soc. 2 (1937), 215. [8] R. J. Stroeker and R. Tijdeman, “Diophantine equations”, in Computational methods in number theory, Part II, vol. 155 of Math. Centre Tracts, Math. Centrum, Amsterdam, 1982, 321369.

AIMS Ghana (Biriwa), P.O. Box DL 676, Adisadel, Cape Coast, Central Region, Ghana, E-mail address: mahadi@aims.edu.gh, mihaja@aims.edu.gh

School of Mathematics, University of the Witwatersrand, Private Bag 3, Wits 2050, Johannesburg, South Africa, E-mail address: Florian.Luca@wits.ac.za
