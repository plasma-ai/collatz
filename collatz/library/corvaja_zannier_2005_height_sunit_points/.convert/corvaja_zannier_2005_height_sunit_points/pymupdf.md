A lower bound for the height of a rational function at S-unit points


Pietro Corvaja Umberto Zannier


Abstract. Let a, b be given multiplicatively independent positive integers and let ǫ - 0. In a recent
paper written jointly also with Y. Bugeaud we proved the upper bound exp(ǫn) for gcd(a [n] - 1, b [n] - 1);
shortly afterwards we generalized this to the estimate gcd(u − 1, v − 1) < max(|u|, |v|) [ǫ], for multiplicatively
independent S-units u, v ∈ Z. In a subsequent analysis of those results it turned out that a perhaps better
formulation of them may be obtained in terms of the language of heights of algebraic numbers. In fact, the
purposes of the present paper are: to generalize the upper bound for the g.c.d. to pairs of rational functions
other than {u − 1, v − 1} and to extend the results to the realm of algebraic numbers, giving at the same
time a new formulation of the bounds in terms of height functions and algebraic subgroups of G [2] m [.]


AMS Classification: 11J25.
Key words: Lower bounds for the height, Subspace Theorem, Linear tori.


§1 Introduction. Let a, b be given multiplicatively independent positive integers and let ǫ - 0. In the
paper [1] a nearly best-possible upper bound exp(ǫn) for g.c.d.(a [n] - 1, b [n] - 1) was proved, as the integer
n tends to infinity. In the subsequent paper [6] we observed (see Remark 1) that the combination of those
arguments with [1] yields a generalization, where a [n], b [n] are replaced by multiplicatively independent S-units
u, v ∈ Z. Namely the upper bound g.c.d.(u − 1, v − 1) < max(|u|, |v|) [ǫ] holds with finitely many exceptions.
(Full details for this can be obtained in a straightforward way from [1] and [6], as is done in [13] and [4].)

In a subsequent analysis of those results it turned out that a perhaps better formulation of them may
be obtained in terms of the language of heights of algebraic numbers. This also suggested an extension to
general number fields. Finally, in view of possible applications (like e.g. the one in [6], where a conjecture
about the greatest prime factor of (ab + 1)(ac + 1) was settled) we have tried to replace u − 1, v − 1 with
more general functions.

In fact, the purposes of the present paper are:
(i) to generalize the upper bound for the g.c.d. to pairs of rational functions other than {u − 1, v − 1}
and

(ii) to extend the results to the realm of algebraic numbers, giving at the same time a new formulation
of the bounds in terms of height functions and algebraic subgroups of G [2] m [.]


More precisely, note that a “good” upper bound for the g.c.d. of two integers amounts to a lower bound
for the height of their ratio, essentially by their maximum height. With this in mind, we seek lower bounds
for the height h(ϕ(u, v)), where ϕ is a rational function and u, v run along S-units in a number field, for a
finite set S. Equivalently, we may let (u, v) run through a finitely generated group Γ ⊂ G [2] m [(][Q][).] [Our] [main]

results will give, under suitable assumptions, the expected lower bounds, with the possible exceptions of
the pairs (u, v) contained in a finite union of proper algebraic subgroups (or translates) of G [2] m [:] [these] [kind]

of subvarieties are certainly relevant in the context; for instance, a pair (u, v) lies in some proper algebraic
subgroup of G [2] m [if] [and] [only] [if] [u, v] [are] [multiplicatively] [dependent.]

Before stating the results we observe that analogous investigations, from the quantitative point of view
appear in [2] (for the gratest prime factor of (ab + 1)(ac + 1)(bc + 1)) and [3] (where some results of [7] are
in part quantified).


We immediately proceed to give the formal statements.


Theorem 1. Let Γ ⊂ G [2] m [(][Q][)] [be] [a] [finitely] [generated] [group,] [p][(][X, Y][ )][, q][(][X, Y][ )] [∈] [Q][[][X, Y][ ]] [be] [non] [constant]

coprime polynomials and suppose that not both of them vanish at (0, 0). For every positive ǫ, the Zariski
closure of the set of solutions (u, v) ∈ Γ to the inequality



< h(p(u, v) : q(u, v) : 1) − ǫ · max{h(u), h(v)} (1.1)




h



p(u, v)
q(u, v)




is the union of finitely many translates of 1-dimensional subtori of G [2] m [which] [can] [be] [effectively] [determined]

and a finite set.


1


Note that, since h(x : y : 1) ≥ max{h(x), h(y)}, in (1.1) we can replace h(p(u, v) : q(u, v) : 1) with
max{h(p(u, v)), h(q(u, v))} (but this would lead to a weaker statement). Also, we could have replaced (1.1)
with the equivalent inequality



log [−] max{|p(u, v)|µ, |q(u, v)|µ} < −ǫ max{h(u), h(v)}, (1.2)

µ∈MK




where log [−] (·) stands for min{0, log(·)}. (See the beginning of next section for conventions about valuations.)

Actually, the proof will go through (1.2) and we shall show later the equivalence. Note that the left
side of (1.2) is an analogue of the g.c.d. (in a sense which considers also archimedean valuations), and for
rational integers it is precisely its logarithm.


Theorem 1 easily implies the following corollary:


Corollary 1. Let Γ be as before. Then for multiplicatively independent pairs (u, v) ∈ Γ the height of the
ratio (u − 1)/(v − 1) verifies the asymptotic equivalence, as max{h(u), h(v)} →∞:


h((u − 1)/(v − 1)) ∼ h(1 : u : v).


Note that, as before, this is (essentially) equivalent to the upper bound



µ∈MK




log [−] max{|u − 1|µ, |v − 1|µ} > −ǫ · max{h(u), h(v)}, (1.3)



valid for all ǫ and all multiplicatively independent pairs (u, v) ∈ Γ apart a finite set depending on ǫ and Γ.

Also, the main results of [1] and [6] are immediate consequences of this Corollary.


Our most general result is the following


Main Theorem. Let f (X, Y ) ∈ Q(X, Y ) be a rational function and Γ ⊂ G [2] m [(][Q][)] [be] [a] [finitely] [generated]

subgroup. Denote by T1(X, Y ), . . ., TN (X, Y ) the monomials appearing in the numerator and denominator of
f (X, Y ) and suppose that 1 ∈{T1, . . ., TN }. Then for every ǫ > 0 the Zariski closure of the set of solutions
(u, v) ∈ Γ of the inequality


h(f (u, v)) < (1 − ǫ) max{h(T1(u, v)), . . ., h(TN (u, v))} (1.4)



is a finite union of translates of proper subtori of G [2]



is a finite union of translates of proper subtori of Gm [.] [Also,] [outside] [a] [finite] [union] [of] [translates] [of] [proper]

subtori of G [2] [,] [one] [has]



m [,] [one] [has]



. (1.5)




h(f (u, v)) > (1 − ǫ) max



h(u) h(v)
2 degY f [,] 2 degX f




We shall now explain the strategy behind our proofs. For instance, to prove our Main Theorem above,
observe first that we can reduce to the case when f is defined over a number field K and Γ is the group
(O [×][)][2] [of] [points] [whose] [coordinates] [are] [S][-units] [for] [a] [certain] [fixed] [finite] [set] [of] [places] [S] [⊂] [M][K][.] [Now,] [put]



(OS [×][)][2] [of] [points] [whose] [coordinates] [are] [S][-units] [for] [a] [certain] [fixed] [finite] [set] [of] [places] [S] [⊂] [M][K][.] [Now,] [put]

f (X, Y ) = [p][(][X,Y][ )] [,] [where] [p, q] [∈] [K][[][X, Y][ ]] [are] [coprime] [polynomials;] [for] [every] [point] [(][u, v][)] [∈] [K] [2][,] [where] [f] [is]



f (X, Y ) = [p] q( [(] X,Y [X,Y] ) [ )] [,] [where] [p, q] [∈] [K][[][X, Y][ ]] [are] [coprime] [polynomials;] [for] [every] [point] [(][u, v][)] [∈] [K] [2][,] [where] [f] [is]

defined, the height of f (u, v) is h(f (u, v)) = h(p(u, v) : q(u, v)). Hence it verifies



h(f (u, v)) =


=



∈M



∈M




log [−] max{|p(u, v)|µ, |q(u, v)|µ}



µ∈MK



µ∈MK



log max{|p(u, v)|µ, |q(u, v)|µ}


log [+] max{|p(u, v)|µ, |q(u, v)|µ} +


2



µ∈MK



where log [+] (·) = max{0, log(·)} and log [−] (·) = min{0, log(·)}. Hence



h(f (u, v)) ≥ max{h(p(u, v)), h(q(u, v))} −



µ∈MK




