# Averaging Structure in the 3x+1 Problem Marc Chamberland

Department of Mathematics and Statistics


Grinnell College, Grinnell, IA, 50112, U.S.A.


E-mail: chamberl@math.grinnell.edu

# 1 Introduction


The 3x+1 problem concerns iterates of the function T : Z [+] → Z [+] defined as



T (n) =










n/2, n even,


(3n + 1)/2, n odd.



The (still) open conjecture is that for each n ∈ Z [+] there exists a k such that


T [(][k][)] (n) = 1, that is, the k [th] iterate of n equals one. Despite its simplicity, this


beguiling problem has withstood many challenges, including over 300 related


papers which have barely made a dent into a resolution. A comprehensive


resource [7] contains articles, surveys, and an annotated bibliography.


One of the main challenges of the 3x+1 problem is the apparent lack of


structure of the iterates. While the process is deterministic, broad mixing pat

terns are witnessed experimentally, which agree with stochastic models for this


problem; see Kontorovich and Lagarias[5]. Lagarias [7, p.21] noted that the


pseudorandomness of the 3x+1 problem make it extremely resistant to analy

sis. Moreover, he states: “If one could rigorously show a sufficient amount of


mixing is guaranteed to occur, in a controlled number of iterations in terms


of the input size n, then one could settle part of the 3x+1 conjecture, namely


prove the non-existence of divergent trajectories. Here we have the fundamen

tal difficulty of proving in effect that the iterations actually do have an explicit


pseudo-random property.” The averaging properties reported in this paper offer


evidence towards this goal.


1


An intriguing approach to the 3x+1 problem started by Berg and Meinardus[1,


2] uses generating functions



fn(x) =



∞

k�=1



T [(][n][)] (k)x [k] .



They develop a formula which connects fn to fn+1 (which we generalize in The

orem 3.2) and a statement concerning a functional equation which is equivalent


to the 3x+1 problem. If the 3x+1 map behaves as expected, then the two se

quences {f2n(x)} and {f2n+1(x)} should each converge in coefficient space. The


pseudorandomness of this process suggests that the functions fn or averages


over its coefficients can offer insightful structure. However, the erratic behav

ior of the orbits of T means the tail of the generating functions is difficult to


analyze.


This paper finds new properties of these generating functions (Section 2)


which leads to new averaging structure concerning the function T (Sections 3


and 4). We work with a broader class of functions Tq,r defined as



Tq,r(n) =










n/2, n even


(qn + r)/2, n odd



where q and r are odd numbers, and we study the generating functions



fn,q,r(x) =



∞

k�=1



Tq,r [(][n][)][(][k][)][x][k][.]



Usually the values of q and r will be generic, so unless special values are


called for, the subscripts will be omitted so that the long calculations will be


less dense.

# 2 The Generating Functions


Before building and examining the generating functions, a general property of

T will be developed. This requires the auxiliary function Oq,r [(][n][)][(][k][)] [defined] [as]



the number of odd terms in the set {k, Tq,r [(1)]



q,r [(1)][(][k][)][, T][ (2)] q,r




[ (2)] q,r [(][k][)][, . . ., T][ (] q,r [n][−][1)]



q,r (k)}. The



first result generalizes a well-known fact for the 3x+1 case; see Terras[8] or


Lagarias[6].


2


Theorem 2.1 For fixed odd (q, r) and for all n, k, j ≥ 0 there holds



q,r [(][n][)] [(2][n][k][ +][ j][) =][ q][O] q,r [(][n][)]



q,r [(][j][)][.]



T [(][n][)]



q,r [(][j][)] k + T [(][n][)]



Proof: The proof follows by induction on n. The n = 0 case is trivial since


each side equals k + j. Using the inductive hypothesis, one sees that



T [(][n][+1)] (2 [n][+1] k + j) =


=


=




















qT [(][n][)] (2 [n][+1] 2 k+j)+r,, T [(][n][)] (2 [n][+1] k + j) odd,



q [O][(][n][)][(][j][)] k + [T] [(][n] 2 [)][(][j][)], T [(][n][)] (j) even



T [(][n][)] (2 [n] 2 [+1] k+j),, T [(][n][)] (2 [n][+1] k + j) even



q(q [O][(][n][)(][j][)] 2k2+T [(][n][)] (j))+r, T [(][n][)] (j) odd



