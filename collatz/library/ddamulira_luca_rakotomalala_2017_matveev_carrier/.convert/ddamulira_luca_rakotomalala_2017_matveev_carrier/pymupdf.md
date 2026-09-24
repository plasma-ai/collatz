ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS


AND POWERS OF 2


MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA


Abstract. In this paper, we find all all integers c having at least two representations as a difference between a Fibonacci number and a power of 2.


1. Introduction


Let Fn n≥0 be the sequence of Fibonacci numbers given by F0 = 0, F1 = 1 and
{ }

Fn+2 = Fn+1 + Fn for all n ≥ 0.

Its first few terms are


1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, . . .


In 1936 (see [6, 7]), Pillai showed that if a and b are coprime then there exists
c0(a, b) such that if c > c0(a, b) is an integer, then the equation c = a [x] b [y] has at

                    most one positive integer solution (x, y). In the special case (a, b) = (3, 2) which was
studied before Pillai by Herschfeld [3, 4], Pillai conjectured that the only integers
c admitting two representations of the form 3 [x] - 2 [y] are given by

1 = 3 − 2 = 3 [2]  - 2 [3], −5 = 3 − 2 [3] = 3 [3]  - 2 [5], −13 = 3 − 2 [4] = 3 [5]  - 2 [8] .

This was confirmed by R. J. Stroeker and Tijdeman in 1982 (see [8]). Here we study
a related problem and find all positive integers c admitting two representations of
the form Fn 2 [m] for some positive integers n and m. We assume that representa     tions with n 1, 2 (for which F1 = F2) count as one representation just to avoid
∈{ }
trivial “parametric families” such as 1 2 [m] = F1 2 [m] = F2 2 [m], and so we always

           -           -           assume that n ≥ 2. Notice the solutions



1 = 5 4 = 3 2(= F5 2 [2] = F4 2 [1] ),
    -     -     -     


1 = 3 4 = 1 2(= F4 2 [2] = F2 2 [1] ),

- - - - 


3 = 5 8 = 1 4 = 13 16(= F5 2 [3] = F2 2 [2] = F7 2 [4] ),

- - - - - - 


5 = 21 16 = 13 8(= F8 2 [4] = F7 2 [3] ),
     -     -     -     


(1) 0 = 8 8 = 2 2(= F6 2 [3] = F3 2 [1] ),
        -         -         -         


11 = 21 32 = 5 16(= F8 2 [5] = F5 2 [4] ),

- - - - 
30 = 34 64 = 2 32(= F9 2 [6] = F3 2 [5] )

- - - - 


85 = 4181 4096 = 89 4(= F19 2 [12] = F11 2 [2] ).
      -       -       -       


We prove the following theorem.



Theorem 1. The only integers c having at least two representations of the form
Fn 2 [m] are c 0, 1, 1, 3, 5, 11, 30, 85 . Furthermore, for each c in the above

 - ∈{  -  -  -  - }

1


2 MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA


set, all its representations of the form Fn 2 [m] with integers n 2 and m 1 appear

            - ≥ ≥
in the list (1).


2. A lower bound for a linear forms in logarithms of algebraic
numbers


In this section, we state a result concerning lower bounds for linear forms in
logarithms of algebraic numbers, which will be used in the proof of our theorem.


Let η be an algebraic number of degree d, whose minimal polynomial over the
integers is



g(x) = a0



d


i=1




(x − η [(][i][)] ).



i=1



The logarithmic height of η is defined as



d


i=1




i=1



h(η) = [1]

d



log a0 +

- | |







.



log max{|η [(][i][)] |, 1}



Let L be an algebraic number field and dL be the degree of the field L. Let
η1, η2, . . ., ηl L not 0 or 1 and d1, . . ., dl be nonzero integers. We put
∈



D = max d1, . . ., dl, 3,
{| | | | }



and put



Λ =



l


i=1




i=1



ηi [d][i]

[−] [1][.]



Let A1, . . ., Al be positive integers such that



Aj h [′] (ηj) := max dLh(ηj ), log ηj, 0.16 for j = 1, . . ., l.
≥ { | | }

The following result is due to Matveev [5].



Theorem 2. If Λ = 0 and L ⊂ IR, then