log [−] max{|p(u, v)|µ, |q(u, v)|µ}.



We then need lower bounds for max{h(p(u, v)), h(q(u, v))} and for µ∈MK [log][−] [max][{|][p][(][u, v][)][|][µ][,][ |][q][(][u, v][)][|][µ][}][.]

These estimates are the object of Propositions 1 and 4 and will be proved by using in an essential way the
Subspace Theorem. While the techniques to prove lower bounds like [�] in Proposition 1 are well known, to
prove upper bounds as in Proposition 4 we need a new method, introduced in [5] and developed in [1] and [6],
which consists in applying the Subspace Theorem to suitable linear combinations of S-units and S-integers.


Acknowledgements. After the present paper was written, Prof. J. Silverman kindly sent us a preprint
exploring related questions. Concerning the formulations in terms of heights, he goes further than us,
relating with certain cases of Vojta’s conjecture: for instance he proves that Corollary 1 follows from the
Vojta conjecture suitably applied to the blow-up of P [2] 1 [at] [one] [point.] [A] [paper] [of] [Silverman] [in] [this] [respect] [is]

expected soon.

The authors are grateful to the referee for his comments.


§2 Proofs. We start by recalling the definitions:


log [+] x := max{0, log x}, log [−] x := min{0, log x} x > 0.


Note that these functions are nondecreasing.

In the sequel, K will denote a number field, MK the set of places of K, M0 the subset of finite places;
for a finite subset S ⊂ MK containing all archimedean places, let us denote by OS the ring of S-integers and
by OS [×] [its] [group] [of] [units] [(][S][-units).] [For] [a] [place] [µ] [∈] [M][K][,] [let] [us] [denote] [by] [| · |][µ] [the] [corresponding] [absolute]

value, normalized with respect to K, i.e. in such a way that the product formula holds, and the absolute Weil
height reads H(x) = exp(h(x)) = µ [max][{][1][,][ |][x][|][µ][}][.] [For] [a] [point] [x][ = (][x][1][, . . ., x][n][)][ ∈] [K] [n] [and] [a] [place] [µ][ ∈] [M][K][,]

put |x|µ = maxi |xi|µ. For a point x = (x1 : . . . : xn) ∈ Pn−1(K), put H(x) = µ [max][{|][x][1][|][µ][, . . .,][ |][x][n][|][µ][}] [=]

µ [|][x][|][µ] [(where] [in] [the] [last] [term] [the][�] [point] [x] [is] [considered] [in] [K] [n][),] [and] [call] [it] [the] [height] [of] [the] [point] [x][;] [note]

[�]



height reads H(x) = exp(h(x)) = µ [max][{][1][,][ |][x][|][µ][}][.] [For] [a] [point] [x][ = (][x][1][, . . ., x][n][)][ ∈] [K] [n] [and] [a] [place] [µ][ ∈] [M][K][,]

put |x|µ = maxi |xi|µ. For a point x = (x1 : . . . : xn) ∈ Pn−1(K), put H(x) = µ [max][{|][x][1][|][µ][, . . .,][ |][x][n][|][µ][}] [=]

µ [|][x][|][µ] [(where] [in] [the] [last] [term] [the][�] [point] [x] [is] [considered] [in] [K] [n][),] [and] [call] [it] [the] [height] [of] [the] [point] [x][;] [note]
that it is well defined in view of the product formula. [�]




put |x|µ = maxi |xi|µ. For a point x = (x1 : . . . : xn) ∈ Pn−1(K), put H(x) = µ [max][{|][x][1][|][µ][, . . .,][ |][x][n][|][µ][}] [=]

µ [|][x][|][µ] [(where] [in] [the] [last] [term] [the] [point] [x] [is] [considered] [in] [K] [n][),] [and] [call] [it] [the] [height] [of] [the] [point] [x][;] [note]
that it is well defined in view of the product formula. [�]



We beging by stating the so called Subspace Theorem, which represents the main technical tool in the
present proofs.


Subspace Theorem. Let S be a finite set of absolute values of a number field K, including the archimedean
ones. For µ ∈ S, let L1,µ, . . ., LN,µ be linearly independent linear forms in N variables, defined over K; let
δ - 0. Then the solution P = (x1, . . ., xN ) ∈ K [N] \ {0} to the inequality



µ∈S




N


i=1




|Lj,µ(P )|µ

|P |µ



< H(P ) [−][N] [−][δ]



are contained in finitely many proper subspaces of K [N] .


For a proof, see [11,12].


In the sequel, we shall also make use of the following two lemmas:

Lemma 1. Let K [˜] be a number field, ϕ(T ) ∈ K [˜] (T ) be a rational function of degree d. Then for t ∈ K [˜],


H(ϕ(t)) ≫ H(t) [d],


where the constant appearing implicitely in the symbol ≫ can be effectively determined.

The proof of Lemma 1 can be found for instance in [9]: it is a very particular case of Theorem B.2.5 of

[9].


3


Lemma 2. Let {T1(X, Y ), . . ., TM (X, Y )} be a set of non constant monomials in X, Y and suppose that
degX Ti ≤ d1, degY Ti ≤ d2 for i = 1, . . ., M . Suppose also that the intersection of the M subgroups defined
by the equations Ti(X, Y ) = 1 is zero-dimensional. Let (u, v) ∈ (K [×] ) [2] be an algebraic point of G [2] m [.] [Then]



h(u)

max{h(T1(u, v)), . . ., h(TM (u, v))} ≥ [1]

2 [max] d2

             


, [h][(][v][)]

d1



.




Proof. Denote by T ⊂ Z [2] the set of exponents (i, j) appearing in the monomials T1, . . ., TM . The group
generated by T in Z [2] is of rank two by our assumption. Hence the set T contains two linearly independent
points (i1, i2), (j1, j2). Hence X [d] = (X [i][1] Y [i][2] ) [j][2] (X [j][1] Y [j][2] ) [−][i][2] where d = i1j2 − i2j1 = 0. By substituting X, Y
by u, v and considering the corresponding height one obtains


|d| · h(u) ≤|j2| · h(u [i][1] v [i][2] ) + |i2| · h(u [j][1] v [j][2] ) ≤ 2d2 max{h(u [i][1] v [i][2] ), h(u [j][1] v [j][2] )}.


Hence the maximum of the heights of the monomials is bounded from below by 12 hd(u2 ) [.] Of course the

analogous inequality holds for h(v), thus proving the lemma.


The following proposition is essentially a corollary of Evertse’s paper [8]. For the readers’ convenience,
we give here a complete proof.



Proposition 1. Let S ⊂ MK and Γ ⊂ G [2]



Proposition 1. Let S ⊂ MK and Γ ⊂ G [2] m [(][Q][)] [be] [as] [above,] [f] [(][X, Y][ )] [∈] [K][[][X, Y, X] [−][1][, Y] [−][1][]] [be] [a] [regular]

function on G [2] [.] [Denote] [by] [T][1][(][X, Y][ )][, . . ., T][N] [(][X, Y][ )] [the] [monomials] [in] [X, X] [−][1][, Y, Y] [−][1] [which] [appear] [in] [f]



function on G [2] m [.] [Denote] [by] [T][1][(][X, Y][ )][, . . ., T][N] [(][X, Y][ )] [the] [monomials] [in] [X, X] [−][1][, Y, Y] [−][1] [which] [appear] [in] [f]

and suppose that 1 ∈{T1, . . ., TN }. Let ǫ > 0 be fixed. Then the solutions (u, v) ∈ Γ to the inequality



h(f (u, v)) < (1 − ǫ) max{h(T1(u, v)), . . ., h(TN (u, v))} (2.1)


lie in the union of finitely many translates of 1-dimensional subtori of G [2] m [,] [which] [can] [be] [effectively] [deter-]

mined, and a finite set. The same conclusion holds for the solutions to the inequality



µ∈S




log [−] |f (u, v)|µ < −ǫ max{h(u), h(v)}. (2.2)



The idea of the proof is two-fold: first, by an application of the Subspace Theorem, we obtain that the
solutions to the above inequality belong to the union of finitely many proper subgroups. Then, a Liouvilletype argument enables to bound the degree of the minimal equations satisfied by any solution.


Proof of Proposition 1. We shall first prove our contention for the solutions to the inequality (2.1). Let us
write



ai,jX [i] Y [j] = b1T1 + . . . + bN TN



f (X, Y ) =



)∈




(i,j)∈T



where T ⊂ Z [2] is a finite set of cardinality N and, for (i, j) ∈ T, ai,j ∈ K [×] are nonzero algebraic numbers in
K ordered as b1, . . ., bN .

We first treat the (easier) case where T is contained in a line of Z [2] . In this case, there exists a rational
function ϕ(T ) ∈ K[T, [1] []] [and] [a] [pair] [(][i][0][, j][0][)] [such] [that] [identically]