q [O][(][n][)(][j][)] 22k+T [(][n][)] (j), T [(][n][)] (j) even



q [O][(][n][)][(][j][)+1] k + [qT] [(][n][)] 2 [(][j][)+][r], T [(][n][)] (j) odd



= q [O][(][n][+1)][(][j][)] k + T [(][n][+1)] (j).



✷


Theorem 2.1 yields a straightforward observation.


Theorem 2.2 The functions fn,q,r(x) are rational functions which converge on

the disc |x| < 1. They take the form Pn,q,r(x)/(1 − x [2][n] ) [2] in which Pn,q,r is a

polynomial of degree 2 [n][+1] - 1 and x divides Pn,q,r(x). This polynomial satisfies



1
fn,q,r(x) =
(1 − x [2][n] ) [2]


Proof:


We have



2 [n]
�j=1



1

q [O] q,r [(][n][)][(][j][)] x [j] +

1 − x [2][n]



2 [n]
�j=1



Tq,r [(][n][)]




q,r [(][n][)][(][j][)][�]



q,r [(][n][)][(][j][)][ −] [q][O] q,r [(][n][)]



x [j] . (1)



fn,q,r(x) =


=


=



∞

k�=1


∞

m�=0


∞

m�=0



T [(][n][)] (k)x [k]



2 [n]
�j=1

2 [n]
�j=1



q [O][(][n][)][(][j][)] m + T [(][n][)] (j)




T [(][n][)] (2 [n] m + j)x [2][n][m][+][j]




- x [2][n][m][+][j]


3


x [2][n]
=

(1 − x [2][n] ) [2]


1
=
(1 − x [2][n] ) [2]



2 [n]
�j=1

2 [n]
�j=1



1
q [O][(][n][)][(][j][)] x [j] +
1 − x [2][n]


1
q [O][(][n][)][(][j][)] x [j] +
1 − x [2][n]



2 [n]
�j=1

2 [n]
�j=1



T [(][n][)] (j)x [j]


�T [(][n][)] (j) − q [O][(][n][)][(][j][)][�]



x [j] .


✷



The first four functions for 3x+1 case are


x
f0,3,1(x) = [,]

(1 − x) [2]



x
f1,3,1(x) =


x
f2,3,1(x) =


x
f3,3,1(x) =



�x [2] + x [2] + 2 [2]



�x [14] + x [13] + x [12] + x [11] + 5x [10] + 2x [9] + 7x [8] + x [8][7][2] + 26x [6] + 8x [5] + 2x [4] + 2x [3] + 4x [2] + x + 2







.
(1 − x [8] ) [2]







,
(1 − x [2] ) [2]



�x [6] + x [5] + 2 x [4] + x [3][4] + 8 [2] x [2] + 2 x + 1







,
(1 − x [4] ) [2]



Theorem 2.2 implies that the poles of fn,q,r are exactly the roots s of s [2][n] = 1.


In an attempt to find structure in fn,q,r, a contour integral of fn,q,r around the


curve |x| = 2 (which contains all the poles) was performed. Amazingly, for the



3x+1 problem, numerical integration suggested


fn,3,1(x)dx

�|x|=2



fn,3,1(x)dx = 2πi (2)



|x|=2



for all n. To generalize and prove this observation, it is easier to work in


the exterior of the contour. To this end, we establish a result which connects


two different generating functions on two different domains. This paper will


usually only consider the function Tq,r(x), but an extra wrinkle will be helpful.


Let T+,q,r(x) = Tq,r(x), while T−,q,r(x) = T+,q,−r. Studying T+,q,r on the


negative integers is equivalent to studying T−,q,r on the positive integers since



T [(][n][)]



+ [(][n],q,r [)] [(][−][j][) =][ −][T][ (] - [n][)]




[ (] - [n],q,r [)] [(][j][).] [A related observation is][ O] + [(][n][)]



+ [(][n],q,r [)] [(][−][j][) =][ O] - [(][n][)]



−,q,r [(][j][).] [Both]



T+,q,r and T−,q,r can be combined in another interesting way.


Theorem 2.3 For each n ∈ Z [+] there holds the equality of rational functions



fn,q,r(x) = fn,q,−r



1

.

- x 

4


Proof:


fn(x) =



∞

k�=1



T+ [(][n][)][(][k][)][x][k]



