## Remarks on sums of reciprocals of fractional parts

Bence Borda
Graz University of Technology
Steyrergasse 30, 8010 Graz, Austria


Email: borda@math.tugraz.at


Keywords: Diophantine approximation, continued fraction,


small fractional parts, Diophantine sum, metric number theory


Mathematics Subject Classification (2020): 11J54, 11J71, 11J83



Abstract
The Diophantine sums n=1 [∥][nα][∥][−][1] [and] n=1

the ergodic theory of circle rotations,
connection with Fourier analytic methods.

[�][N] [�][N]



The Diophantine sums n=1 [∥][nα][∥][−][1] [and] n=1 [n][−][1][∥][nα][∥][−][1] [appear] [in] [many] [different] [areas]

including the ergodic theory of circle rotations, lattice point counting and random walks, often
in connection with Fourier analytic methods. Beresnevich, Haynes and Velani gave estimates

[�][N] [�][N]

for these and related sums in terms of the Diophantine approximation properties of α that are
sharp up to a constant factor. In the present paper, we remove the constant factor gap between
the upper and the lower estimates, and thus find the precise asymptotics for a wide class of
irrationals. Our methods apply to sums with the fractional part instead of the distance from the
nearest integer function, and to sums involving shifts ∥nα + β∥ as well. We also comment on a
higher dimensional generalization of these sums.



n=1 [∥][nα][∥][−][1] [and] n

of circle rotations,

[N]

analytic methods.

[�][N]


## 1 Introduction

The subject of this paper is the asymptotic behavior of the Diophantine sums



N


n=1




N


n=1




n=1



1
(1)
n∥nα∥



n=1



1
and
∥nα∥



for various irrational α, where ∥· ∥ denotes the distance from the nearest integer function. These
sums appear in many different fields such as uniform distribution theory [21, 28], multiplicative
Diophantine approximation [4, 13], lattice point counting in polygons [2, 9, 22, 23, 31], dynamical
systems [10, 15, 16, 17] and random walks [6, 7, 8, 33]. We refer to [3, 4] for a comprehensive survey.

The behavior of the more general sum n=1 [n][−][p][∥][nα][∥][−][q] [is] [highly] [sensitive] [to] [the] [value] [of] [the]

exponents p, q ≥ 0 [27]. Sharp estimates in the case p = q = 2 were given in [2], and in the case
p = q - 1 in [11]. The case p - q leads to [�] convergent [N] series for certain irrationals [12]. For higher
dimensional generalizations of the sums in (1), see [1, 19, 20, 29].

Hardy and Littlewood [22, 23, 24], Haber and Osgood [21], Kruse [27] and more recently Beresnevich, Haynes and Velani [4] gave estimates for the sums in (1) in terms of the Diophantine
approximation properties of α that are sharp up to a constant factor. The main goal of the present
paper is to remove the constant factor gap between the upper and the lower estimates, thereby
establishing the precise asymptotics.

Recall that an irrational α is called badly approximable if infn∈N n∥nα∥   - 0. The best known
estimates for such an α are [1] [4]



The behavior of the more general sum n

p, q ≥ 0 [27]. Sharp estimates in
q - 1 in [11]. The case p - q leads to [�][N]



N


n=1




1
n∥nα∥ [≤] [33(log][ N] [)][2][ +][ O][(log][ N] [)][.]



N log N ≤



N


n=1




n=1



1 1
and [≤]
∥nα∥ [≪] [N][ log][ N] 2 [(log][ N] [)][2]



Our first result improves these.



1For the sake of readability, with a slight abuse of notation in all error terms log x := log max{e, x}.


1


Theorem 1. Let α be a badly approximable irrational. For any N ≥ 1,



N


n=1




N


n=1




1
n∥nα∥ [= (log][ N] [)][2][ +][ O][(log][ N] [)]



n=1



1

[+][ O][(][N] [)] and
∥nα∥ [= 2][N][ log][ N]



with implied constants depending only on α.



The only previously known precise asymptotic result (without a constant factor gap between
the upper and the lower estimates) for the sums in (1) appeared in an obscure paper of Erd˝os from
1948 [18], in which he showed that



N


n=1
∥nα∥≥�1/(2N )



1
and
∥nα∥ [∼] [2][N][ log][ N]



N


n=1




1
for a.e. α. (2)
n∥nα∥ [∼] [(log][ N] [)][2]



This result seems to have escaped the attention of several later authors who subsequently proved
weaker estimates in the metric setting. We learned about (2) from the recent historical survey [3],
and it served as the starting point of our investigations. Our next result improves (2) by finding the
precise order of the error term.


Theorem 2. Let c > 0 be an arbitrary constant, and let ϕ be a positive nondecreasing function on
(0, ∞). If k=1 [1][/ϕ][(][k][)] [<][ ∞][,] [then] [for] [a.e.] [α][,]


N

1

[�][∞] [1][/][2]



k=1 [1][/ϕ][(][k][)] [<][ ∞][,] [then] [for] [a.e.] [α][,]



N


n=1

�∥≥



n=1
∥nα∥≥c/N



1

[+][ O][(][Nϕ][(log][ N] [)][1][/][2][)][,]
∥nα∥ [= 2][N][ log][ N]



N


n=1




n=1



1
n∥nα∥ [= (log][ N] [)][2][ +][ O][(][ϕ][(log][ N] [) + log][ N][ log log][ N] [)]



with implied constants depending only on c, ϕ and α. If k


N

1

[�][∞]



,



depending only on c, ϕ and α. If k=1 [1][/ϕ][(][k][) =][ ∞][,] [then] [for] [a.e.] [α] [the] [sets]


N

1

N ∈ N : [�] [+][ Nϕ][(log][ N] [)][1][/][2],

∥nα∥ [≥] [2][N][ log][ N]

- n=1 






N ∈ N :



N


n=1

�∥≥



n=1
∥nα∥≥c/N



1