T []] [and] [a] [pair] [(][i][0][, j][0][)] [such] [that] [identically]



f (u, v) = ϕ(u [i][0] v [j][0] ).



Also, for (u, v) ∈ G [2] m [(][K][),] [deg(][ϕ][)][ ·][ h][(][u][i][0] [v][j][0] [)] [≥] [max][{][h][(][T][1][(][u, v][))][, . . ., h][(][T][N] [(][u, v][))][}][.] [So,] [by] [Lemma] [1,] [there]

exists a computable constant c such that for all (u, v) ∈ G [2] [(][K][)]



Also, for (u, v) ∈ G [2]




[2] m [(][K][)]



h(f (u, v)) ≥ max{h(T1(u, v)), . . ., h(TN (u, v))} − c.


Then, if inequality (2.1) holds, the above lower bound gives


max{h(T1(u, v)), . . ., h(TN (u, v))} ≤ c/ǫ.


4


This implies that the pair (u, v) is contained in a finite translate of a subtorus of G [2]



This implies that the pair (u, v) is contained in a finite translate of a subtorus of G [2] m [defined] [by an] [equation]

of the form



u [i][0] v [j][0] = λ



where λ ∈ K is an algebraic number with h(λ) ≤ c/ǫ. This implies our contention in that particular case.



We now consider the generic case where the subset T ⊂ Z [2] is not contained in a line.
As we have already remarked, we can choose a finite set S of places of K containing the archimedean
ones such that the subgroup Γ is contained in (O [×][)][2][.] [Now, for each solution (][u, v][)][ ∈] [(][O][×][)][2] [of the] [inequality]



ones such that the subgroup Γ is contained in (OS [×][)][2][.] [Now, for each solution (][u, v][)][ ∈] [(][O] S [×][)][2] [of the] [inequality]

(2.1) and each µ ∈ S, let k(u, v; µ) be an index in {1, . . ., N } for which the quantity |Tk(u, v)|µ is maximal.

By partitioning the set of solutions of inequality (2.1) in at most N subsets, and working separately
with each subset, we can suppose that for each µ ∈ S, k(u, v; µ) =: kµ does not depend on (u, v).

Let us define, for each µ ∈ S, N linearly independent linear forms in T1, . . ., TN as follows: for i = kµ,
put Li,µ = Ti, while for i = kµ, put

Lkµ,µ = b1T1 + . . . + bN TN .


Note that for each µ ∈ S, the above defined linear forms are indeed independent, since all coefficients bi are
nonzero.

For a solution (u, v) ∈ (OS [×][)][2] [of the inequality (2.1) we put][ P] [=][ P] [(][u, v][) = (][T][1][(][u, v][)][, . . ., T][N] [(][u, v][))][ ∈O] S [N] [,]

so that for each µ ∈ S we have Lkµ,µ(P ) = f (u, v). Note that, by Lemma 2 and the assumption that T is
not contained in a line, the height of P tends to infinity on every infinite sequence of points (u, v) ∈ K [2] . We
now consider the double product



S [×][)][2][.] [Now, for each solution (][u, v][)][ ∈] [(][O] S [×]



S [×][)][2] [of the inequality (2.1) we put][ P] [=][ P] [(][u, v][) = (][T][1][(][u, v][)][, . . ., T][N] [(][u, v][))][ ∈O] S [N]



For a solution (u, v) ∈ (O [×]



µ∈S




N


i=1




|Li,µ(P )|µ

|P |µ



; (2.3)



an application of the Subspace Theorem to the above double product will give what we want. We note that,
since the coordinates of P are S-integers (in fact even S-units), the quantity µ∈S [|][P] [|][µ] [equals] [the] [height]

H(P ) of P . We can then rewrite the above double product as

[�]



since the coordinates of P are S-integers (in fact even S-units), the quantity µ∈S [|][P] [|][µ] [equals] [the] [height]

H(P ) of P . We can then rewrite the above double product as



µ∈S




µ∈S



|f (u, v)|µ) · (



µ∈S




N


i=1




= H(P ) [−][N] - (



µ∈S




|Tkµ,µ(u, v) [−][1] |µ. (2.4)



|Ti(u, v)|µ) ·



i=1



|Li,µ(P )|µ

|P |µ



µ∈S




µ∈S



N


i=1




i=1



Clearly, the inequality µ∈S [|][f] [(][u, v][)][|][µ] [≤] [H][(][f] [(][u, v][)) holds and by assumption (2.1) we also have][ H][(][f] [(][u, v][))][ <]

max{H(T1(u, v)), . . ., H(TN (u, v))} [1][−][ǫ] . In turn, since by assumption 1 ∈{T1, . . ., TN }, the height of P is
larger then the maximum [�] of the heights of its coordinates. Then from (2.1) it follows that H(f (u, v)) <
H(P ) [1][−][ǫ] .



Also the third factor in (2.4) equals 1 since all the Ti(u, v) are S-units. The last factor

to the height H(P ), by the choice of the kµ. Hence the double product (2.3) can

[�]



Also the third factor in (2.4) equals 1 since all the Ti(u, v) are S-units. The last factor µ∈S [|][T][k] µ [,µ][(][u, v][)][|][µ]

is equal to the height H(P ), by the choice of the kµ. Hence the double product (2.3) can be bounded as



µ∈S




N


i=1




≤ H(P ) [−][N] [−][ǫ] .



i=1



|Li,µ(P )|µ

|P |µ



The Subspace Theorem, applied with δ = ǫ, asserts that the points P arising from the solutions (u, v) to
the inequality (2.1) lie in finitely many hyperplanes. Then we obtain finitely many equations of the form
ψj(u, v) = 0 (j = 1, . . ., M ), such that: (i) ψj(X, Y ) (j = 1, . . ., M ) are irreducible polynomials in K [¯] [X, Y ];
(ii) all but finitely many solutions of (2.1) satisfy one of these equations and (iii) each such equation has
infinitely many solutions in S-units (u, v) ∈ (OS [×][)][2][.] [By] [a] [Theorem] [of] [Lang] [[10,] [Tm.] [7.3,] [p.] [207],] [each]

equation ψj(X, Y ) = 0 defines a translate of a proper subtorus. Every translate of a proper subtorus is
either a point or a curve defined by an equation of the form


U [p] V [q] = w (2.5)


for coprime p, q and nonzero w ∈ K [×] . Our next goal is to show that the pairs (p, q) such that infinitely
many solutions of (2.1) satisfy the above equation (2.5) can be effectively determined.


5


Fix such a translate, given by (2.5), and suppose it contains infinitely many solutions (u, v) ∈ (OS [×][)][2] [to]

the inequality (2.1). For each (u, v) ∈ (O [×][)][2][,] [write]



Fix such a translate, given by (2.5), and suppose it contains infinitely many solutions (u, v) ∈ (O [×]



S [×][)][2][,] [write]



u = t [q], v = s [−][p]


where t, s lie in a fixed number field K [˜] . The relation u [p] v [q] = w can be rewritten as (t/s) [pq] = w; so that
(t/s) [p] is a q-th root of w. Select one such root w. We obtain the parametrization


u = t [q]

(2.6)

             - v = wt [−][p]


Then, using the above parametrization, we can write


f (u, v) = f (t [q], wt [−][p] ) =: ϕ(t), (2.7)


for a rational function ϕ(t) ∈ K [˜] (t).

Note that in our case the function ϕ(t) in (2.7) can be written as



l∈Z




clt [l]



ai,jw [j] t [qi][−][pj] =



ϕ(t) =



(i,j)∈T




)∈




where, for every l ∈ Z,



cl =



(i,j)∈T : qi−pj=l

 


ai,jw [j],



the last sum running over those pairs (i, j) ∈ T with qi − pj = l. Since the degree d of ϕ(t) is at least
max{|l| : cl = 0}, Lemma 1 implies that


h(f (u, v)) = h(ϕ(t)) ≥ max{|l| : cl = 0}h(t) + O(1)


Now, if l = qi − pj, for a pair (i, j) ∈ T, the height of the corresponding monomial u [i] v [j] is |l|h(t) + O(1).
Hence, if all the coefficients cl, for l of the form l = qi − pj for at least one (i, j) ∈ T, are nonzero, we have
the inequality

h(f (u, v)) ≥ max{h(T1(u, v)), . . ., h(TN (u, v))} + O(1)


which contradicts (2.1) for large values of max{h(T1(u, v)), . . ., h(TN (u, v))} (recall that by Lemma 2 such
a maximum does tend to infinity, so we indeed obtain a contradiction with the hypothesis that the given
subgroups contains infinitely many solutions of (2.1)). Hence some cl must vanish, which means that, after
the substitution (2.6), some cancellation occurs among the monomials T1, . . ., TN . This fact implies that
there exist two distinct pairs of exponents (i, j), (i [′], j [′] ) ∈ T such that qi − pj = qi [′] - pj [′], so (p, q) verifies a
(non trivial) equation of the form

