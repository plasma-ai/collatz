A LOCAL LIMIT THEOREM FOR RANDOM WALKS

CONDITIONED TO STAY POSITIVE


FRANCESCO CARAVENNA


Abstract. We consider a real random walk Sn = X1 + . . . + Xn attracted (without
centering) to the normal law: this means that for a suitable norming sequence an we
have the weak convergence Sn/an ⇒ ϕ(x)dx, ϕ(x) being the standard normal density. A
local refinement of this convergence is provided by Gnedenko’s and Stone’s Local Limit
Theorems, in the lattice and nonlattice case respectively.

Now let Cn denote the event (S1  - 0, . . ., Sn  - 0) and let Sn [+] [denote] [the] [random]

variable Sn conditioned on Cn: it is known that Sn [+][/a][n] [⇒] [ϕ][+][(][x][)d][x][,] [where] [ϕ][+][(][x][)] [:=]



Now let Cn denote the event (S1 - 0, . . ., Sn - 0) and let Sn [+]



variable Sn conditioned on Cn: it is known that Sn [+][/a][n] [⇒] [ϕ][+][(][x][)d][x][,] [where] [ϕ][+][(][x][)] [:=]

x exp(−x [2] /2)1(x≥0). What we establish in this paper is an equivalent of Gnedenko’s and
Stone’s Local Limit Theorems for this weak convergence. We also consider the particular
case when X1 has an absolutely continuous law: in this case the uniform convergence of
the density of Sn [+][/a][n] [towards] [ϕ][+][(][x][)] [holds] [under] [a] [standard] [additional] [hypothesis,] [in]



the density of Sn [+][/a][n] [towards] [ϕ][+][(][x][)] [holds] [under] [a] [standard] [additional] [hypothesis,] [in]

analogy to the classical case. We finally discuss an application of our main results to the
asymptotic behavior of the joint renewal measure of the ladder variables process. Unlike
the classical proofs of the LLT, we make no use of characteristic functions: our techniques
are rather taken from the so–called Fluctuation Theory for random walks.



1. Introduction and results


1.1. The nonlattice case. Let Sn = X1 + . . . + Xn be a real random walk attracted
(without centering) to the normal law. This means that Xk is an IID sequence of real
{ }
random variables, and for a suitable norming sequence an we have the weak convergence



1
Sn/an ϕ(x) dx, ϕ(x) :=
⇒ √



(1.1)
2π [e][−][x][2][/][2][ .]



This is the case for example when E(X1) = 0 and E(X1 [2][) =:][ σ][2] [∈] [(0][,][ ∞][)] [with] [a][n] [:=][ σ][√][n][,]

by the Central Limit Theorem.



This is the case for example when E(X1) = 0 and E(X1 [2]



We recall that, by the standard theory of stability [10, §IX.8 & §XVII.5], for equation
(1.1) to hold it is necessary and sufficient that E(X1) = 0, that the truncated variance
V (t) := E(X [2] [1] (|X |≤t) [)] [be] [slowly] [varying] [at] [(that] [is] [V][ (][ct][)][/V][ (][t][)] [1] [as] [t] [for]



V (t) := E(X1 [1] (|X1|≤t) [)] [be] [slowly] [varying] [at] [∞] [(that] [is] [V][ (][ct][)][/V][ (][t][)] [→] [1] [as] [t] [→∞] [for]

every c > 0) and that the sequence an satisfy the condition a [2] n [as] [n]

[nV][ (][a][n][)] [.]



every c > 0) and that the sequence an satisfy the condition an [as] [n][ →∞][.]

[∼] [nV][ (][a][n][)]
For the moment we assume that the law of X1 is nonlattice, that is not supported in
(b + cZ) for any b ∈ R, c > 0. Then a local refinement of (1.1) is provided by Stone’s Local
Limit Theorem [16, 17], that in our notations reads as (cf. [2, §8.4])



Sn [x, x + h)
∈

and� h in compact



= h ϕ(x/an) + o(1) (n ), (1.2)
→∞

- sets in R [+] .



an P



uniformly for x ∈ R and h in compact sets in R [+] .



In this paper we consider the asymptotic behavior of the random walk Sn conditioned
{ }
to stay positive. More precisely, let Cn := (S1 - 0, . . ., Sn - 0) and let Sn [+] [denote] [the]



n [denote] [the]



2000 Mathematics Subject Classification. 60G50, 60F05, 60K05.
Key words and phrases. Local Limit Theorem, Random Walks, Renewal Theory, Fluctuation Theory.

1


2 FRANCESCO CARAVENNA


random variable Sn under the conditional probability P( n): if (1.1) holds then one has
                                               - | C
an analogous weak convergence result for Sn [+][/a][n][,] [namely]

Sn [+][/a][n] ϕ [+] (x) := x e [−][x][2][/][2] 1(x≥0) . (1.3)

[⇒] [ϕ][+][(][x][) d][x,]



This is an immediate consequence of the fact [13, 3, 6] that, whenever (1.1) holds, the
whole process S⌊nt⌋/an t∈[0,1] under P( n) converges weakly as n to the standard
{ }        - | C →∞
Brownian meander process {Bt [+][}] t∈[0,1] [,] [and] [ϕ][+][(][x][) d][x] [is] [the] [law] [of] [B] 1 [+][,] [cf.] [[15].]



t [+] t∈[0,1] [,] [and] [ϕ][+][(][x][) d][x] [is] [the] [law] [of] [B] 1 [+]

[}]



1 [,] [cf.] [[15].]



Our main result is an analogue of Stone’s LLT for the weak convergence (1.3).


Theorem 1. If X1 is nonlattice and (1.1) holds, then



Sn [x, x + h)
∈

- and h in



n = h ϕ [+] (x/an) + o(1) (n ), (1.4)
C →∞
�sets in R [+] .
��



an P



uniformly for x ∈ R and h in compact sets in R [+] .



The main difficulty with respect to the classical case is given by the fact that under
the conditional probability P( n) the increments of the walk Xk are no longer inde                          - | C { }
pendent. This is a major point in that the standard proof of Stone’s LLT relies heavily
on characteristic functions methods. As a matter of fact, we make no use of characteristic
functions: our methods are rather of combinatorial nature, and we make an essential use of
the so–called Fluctuation Theory for random walks. The core of our proof consists in expressing the law of Sn under P( n) as a suitable mixture of the laws of Sk 0≤k≤n under
                          - | C { }
the unconditioned measure P, to which Stone’s LLT can be applied. Thus our “Positive
LLT” is in a sense directly derived from Stone’s LLT.


We point out that our methods may in principle be applied to the case when the random
walk is attracted to a generic stable law (the analogue of (1.3) in this case is also provided
by [6]), so that it should be possible to obtain an equivalent of Theorem 1 in this general
setting.



1.2. The lattice case. Let us consider now the lattice case: we assume that X1 is supported in (b + cZ), for the least such c. In this case the local version of (1.1) is given by
Gnedenko’s Local Limit Theorem [2, §8.4], which says that



(bn + cx)/an




+ o(1) (n →∞), (1.5)




an



Sn = bn + cx

 


c [P]



uniformly for x ∈ Z.



= ϕ




We can derive the local version of (1.3) also in this setting.


Theorem 2. If X1 is lattice with span 1 and (1.1) holds, then



an



Sn = bn + cx




+ o(1) (n →∞),




c [P]



(bn + cx)/an



uniformly for x ∈ Z.



n = ϕ [+][�]
C
�� 


The proof is omitted since it can be recovered from the proof of Theorem 1 with only
slight modifications (some steps are even simpler).


LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE 3


1.3. The density case. When the law of X1 is absolutely continuous with respect to
Lebesgue measure and (1.1) holds, one may ask whether the density of Sn/an converges
to ϕ(x) in some pointwise sense. However, it is easy to build examples [11, §46] satisfying
(1.1), such that for every n the density of Sn/an is unbounded in any neighborhood of 0:
therefore without some extra–assumption one cannot hope for convergence to hold at each
point. Nevertheless, if one looks for the uniform convergence of the density, then there is
a simple condition which turns out to be necessary and sufficient.


Assumption 1. The law of X1 is absolutely continuous, and for some k N the density
fk(x) of Sk is essentially bounded: fk(x) L [∞] (R, dx). ∈
∈

It is easy to see that if this assumption holds, then for large n the density fn(x) admits a bounded and continuous version. A proof that Assumption 1 yields the uniform
convergence of the (continuous versions of the) density of Sn/an towards ϕ(x), namely



