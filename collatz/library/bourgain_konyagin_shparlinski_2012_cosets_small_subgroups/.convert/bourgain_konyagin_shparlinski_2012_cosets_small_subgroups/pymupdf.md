DISTRIBUTION OF ELEMENTS OF COSETS OF

SMALL SUBGROUPS AND APPLICATIONS


JEAN BOURGAIN, SERGEI KONYAGIN, AND IGOR SHPARLINSKI


Abstract. We obtain a series of estimates on the number of small
integers and small order Farey fractions which belong to a given
coset of a subgroup of order t of the group of units of the residue
ring modulo a prime p, in the case when t is small compared to
p. We give two applications of these results: to the simultaneous
distribution of two high degree monomials x [k][1] and x [k][2] modulo p
and to a question of J. Holden and P. Moree on fixed points of the
discrete logarithm.


1. Introduction


1.1. Estimates for the number of elements of small height in
a coset of a small subgroup. We fix a prime number p > 2. By Fp
we denote the field of residues modulo p. For any element x Fp we
∈
define its integer height

|x| = min{|a| : a ∈ Z, a ≡ x (mod p)}

and its rational height



∥x∥ = min{max(|a|, b) : a ∈ Z, b ∈ N, a ≡ bx (mod p)}.



Note that by pigeonhole principle,



|x| ≤ p/2, ∥x∥≤ [√] p.



Moreover, if ∥x∥≤ p/2 then the numbers a ∈ Z, b ∈ N with |a| ≤

x, b x, a bx (mod p) are uniquely defined. Also, the rational
∥ ∥ ≤∥ ∥ ≡ height is defined for a rational number x as



Moreover, if ∥x∥≤



∥x∥ = min{max(|a|, b) : a ∈ Z, b ∈ N, x = a/b}.



As usual, we use F [∗]



As usual, we use F [∗] p [=][ F][p][ \ {][0][}] [to] [denote] [the] [multiplicative] [group] [of]

Fp.



Date: May 21, 2018.
2000 Mathematics Subject Classification. Primary 11A15; Secondary 11L07,
11N25.
Key words and phrases. congruence, multiplicative group of residues, smooth
number, discrete logarithm.

1


2 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI


If t | p − 1 then there is a unique multiplicative subgroup G ⊆ F [∗] p [.]

For a Fp we denote
∈

aG = {ag : g ∈ G}.

Our aim is to estimate the cardinality of the sets


U(k, t, a) = {x : x ∈ aG, |x| ≤ k},


V (k, t, a) = {x : x ∈ aG, ∥x∥≤ k}.

These quantities are important for estimates of exponential sums in
Fp and for analysis of distribution of cosets of G in Fp. Estimates for
#U(k, t, a) and for #V (k, t, a) have been obtained in [17] and [5] where
the case of “large” t and k, that is, for log k ≍ log t ≍ log p (where
A ≍ B means that A = O(B) and B = O(A)) has been studied. In
this paper our main interest is related to the case of small G (log t =
o(log p); in particular, log t ≍ log log p). It is proved in [3] that in
a very general situation with rather small t and rather large k we
have #U(k, t, a) = o(t). For smaller k (say, k ≤ p [0][.][1] ) the problem is
easier. In this paper we prove some explicit estimates of #U(k, t, a)
and for #V (k, t, a) for such k and small G and apply these results to
the problem of simultaneous distribution of two powers in Fp (see [1]).
If both parameters t and k are very small we establish some upper
bounds for #U(k, t, a) and for #V (k, t, a), usually much better than
the trivial estimates


#U(k, t, a) ≤ min{2k, t} and #V (k, t, a) ≤ min{2k [2], t}.

These results are applied to estimation of fixed points of the discrete
logarithms.

We also noted that in the case when k and t are of about the same
size one can estimate #U(k, t, a) by using the results and techniques
of [7], based on [4, Theorem 1.1] that gives an explicit version of the
sum-product theorem and of [8] which is based on estimates of [9] on
the number of divisors in a short interval of an integer n

To formulate our results, we need some notation.
Let x, y  - 0. A positive integer n is called y-smooth if it is composed
of prime numbers up to y. The Ψ(x, y) function is defined as the
number of y-smooth positive integers that are up to x.

As usual, we use (a, b) to denote the greatest common divisor of
integers a and b (with a [2] + b [2] - 0).

Finally, we also use pk to denote the kth prime.


ELEMENTS OF COSETS OF SMALL SUBGROUPS 3



We fix a prime number p > 2. For any positive integer 1 < k < p/2
we define the quantity



(1.1) r0(k) =



log(p/2)
log k








Furthermore, let t ∈ N be another parameter, then we define



r0(k) + s
s




≤ t




.




(1.2) s0(k, t) = max



s :




We observe that r0(k) decreases and s0(k, t) increases as k and t
increase.



Theorem 1. For any a F [∗] p
∈



p [we] [have]



# x : x U(k, t, a) Ψ(k, ps+1)
{| | ∈ } ≤



where s = s0(k, t).



Theorem 2. Let a F [∗] p
∈




[∗] p [and] [x][0] [∈] [U][(][k, t, a][)]



# x : x U(k, t, a), (x, x0) = 1 Ψ(k, ps)
{| | ∈ } ≤



where s = s0(k, t).



If the coset is G itself then we can take x0 = 1. Thus, we have the
following estimate for the number of small elements in a subgroup.


Corollary 3. We have


# x : x U(k, t, 1) Ψ(k, ps)
{| | ∈ } ≤

where s = s0(k, t).



Remark 1. If we are interested in counting the number of x such that
x ∈ U(k, t, a) and 1 ≤ x ≤ k then sometimes it is possible to estimate
this number slightly better than in Theorem 1 by replacing r0(k) in the
definition of s0(k, t) with



log p
r0(k) =
log k

   
be made for




.




A similar improvement can be made for Theorem 2 as well.



To study elements of small rational height in cosets of subgroups, we
also define



.




r1(k) = r0(k)/2 =
⌊ ⌋



log(p/2)
2 log k




If r1(k) 1 (that is, k (p/2) [1][/][2] ) we also define
≥ ≤



.




r1(k) + s
s




≤ t




s1(k, t) = max



s :



4 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI



Next, we denote for s ∈ N

˜Φ(k, s) =



s


i=0




Ψ(k, pi)Ψ(k, ps−i).




i=0



s
i




Also, we consider that Φ( [˜] k, 0) = 1.



Theorem 4. For any a ∈ F [∗] p [we] [have]

#{|x| : x ∈ V (k, t, a)} ≤ Φ( [˜] k, s + 1)

where s = s1(k, t).


Theorem 5. We have

#{|x| : x ∈ V (k, t, 1)} ≤ Φ( [˜] k, s)

where s = s1(k, t).



Theorems 1–5 can be useful only for very small k. For example, if
k ≫ p [δ] with a fixed δ - 0 then the estimates given by these theorems are trivial. However, using ideas of their proofs we can estimate
#V (k, t, a) non-trivially for very small subgroups G and and not too
small k. In particular, if δ ∈ (0, 1/10) is fixed and k ≍ p [δ] then the
following theorem is nontrivial for a certain range of t. Denote



r2(k) =



log(p/2)
8 log k 4

- [−] [1]



.




Theorem 6. Let s N. For any a F [∗] p
∈ ∈



−1
t

  







p [we] [have]







#V (k, t, a) ≤ max


where r = r2(k).


We also have:



r + s
2Φ( [˜] k [2], s 1),
    - s

    


Theorem 7. Let s ∈ N. We have



−1
t

  











#V (k, t, 1) ≤ max


where r = r2(k).



r + s
2Φ( [˜] k, s 1),
   - s

    


We do not prove analogs of Theorem 6 and 7 for integer heights.
However, notice that some estimates for #U(k, t, a) can be deduced
using the trivial inequality #U(k, t, a) ≤ #V (k, t, a).


ELEMENTS OF COSETS OF SMALL SUBGROUPS 5


1.2. On solutions of systems of congruences. A general problem
is to estimate, for given r, ai, ki, li (i = 1, . . ., r), the number of
solutions of a system of congruences

(1.3) aix [k][i] ≡ li + yi (mod p)

in the box



r


i=1




i=1



(1.4) (x, y1, . . ., yr) Fp
∈



∗ ×




[1, Ni].



For integers 1 k1 < . . . < kr < p 1 which satisfy the conditions
≤      


(1.5) (ki, p 1) < p [1][−][ε], 1 i r,
          - ≤ ≤



and



(1.6) (ki kj, p 1) < p [1][−][ε], 1 j < i r,
       -        - ≤ ≤

J. Bourgain [2] has established the following result.