q(i − i [′] ) − p(j − j [′] ) = 0.


Each such equation has exactely two solutions in coprime integers p, q ∈ Z, which can be effectively determined. This proves the first contention in Proposition 1.

We shall now obtain the same conclusion under assumption (2.2). Chosing linear forms as before, we
arrive again at equality (2.4). As we have already remarked, the third factor equals 1, since Ti(u, v) are
S-units for all i = 1, . . ., N . The product of the second and fourth factors in (2.4) can be rewritten as



µ∈S












µ∈S

 [�]



(



|f (u, v)|µ)



µ∈S




|Tkµ,µ(u, v) [−][1] |µ =



min{1, |f (u, v)|µ}



µ∈S



µ∈S




  






µ∈S

 [�]







µ∈S




|Tkµ,µ(u, v) [−][1] |µ.



µ∈S



max{1, |f (u, v|µ)}


6




  


Clearly, for every µ ∈ S,


max{1, |f (u, v)|µ} ≤ max{1, |N |µ} · max{|b1|µ, . . ., ||bN |µ} · |Tkµ,µ(u, v)|µ,



so we have




µ∈S



µ∈S



µ∈S

 [�]



max{1, |f (u, v)|µ}







µ∈S

 [�]



|Tkµ,µ(u, v) [−][1] |µ = O(1).



Now from (2.4) we obtain (recall that the third factor in (2.4) equals 1)



µ∈S




min{1, |f (u, v)|µ)}



µ∈S




N


i=1




|Li,µ(P )|µ

|P |µ



≪ H(P ) [−][N] 


where the constant implicit in the symbol ≪ does not depend on (u, v). The inequality (2.2) reads



µ∈S




min{1, |f (u, v)|µ)} < max{H(u), H(v)} [−][ǫ] .



Clearly, H(P ) ≤ max{H(u), H(v)} [D] for a positive constant D (which can be taken to be 2 max{|i| + |j| :
(i, j) ∈ T }). Then from the last displayed inequality we obtain



µ∈S




N


i=1




|Li,µ(P )|µ

|P |µ



≪ H(P ) [−][N] [−][ǫ/D] .



The Subspace Theorem, applied with δ = ǫ/(2D), say, asserts that all points P (u, v) are contained in the
union of finitely many hyperplanes. The final argument to obtain the conclusion is exactely the same as in
the previous case, so we do not repeat it.


Our next goal is to prove an “explicit” version of Corollary 1, which will be used in the subsequent proofs
of Theorem 1 and the Main Theorem. Corollary 1 can be refrased by saying that if the ratio (u − 1)/(v − 1)
has “small” height, where u and v belong to a given finitely generated multiplicative group, then, apart
finitely many exceptions, the pair (u, v) verifies a multiplicative dependence relation, i.e. a relation of the
form

u [p]                   - v [q] = 1


for a vector (p, q) ∈ Z [2] \ {(0, 0)}. In other words, the point (u, v) ∈ G [2] m [belongs] [to] [a] [one-dimensional] [sub-]

group. Note that if u and v are not both roots of unity, then vectors (p, q) ∈ Z [2] such that the above relation
holds form a rank-one subgroup. The following Proposition 2 quantifies the above mentioned Corollary, in
the sense that it permits to explicitely obtain the dependence relations satisfied by all but finitely many
exceptions to the inequality (1.3).


Proposition 2. Let K be a number field, S a finite set of places as before and ǫ > 0 a real number. All but
finitely many solutions (u, v) ∈ (OS [×][)][2] [to] [the] [inequality]



µ∈MK




log [−] max{|u − 1|µ, |v − 1|µ} < −ǫ · max{h(u), h(v)} (2.8)



are contained in finitely many 1-dimensional subgroups of G [2] m [which] [can] [be] [effectively] [determined.] [Namely]

they are defined by an equation of the form u [p] = v [q] for coprime integers p, q with max{|p|, |q|} ≤ ǫ [−][1] .



Proof of Proposition 2. Let us suppose that (ui, vi) is an infinite sequence in (OS [×][)][2] [verifying] [the] [above]

inequality (2.8). We shall prove the existence of finitely many pairs (p, q) ∈ Z [2] \ {(0, 0)} such that for all
but finitely many indices, ui and vi verifie one dependence relation of the form u [p] v [q] = 1 (in particular for


7


all but finitely many indices, ui, vi are multiplicatively dependent). We shall later show how to bound the
size of p and q. In the sequel, we will drop the index i for convenience of notation.

First of all, notice that by Ridout’s theorem (the case N = 2 of the above Subspace Theorem) for all
but finitely many (u, v) ∈ Γ we have



µ∈S




min{1, |u − 1|µ} > H(u) [−][ǫ], and



µ∈S




min{1, |v − 1|µ} > H(v) [−][ǫ] .



Hence we clearly have that apart finitely many pairs (u, v) ∈ (OS [×][)][2]



µ∈S




log [−] max{|u − 1|µ, |v − 1|µ} > − [ǫ]

2 [·][ max][{][h][(][u][)][, h][(][v][)][}][;]



so all but finitely many solutions of (2.8) also verify



log max{|u − 1|µ, |v − 1|µ} < − [ǫ] [(2][.][8][′][)]

2 [·][ max][{][h][(][u][)][, h][(][v][)][}][.]



µ∈MK \S

 


log [−] max{|u − 1|µ, |v − 1|µ} =



µ∈MK \S

 


We can suppose (since the expressions (2.8), (2.8’) are symmetric in u, v) that H(v) ≥ H(u). Let us denote
by S [+] (resp. S [−] ), the subset of S made up of those absolute values µ such that |v|µ - 1 (resp. |v|µ ≤ 1).
Since there are only finitely many choices for the pair S [+], S [−], we can partition the solutions in a finite
number of subsets for which S [+] and S [−] are constant. From now on, we shall work separately with each
subset.

Now the proof follows the same lines as [6]. Let (u, v) be a pair in (OS [×][)][2][,] [satisfying] [inequality] [(2.8’).]

We write, for a positive integer j,



Now the proof follows the same lines as [6]. Let (u, v) be a pair in (O [×]




[−] [1]
zj(u, v) = zj := [u][j]



(2.9)
v − 1 [.]



Note that



zj = z1 · (u [j][−][1] + . . . + u + 1). (2.10)



Fix an integer h > 0 and consider the identity


1 [1] 1 [1]
v − 1 [=] v [·] 1 − v [−][1] [=] v



v [−][h]
1 + v [−][1] + . . . + v [−][h][+1] +

1 − v [−][1]




.




Let us fix a second integer k - 0. Then for j ∈{1, . . ., k} we obtain, on multiplying by u [j] - 1 in the above
identity,



.




zj = (u [j] - 1) ·



v [−][1] + v [−][2] + . . . + v [−][h] + [v][−][h][−][1]

v − 1




For µ ∈ S [+], we then derive the inequality (in fact an equality)


|zj             - u [j] v [−][1]             - . . . − u [j] v [−][h] + v [−][1] + . . . + v [−][h] |µ ≤|u [j]             - 1|µ · [|][v][|] µ [−][h][−][1]

|1 − v|µ


We put N = hk + h + k; for convenience we shall write vectors in K [N] as


x = (x1, . . ., xN ) = (z1, . . ., zk, y0,1, . . ., y0,h, . . ., yk,1, . . ., yk,h).



. (2.11)



In this notation we choose linear forms with integral coefficients as follows. For j = 1, . . ., k, and µ ∈ S [+],
we put

Lj,µ = zj + y0,1 + . . . y0,h − yj,1 − . . . − yj,h,

while, for (j, µ)̸ ∈{1, . . ., k} × S [+] we put

Lj,µ = xj.


8


Observe that for each µ ∈ S, the linear forms are indeed linearly independent. For a given pair (u, v) we
also set

P = P (u, v) = (z1, . . ., zk, v [−][1], . . ., v [−][h], uv [−][1], . . ., uv [−][h], . . ., u [k] v [−][1] . . ., u [k] v [−][h] ).


Note that all the coordinates of P apart the first k of them are S-units.

To apply the Subspace Theorem we have to estimate the double product j=1 µ∈S |Lj,µ|P( |Pµ )|µ at points

P = P (u, v). First note that for j - k,

|Lj,µ(P )|µ = 1 [�][N]                         
µ∈S

        


To apply the Subspace Theorem we have to estimate the double product j

P (u, v). First note that for j - k,

|L (P )| = 1 [�][N]



|Lj,µ(P )|µ



j=1



µ∈S




|Lj,µ(P )|µ = 1



µ∈S



since all the involved linear forms are projections on the coordinates, which are S-units. Then



N


j=k+1 µ∈S

- 


|Lj,µ(P )|µ

|P |µ



=



µ∈S




µ∈S




|P | [−] µ [N] [+][k] . (2.12)



|P | [−][N] [+][k]



Let now j be an index in {1, . . ., k}. For µ ∈ S [−], we recall that Lj,µ(P ) = zj = (u [j] - 1)/(v − 1), so in
particular



|Lj,µ(P )|µ

|P |µ




[−] [1][|][µ]
≤ [|][u][j]



|v − 1|µ




- |P | [−] µ [1][.] (2.13)



For µ ∈ S [+] we use (2.11) which gives, since Lj,µ(P ) coincides with the left side term of (2.11),


|Lj,µ(P )|µ ≤|u [j]                    - 1|µ · |v| [−] µ [h]

|1 − v|µ


so, since |u [j] - 1|µ ≤ max{1, |2|µ} · max{1, |u|µ} [j],



|Lj,µ(P )|µ

|P |µ



1
≤ max{1, |2|µ} · max{1, |u|µ} [j] |1 − v|µ




- |v| [−] µ [h] - |P | [−] µ [1][.] (2.14)



Then, from (2.13), (2.14), we have



µ∈S

 [�]



k



µ∈S [+]



k


j=1




µ∈S




1
max{1, |2|µ} · max{1, |u|µ} [j]   |1 − v|µ

µ∈S




|Lj,µ(P )|µ

|P |µ




  










|v| [−] µ [h]



≤











k


j=1




k


j=1





- |P | [−] µ [1]



|v| [−][h]



.











Now, using the fact that

max{1, |u|µ} and |1−1v|µ [),]