x [2][n]
=

(1 − x [2][n] ) [2]



1

q [O] + [(][n][)][(][j][)] x [j] +

1 − x [2][n]



+ [(][n][)][(][j][)] x [j] + 1
1 − x [2][n]



2 [n]
�j=1



T+ [(][n][)][(][j][)][x][j]



2 [n]
�j=1



1
=
1 − x [2] 1 ~~[n]~~

  
1
=
1 − x [2] 1 ~~[n]~~

  
1
=
1 − x [2] 1 ~~[n]~~

  
1
=



�2

�2

�2



2 [n]
�j=1

2 [n]
�j=1



1

q [O] + [(][n][)][(][j][)] x [j][−][2][n] - 1 − x [2] 1 ~~[n]~~



T+ [(][n][)][(][j][)][x][j][−][2][n]



+ [(][n][)][(][j][)][x][j][−][2][n]



2 [n] −1
�j=0

2 [n] −1
�j=0



1

q [O] + [(][n][)][(2][n][−][j][)] x [−][j] - 1 − x [2] 1 ~~[n]~~



2 [n] −1
�j=0



T+ [(][n][)][(2][n][ −] [j][)][x][−][j]



1

q [O] + [(][n][)][(][−][j][)] x [−][j] - 1 − x [2] 1 ~~[n]~~



2 [n] −1
�j=0



+ [(][n][)][(][−][j][)] + T [(][n][)]




- x [−][j]



�q [O] + [(][n][)]



+ [(][−][j][)]



2 [n] −1
�j=0



2 [n] −1
�j=0



1

q [O] + [(][n][)][(][−][j][)] x [−][j] - 1 − x [2] 1 ~~[n]~~



T+ [(][n][)][(][−][j][)][x][−][j]



T [(][n][)]



1 − x [2] 1 ~~[n]~~



2 [n]
�j=1



1
=



1 − x [2] 1 ~~[n]~~



�2

�2



1

q [O] + [(][n][)][(][−][j][)] x [−][j] - 1 − x [2] 1 ~~[n]~~



T+ [(][n][)][(][−][j][)][x][−][j]



2 [n]
�j=1



1
=



2 [n]
�j=1

2 [n]
�j=1



q [O] - [(][n][)][(][j][)] x [−][j] + 1 −1x [2] 1 ~~[n]~~



T− [(][n][)][(][j][)][x][−][j]



T [(][n][)]



1 − x [2] 1 ~~[n]~~



�2



x [k] [.]



=



x [2][n][ �]


x [2][n][ �]


x [2][n][ �]


∞



∞

k�=1



T [(][n][)]




- [(][n][)][(][k][)] [1]



✷


Berg and Meinardus [1] claim that this result (in the 3x+1 case) follows from


a general theorem; see [4, p.205]. Theorem 2.3 shows that only one generating


function is needed to represent both the qx+r and the qx-r problems. However,


as n →∞, the set of poles of fn,q,r(x) becomes dense on the unit circle, in effect


separating the function’s domain into two components.


We now can prove a generalization of the contour result conjectured earlier.


Theorem 2.4 For fixed odd (q, r) and each m, n ≥ 1 we have



�|x|=2



fn,q,r(x)x [m][−][1] dx = 2πiT− [(][n],q,r [)] [(][m][)][.] (3)


5


Proof:


We simply use Theorem 2.3:



dy




−1

- y [2]



y [1][−][m]








|x|=2



fn(x)x [m][−][1] dx = 


�|y|=1/2



fn



1

- y



∞

k�=1



=



�|y|=1/2



T− [(][n][)][(][k][)][y][k][y][−][1][−][m][dy]



= 2πiT− [(][n][)][(][m][)][.]


✷


Equation (2) follows as a special case of Equation (3) with m = 1 since

T− [(][n],3 [)],1 [(1) = 1] [for] [all] [n][.]

# 3 Interpolating Polynomials An,q,r(s) and Bn,q,r(s)


In this section we derive a new formula for the rational functions fn,q,r(x) which


displays more of their properties as rational functions of x.


This formula is based on explicitly calculating the polar singularities of fn,q,r


which are at most double poles at the 2 [n] -roots of unity. One can use it to give


another derivation of Equation (3) without using Theorem 2.3. This approach


requires more work but reveals another representation for fn,q,r. The follow