Lemma 8. Given r ∈ N and ε - 0, there is δ - 0 depending only on
r and ε, such that for a sufficiently large prime p and 1 k1 < . . . <
≤ r
kr < p 1 satisfying (1.5) and (1.6), for (a1, . . ., ar) Fp 0 the
   - ∈ \ { }



kr < p 1 satisfying (1.5) and (1.6), for (a1, . . ., ar) Fpr 0 the
   - ∈ \ { }

bound holds



a1x [k][1] + . . . + arx [k][r] [������]

��



max
(a1,...,ar)∈Fp [r] \{0}



������



x∈Fp




x∈Fp



exp



2πi
p




< p [1][−][δ] .



Remark 2. The condition (1.6) is essential, as for instance the example
x − x [(][p][+1)][/][2] shows.

Using standard arguments, one can deduce from Lemma 8 the following.

Corollary 9. Given r ∈ N and ε > 0, there are δ - 0 and C, depending
only on r and ε, with the following property. If p - C is a prime and
1 k1 < . . . < kr < p 1 satisfy (1.5) and (1.6) then for (a1, . . ., ar)
≤r - ∈
Fp 0, l1, . . ., lr Fp, and N1, . . ., Nr N, N1, . . ., Nr p, the

\ { } ∈ ∈ ≤
number N of solutions of the system of congruences (1.3) satisfies the
inequalities



Corollary 9. Given r ∈ N and ε > 0, there are δ - 0 and C, depending
only on r and ε, with the following property. If p - C is a prime and
1 k1 < . . . < kr < p 1 satisfy (1.5) and (1.6) then for (a1, . . ., ar)
≤r - ∈
Fp 0, l1, . . ., lr Fp, and N1, . . ., Nr N, N1, . . ., Nr p, the



N N1 Nr/p [r][−][1] < p [1][−][δ] .
|               -               - · · |

In particular, we have nontrivial solutions if

N1 . . . Nr                - p [r][−][δ] .



In [1, Theorem 17] the existence of solutions is proved under weaker
restrictions on differences ki kj, namely
            


(ki kj, p 1) < [p]
 -  - B



(1 j < i r)
B ≤ ≤


6 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI


instead of (1.6), where B depends only on r and ε, which however are
not enough for getting an upper estimate on the number of solutions
of the same order N1 Nr/p [r][−][1] .
                    - · ·

Furthermore, the estimates for the number of solutions of two congruences are given in [1, Theorem 19] in a more precise form under the
conditions

(1.7) (ki, p 1) < p [1][−][ε] (i = 1, 2) and (k1 k2, p 1) < [p][ −] [1] .

   -    -    - 2

More precisely, for



(1.8) a1, a2 F [∗] p
∈



we define



p [,] l1, l2 ∈ Fp, N1, N2 ∈ N,



.




I =



x ∈ F∗p [:] ∃(n1, n2) ∈ [1, N1] × [1, N2],