[�]



Now, using the fact that µ∈S [max][{][1][,][ |][2][|][µ][}] [≤] [H][(2)] [=] [2] [(and] [the] [analogue] [estimates] [for] [the] [products] [of]

max{1, |u|µ} and |1−1v|µ [),] [and] [using] [also] [the] [equality] [H][(][v][) =][ �] µ∈S [+][ |][v][|][µ][,] [we] [obtain]

[�]

k



µ∈S [+][ |][v][|][µ][,] [we] [obtain]



k


j=1




≤ H(v) [−][hk] (2H(u)) [1+][...][+][k] H(1 − v) [k]


µ∈S

[�]



|P | [−][k]



µ [.] (2.15)



|Lj,µ(P )|µ



µ∈S



j=1



µ∈S




µ∈S



|P |µ



Finally, from (2.12), (2.15) we obtain



µ∈S



N


j=1




µ∈S




µ∈S



|Lj,µ(P )|µ

|P |µ







H(v) [−][hk] (2H(u)) [k][2] H(1 − v) [k]


µ∈S

 [�]



|P | [−] µ [k][.]



≤







µ∈S

 [�]



|P | [−] µ [N] [+][k]



Observe that the product of the first and last factors can be written as







−N



µ̸∈S



N







µ∈S

 [�]



|P |µ



















= H(P ) [−][N] 

9



µ̸∈S

 [�]



|P |µ



.



µ∈S


Hence we can rewrite the above inequality as



µ̸∈S



N



N


j=1




µ∈S




µ∈S




|Lj,µ(P )|µ

|P |µ



≤ H(P ) [−][N]







µ̸∈S

 [�]



|P |µ



H(v) [−][hk] (2H(u)) [k][2] H(1 − v) [k] (2.16)











Our next goal will be to estimate the quantity

are not S-integers are the first k, i.e. z1, . . ., zk,

[�]



Our next goal will be to estimate the quantity µ̸∈S [|][P] [|][µ][.] [Now,] [observe] [that] [the] [only] [coordinates] [which]

are not S-integers are the first k, i.e. z1, . . ., zk, and, for j = 1, . . ., k,




[−] [1]
zj = [u][j]



v − 1 [=][ z][1][ ·][ (][u][j][−][1][ +][ u][j][−][2][ +][ . . .][ +][ u][ + 1);]



also, the factor u [j][−][1] + . . . + u + 1 is an S-integer, so the only contribution comes from the first factor
z1 = (u − 1)/(v − 1); hence we have the bound



µ
����







µ̸∈S




µ̸∈S




|P |µ ≤



µ̸∈S




max



u − 1
1,
v − 1

- ����



.



Now, we have



u − 1
1,
v − 1
����



µ
����








- max{|u − 1|µ, |v − 1|µ} ≤ H(v − 1)


µ̸∈S

       


1
|v − 1|µ



µ̸∈S




µ̸∈S




max{|u − 1|µ, |v − 1|µ};



max







=



we now use the hypothesis that our pairs (u, v) satisfy (2.8’) so that



µ̸∈S




max{|u − 1|µ, |v − 1|µ} < H(v) [−][ǫ/][2],



so finally


µ̸∈S

       


so finally


µ̸∈

       


|P |µ ≤ H(v − 1) · H(v) [−][ǫ/][2] .



Using the above estimate and the fact that H(1 − v) ≤ 2H(v), we can rewrite (2.16) as



N


j=1




µ∈S




≤ H(v) [−][hk] H(P ) [−][N] H(v) [(1][−][ǫ/][2)][N] 2 [N] (2H(u)) [k][2] (2H(v)) [k]


≤ H(v) [−][hk] H(P ) [−][N] H(v) [(1][−][ǫ/][2)][N] 2 [N] (2H(v)) [k][2][+][k] .



(2.17)



|Lj,µ(P )|µ

|P |µ



Since N = hk + h + k, the exponent of H(v) can be estimate (at least when k ≥ 2), by



1 − [ǫ]
2





[ǫ] [≤−] [ǫ]

2 [hk][ +][ h][ +][ k][ +][ k][2][ +][ k] 2 [hk][ +][ h][ + 2][k][2][.]



By choosing k - [4] ǫ [we] [obtain] [that] [for] [large enough] [h] [(in] [particular] [h >][ 2][k][2][ + 1),] [ǫhk/][2][ −] [h][ −] [2][k][2] [=:][ ǫ][0] [>][ 0.]

Choose k, h in such a way. From (2.17) we then obtain that the double product is bounded as



By choosing k - [4]



N + k [2] + k − hk < − [ǫ]

2




N


j=1




µ∈S




|Lj,µ(P )|µ

|P |µ



≤ H(P ) [−][N] H(v) [−][ǫ][0] - 2 [N] [+][k][+][k][2] . (2.18)



Our next goal, in view of the application of the Subspace Theorem, will be to compare the height of P with
the height of v. A rough estimate gives


H(P ) ≤ H(u) [k] H(v) [h] H(1 − v) ≤ H(u) [k] 2H(v) [h][+1] ≤ H(v) [h][+][k][+2]


10


at least for H(v) ≥ 2, which we may suppose. Hence


H(v) [−][ǫ][0] ≤ H(P )



−ǫ0
h+k+2



so that, for δ := h+ǫk0+3 [and] [large] [values] [of] [H][(][v][),] [we] [obtain] [from] [(2.18)]



N


j=1




µ∈S




|Lj,µ(P )|µ

|P |µ



≤ H(P ) [−][N] [−][δ]



Now we are able to apply the Subspace Theorem, which implies there exist finitely many hyperplanes
containing all the points P . Choose one such hyperplane, containing infinitely many points P . Then we
obtain an equation of the kind



u − 1
v − 1 [+]



i,j




ρi,ju [j] v [i] = 0, (2.19)



ηk



u [k] - 1

v − 1 [+][ . . .][ +][ η][1]



where the sum runs over the pairs (i, j) ∈{−1, . . ., −h}×{0, . . ., k}. Here η1, . . ., ηk and the ρi,j are elements
of the number field K, not all zero. By multiplying by v [h] (v − 1) we obtain that the point (u, v) lies in the
affine curve given by the equation



ηkV [h] (U [k] - 1) + . . . + η1V [h] (U - 1) + (V - 1)



i,j




ρi,jU [j] V [h][+][i] = 0.



We pause to show that this equation is non trivial, so it defines in fact a curve. If the left side term vanishes
identically, then the binomial (V - 1) would divide ηkV [h] (U [k] - 1) + . . . + η1V [h] (U - 1), which implies that
η1 = . . . = ηk = 0. But then all coefficients ρi,j would vanish, contrary to the assumption.

In view of (2.19), infinitely many points (u, v) lie in the curve defined by the above equation. Then,
by the mentioned theorem of Lang [L, Thm. 7.3, p.207], all such points lie in the union of finitely many
translates of subtori of G [2] m [;] [every] [translate] [of] [a] [proper] [subtorus] [is] [either] [a] [point] [or] [a] [curve] [defined] [by] [an]