ing theorem gives a partial fractions decomposition of the rational functional


fn,q,r(x).


Theorem 3.1 For fixed odd (q, r) we have for each n ≥ 1



(4)




s [2] s

- (x − s) [2] [B][n,q,r][(][s][) +] x − s [(][A][n,q,r][(][s][) +][ B][n,q,r][(][s][))]



fn,q,r(x) =



s [2] - [n] =1



in which for a 2 [n] -th root of unity s we have the constants



An,q,r(s) = − [1]

2 [n]



2 [n]
�j=1



q,r [(][n][)][(][j][)][s][j] [+] [1]

[n]



T [(][n][)]



4 [n]



2 [n]
�j=1



q [O] q,r [(][n][)][(][j][)] js [j]



6


and



Bn,q,r(s) = [1]

4 [n]



2 [n]
�j=1



q [O] q,r [(][n][)][(][j][)] s [j] .



The expression An,q,r(s) is the residue term while Bn,q,r is the double pole


contribution at the 2 [n] -th root of unity s.


Proof:

Suppose s [2][n] = 1. An asymptotic expansion around x = s produces



�(x − s) [2][�]



1x − −xs [2][n] [=][ −] 2 [s][n] [+] 2 [1]



1 − [1] (x − s) + O

- 2 [n] 


2 [n]
�j=1



Expanding near the singularity x = s generates



x [2][n]
fn(x) =

(1 − x [2][n] ) [2]



2 [n]
�j=1



1
q [O][(][n][)][(][j][)] x [j] +
1 − x [2][n]



2 [n]
�j=1



T [(][n][)] (j)x [j]



.


q [O][(][n][)][(][j][)] s [j] + [x][ −] [s]

s




  















2

    - 1 + [2][n]
�� - s [(][x][ −] [s][)]



2

    - 1 + [2][n]
�� - s



2 [n]
�j=1









=




 - [s]

- 2




[s] 1 [1]

2 [n] x − s [+] 2



2



1 − [1]

- 2 [n]



q [O][(][n][)][(][j][)] js [j]








+ O(1)





   ��













2 [n]
�j=1



+




 - [s]

- 2 [n]




[s] 1 [1]

2 [n] x − s [+] 2



2



1 − [1]

- 2 [n]



T [(][n][)] (j)s [j]



2 [n]
�j=1



2 [n]
�j=1



1
q [O][(][n][)][(][j][)] s [j] +
x − s



2 [n]

�j=1



j=1



 2 [n]

 [−] [s]



2 [n]



1
=
(x − s) [2]



1
q [O][(][n][)][(][j][)] s [j] +
x − s



1 − [1]

- 2 [n]



q [O][(][n][)][(][j][)] s [j]










 [+] 2 [ O][n] [(1)]



+ [s][2]



s




[s][2] 2 [n]

4 [n] s



s [2]

4 [n]


2 [n]
�j=1


s [2]

4 [n]



1

q [O][(][n][)][(][j][)] s [j] + [s][2]

4 [n] s



2 [n]
�j=1



2 [n]



2 [n]
�j=1



T [(][n][)] (j)s [j]



q [O][(][n][)][(][j][)] js [j] - [s]



1
=
(x − s) [2]


+O(1)















s
4 [n]



2 [n]
�j=1



q [O][(][n][)][(][j][)] (j + 1)s [j] - [s]



2 [n]










2 [n]
�j=1



T [(][n][)] (j)s [j]



s [2] s
= (x − s) [2] [B][n][(][s][) +] x − s [(][A][n][(][s][) +][ B][n][(][s][)) +][ O][(1)][.]


This implies that fn(x) takes the form



s [2] - [n] =1



s [2] s

+ pn(x)

- (x − s) [2] [B][n][(][s][) +] x − s [(][A][n][(][s][) +][ B][n][(][s][))] 


where pn(x) is a polynomial for each n. But since fn(0) = 0 and Equation (1)


implies


lim [= 1][ −] [1 = 0][,]
|x|→∞ [f][n][(][x][) =][ T][ (][n][)][(2][n][)][ −] [q][O][(][n][)][(2][n][)]


7


this forces pn(x) to be identically zero and we have the desired result.


✷


In the hope of eventually gaining more understanding about the functions


fn, we also generalize a main result of Berg and Meinardus.


Theorem 3.2 Suppose q - r - 0 are both odd. Letting µ = e [2][πi/q], we have