ajx [k][j] lj + nj (mod p) (

- ≡



ajx [k][j] lj + nj (mod p) (j = 1, 2)
≡



Then by [1, Theorem 19], for every ε > 0 there is η - 0, such that the
following holds. If k1, k2 satisfy (1.7) then for 1 N1, N2 p and any
≤ ≤
δ ∈ (0, η) we have



2(k1 k2, p 1)
1 max  -  -, 5δ
  - p 1
�� - 


(1.9) #I ≥



N1N2
Cp [1][−][δ]
p   



where C - 0 is an absolute constant.



,
��



Remark 3. The estimate is nontrivial if δ < 1/5 and N1N2 - Cp [2][−][δ] .


Thus, the bound (1.9) gives a nontrivial estimate for the number of
solutions under very weak assumptions on k1 k2. If (k1 k2, p 1) is
                    -                    -                    essentially smaller than p then we can get a better lower estimate.


Theorem 10. There exists an absolute constant C - 0, and for every
ε - 0 there is η - 0, such that the following holds. If ∆ N, k1, k2,
∈
η, satisfy (1.7) as well as



then


(1.10) #I ≥


where



1 N1, N2 p, ∆ p [η],
≤ ≤ ≤



p 1
t = (k1 k2, p 1) [,]
   -    


N1N2
Cp∆ [−][1]
p   



1 t [−][1] max,
  - a∈Fp [∗] [#][V][ (∆][, t, a][)]
�� 


Using Theorem 10 and Theorem 6 one can estimate the number of
solutions of a system of two congruences from below. We give some
related examples.


ELEMENTS OF COSETS OF SMALL SUBGROUPS 7


1.3. Fixed points of the discrete logarithms. We consider some
exponential congruences which are related to studying fixed points of
the discrete logarithms in finite fields, see [6, 10, 14, 15, 16, 21]. For a
prime p we denote by F (p) the number of solutions of the congruence

(1.11) g [h] ≡ h (mod p), 1 ≤ g, h ≤ p − 1,

with arbitrary integers g and h. J. Holden and P. Moree [16] have
conjectured that


(1.12) F (p) = (1 + o(1))p.


It has been shown in [5] that F (p) = p + O(p [4][/][5+][ε] ) for a set of primes
of relative density 1.

It is noted in [5, Bound (33)] that

F (p) ≤ (p − 1)τ (p − 1),



where τ (n) is the number of divisors of n ∈ N. Therefore



.




(1.13) F (p) ≤ p exp



(log 2 + o(1)) log p
log log p




We note that in (1.13) and everywhere else in the paper, the argument
of iterated logarithms is always assumed to be large enough so that the
function is well-defined.

Towards the conjecture (1.12), here we prove the following upper
estimate for F (p).


Theorem 11. We have


F (p) = O(p).


We remark that though obtaining an asymptotic formula for F (p)
seems to be difficult, rather elementary arguments imply the lower
bound

(1.14) F (p) ≥ p + O(p [3][/][4+][o][(1)] ).

It is likely that the arguments of [5] can be used to get a better remainder term in (1.14); we do not try to optimise it in this paper.


1.4. Notation. We recall that U = O(V ), U ≪ V and V ≫ U are all
equivalent to the statement that the inequality |U| ≤ c V holds with
some constant c - 0. Sometimes we write U = Oλ(V ), U λ V and
≪
V λ U to emphasise that the implied constant may depend on a
≫
certain parameter λ. We also write U ≍ V if U ≪ V ≪ U.


8 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI


2. Distribution of Elements of Cosets of Small
Subgroups


2.1. Proof of Theorem 1. Take a maximal possible set


x0, x1, . . ., xℓ Z
{ } ⊆

of multiplicatively independent elements of U(k, t, a). We claim that

(2.1) ℓ ≤ s.

Indeed, let




[u] 0 [0][x] 1 [u][1] [. . . x] ℓ [u][ℓ] [∈] [Z] [:] [u][0][, . . ., u][ℓ] [≥] [0][,] [u][0][ +][ . . .][ +][ u][ℓ] [=][ r][}]



Y = x [u] 0 [0]
{



where r = r0(k).



For any y Y the exponents u0, . . ., uℓ are uniquely defined due to
∈
multiplicative independence of x0, . . ., xℓ. Therefore,



.




(2.2) #Y =



r + ℓ
ℓ




Next, for any y ∈ Y we have |y| ≤ k [r] < p/2. Thus, different elements
of y Z are different as elements of Fp as well. Finally, Y a [ℓ][+1] G.
∈ ⊆
Hence, #Y ≤ t. Comparing this inequality with (2.2) and recalling the
definition (1.2) of s0(k, t) we get (2.1).



Take the largest possible n so that pn k and define the matrix
≤



A = (αi,j) [1][≤][j][≤][n]



0≤i≤ℓ
of exponents in the prime number factoizations



xi =
| |



n


j=1




j=1



p



αj i,j, 0 i ℓ.
≤ ≤



By the choice of x0, . . ., xs, the matrix A is of full rank ℓ + 1 and for
any element



x = ±



n


j=1




j=1



p



αj j U(k, t, a)
∈



the vector (α1, . . ., αn) is a linear combination of rows of the matrix
A with rational coefficients. We take a non-singular (ℓ + 1) × (ℓ + 1)
submatrix B of A. Let the columns of B correspond to prime numbers
q1 < . . . < qℓ+1.



For any x U(k, t, a) we define b(x) = (β1, . . ., βℓ+1) by
∈



jβj and q

[|][ x]



q



We denote the rows of B by



jβj+1 ∤ x, 1 j ℓ + 1.
≤ ≤



bi = (βi,1, . . ., βi,ℓ+1), 0 i ℓ.
≤ ≤


ELEMENTS OF COSETS OF SMALL SUBGROUPS 9



So,


We see that bi = b(xi).



B = (βi,j) [1] 0 [≤] ≤ [j] i≤ [≤] ℓ [ℓ][+1] .



We claim that different elements |x| with x ∈ U(k, t, a) define different vectors b(x). Indeed, the vector b(x) determines rational numbers
u0, . . ., uℓ so that



b(x) =



ℓ


i=0




uibi.



Then



|x| =



ℓ


i=0




i=0



xi
| | [u][i]



is also uniquely determined by b(x).



It suffices to estimate the number of possible vectors b(x) with x ∈
U(k, t, a). We note that



s+1


j=1




s+1


j=1




j=1



p



βj(x)
j
≤



j=1



qjβj(x) x k

≤| | ≤



We now see that different elements |x| with x ∈ U(k, t, a) define different pℓ+1-smooth numbers, thus



#U(k, t, a) Ψ(k, pℓ+1).
≤

Using (2.1) completes the proof.


2.2. Proof of Theorem 2. Now we take a maximal possible set



x1, . . ., xℓ Z
{ } ⊆



of multiplicatively independent elements of U(k, t, a) with (x0, xj) = 1
for j = 1, . . ., ℓ. The inequality (2.1) can be proved in a similar way. If
y = x [u][0][x][u][1] [. . . x][u][s] then the number x0 [u][0] is determined as the largest



y = x [u] 0 [0][x] 1 [u][1] [. . . x] s [u][s] then the number |x0| [u][0] is determined as the largest

power of x0 dividing y. The exponents u1, . . ., uℓ are uniquely defined
| |
due to multiplicative independence of x1, . . ., xℓ and the equality



x [u][1]



0 [0] .



The matrix




[u] 1 [1] [. . . x] ℓ [u][ℓ] [=][ ±][yx][−] 0 [u][0]



A = (αi,j) [1] 1 [≤] ≤ [j] i≤ [≤] ℓ [n]



i,j 1≤i≤ℓ

is defined by the equalities



j




xi =
| |



j



pαj i,j, 1 i ℓ.

≤ ≤



The rest of the proof is the same as in Theorem 1.


10 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI


2.3. Proof of Theorem 4. Similarly to the proof of Theorem 1 we
take a maximal possible set


x0, x1, . . ., xℓ Q
{ } ∈

of multiplicatively independent elements of V (k, t, a). Now we have to
verify that


(2.3) ℓ s = s1(k, t).
≤

To do so, we define

Y = {x [u] 0 [0][x] 1 [u][1] [. . . x] ℓ [u][ℓ] [∈] [Q] [:] [u][0][, . . ., u][ℓ] [≥] [0][,] [u][0][ +][ . . .][ +][ u][s] [=][ r][}]

where r = r1(k). The proof of (2.3) follows the proof of (2.1). The
distinction is that now for any y ∈ Y we have ∥y∥≤ k [r] < p/2, and

thus different rational values of y with this condition get reduced to

             different elements of Fp.

We also choose prime numbers q1 < . . . < qℓ+1 as in the proof of
Theorem 1. Now we have to estimate the number of rational numbers
of the form



m =



s+1


j=1




qjβj [:]

[∈] [Q] [∥][m][∥≤] [k.]



Denote



J+ = j : βj 0, m+ =
{ ≥ }


J− = j : βj < 0, m− =
{ }



j∈J+




j∈J+



j∈J+




j∈J+



qjβj

[∈] [N][,]



qj−βj N.

∈



So, m = m+/m−, m+ ≤ k, m− ≤ k. For a fixed i = #J+ there are



ℓ+1
i








ways to select J+ 1, . . ., ℓ + 1. As J+ and J− have been chosen, there
⊆
are at most Ψ(k, pi) possible values for m+ and at most Ψ(k, pℓ−i+1)
possible values for m−. Combining these estimates we complete the
proof.



2.4. Proof of Theorem 5. We follow the proof of Theorem 4. Now we
take a maximal possible set x1, . . ., xs of multiplicatively independent
{ }
elements of V (k, t, 1) and define

Y = {x [u] 1 [1] [. . . x] ℓ [u][ℓ] [∈] [Q] [:] [u][1][, . . ., u][ℓ] [≥] [0][,] [u][1][ +][ . . .][ +][ u][ℓ] [≤] [r][}][ .]

2.5. Proof of Theorems 6 and 7. We prove Theorems 6 and 7 simultaneously.

We take a maximal possible set x1, . . ., xℓ of multiplicatively inde{ }
pendent elements of V (k, t, 1). We consider separately two cases.


ELEMENTS OF COSETS OF SMALL SUBGROUPS 11


Case of ℓ< s. Assume that V (k, t, a) = and fix y0 V (k, t, a). Then
∅ ∈
for any y V (k, t, a) we have y = xy0 for some x V (k [2], t, 1). By
∈ ∈
the arguments from the proof of Theorem 6 the number of elements
x satisfying these conditions is at most 2Φ( [˜] k [2], ℓ) ≤ 2Φ( [˜] k [2], s − 1) as
desired for Theorem 6. If a = 1 we take y0 = 1 and we have x = y
∈
V (k, t, 1). This gives the bound #V (k, t, 1) ≤ 2Φ( [˜] k, s − 1) as desired
for Theorem 7.


Case of ℓ s. Take the largest possible n so that pn k. Define the
≥ ≤
matrix

A = (αi,j) [1] 1 [≤] ≤ [j] i≤ [≤] ℓ [n]

by equalities



xi =
| |



n


j=1




j=1



p



αj i,j, 1 i ℓ.
≤ ≤



By the choice of x1, . . ., xs, the matrix A has rank ℓ and for any element



x = ±



n


j=1




j=1



p



αj j V (k, t, 1)
∈



the vector a(x) = (α1, . . ., αn) is a rational linear combination of rows
of the matrix A. Equivalently, the vector (α1, . . ., αn) belongs to the
linear subspace Y over Q generated by a(xj), j = 1, . . ., ℓ. We now assume that the elements x1, . . ., xn are chosen so that the parallelepiped
P(x1, . . ., xℓ) with edges a(xj), j = 1, . . ., ℓ has a maximal volume.



We claim that for any integer vector (u1, . . ., uℓ) = 0 we have



(2.4) ∥x∥ - k [1][/][2], x =



ℓ


j=1




j=1



xuj j

[∈] [Q][.]



Indeed, assume that (2.4) does not hold. Without loss of generality, we
can assume that u1 = 0. We consider a new system of multiplicatively
| |̸
independent elements of V (k, t, 1) obtained by replacing a number x1
in the system (x1, . . ., xℓ) by x [2] . Then the volume of P(x [2], x2, . . ., xℓ)
is the volume of P(x1, . . ., xℓ) multiplied by 2 u1 - 1. This does not
| |
agree with the choice of (x1, . . ., xℓ). So, (2.4) holds.



Now we consider the set







⊆ Q,



Y =



ℓ
�j=1

 


j=1



x4juj y : u0, . . ., uℓ 0,

≥


u0 + . . . + uℓ ≤ r, y ∈ V (k, t, 1)


12 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI



where r = r2(k). Using (2.4) and the inequality y1/y2 k [2] for
∥ ∥≤
y1, y2 V (k, t, 1), we deduce that different vectors (u1, . . ., uℓ, y) define
∈
different elements of y. Therefore,



(2.5) #Y =



r2 + ℓ
ℓ




#V (k, t, 1).




Next, for any y ∈ Y we have ∥y∥≤ k [4][r][0][+1] < p/2. Thus, different

rational values of y with this condition get reduced to different elements

          of Fp. Finally, Y aG. Hence, #Y t. Comparing this inequality
⊆ ≤
with (2.5) we get



Next, for any y ∈ Y we have ∥y∥≤ k [4][r][0][+1] <



r2 + s
s




#V (k, t, 1).




t ≥



r2 + ℓ
ℓ




#V (k, t, 1) ≥




This completes the proof.



3. Estimates for sets of smooth numbers


We need several estimates for Ψ(x, y).
If y is small, we use the following result, see [13, Theorem 1.4]:



Lemma 12. Uniformly for x ≥ y ≥ 2, we have



,
��



log Ψ(x, y) = Z



1 1
1 + O
log y [+] log log x

- 


where



1 + [log][ x] .
y

- 


y
+
log y [log]




Z = [log][ x]

log y [log]



Z = [log][ x]



y
1 +
log x




In particular, we have, see [13, Equation (1.14)]:


Corollary 13. For any α > 1 we have

Ψ(x, (log x) [α] ) = x [1][−][1][/α][+][o][(1)] (x →∞).

Moreover, for very small y the asymptotic formula for Ψ(x, y) is
known, see [13, Theorem 1.5]:



Lemma 14. Uniformly for 2 ≤ y ≤ (log x) [1][/][2], we have



y [2]
1 + O

(log x

- 


1
Ψ(x, y) =
π(y)!



pj≤y




pj≤y



.
��



log x
log pj



(log x) log y



Therefore:



Corollary 15. For any s N and x exp(p [2] s
∈ ≥




[2] s [)] [we] [have]



Ψ(x, ps) (log x) [s] .
≪


ELEMENTS OF COSETS OF SMALL SUBGROUPS 13


For large y we know the following estimate for Ψ(x, y), see [13, Corollary 1.3]:

Lemma 16. Let x ≥ y ≥ 2 and u = (log x)/ log y. For any fixed ε > 0
we have

Ψ(x, y) = xu [−][(1+][o][(1))][u],
as y and u tend to infinity, uniformly in the range y ≥ (log x) [1+][ε] .

Moreover, in a smaller range an asymptotic formula for Ψ(x, y) is
known, see [13, Theorem 1.1 and Corollary 2.3].

Lemma 17. Let x ≥ y ≥ 2 and u = (log x)/ log y. For any fixed ε > 0
we have



,
��



Ψ(x, y) = xρ(u)



log(1 + u)
1 + O
log y

- 


uniformly in the range



�(log log x) [(5][/][3)+][ε][�]



,



where



y ≥ exp



ρ(u) = exp(−u(log u + log log(u + 2)) + O(1)).
is the Dickman function.



4. On solutions of systems of congruences


4.1. Discrepancy and exponential sums. We recall the notion of
discrepancy which for a sequence of H points



(4.1) Γ = (γ1,x, . . ., γm,x) [H]



x=1
in the m-dimensional unit cube, is defined as



,
����



∆Γ = sup
B⊆[0,1) [m]



TΓ(B)

H


of

����



B
H −| |



where TΓ(B) is the number of points of the sequence Γ in the box



B = [α1, β1) . . . [αm, βm) [0, 1) [m]
× × ⊆



of volume |B| and the supremum is taken over all such boxes.



A link between the discrepancy and exponential sums has been established independently by Koksma [18] and Sz¨usz [20], see also [11,
Theorem 1.21].


Lemma 18. For any integer L > 1 and sequence Γ of H points (4.1)
the following bound holds



m


j=1




λ1,...λm∈Z
0<|λ1|+�...+|λm|≤L



1
λj + 1
| |



�����



H


x=1




∆Γ m
≪



1 [1]
L [+] H



exp







2πi



m


j=1




λjγj,x



.
������


14 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI


4.2. The proof of Theorem 10. Let


d = (k1 k2, p 1) and t = (p 1)/d.
        -         -         
If (k1 k2, p 1) < p [1][−][ε/][2] then the result follows from Corollary 9. So
  -   we assume that



d ≥ p [1][−][ε/][2] .
Write x = y [t] z. For any z ∈ F [∗] p [we] [denote]




[∗] p [we] [denote]



Then



Iz = y F [∗] p
{ ∈




[∗] p [:][ y][t][z] [∈] [I][}][.]



1
(4.2) #I =
p − 1



z∈F [∗] p




#Iz.



z∈F [∗] p



Fix z. Since y [k][1][t] ≡ y [k][2][t] (mod p), the condition x ∈ I can be written
as



(4.3) ajy [k][1][t] z [k][j] lj + nj (mod p), nj [1, Nj], j = 1, 2.
≡ ∈

Now we denote



= z Fp
Z { ∈



∗ : a2zk2−k1/a1 - ∆ .
∥ ∥ }



To get a lower estimate for #I we take a sum over only z ∈ Z.

[k][1][−][k][2]



First we estimate # . The multiset z [k][1][−][k][2] is the subgroup G of

∗ Z { }

Fp of order t, and each element of G has multiplicity d. Therefore,



∗ of order t, and each element of G has multiplicity d. Therefore,



(4.4) #Z =



1 t [−][1] V (∆, t, a2/a1) (p 1).
 - | |  �Iz for z . We note that� the



Next, we estimate #Iz for z . We note that the condition z Z
∈Z ∈
implies that



λ1a1 + λ2a2z [k][2][−][k][1] ≡ 0 (mod p)
for 0 < max( λ1, λ2 ) ∆. By Lemma 8 we have
| | | | ≤



������



∈Fp [∗]




exp



2πi
p [(][y][k][1][t][z][k][1][(][λ][1][a][1][ +][ λ][2][a][2][z][k][2][−][k][1][)]




≤ p [1][−][δ]

- [�]


Lemma

�����



y∈Fp [∗]



for some δ - 0 that depends only on ε. Thus by Lemma 18, applied
with m = 2 and L = ∆, we obtain



#Iz = [N][1][N][2] + O

p



�p/∆+ p [1][−][δ] (log ∆) [2][�]

[η]



.



We observe that for η ≤ δ/2 and ∆ ≤ p [η] we have



p [1][−][δ] (log ∆) [2] ≪ p/∆.



Recalling (4.2) and the bound (4.4) we complete the proof.


ELEMENTS OF COSETS OF SMALL SUBGROUPS 15


4.3. Applications of Theorem 10: some examples. We consider
the cases when N1, N2 are comparable to p. In our examples we use
notation from the statement of Theorem 10 .


Corollary 19. For any A1 - 0, A2 - 0 there exists some B such that
if



N1 A1p, N2 A1p, t
≥ ≥ ≤ log log [A][2][ log][ p] p



log log p

then



.




#I
≥ [N][1] p [N][2]



1
 - [B] t




Indeed, we assume that p is large enough. We take ∆= [(log p) [2] ].
To estimate #V (∆, t, a) we apply Theorem 6 with s = 1.


Corollary 20. For any l N, A1 - 0, A2 - 0 there exists some B
∈
such that if


N1 A1p, N2 A1p, t
≥ ≥ ≥ [A] log log [2][(log][ p] p [)][l]



then



.




#I
≥ [N][1] p [N][2]



1
 - [B][(log log] (log p) [l][ p][)][l]




Indeed, we assume that p is large enough. We take ∆= [(log p) [l][+1] ].
To estimate #V (∆, t, a) we apply Theorem 6 with s = l observing that,
due to Corollary 15, we have Φ( [˜] x, s 1) s (log x) [s][−][1] for x 2.
               - ≪ ≥

If t is large one can use the following estimate.


Corollary 21. For any η (0, 1/2], ε - 0, A1 - 0, A2 - 0 there
∈
exists some B such that if t ≤ p [η] and

N1 A1p, N2 A1p
≥ ≥



then







#I
≥ [N][1] p [N][2]

where l = ⌊1/(2η)⌋.



1 B [log][ p][ +][ t][(1+][ε][)][/l]
 - t




Proof. Again, we assume that p is large enough. We take ∆= [t/2]
and denote

A = {(u/v) : u ∈ Z, v ∈ N, |u| ≤ ∆, v ≤ ∆,

∃x ∈ aG vx ≡ u (mod p)}.


16 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI

VBy (∆the, t, adefinition) a rationalof V (∆number, t, a),u/vwe can∈ Aassociatesuch thatwithvxany≡ elementu (modxp ∈).
Thus,



(4.5) #A ≤ #V (∆, t, a).



the equality in (4.5) holds since ∆ ≤ p/2.

Now consider the set

          


Actually, the equality in (4.5) holds since ∆ ≤



A [(][l][)] = {a1 . . . al : a1 . . ., al ∈ A }.



By [5, Corollary 3] we have



(4.6) #A [(][l][)] ≫ #A [l][−][ε]



hand,where anythe elementimplied constantof A [(][l][)] hasin the≫ dependsform u/von, ul ∈andZ, vε. ∈OnN, the|u| ≤other∆ [l],
v ≤ ∆ [l] . Since ∆ [l] ≤ p/2, distinct element of A [(][l][)] are distinct as

[(][l][)]



v ≤ ∆ [l] . Since ∆ [l] ≤ p/2, distinct element of A [(][l][)] are distinct as

elements of Fp as well. Considering A [(][l][)] as a subset of Fp we see that

     A [(][l][)] ⊆ a [l] G. Therefore,



(4.7) #A [(][l][)] ≤ t.



Inequalities (4.5), (4.6) and (4.7) imply



#V (∆, t, a) ≪ t [(1+][ε][)][/l] .

The corollary follows from this estimate and Theorem 10. 

5. Fixed points of the discrete logarithms



5.1. Preparations. For any divisor d of p − 1 and k = (p − 1)/d we
define the sets



,




X [∗] (k, p) =



x : 1 ≤ x ≤ k, (x, k) = 1, x [k] ≡ (−k) [k] (mod p)
�) = x : 1 x k, x [k] ( k) [k] (mod p),



X(k, p) = x : 1 ≤ x ≤ k, x [k] ≡ (−k) [k] (mod p),

Let

       -        


X(k, p) =



x : 1 ≤ x ≤ k, x [k] ≡ (−k) [k] (mod p)




T (d, p) = #X [∗] (k, p).
It is known that



(5.1) F (p) =


see [16, Equation (5)].



d|p−1




dT (d, p),



d|p−1



Lemma 22. We have


h|k

   


T ((p − 1)/h, p) ≤ #X(k, p).


ELEMENTS OF COSETS OF SMALL SUBGROUPS 17


Proof. For h | k we define the set

X(k, h, p) = [k]

h [X] [∗][(][h, p][)][.]


Clearly,

(5.2) #X(k, h, p) = #X [∗] (h, p) = T ((p − 1)/h, p).



For x ∈ X [∗] (h, p) we have



k
h




kx
h




k
=




k
h




k
x [h][�][k/h]
≡

- 


k
(−h) [h][�][k/h] = (−k) [k] (mod p).

- 


Therefore, the sets X(k, h, p) are subsets of X(k, p). Moreover, these
sets are disjoint since for(5.2) we complete the proof. x ∈ X(k, h, p) we have (x, k) = h/k. Applying□



We use the following estimate for T (d, p), see [5, Bound (39)] with
ν = 3.


Lemma 23. We have



T (d, p) ≤

Following [5] we denote



�d [−][4][/][3] p + (p/d) [1][/][3][�]



(p/d) [o][(1)] .







D = p exp



log p
4

 - log log p




(we always assume that p is large enough). Then we have



(5.3)



d|p−1,

d�≤D



dT (d, p) = p + o(p),



as p →∞, see [5, Section 5]. It is convenient for us to take a sum over
k. The identity (5.1) can be rewritten as



(5.4) F (p) = (p − 1)


We now define the sums



k|p−1




T ((p 1)/k, p)
  - .

k



Sp(K, L) =



k|p−1,
K�≥k>L



T ((p 1)/k, p)
  - .

k


18 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI



and denote


K1 = exp


K2 = exp


K3 = exp


So we see from (5.4) that



log p
4
log log p




log p) [0][.][4][�]


(log log p




,



,




�(log log p) [7][�]



F (p) = (p 1)(Sp(p 1, K1)+Sp(K1, K2)

(5.5) - + Sp(K2, K3) + Sp(K3, 0)).


Inequality (5.3) immediately implies


(5.6) Sp(p 1, K1) = 1 + o(1),
            
as p →∞. So, to prove Theorem 11 we have to estimate the sums
Sp(K1, K2), Sp(K2, K3) and Sp(K3, 0).

Our main tools are Theorem 2 and estimates for sets of smooth
numbers. Besides, for the sum Sp(K3, 0) we use some arguments which
stem from functional analysis.


5.2. Preliminary estimates. We recall the definitions (1.1) and (1.2)
of the functions r0(k) and s0(k, t). By Lemma 22, Theorem 2 in this
case can be rewritten as follows:


Corollary 24. We have



h|k




T ((p 1)/h, p) #X(k, p) Ψ(k, ps)
  - ≤ ≤



where s = s0(k, k).


By the prime number theorem we have



.




pj
(5.7)
log pj



= j + O



j
log j




It is easy to estimate the number of small divisors of a positive integer
in terms of the Ψ(x, y) function. Moreover, we need to estimate the
number of products of a small divisor of a fixed number by a small
smooth number. For m ∈ N, m ≥ 2, y - 0, and z - 0 by τ (m, y, z)
we denote the number of numbers dl ≤ z where d is a divisor of m
and l is an y-smooth number. Several estimates on τ (m, 1, z) have
recently been given in [12]. In particular our next estimate for y = 1
is essentially [12, Bound (7)].


ELEMENTS OF COSETS OF SMALL SUBGROUPS 19



Lemma 25. We have τ (m, y, z) ≤ Ψ(z, q) where q is the largest prime
number with

ℓ ≤ m.

y<ℓ≤q
ℓ �prime


Proof. Let D be the set of divisors d of m such that all prime divisors
of d are greater than y. Thus, we have to estimate the number of
numbers dl ≤ z where d ∈ D and l is an y-smooth number. Let
q1 < q2 < < qJ be the prime divisors of m that are greater than y,
         - · ·
and let p˜1 < p˜2 < . . . be the primes greater than y. We associate with
any number dl where l is y-smooth, d ∈ D and



y<ℓ≤q
ℓ prime



ℓ ≤ m.



d =



J


j=1




qjαj



j=1



the number



l



J


j=1




j=1



p˜αj j dl,

≤



which is clearly q-smooth. Since this map is injection, the result now
follows. 
Corollary 26. We have τ (m, 1, z) ≤ Ψ(z, q) where q is the largest
prime number with

ℓ ≤ m.

ℓ≤q
ℓ �prime


5.3. Some tools from functional analysis. Finally, we also need the
following statement which is essentially based on linear algebra. Let X
be a linear space of real sequences x = (xq)q∈P, finitely supported on
the set of primes P.



ℓ≤q
ℓ prime



ℓ ≤ m.



Define



H(x) =



q∈P




q∈P



xq log q.
| |



Also for a set we use πQ to denote the coordinate restriction
Q ⊆P
on the sequences of, that is for x = (xq)q∈P we have
X ∈X



πQ(x) = (xq)q∈Q.



We have the following:



Lemma 27. Let F ⊆X be a finite whose elements have integer coordinates. Let a positive integers s, L, M be such that L ≥ M;



(i) all elements of F generate a linear subspace ⟨F⟩ of X of di


mension dim⟨F⟩≤ s;


20 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI



(ii) H(x) < L for x ∈F ;
(iii) for any subset Q ⊆P with



(5.8)



q∈Q




log q < M



q∈Q



the sequences πP\Q is one-to-one on .
F
Then



#F < (cL/M) [s]

for some absolute constant c.


Proof. We take a sufficiently large prime q0 and let 0 be (a finitely
X
dimensional) space of all real sequences x = (xq)q∈P0 where 0 = q
P { ∈
, q q0 . We require that q0 is so large that all elements of are
P ≤ } F
supported on 0. Thus, we can consider as a subset of 0. Reduction
P F X
the lemma to a finite dimensional subspace is caused by the using of
the Hahn-Banach separation theorem which has a simpler form in the
finite dimensional case.

Denote



B = 0 : # s, πB is one-to-one on
{B ⊆P B ≤ F}

fiesWe see(5.8)fromthenthethereconditionexists (i)B ∈thatB withB = B ∩Q∅. Moreover= ∅. Indeed,if Q ⊆Pbysatis-(iii),
πP\Q is one-to-one map from to = πP\Q( ). Since by (i) the linF G F
ear subspace = πP\Q( ) of 0 is of dimension at most s, there is
⟨G⟩ ⟨F⟩ X
with # s and such that πB is one-to-one on . Hence
B ⊆P \ Q B ≤ ⟨G⟩
πB is one-to-one on and .

Let conv B be the convexG Fhull in 0 of characteristic functions of all
possibleWe claimsets thattreatedthereas existselementsan ofelementXB ∈ Bβ. = (βq)q∈P conv B such

∈
that

(5.9) 0 βq < 2 [s] q .
≤ M [log][ q,] ∈P



Indeed, assume that it is false. Define another convex subset of 0:
X



= (xq)q∈P,q≤q0 : xq < 2 [s]
A {



M [log][ q][}][.]



By our assumption, the convex sets A and conv B are disjoint; also, A
is an open set. Therefore, we can apply the Hahn-Banach separation
theorem, see [19], and conclude the existence of a nonzero sequence
(µq)q∈P such that



S = sup

(xq)∈A



q∈P




q∈P



µqxq


ELEMENTS OF COSETS OF SMALL SUBGROUPS 21



satisfies



q∈P




q∈P




sup
(xq)∈A



q∈P



µqxq.



µqxq inf
≤ (xq)∈conv B



q∈P



and in particular is finite. Furthermore, since S is finite we also see
that µq 0 for all q. Hence
≥



S = 2 [s]



M



q∈P




q∈P



µq log q - 0.



Now we define a nonnegative sequence


(λq) = (µq/S)q∈P .


Then we have



(5.10)


and



λq log q
≤ [M] 2s

q∈P




(5.11) min
B∈B



q∈B




λq 1.
≥



We now take



Q =



q : λq  - [1]
∈P | | 2s




2s







for which by (5.10) we have (5.8). Thus there exists B ∈ B with
B ∩Q = ∅. We have



q∈B




λq
| | ≤ 2 [1]



q∈B



2 [1] s [#][B] [≤] [1] 2



contradicting (5.11). This proves the existence of β = (βq)q∈P conv B
∈
satisfying (5.9).

It follows from the condition (ii) and the inequality (5.9) that



q∈P




xq βq < 2 [s]
| | M



q∈P




xq log q 2 [sL]
| | ≤ M [.]



Therefore


x∈F

    


x∈F



q∈P




q∈P



xq βq < 2 [sL]
| | M [#][F] [.]



Since β ∈ conv B, by the convexity there is B ∈ B with



x∈F




x∈F



q∈B




q∈B



xq < 2 [sL]
| | M



M [#][F] [.]


22 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI



Hence there is a set 0 such that
F ⊆F

(5.12) # 0
F ≥ 2 [1] [#][F]



and for every x 0 we have
∈F



(5.13)



q∈P




q∈P



xq
| | ≤ [4] M [SL][.]



xq
| | ≤ [4] M [SL]



Since B, the map πB is one-to-one on 0. Moreover, xq Z for
B ∈ F ∈
x ∈F . Therefore, from (5.12) and (5.13) we derive



# 2# 0 = 2πB( 0) < 2
F ≤ F F



⌈4sL/M⌉ + s
s








and the result follows. 

5.4. Estimating Sp(K1, K2).


Lemma 28. We have


Sp(K1, K2) = o(1),

as p →∞

Proof. By Lemma 23, we have



|p−
<k�≤



k|p−1,
K2<k≤K1



T ((p − 1)/k, p)

k



(5.14) 2 1

k [1][/][3+][o][(1)] p [−][1][/][3] + k [−][2][/][3+][o][(1)] .



|p−
<k�≤



≤



k|p−1,
K2<k≤K1



|p−
<k�≤



k [1][/][3+][o][(1)] p [−][1][/][3] +



k|p−1,
K2<k≤K1



The first sum can be estimated trivially:



K2<k≤K1

 


k [1][/][3+][o][(1)] p [−][1][/][3]



(5.15)


Next,


k|p−1,
K2<k�≤K1



k [−][2][/][3+][o][(1)] ≪


=



k|p−1,
K2<k�≤K1



k [1][/][3+][o][(1)] p [−][1][/][3] ≤



k|p−1,
K2<k≤K1



K1 [(4][/][3)+][o][(1)] p [−][1][/][3] = o(1).
≤



k|p−
<k�≤


<k≤




k [−][0][.][65] (τ (p − 1, k) − τ (p − 1, k − 1)).



k [−][0][.][65]



K2<k≤K1


ELEMENTS OF COSETS OF SMALL SUBGROUPS 23



By partial summation,



|p−
<k�≤



k [−][2][/][3+][o][(1)]



k|p−1,
K2<k≤K1



(5.16) K2<k≤K1

k [−][1][.][65] τ (p 1, k) + K1 [−][0][.][65] τ (p 1, K1).

≪     -     


≪



K2<k≤K1



<k≤




k [−][1][.][65] τ (p 1, k) + K1 [−][0][.][65]
    


Define q as the largest prime q so that



(5.17)


By (5.7) we have



ℓ≤q




ℓ≤q
ℓ prime



ℓ ≤ p − 1.



(5.18) q = log p + o(log p).

Therefore, q (log k) [2][.][6] for k - K2. Using Lemma 26 and Corollary 13
≤
we get



τ (p 1, k) k [0][.][62] (k           - K2).
          - ≪
Plugging in this estimate to (5.16) we conclude that



(5.19)



|p−1
<k�≤



k [−][2][/][3+][o][(1)] = o(1).



k|p−1,
K2<k≤K1



Now the result follows from (5.14), (5.15) and (5.19). 

5.5. Estimating Sp(K2, K3).


Lemma 29. We have


Sp(K2, K3) = o(1),

as p →∞



Proof. For any integer K (K3, K2] we estimate
∈



(5.20) S(K) =



|p−1




T ((p − 1)/k, p)



k|p−1,
K/e<k≤K



.
k



By Corollaries 24 and 26, we have



(5.21) S(K) 2Ψ(K, ps)Ψ(K, q)/K.
≤



where r = r0(K), s = s0(K, K) and the prime q is defined by (5.17).
To estimate s we use a simple inequality



(5.22)



r + s
s




≥ (r/s) [s] .



24 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI


For K K2 we have r (log p) [0][.][6] . Take s0 = (log p) [0][.][4] . Then we
≤ ≫ ⌊ ⌋
have, by (5.22),



r + s0
s0




≥ (log p) [0][.][2+][o][(1)(log][ p][)][0][.][4] - K.




Consequently, s s0 = o(r) and
≤



r + s + 1

= (r/s) [s][+][o][(][s][)]

s + 1

- 


(5.23)



r + s
s




= (r/s) [s][+][o][(][s][)] and




Since r/s0 r0/s r we have
≤ ≤

log(r/s) ≍ log r ≍ log((log p)/ log K),

and thus we get the order for s


log K
s
≍ log((log p)/ log K)


Thus, for K K2 we have
≤

log(r/s) = log r − log s = (1 + o(1)) (log log p − 2 log log K) .

Hence, from (5.23) and the inequalities



r + s + 1
s + 1








r + s
s




≤ K <




we obtain an asymptotic formula for s:



log K
(5.24) s = as K K2.
log log p 2 log log K [(1 +][ o][(1)) +][ O][(1)] ≤
         


(Note the term O(1) is included to have a uniform estimate for 2 ≤
K K2, rather than only in the range K3 < K K2).
≤ ≤

Using that log(1 + α) ≤ α for any α  - 0, and that s →∞ for
K K3, we now conclude from Lemma 12 that
≥



.
��



ps
log Ψ(K, ps) (1 + o(1))
≤ log ps



1 + log 1 + [log][ K]
ps

- 


Next, by (5.24),


log K

ps



(1 + o(1)) log log log p

≤ [log] s [ K] ≤



thus, by the prime number theorem,



ps
log ps



= s + o(s).


ELEMENTS OF COSETS OF SMALL SUBGROUPS 25


Using (5.24) again, we deduce



log K
log Ψ(K, ps) (1 + o(1))
≤ log log p 2 log log K [log log log][ p]
              


(5.25)

(1 + o(1)) [5 log][ K]
≤ log log p [log log log][ p.]



(1 + o(1)) [5 log][ K]
≤ log log



Using Lemma 16 and (5.18) we get



log Ψ(K, q) log K (1 + o(1)) [log][ K]
≤     - log log




[log][ K] [log][ K]

log log p [log] log log



log log p [.]



Thus, for K K3 we have the inequality
≥



(5.26) log Ψ(K, q) log K (1 + o(1)) [6 log][ K]
≤          - log log p



log log p [log log log][ p.]



Combining (5.25) and (5.26) gives

log Ψ(K, ps) + log Ψ(K, q) log K (1 + o(1)) [log][ K]
≤            - log log p [log log log][ p]



log K (1 + o(1)) [log][ K][3]
≤ - log log



log log p [log log log][ p]



≤ log K − (1 + o(1))(log log p) [6] log log log p.



Therefore, by (5.21), S(K) ≪ (log p) [−][2] . Observing that the sum
Sp(K2, K3) does not exceed the sum of O(log p) of sums Sp(K) with
K3 < K K2, we complete the proof. ≤

5.6. Estimating Sp(K3, 0).


Lemma 30. We have


Sp(K3, 0) = O(1).

Proof. Since X(k, p) = ∅ for k [k] < p/2 we can always assume that k is
large enough.

For K K3 we estimate the following sums similar to ones given
≤
by (5.20):



(5.27) S(K) =


where



k|p−1,
K/V <k�≤K



T ((p 1)/k, p)
  -,

k



(5.28) V = (log p) [0][.][01] .


As before, we put s = s0(K, K).


26 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI



By (5.24), we have log s ≤ log log K  - 1. Also, log r ≥ log log p −
log log K − 2. Therefore,



log K
s
≤ log log p 2 log log K
      


(5.29)

log log log p

u˜ 1 + O + O(1),
≤ log log p

       -       - ��



≤ u˜



log log log p
1 + O
log log p

- 


where


log K
(5.30) u˜ =
log log p [.]


Identify an integer x given by its prime number factorisation



x =



q∈P




q [σ][q]



with the sequence (σq)q∈P. Then the set X(k, p) becomes a subset
F of X of Section 5.3. As can be seen from the proof of Theorem 1
(see (2.1)) it satisfies the condition (i) of Lemma 27. Clearly, it also
satisfies the condition (ii) of Lemma 27 with L = log K.

We now fix some M with 1 < M < log K (to be chosen later). Let g
K
be the set of “good” k ≤ K for which the condition (iii) of Lemma 27
also holds for X(k, p).



Then the bound of Lemma 27 yields that for k g we have
∈K



s




(5.31) #X(k, p) ≤


for some absolute constant c > 0.



c [log][ K]

M




M



Let b be the set of the remaining “bad” k K for which the
K ≤
condition (iii) of Lemma 27 fails.

Now we define a list (a multiset) L of integers m ∈ (K/V, K]. For
any k ∈ (K/V, K] and for any l ≤ K/k we write kl as many as T ((p −
1)/k, p) times. Thus, we have



.




#L =



k|p−1,
K/V <k�≤K



T ((p − 1)/k, p)



K
k




Hence,


(5.32)



k|p−1,
K/V <k�≤K



T ((p 1)/k, p)
  - 2K [−][1] # .

k ≤ L


ELEMENTS OF COSETS OF SMALL SUBGROUPS 27



For any m ≤ K the number of occurrences of m in L is, by Lemma 22,



−1




k|(p−1,m),
K/V <k≤K



T ((p − 1)/k, p) ≤ #X ((p − 1, m), p) .



We say that m is “good” if (p − 1, m) is “good”, and m is “bad” if
(p 1, m) is “bad”. We split into the sublists g and b formed by
 - L L L
“good” and “bad” elements, respectively.



We have


Therefore,



.




# b =
L



k|p−1,
K/V <k�≤K,

k∈Kb



#X(k, p)



K
k




(5.33) # b KΣb(K),
L ≤

where



Σb(K) =


We now estimate Σb(K).



k|p−1,
K/V <k�≤K

k∈Kb



#X(k, p)

.
k



We assume that k b. Then for some set satisfying (5.8)
∈K Q ⊆P
and distinct integers x1, x2 X(k, p) for the rational number γ = x1/x2
∈
we have



(5.34) γ =



q∈Q




q [σ][q], σq Z.
∈



Since x1, x2 [1, k] [1, K], we have
∈ ⊆



(5.35)



q∈Q




q∈Q



σq log q 2 log K.
| | ≤



Fix an arbitrary set Q satisfying (5.8) and estimate the number N
of rational numbers γ satisfying (5.34) and (5.35).

For some real parameter τ  - 0 we partition as = 1 2 where
Q Q Q ∪Q
1 = [1, e [τ] ]. A crude estimate gives the bound
Q Q ∩

N N1N2
≤


28 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI



where



q∈Q2



N1 = #


N2 = #








(σq)q∈Q1 :



(σq)q∈Q2 :



q∈Q1




;



σq 2 log K
| | ≤



q∈Q1


q∈Q2




.



σq
| | ≤ [2 log] τ [ K]








Since, trivially, # 1 e [τ] and by (5.8) we also have # 2 < M/τ, we
Q ≤ Q
derive



N ≤ (4 log K + 1) [e][τ]

[�]



M/τ
.




4 [log][ K] + 1
τ



Taking τ = 0.6 log M we obtain



N < (log K) [2][M/][ log][ M],



provided that K is large enough.

Clearly, there are at most e [M] possible sets Q satsifying (5.8). Therefore, we see that there is a finite set U ⊆ Q (independent of k ≤ K) of
cardinality

#U ≤ e [M] (log K) [2][M/][ log][ M]

such that if k b then there are two distinct integers x1, x2 X(k, p)
∈K ∈
with x1/x2 .
∈U

Let r be the multiplicative order of x1/x2 modulo p. Since p x [r] 1 [−][x][r] 2
|

and 1 x1, x2 k we derive p k [r] . Hence for k K K3 we have
≤ ≤ ≤ ≤ ≤



Let r be the multiplicative order of x1/x2 modulo p. Since p x [r] 1
|

[r]



r
≥ log [log] k [ p]



log k [>][ (log][ p][)][1][/][2][.]



Let R be the subset of all multiplicative orders modulo p that are
greater than (log p) [1][/][2] of all rational number γ ∈U. Clearly

(5.36) #R ≤ #U ≤ e [M] (log K) [2][M/][ log][ M] .

is theFrommultiplicativethe definitionorderof Xof(k, px1/x) we2 thensee thatr k.x [k] 1 [≡] [x] 2 [k] [(mod] [p][).] [So] [if] [r]
|

Thus if k b then k 0 (mod r) for some r . Thus, the
∈K ≡ ∈R
contribution Σb(K) to S(K) from “bad” k is



k|p−1,
K/V <k�≤K

r|k



r∈R




#X(k, p)

.
k



Σb(K) =



k|p−1,
K/V <k�≤K

k∈Kb



#X(k, p)

k ≤


ELEMENTS OF COSETS OF SMALL SUBGROUPS 29


Applying Corollary 24 and then Corollary 26, we derive



Σb(K)
≤ [V][ Ψ(] K [K, p][s][)]



r∈R
r�|p−1



τ ((p − 1)/r, K/r)



(5.37)
Ψ(K/r, q)

[V][ Ψ(][K, p][s][)]



≤ [V][ Ψ(] K [K, p][s][)]



r∈R
r|p−1


r∈R
r�|p−1



r∈R
r|p−1



K



where, as before, the prime q is defined by (5.17).

As we have noticed, only the values of k with k [k] ≥ p/2 are of interest.
So we can always assume that

log p
K
≥ 2 log log p [.]



In particular for the parameter u˜ given by (5.30) we have u˜ ≫ 1.



We also see from (5.29) that



.
��



ps
log ps



≤ u˜



1
1 + O
log(˜u + 1)

- 


So, to estimate Ψ(K, ps) we use Lemma 12, where we see that the
corresponding values of Z satisfies the inequality



.
��



ps
Z
≤ log ps

We also note that



1 + log 1 + [log][ K]
ps

- 


log K

ps



log K log log p log log p
≫ u˜ log(˜u + 1) [=] log(˜u + 1) [≫] log log log p [.]



Therefore



log K
log
u˜ log(˜u + 1) [+][ O][(1)]
���



ps
Z
≤ log ps



1 + log [log][ K]
ps




+ o(1)







= u˜


= u˜



1
1 + O
log(˜u + 1)

- 


1
1 + O
log(˜u + 1)

- 


log [log log][ p]

log(˜u

���



log(˜u + 1) [+][ O][(1)]







.




We now see from Lemma 12 that



log [log log][ p]

log(˜u + 1) [+][ O][(1)]

���



log [log log][ p]

log(˜u

���



.




log Ψ(K, ps) u˜
≤



1
1 + O
log(˜u + 1)

- 


from which we derive



.
��



log log log p
log(˜u + 1)




(5.38) log Ψ(K, ps) u˜
≤



log [log log][ p]

log(˜u + 1) [+][ O]



30 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI


To estimate Ψ(K/r, q) for r r0 where r0 = (log p) [1][/][2] we write
≥

Ψ(K/r, q) Ψ(K/r0, q).
≤

Then, using (5.18), for

u = [log(][K/r][0][)],

log q

we obtain

u = u˜ − 1/2 + o(1).

Now Lemma 17 yields the estimate



(5.39) Ψ(K/r, q) Ψ(K/r0, q)
≤ ≪ [K] r0



ρ(˜u 1/2 + o(1))
  - ≪ [K] r0



u˜ [−][u][˜] .



Substituting (5.38) and (5.39) in (5.37), we derive



Σb(K)
≤ [V][ #] r0 [R]



exp(ξ)



where


ξ = u˜


= u˜



log log p
log
u˜ log(˜u + 1) [+][ O]




��



log [log log][ p]

log(˜u




log(˜u + 1)

[−] [log(˜][u][ + 1) +][ O]



log log log p
log(˜u + 1)




log log log p
log(˜u + 1)




.
��



Considering the cases u˜ ≤ (log log p) [1][/][3] and u˜ - (log log p) [1][/][3] separately, we see that



u˜ [log log log][ p]

log(˜u + 1) [=][ O]



(log log p) [1][/][2] + ˜u .

- 


Thus



Σb(K) V # (log p) [−][1][/][2+][o][(1)]
≤ R



log log p
log
u˜ log(˜u + 1) [+][ C]




(5.40) log log p

exp u˜ log

u˜ log(˜u + 1) [+][ C]

          -          - ��



exp



u˜




for some absolute constant C - 1. Considering the cases u˜ U1,
≤
U1 < u˜ U2 and u > U˜ 2 separately, where
≤

log log p log log p
U1 = and U2 = e [2][C]
(log log log p) [2] log log log p [,]



we see that



= o(log log p).

≪ [log log] log log log [ p][ log log log log] p [ p]




u˜



log log p
log
u˜ log(˜u + 1) [+][ C]



ELEMENTS OF COSETS OF SMALL SUBGROUPS 31


So inserting this bound in (5.40) and recalling (5.28) and (5.36) we
arrive to the estimate



Taking



Σb(K) e [M] (log K) [2][M/][ log][ M] (log p) [−][0][.][49+][o][(1)]
≤



(5.41) M = 10 [−][2] log log p


and recallinq (5.33) we finally derive

(5.42) # b K(log p) [−][1][/][3] .
L ≪

To estimate # g we observe that for any “good” m the number of
L
occurencies of m in L is estimated by the bound (5.31) which with M
given by (5.41) becomes



where c0 = 100c.



#X ((p 1, m), p) (c0u˜) [s]
   - ≤



The multiset L contains only elements from the set



Hence,



L = {dl ≤ K : d | p − 1, l ≤ V }.



(5.43) # g (c0u˜) [s] #L.
L ≤

We can estimate #L by Lemma 25 as



(5.44) #L ≤ Ψ(K, q∗),



where q∗ is the largest prime number with



≤




V <ℓ≤q∗

ℓ prime



ℓ ≤ p − 1.



By the prime number theorem,



≤q∗




ℓ≤q∗
ℓ prime



ℓ ≤ pe [O][(][V][ )] .



Using the pirme number theorem again and (5.28) we get



q∗≤ (1 + o(1)) log

By Lemma 17 we have



�pe [O][(][V][ )][�]



= (1 + o(1)) log p.



Ψ(K, q∗) ≪ Kρ(w)
= K exp (−w(log(w + 1) + log log(w + 2) + O(1))),

where



w = u˜ = [log][ K] [u][˜][(1 +][ o][(1][/][ log log][ p][)) =] [u][˜][(1 +][ o][(˜][u][−][1][/][6][))][.]

log q∗ [=]


32 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI


Therefore,

Ψ(K, q∗) ≪ Kρ(w) = K exp (−u˜(log(˜u + 1) + log log(˜u + 2) + O(1))) .

Combining this inequality with (5.43) and (5.44) we get



(5.45) # g K exp .
L ≪ −2 [1] [u][˜][ log log(˜][u][ + 2)]

         -          
We now see from (5.32), (5.42), and (5.45) that



k|p−1,
K/V <k�≤K



T ((p 1)/k, p)
  - (log p) [−][1][/][3] + exp

k ≪




 - [1] 2 [u][˜][ log log(˜][u][ + 2)] .

- 


Taking the sum over K = (log p) [ν/][100], 100 ≤ ν ≤ 100(log log p) [6] with

u˜ = ν/100 and for K = K3 with u˜ = (log log p) [6] we conclude the
proof. 

5.7. Proof of Theorem 11. Theorem 11 follows immediately from
the equation (5.5), the asymptotic formula (5.6) and Lemmas 28, 29
and 30.



5.8. Lower bound. To prove (1.14) we recall that for any d | p − 1
we have



�p [1][/][2+][o][(1)][�]



T (d, p) = [1]

d [ϕ]



p − 1
d




+ O




,



where ϕ(k) is the Euler function, see [16, Proposition 4.3(a)]. Thus for
any D, we derive from (5.1) that



+ O




�Dp [1][/][2+][o][(1)][�]



(5.46) F (p) ≥



d|p−1

d�≤D



dT (d, p) =



d|p−1

d�≤D



ϕ



p − 1
d




.



Using the trivial bound ϕ(k) ≤ k we now obtain



=




d|p−1




+ O




p [1+][o][(1)] D [−][1][�]




(5.47)



d|p−1

d�≤D



ϕ



p − 1
d




ϕ



.



d|p−1

d≤D



d|p−1



p − 1
d




Also, it is known that


(5.48)



d|p−1




p − 1
d




ϕ



= p − 1.




Taking D = p [1][/][4], we see that (5.46), (5.47) and (5.48) imply (1.14).


ELEMENTS OF COSETS OF SMALL SUBGROUPS 33


5.9. Estimates for almost all primes. Take an arbitrary increasing
function g : R+ R+ such that g(u) as u . It is easy to
→ →∞ →∞
see from the proof of Lemma 30 that


S(K3, K4) = o(1)


where

K4 = (log p) [g][(][p][)][/][3] .
Combining this with Lemmas 28 and 29, we get



k|p−1,

k>K�4



T ((p 1)/k, p)
  - = 1 + o(1).

k



Therefore, taking



K4 = (log x) [g][(][x][)][/][3]

the arguments

- of J.



for a sufficiently large x, by the arguments from [1, Section 5] we conclude that the conjecture (1.12) of J. Holden and P. Moree [16] holds
for all but at most



E(x) ≤



k≤K [�] 4




k≤K [�] 4



j≤k




p|k [k] −(−j) [k]



−(




1 ≪ K [�] 4 [3] [= (log][ x][)][g][(][x][)]



j≤k



primes p ≤ x, which substantially improves the bound



.




E(x) ≪ exp



log x
12
log log x




from [5, Section 5].



Acknowledgement


The research was carried out while the second author was visiting
the Institute for Advanced Study; the hospitality and excellent working
conditions of this institution are gratefully appreciated.

The research of S. K. was supported in part by Grant N. 11-01-00329
from the Russian Fund of Basic Researches and that of I. S. by ARC
grant DP1092835.


References


[1] E. Bombieri, J. Bourgain and S. V. Konyagin, Roots of polynomials in sub
groups of Fp∗ and applications to congruences, Int. Math. Res. Notices, 2009

(2009), Art. ID rnn 802, 1–33.

[2] J. Bourgain, Mordell’s exponential sum estimate revisited, J. Amer. Math. Soc.

18 (2005), 477–479.

[3] J. Bourgain, On the distribution of the residues of small multiplicative sub
groups of Fp, Israel J. Math. 172 (2009), 61–74.


34 J. BOURGAIN, S. V. KONYAGIN, AND I. E. SHPARLINSKI


[4] J. Bourgain and M. Z. Garaev, On a variant of sum-product estimates and

explicit exponential sum bounds in prime fields, Math. Proc. Cambridge Phil.
Soc., 146 (2009), 1–21.

[5] J. Bourgain, S. V. Konyagin and I. E. Shparlinski, Product sets of rationals,

multiplicative translates of subgroups in residue rings and fixed points of the
discrete logarithms, Int. Math. Res. Notices, 2008 (2008), Art. ID rnn 090,
1–29.

[6] M. Campbell and C. Pomerance, Explicit estimates on some problems concern
ing primitive roots, Preprint, 2002.

[7] T. H. Chan and I. E. Shparlinski, On the concentration of points on modular

hyperbolas and exponential curves, Acta Arith., 142 (2010), 59–66.

[8] J. Cilleruelo and M. Z. Garaev, Concentration of points on two and three di
mensional modular hyperbolas and applications, Preprint, 2010 (available from
[http://arxiv.org/abs/1007.1526).](http://arxiv.org/abs/1007.1526)

[9] J. Cilleruelo and J. Jim´enez Urroz, The hyperbola xy = N, J. Th´eorie des

Nombres of Bordeaux, 12 (2000), 87–92.

[10] C. Cobeli and A. Zaharescu, An exponential congruence with solutions in prim
itive roots, Rev. Roumaine Math. Pures Appl., 44 (1999), 15–22.

[11] M. Drmota and R. Tichy, Sequences, discrepancies and applications, Springer
Verlag, Berlin, 1997.

[12] D. Grigoriev and G. Tenenbaum, A low complexity probabilistic test for integer

multiplication, J. Complexity, 26 (2010), 263–267.

[13] A. Hildebrand and G. Tenenbaum, Integers without large prime factors, J.

Th´eorie des Nombres de Bordeaux, 5 (1993), no. 2, 411–484.

[14] J. Holden, Fixed points and two cycles of the discrete logarithm, Lect. Notes

in Comp. Sci., Springer–Verlag, Berlin, 2369 (2002), 405–416.

[15] J. Holden and P. Moree, New conjectures and results for small cycles of the

discrete logarithm, High Primes and Misdemeanours: Lectures in Honour of
the 60th Birthday of Hugh Cowie Williams, Fields Institute Communications,
41 (2004), Amer. Math. Soc., 245–254.

[16] J. Holden, P. Moree, Some heuristics and results for small cycles of the discrete

logarithm, Math. Comp. 75 (2006), 419–449.

[17] S. V. Konyagin and I. E. Shparlinski, Character sums with exponential func
tions and their applications, Cambridge Univ. Press, Cambridge, 1999.

[18] J. F. Koksma, Some theorems on diophantine inequalities, Math. Centrum

Scriptum no. 5, Amsterdam, 1950.

[19] W. Rudin, Functional analysis, McGraw-Hill Science/Engineering/Math,
1991.

[20] P. Sz¨usz, On a problem in the theory of uniform distribution, Comptes Rendus

Premier Congr`es Hongrois, Budapest, 1952, 461–472 (in Hungarian).

[21] W. P. Zhang, On a problem of Brizolis, Pure Appl. Math., 11 (1995), suppl.,

1–3 (in Chinese).


ELEMENTS OF COSETS OF SMALL SUBGROUPS 35


School of Mathematics, Institute for Advanced Study, Princeton,
NJ 08540, USA

E-mail address: bourgain@math.ias.edu


Steklov Mathematical Institute, 8, Gubkin Street, Moscow, 119991,
Russia

E-mail address: konyagin@mi.ras.ru


Department of Computing, Macquarie University, North Ryde, Sydney, NSW 2109, Australia

E-mail address: igor.shparlinski@mq.edu.au