equation of the form (2.5) for coprime p, q. The remaining of the proof is similar to the last part of the proof
of Proposition 1: Fix such a translate and suppose it contains infinitely many solutions (u, v) ∈ (O [×][)][2] [to]



of Proposition 1: Fix such a translate and suppose it contains infinitely many solutions (u, v) ∈ (OS [×][)][2] [to]

the inequality (2.8). For each (u, v) ∈ (O [×][)][2][,] [write]



S [×][)][2][,] [write]



u = t [q], v = s [−][p]


where t, s lie in a fixed number field K [˜] . As in the proof of Proposition 1, we arrive at the parametrization
(2.6). Then

u − 1 t [q]                  - 1
(2.20)
v − 1 [=] wt [−][p]                  - 1 [=:][ ϕ][(][t][)][,]

say.

Now, we distinguish four cases:



First Case: pq - 0 and w [q] = 1.



In this case the rational function ϕ in (2.20), which can be written as ϕ(t) = −t [p] - [t][p][q][−][1]



In this case the rational function ϕ in (2.20), which can be written as ϕ(t) = −t [p]   - t [p] −w [,] [has] [degree]

|p| + |q| (note that the numerator and denominator are coprime polynomials in t, or in t [−][1] ). So, in this case,
we have H((u − 1)/(v − 1)) ≫ H(u) · H(v), i.e.



h((u − 1)/(v − 1)) ≥ h(u) + h(v) + O(1)


where the implied constant in the O(1) term does not depend on u, v. Since



h((u − 1)/(v − 1)) = h(u − 1 : v − 1) ≤ h(u) + h(v) +


11



µ∈MK




log [−] max{|u − 1|µ, |v − 1|µ} + O(1),


we obtain from the above inequalities and from (2.8) a uniform bound for the max{h(u), h(v)}, contrary to
the assumption that the given subgroup contains infinitely many solutions to the inequality (2.3).


Second Case: pq - 0 and w [q] = 1.

First of all, note that in this case w = w [q] = 1, so that the dependence relation (2.5) takes the form
u [p] v [q] = 1. Also, the rational function ϕ(t) has degree |p| + |q|− 1, since the polynomials t [p] (t [q] - 1), and t [p] - w
have a greatest common divisor of degree one. Then from the parametrization (2.6), we clearly obtain


h(1 : u − 1 : v − 1) ≤ (|p| + |q|)h(t) + O(1)


and from Lemma 1

h((u − 1)/(v − 1)) ≥ (|p| + |q| − 1)h(t).


Since we always have



h((u − 1)/(v − 1)) = h(u − 1 : v − 1) ≤ h(1 : u − 1 : v − 1) +



µ∈MK




log [−] max{|u − 1|µ, |v − 1|µ}



we deduce


from which



(|p| + |q| − 1)h(t) ≤ (|p| + |q|)h(t) +



µ∈MK




log [−] max{|u − 1|µ, |v − 1|µ} + O(1)







µ∈MK




log [−] max{|u − 1|µ, |v − 1|µ} ≤ h(t) + O(1).



Since h(t) = max{h(u), h(v)}(max{|p|, |q|}) [−][1], the above inequality can be satisfied by infinitely many
solutions of (2.8) only if max{|p|, |q|} ≤ ǫ [−][1], as wanted.


Third Case: pq < 0 and w [q] = 1.

Now, the rational function ϕ has degree max{|p|, |q|}, so, by Lemma 1, we have H((u − 1)/(v − 1)) ≫
max{H(u), H(v)}, i.e.

h(u − 1 : v − 1) ≥ max{h(u), h(v)} + O(1). (2.21)


Note that in this case it follows from the parametrization (2.6) that u and v are, apart from a constant w,
positive powers of a same element t (or t [−][1] ). From this fact it easily follows that


h(1 : u : v) = max{h(u), h(v)} + O(1). (2.22)


Using again the inequality



h(u − 1 : v − 1) ≤ h(1 : u : v) +


we obtain from (2.21) and (2.22)



µ∈MK




log [−] max{|u − 1|µ, |v − 1|µ}



max{h(u), h(v)} + O(1) ≤ h(u − 1 : v − 1) ≤ max{h(u), h(v)} +



µ∈MK




log [−] max{|u − 1|µ, |v − 1|µ}.



Then from (2.8) we obtain, as before, a uniform upper bound for the max{h(u), h(v)}, contrary to the
assumption that our subgroup contains infinitely many solutions of (2.8).



Fourth Case: pq < 0 and w [q] = 1.

Then from the parametrization (2.6) we obtain, as in the Second Case, u [p] v [q] = 1, i.e. a multiplicative
dependence relation as wanted.

Now, since p, q are coprime and of opposite sign, the rational function ϕ(t) = (t [q]   - 1)/(t [−][p]   - 1) has
degree d = max{|q| − 1, |p| − 1}. Then the Lemma 1 gives


h((u − 1)/(v − 1)) ≥ max{|q| − 1, |p| − 1}h(t) + O(1) = (max{|q|, |p|} − 1)h(t) + O(1)


12


On the other hand, the above estimates, inequality (2.18) (which still holds), (2.19) and (2.8) give


h(u − 1 : v − 1) ≤ max{|q|, |p|}h(t) − ǫ max{|q|, |p|}h(t),


so that we finally obtain


(max{|q|, |p|} − 1)h(t) + O(1) ≤ max{|q|, |p|}h(t) − ǫ max{|q|, |p|}h(t)


which gives max{|q|, |p|} ≤ ǫ [−][1], as wanted.

Notice that we have also proved that, in the only cases when infinitely many solutions can occur (i.e.
the second and fourth cases), the constant w in (2.5) equals 1. In other terms, the minimal dependence
relation has coprime exponents, i.e. the infinite families of solutions of (2.8) are contained in finitely many
connected one-dimensional subgroups.


From Proposition 2 we easily obtain the following statement:


Proposition 3. Let S, as before, be a finite set of places of a number field K containing the archimedean
ones, θ, η be nonzero elements of K, ǫ > 0. The solutions (u, v) ∈ (OS [×][)][2] [to] [the] [inequality]



µ∈MK




log [−] max{|u − θ|µ, |v − η|µ} < −ǫ · max{h(u), h(v)}



are contained in finitely many translates of proper subgroups of G [2] m [.] [Those of dimension one can be effectively]

determined.


Proof. Fix θ, η ∈ K [×] . By enlarging S, we can suppose that they both are S-units. Now, note that



µ∈MK




log [−] max{|uθ [−][1] - 1|µ, |vη [−][1] - 1|µ} + O(1).



log [−] max{|u − θ|µ, |v − η|µ} =



µ∈MK




Then Proposition 2 implies that apart finitely many exceptions, the pairs (uθ [−][1], vη [−][1] ) are contained in
finitely many one-dimensional subgroups, which can be effectivley determined; this in turn implies that
the pairs (u, v), apart finitely many of them, are contained in finitely many translates of one-dimensional
subgroups, which can be effectively determined.


The following Proposition represents a particular but crucial case of Theorem 1.


Proposition 4. Let r(X), s(X) ∈ Q[X] be two non zero polynomials. Then for every ǫ > 0, all but finitely
many solutions (u, v) ∈ (OS [×][)][2] [to] [the] [inequality]



µ∈MK \S

 


log [−] max{|r(u)|µ, |s(v)|µ} < −ǫ · (max{h(u), h(v)}) (2.23)



are contained in finitely many translates of one-dimensional subgroups of G [2]



are contained in finitely many translates of one-dimensional subgroups of Gm [,] [which] [can] [be] [effectively] [de-]

termined. Moreover, if r(X) and s(X) do not both vanish at 0, the same conclusion holds for the solutions
to the inequality

log [−] max{|r(u)|µ, |s(v)|µ} < −ǫ · (max{h(u), h(v)}) (2.24)

µ∈MK

    


log [−] max{|r(u)|µ, |s(v)|µ} < −ǫ · (max{h(u), h(v)}) (2.24)



µ∈MK



Proof . We begin by observing that the points (u, v) such that r(u) · s(v) = 0 are contained in a finite union
of translates of proper subtori; hence we will tacitely disregard these pairs. Also, for each constant C, the
pairs (u, v) ∈ (OS [×][)][2] [such] [that] [max][{][h][(][u][)][, h][(][v][)][}] [≤] [C] [are] [finite] [in] [number,] [so] [they] [certainly] [lie] [in] [finitely]

many translates of proper subtori. For this reason, we can restrict our attention to “large” solutions of the
inequality (2.23) or (2.24). Let us write


r(X) = r0X [a] (X               - θ1) [a][1]               - · · (X               - θm) [a][m],