sup
x∈R



anfn(anx) ϕ(x) 0 (n ),
     - → →∞
�� the other side, the�� necessity of



can be found in [11, §46]. On the other side, the necessity of Assumption 1 for the above
convergence to hold is evident.



We can derive a completely analogous result for Sn [+][.]



Theorem 3. Assume that X1 satisfies Assumption 1, and that (1.1) holds. Then:



n [+] [has] [an] [absolutely] [continuous] [law,] [whose] [density] [f][ +] n



(1) S [+]



(1) Sn [has] [an] [absolutely] [continuous] [law,] [whose] [density] [f][ +] n [(][x][)] [is] [bounded] [and] [contin-]

uous (except at x = 0) for large n;
(2) the (continuous version of the) density of S [+][/a][n] [converges] [uniformly] [to] [ϕ][+][(][x][)][:]



anf +n [(][a][n][x][)][ −] [ϕ][+][(][x][)]

proved�� following



n [+][/a][n] [converges] [uniformly] [to] [ϕ][+][(][x][)][:]



sup
x∈R



→ 0 (n →∞) .
�� closely the proof



This Theorem can be proved following very closely the proof of Theorem 1: in fact
equation (3.1) in Section 3 provides an explicit expression for f [+][(][x][),] [that] [can] [be] [shown]



equation (3.1) in Section 3 provides an explicit expression for fn [(][x][),] [that] [can] [be] [shown]

to converge to ϕ [+] (x) with the very same arguments given in Section 4.



1.4. Asymptotic behavior of the ladder renewal measure. As a by–product of the
Local Limit Theorems described above, we have a result on the asymptotic behavior of
the renewal measure of the ladder variables process. For simplicity we take the arithmetic
setting, assuming that X1 is supported by Z and it is aperiodic, but everything works
similarly in the general lattice and nonlattice cases. The renewal mass function u(n, x) of
the ladder variables process is defined for n ∈ N, x ∈ Z by



= P




n is a ladder epoch, Sn = x




, (1.6)




u(n, x) :=



∞


r=0




P



r=0



Tr = n, Hr = x




where (Tk, Hk) is the (strict, ascending) ladder variables process associated to the ran{ }
dom walk (the definitions are given in Section 2). Generalizing some earlier result of [14],
in [1] it has been shown that, for xn such that xn/an 0,
{ } →



U (xn 1) (n ), (1.7)
   - →∞




1

U (xn 1)
2π n an - ∼ n [1]



Sn = xn




1
u(n, xn)
∼ √2



where U (x) := r

associated to
is carried

[�][∞]



n [P]



where U (x) := r=0 [P][(][H][r] [is] [the] [distribution] [function] [of] [the] [renewal] [measure]

[≤] [x][)]
associated to the ladder heights process (as a matter of fact, the proof of (1.7) given in [1]
is carried out under the assumption that [�] E(X [2][)][ <] [be easily] [extended] [to the]

[, but it can]



is carried out under the assumption that E(X1 [)][ <][ ∞][, but it can] [be easily] [extended] [to the]

general case).


4 FRANCESCO CARAVENNA


With the methods of the present paper we are able to show that the same relation is
valid for x = O(an), with no further restriction on X1 other than the validity of (1.1).


Theorem 4. Let X1 be arithmetic with span 1 and such that equation (1.1) holds. Then
for x ∈ Z



1 + o(1) (n →∞), (1.8)

0� . 


u(n, x) = [1]



Sn = x
�for every



n [P]



U (x − 1)

- fixed ε >



uniformly for x/an [ε, 1/ε], for every fixed ε > 0.
∈



The proof of this theorem is a direct consequence of Theorem 2: the details are worked
out in Section 2.5.

Notice that in the r.h.s. of (1.8) we could as well write U (x) instead of U (x − 1), since
x →∞ as n →∞. Also observe that putting together equation (1.7) with Theorem 4 one
has the stronger result that equation (1.8) holds uniformly for x/an [0, K], for every
∈
fixed K - 0.

We point out that Theorem 4 has been obtained also in [4], where the authors study
random walks conditioned to stay positive in a different sense.



1.5. Outline of the paper. The exposition is organized as follows: in Section 2 we recall
some basic facts on Fluctuation Theory and stable laws, and we set the relative notation;
we also give the proof of Theorem 4. The rest of the paper is devoted to the proof of
Theorem 1, which has been split in two parts. The first one, in Section 3, contains the
core of the proof: using Fluctuation Theory we obtain an alternative expression for the
law of Sn [+][,] [see] [equation] [(3.1),] [and] [we] [prove] [a] [crucial] [weak] [convergence] [result] [connected]

to the renewal measure of the ladder variables process. Then in Section 4 we apply these
preliminary results, together with Stone’s LLT, to complete the proof. Finally, some minor
points have been deferred to the appendix.


2. Fluctuation Theory and some applications


In this section we are going to recall some basic facts about Fluctuation Theory for
random walks, especially in connection with the theory of stable laws, and to derive some
preliminary results. Standard references on the subject are [10] and [2].



2.1. Regular variation. A positive sequence dn is said to be regularly varying of index
α ∈ R (we denote this by dn ∈ Rα) if dn ∼ Ln n [α] as n →∞, where Ln is slowly varying
at in that L⌊tn⌋/Ln 1 as n, for every t - 0. If dn Rα with α = 0, up to
∞ → →∞ ∈
asymptotic equivalence we can (and will) always assume [2, Th.1.5.3] that dn = d(n), with
d(·) a continuous, strictly monotone function, whose inverse will be denoted by d [−][1] (·).
Observe that if dn Rα then d [−][1] (n) R1/α and 1/dn R−α.
∈ ∈ ∈

Let us recall two basic facts on regularly varying sequences that will be used a number
of times in the sequel. The first one is a uniform convergence property [2, Th.1.2.1]: if
dn Rα, then
∈

[α]



n α

d⌊tn⌋ = t [α] dn 1 + o(1) (n ), (2.1)

→∞
uniformly for t [ε, 1/ε], for every fixed ε - 0. The second basic fact [2, Prop.1.5.8] is
∈      -      that if dn Rα with α > 1, then
∈    


d⌊tn⌋ = t [α] dn



n


k=1




k=1



dk
∼ α [nd][n]



(n ) . (2.2)
α + 1 →∞


LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE 5


2.2. Ladder variables and stability. The first (strict ascending) ladder epoch T1 of a
random walk Sn = X1 + . . . + Xn is the first time the random walk enters the positive half
line, and the corresponding ladder height H1 is the position of the walk at that time:

T1 := inf{n > 0 : Sn            - 0} H1 := ST1 .

Iterating these definitions one gets the following ladder variables: more precisely, for k - 1
one defines inductively

Tk := inf{n > Tk−1 : Sn          - Hk−1} Hk := STk,

and for convenience we put (T0, H0) := (0, 0). The weak ascending ladder variables are
defined in a similar way, just replacing - by in the relations (Sn - 0) and (Sn - Hk−1)
≥
above. In the following we will rather consider the weak descending ladder variables
(T k, H k), which are by definition the weak ascending ladder variables of the walk Sn .
{− }
Observe that, by the strong Markov property, both (Tk, Hk) k and (T k, H k) k are bidimensional renewal processes, that is random walks {on R [2] with} step {law supported} in the
first quadrant.

It is known that X1 is in the domain of attraction (without centering) of a stable law if
and only if (T1, H1) lies in a bivariate domain of attraction, cf. [12, 7, 8]. This fact will play
a fundamental role in our derivation: let us specialize it to our setting. By hypothesis X1
is attracted to the normal law, that is Sn/an ϕ(x) dx, so that by the standard theory
⇒
of stability an R1/2. We define two sequences bn, cn by
∈



bn cn := a(bn), (2.3)



log [n]
√2 [=]



∞


m=1




m=1



ρm



m bn

m [e][−] [m]



where ρm := P(Sm - 0): then bn R2, cn R1 and we have the weak convergence
∈ ∈



e [−][1][/][2][x]
= √2π x [3]




Tn
bn




, [H][n]



cn



⇒ Z, P




Z ∈ (dx, dy)





[δ][1][(d][y][)][,] (2.4)
2π x [3][/][2][ 1][(][x][≥][0)][ d][x][ ·]



where δ1(dy) denotes the Dirac measure at y = 1.



Thus the first ladder epoch T1 is attracted to the positive stable law of index 1/2, as
for the simple random walk case:



e [−][1][/][2][x]
= √2π x [3]