1
fn+1,q,r(x [q] ) = fn,q,r(x [2][q] ) +
qx [r]



q−1

k�=0



µ [(][q][−][r][)][k/][2] fn,q,r(µ [k] x [2] )



Proof:


By splitting the generating function into even and odd components, we have



∞

k�=1



fn+1(x [q] ) =


=


=



∞

k�=1

∞

k�=1

∞

k�=1



T [(][n][+1)] (k)x [qk]


T [(][n][+1)] (2k)x [2][qk] +



T [(][n][+1)] (2k − 1)x [(2][k][−][1)][q]



x [(2][k][−][1)][q]




T [(][n][)] (k)x [2][qk] +



∞

k�=1



T [(][n][)]



qk + [r][ −] [q]

- 2



x [2(][qk][+(][r][−][q][)][/][2)]




= fn(x [2][q] ) + [1]

x [r]



∞

k�=1



T [(][n][)]



qk + [r][ −] [q]

- 2



1
= fn(x [2][q] ) +
qx [r]


1
= fn(x [2][q] ) +
qx [r]



∞
�j=1


q−1

k�=0



T [(][n][)] (j)x [2][j][ �]



1 + µ [(][q][−][r][)][/][2+][j] + µ [2((][q][−][r][)][/][2+][j][)] + · · · + µ [(][q][−][1)((][q][−][r][)][/][2+][j][)][�]



µ [(][q][−][r][)][k/][2] fn(µ [k] x [2] ).



✷

# 4 Averaging Properties of T


We now study the structure of the polar parts of the double poles of fn,q,r which


are given by the residue term An,q,r(s) and the double pole part Bn,q,r(s), where


s is the 2 [n] -th root of unity. We treat s as a fixed 2 [N] -th root of unity and study


how these polar parts change for n ≥ N .


8


We saw that Theorem 2.4 was inspired by numerical evidence pointing to an


invariance in a contour integral. Equation (4) gives a new representation of the


generating functions by calculating the residues at each of the poles. These two


theorems hint that there may be some invariance of the residues themselves.


That is the finding of the next theorem which gives some sense of the averaging


which takes place among the iterates. Note the difference when q = 3 versus


q ≥ 5.


Theorem 4.1 Suppose s [2][N] = 1. Then


Bn+1,q,r(s) = [q][ + 1] Bn,q,r(s)

4


for all n ≥ N . If s = 1, then


An+1,q,r(s) = [q][ + 1] An,q,r(s)

4



for all n ≥ N, and


An,q,r(1) =


for all n.


Proof:










3−r q - q+14 �n − 3−r q [,] q = 3

[rn]




- [rn]



4 [,] q = 3



We start with the claim for Bn,q,r(s). We have



4 [n][+1] Bn+1(s) =


=


=


=



2 [n][+1]
�j=1

2 [n]
�j=1

2 [n]
�j=1


2 [n]
�j=1



q [O][(][n][+1)][(][j][)] s [j]



s [j]









�s [j] q [O][(][n][+1)][(][j][)] + s [2][n][+][j] q [O][(][n][+1)][(2][n][+][j][)][�]


�s [j] q [O][(][n][+1)][(][j][)] + s [1][−][j] q [O][(][n][+1)][(2][n][+1][+1][−][j][)][�]



q [O][(][n][)][(][j][)], T [(][n][)] (j) even

q [O][(][n][)][(][j][)+1], T [(][n][)] (j) odd


9
















+ s [1][−][j]










q [O][(][n][)][(2][n][+1][+1][−][j][)], T [(][n][)] (2 [n][+1] + 1 − j) even

q [O][(][n][)][(2][n][+1][+1][−][j][)+1], T [(][n][)] (2 [n][+1] + 1 − j) odd


We then have


4 [n][+1] Bn+1(s) =


=


=



2 [n]
�j=1


2 [n]
�j=1


2 [n]
�j=1














s [j]




+ s [1][−][j]










q [O][(][n][)][(1][−][j][)], T [(][n][)] (1 − j) even

q [O][(][n][)][(1][−][j][)+1], T [(][n][)] (1 − j) odd















s [j]


s [j]























2 [n]















q [O][(][n][)][(][j][)], T [(][n][)] (j) odd

q [O][(][n][)][(][j][)+1], T [(][n][)] (j) even