s(X) = s0X [b] (X               - η1) [b][1]               - · · (X               - ηn) [b][n] ;


13


here a and b are non-negative integers with ab = 0, a1, . . ., am, b1, . . ., bn are positive integers and θ1, . . ., θm,
(resp. η1, . . ., ηn) are pairwise distinct nonzero algebraic numbers in a number field K. We shall first prove
the first part of the Proposition, so we shall estimate the relevant sum for µ running in the complement of
S. Let, for each place µ ∈ MK \ S, δµ be the minimum of the set


{|θi − θj|µ, for (i, j) ∈{1, . . ., m} × {1, . . ., m}, (i = j)}

∪{|ηi − ηj |µ, for (i, j) ∈{1, . . ., n} × {1, . . ., n}, (i = j)} ∪{|θ1|µ, . . ., |θm|µ, |η1|µ, . . ., |ηn|µ}.


Clearly, δµ - 0 for all µ and δµ = 1 for all but finitely many places. Let us divide the places of MK \ S in
two classes A and B: namely,


A := {µ ∈ MK | there exist i ∈{1, . . ., m} and j ∈{1, . . ., n} such that |u − θi|µ < [δ][µ] [|][v][ −] [η][j][|][µ] [<] [δ][µ]

2 [and] 2 [}]


while B is its complement in the subset of MK \S composed by the places µ such that max{|r(u)|µ, |s(v)|µ} <
1. Then the left side of (2.23) becomes



µ∈MK \S

 


log [−] (max{|r(u)|µ, |s(v)|µ}) =



µ∈A




log [−] (max{|r(u)|µ, |s(v)|µ}) +



µ∈B




log [−] (max{|r(u)|µ, |s(v)|µ}).



The second term is simply bounded independently of u, v by



µ∈B




log [−] (max{|r(u)|µ, |s(v)|µ}) ≥−h(r0) − h(s0) + max{deg r, deg s}

µ∈B

          


log [−] [δ][µ] (2.25)

2 [.]



To estimate the first term, let us notice that for each µ ∈A there exists exactely one pair (iµ, jµ) ∈
{1, . . ., m} × {1, . . ., n} such that |u − θiµ |µ < [δ] 2 [µ] [,] [and] [|][v][ −] [η][j][µ] [|][µ] [<] [δ] 2 [µ] [.] [Then,] [for] [each] [such] [place] [µ][,] [we] [can]

bound


log [−] max{|r(u)|µ, |s(v)|µ} ≥ log [−] |r0|µ + log [−] |s0|µ



+ max{deg r, deg s} log [−] [δ][µ] µaiµ [,][ |][v][ −] [η] jµ [|]

2 [+ log][−] [max][{|][u][ −] [θ][i][µ] [|]



bjµ
µ [}][,]



(2.26)



where we have used the fact that |u| [a]




[a] µ [=][ |][v][|][b]




[b] µ [= 1] [for] [µ][ ∈] [M][K] [\][ S][.] [Again] [the] [quantity]







µ∈A




(log [−] |r0|µ + log [−] |s0|µ + max{deg r, deg s} log [−] [δ][µ]



µ∈A



2 [)]



µ∈A [log][−] [δ] 2 [µ]



is bounded independently of u, v simply by h(r0) + h(s0) + max{deg(r), deg(s)}

to estimate the term

log [−] max{|u − θiµ |µaiµ [,][ |][v][ −] [η] jµ [|] µbjµ [}] [�]



is bounded independently of u, v simply by h(r0) + h(s0) + max{deg(r), deg(s)} µ∈A [log] 2 [µ] [.] [It] [remains]

to estimate the term

log [−] max{|u − θiµ |µaiµ [,][ |][v][ −] [η] jµ [|] µbjµ [}] [�]

µ∈A

     


bjµ
µ [}]



log [−] max{|u − θiµ |



aiµ
µ [,][ |][v][ −] [η] jµ [|]



µ∈A



in the quantity appearing in (2.26). This can be rewritten as



bjµ
µ [}]



(i,j)∈{1,...,m}×{1,...,n}

  


µ∈Ai,j