Tn

bn



Y ∈ dx




⇒ Y, P



2π x [3][/][2][ 1][(][x][≥][0)][ d][x,]



while for Hk one has a generalized law of large numbers, with norming sequence cn:
{ }
Hn/cn 1 (that is H1 is relatively stable, cf. [2, 8.8]).
⇒ §

We stress that we choose the sequence an to be increasing, and by (2.3) bn and cn
are increasing too. We also recall that the norming sequence bn is sharply linked to the
probability tail of the random variable T1, by the relation



T1 - bn

and�



∼




2
π




P



1
n [.] (2.5)



In fact, this condition is necessary and sufficient in order that a sequence bn be such that
Tn/bn Y, cf. [10, XIII.6].
⇒ §

Remark 1. It has already been noticed that when the step X1 has finite (nonzero) variance
and zero mean,



X1




= 0 E




X1 [2]




1 [2] =: σ [2] (0, ),
∈ ∞

 


E


6 FRANCESCO CARAVENNA


by the Central Limit Theorem one can take an = σ [√] n in order that equation (1.1) holds.
In other words, X1 is in the normal domain of attraction of the normal law. In this case
the first ladder height H1 is integrable [5] and the behavior of the tail of T1 is given by




[H][1][)] 1

2π √n (n →∞),



P



T1 - n




∼ [2] σ [ E] √ [(][H] 2π [1][)]




σ



√



cf. [10, Th.1 in XII.7 & Th.1 in XVIII.5]. This means that also T1 and H1 belong to the
§ §
normal domain of attraction of their respective limit law, and one can take



bn = [E][(][H][1][)][2] n [2] cn = E(H1) n

σ [2]



in order that (2.4) holds (we have used the law of large numbers for H1 and relation (2.5)
for T1).



2.3. An asymptotic result. As an application of the results exposed so far, we derive
the asymptotic behavior of P( n) as n, which will be needed in the sequel. The
C →∞
connection with Fluctuation Theory is given by the fact that



T 1 - n




.




n :=
C



S1 - 0, . . ., Sn - 0

- for T1, the fact



=




In analogy to what we have seen for T1, the fact that the random walk is attracted to the
normal law implies that T 1 lies in the domain of attraction of the positive stable law of
index 1/2. Therefore P( n) R−1/2, and denoting by ψ(t) := E(exp( tT 1)) the Laplace
C ∈           transform of T 1, by standard Tauberian theorems [10, Ex.(c) in §XIII.5] we have that



1
P( n)
C ∼ √π



1 − ψ(1/n) (n →∞) .

- 


Now, for ψ(t) we have the following explicit expression [10, Th.1 in §XII.7]:



∞


m=1




m=1



ρm

m [e][−][mt][,]



ρm




- log(1 − ψ(t)) =



∞


m=1




m=1



ρm m [e][−][mt] [=] [−] [log(1][ −] [e][−][t][)][ −]



where ρm := P(Sm 0). A look to (2.3) then yields the desired asymptotic behavior:
≤



1 b [−][1] (n)

2π n



1
P( n)
C ∼ √



(n ) . (2.6)
n →∞



2.4. Two combinatorial identities. The power of Fluctuation Theory for the study
of random walks is linked to some fundamental identities. The most famous one is the
so-called Duality Lemma [10, §XII] which can be expressed as



n, Sn dx
C ∈

disjoint�



, (2.7)

- k≥0(Tk = n), and



P



n is a ladder epoch, Sn dx
∈

- epoch) we mean of course



= P

- the



where by (n is a ladder epoch) we mean of course the disjoint union k≥0(Tk = n), and
∪
by P(A, Z ∈ dx) we denote the finite measure B �→ P(A, Z ∈ B). A second important
identity, recently discovered by Alili and Doney [1], will play a fundamental role for us:



. (2.8)

- nature, in the



Hk−1 < Sn Hk, Sn dx
≤ ∈

- are of purely



P



Tk = n, Hk dx
∈

- both the



= [k]

n




n [P]



We point out that both the above identities are of purely combinatorial nature, in the
sense that they can be proved by relating the events on the two sides with suitable one to
one, measure preserving transformations on the sample paths space.


LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE 7



2.5. Proof of Theorem 4. We recall that by hypothesis ε is a fixed positive number.
We start from the definition (1.6) of u(n, x): applying the Duality Lemma (2.7) we get



Sn = x




n . (2.9)
C
�� 


= P




n
C




P




u(n, x) = P



Observe that



n, Sn = x
C




inf inf
z∈[ε,1/ε] [ϕ][+][(][z][)][ >][ 0] z∈[ε,1/ε] [ϕ][(][z][)][ >][ 0][,]



which implies that both Theorem 2 and Gnedenko’s LLT (1.5) hold also in a ratio sense,
namely



Sn = x




n = [1]
C an
�� x - = [1]



= [1]

an




1 + o(1) (n →∞)

- 


P



an



ϕ [+] (x/an)



Sn = x




2π z ϕ(z) for z - 0, it follows that



P



an



ϕ (x/an)



1 + o(1) (n →∞),

- 


uniformly for x/an [ε, 1/ε]. Since ϕ [+] (z) =
∈



√



2π [x]
an



P



Sn = x




n =
C

1/ε�].

��



√



1 + o(1) (n →∞), (2.10)
�� 


Sn = x




P



uniformly for x/an [ε, 1/ε].
∈



The asymptotic behavior of P( n) is given by (2.6), and comparing equation (1.8) with
C
(2.10) and (2.9) we are left with proving that



U (x) = x [b][−][1][(][n][)]

a(n)



1 + o(1) (n →∞),

 - 


uniformly for x/an [ε, 1/ε]. We recall that U (x) is the distribution function of the
∈
renewal measure associated to the ladder height process Hk, which is relatively stable,
{ }
since Hn/cn 1 as n . Then Theorem 8.8.1 in [2] gives that U (x) c [−][1] (x) as
⇒ →∞ ∼
x →∞, hence it rests to show that



x
c [−][1] (x)



b [−][1] (n)



1 (n ),
a(n) → →∞



uniformly for x/an [ε, 1/ε], or equivalently, setting x = z an, that
∈



z b [−][1] (n)
(n ),
c [−][1] (z a(n)) [→] [1] →∞



uniformly for z [ε, 1/ε]. However, as c [−][1] ( ) R1, by (2.1) we have that
∈      - ∈



c [−][1] (z a(n)) ∼ z c [−][1] (a(n)) (n →∞),



uniformlyby the definitionfor z ∈(2.3)[ε, 1/εof],candn. the proof is completed observing that c [−][1] (a(n)) = b [−][1] (n□),



3. Proof of Theorem 1: first part


3.1. A fundamental expression. We are going to use Fluctuation Theory to express
the law of Sn [+] [in] [a] [more] [useful] [way.] [For] [x >][ 0] [and] [n >][ 1] [we] [have]



n, Sn dx
C ∈

∞




n is a ladder epoch, Sn dx
∈

∞

- (2.8)



r P







n P



∞


r=1




,




(2.8)
=




∞


r=1




=



n P



(2.7)
= n P




Hr−1 < x Hr, Sn dx
≤ ∈

 


r=1



Tr = n, Sn dx
∈




r=1


8 FRANCESCO CARAVENNA


where we have used both the combinatorial identities (2.7), (2.8). With a simple manipulation we get



=




∞


r=1




Hr−1 < x Hr, Sn dx
≤ ∈




∞


k=0




∞


r=1




r P



P



Hr−1 < x Hr, Sn dx
≤ ∈




r=1



r−1


k=0




k=0







=




∞


k=0




=



,




P



P



Hk < x, Sn dx
∈




Hr−1 < x Hr, Sn dx
≤ ∈




k=0



k=0



r=k+1



∞


=k




and using the Markov property



n−1


m=0




P




Sn−m dx z
∈   



.




P



Hk < x, Sn dx
∈




=

 


P



Tk = m, Hk dz
∈




m=0








[0,x)



In conclusion we obtain the following relation (which is essentially the same as equation (10) in [1]):




[0,anx)








P



Sn/an dx
∈

- 1



n
C

n

�� 


P



Tk = m, Hk dz
∈




S⌊n(1−α)⌋
an




Sn−m andx z
∈   



, (3.1)




∞

- k=0

 






1
=
nP( n)
C

b [−][1] (n)
=
nP( n)
C



n−1


m=0




P



m=0




 







dµn(α, β) P



∈ dx − β




[0,1)×[0,x)