log Λ - 1.4 30 [l][+3] l [4][.][5] d [2] L
| |    -    


L [(1 + log][ d][L][)(1 + log][ D][)][A][1][A][2][ · · ·][ A][l][.]



3. Proof of Theorem 1



Assume that (n, m) = (n1, m1) are such that



Fn 2 [m] = Fn1 2 [m][1] .
 -  


If m = m1, then Fn = Fn1 and since min n, n1 2, we get that n = n1 = 2, so
{ } ≥
(n, m) = (n1, m1), which is not the case. Thus, m = m1, and we may assume that
m > m1. Since



(2) Fn Fn1 = 2 [m] 2 [m][1],
              -              


and the right–hand side is positive, we get that the left–hand side is also positive
and so n > n1. Thus, n 3 and n1 2. We use the Binet formula
≥ ≥



Fk = [α][k][ −] [β][k]



for all k 0,
α β ≥
 

ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2 3



where (α, β) = ((1 + 5)/2, (1 − 5)/2) are the roots of the characteristic equation

x [2] - x − 1 = 0 of the Fibonacci sequence. It is well-known that



where (α, β) = ((1 +



√



5)/2, (1 − √



In (2) we have



α [k][−][2] Fk α [k][−][1] for all k 1.
≤ ≤ ≥



(3) α [n][−][4] Fn−2 Fn Fn1 = 2 [m] 2 [m][1] < 2 [m],
≤ ≤        -        


therefore



α [n][−][1] Fn - Fn Fn1 = 2 [m] 2 [m][1] 2 [m][−][1],
≥   -   - ≥



(4) n 4 < c1m and n 1 > c1(m 1), where c1 = log 2/ log α = 1.4402 . . ..

  -  -  


If n < 400, then m < 300. We ran a computer program for 2 n1 < n 400
≤ ≤
and 1 m1 < m < 300 and found only the solutions from list (1). From now, on,
≤
n ≥ 400. By the above inequality (4), we get that n > m. Thus, we get
α [n] = β [n] [α][n][1] [−] [β][n][1] 2 [m][1] αn1 + 2 + 2 [m][1]
√5 √5 [+] √5     - ≤ √5

[−] [2][m]

2α [n][1]

[<][ 2 max]

���� ���� ���� ����

√ [+ 2][m][1] [α][n][1][,][ 2][m][1] [.]



αn1 + 2
≤ √5


[1][,][ 2][m][1]

����

[.]



=
5

[−] [2][m]
����



β [n]
√5

2α [n]

����

√




[α][n][1] [−] [β][n][1]
5 [+] √5




[<][ 2 max][{][α][n][1][,][ 2][m][1][}][.]
5 [+ 2][m][1]



5 - 2 [m][1]



+ 2 [m][1]
5



2α [n][1]
≤ √5



Dividing by 2 [m] we get



αn1
< 2 max

2 [m]

��� 


n1

2 [m] [,][ 2][m][1][−][m] < max{α [n][1][−][n][+6], 2 [m][1][−][m][+1] },

    


(5)



√
���



5−1αn2−m 1
     


where for the last right–most inequality above we used (3) and the fact that 2 < α [2] .
For the left–hand side above, we use Theorem 2 with the data



l = 3, η1 =



√



5, η2 = α, η3 = 2, d1 = 1, d2 = n, d3 = m.
          -           


√



We take L = Q( 5) for which dL = 2. Then we can take A1 = 2h(η1) = log 5,

A2 = 2h(η2) = log α, A3 = 2h(η3) = 2 log 2. We take D = n. We have



We take L = Q(



Λ =



√



5−1αn2−m 1.
     


Clearly, Λ = 0, for if Λ = 0, then α [2][n] ∈ Q, which is false. The left–hand side of (6)
is bounded, by Theorem 2, as



log |Λ| > −1.4 × 30 [6] × 3 [4][.][5] × 2 [2] (1 + log 2)(1 + log n)(log 5)(2 log α)(2 log 2).

Comparing with (5), we get



min (n n1 6) log α, (m m1 1) log 2 < 1.1 10 [12] (1 + log n),
{      -      -      -      - } ×

which gives



min (n n1) log α, (m m1) log 2 < 1.2 10 [12] (1 + log n).
{       -       - } ×

Now the argument splits into two cases.


Case 1. min (n n1) log α, (m m1) log 2 = (n n1) log α.
{        -        - }        


α [n][1] 2 [−][m] - 1




5 α [n][1] - 2 [m]



β [n] β [n][1]
= 
√5

���� 1 ����



5 - 2 [m][1]



√



so



In this case, we rewrite (2) as
(α [n][−][n][1] 1)

    - α [n][1] 2 [m]
√5     ���� αn−n1 ����



αn−n1  - 1
√5




< 2m1−m−1.
����



< 2m1 + 1 ≤ 2m1+1,
����



(6)



����



5


4 MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA


Case 2. min (n n1) log α, (m m1) log 2 = (m m1) log 2.
{        -        - }        
In this case, we rewrite (2) as



αn1 + 2
< √5 < α [n][1],
����



β [n] + α [n][1] β [n][1]
= 
√5

���� ����



5 - 2 [m][1] (2 [m][−][m][1] - 1)



5



√



so
(7)

(
���



√



α [n][1]
5(2 [m][−][m][1] 1)) [−][1] α [n] 2 [−][m][1] 1 <

   -   - 2 [m] 2

          
���



α [n]
√
����



α [n][1]

2 [m] 2 [m][1] 2 [m]

 - [≤] [2][α][n][1]



2α [n][1][−][n][+4] < α [n][1][−][n][+6] .
2 [m] ≤



Inequalities (6) and (7) suggest studying lower bounds for the absolute values of



Λ1 =



αn−n1  - 1
√5




5



α [n][1] 2 [−][m] 1 and Λ2 = (

   



√



5(2 [m][−][m][1] - 1)) [−][1] α [n] 2 [−][m][1] - 1.



We apply again Theorem 2. We take in both cases l = 3, η2 = α, η3 = 2. For Λ1,
we have d2 = n1, d3 = m, while for Λ2 we have d2 = n, d3 = m1. In both cases
          -          we take D = n. We take



η1 = [α][n][−][n][1] [−] [1], or η1 =
√5



√5(2 [m][−][m][1] - 1),



accordingand for Λ2towewhetherhave dwe1 =work1. withIn bothΛ1 orcasesΛ2, Lrespectively.= Q(√5) forForwhichΛ1 wedLhave= 2.d1 The= 1

        


√



and for Λ2 we have d1 = 1. In both cases L = Q( 5) for which dL = 2. The

        
minimal polynomial of η1 divides

5X [2] 5Fn−n1 X (( 1) [n][−][n][1] + 1 Ln−n1) or X [2] 5(2 [m][−][m][1] 1) [2],

   -    -    -    -    -    
respectively, where Lk k≥0 is the Lucas companion sequence of the Fibonacci
{ }
sequence given by L0 = 2, L1 = 1, Lk+2 = Lk+1 + Lk for k ≥ 0 for which its Binet
formula of the general term is

Lk = α [k] + β [k] for all k 0.
≥

Thus,



αn−n1 + 1
√5




or log(√
��



(8) h(η1)
≤ [1] 2



log 5 + log




5(2 [m][−][m][1] - 1),



respectively. In the first case,




[1] √

2 [log(2]



(9) h(η1) < [1]



5α [n][−][n][1] ) < [1]
2 [(][n][ −] [n][1][ + 4) log][ α <][ 7][ ×][ 10][11][(1 + log][ n][)][,]



and in the second case



h(η1) < log(8 × 2 [m][−][m][1] ) = (m − m1 + 3) log 2 < 1.3 × 10 [12] (1 + log n).



So, in both cases, we can take A1 = 2.6 10 [12] (1 + log n). We have to justify that
×
Λi = 0 for i = 1, 2. But Λ1 = 0 means



(α [n][−][n][1] - 1)α [n][1] =



√



5 × 2 [m] .



Conjugating this relation in Q, we get that

(10) (α [n][−][n][1] - 1)α [n][1] = −(β [n][−][n][1] - 1)β [n][1] .

The absolute value of the left-hand side is at least α [n] - α [n][1] ≥ α [n][−][2] ≥ α [398], while
the absolute value of the right–hand side is at most (|β| [n][−][n][1] +1)|β| [n][1] < 2, which is


ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2 5


a contradiction. As for Λ2, note that Λ2 = 0 implies α [2][n] Q, which is not possible.
∈
We then get that

log Λi - 1.4 30 [6] 3 [4][.][5] 2 [2] (1+log 2)(1+log n)(2.6 10 [12] (1+log n))2(log 2) log α,
| |    - × × × ×

for i = 1, 2. Thus,

log Λi         - 1.7 10 [24] (1 + log n) [2] for i = 1, 2.
| |                    - ×

Comparing these with (6) and (7), we get that

(m m1 1) log 2 < 1.7 10 [24] (1+log n) [2], (n n1 6) log α < 1.7 10 [24] (1+log n) [2],

 -  - ×  -  - ×

according to whether we are in Case 1 or in Case 2. Thus, in both Case 1 and Case
2, we have



min (n n1) log α, (m m1) log 2 < 1.2 10 [12] (1 + log n)
{  -  - } ×



(11) max (n n1) log α, (m m1) log 2 < 1.8 10 [24] (1 + log n) [2] .
{       -       - } ×



We now finally rewrite equation (2) as



< β n1 = 1
| | α [n][1][ .]
����



(α [n][−][n][1] - 1)
√5

both sides

����



α [n][1] 2 [−][m][1]  - 1




5 α [n][1] - 2 [m][1] (2 [m][−][m][1] - 1)



5



√



We divide both sides above by 2 [m] - 2 [m][1] getting

α [n][−][n][1] 1

      - α [n][1] 2 [−][m][1] 1 <
√5(2 [m][−][m][1] 1)     
   -   -   
(12) ���� ���� ≤



α [n][−][n][1]  - 1
√5(2 [m][−][m][1]




1 2
<
α [n][1] (2 [m]   - 2 [m][1] ) [≤] α [n][1] 2 [m]
���� ≤ 2α [4][−][n][−][n][1] ≤ α [4][−][n],



β [n] β [n][1]
= 
√5

���� ����



5(2 [m][−][m][1] - 1)



(12) ≤ 2α [4][−][n][−][n][1] ≤ α [4][−][n],



because α [n][1] ≥ α [2] - 2. To find a lower-bound on the left–hand side above, we use
again Theorem 2 with the data



α [n][−][n][1] 1
l = 3, η1 = √5(2 [m][−][m][1]




[η][2] [=][ α,] [η][3] [= 2][,] [d][1] [= 1][,] [d][2] [=][ n][1][,] [d][3] [=][ −][m][1][,] [D] [=][ n.]
5(2 [m][−][m][1] - 1) [,]



√



We have L = Q(



We have L = Q( 5) with dL = 2. Using that h(x/y) ≤ h(x) + h(y) for any two

nonzero algebraic numbers x and y, we have



h(η1) h
≤



αn−n1  - 1
√5




+ h(2 [m][−][m][1] + 1) < log(2




√5α [n][−][n][1] ) + log(2 [m][−][m][1] + 1)



√



(n n1) log α + (m m1) log 2 + log(2
≤ - 


√



5) + 1 < 2 × 10 [24] (1 + log n) [2],



where in the above chain of inequalities we used the arguments from (8) and (9)
as well as the bound (11). So, we can take A1 = 4 10 [24] (1 + log n) [2] and certainly
×
A2 = log α and A3 = 2 log 2. We need to show that if we put



Λ3 = [(][α][n][−][n][1] [−] [1)] α [n][1] 2 [m][1] (2 [m][−][m][1] 1),
√5    -    


then Λ3 = 0. But Λ3 = 0 leads to



(α [n][−][n][1] - 1)α [n][1] =



√



5(2 [m] - 2 [m][1] ),



which upon conjugation in L leads to (10), which we have seen that it is impossible.
Thus, Λ3 = 0. Theorem 2 gives

log Λ3 - 1.4 30 [6] 3 [4][.][5] 2 [2] (1+log 2)(1+log n)(4 10 [24] (1+log n) [2] )2(log 2) log α,
| |    - × × × ×



which together with (12) gives



(n − 3) log α < 3 × 10 [36] (1 + log n) [3],


6 MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA


leading to n < 7 × 10 [42] .

Now we need to reduce the bound. To do so, we make use several times of the
following result, which is a slight variation of a result due to Dujella and Peth˝o
which itself is a generalization of a result of Baker and Davenport [1]. For a real
number x, we put ||x|| = min{|x − n| : n ∈ ZZ} for the distance from x to the
nearest integer.


Lemma 3. Let M be a positive integer, let p/q be a convergent of the continued
fraction of the irrational τ such that q - 6M, and let A, B, µ be some real numbers
with A > 0 and B - 1. Let ε := ||µq|| − M ||τq||. If ε > 0, then there is no solution
to the inequality

0 < mτ             - n + µ < AB [−][k],

in positive integers m, n and k with


m M and k .
≤ ≥ [log(] log [Aq/ε] B [)]



We return first to (5) and put


Γ = n log α − m log 2 − log



√5.



Assume that min n n1, m m1 20 and we go to (5). This is not a very
{         -         - } ≥
restrictive assumption since, as we shall see immediately, if this condition fails then
we do the following:



(i) if n n1 < 20 but m m1 20, we go to (6);
    -     - ≥
(ii) if n n1 20 but m m1 < 20, we go to (7);
    - ≥     (iii) if both n n1 < 20 and m m1 < 20, we go to (12).
      -       


In (5), since |e [Γ]  - 1| = |Λ| < 1/4, we get that |Γ| < 1/2. Since |x| < 2|e [x]  - 1|
holds for all x ∈ (−1/2, 1/2), we get that



|Γ| < 2 max{α [n][1][−][n][+6], 2 [m][−][m][1][+1] } ≤ max{α [n][1][−][n][+8], 2 [m][1][−][m][+2] }.



Assume Γ > 0. Then



log α
0 < n
log 2

  


m + [log(1][/]

 



√




[/] 5)

< max
log 2



α [8] 4

(log 2)α [n][−][n][1][,] (log 2)2 [m][−][m][1]




.




We apply Lemma 3 with



√



τ = [log][ α]




[log][ α] µ = [log(1][/]

log 2 [,] log 2




[/] 5)

, (A, B) = (68, α) or (6, 2).
log 2



We let τ = [a0, a1, a2, . . .] = [0, 1, 2, 3, 1, 2, 3, 2, 4, . . .] be the continued fraction of τ .
We take M = 7 × 10 [42] . We take



p [p][149]
q [=] q149



75583009274523299909961213530369339183941874844471761873846700783141852920


108871285052861946543251595260369738218462010383323482629611084407107090003



q149



=



where q - 10 [74] - 6M . We have ε > 0.09, therefore either



n n1 < 369 or m m1
 - ≤ [log(68] log [q/] α [0][.][09)] 


log(6q/0.09)

< 253.
log 2



Thus we have that either n n1 368 or m m1 252. A similar conclusion is
            - ≤             - ≤
obtained when Γ < 0.


ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2 7



In case n n1 368, we go to (6). There, we assume that m m1 20. We
     - ≤      - ≥
put



Γ1 = n1 log α − m log 2 + log

Then (6) implies that



αn−n1  - 1
√5




5



.




4
Γ1 <
| | 2 [m][−][m][1][ .]



Assume Γ1 - 0. Then



√



0 < n1



log α
log 2




m + [log((][α][n][−][n][1] [−] [1)][/]

 - log 2





[n][1] 5) 4 6

[−] [1)][/] <

log 2 (log 2)2 [m][−][m][1] [<] 2 [m][−][m][1][ .]



We keep the same τ, M, q, (A, B) = (6, 2) and put



µk = [log((][α][k] [−] [1)][/]



√




[k] 5)

[−] [1)][/], k = 1, 2, . . ., 368.

log 2



We have problems at k ∈{4, 12}. We discard these values and we will treat them
later. For the remaining values of k, we get ε > 0.001. Hence, by Lemma 3, we get

m m1 < [log(6][q/][0][.][001)] < 259.
            - log 2



Thus, n n1 368 implies m m1 258, unless n n1 4, 12 . A similar
    - ≤    - ≤    - ∈{ }
conclusion is reached if Γ1 < 0 with the same two exceptions for n n1 4, 12 .
                             - ∈{ }
The reason we have a problem at k ∈{4, 8} is because



1 α [12] 1

= α [2] and  5 √5



α [4] - 1
√5



= 2 [3] α [6] .
5



So,



Γ1 = (n1 + 2)τ - m, or (n1 + 6)τ - (m − 3) when k = 4, 12, respectively.



Thus we get that

m
τ

   - n1 + 2

Assume m m1

����                 


4
< or
2 [m][−][m][1] (n1 + 2)

150. Then 2 [m][−][m][1] - 8

����



m 3
τ 
 - n1 + 6
���� × 10 [42] )



4
<
2 [m][−][m][1] (n1 + 6) [.]
���� 8 × (n1 + 6),



Assume m − m1 - 150. Then 2 [m][−][m][1] - 8 × (8 × 10 [42] ) > 8 × (n1 + 6), therefore



4 1 4 1
and
2 [m][−][m][1] (n1 + 2) [<] 2(n1 + 2) [2] 2 [m][−][m][1] (n1 + 6) [<] 2(n1 + 6) [2][ .]



By a criterion of Legendre, it follows that m/(n1 + 2) or (m + 3)/(n1 + 6) are
convergents of τ, respectively. So, say one of m/(n1 + 2) or m/(n1 + 6) is of the
form pk/qk for some k = 0, 1, 2, . . ., 99. Here we use that q99 - 8 × 10 [42] - n1 + 6.
Then



.
����



1
(ak + 2)qk [2]



<



τ pk

 - qk

that

����



k



Since max ak : k = 0, . . ., 99 = 134, we get that
{ }



1
136qk [2]



4
< and qk divides one of n1 + 2, n1 + 6 .
2 [m][−][m][1] qk { }



Thus



2 [m][−][m][1] ≤ 4 × 136(n1 + 6) < 4 × 136 × 8 × 10 [42]



giving m m1 151. Hence, even in the case n n1 4, 12, we still keep the
    - ≤     - ∈{ }
conclusion that m m1 258.
        - ≤


8 MAHADI DDAMULIRA, FLORIAN LUCA AND MIHAJA RAKOTOMALALA



Now let us assume that m m1 252. Then we go to (7). We write
            - ≤



√



Γ2 = n log α − m1 log 2 + log(1/(



5(2 [m][−][m][1] - 1))).



We assume that n n1 20. Then
        - ≥



2α [6]
Γ2 <
| | α [n][−]



α [n][−][n][1][ .]



Assuming Γ2 - 0, we get



√



2α [6] 52

(log 2)α [n][−][n][1] [<] α [n][−][n][1][ .]



5(2 [m][−][m][1] 1))) 2α [6]

   - <
log 2 (log 2)α



log α
0 < n
log 2

  



 - m1 + [log(1][/][(]




We apply again Lemma 3 with the same τ, q, M, (A, B) = (52, α) and



√



µk = [log(1][/][(]



5(2 [k] 1))

  - for k = 1, 2, . . ., 252.
log 2



We get ε > 0.0005, therefore

n n1 < [log(52][q/][0][.][0005)] < 379.
            - log α

A similar conclusion is reached when Γ2 < 0. To conclude, we first got that either
n n1 368 or m m1 252. If n n1 368, then m m1 258, and if
 - ≤ - ≤ - ≤ - ≤
m m1 252, then n n1 378. In conclusion, we always have n n1 < 380 and
 - ≤  - ≤  m m1 < 260.
 
Finally we go to (12). We put



Γ3 = n1 log α − m1 log 2 + log



.




Since n ≥ 400, (12) tells us that



α [n][−][n][1]  - 1
√5(2 [m][−][m][1] 1)

- 


|Γ| < α [n] 2 [−][3] [=] [2] α [α][n][3]



α [n] [.]



Assume that Γ3 - 0. Then



2α [3] [13]

(log 2)α [n] [<] α [n]



√



α [n]




 - m1 + [log((][α][k] [−] [1)][/]




5(2 [ℓ] 1)) 2α [3]

[1)][/] - <

log 2 (log 2)



0 < n1



log α
log 2




where (k, l) := (n n1, m m1). We apply again Lemma 3 with the same τ, M, q,

     -      (A, B) = (13, α) and



√



µk,l = [log((][α][k][ −] [1)][/]



5(2 [ℓ] 1))

[1)][/] - for 1 k 379, 1 l 259.

log 2 ≤ ≤ ≤ ≤



We have a problem at (k, l) = (4, 1), (12, 1) (as for the case of (6)) and additionally
for (k, l) = (8, 2) since



α [8]  - 1
√5(2 [2]



5(2 [2] 1) [=][ α][4][.]

  


We discard the cases (k, l) = (4, 1), (12, 1), (8, 2) for the time being. For the
remaining ones, we get ε > 7 × 10 [−][6], so we get



n
≤ [log(13][q/] log [(7] α [ ×][ 10][−][6][))]



< 385.
log α



A similar conclusion is reached when Γ3 < 0. Hence n < 400. Now we look at the
cases (k, l) = (4, 1), (12, 1), (8, 2). The cases (k, l) = (4, 1), (12, 1) can be treated


ON A PROBLEM OF PILLAI WITH FIBONACCI NUMBERS AND POWERS OF 2 9


as we did before when we showed that n n1 368 implies m m1 258. The
                  - ≤                  - ≤
case when (k, l) = (8, 2) can be dealt with similarly as well. Namely, it gives

(n1 + 4)τ m1 < [13]
|                        - | α [n][ .]



Hence


(13)



m1
τ

 - n1 + 4

×���� 13 × (8 ×



13
<
(n1 + 4)α [n][ .]
���� [42] ) > 2 × 13(n



Since n 400, then α [n] - 2 13 (8 10 [42] ) > 2 13(n1 +4), which shows that the
≥ × × × ×
right–hand side of inequality (13) is at most 2/(n1 + 4) [2] . By Legendre’s criterion,
m/(n1 + 4) = pk/qk for some k = 0, 1, . . ., 99. We then get by an argument similar
to a previous one that

α [n] ≤ 13 × 136 × (8 × 10 [42] )
giving n ≤ 220. So, the conclusion is that n < 400 holds also in the case of the pair
(k, l) = (8, 2). However, this contradicts our working assumption that n ≥ 400.



Theorem 1 is therefore proved. ⊓⊔



Acknowledgements


We thank the referee for comments which improved the quality of this paper. We
also thank J. J. Bravo for spotting a computational oversight in a previous version
of this paper.


References


[1] A. Baker and H. Davenport,“The equations 3x [2] - 2 = y [2] and 8x [2] - 7 = z [2] ”, Quart.J of

Math. Ser.(2) 20 (1969), 129–137.

[2] A. Dujella and A. Peth˝o, “A generalization of a theorem of Baker and Davenport”, Quart.

J. Math. Oxford Ser. (2) 49 (1998), 291–306.

[3] A. Herschfeld, “The equation 2 [x] - 3 [y] = d”, Bull. Amer. Math. Soc. 41 (1935), 631.

[4] A. Herschfeld, “The equation 2 [x] - 3 [y] = d”, Bull. Amer. Math. Soc. 42 (1936), 231–234.

[5] E. M. Matveev, “An explicit lower bound for a homogeneous rational linear form in the

logarithms of algebraic numbers II”, Izv. Ross. Akad. Nauk Ser. Mat. 64 (2000), 125–180;
translation in Izv. Math. 64 (2000), 1217–1269.

[6] S. S. Pillai, “ On a [x] - b [y] = c”, J. Indian math. Soc. (N.S.) 2 (1936), 119–122.

[7] S. S. Pillai, “A correction to the paper On a [x] - b [y] = c”, J. Indian math. Soc. 2 (1937), 215.

[8] R. J. Stroeker and R. Tijdeman, “Diophantine equations”, in Computational methods in

number theory, Part II, vol. 155 of Math. Centre Tracts, Math. Centrum, Amsterdam, 1982,
321369.


AIMS Ghana (Biriwa), P.O. Box DL 676, Adisadel, Cape Coast, Central Region,
Ghana,


E-mail address: mahadi@aims.edu.gh, mihaja@aims.edu.gh


School of Mathematics, University of the Witwatersrand, Private Bag 3, Wits 2050,
Johannesburg, South Africa,


E-mail address: Florian.Luca@wits.ac.za