q [O][(][n][)][(][j][−][2][n][)], T [(][n][)] (j − 2 [n] ) even



q [O][(][n][)][(][j][−][2][n][)+1], T [(][n][)] (j − 2 [n] ) odd



+


+









q [O][(][n][)][(][j][)], T [(][n][)] (j) even

q [O][(][n][)][(][j][)+1], T [(][n][)] (j) odd


q [O][(][n][)][(][j][)], T [(][n][)] (j) even

q [O][(][n][)][(][j][)+1], T [(][n][)] (j) odd


q [O][(][n][)][(][j][)], T [(][n][)] (j) even

q [O][(][n][)][(][j][)+1], T [(][n][)] (j) odd


q [O][(][n][)][(][j][)] s [j]



= (q + 1)



2 [n]
�j=1



= (q + 1)4 [n] Bn(s).


This yields

Bn+1(s) = [q][ + 1] Bn(s).

4

In a similar way, an identity for An is derived:



2 [n][+1]
�j=1



4 [n][+1] An(s) =


=


=


=



2 [n][+1]

q [O][(][n][+1)][(][j][)] js [j]   - 2 [n][+1]

�j=1



2 [n]
�j=1



js [j]



T [(][n][+1)] (j)s [j]



2 [n]
�j=1



q [O][(][n][+1)][(][j][)] js [j] +



2 [n]
�j=1



q [O][(][n][+1)][(2][n][+][j][)] (2 [n] + j)s [j]



2 [n]
�j=1



T [(][n][+1)] (2 [n] + j)s [j]



−2 [n][+1]



2 [n]
�j=1



T [(][n][+1)] (j)s [j] - 2 [n][+1]



2 [n]
�j=1



q [O][(][n][+1)][(][j][)] js [j] +



2 [n]
�j=1



q [O][(][n][+1)][(2][n][+1][+1][−][j][)] (2 [n][+1] + 1 − j)s [1][−][j]



2 [n]
�j=1



T [(][n][+1)] (2 [n][+1] + 1 − j)s [1][−][j]



−2 [n][+1]



2 [n]
�j=1



T [(][n][+1)] (j)s [j] - 2 [n][+1]










q [O][(][n][)][(][j][)], T [(][n][)] (j) even

q [O][(][n][)][(][j][)+1], T [(][n][)] (j) odd










q [O][(][n][)][(2][n][+1][+1][−][j][)], T [(][n][)] (1 − j) even

q [O][(][n][)][(2][n][+1][+1][−][j][)+1], T [(][n][)] (1 − j) odd



+



2 [n]
�j=1



(2 [n][+1] + 1 − j)s [1][−][j]



qT [(][n][)] (j) + r, T [(][n][)] (j) odd


10



−2 [n]



2 [n]
�j=1



s [j]










T [(][n][)] (j), T [(][n][)] (j) even


−2 [n][+1]



2 [n]
�j=1



q [O][(][n][+1)][(1][−][j][)] + T [(][n][+1)] (1 − j)



s [1][−][j][ �]










q [O][(][n][)][(1][−][j][)], T [(][n][)] (1 − j) even

q [O][(][n][)][(1][−][j][)+1], T [(][n][)] (1 − j) odd


q [O][(][n][)][(1][−][j][)], T [(][n][)] (1 − j) even










q [O][(][n][)][(][j][)], T [(][n][)] (j) even

q [O][(][n][)][(][j][)+1], T [(][n][)] (j) odd



+



=


=


=


=



2 [n]
�j=1



2 [n]
�j=1



js [j]



2 [n]

(2 [n][+1] + 1 − j)s [1][−][j]

�j=1



T [(][n][)] (j), T [(][n][)] (j) even


qT [(][n][)] (j) + r, T [(][n][)] (j) even










−2 [n]


−2 [n]



2 [n]
�j=1


2 [n]
�j=1



s [1][−][j]



2 [n]
�j=1



s [1][−][j]



s [j]



T [(][n][)] (j), T [(][n][)] (j) even


qT [(][n][)] (j) + r, T [(][n][)] (j) even




- 2 [n][+1]










q [O][(][n][)][(1][−][j][)+1], T [(][n][)] (1 − j) odd















[O]










2 [n]
�j=1



+



js [j]










q [O][(][n][)][(][j][)+1], T [(][n][)] (j) odd