where µn is the finite measure on [0, 1) [0, ) defined by
× ∞



, (3.2)




1
µn(A) :=
b [−][1] (n)



∞


k=0




k=0



P



an



∈ A




Tk
n [, H] an [k]
��



for n N and for any Borel set A [0, 1) [0, ). Notice that µn is nothing but a suitable
∈ ⊆ × ∞
rescaling of the renewal measure associated to the ladder variables process. Also observe
that the sum defining µn can be stopped at k = n 1, since by definition Tk k for
                      - ≥
every k; hence µn is indeed a finite measure.

Before proceeding, we would like to stress the importance of equation (3.1), which is
in a sense the core of our proof. The reason is that in the r.h.s. the conditioning on n
C
has disappeared: we are left with a mixture, governed by the measure µn, of the laws of
S⌊n(1−α)⌋ α∈[0,1) without conditioning, and the asymptotic behavior of these laws can be
{ }
controlled with Stone’s Local Limit Theorem (1.2) (if we exclude the values of α close
to 1).

In the following subsection we study the asymptotic behavior of the sequence of measures
µn, and in the next section we put together these preliminary results to conclude the
{ }
proof of Theorem 1.



3.2. A weak convergence result. We are going to show that as n →∞ the sequence
of measure µn converges weakly to the finite measure µ defined by
{ }



µ(A) :=







A



β
dα dβ √2




[e][−][β][2][/][2][α][,] (3.3)
2π α [3][/][2]



for any Borel set A ⊆ [0, 1)× [0, ∞) (it is easy to check that µ is really a finite measure, see
below). Since we are not dealing with probability measures, we must be most precise: we
mean weak convergence with respect to the class Cb of bounded and continuous functions


LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE 9



on R [2] : µn µ iff h dµn h dµ for every h Cb. If we introduce the distribution
⇒ → ∈

functions Fn, F of the measures µn, µ:

         -          


F (a, b) := µ

equivalent� to



on R [2] : µn µ iff
⇒



h dµn
→

the measures





[0, a] × [0, b]

 - that Fn(



,




Fn(a, b) := µn




[0, a] × [0, b]
�n is



then proving that µn µ as n is equivalent to showing that Fn(a, b) F (a, b) for
⇒ →∞ →
every (a, b) [0, 1] [0, ] (notice that is included, because the total mass of µn is not
∈ × ∞ ∞
fixed).



Proposition 5. The sequence of measures µn converges weakly to the measure µ.
{ }

Proof. We start checking the convergence of the total mass:



Tk n
≤




1
=:
b [−][1] (n) [G][(][n][)][,]




1
Fn(1, ) =
∞ b [−][1] (n)



∞


k=0




P



where G(n) is the distribution function of the renewal measure associated to the ladder
epochs process Tk . There is a sharp link between the asymptotic behavior as n of
{ } →∞
G(n) and that of P(T1 - n), given by [10, Lem. in XIV.3]:
§



G(n)
∼ π [2]



π



1
(n ) . (3.4)
P(T1 - n) →∞



Since from relation (2.5) we have that



T1 - n




∼




2
π




P



1
(n ),
b [−][1] (n) →∞



it follows that Fn(1, ) 2/π as n . On the other hand, the check that F (1, ) =
∞ → →∞ ∞

2/π is immediate:

      
1 ∞ 1

- 1 1 [2] 1 2

[1]



it follows that Fn(1, )
∞ →



1
F (1, ∞) = √



∞


0




1
0 dβ β e [−][β][2][/][2][α] = √2



2
π [.]




2π



1


0




1
dα
0 α [3][/][2]



2π



1


0




dα [1] =
0 √α



Since the total mass converges, we claim that it suffices to show that



(a1, a2] (b1, b2]
×

- convergence



(3.5)

- be proved. The



lim inf

n→∞ [µ][n]



lim inf



(a1, a2] (b1, b2]
×
�< b < b <,



≥ µ
�and



for all 0 < a1 < a2 < 1, 0 < b1 < b2 <, and weak convergence will be proved. The
∞
(simple) proof of this claim can be found in Appendix A.



Directly from the definition of µn we have



(b1, b2] .
∈

   


∞


k=0




µn



(a1, a2] (b1, b2]
×




1
=
b [−][1] (n)




P



an



k=0



Tk

[H][k]
n an

- [∈] [(][a][1][, a][2][]][,]



We simply restrict the sum to the set of k such that k/b [−][1] (n) ∈ (b1 + ε, b2 − ε], ε being a
small fixed positive number, getting



s∈ b [−][1] Z(n)� [∩][(][b][1][+][ε,b][2][−][ε][]]



µn



1

(a1, a2] (b1, b2]
× ≥ b [−][1] (n)

- 


ξn(s), (3.6)



where



T⌊sb−1(n)⌋

ξn(s) := P (a1, a2], [H][⌊][sb][−][1][(][n][)][⌋]

n ∈ an

   


(b1, b2] .
∈

   

10 FRANCESCO CARAVENNA



By the definition (2.3) of cn, we have that an = c(b [−][1] (n)): then, using the weak convergence
(2.4) and the uniform convergence property of regularly varying sequences (2.1), it is not
difficult to check that



Y ∈




a1
s [2][, a] s [2][2]




ξn(s) P
→



s [2]



=: ξ(s) (n →∞),
��



uniformly for s ∈ (b1 + ε, b2 − ε].



Observe that the term in the r.h.s. of (3.6) is a Riemann sum of the function ξn(s)
over the bounded interval (b1 + ε, b2 − ε]. Since the sequence of functions {ξn(s)} is clearly
equibounded and converges uniformly to ξ(s), it is immediate to check that the r.h.s.
of (3.6) does converge to the integral of ξ(s) over (b1 + ε, b2 − ε]. Therefore



a1
s [2][, a] s [2][2]





[−][1][/][2][z] b2−ε

[=]
2π z [3][/][2] b1+ε

     


b2−ε


b1+ε




Y ∈




s [2]



lim inf

n→∞ [µ][n]



lim inf



(a1, a2] (b1, b2]
×
�b2−ε a2/s2



ds P



��



a2/s2


a1/s [2]




≥




b1+ε



,




2π t [3][/][2]



a2


a1




dt [s e][−][s][2][/][2][t]



=



b2−ε


b1+ε




ds



a2/s e [−][1][/][2][z]

a1/s [2] [d][z] √2π z [3]



ds



√



a1



b1+ε



(a1, a2] × (b1 + ε, b2 − ε]

- (3.5) follows.



b1+ε



= µ



and letting ε → 0 relation (3.5) follows. 


4. Proof of Theorem 1: second part



4.1. General strategy. Now we are ready to put together the results obtained in the last
section. We start by rephrasing relation (1.4), which is our final goal, in terms of Sn/an,
a form that is more convenient for our purposes: we have to prove that



P Sn/an x + Ih
∈

  
+ h).

���



= 0, (4.1)
��� 


K - 0 lim sup an
∀ n→∞



sup
x∈R [+], h≤K/an




where Ih := [0, h), and x + Ih := [x, x + h).



n h ϕ [+] (x)
C �� 


Altough the idea behind the proof is quite simple, our arguments depend on an approximation parameter ε and there are a number of somewhat technical points. In order to
keep the exposition as transparent as possible, it is convenient to introduce the following
notation: given two real functions f (n, x, h, ε) and g(n, x, h, ε) of the variables n ∈ N,
x ∈ R [+], h ∈ R [+] and ε ∈ (0, 1), we say that f ∼ [⋆] g if and only if



f (n, x, h, ε) − g(n, x, h, ε) = 0 .

           �� ��



∀K - 0 lim supε→0



lim sup an

n→∞



sup
x∈R [+], h≤K/an




With this terminology we can reformulate (4.1) as



Sn/an x + Ih
∈
�expression of



n ⋆ h ϕ+(x) . (4.2)
C ∼

l.h.s.� of (4.2), we resort to equation (3.1):

��



P



To obtain a more explicit expression of the l.h.s. of (4.2), we resort to equation (3.1):
with an easy integration we get



dµn(α, β) G [x,h] n
1 [x][+][h]

[and] [�]

[ [0][, b][),]







b [−][1] (n)
n =
C nP( n)
C