[+][ Nϕ][(log][ N] [)][1][/][2]
∥nα∥ [≥] [2][N][ log][ N]



N ∈ N :




N


n=1




1
n∥nα∥ [≥] [(log][ N] [)][2][ +][ ϕ][(log][ N] [)]

        


have upper asymptotic density 1.


Recall that the upper asymptotic density of a set A ⊆ N is defined as lim supN →∞ |A ∩ [1, N ]|/N .
In particular, for a.e. α we have



N


n=1
∥nα�∥≥c/N



1

[+][ O][(][N] [(log][ N] [)][1][/][2][(log log][ N] [)][1][/][2+][ε][)][,]
∥nα∥ [= 2][N][ log][ N]



N


n=1




1
n∥nα∥ [= (log][ N] [)][2][ +][ O][(log][ N] [(log log][ N] [)][1+][ε][)]



with any ε - 0, but these fail with ε = 0. Note that the cutoff ∥nα∥≥ c/N in the first sum is
necessary, as for a.e. α we have ∥nα∥ < (n log n log log n) [−][1] for infinitely many n ∈ N.

Our main results, Theorems 3 and 4 on the sums in (1) with a general irrational α are presented
in Section 2. We discuss closely related sums involving fractional parts and shifts ∥nα + β∥, and
comment on a higher dimensional generalization in Section 3.


2


## 2 Main estimates

For the rest of the paper, α is an irrational number with continued fraction α = [a0; a1, a2, . . .]
and convergents pk/qk = [a0; a1, a2, . . ., ak]. Set sK = k=1 [a][k][.] We refer to [26] for a general

introduction to continued fractions.

[�][K]

2.1 General irrationals


In this section, we prove our main estimates for the sums in (1) with a general irrational α.


Theorem 3. Let c > 0 be an arbitrary constant. For any K ≥ 0 and qK ≤ N < qK+1,



N


n=1
∥nα�∥≥c/N



1

[+][ O]
∥nα∥ [= 2][N][ log][ N]



(a [1] K [/] +1 [2] [+ log][ s][K][+1][)][N]




.




If in addition 4(caK+1) [1][/][2] qK ≤ N, then



N


n=1
∥nα�∥≥c/N



1

[+][ q][K][+1][ −] [O][((log][ s][K][+1][)][N] [)][.]
∥nα∥ [≥] [2][N][ log][ N]



The implied constants depend only on c.


Proof. If N ≤ 4c, then


0 ≤



N


n=1

�∥≥



n=1
∥nα∥≥c/N



1

≪ 1,

∥nα∥ [≤] [N] c [ 2]



and the claims trivially follow. We may thus assume that N - 4c.



Summing the identity ∥nα∥ [−][1] =



∞

Summing the identity ∥nα∥ [−][1] = 0 t [−][2] `1` {∥nα∥≤t} dt over all 1 ≤ n ≤ N such that ∥nα∥≥ c/N

yields

                 


N


n=1

�∥≥



∞


c/N




c/N



1

[|{][1][ ≤] [n][ ≤] [N] [:] [c/N] [≤∥][nα][∥≤] [t][}|] [d][t.] (3)
t [2]



n=1
∥nα∥≥c/N



1
∥nα∥ [=]



Let R = 8 [1] [(][s][K][ +] [N/q][K] [)+] [c][, and note that][ c/N] [≤] [R/N] [≤] [1][/][2.] [The latter] [inequality] [follows from the]

assumption c < N/4 and the general estimate sK ≤ qK, which can be easily seen e.g. by induction
on K. We will estimate the integral in (3) on the intervals [c/N, R/N ], [R/N, 1/2] and [1/2, ∞)
separately.

The integral on [1/2, ∞) is negligible:



∞


1/2




1

[|{][1][ ≤] [n][ ≤] [N] [:] [c/N] [≤∥][nα][∥≤] [t][}|] [d][t][ ≤]
t [2]



∞


1/2




N

[d][t][ = 2][N.] (4)
t [2]



Consider now the integral on [R/N, 1/2]. Let DN (α) denote the discrepancy of the point set {nα},
1 ≤ n ≤ N . That is,



N


n=1




DN (α) = sup

I⊆[0,1]



�����



n=1



`1` I({nα}) − λ(I)N



,
�����



where the supremum is over all intervals I ⊆ [0, 1], and λ is the Lebesgue measure. In particular,



|{1 ≤ n ≤ N : c/N ≤∥nα∥≤ t}| = 2 t − [c]

N

              


N + O(DN (α)) uniformly in t ∈ [R/N, 1/2].


3


A classical discrepancy estimate [28, p. 126] states that DN (α) ≤ 2(sK + N/qK ) ≪ R. Therefore



1/2


R/N




= 2N log N + O(N log R).



(5)



1

[|{][1][ ≤] [n][ ≤] [N] [:] [c/N] [≤∥][nα][∥≤] [t][}|] [d][t][ =]
t [2]



1/2


R/N




R/N



2Nt − 2c + O(DN (α))
dt
t [2]



Finally, consider the integral on [c/N, R/N ]. We will show that



R/N


c/N




1

[|{][1][ ≤] [n][ ≤] [N] [:] [∥][nα][∥≤] [t][}|] [d][t][ ≪] [(][a][1] K [/] +1 [2] [+ log][ R][)][N.] (6)
t [2]



For any 1 ≤ n < n [′] ≤ N we have 1 ≤ n [′] - n < qK+1, hence by the best rational approximation
property of continued fraction convergents, ∥n [′] α − nα∥≥∥qKα∥≥ 1/(2qK+1). The pigeonhole
principle thus shows that


|{1 ≤ n ≤ N : ∥nα∥≤ t}| ≤ 4qK+1t + 1,



therefore
R/N


c/N

         


1

[|{][1][ ≤] [n][ ≤] [N] [:] [∥][nα][∥≤] [t][}|] [d][t][ ≪] [q][K][+1][ log][ R.] (7)
t [2]