q [O][(][n][)][(][j][)], T [(][n][)] (j) even



2 [n]

(j − 2 [n] )s [j]

�j=1



q [O][(][n][)][(][j][−][2][n][)], T [(][n][)] (j − 2 [n] ) even

q [O][(][n][)][(][j][−][2][n][)+1], T [(][n][)] (j − 2 [n] ) odd



−2 [n]


−2 [n]



2 [n]
�j=1


2 [n]
�j=1



s [j]


s [j]



T [(][n][)] (j), T [(][n][)] (j) even


qT [(][n][)] (j) + r, T [(][n][)] (j) even


T [(][n][)] (j − 2 [n] ), T [(][n][)] (j − 2 [n] ) even


qT [(][n][)] (j − 2 [n] ) + r, T [(][n][)] (j − 2 [n] ) even



q [O][(][n][)][(][j][)], T [(][n][)] (j) even










q [O][(][n][)][(][j][)], T [(][n][)] (j) odd

q [O][(][n][)][(][j][)+1], T [(][n][)] (j) even










2 [n]
�j=1









+



js [j]









q [O][(][n][)][(][j][)+1], T [(][n][)] (j) odd



q [O][(][n][)][(][j][)], T [(][n][)] (j) odd

q [O][(][n][)][(][j][)+1], T [(][n][)] (j) even








js [j]










−2 [n]


−2 [n]


+2 [n]



2 [n]
�j=1


2 [n]
�j=1


2 [n]
�j=1



js [j]



T [(][n][)] (j), T [(][n][)] (j) odd


qT [(][n][)] (j) + r, T [(][n][)] (j) even


- s [j]















s [j]










+










T [(][n][)] (j), T [(][n][)] (j) even


qT [(][n][)] (j) + r, T [(][n][)] (j) odd


q [O][(][n][)][(][j][)], T [(][n][)] (j) odd

q [O][(][n][)][(][j][)+1], T [(][n][)] (j) even










q [O][(][n][)][(][j][)] js [j] (q + 1) − 2 [n]



2 [n]
�j=1



(q + 1)T [(][n][)] (j) + r




= (q + 1)4 [n] An(s) − 2 [n] r



2 [n]
�j=1



s [j] .



If s = 1, then the last sum equals zero and


An+1(s) = [q][ + 1] An(s).

4


11


If s = 1, we have



An+1(1) = [q][ + 1]



4 [.]



An(1) − [r]
4 4



Solving this linear difference equation, coupled with A0(1) = 0 produces



r q+1 n r
3−q - 4 - - 3−q [,] q = 3,

[rn]



An(1) =











- [rn]



4 [,] q = 3.



✷



We can use Theorem 4.1 to express the iterates of T in terms of An,q,r(s)


and Bn,q,r(s) directly.


Theorem 4.2 For fixed (q, r) the n [th] iterate of Tq,r(·) at m ≥ 1 is given by



1
s [m] [[][mB][n,q,r][(][s][)][ −] [A][n,q,r][(][s][)]][ .]



Tq,r [(][n][)][(][m][) =]



s [2] - [n] =1



Proof: For fixed m ≥ 1, we have



2 [n]

m [1]

  - 4 [n] [q][O][(][n][)][(][k][)][s][k][ +] 2 [n] [T][ (][n][)][(][k][)][s][k][ −] 4 [1][n] [q][O][(][n][)][(][k][)][ks][k]  
k�=1


m

[1] s [k][−][m]

- 4 [n] [q][O][(][n][)][(][k][)][ +] 2 [n] [T][ (][n][)][(][k][)][ −] 4 [k][n] [q][O][(][n][)][(][k][)] 


s [2] - [n] =1



1
s [m]



s [2] - [n] =1



1
s [m] [[][mB][n,q,r][(][s][)][ −] [A][n,q,r][(][s][)]] =


=


=



s [2] - [n] =1



2 [n]

k�=1



s [2] - [n] =1



m [1]

- 4 [n] [q][O][(][n][)][(][m][)][ +] 2 [n] [T][ (][n][)][(][m][)][ −] 4 [m][n] [q][O][(][n][)][(][m][)] 


= T [(][n][)] (m)


✷


In the q = 3 case, these theorems can be used to heuristically argue that


any orbit is bounded. Theorem 4.1 asserts that if s is a 2 [n] -th root of unity,