log [−] max{|u − θi|



aiµ
µ [,][ |][v][ −] [η] j [|]



where we define Ai,j to be the subset of A composed of the places µ for which (iµ, jµ) = (i, j). Proposition
3, applied with ǫ/(2(deg r)(deg s)) instead of ǫ, gives for each pair (i, j) the upper bound



µ∈Ai,j




ǫ
log [−] max{|u − θi|µ, |v − ηj|µ} ≥− (2.27)
2(deg r)(deg s) [·][ max][{][h][(][u][)][, h][(][v][)][}]


14


for (u, v) ∈ (OS [×][)][2] [outside] [a] [finite] [union] [of] [translates] [of] [proper] [subgroups,] [of] [which] [those] [of] [dimension] [one]

can be effectively determined. Then, outside the union of such exceptional subvarieties, we get from (2.25),
(2.26) and (2.27),



µ∈MK \S

 


log [−] max{|r(u)|µ, |s(v)|µ} ≥− [ǫ] (2.28)

2 [max][{][h][(][u][)][, h][(][v][)][}][ +][ O][(1)][.]



This clearly implies the first part of Proposition 4. We shall now estimate the relevant sum for µ running
over the places in S. Recall that by hypothesis one at least between the exponents a and b vanishes. Suppose
that b = 0, say. We shall apply Ridout’s theorem (i.e. the case N = 2 of the Subspace Theorem) to give a
lower bound for log [−] |s(v)|µ, valid for all but finitely many v (of course, in our situation, we could also apply
the stronger Baker’s bound for linear forms in logarithms). For each µ ∈ S, we denote by jµ ∈{1, . . ., n} an
index such that for all j = 1, . . ., n

|v − ηjµ |µ ≤|v − ηj|µ.


Then

|s(v)|µ ≥|s0|µ · |v − ηjµ | [deg] µ [ s] .

By Ridout’s theorem we have that for all but finitely many S-units v ∈OS [×][,]


ǫ ǫ
|v − ηjµ |µ             - H(v) [−] 3(deg s)|S| ≥ max{H(u), H(v)} [−] 3(deg s)|S|


so that, for all but finitely many v ∈OS [×][,]



µ∈S




log [−] |s(v)|µ ≥− [ǫ] (2.29)

3 [max][{][h][(][u][)][, h][(][v][)][}][ +][ O][(1)][.]



log [−] max{|r(u)|µ, |s(v)|µ} ≥



µ∈S




Putting together (2.28) and (2.29) we obtain that outside the union of a finite set and a finite number of
effectively computable translates of one dimensional subgroups we have



µ∈S




log [−] max{|r(u)|µ, |s(v)|µ} ≥− [5]

6 [ǫ][ ·][ max][{][h][(][u][)][, h][(][v][)][}][ +][ O][(1)]



from which the Proposition follows immediately.


Proof of Theorem 1. We start by remarking that it suffices to prove that the relevant set is contained in
a finite union of translates of proper subtori of G [2] m [.] [This is] [very easy to see] [directly,] [since we are working in]

dimension 2; in any case, this equivalence follows from a well-known theorem of M. Laurent (see e.g. [13]).
This remark applies also to the Main Theorem.

To go on with the proof, we may clearly assume that the polynomials p(X, Y ), q(X, Y ) are defined over
a number field K and that Γ is the group (OS [×][)][2] [for] [a] [suitable] [finite] [subset] [S] [of] [M][K][.]

We first slightly transform the relevant inequality. Observe that, by definition,



h(p(u, v) : q(u, v) : 1) =


=



∈M



∈M




µ∈MK



log max{|p(u, v)|µ, |q(u, v)|µ, 1}


max{0, log max{|p(u, v)|µ, |q(u, v)|µ}}.



µ∈MK



Then, using the formula max{0, log(·)} = log [+] (·) = log(·) − log [−] (·), we can write



h(p(u, v) : q(u, v) : 1) =



µ∈MK




log max{|p(u, v)|µ, |q(u, v)|µ} −



∈M




log [−] max{|p(u, v)|µ, |q(u, v)|µ}



µ∈MK



= h(p(u, v) : q(u, v)) −



µ∈MK



15



log [−] max{|p(u, v)|µ, |q(u, v)|µ}.


Note that h(p(u, v)/q(u, v)) = h(p(u, v) : q(u, v)) so the Theorem is reduced to proving that the solutions to
the inequality

log [−] max{|p(u, v)|µ, |q(u, v)|µ} < −ǫ max{h(u), h(v)} (2.30)

µ∈MK

    
are contained in finitely many translates of proper subtori of G [2] m [,] [of] [which] [those] [of] [dimension] [one] [can]

be effectively determined. We shall prove this contention, by estimating separately the two subsums
µ∈MK \S [log][−] [max][{|][p][(][u, v][)][|][µ][,][ |][q][(][u, v][)][|][µ][}] [and] µ∈S [log][−] [max][{|][p][(][u, v][)][|][µ][,][ |][q][(][u, v][)][|][µ][}][.]
Let us begin with the second.

- By hypothesis not both p(X, Y ) and q(X, Y ) vanish at the origin; suppose, for instance, that p(0, 0) = 0.
We apply Proposition 1, with f (X, Y ) = p(X, Y ) and ǫ/2 instead of ǫ. Then (the second part of) Proposition
1 states that, outside the union of a finite set and finitely many effectively computable translates of one
dimensional subgroups, one has



log [−] max{|p(u, v)|µ, |q(u, v)|µ} < −ǫ max{h(u), h(v)} (2.30)



µ∈MK



are contained in finitely many translates of proper subtori of G [2]



µ∈S




log [−] |p(u, v)|µ - − [ǫ]

2 [max][{][h][(][u][)][, h][(][v][)][}]



so clearly


µ∈S

    


log [−] max{|p(u, v)|µ, |q(u, v)|µ} > − [ǫ] (2.31)

2 [max][{][h][(][u][)][, h][(][v][)][}][.]



To estimate the sum for µ running over the complement of S, we argue as follows: Since p(X, Y ), q(X, Y )
are coprime polynomials, there exist polynomials A(X, Y ), B(X, Y ), C(X, Y ), D(X, Y ) ∈OS[X, Y ] and
nonzero polynomials r(X), s(Y ) such that


A(X, Y )p(X, Y ) + B(X, Y )q(X, Y ) = r(X)


C(X, Y )p(X, Y ) + D(X, Y )q(X, Y ) = s(Y )


Clearly, for a place µ ∈ S and S-unit point (u, v), we can bound by 1 the quantities |A(u, v)|µ, |B(u, v)|µ,
|C(u, v)|µ, |D(u, v)|µ. Then



µ∈MK \S

 


log [−] max{|p(u, v)|µ, |q(u, v)|µ} ≥



µ∈MK \S

 


log [−] max{|r(u)|µ, |s(v)|µ}.



The last quantity can be bounded, using Proposition 4, by −(ǫ/2) max{h(u), h(v)} on the S-unit points
(u, v) outside a finite union of translates of proper subgroups of G [2] m [.] [This] [inequality,] [combined] [with] [(2.31),]

concludes the proof of Theorem 1.


Proof of Corollary 1. We could derive Corollary 1 both from Theorem 1 and from Proposition 2. We choose
the latter possibility. We always have



h((u − 1)/(v − 1)) = h(u − 1 : v − 1) =



µ∈MK




log max{|u − 1|v, |v − 1|µ}



≤



µ∈MK




log max{1, |u − 1|v, |v − 1|µ} = h(1 : u − 1 : v − 1).



Also, h(1 : u − 1 : v − 1) ≤ h(1 : u : v) + O(1). So in particular



lim sup

(u,v)


We shall prove the non trivial inequality



h((u − 1)/(v − 1))

≤ 1.
h(1 : u : v)



lim inf
(u,v)∈Γ



h((u − 1/(v − 1))

≥ 1,
h(1 : u : v)


16


where now the limit is taken only over the multiplicative independent pairs (u, v) ∈ Γ. This means that
given a positive ǫ, only finitely many such pairs should verify the inequality


h((u − 1)/(v − 1)) < (1 − ǫ)h(1 : u : v).


As we have already remarked,



h((u − 1)/(v − 1)) ≥ h(1 : u − 1 : v − 1) +



µ∈MK




log [−] max{|u − 1|µ, |v − 1|µ}



and by Proposition 2 all but finitely many multiplicative independent pairs (u, v) ∈ Γ satisfy



µ∈MK




log [−] max{|u − 1|µ, |v − 1|µ} ≥−ǫ max{h(u), h(v)} ≥−ǫh(1 : u : v).



Proof of Main Theorem. Let us write f (X, Y ) = p(X, Y )/q(X, Y ) for polynomials p(X, Y ), q(X, Y ) defined
over a number field K. Note that the hypothesis that 1 ∈{T1(X, Y ), . . ., TN (X, Y )} appearing on the Main
Theorem is equivalent to the hypothesis in Theorem 1 that p(X, Y ), q(X, Y ) do not both vanish at (0, 0).
The Main Theorem then follows essentially from Proposition 1 and Theorem 1. We have just to compare
the maximum of the heights of the monomials appearing in the development of p(X, Y ), q(X, Y ) with the
maximum of the heights of u and v. This is the object of Lemma 2.

First of all, note that (the elementary) Lemma 1 immediately implies the result in a stronger form if all
the non constant monomials Ti(X, Y ) vanish on a same one-dimensional subtorus. In fact, in such a case,
the function f (X, Y ) could be written as f (X, Y ) = ϕ(X [a] Y [b] ) for a suitable one-variable rational function
ϕ(T ) ∈ K(T ) and a pair (a, b) ∈ Z [2] ; in that case the proof is exactely the same as in the corresponding
case of the proof of Proposition 1. So we suppose that the set of monomials {T1, . . ., TN } \ {1} satisfies the
hypothesis of Lemma 2.

Fix a positive ǫ. Since h(f (u, v)) = h(p(u, v) : q(u, v)), we have



h(f (u, v)) ≥ max{h(p(u, v)), h(q(u, v))} +



µ∈MK




log [−] max{|p(u, v)|µ, |q(u, v)|µ}; (2.32)



by Proposition 1 the first summand is bounded from below as


max{h(p(u, v)), h(q(u, v))} ≥ (1 − ǫ/2) max{h(T1(u, v)), . . ., h(TN (u, v))} (2.33)


outside a finite union of translates of proper subgroups. From the proof of Theorem 1 (see inequality (2.31)),
the second summand in (2.32) is bounded, outside a finite union of translates of proper subgroups of G [2] m [,] [as]



µ∈MK




ǫ
log [−] max{|p(u, v)|µ, |q(u, v)|µ} > −
4 max{degX p, degY p, degX q, degY q} [max][{][h][(][u][)][, h][(][v][)][}]



so by Lemma 2 we have



µ∈MK




log [−] max{|p(u, v)|µ, |q(u, v)|µ} > − [ǫ] (2.34)

2 [max][{][h][(][T][1][(][u, v][))][, . . ., h][(][T][N] [(][u, v][))][}][.]



Putting together (2.32), (2.33) and (2.34) we obtain that the solutions to (1.4) are contained in a finite union
of proper translates, as wanted. Using this fact and Lemma 2 we obtain (1.5).


References


[1] Y. Bugeaud, P. Corvaja, U. Zannier, An upper bound for the G.C.D. of a [n] - 1 and b [n] - 1, Math. Zeit.

243 (2003), 79-84.


17


[2] Y. Bugeaud, F. Luca, A quantitative upper bound for the greatest prime factor of (ab+1)(ac+1)(bc+1),

to appear in Acta Arith..

[3] C. Fuchs, An upper bound for the G.C.D. of two linear recurring sequences, Math. Slovaca 53 (2003),

21-42.

[4] S. Hernandez, F. Luca, On the largest prime factor of (ab + 1)(ac + 1)(bc + 1), to appear in Bol. Soc.

Mat. Mexicana.


[5] P. Corvaja, U. Zannier, Diophantine equations with power sums and universal Hilbert sets, Indagationes

Math., N.S. 9 (3) (1998), 317-332.


[6] P. Corvaja, U. Zannier, On the greatest prime factor of (ab + 1)(ac + 1). Proceedings American Math.

Soc. 131,6 (2003), 1705-1709.


[7] P. Corvaja, U. Zannier, Finiteness of integral values for the ratio of two linear recurrences, Inv. Math

149 (2002), 431-451.


[8] J.H. Evertse, On sums of S-units and linear recurrences, Compositio Math., 53 (1984), 225-244.


[9] M. Hindry, J.H. Silverman, Diophantine Geometry, Springer-Verlag, 2000.

[10] S. Lang Fundamentals of Diophantine Geometry, Graduate Texts in Mathematics, Springer Verlag.


[11] W.M. Schmidt, Diophantine Approximation, Springer-Verlag LNM 785.

[12] W.M. Schmidt, Diophantine Approximations and Diophantine Equations, Springer-Verlag LNM 1467,

1991.

[13] U. Zannier, Some applications of Diophantine Approximation to Diophantine Equations, Forum Editrice,

Udine (2003).


P. Corvaja U. Zannier
Dip. di Matematica e Informatica Ist. Univ. Arch.   - D.C.A.
Via delle Scienze S. Croce, 191
33100   - Udine (ITALY) 30135 Venezia (ITALY)
corvaja@dimi.uniud.it zannier@iuav.it


18