The previous formula implies (6) whenever N ≫ qK+1.

It remains to prove (6) when, say, N < qK+1/4. Let A = {1 ≤ n ≤ N : qK | n} and
B = {1 ≤ n ≤ N : qK ∤ n}. Consider an element n = jqK ∈ A with some integer 1 ≤ j ≤ N/qK,
and observe that ∥jqK α∥≤ t implies that j ≤ 2qK+1t. In particular,



N
qK




.




|{n ∈ A : ∥nα∥≤ t}| ≤ min



, 2qK+1t



If N ≤ (qKqK+1) [1][/][2], then



R/N


c/N




1

[|{][n][ ∈] [A] [:] [∥][nα][∥≤] [t][}|] [d][t][ ≤]
t [2]



R/N


c/N




K

dt ≤ [N][ 2]
t [2] cqK



cqK



N/qK



≪ a [1] K [/] +1 [2] [N.]



If N - (qKqK+1) [1][/][2], then again



R/N


c/N




N [2]
≪ qK+1 log



1

[|{][n][ ∈] [A] [:] [∥][nα][∥≤] [t][}|] [d][t][ ≤]
t [2]



cN/(qK qK+1)


c/N




c/N



∞


cN/(qK qK+1)




N/qK

dt
t [2]



2qK+1t
dt +
t [2]



qKqK+1



+ qK+1



≪ a [1] K [/] +1 [2] [N.]



Consider now Bj = {n ∈ B : jqK < n < (j +1)qK } with some integer 0 ≤ j < ⌈N/qK ⌉. Observe
that |nα−npK/qK| ≤ n/(qKqK+1) < 1/qK, and that npK (mod qK) attains nonzero residue classes.
Therefore the set {nα}, n ∈ Bj coincides with {ℓ/qK : 1 ≤ ℓ ≤ qK − 1} (or a subset thereof in case
j = ⌈N/qK ⌉− 1) up to an error of 1/qK .

Since sgn(α  - pK/qK) = (−1) [K], for all n ∈ Bj with npK ≡ (−1) [K][−][1] (mod qK), we have
∥nα∥≥ 1/qK. The identity qKpK−1 - qK−1pK = (−1) [K] shows that the unique n ∈ Bj with
npK ≡ (−1) [K][−][1] (mod qK) is n = jqK + qK−1. The assumption N < qK+1/4 ensures that



1
∥(jqK + qK−1)α∥ = ∥qK−1α∥− j∥qK α∥≥ - [N]
2qK qK


4



1

qK+1



1

- .
4qK


In particular, ∥nα∥≥ 1/(4qK ) for all n ∈ B. Since {nα}, n ∈ Bj is well approximated by (a subset
of) {ℓ/qK : 1 ≤ ℓ ≤ qK - 1}, we have


|{n ∈ Bj : ∥nα∥≤ t}| ≪ qKt uniformly in 1/(4qK ) ≤ t ≤ 1/2,


and by summing over 0 ≤ j < ⌈N/qK ⌉,


|{n ∈ B : ∥nα∥≤ t}| ≪ Nt uniformly in 1/(4qK ) ≤ t ≤ 1/2.



Therefore
R/N


c/N

       


1

[|{][n][ ∈] [B] [:] [∥][nα][∥≤] [t][}|] [d][t][ ≪]
t [2]



R/N


1/(4qK )




Nt

[d][t][ ≪] [N][ log][ R.]
t [2]



Adding our estimates for n ∈ A and n ∈ B leads to (6). Formulas (3)–(6) yield



N


n=1
∥nα�∥≥c/N


as claimed.



1

[+][ O]
∥nα∥ [= 2][N][ log][ N]



(a [1] K [/] +1 [2] [+ log][ R][)][N]




= 2N log N + O




(a [1] K [/] +1 [2] [+ log][ s][K][+1][)][N]




(a [1] K [/][2]




,




Suppose now that 4(caK+1) [1][/][2] qK ≤ N, and let us prove the lower bound. We may assume that
aK+1 is large in terms of c. In particular, R/N - 8c/N, and formulas (3)–(5) yield



N


n=1
∥nα�∥≥c/N



1

[+]
∥nα∥ [≥] [2][N][ log][ N]



8c/N


c/N




1

[|{][1][ ≤] [n][ ≤] [N] [:] [c/N] [≤∥][nα][∥≤] [t][}|] [d][t][ −] [O][(][N][ log][ R][)][.]
t [2]



Let c/N ≤ t ≤ 8c/N . Observe that (qK + qK+1)c/N ≤ j ≤ tqK+1 implies both c/N ≤∥jqK α∥≤ t
and j ≤ N/qK, the latter by the assumption 4(caK+1) [1][/][2] qK ≤ N . Therefore


|{1 ≤ n ≤ N : c/N ≤∥nα∥≤ t}| ≥ tqK+1 − (qK + qK+1)c/N         - 1,



and so

8c/N


c/N



Hence



1

[|{][1][ ≤] [n][ ≤] [N] [:] [c/N] [≤∥][nα][∥≤] [t][}|] [d][t][ ≥] [(log 8)][q][K][+1][ −] [7] [+][ q][K][+1][)][ −] [N]
t [2] 8 [(][q][K] c [≥] [q][K][+1][ −] [O][(][N] [)][.]



N


n=1
∥nα�∥≥c/N



1

[+][ q][K][+1][ −] [O][(][N][ log][ R][) = 2][N][ log][ N] [+][ q][K][+1][ −] [O][((log][ s][K][+1][)][N] [)][,]
∥nα∥ [≥] [2][N][ log][ N]



as claimed.


Theorem 4. For any K ≥ 0 and qK ≤ N < qK+1,



N


n=1





[+][ a][K][+1]
6 [s][K]

1≤j≤

   


1 [π][2]
n∥nα∥ [= (log][ N] [)][2][ +] 6



1≤j≤N/qK



�Kk=1+1

 






a [1] k [/][2] log ak + (log sK+1) log N



a [1][/][2]



1

[+][ O]
j [2]



with a universal implied constant.



5


Proof. We estimate the contribution of the terms with ∥nα∥ < 1/(2n) and ∥nα∥≥ 1/(2n) separately.

Let 0 ≤ k ≤ K, and consider the integers qk ≤ n < qk+1. If ∥nα∥ < 1/(2n), then by Legendre’s
theorem [26, p. 30] we have qk | n. A given multiple n = jqk satisfies ∥jqkα∥ < 1/(2jqk) if and only
if j < (2qk∥qkα∥) [−][1][/][2] . Therefore



1≤j<(2qk∥qkα∥) [−][1][/][2]

 


k∥q




qk≤n<qk+1
∥nα∥�<1/(2n)



1
n∥nα∥ [=]



1
jqk∥jqkα∥ [,]



consequently



N


n=1
∥nα∥�<1/(2n)


Letting


we have



1
n∥nα∥ [=]


=



K−1


k=0



K−1


k=0




K+1 [)]