then the functions An,3,r(s) and Bn,3,r(s) remain fixed for all higher values of


n. Equation (4) then suggests that the family of functions {fn,3,r(x), n ≥ 1}


are uniformly bounded on any compact set in the open unit disk. Montel’s


Theorem[3] then implies that this sequence of functions is normal, that is, there


is a subsequence which converges uniformly. This would imply that the coef

ficients in the generating functions each enter a cycle, and so the T -orbit of


12


every positive integer eventually enters a cycle. This same observation about


the functions An,3,r(s) and Bn,3,r(s), coupled with Theorem 4.2, also suggests


that the T -orbits of every positive integer are bounded.


If q ≥ 5, Theorem 4.1 asserts that both An,3,r(s) and Bn,3,r(s) diverge as


n →∞ if they take non-zero values for some choice of n. Equation (4) or


Theorem 4.2 suggest that the T -orbits of positive integers diverge. Care must


be taken here, however, since some orbits may converge. For example, when


q = 5 and r = 1, there is the cycle {1, 3, 8, 4, 2}. It is conjectured (see [5]) that


the set of points which diverge has density one.

# 5 The x + 1 Problem


We illustrate our theorems with the very special case q = r = 1. This case,


the x + 1 problem, is completely understood: for m ≥ 1, the iterates of T1,1(m)


strictly decrease until they reach the fixed point m = 1. However, it is instruc

tive to compute the generating functions An,1,1(s) and Bn,1,1(s).

It is not difficult to show that T1 [(], [n] 1 [)][(][j][)] [=] [1] [for] [all] [1] [≤] [j] [≤] [2][n] [(thinking] [in]


binary helps). Theorem 2.2 is then used to show that


x 1
fn,1,1(x) = [.]
1 − x [·] 1 − x [2][n]


This family of functions is clearly uniformally bounded on any compact subset


of the interior of the unit disk. We also have that


Bn,1,1(s) = 0


if s = 1 is a root of unity and Bn,1,1(1) = 1/2 [n] . Moreover,


An,1,1(s) = s [1]
s − 1 [·] 2 [n]


if s = 1 is a root of unity and An,1,1(1) = (2 [−][n] - 1)/2. Equation (4) then gives



+



13



s [2][n] �=1,s=1



1 1

fn,1,1(x) = [1]

2 [n] [·] (1 − x) [2] [+] x − 1



3 [1]

- 2 [·] 2 [n] [−] [1] 2



s s [1]
x − s [·] s − 1 [·] 2 [n] [.]


The structure of the expressions for An,1,1(s) and Bn,1,1(s) confirm Theorem


4.1. Lastly, Theorem 4.2 yields




 



s [2][n] �=1,s=1



s [1]
s − 1 [·] 2 [n] [.]



T1 [(], [n] 1 [)][(][j][) =] 2 [j][n] [+] 2 [1]



1 − [1]

- 2 [n]



1
s [j]



Acknowledgement: The author thanks the anonymous referee for many help

ful suggestions.

# References


[1] Lothar Berg and G¨unter Meinardus. Functional Equations Connected with the Collatz


Problem. Results in Mathematics, 25, (1994), 1–12.


[2] Lothar Berg and G¨unter Meinardus. The 3n+1 Collatz Problem and Functional Equa

tions. Rostock Math. Kolloq., 48, (1995), 11–18.


[3] John B. Conway. Functions of One Complex Variable. Springer, New York, 1973


[4] Walter B. Ford. Studies on Divergent Series and Summability and The Asymptotic


Developments of Functions Defined by Maclaurin Series. Chelsea, New York, 1960


[5] A.V. Kontorovich and J.C. Lagarias, Stochastic models for the 3x+1 and 5x+1 problems


and related problems. in The Ultimate Challenge: The 3x+1 Problem, 131–188, Amer.


Math. Soc., Providence, RI, 2010.


[6] Jeffrey C. Lagarias, The 3x+1 problem and its generalizations. American Mathematical


Monthly, 92, (1985) 3–23.


[7] The Ultimate Challenge: the 3x+1 problem. Edited by Jeffrey C. Lagarias. American


Mathematical Society, Providence, RI, 2010.


[8] R. Terras. A Stopping Time Problem on the positive integers. Acta Arithmetica, 30,


(1976) 241–252.


14