notation�� - D [b] [:= [0]



a [:= [0][, a][)][ ×][ [0][, b][),] [and]



. (4.4)




P



Sn/an x + Ih
∈




D [x][+][h]



n [(][α, β][)][,] (4.3)



where we have introduced the notation D [b]



S⌊n(1−α)⌋
an




∩ [0, ∞)




G� [x,h] n [(][α, β][)] [:=] [P]



∈



(x β) + Ih
  


LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE 11


In order to determine the asymptotic behavior of the r.h.s. of (4.3), we recall that:




- from (2.6) we have
b [−][1] (n)
nP( n)
C [→]



√2π ;



from Proposition 5 we have that µn µ;

- ⇒

- from Stone’s LLT (1.2) it follows that, for large n, G [x,h] n [(][α, β][)] [is] [close] [to]

1 x β
(α, β) := h ϕ             -,

[�]

G [x,h] √ √



x − β
√1 α

- 


1
G [x,h] (α, β) := h √1 − α ϕ



, (4.5)




where we have used that an(1−α) 1 α an as n, by (2.1).
∼ [√]            - →∞
In fact, the rest of this section is devoted to showing that



D1 [x] dµ(α, β) G [x,h] (α, β) . (4.6)



1 [x] dµ(α, β) G [x,h] (α, β) . (4.6)



√



2π

 


Sn/an x + Ih
∈




⋆
n
C ∼
�� �this



P



It may not be a priori obvious whether this coincides with our goal (4.2), that is whether



. (4.7)




1
1 [x] dµ(α, β) √1 α ϕ
      


ϕ [+] (x) =



√



2π

 


D [x]



x − β
√1 α

- 


Indeed this relation holds true: in fact (4.6) implies the weak convergence of Sn/an under
P( n) towards a limiting law with the r.h.s. of (4.7) as density, and we already know
   - | C
from (1.3) that Sn/an under P( n) converges weakly to ϕ [+] (x) dx. Anyway, a more
                            - | C
direct verification of (4.7) is also given in Appendix B.



Thus we are left with proving (4.6), or equivalently







dµn(α, β) G [x,h] n
1 [x][+][h]

relation, [�]







D1 [x] dµ(α, β) G [x,h] (α, β) .



1 [x] dµ(α, β) G [x,h] (α, β) .



D [x][+][h]




[x,h] n [(][α, β][)] ∼⋆



Since ∼ [⋆] is an equivalence relation, this will be done through a sequence of intermediate
equivalences:


⋆ ⋆ ⋆ ⋆

dµn G [x,h] n . . . . . . . . . dµ,

D1 [x][+][h] ∼ ∼ ∼ ∼ D1 [x] G [x,h]

       -        
and for ease of exposition the proof has been accordingly split in four steps. The idea is

[�]

quite simple: we first restrict the domain from D [x][+][h] to D [x] [(steps] [1–2),] [then] [we] [will] [be]







D [x]



1 [x] dµ G [x,h],



dµn G [x,h] n
1 [x][+][h]

the

[�]



⋆ ⋆ ⋆ ⋆
∼ . . . ∼ . . . ∼ . . . ∼



1 [x][+][h] to D1 [x]



D [x][+][h]



n



quite simple: we first restrict the domain from D1 to D1−ε [(steps] [1–2),] [then] [we] [will] [be]

able to apply Stone’s LLT and Proposition 5 to pass from (G [x,h] n [, µ] n [)] [to] [(][G][x,h][, µ][)] [(step] [3),]

and finally we come back to the domain D1 [x] [(step] [4).]

Before proceeding, we define a slight variant G [x,h] of G [x,h][�][:]



able to apply Stone’s LLT and Proposition 5 to pass from (G [x,h] n [, µ] n [)] [to] [(][G][x,h][, µ][)] [(step] [3),]

and finally we come back to the domain D [x] [(step] [4).]



1 [(step] [4).]



Before proceeding, we define a slight variant G [x,h] n



n [:]



G [x,h]



S⌊n(1−α)⌋
an




(4.8)




n [(][α, β][)] [:=] [P]




[x,h] n of G [x,h] n


(x β

[�]

∈ 


(x β) + Ih
∈ 


(notice that we have simply removed the set [0, ∞), see (4.4)) and we establish a preliminary lemma.


Lemma 6. For every K - 0 there exists a positive constant C = C(K) such that



C

G [x,h] n [(][α, β][)][ ≤]

a⌊(1−α)n⌋



∀n ∈ N, ∀x, β ∈ R, ∀α ∈ [0, 1), ∀h ≤ K/an,



and the same relation holds also for G [�][x,h] n [(][α, β][)][.]


12 FRANCESCO CARAVENNA



Proof. Since by definition G [x,h] n

However, this is a simple
of Sn/an as [�]




[x,h] n [(][α, β][)][ ≤] [G] n [x,h]




[x,h] n [(][α, β][), it suffices to prove the relation for][ G] n [x,h]



Proof. Since by definition Gn [(][α, β][)][ ≤] [G] n [(][α, β][), it suffices to prove the relation for][ G] n [.]

However, this is a simple consequence of Stone’s LLT (1.2), that we can rewrite in terms
of Sn/an as [�]



P Sl/al y + Ih′
∈
��� - [�]



= 0 . (4.9)

 ��� x∈R ϕ(x) <,



∀K - 0 lim supl→∞



al



sup
y∈R, h [′] ≤K/al





- h [′] ϕ(y)



In fact from this relation, using the triangle inequality and the fact that supx∈R ϕ(x) <,
it follows easily that for every K - 0 | | ∞



Sl/al y + Ih′
∈

constant� C = C(K [�]



al P



≤ C ∀l ∈ N, ∀y ∈ R, ∀h [′] ≤ K/al, (4.10)



for some positive constant C = C(K). Now it suffices to observe that G [x,h] n



for some positive constant C = C(K). Now it suffices to observe that Gn can be written

as



G [x,h]



S⌊n(1−α)⌋
a⌊n(1−α)⌋




, (4.11)




n [(][α, β][)] [=] [P]



an
∈ a⌊n(1−α)⌋



(x β) + I h an
 - a⌊n(1−α)⌋



so that we can apply (4.10) with l = ⌊n(1 − α)⌋ and analogous substitutions. 
4.2. First step. In the first intermediate equivalence we pass from the domain D1 [x][+][h] to
D [x][+][h][,] [that] [is] [we] [are] [going] [to] [show] [that]



1−ε [,] [that] [is] [we] [are] [going] [to] [show] [that]


dµn Gn

D1 [x][+][h]

          


dµn G [x,h] n
1 [x] - [+] ε [h]

[�]







D [x][+] ε [h]



dµn G [x,h] n
1 [x][+][h]

for every K

[�]



⋆
∼



n .



D [x][+][h]



n



This means by definition that for every K - 0



lim sup

ε→0



lim sup

n→∞



Rn [ε] [= 0][,] (4.12)



R [ε]



n [ε] [:= sup] {x∈R [+], h≤K/an} [r] n [ε]



where R [ε]



n [(][x, h][)] [and]



rn [ε] [(][x, h][) :=][ a][n]








[1−ε,1)×[0,x+h)



dµn(α, β) G [x,h] n

of integration, [�]



n [(][α, β][)][ .]



Applying Lemma 6 and enlarging the domain of integration, we get



n−1


(1−




1

 - an−m




Rn [ε]

[≤] [C][ a][n]


= C an








[1−ε,1)×[0,∞)



1
dµn(α, β)
a⌊(1−α)n⌋



∞


k=0




Tk = m

 


n−1


(1−




P



(4.13)



m=⌊(1−ε)n⌋



1
b [−][1] (n)




an
= C
b [−][1] (n)



m=⌊(1−ε)n⌋



,



u(m)
an−m



where in the second line we have applied the definition (3.2) of µn, and in the third line
we have introduced u(m) := k=0 [P][(][T][k] [=][ m][),] [which] [is] [the] [mass] [function] [of] [the] [renewal]

measure associated to the ladder epochs process Tk . In the proof of Proposition 5 we have
{ }
encountered the asymptotic [�] behavior [∞] of the distribution function G(n) := m=1 [u][(][m][),]

[n]



we have introduced u(m) := k=0 [P][(][T][k] [=][ m][),] [which] [is] [the] [mass] [function] [of] [the] [renewal]

measure associated to the ladder epochs process Tk . In the proof of Proposition 5 we have
{ }
encountered the asymptotic [�] behavior of the distribution function G(n) := m=1 [u][(][m][),]

see (3.4). The corresponding local asymptotic behavior for u(m) follows since the sequence
u(m) is decreasing in m (this is a simple consequence of the Duality Lemma (2.7), see

[�][n]



encountered the asymptotic behavior of the distribution function G(n) := m=1 [u][(][m][),]

see (3.4). The corresponding local asymptotic behavior for u(m) follows since the sequence
u(m) is decreasing in m (this is a simple consequence of the Duality Lemma (2.7), see

[�]

also [9, Th.4]): hence



u(m)
∼ π [1]



1 1
mP(T1 - m) √

[∼]



b [−][1] (m)
2π m



(m ),
m →∞


LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE 13


having used (2.5). It follows that u(m) ≤ C1 b [−][1] (m)/m for every m, for some positive
constant C1. Recalling that b [−][1] ( ) is increasing, from (4.13) we get

                          


ε an
1 ε a⌊εn⌋
 


Rn [ε]

[≤] [C][ C][1]


CC1
≤



n−1

an
b [−][1] (n)

m=⌊(1−ε)n⌋

  


an
⌊(1 − ε)n⌋



b [−][1] (m)
m an−m


CC1C2
≤



⌊εn⌋


k=1




1
ak



,



for some positive constant C2: in the last inequality we have used (2.2), since an R1/2.
∈
Now from (2.1) we have that an/a⌊εn⌋ 1/ [√] ε as n, hence
→ →∞



lim sup Rn [ε]

n→∞



lim sup



n

[≤] [C]



√ε
1 ε [,]
 


with C := CC1C2, and (4.12) follows.



4.3. Second step. Now we show that we can restrict the domain from D1 [x] - [+] ε [h] [to] [D] 1 [x] −ε [:]


⋆

dµn G [x,h] n dµn G [x,h] n = dµn G [x,h] n,

D1 [x]         - [+] ε [h] ∼ D1 [x] −ε D1 [x] −ε

       -        -        


dµn G [x,h] n
1 [x] −ε

the fact [�] that







D [x]



dµn G [x,h] n
1 [x] - [+] ε [h]

simply follows [�]



⋆
∼







D [x]



dµn G [x,h] n
1 [x] −ε



D [x][+] ε [h]



n



n,



n =



where the equality simply follows from the fact that by definition (see (4.4) and (4.8))



G [x,h] n [(][α, β][) =][ G] n [x,h]


every K - 0




n [(][α, β][)] for β ≤ x .



We have to show that for every K - 0



lim sup

ε→0



lim sup



lim sup Q [ε]

n→∞



n [= 0][,] (4.14)



where Q [ε]




[ε] n [:= sup] {x∈R [+], h≤K/an} [q] n [ε]



n [(][x, h][)] [and]



dµn(α, β) G [x,h] n

increasing we [�]



qn [ε] [(][x, h][) :=][ a][n]



q [ε]








[0,1−ε)×[x,x+h)



n [(][α, β][)][ .]



From Lemma 6 and from the fact that an is increasing we easily get



an

qn [ε] [(][x, h][)][ ≤] [C]

a⌊εn⌋




[0, 1 − ε) × [x, x + h)




µn



.




As an R1/2, we have an/a⌊εn⌋ 1/ [√] ε as n by (2.1), hence for fixed ε > 0 we can
∈ → →∞
find a positive constant C1 = C1(ε) such that for all n N
∈



q [ε]



n [(][x, h][)][ ≤] [C][ C][1] [µ][n]




[0, 1 − ε) × [x, x + h)

- estimated:



.




However the term in the r.h.s. can be easily estimated: using the definition (3.2) of µn, for
h K/an we get
≤



1
≤ b [−][1] (n) z [sup] ∈R




∞


k=0




µn




[0, 1 − ε) × [x, x + h)




P



k=0



Tk < (1 ε)n, Hk [anx, anx + anh)
    - ∈




1
=
b [−][1] (n)








1
≤ b [−][1] (n)



∞


k=0




k=0




[z, z + K)




,




P



z [sup] ∈R [+][ U]



Hk [anx, anx + K)
∈



14 FRANCESCO CARAVENNA



where U (dx) := k

process Hk, that
{ }

[�][∞]



K - 0 sup
∀ z∈R [+][ U]




[z, z + K)




where U (dx) := k=0 [P][(][H][k] [to the ladder heights]

[∈] [d][x][) is the renewal measure associated]
process Hk, that we have already encountered in the proof of Theorem 4. Notice that
{ }



=: C2 <,
∞




which holds whenever Hk is a transient random walk, cf. [10, Th.1 in VI.10]. Thus for
{ } §
every fixed ε > 0



Q [ε] n [=] sup

x∈R [+], h≤K/an



qn [ε] [(][x, h][)] [≤] [C][C][1][C][2]



q [ε]



1
(n ),
b [−][1] (n) [→] [0] →∞



and (4.14) follows.



4.4. Third step. This is the central step: we prove that


⋆

dµn G [x,h] n dµ

D1 [x] −ε ∼ D1 [x] −ε

           -            






D [x]



1 [x] −ε dµ G [x,h],



dµn G [x,h] n
1 [x] −ε



⋆
∼



D [x]



n



that is for every K - 0



= 0 . (4.15)
�����







D1 [x] −ε dµ G [x,h]



lim sup

ε→0



lim sup sup

n→∞ x∈R [+], h≤K/an



an

�����







D [x]



dµn G [x,h] n
1 [x] −ε



n

 


By the triangle inequality



dµn
1 [x] −ε G [x,h] 


an
≤



�����







D [x]



1 [x] −ε dµ G [x,h]



an



�����







D [x]



dµn G [x,h] n
1 [x] −ε



n

 


(4.16)


(4.17)



�����















D [x]



dµn
1 [x] −ε



,
�����



D [x]



1 [x] −ε dµ G [x,h]



Gx,hn + an

the�� two−Gterms [x,h][��] in



D [x]



and we study separately the two terms in the r.h.s. above.



First term. With a rough estimate we have



an
1 [∞] −ε



an







D [x]



dµn
1 [x] −ε



D1 [∞]

 


,




≤



sup
n∈N




Gx,hn
�� −G [x,h][��]



µn



1 [∞]

 - [��]



sup
(α,β)∈D [∞]



Gx,hn [(][α, β][)][ −G][x,h][(][α, β][)]
��� µn(D1 [∞][)] [µ][(][D] 1 [∞]



and notice the prefactor in the r.h.s. is bounded since µn(D1 [∞]



and notice the prefactor in the r.h.s. is bounded since µn(D1 [∞][)][ →] [µ][(][D] 1 [∞][). For] [the remain-]

ing term, we use the triangle inequality and the definition (4.5) of G [x,h], getting



���



an



Gx,hn [(][α, β][)][ −G][x,h][(][α, β][)]


an

��� a⌊



x − β
√1 α

- 


a⌊(1−α)n⌋




(1���



an (x − β)
a⌊(1−α)n⌋




Gx,hn [(][α, β][)][ −] h an
a⌊(1−α)n⌋
����an (x − β) 1



1

 - √1 α ϕ

- 


�����.



≤



an
a⌊(1−α)n⌋




an
a⌊(1−α)n⌋

term in

����



ϕ



(4.18)



an (x − β)
a⌊(1−α)n⌋




.
�����



+ (h an)



ϕ



Let us look at the first term in the r.h.s. above: by the by the uniform convergence
property of regularly varying sequences (2.1) we have



→ 0 (n →∞), (4.19)
����



sup
α∈(0,1−ε)



an
a⌊(1−α)n⌋
����



1

- √1 − α


LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE 15



hence the prefactor is uniformly bounded. For the remaining part, from the expression
(4.11) for G [x,h] n it is clear that one can apply Stone’s LLT, see (4.9), yielding



n it is clear that one can apply Stone’s LLT, see (4.9), yielding



→ 0
�����



sup a⌊(1−α)n⌋
(α,β)∈D1 [∞] −ε [, x][∈][R][+][, h][≤][K/a][n]



sup
(α,β)∈D [∞] ε [, x][∈]



Gx,hn [(][α, β][)][ −] h an
a⌊(1−α)n⌋
����



ϕ



an (x − β)
a⌊(1−α)n⌋




as n →∞.



For the second term in the r.h.s. of (4.18), notice that the prefactor (h an) gives no
problem since h K/an in our limit. On the other hand, it is easily seen that the absolute
≤
value is vanishing as n →∞, uniformly for (α, β) ∈ D1 [∞] −ε [and] [for] [x] [∈] [R][+][:] [this] [is] [thanks]



value is vanishing as n →∞, uniformly for (α, β) ∈ D1 [∞] −ε [and] [for] [x] [∈] [R][+][:] [this] [is] [thanks]

to relation (4.19) and to the fact that the function ϕ(x) is uniformly continuous. Coming
back to equation (4.17), we have shown that



Gx,hn = 0 . (4.20)
�� −G [x,h][��]



lim sup sup

n→∞ x∈R [+], h≤K/an



lim sup



an







D [x]



dµn
1 [x] −ε



Second term. Using the definition (4.5) of G [x,h], the second term in the r.h.s. of equation
(4.16) can be written as



= (h an)







an



�����







D [x]



dµn
1 [x] −ε G [x,h] 


�����



D [x]



1 [x] −ε dµ G [x,h]



(4.21)



�����







D1 [∞] −ε dµ Ψ(α, x − β)



�����







D [∞]



1 [∞] −ε dµn Ψ(α, x − β) 


where we have introduced the shorthand



t
√1 s

- 


1
Ψ(s, t) := √1 s ϕ
      


1(t≥0) .




As usual, for us (h an) K and we can thus concentrate on the absolute value in the
≤
r.h.s. of (4.21). Observe that, for fixed x ≥ 0, the function (α, β) �→ Ψ(α, x − β) on the
domain D [∞] [is] [bounded,] [and] [continuous] [except] [on] [the] [line] [β] [=] [x][:] [since] [µ][n] [µ][,] [it]



domain D1−ε [is] [bounded,] [and] [continuous] [except] [on] [the] [line] [β] [=] [x][:] [since] [µ][n] [⇒] [µ][,] [it]

thefollowsconvergencethat for fixedto bexuniformthe r.h.s.inofx (4.21)∈ R [+] :isthisvanishingstrongerasresultn →∞holds. However,true too,we aswouldone likecan
verify by approximating Ψ with a sequence of uniformly continuous functions (the details
are carried out in Appendix C). The net result is







= 0 . (4.22)


that (4.15) holds

�����



lim sup sup

n→∞ x∈R [+], h≤K/an



�����



an







dµn

D1 [x] −ε G [x,h] 


D1 [x] −ε dµ G [x,h]



1 [x] −ε dµ G [x,h]



Putting together relations (4.16), (4.20) and (4.22) it is easily seen that (4.15) holds
(even without taking the limit in ε), and the step is completed.



4.5. Fourth step. We finally show that


D1 [x] −ε dµ G

            


⋆
1 [x] −ε dµ G [x,h] ∼







1 [x] dµ G [x,h],



D [x]



D [x]



that is, for every K - 0



lim sup

ε→0



lim sup sup

n→∞ x∈R [+], h≤K/an



lim sup



an




[1−ε,1)×[0,x)




dµ(α, β) G [x,h] (α, β) = 0 . (4.23)


16 FRANCESCO CARAVENNA


This is very easy: observe that



h
G [x,h] (α, β) ≤ √2π

[√]



,
2π 1 α

[√]   


as one can check from the explicit expressions for G [x,h] (4.5) and ϕ(x) (1.1). Hence








[1−ε,1)×[0,∞)



an







1
dµ(α, β) √1 α,
     



[1−ε,1)×[0,x)



dµ(α, β) G [x,h] (α, β) ≤ [(] √ [ha] 2 [n] π [)]



and (4.23) follows, because the function



(α, β) (1 α) [−][1][/][2][�]
�→    
- completes the proof



L [1][�]
∈

of



1 [∞][,] [d][µ],

1.�



D [∞]



as on can easily verify. This completes the proof of Theorem 1.



Appendix A. An elementary fact



We prove the claim stated in the proof of Proposition 5, in a slightly more general
context. Namely, let µn, µ be finite measures on the domain D := [0, 1) [0, ), with
× ∞
µ(∂D) = 0. Assume that µn(D) µ(D) as n, and that
→ →∞



(a1, a2] (b1, b2]
×


are going to show


(a1, a2] (b1, b2]
×




, (A.1)


is that


, (A.2)




lim inf

n→∞ [µ][n]



lim inf



(a1, a2] (b1, b2]
×


1 < b2 < .
∞

(a1, a2] (b1, b2]
×




for all 0 < a1 < a2 < 1, 0 < b1 < b2 < . What we are going to show is that
∞



lim
∃ n→∞ [µ][n]



≥ µ


we


= µ




for all 0 < a1 < a2 < 1, 0 < b1 < b2 <, and this implies that µn µ.
∞ ⇒



Suppose that (A.2) does not hold: then for some rectangle Q := (x1, x2] (y1, y2]
×
contained in the interior of D and for some ε > 0 one has



lim supn→∞ [µ][n][(][Q][)] [≥] [µ][(][Q][) +][ ε .] (A.3)



We introduce for η ∈ (0, 1/2) the rectangle W := (η, 1 - η] × (η, 1/η]: by choosing η
sufficiently small we can assume that W ⊇ Q and that

µ(W ) ≥ µ(D) − ε/2 (A.4)

(we recall that by hypothesis µ(∂D) = 0). The rectangle W can be easily written as a
disjoint union



W = Q ∪



4


i=1




i=1



Qi,



where the rectangles Qi (whose exact definition however is immaterial) are defined by



Q1 := (η, 1 η] (η, y1] Q2 := (η, x1] (y1, y2]
            - × ×
Q3 := (x2, 1 η] (y1, y2] Q4 := (η, 1 η] (y2, 1/η] .
            - ×             - ×

Now, on the one hand we have



lim sup



lim supn→∞ [µ][n][(][W] [)] [≤] [lim sup] n→∞




[lim sup] n→∞ [µ][n][(][D][)] [=] [µ][(][D][)][,]


LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE 17


but on the other hand



4


=1




≥ lim supn→∞




lim sup



lim sup [=] [lim sup]

n→∞ [µ][n][(][W] [)] n→∞




[lim sup]

n→∞ [µ][n]



Q ∪




4


i=1




Qi



lim sup

n→∞ [µ][n][(][Q][) + lim inf] n→∞



n→∞ [µ][n]



4

- i=1

 


Qi







4


i=1




(A.3)

≥ µ(Q) + ε +



(A.3)



lim inf

n→∞ [µ][n][(][Q][i][)]



lim inf



(A.1)

≥ µ(Q) + ε +



µ(Qi) = ε + µ(W )



(A.4)



4


i=1




≥ µ(D) + ε/2,

which evidently is absurd, hence (A.2) holds true.


Appendix B. An integral



We are going to give a more direct proof of relation (4.7): substituting the explicit
expressions for ϕ(x), ϕ [+] (x), µ given in equations (1.1), (1.3), (3.3) and performing an
elementary change of variable, we can rewrite it as



1


0





[2] w [2]

2 z

 


x [2]
x e [−][x][2][/][2] = √2π



1


0




dw
0




[2]

z [+][ (1] (1 [−] - [w] z [)2] )



w
dz [e][−] [x] 2 [2]
0 z [3][/][2] (1 z) [1][/][2]
     


(1−z)



. (B.1)




Altough it is possible to perform explicitly the integration in the r.h.s. above, it is
easier to proceed in a different way. Let Bt be a standard Brownian motion and let
{ }
Ta := inf t : Bt = a be its first passage time: then the law of Ta is given by
{ }



Ta dt
∈




P



a
= g(a, t) dt, g(a, t) := √2




2π t [3][/][2][ e][−][a][2][/][2][t][ .]



By the strong Markov property, for x - 0 and w ∈ (0, 1) we have the equality in law
Tx ∼ Twx + T(1−w)x, where we mean that Twx and T(1−w)x are independent. Therefore



(1 − w)x, 1 − z




,




g




g(x, 1) =



1


0




dz g
0



and integrating over w ∈ (0, 1) we get



wx, z




wx, z




(1 − w)x, 1 − z

 


g




1


0




dz g
0



g(x, 1) =



1


0




dw
0



Now observe that relation (B.1) can be written as



. (B.2)




g




(1 − w)x, 1 − z




,








g(x, 1) =


=



1


0


1


0




dw
0



dw
0



dz [1][ −] [z]
0 1 w



g




(1 − w)x, 1 − z




wx, z




1


0


1


0




dz [z]
0 w




[1][ −] [z] wx, z

1 w [g]
 
    


w [g]



and comparing with (B.2) we are left with showing that



wx, z

 


g




1


0




1
  - w [z]




(1 − w)x, 1 − z




= 0




dw
0



1


0




dz
0



g




However, the l.h.s. above can be decomposed in



w


0




1


0




1


w




=: I1 + I2,




+




1


0




dz
0



. . .




. . .




dw
0



dw
0



dz



w



and with a change of variable one easily verifies that I1 = I2.
                        

18 FRANCESCO CARAVENNA


Appendix C. A uniformity result



We are going to show that



a [:= [0][, a][)][ ×][ [0][, b][)] [and] [the] [function] [Ψ] [is] [defined] [by]



t
√1 s

- 


= 0, (C.1)


[by]

�����







1 [∞] −ε dµ Ψ(α, x − β)



lim sup sup

n→∞ x∈R [+]



lim sup



�����







D [∞]



1 [∞] −ε dµn Ψ(α, x − β) 


D [∞]



where we recall that D [b]



1
Ψ(s, t) := √1 s ϕ
      


1(t≥0) .




Let us consider the fixed domain T := [0, 1 − ε] × R. Here the function Ψ is bounded,
Ψ ∞,T = 1/√2πε, and continuous except on the line t = 0. We can easily build a family
∥ ∥



√



Ψ ∞,T = 1/ 2πε, and continuous except on the line t = 0. We can easily build a family
∥ ∥

of approximations Ψδ of Ψ that are bounded and uniformly continuous on the whole T,
{ }
setting for δ - 0



Ψδ(s, t) :=














Ψ(s, t) t ≥ 0
Ψ(s, 0) · (1 + t/δ) t ∈ [−δ, 0]
0 t ≤−δ



.



Notice that ∥Ψδ∥∞,T = ∥Ψ∥∞,T, and that for (s, t) ∈ T



Ψ(s, t) Ψδ(s, t) Ψ ∞,T 1[−δ,0](t) . (C.2)
    - ≤∥ ∥

Ψ [x] (α, β) := Ψ(α, x β), and analogously for Ψδ.

�� �� 


Let us introduce for short the notation Ψ [x] (α, β) := Ψ(α, x β), and analogously for Ψδ.

                 From the triangle inequality we get



dµn Ψ [x] δ
1 [∞] −ε



�����



+







1 [∞] −ε dµn Ψ [x] 


≤

  

x

����� Ψ



Ψx Ψxδ
  ��



��



�����



D [∞]



dµn
1 [∞] −ε



D [∞]



D [∞]



dµ Ψ [x]
1 [∞] −ε



(C.3)




[0, 1 − ε] × [x, x + δ]












dµ Ψ [x] δ
1 [∞] −ε



Ψx Ψxδ
  ��



+
��








D [∞]



dµ
1 [∞] −ε



.
�����



δ



δ

[−]



D [∞]



D [∞]



Using relation (C.2), the first two terms in the r.h.s. above can be estimated by



+ µ




.

- [�]



Ψ ∞,T
∥ ∥



µn





[0, 1 − ε] × [x, x + δ]




Since µ is an absolutely continuous and finite measure, its distribution function is uniformly
continuous: therefore for every η - 0 we can take δ0 sufficiently small so that



sup
x∈R [+] [µ]




[0, 1 ε] [x, x + δ0]
  - ×




On the other hand, we know that for every x ≥ 0



η
.
≤ 4 Ψ ∞,T
∥ ∥




(n →∞),

- checked.




[0, 1 ε] [x, x + δ0]
  - ×
�R [+], as it can be



µn




[0, 1 ε] [x, x + δ0]
  - ×

- is uniform for



→ µ

- x



and this convergence is uniform for x ∈ R [+], as it can be easily checked. Hence by the
triangle inequality we can choose n0 so large that



sup
n≥n0



sup
x∈R [+] [µ][n]




[0, 1 ε] [x, x + δ0]
  - ×




η
.
≤ 2 Ψ ∞,T
∥ ∥




Finally, observe that for fixed δ0 the family of functions Ψ [x] δ
{



Finally, observe that for fixed δ0 the family of functions Ψδ0 [}][x][∈][R][+] [is] [equibounded] [and]
{

equicontinuous: since µn µ, from a classical result [10, Cor. in VIII.1] we have that the
⇒ §


LLT FOR RANDOM WALKS CONDITIONED TO STAY POSITIVE 19



third term in the r.h.s. of (C.3) with δ = δ0 is vanishing as n uniformly for x R [+] .
→∞ ∈
Therefore we can assume that n0 has been chosen so large that







dµ Ψ [x] δ0
1 [∞] −ε



sup
n≥n0



sup
x∈R [+]



D [∞]







dµn Ψ [x] δ
1 [∞] −ε



η
≤ 4 [.]


0, we

�����



δ0



δ0

[−]



D [∞]



Applying the preceding bounds to equation (C.3) with δ = δ0, we have shown that for
every η - 0 we can find n0 such that for every n n0
≥







≤ η,
�����



sup
x∈R [+]



�����



�����




1 [∞] −ε dµn Ψ [x] 


D [∞]



D [∞]



dµ Ψ [x]
1 [∞] −ε



and equation (C.1) is proved.



Acknowledgments


I’m grateful to my Ph.D. supervisor Giambattista Giacomin for his help and suggestions
and to Paolo Lorenzoni and Lorenzo Zambotti for their comments on the manuscript. After
the submission of this paper I received reference [4] from Ron A. Doney and I would like
to thank him for that. I also want to express all my gratitude to the referee for a number
of important remarks that led to the improvement of several results.


References


[1] L. Alili and R. A. Doney (1999), Wiener-Hopf factorization revisited and some applications, Stoc.

Stoc. Rep. 66, 87–102.

[2] N. H. Bingham, C. H. Goldie and J. L. Teugels (1989), Regular variation, Cambridge University Press.

[3] E. Bolthausen (1976), On a functional central limit theorem for random walks conditioned to stay

positive, Ann. Prob. 4, No. 3, 480–485.

[4] A. Bryn–Jones and R. A. Doney (2004), A functional central limit theorem for random walks condi
tional to stay non-negative, M.C.S.S. report.

[5] R. A. Doney (1980), Moments of ladder heights in random walks, J. Appl. Prob. 17, 248–252.

[6] R. A. Doney (1985), Conditional Limit Theorems for Asymptotically Stable Random Walks,

Z. Wahrscheinlichkeitstheorie verw. Gebiete 70, 351–360.

[7] R. A. Doney and P. E. Greenwood (1993), On the joint distribution of ladder variables of random

walks, Prob. Theory Rel. Fields 94, 457–472.

[8] R. A. Doney (1995), Spitzer’s condition and ladder variables in random walks, Prob. Theory

Rel. Fields 101, 577–580.

[9] R. A. Doney (1997), One–sided local large deviation and renewal theorems in the case of infinite mean,

Prob. Theory Rel. Fields 107, 451–465.

[10] W. Feller (1971), An Introduction to Probability Theory and Its Applications, vol. 2, 2nd ed., John

Wiley and Sons, New York.

[11] B. V. Gnedenko and A. N. Kolmogorov (1954), Limit distributions for sums of independent random

variables (Transl. by K. L. Chung), Addison-Wesley.

[12] P. E. Greenwood, E. Omey and J. L. Teugels (1982), Harmonic renewal measures and bivariate

domains of attraction in fluctuation theory, J. Aust. Math. Soc., Ser. A 32, 412–422.

[13] D. L. Iglehart (1974), Functional central limit theorems for random walks conditioned to stay positive,

Ann. Prob. 2, 608–619.

[14] R. W. Keener (1992), Limit theorems for random walks conditioned to stay positive, Ann. Probab. 20,

801–824.

[15] D. Revuz and M. Yor (1994), Continuous martingales and Brownian motion, 3rd ed., Springer-Verlag,

Berlin.

[16] C. Stone (1965), A local limit theorem for nonlattice multi-dimensional distribution functions, Ann.

Math. Stat. 36, 546–551.


20 FRANCESCO CARAVENNA


[17] C. Stone (1967), On local and ratio limit theorems, in Proc. Fifth Berkeley Symposium Math. Stat.

Prob. (ed. J. Neyman), vol. II, part 2, pp. 217–224, Univ. Calif. Press, Berkeley, Ca.


Universit`a di Milano-Bicocca, Dipartimento di Matematica e Applicazioni, Edificio U5,
via Cozzi 53, 20125 Milano, Italy

and
Laboratoire de Probabilit´es de P 6 & 7 and Universit´e Paris 7, U.F.R. Mathematiques,
Case 7012, 2 place Jussieu, 75251 Paris cedex 05, France

Home page: [http://www.matapp.unimib.it/~fcaraven/](http://www.matapp.unimib.it/~fcaraven/)
E-mail address: f.caravenna@sns.it