1≤j<(2qk∥qkα∥) [−][1][/][2]

 


1
jqk∥jqkα∥ [+]

1≤j≤min{(2qK ∥qK α∥) [−][1][/][2],N/qK }

    


1
jqK ∥jqK α∥



1
+
qK∥qKα∥








1≤j≤

 











1≤j≤N/qK



k=0



1
qk∥qkα∥



π2

6




k+1 [)]
6 [+][ O][(][a][−][1][/][2]



1

[+][ O][(][a][−] K [1] +1 [/][2]
j [2]



(8)



= [π][2]

6



K


k=1




k=1







1

[+][ O]
j [2]



�Kk=1+1

 


a [1][/][2]



ak + aK+1



1≤j≤N/qK

 


k



.



TN =



N


n=1
∥nα∥≥�1/(2N )



1
∥nα∥ [,]



n−1


ℓ=1
∥ℓα∥≥�1/(2n)



1 [=] [1]
n∥nα∥ `[1]` [{∥][nα][∥≥][1][/][(2][n][)][}] n



1 [=] [1]
n∥nα∥ `[1]` [{∥][nα][∥≥][1][/][(2][n][)][}] n




- ℓ=1n

∥ℓα∥≥�1/(2n)




- ℓ=1n

∥ℓα∥≥�1/



1
∥ℓα∥ [−]



n−1


ℓ=1

�1/



1
∥ℓα∥











= [1]

n



= [1]







Tn − Tn−1 −



n−1


ℓ=1
1/(2n)≤∥ℓα�∥<1/(2(n−1))



1
∥ℓα∥



= [T][n][ −] [T][n][−][1] + O

n



�nℓ=1−1

 

```
1
```

{1/(2n)≤∥ℓα∥<1/(2(n−1))}







.



Summation by parts resp. switching the order of summation leads to



N


n=1
∥nα∥≥�1/(2n)



1
n∥nα∥ [=]



N −1


n=1




Tn

[T][N]
n(n + 1) [+] N [+][ O]



Tn

[T][N]
n(n + 1) [+] N



�Nℓ=1−1

 

```
1
```

{1/(2N )≤∥ℓα∥<1/(2ℓ)}

      


.



As above, Legendre’s theorem shows that


in the previous formula is ℓ=1 `[1]` [{][1][/][(2][N] [)][≤∥][ℓα]

[�]

[N] [−][1]



qk≤ℓ<qk+1 `[1]` [{∥][ℓα][∥][<][1][/][(2][ℓ][)][}] [≪] [a][1] k [/] +1 [2] [,] [hence] [the] [error] [term]



in the previous formula is ℓ=1

[�][N] [−][1]



ℓ=1 `[1]` [{][1][/][(2][N] [)][≤∥][ℓα][∥][<][1][/][(2][ℓ][)][}] [≪] [�][K] k=1 [+1]

[N] [−][1]



k [K] =1 [+1] [a][1] k [/][2]



k . An application of Theorem 3



6


with c = 1/2 gives


N −1


n=1

  






Tn
n(n + 1) [=]



N −1


n=1




2 log n
n + 1 [+][ O]







+1



K


k=0




k=0









a [1][/][2]



k+1



N −1


n=1




log sK+1

n



a [1] k [/][2] log ak + (log sK+1) log N



a [1][/][2]



qk≤n<qk+1

 


+
n



= (log N ) [2] + O



�Kk=1+1

 


,



k=1



and TN /N ≪ log N + a [1] K [/] +1 [2] [+ log][ s][K][+1][.] [Therefore]



N


n=1
∥nα∥≥�1/(2n)



1
n∥nα∥ [= (log][ N] [)][2][ +][ O]



�Kk=1+1

 


a [1] k [/][2] log ak + (log sK+1) log N







,



which together with (8) proves the claim.


2.2 Corollaries


Theorems 3 and 4 establish the asymptotics of the sums in (1) for a large class of irrational α. For
instance, we immediately obtain



N


n=1
∥nα�∥≥c/N



1
if ak = o(k [2] ),
∥nα∥ [∼] [2][N][ log][ N]



N


n=1




1
if sk = o(k [2] ).
n∥nα∥ [∼] [(log][ N] [)][2]



As a further example, consider Euler’s number e = [2; 1, 2, 1, . . ., 1, 2n, 1, . . .]. The convergent denominators grow at the rate log qk = (k/3) log k + O(k), and sK = K [2] /9 + O(K). Theorems 3 and
4 thus give



N


n=1
∥nα�∥≥c/N







1

[+][ O]
∥ne∥ [= 2][N][ log][ N]



N (log N ) [1][/][2]

(log log N ) [1][/][2]




,



N


n=1








1 [π][2]
n∥ne∥ [= (log][ N] [)][2][ +] 6




[2] (log N ) [2]

6 [·] (log log N




[+][ O]
(log log N ) [2]



(log N ) [3][/][2]

- (log log N ) [1][/][2]



.



We will need certain basic facts from the metric theory of continued fractions in order to deduce
the a.e. asymptotics from Theorems 3 and 4. Khinchin and L´evy showed that log qk ∼ 12 log 2π [2] [k] [for]
a.e. α, whereas Borel and Bernstein proved that given a positive function ϕ, for a.e. α we have
ak ≥ ϕ(k) for infinitely many k ∈ N if and only if k=1 [1][/ϕ][(][k][)] [=] [∞][.] [A] [theorem] [of] [Diamond] [and]

Vaaler [14] on trimmed sums of partial quotients states that

[�][∞]



ak ≥ ϕ(k) for infinitely many k ∈ N if and only if k=1 [1][/ϕ][(][k][)] [=] [∞][.] [A] [theorem] [of] [Diamond] [and]

Vaaler [14] on trimmed sums of partial quotients states that



lim
K→∞



K
k=1 [a][k][ −] [max][1][≤][k][≤][K][ a][k]

K log K





[ −] [max][1][≤][k][≤][K][ a][k] 1

= for a.e. α. (9)
K log K log 2



We refer to the monograph [25] for the proof of all these results and for more context.


7


Proof of Theorem 2. Assume first that k=1 [1][/ϕ][(][k][)] [<] [∞][.] [By] [the] [Khinchin–L´evy] [and] [Borel–]

Bernstein theorems mentioned above, we have aK+1 ≤ ϕ(K/100) ≤ ϕ(log N ) for all but finitely
many K, and also log sK+1 ≪ log K ≪ log log [�][∞] N . Theorem 3 thus yields



N


n=1
∥nα�∥≥c/N



1

[+][ O][(][Nϕ][(log][ N] [)][1][/][2][ +][ N][ log log][ N] [)][.]
∥nα∥ [= 2][N][ log][ N]



Since ϕ is nondecreasing and k

error term in the previous formula

By the Diamond–Vaaler [�][∞]



Since ϕ is nondecreasing and k=1 [1][/ϕ][(][k][)][ <][ ∞][, we have][ k/ϕ][(][k][)][ →] [0.] [In particular, the][ N][ log log][ N]

error term in the previous formula is negligible compared to Nϕ(log N ) [1][/][2], as claimed.



By the Diamond–Vaaler theorem (9),



sK+1 ≪ max [≪] [ϕ][(][K/][100) +][ K][ log][ K] [≪] [ϕ][(log][ N] [) + log][ N][ log log][ N.]
1≤k≤K+1 [a][k][ +][ K][ log][ K]


Theorem 4 thus yields



N


n=1




1
n∥nα∥ [= (log][ N] [)][2][ +][ O][ (][ϕ][(log][ N] [) + log][ N][ log log][ N] [)][,]



as claimed.



Assume next that k

positive and

a.e. α we have aK [�] +1 [∞]



Assume next that k=1 [1][/ϕ][(][k][)] [=][ ∞][.] [Fix a small][ ε >][ 0.] [The function][ ϕ][∗][(][x][) = 4][ε][−][2][ϕ][(100][x][)+][x][ is]

also positive and nondecreasing, and satisfies k=1 [1][/ϕ][∗][(][k][) =][ ∞][.] [By the] [Borel–Bernstein] [theorem,]

for a.e. α we have aK [�] +1 [∞] ≥ ϕ [∗] (K) ≥ K for infinitely many K. Theorem 3 gives that for infinitely
many K and any 4(caK+1) [1][/][2] qK ≤ N ≤ ε [−][1] a [�][1][/][2][∞][q][K][,]



also positive and nondecreasing, and satisfies k=1 [1][/ϕ][∗][(][k][) =][ ∞][.] [By the] [Borel–Bernstein] [theorem,]

for a.e. α we have aK+1 ≥ ϕ [∗] (K) ≥ K for infinitely many K. Theorem 3 gives that for infinitely
many K and any 4(caK+1) [1][/][2] qK ≤ N ≤ ε [−][1] a [�][1] K [/] +1 [2][∞][q][K][,]



K+1 [q][K][,]



N


n=1
∥nα�∥≥c/N



1

[+][ q][K][+1][ −] [O][((log][ s][K][+1][)][N] [)]
∥nα∥ [≥] [2][N][ log][ N]



≥ 2N log N + εa [1][/][2]



≥ 2N log N + [ε]



K+1 [N] [−] [O][(][N][ log log][ N] [)]



K+1 [N]
2 [a][1][/][2]



≥ 2N log N + Nϕ(log N ) [1][/][2] .


In particular, the upper asymptotic density of the set











N ∈ N :



N


n=1
∥nα�∥≥c/N



1

[+][ Nϕ][(log][ N] [)][1][/][2]
∥nα∥ [≥] [2][N][ log][ N]



is at least 1 − 4c [1][/][2] ε. Since ε > 0 was arbitrary, the upper asymptotic density is 1, as claimed.

Similarly, for a.e. α we have aK+1 = max1≤k≤K+1 ak ≥ 2ϕ(100K) + K log K log log K for infinitely many K. Theorem 4 gives that for infinitely many K and any qK ≤ N < qK+1,



N


n=1




≥ (log N ) [2] + [1] [≥] [(log][ N] [)][2][ +][ ϕ][(log][ N] [)][.]

2 [a][K][+1]



1

K+1 [log][ a][K][+1][ + log][ N][ log log][ N] [)]

n ∥nα∥ [≥] [(log][ N] [)][2][ +][ a][K][+1][ −] [O][(][a][1][/][2]



In particular, the set


N ∈ N :

       


N


n=1




n=1



1
n∥nα∥ [≥] [(log][ N] [)][2][ +][ ϕ][(log][ N] [)]

        


has upper asymptotic density 1, as claimed.



8


2.3 Badly approximable irrationals


In the special case of a badly approximable α Theorems 3 and 4 yield the value of the sums in (1)
up to an error O(N log log N ) resp. O(log N log log N ). We now show how to modify the proof to
remove the factor log log N from the error terms.


Proof of Theorem 1. We have ∥nα∥≥ c/N for all 1 ≤ n ≤ N with a suitably small constant
0 < c < 1/2 depending only on α, hence



N


n=1




1
∥nα∥ [=]



∞


c/N




1

[:] [∥][nα][∥≤] [t][}|][ d][t.]
t [2][ |{][1][ ≤] [n][ ≤] [N]



The contribution of the integral on [1/2, ∞) is negligible:



∞


1/2




1

[:] [∥][nα][∥≤] [t][}|][ d][t][ ≤]
t [2][ |{][1][ ≤] [n][ ≤] [N]



∞


1/2




N

[d][t][ = 2][N.]
t [2]



To estimate the integral on [c/N, 1/2], we use the local discrepancy estimates [30, Theorem 2]



max [:] [{][nα][} ≤] [t][}| −] [tN] [) =]
1≤N<qK+1 [(][|{][1][ ≤] [n][ ≤] [N]



K


k=1
k�even



{qkt} (ak+1(1 −{qkt}) + {qk+1t} −{qk−1t}) + O(1),



min [:] [{][nα][} ≤] [t][}| −] [tN] [) =][ −]
1≤N<qK+1 [(][|{][1][ ≤] [n][ ≤] [N]



K


k=1
k�odd



k=1
k odd



{qkt} (ak+1(1 −{qkt}) + {qk+1t} −{qk−1t}) + O(1)



with universal implied constants, where {·} is the fractional part function. In the special case of a
badly approximable α these estimates immediately show that for all 1 ≤ N < qK+1,



K


k=1
qk�>1/t



1 + 1 ≪ log(tN ) + 1.



||{1 ≤ n ≤ N : {nα} ≤ t}| − tN | ≪



K


k=1




{qkt} + 1 ≪



K


k=1
qk�≤1/t



qkt +



k=1



In the last step we used the fact that j=1 [q][j] [≤] [3][q][k][,] [and] [that] [there] [are] [≪] [log(][B/A][) + 1] [convergent]

denominators qk that fall in any given interval [A, B]. Since −α is also badly approximable, we
can similarly estimate the number of [�] 1 [k] ≤ n ≤ N such that {−nα} ≤ t, that is, {nα} ≥ 1 − t. In
particular,


|{1 ≤ n ≤ N : ∥nα∥≤ t}| = 2tN + O (log(tN ) + 1) uniformly in 0 < t ≤ 1/2. (10)


We mention that (10) can also be easily deduced from an explicit formula for the local discrepancy
due to T. S´os [32]. Hence



1/2


c/N




1

[:] [∥][nα][∥≤] [t][}|][ d][t][ = 2][N][ log][ N] [+][ O][(][N] [)][,]
t [2][ |{][1][ ≤] [n][ ≤] [N]



and the claim n=1 [1][/][∥][nα][∥] [=] [2][N][ log][ N] [+] [O][(][N] [)] [follows.] Summation by parts then yields

Nn=1 [1][/][(][n][∥][nα][∥][) = (log][ N] [)][2][ +][ O][(log][ N] [),] [as] [claimed.]

[�][N]



9


## 3 Related Diophantine sums

3.1 Sums with fractional parts


Theorems 1, 2, 3, 4 have perfect analogues with the distance from the nearest integer function ∥· ∥
replaced by the fractional part function {·}.


Theorem 5. Let c > 0 be an arbitrary constant. For any K ≥ 0 and qK ≤ N < qK+1,



N


n=1
{nα�}≥c/N



1

[+][ O]
{nα} [=][ N][ log][ N]



( `1` {K+1 odd}a [1] K [/] +1 [2] [+ log][ s][K][+1][)][N]




( `1` {K+1 odd}a [1] K [/][2]




.




If in addition 4(caK+1) [1][/][2] qK ≤ N and K + 1 is odd, then



N


n=1
{nα�}≥c/N



1

[+][ q][K][+1][ −] [O][((log][ s][K][+1][)][N] [)][.]
{nα} [≥] [N][ log][ N]



The implied constants depend only on c. Further, for any K ≥ 0 and qK ≤ N < qK+1,



N


n=1





[π][2]
2 [(log][ N] [)][2][ +] 6



K


k=1
k�odd



1
n{nα} [=1] 2



6



1
j [2]



1≤j≤N/qK

 


ak + `1` {K+1 odd}aK+1







+ O


with a universal implied constant.




- Kk=1+1

k�odd



a [1] k [/][2] log ak + (log sK+1) log N



Proof. This is a straightforward modification of the proof of Theorems 3 and 4. The parity conditions follow from the fact that p2k/q2k < α < p2k+1/q2k+1 for all k ≥ 0.


The same holds for the sums



N


n=1
1−{nα�}≥c/N



1
and
1 −{nα}



N


n=1




1
n(1 −{nα})



with “odd” replaced by “even”. Theorem 2 also remains true with ∥nα∥ replaced either by {nα}/2
or by (1 −{nα})/2. The proof is identical to that of Theorem 2; note that the Borel–Bernstein
theorem holds without any monotonicity assumption on ϕ, so the parity conditions do not cause
any difficulty.

A straightforward modification of the proof of Theorem 1 similarly shows that for any badly
approximable α,



N


n=1




1

[+][ O][(][N] [)] and
{nα} [=][ N][ log][ N]



N


n=1




1 [1]
n{nα} [=] 2 [(log][ N] [)][2][ +][ O][(log][ N] [)][,]



and the same holds with {nα} replaced by 1 −{nα}.


10


3.2 Shifted sums


Some of our methods apply to shifted Diophantine sums as well. Here we only focus on the case
of a badly approximable α, for which we find the precise asymptotics. All previously known results
on shifted Diophantine sums have a constant factor gap between the upper and the lower estimates

[4, 5].


Theorem 6. Let α be a badly approximable irrational, and let β ∈ R. For any N ≥ 1,



N

1

[+][ O][(][N][ log log][ N] [)]
∥nα + β∥ [= 2][N][ log][ N]

n=1
n�=n0



with an implied constant depending only on α, where n0 = n0(α, β, N ) ∈ [1, N ] is an integer for
which min1≤n≤N ∥nα + β∥ = ∥n0α + β∥. If in addition inf n∈N(n log log n)∥nα + β∥ - 0, then



N


n=1




1

[+][ O][(][N][ log log][ N] [)][,]
∥nα + β∥ [= 2][N][ log][ N]



N


n=1




1
n∥nα + β∥ [= (log][ N] [)][2][ +][ O][(log][ N][ log log][ N] [)]



with implied constants depending only on α and β.


Proof. For any integers 1 ≤ n < n [′] ≤ N, we have ∥(nα + β) − (n [′] α + β)∥≥ 2c/N with a suitably
small constant c - 0 depending only on α. In particular, for all 1 ≤ n ≤ N, n = n0 we have
∥nα + β∥≥ c/N . One readily checks that formulas (3), (4), (5) and (7) in the proof of Theorem 3
remain true with an arbitrary shift β, hence



N

1

[+][ O][(][N][ log log][ N] [)][,]
∥nα + β∥ [= 2][N][ log][ N]

n=1
n�=n0



as claimed.



Under the additional assumption inf n∈N(n log log n)∥nα + β∥  - 0 the contribution of the n = n0
term is O(N log log N ), thus n=1 [1][/][∥][nα][+][β][∥] [= 2][N][ log][ N][ +][O][(][N][ log log][ N] [), as claimed.] [Summation]

by parts then yields n=1 [1][/][(][n][∥][nα][ +][ β][∥][) = (log][ N] [)][2][ +][ O][(log][ N][ log log][ N] [),] [as] [claimed.]

[�][N]

[�][N]



term is O(N log log N ), thus n=1 [1][/][∥][nα][+][β][∥] [= 2][N][ log][ N][ +][O][(][N][ log log][ N] [), as claimed.] [Summation]

by parts then yields n=1 [1][/][(][n][∥][nα][ +][ β][∥][) = (log][ N] [)][2][ +][ O][(log][ N][ log log][ N] [),] [as] [claimed.]

[�]

Similarly, for any badly approximable α and any β ∈ R,

[�][N]



n [N] =1 [1][/][(][n][∥][nα][ +][ β][∥][) = (log][ N] [)][2][ +][ O][(log][ N][ log log][ N] [),] [as] [claimed.]



Similarly, for any badly approximable α and any β ∈ R,



N


n=1
n�=n [′]



n=1
n=n [′]



1

[+][ O][(][N][ log log][ N] [)]
{nα + β} [=][ N][ log][ N]



0



with an implied constant depending only on α, where n [′]



with an implied constant depending only on α, where n [′] 0 [=] [n][′] 0 [(][α, β, N] [)] [∈] [[1][, N] []] [is] [an] [integer] [for]

which min1≤n≤N {nα + β} = {n [′] 0 [α][ +][ β][}][.] [If] [in] [addition] [inf][n][∈][N][(][n][ log log][ n][)][{][nα][ +][ β][}][ >][ 0,] [then]



0 [α][ +][ β][}][.] [If] [in] [addition] [inf][n][∈][N][(][n][ log log][ n][)][{][nα][ +][ β][}][ >][ 0,] [then]



N


n=1




1

[+][ O][(][N][ log log][ N] [)][,]
{nα + β} [=][ N][ log][ N]



N


n=1




1 [1]
n{nα + β} [=] 2 [(log][ N] [)][2][ +][ O][(log][ N][ log log][ N] [)]



with implied constants depending only on α and β. The same holds with {nα + β} replaced by
1 −{nα + β}.


11


3.3 A higher dimensional generalization


There are several natural higher dimensional generalizations of the sums in (1), which have been
studied using Fourier analysis [1, 29], geometry of numbers [4] and lattices [19, 20]. In this setting,
a vector α ∈ R [d] is called badly approximable if infn∈Zd\{0} ∥n∥ [d] ∞ [· ∥][n][1][α][1] [+][ · · ·][ +][ n][d][α][d][∥] [>] [0,] [where]

∥n∥∞ = max1≤k≤d |nk|. Here we only comment on a result of Fregoli [19], who showed that for any
badly approximable vector α ∈ R [d],



N [d] log N ≪



n∈[−N,N ] [d] \{0}

 


1
∥n1α1 + · · · + ndαd∥ [≪] [N][ d][ log][ N.]



His main result in fact yields the precise asymptotics of the previous sum, in particular giving an
alternative proof of Theorem 1 based on lattices.


Theorem 7. Let α ∈ R [d] be a badly approximable vector. For any N ≥ 1,



N,N




n∈[−N,N ] [d] \{0}



1

[+][ O][(][N][ d][)][,]
∥n1α1 + · · · + ndαd∥ [=][ d][2][d][+1][N][ d][ log][ N]



n∈[−N,N ] [d] \{0}

 


1
∥n∥ [d] ∞ - ∥n1α1 + · · · + ndαd∥ [=][ d][2][2][d][(log][ N] [)][2][ +][ O][(log][ N] [)]



with implied constants depending only on α.


Proof. The main result [19, Proposition 1.3] states that


|{n ∈ [−N, N ] [d] \{0} : ∥n1α1 + · · · + ndαd∥≤ t}| = 2 [d][+1] tN [d] + O



t [d/][(][d][+1)] N [d][2][/][(][d][+1)][�]




uniformly in 0 < t ≤ 1/2. Using this instead of formula (10), the rest of the proof is identical to
that of Theorem 1. Writing



N


ℓ=1




∥n∥∞=ℓ




n∈[−N,N ] [d] \{0}

 


1
∥n∥ [d] ∞ - ∥n1α1 + · · · + ndαd∥ [=]



1
ℓ [d]



1
∥n1α1 + · · · + ndαd∥ [,]



the second claim follows from summation by parts.

## Acknowledgments


The author is supported by the Austrian Science Fund (FWF) project M 3260-N.

## References


[1] J. Beck: Probabilistic Diophantine approximation, I. Kronecker sequences. Ann. of Math. 140 (1994), no. 2,

449–502.


[2] J. Beck: Probabilistic Diophantine Approximation. Randomness in Lattice Point Counting. Springer Monographs

in Mathematics, Springer, Cham, 2014.


[3] J. Bell: Sums, series, and products in Diophantine approximation. [arXiv:2302.05857.](http://arxiv.org/abs/2302.05857)


[4] V. Beresnevich, A. Haynes and S. Velani: Sums of reciprocals of fractional parts and multiplicative Diophantine

approximation. Mem. Amer. Math. Soc. 263 (2020), no. 1276.


[5] V. Beresnevich and N. Leong: Sums of reciprocals and the three distance theorem. [arXiv:1712.03758.](http://arxiv.org/abs/1712.03758)


12


[6] I. Berkes and B. Borda: On the discrepancy of random subsequences of {nα}. Acta Arith. 191 (2019), 383–415.


[7] I. Berkes and B. Borda: Random walks on the circle and Diophantine approximation. To appear in J. Lond.

Math. Soc. https://doi.org/10.1112/jlms.12749.

[8] I. Berkes and M. Weber: On the convergence of [�] ckf (nkx). Mem. Amer. Math. Soc. 201 (2009), no. 943.


[9] B. Borda: Lattice points in algebraic cross-polytopes and simplices. Discrete Comput. Geom. 60 (2018), 145–169.


[10] B. Borda: On the distribution of Sudler products and Birkhoff sums for the irrational rotation. [arXiv:2104.06716.](http://arxiv.org/abs/2104.06716)


[11] B. Borda: On the theorem of Davenport and generalized Dedekind sums. J. Number Theory 172 (2017), 1–20.


[12] F. Chamizo and B. Martin: The convergence of certain Diophantine series. J. Number Theory 229 (2021),

179–198.


[13] S. Chow and N. Technau: Littlewood and Duffin–Schaeffer-type problems in Diophantine approximation. To

appear in Mem. Amer. Math. Soc. [arXiv:2010.09069.](http://arxiv.org/abs/2010.09069)


[14] H. Diamond and J. Vaaler: Estimates for partial sums of continued fraction partial quotients. Pacific J. Math.

122 (1986), 73–82.


[15] D. Dolgopyat and B. Fayad: Deviations of ergodic sums for toral translations II. Boxes. Publ. Math. Inst. Hautes

´Etudes Sci. 132 (2020), 293–352.


[16] D. Dolgopyat and B. Fayad: Limit theorems for toral translations. Hyperbolic Dynamics, Fluctuations and Large

Deviations 227–277. Proc. Sympos. Pure Math. 89. Amer. Math. Soc., Providence, RI, 2015.


[17] D. Dolgopyat and O. Sarig: Quenched and annealed temporal limit theorems for circle rotations. Ast´erisque 415

(2020), 57–83.


[18] P. Erd˝os: Some remarks on Diophantine approximations. J. Indian Math. Soc. 12 (1948), 67–74.


[19] R. Fregoli: Sums of reciprocals of fractional parts. Int. J. Number Theory 15 (2019), 789–797.


[20] R. Fregoli: Sums of reciprocals of fractional parts II. With an Appendix by M. Bj¨orklund, R. Fregoli and A.

Gorodnik. [arXiv:2304.02566.](http://arxiv.org/abs/2304.02566)

[21] S. Haber and C. Osgood: On the sum [�] ⟨nα⟩ [−][t] and numerical integration. Pacific J. Math. 31 (1969), 383–394.


[22] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: a series of cosecants. Bull. Calcutta

Math. Soc. 20 (1930), 251–266.


[23] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: the lattice points of a right-angled

triangle. Proc. London Math. Soc. 20 (1921), 15–36.


[24] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: the lattice points of a right-angled

triangle. (Second memoir.) Abh. Math. Sem. Univ. Hamburg 1 (1922), 211–248.


[25] M. Iosifescu and C. Kraaikamp: Metrical Theory of Continued Fractions. Mathematics and its Applications, 547.

Kluwer Academic Publishers, Dordrecht, 2002.


[26] A. Khinchin: Continued Fractions. University of Chicago Press, Chicago, Ill.-London, 1964.

[27] A. Kruse: Estimates of [�][N] k=1 [k][−][s][⟨][kx][⟩][−][t][.] [Acta] [Arith.] [12] [(1966/1967),] [229–261.]


[28] L. Kuipers and H. Niederreiter: Uniform Distribution of Sequences. Pure and Applied Mathematics. Wiley
Interscience, New York-London-Sydney, 1974.


[29] T. Lˆe and J. Vaaler: Sums of products of fractional parts. Proc. Lond. Math. Soc. 111 (2015), 561–590.


[30] L. Ro¸cadas and J. Schoißengeier: On the local discrepancy of (nα)-sequences. J. Number Theory 131 (2011),

1492–1497.


[31] M. Skriganov: On integer points in polygons. Ann. Inst. Fourier (Grenoble) 43 (1993), 313–323.


[32] V. T. S´os: On the discrepancy of the sequence {nα}. Topics in number theory (Proc. Colloq., Debrecen, 1974),

pp. 359–367. Colloq. Math. Soc. J´anos Bolyai, Vol. 13, North-Holland, Amsterdam, 1976.


[33] M. Weber: Discrepancy of randomly sampled sequences of reals. Math. Nachr. 271 (2004), 105–110.


13


