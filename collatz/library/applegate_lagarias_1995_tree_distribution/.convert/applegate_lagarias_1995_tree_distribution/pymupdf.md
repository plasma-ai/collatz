+
# The Distribution of 3x 1 Trees

## David Applegate and Jeffrey C. Lagarias



**CONTENTS**


**1.** **Introduction**
**2.** 3x + 1 **Trees**
**3.** **Branching Process Models for** 3x + 1 **Trees**
**4.** **Tail Probabilities for Leaf Count Distributions**
**5.** **Application to** 3x + 1 **Branching Process Models**


#

**6.** **Average Leaf Counts and Conjecture C**

**Acknowledgement**
**References**



Backwards iteration of the x + function starting from a fixed
integer a produces a tree of preimages of a . Let Tk (a) denote


                  
this tree grown to depth k, and let Tk (a) denote the pruned

tree resulting from the removal of all nodes n - 0 mo d .
We previously computed the maximal and minimal number of


      
we compare these data with predictions made using branchingleaves in Tk (a) for all a � 0 mo d and all k - 0 . Here
process models designed to imitate the growth of x + trees,
developed in [Lagarias and Weiss 1992]. We derive rigorous
results for the branching process models. The range of variation
exhibited by the x + trees appears significantly narrower
than that of the branching process models. We also study the
variation in expected leaf-counts associated to the congruence


j

class of a mo d . This variation, when properly normalized,

converges almost everywhere as j ! to a limit function on
the invertible 3-adic integers.



k






k






k



**1.** **INTRODUCTION**


The well-known x + problem concerns the b ehav

ior under iteration of the x + function T : Z ! Z


given by


(


n if n       - 0 mo d ,


T (n) =


(n + ) if n         - mo d .


The x + Conjecture asserts that, for each n - ,


(k )



some iterate T



(n) equals ; it has now b een ver


i�ed for all n < : - 0




[Leavens and Vermeulen



 ]. For each n we call the minimal k such that


(k )



T



(n) = the total stopping time of n and de


note it 

unde�ned.



(n), letting 


(n) = if it is otherwise



The x + function is a deterministic pro cess


that apparently exhibits pseudorandom b ehavior.


It has b een extensively studied; see the surveys [La

garias  ; Muller�  ]. One approach to quan

tify its apparent pseudorandomness is to consider


�c A K Peters, Ltd.


0-/  $0.0 p er page


**194** Experimental Mathematics, Vol. 4 (1995), No. 3


probabilistic mo dels for its b ehavior on a \random"


input, and then to compare mo del predictions with


empirical data. Any systematic discrepancies or


similarities uncovered may prove helpful in even

tually establishing rigorous results.


We now review several probabilistic mo dels for


the x + iteration. Consider taking input values n


k


k



(�k )



to approximate the distribution of T



(n0 ) only



for - - , empirically it is found that the ap

proximation seems go - d all the way up to - =


   - :



(



log



)



= : . Furthermore the agreement



],



with the central limit approximation (.) is also


reasonably go - d. Thus this random walk mo del


app ears to accurately describ e \average" tra jecto

ries of x + iterates.


Lagarias and Weiss [ ] have intro duced two


typ es of probabilistic mo dels intended to simulate


\extreme" tra jectories of x + iterates, that is,


those attaining the largest value of the quantity


k



drawn from the uniform distribution U



on [;



and examine the induced probability distribution


(j )



on T



(n), for - j - [� k ], for a �xed p ositive - .



One can rigorously prove that, when 0 < - - ,


the successive iterates






log



T (n)


; : : : ; log


n



mo dels is (the additive counterpart of ) a rep eated


k







(n)=log n for all n [;



]. The �rst of these



T




[�k ] 

(n)


n



multiplicative random walk, which takes



en


b ehave exactly like the tra jectory of a random walk


that takes i.i.d. (indep endent, identically distrib


tirely indep endent multiplicative random walks as



ab ove, with the n-th such walk !n



starting from



uted) steps of size log



or log



with equal prob


X0



= n. An analogous mo del statistic 


to con


ability [Lagarias  , x ]. This suggests that the


evolution of x + function iterates can b e mo d

elled by a multiplicative random walk, in which



sider is the maximum value of 

k



k


(n; !n )=log n over




- n 


. For this mo del, the authors showed



that with probability one the values �k



tend to a



from an initial p oint X0



one multiplies by suc


limit 


as k ! ; in symb ols,



RW



cessive i.i.d. random variables Xi



taking the val

each, to obtain







(n; !n


log n



)



= �RW


:


= : is the



ues



and



lim sup


n!



Y



:= X



0 X



with probability


: : : Xj .



j



Such a mo del was �rst considered in [Crandall


 ], and in more detail in [Rawsthorne  ;


Wagon  ]. The analogue in this mo del of the



with probability one, where 


stopping time 


(X0 ) is the statistic 


(X0



; ! )



RW


solution of a certain transcendental equation. This


mo del has the de�ciency that it assumes indep en

dence of tra jectories for di�erent starting values



that for a random walk ! starting from X0



gives



n0



and n



. This is not true of x + tra jectories:



the smallest value of J such that YJ


mo del the exp ected value is


             


< . For this



E [�



(X0



; ! )] = (



log



)



log X



0 :



Recently Borovkov and Pfeifer [ ] gave a re


�ned analysis showing that 


(X0



; ! ) ob eys a cen


tral limit theorem, that is, the scaled variables







(X0



; ! ) - c



log X0


=



; (1.1)



�^



(X0 ; ! ) :=



c



(log X0 )







log ),



)



and c



= c



=


(



they must coalesce, since (empirically) all tra jec

tories reach .


The second typ e of sto chastic mo del of [Lagarias


and Weiss  ] is a branching pro cess mo del that


mimics backwards iteration of the x + function,


and that explicitly includes dep endencies among


tra jectories. Backwards iteration of the x + map


is multiple-valued; given an initial value a, it pro

duces a tree T (a) of preimages of a. The branching


pro cess mo dels construct \random" trees whose


structures imitate the structure of a x + tree


grown from a \random" starting p oint a. Lagarias


j



in which c



= (



log



have distribution converging to the unit normal



], for



distribution N (0; ) as X0



! . Although this


k



and Weiss presented an in�nite family B[



mo del with n0



drawn from U



is rigorously proved



j = 0; ; ; : : :, of increasingly re�ned branching


Applegate and Lagarias: The Distribution of 3x + 1 Trees **195**


                      


(a) consisting



pro cess mo dels, and proved that for these mo d

els an analogue of the asymptotically largest value



no des and study a \pruned" tree T



k


of no des n � 0 mo d . Figure presents some


               


(a) and Tk



(a).



of 


(n)=log n as n ! is almost surely a con


examples of T



k



stant 


BP, which coincides with the �RW



of the pre



                        

We say that two pruned x + trees Tk


 


(a) and



(b) have the same structure if they are isomor


ceding paragraph. Finally they observed that the


existing empirical data for extremal tra jectories of



Tk



the x + function, computed up to : - 0



in



phic as ro oted trees by an isomorphism that pre

serves no de lab els mo dulo . Since the no de lab el


n mo d is determined by whether the lower-level




[Leavens and Vermeulen  ], is consistent with


the predictions made by these two typ es of mo d

els.


This pap er studies extremal prop erties of ensem


the congruence classes n mo d and T (n) mo d


su�ce to determine n mo d . From this, it easily


                 


no de T (n) that it comes from is



n or



(n + ),



bles of x + trees of depth k . A x + tree Tk



(a) is



follows that the structure of Tk


k +



(a) is completely de


a ro oted, lab eled tree of depth k, representing the


�j



termined by a mo d


k



. Consequently there are


            


inverse iterates T


   


(a) for 0 - j - k . The inverse



at most 


distinct pruned tree structures Tk



(a).



map T


 


(n) is multivalued:


(


f ng if n  - 0 or mo d ,



The actual numb er R (k ) of distinct tree structures


is smaller but still grows exp onentially.


We study the extreme (maximum and minimum)



T



(n) =



+







leaf counts N



(k ) and N



(k ) for the ensemble of



f n;



(n - )g if n - mo d .



The ro ot no de a is at depth 0, and a no de lab eled


n at level l of the tree is connected by an edge


to a no de lab eled T (n) at level l - of the tree.


(We adopt a convention of \unrolling" any cycles


under T, so that the same no de lab el may app ear


at di�erent levels of the tree if a cycle is present, as


               


all such trees of depth k . In Section we present


empirical data for all k - 0, which app eared in


[Applegate and Lagarias  a]. These data sug

gest two conjectures concerning the asymptotic b e

havior of the extreme leaf counts as k !, which


we call Conjecture C and the (stronger) Conjec

#



ture C



.



in Figure .) The formula ab ove for T



(n) reveals



We next ask: How well do rep eated trials of the


branching pro cess mo dels of [Lagarias and Weiss


 ] repro duce these empirical x + data? We


j



that the no des lab eled n - 0 mo d give rise only


0



to a linear chain of no des lab eled n




- 0 mo d at



note that only the mo dels B[



higher levels. It is convenient to remove all such



s


s



] for j  - can b e


0 s


0 s



s s


 

 

s�


s



s s


  

  

s�


s


 




s


s


s


|s|Col2|
|---|---|
|||
|s|s|



�is




 




0


0



s


s



�is



�is s si



s



s




 

 

s�




  

 

 

s�


s


(i) T



�s


s


() (ii) T


                 



 




s


() (iii) T




 


()



**FIGURE 1.** x + trees Tk



**FIGURE 1.** x + trees T



(a) and \pruned" x + tree Tk



(a). No des n - mo d are circled to indicate that







they have a preimage T



(n) - 0 mo d , and no des n - 0 mo d are indicated with a square.


**196** Experimental Mathematics, Vol. 4 (1995), No. 3


reasonable mo dels. The mo dels B[] and B[] were


already shown in [Lagarias and Weiss  , x ]


to fail to assign the correct distribution of residue


classes mo d to the no de lab els. Besides this, and


more imp ortantly, B[] and B[] do not p ossess


the following \strict branching" prop erty of pruned


x + trees: every pruned x + tree branches after


at most four steps from any no de. B[] and B[]


can pro duce trees having arbitrarily long chains of


no des with no branching.


As far as one can tell, all the branching pro cess


j



putable value (Theorem .). The variation in


j



do not b ehave as randomly as p ossible sub ject to


\obvious" constraints.


Section returns to the study of extremal leaf


counts. We study the average numb er of leaves


           


in pruned trees Tk (a), under the restriction a - l


j



mo d



, with l � 0 mo d . This amounts to



sp ecifying the branching structure of the �rst j


            


levels of the tree Tk (a). We prove that this ex


)



k



p ected value is asymptotic to W [l mo d


j



j


](



as



k !, where W [l mo d



] is an explicitly com


mo dels B[



] for j - provide reasonable imita


W [l mo d



] app ears to account for nearly all of



tions of the x + trees. Therefore in Section we


study the simplest of these mo dels, which is B[ ].


We present data for k - 0 on the exp ected value


of extreme leaf counts for a \rep eated branching


pro cess" mo del that takes R (k ) indep endent tri

als using the branching pro cess B[ ]. (Recall that


R (k ) is the numb er of distinct tree structures of


depth k .) These exp ected values for k - 0 app ear


consistent with Conjecture C, but exhibit larger


variability than that empirically observed for the


x + data up to k - 0.


In Sections and we present theoretical re

sults ab out branching pro cess mo dels. First, in


Section we prove a result establishing for a large


class of branching pro cesses that there is a double

exp onential drop o� of tail probabilities for values


of log N (k ), where N (k ) is the numb er of leaves


at depth k of the pro cess. Such results are \folk

lore", and we are indebted to Robin Pemantle for


suggesting the metho d used to prove Theorem ..


Then, in Section we prove that the analogue of


Conjecture C is true for a rep eated branching pro

cess mo del using B[ ]. We �nally prove that the


#



these functions and the function W


**2.** 3x + 1 **TREES**



the variation in leaf sizes, and we conjecture that



N


N




    

lim sup


k !


    

lim inf


k !









�k



(k ) = sup


l ;j



(k ) = inf


l ;j



W [l mo d



j


j



];



�k



+





W [l mo d



]:


j


] inter


We show (Theorem .) that W [l mo d



p olates to a function W



(l ) de�ned almost every


where on the invertible -adic integers


    


Z



= fl Z



: l - or mo d g:



We conjecture that W


  


(l ) is well-de�ned on all



of Z



and is continuous and nonzero. Numerical


j



evidence concerning W [l mo d


#



] seems to supp ort



Conjecture C



.



We remark that G. Wirsching [ ;  ] has


               


recently intro duced other functions on Z



asso ci


ated to backwards iteration of the x + mapping.


We do not know if there is any relation b etween



.



analogue of Conjecture C


branching pro cess mo del.



is false for this rep eated



Thus we have uncovered a di�erence b etween the


x + empirical data and the branching pro cess


mo del: the extreme leaf count statistics for the


actual x + problem app ear to have a signi�cantly


narrower range than that given by the branching


pro cess mo dels. This seems to b e the �rst evidence


found indicating that the x + function iterates



In studying x + trees we follow [Applegate and


Lagarias  a]. Assign to each a � 0 mo d the


         


level j is connected to that lab eled T (n) at level


j - : see Figure . The branching structure of the



pruned tree Tk (a) of depth k whose ro ot no de is


lab eled a and whose other vertices at depth j for


 - j - k corresp ond to lab els in the set fn : n � 0


(j )



mo d and T



(n) = ag. Each no de lab eled n at


Applegate and Lagarias: The Distribution of 3x + 1 Trees **197**



s


�s







s s



s s hs s



s



s



hs



s



s



@


@









+



@s


@


@


@


   


hs


s


s



sh


s



�s



sh


s



s




 




s


s


@


@


@


0


0


0



s�


s


sh


s



s


 


s s


 

 

�s



s�


 





 


(i) T () attains N



() = (ii) T



(0) attains N



() =



**FIGURE** **2.** Pruned x + trees. The no des that have lab els n - mo d are circled; such no des have a


0



preimage n


pruned tree T


value a mo d


     


=


 


(n - ) - 0 mo d in the corresp onding unpruned tree.















(a) is completely determined by the



k


k +















.



Let N


   


(a) denote the numb er of leaves at depth



k



k of Tk


 


(a), and set


      


N


N



(k ) := minfNk (a) : a mo d



(k ) := maxfNk



+







(a) : a mo d



k +


; a � 0 mo d g;


k +


; a � 0 mo d g:



Theorem . of [Lagarias and Weiss  ] showed


                


that the exp ected size of Nk


k +



(a) averaged over all a



mo d



with a � 0 mo d is


         

       


�k

: (2.1)



E [N



(a)] =



k


In [Applegate and Lagarias  a] we prop osed


the following conjecture:



**Conjecture** **C.** Both N


k (+o())



+



(k ) and N






(k ) behave as



(



)



as k ! .



To test such a conjecture it is natural to examine


the normalized densities









�k


�k



N


N



+











D


D



+


(k ) :=




(k ) :=



(k );


(k );







which must necessarily satisfy 0 < D


+



(k ) - 


**TABLE** **1.** Normalized extreme values for x +


trees of depth k .



D



(k ) by (.). Table gives empirical data for



k - 0 using the data from [Applegate and La

garias  a, x ]. These data supp ort Conjec

ture C, and also app ear to supp ort the following


stronger conjecture.


**198** Experimental Mathematics, Vol. 4 (1995), No. 3



#

**Conjecture C** **.** There are positive constants C


 


and


+


(k )



+



The multityp e Galton{Watson branching pro

cess B[ ] has individuals of six typ es, one for each


congruence classes mo d that is nonzero mo d .


They evolve as pictured in Figure . Individuals


lab eled , , and evolve deterministically, hav

ing one child of sp eci�ed typ e, while individuals of


typ e or always have two children, one of sp eci

�ed typ e, while the other's typ e can b e one of three,


with equal probability. Figure also has edge la

          


C



such that


   






+



+



C




- D



(k ) < < D



(k ) < C


 


for al l su�ciently large k .



It even seems conceivable that D



(k ) and D



have limiting values as k ! . In Section we


give further evidence that seems to supp ort Con

#



(n) is n or



(n - ),



jecture C


as k ! .



and the existence of limiting densities



b els re�ecting whether T


       


that is, whether T



(n) is even or - dd. The edge



**3.** **BRANCHING PROCESS MODELS FOR** 3x + 1 **TREES**


We consider the question: To what extent do the


j



branching pro cess mo dels B[



] for j - presented



in [Lagarias and Weiss  ] accurately imitate the


b ehavior of x + trees? These mo dels are multi

typ e Galton{Watson pro cesses [Athreiya and Ney


 ; Harris  ]. Recall that such a pro cess de

scrib es the evolution of a p opulation of individuals


of several typ es over generations, where each indi

vidual lives one generation. Each individual inde

p endently gives rise to progeny in the next genera

tion of several typ es according to a sp eci�ed prob

ability distribution. The branching pro cess tree


describ es the descendents of a single individual at


generation 0, and level l of the tree includes all indi

viduals in generation l . Edges connect individuals


to their progeny in the next generation. Such a


pro cess is completely describ ed by the probability


distribution of individuals of each typ e.


(prob.



lab els are completely determined by the typ es of


the individuals at the two ends of the edge, hence


are determined by the Galton{Watson pro cess.


The mo del B[ ] p ermits an unambiguous assign

ment of no de lab els to all no des of a branching pro

cess tree, provided that a ro ot no de lab el is given.


0



each)



If n is a no de lab el at level l and n



is a no de it is


0



connected to at level l + , we assign n



= n or



n


0



according to whether the edge connecting n to n


is lab eled even or - dd. The Galton{Watson pro

cess with the no de lab els added and interpreted as


lo cations of the individuals on the line R b ecomes


a branching random walk; this is the term used for


these mo dels in [Lagarias and Weiss  ]. The


no de lab els are needed in that reference in order


that the branching pro cess can b e viewed as imi

tating the growth of x + iterates, but they play


no role in this pap er.



Now let X



b e a random variable equal to the



k


numb er of leaves at depth k of a sample tree drawn


from the branching pro cess B[ ], starting from a



(prob.



each)



, or



s



s s s s s s



s s



s



A


A




 




**A**


**A**



A







**A**



0 0 0 0 0 0



A


A




 








, or


s


  

 

 




**A**


**A**



�s



s



s



s A �s s



A



**A** �s



**FIGURE** **3.** Transitions of the branching pro cess B[ ]. The parent (b ottom) always yields a child by the map



n ! n (edge lab el 0), and it yields a child by the multivalued map n !


mo d .



(n - ) (edge lab el ) if n = or


Applegate and Lagarias: The Distribution of 3x + 1 Trees **199**

















single individual of typ e drawn uniformly from the


set f ; ; ; ; ; g. We are going to consider ex

�k

















X



for



**TABLE** **2.** Exp ected values of the branching pro

~           


treme value statistics for the quantity (



)



k


a sp eci�ed numb er of rep eated indep endent draws


of such trees at depth k .


How many indep endent draws should one allow


in such a \rep eated branching pro cess" mo del? A


k



na��ve mo del is to take 


draws, which corre

k +



sp onds to allowing all residue classes a mo d


with a � 0 mo d . An alternative is to take in

stead the smaller numb er R (k ) of p ossible distinct


              


x + tree structures T



(a) of depth k . The quan


tities R (k ) still grow exp onentially in k, and based


on the data for k - 0, Applegate and Lagarias


[ ] estimated (empirically) that


=k



: < lim inf R (k )


k !



< : :



How do the data in Table compare with the


predictions from the branching pro cess mo del B[ ]?


To obtain as exact a numerical comparison with


Table as p ossible, we computed, for k - 0, the


quantities


~  


E [



N


N~



+



(k )] := E [minfXk : take R (k ) i.i.d. drawsg];


(k )] := E [maxfXk : take R (k ) i.i.d. drawsg];



E [



using the values of R (k ) from Table , drawing


the ro ot no de uniformly from f ; ; ; ; ; g. The


results app ear in Table .



+



�k



(k )] and



(k ) = (



In this table, b oth



D~



)



E [



N~ +



D~ 


(k ) = (



�k






(k )] exhibit some initial �uc

~ 


cess. The quantites E [



N



(k )] are de�ned in the



)



E [



N~



tuations, and then



D



(k ) app ears to steadily de

~ +



opp osite column, and calculated as explained in


the sidebar on the next page. The last two columns



crease with k, while



D



(k ) app ears to steadily



E [N~










(k )].



(k ) = (



are de�ned by



D~



�k


)



increase with k . This contrasts with the analo

gous quantities in Table , which app ear to b e


roughly constant. If we computed these exp ected







(k )] and E [N~ +



(k )] using 


k



values E [



N~



draws



distributions for a general class of branching pro

cesses, proved in Section . We prove that the


#



analogue of Conjecture C



do esn't hold, and that



instead of R (k ) draws, the disagreement with Ta

ble would b e even greater.


In Section we prove theoretical results concern

#



D~



+



D~






(k ) ! 0 and



(k ) ! as k ! .



ing the analogues of Conjectures C and C



for the



**4.** **TAIL PROBABILITIES FOR LEAF COUNT**
**DISTRIBUTIONS**


We consider multityp e Galton{Watson pro cesses G


having n typ es of individuals. In such a pro cess an



branching pro cess mo del B[ ]. We prove that the


analogue of Conjecture C holds for these statistics,


using a result on tail probabilities for leaf count


**200** Experimental Mathematics, Vol. 4 (1995), No. 3


individual of typ e i lives for exactly one time p e

rio d t and gives rise to a set of progeny of various


typ es at time t + . We assume that G has a �


nite mean matrix M = [M



]



, where M



i;j



�i;j �n



i;j



branching if there is an upp er b ound L on the num

b er of progeny that an individual (of any typ e) can


have in one time p erio d. It is strictly branching if


an individual always has at least two progeny in


each time p erio d.


**Theorem** **4.1.** Let G be a multitype Galton{Watson


process with n types that is positively regular, has


�nite mean matrix M with maximal real eigen

value �, and is supercritical (� - ).


(i) If G is bounded ly branching, there exist for any


r  -  - positive constants  - and  -, depending on


r, such that



gives the exp ected numb er of progeny of typ e j


pro duced by an individual of typ e i. We assume


that G is positively regular, which means that some


k



p ower M



has all entries strictly p ositive. Under



the p ositive regularity assumption the mean matrix


M has a maximal real eigenvalue - of multiplicity



one, which we call the growth rate of G. Let Ni



(k )



denote the total numb er of individuals at time k of


a pro cess starting from a single individual of typ e i


at time 0. We say that G has �nite second moments



k



k



ProbfNi (k ) - r



g - exp(�� ( + - )



)



if E [N



()



] < for - i - n.



i


We prove b elow a result showing that the upp er


and lower tails of the logarithm of the leaf count



distributions N



(k ) of multityp e Galton{Watson



for  - i  - n and al l k  - .

(ii) If G is strictly branching and has �nite second


moments, there exist for any r <  - positive con

stants  - and  -, depending on r, such that



i


pro cesses have double-exp onential decay in k as


k !, provided that the pro cesses satisfy some


mild extra conditions, which we now intro duce.


A multityp e Galton{Watson pro cess is bounded ly



k



k



ProbfNi (k ) < r



g - exp(�� ( + - )



)



for                              - i                              - n and al l k                              - .




















































































Before giving the pro of, we note that the conclu

sion of either part of the theorem certainly re

quire some extra restriction on the Galton{Watson


pro cess G b eyond b eing p ositively regular and su

p ercritical. Concerning (i), supp ose a single-typ e


Galton{Watson pro cess G has the probability pm


              


Applegate and Lagarias: The Distribution of 3x + 1 Trees **201**


We argue by contradiction, and supp ose there were


no such time l . Set e = (; ; : : : ; ) and observe


that all the typ e vectors satisfy co ordinatewise the


inequality


k



v (l + ) - ( + - )v (l )M + ( + - )



Le;



of m o�spring satisfying pm



= cm



for large m



(so G has a �nite second moment). Then



k



g - pr k


   - k


 - cr



;



ProbfN



(k ) - r



g - ProbfN



k


() - r



for su�ciently large r, which violates the conclu

sion in (i). Concerning (ii), if G is not strictly



b ecause the �rst term on the right b ounds the con

tribution to v (l + ) of individuals of typ e j at time


l + that are progeny of those typ es i at time l for


which (.) do esn't hold, while the second term on


the right b ounds the contribution from typ es i for


which (.) do esn't hold. Iterating this inequality


for 0 - l - k - starting with v (0) - e, we have


k



branching, and p




- 0, then


k



k



v (k ) - L( + - )



e



k



)




- (I + ( + - )M + ( + - )



M



k


+ - - - + ( + - ) M



ProbfN



(k ) < r



g - (p



)



;



which violates the conclusion in (ii).


_Proof._ (i) Supp ose that r - - is given. By hyp othe

sis there is a �nite b ound L for the maximum num

b er of progeny that a single individual can have in


one time p erio d. The argument we give do es not


dep end on the typ e of the individual at time 0, so


we omit explicit reference to it.


(i)



(where I is the identity). By Perron{Frob enius


theory the matrix M has sp ectral radius �, and by


the p ositive regularity hyp othesis its set of eigen

values on the circle jz j = - consists of a single


simple eigenvalue at z = �. Therefore there is a



constant c0



with



k



eM



k


- c0 


e:



Let N



(k ) denote the numb er of individuals of



Thus the preceding inequality for v (k ) yields



typ e i at time k, and de�ne the type vector v (k )


at p erio d k by



k



k





e;



v (k ) - c0 (k + )L( + - )



()


v (k ) := (N


(i;j )



()



(n)




- c0



(k ); N



(k ); : : : ; N



(k )):



hence


T


N (k ) = v (k )e



k



n(k + )L( + - )



k





:



Also let N



(k ; k + ) denote the numb er of indi


p



viduals of typ e j at p erio d k + that are progeny


of an individual of typ e i at p erio d k .


k



If we therefore cho ose - so that < + - <


k



r =�,



this b ound contradicts N (k ) - r



provided that



Supp ose that N (k ) - r



. We claim that there is



k - k0



, proving the claim.



a constant k0



dep ending on r and a constant - - 0



k


To b ound ProbfN (k ) - r



g it thus su�ces to



such that, for all k - k



, there is some intermediate



0


time l with 0 - l - k - and a pair (i; j ) of typ es



b ound the probability of the event (.) and (.)


- ccurring over all triples (i; j; l ). Now the random



with M


and



k
(4.1)



i;j



= 0, such that


(i)



(i;j )



(i)



variable N



(l ; l + ) is a sum of N



(l ) inde


p endent draws from an integer-valued probability



N



(l ) - ( + - )



distribution fpm



g, where pm



is the probability that



an individual of typ e i on G has exactly m progeny



of typ e j . By de�nition the distribution fpm g has



N



, and we also know



N



(i;j )


(l ; l + )   - ( +   - )M



(i)

(l ): (4.2)



exp ected value E [p] = M



i;j



i;j


**202** Experimental Mathematics, Vol. 4 (1995), No. 3



that p



= 0 for all m - L. Now we can ap


m


ply Cherno� 's theorem (as quoted in [Lagarias and


(i)



Weiss  , p. ]) with N


the b ound


(i;j )



(l ) draws to obtain


(i)



Kesten{Stigum theorem [Kesten and Stigum  ,


Theorem ] applies to give p ositive constants ui


such that



as l ! : (4.5)



E [Ni (l )] = (ui



l


+ o())�



ProbfN



(l ; l + ) - ( + - )E [p]N


    - exp(�� N



(l )g



(i)



(l )); (4.3)




:



Furthermore, by the �nite second moment assump

tion, there is a �nite upp er b ound on the second


l



where - = �g (( + - )E [p]) with


n XL



moment of N



(l )=�



valid for all l - [Harris  ,



i


Theorem .]. Hence by Chebyshev's inequality


there is a constant - < such that



g (a) := sup


     - R




- a - log



m�


pm e



m=0


We check that - - 0. Certainly g (a) - 0, by


taking - = 0 ab ove, and the strict convexity of


L


X


m�



implies that there is a p ositive constant c


that for - i - n,



ProbfNi



(l ) < E [Ni



(l )]g - 


for all l - and - i - n. To apply this in (.), it


k



su�ces to arrange that E [Ni



(l )] - r



. Now (.)


    


such



log



pm e



m=0


allows one to check that for a - E [p] the minimizer


on the right side is not at - = 0, hence - - 0.


Now combining (.), (.) and (.) we get



for all l - . Write r = 

cho ose


l = ck�             - log




     

(l )] - c


c�



l



E [Ni







with 0 < c� < and


 


(c



);



k



);



ProbfN (k ) - r



g - n



k


k exp(�� ( + - )



the p oint b eing that with this choice we have



valid for k - k0 . Decreasing - and - towards 0 as


necessary, we obtain the conclusion of part (i).


(ii) Supp ose that r < - is given. The assumption


that the pro cess is strictly branching guarantees


t



k


- r



E [Nj




    - l


(l )] - c 


that N



(t) 


for all t - and - i - n. Now



for - j - n, the last inequality dep ending on the


fact that - - . Thus, for - j - n, we get


k



i


view a tree of depth k as consisting of a ro oted tree


of depth t that has N (t) subtrees, each of depth


l := k - t, growing from each of its leaves. All


of these subtrees grow indep endently, and each of


k



ProbfN



(l ) < r



g] - ProbfNj (l ) < E [Nj


           


(l )]g - 


j



for all l - . Setting - = exp(��


(.) that



k









), we get from


k �l


)




 

c



ProbfN (k ) < r



g - exp(��


= exp(��



them can have at most r


k



leaves, b ecause the whole



(�i)k


c


k



)



tree has r



leaves by hyp othesis. Using the fact


t



that N



(t) 


for all t - , we obtain the b ound


k


g



i


ProbfNi




- exp(�� ( + - )



)



(k ) < r



k


- (Probfdepth-l subtree has < r



Ni


leavesg)



(t)



with - - 0 and - - 0. 

**5.** **APPLICATION** **TO** 3x + 1 **BRANCHING** **PROCESS**
**MODELS**


We consider now a \rep eated branching pro cess"


mo del in which the mo del B[ ] is grown to depth


k, making S (k ) indep endent trials. The statistics


that we are interested in are the minimum and



t



: (4.4)



gg)




- ( max fProbfNj



k


(l ) < r



�j �n


We cho ose t = - k for a small - and wish to


b ound the probability that a tree of depth l =


k



( - - )k has no more than r



leaves. Since M is



p ositively regular and second moments exist, the


maximum of the numb er of leaves over these S (k )


trials. We are interested in the case that S (k )


grows exp onentially in k, so we consider S (k ) =


k



b�



c, where - - is a �xed constant. The relevant



Applegate and Lagarias: The Distribution of 3x + 1 Trees **203**


The key p oint of the pro of concerns the strict


branching prop erty. Although B[ ] is not strictly


branching, rep eated application of it for four time


p erio ds is. This is easy to check using the branch

ing data in Figure . The rep eated branching pro

(�)



random variables are


~ 


, and it has �nite second moments



has mean matrix M



, which has



k



c i.i.d. draws from B[ ] g;


k


c i.i.d. draws from B[ ]g:



cess G = B[ ]


growth rate 


N�


N~ �+



(k ) = minfXk


(k ) = maxfXk



: take b�


: take b�



and


+


(k )



since it is b oundedly branching. Now part (ii) of


Theorem . applies to G, to show that



~










  

(k ))


and D



The scaled random variables (



k


)



(N



(



�k







+





(k ) are analogous to (D



N~




  

(k ))



(



)







k



k



k



N~ 


Probf



(k ) < r



g - 


exp(�� ( + - )



)



in Table .


We �rst prove that an analogue of Conjecture C


holds for this \rep eated branching pro cess" mo del


using B[ ].


**Theorem** **5.1.** For any �xed - - , with probability


one, the branching process B[ ] has



for any r < (



)



. As in the argument ab ove, we



conclude that, with probability one,











~



=k


(k ))


i



lim inf


k !



(N



(













:



Since N (k ) - N (k + i) 


N (k ) for 0 - i - , we



=k


(k ))



= lim


k !



=



~



~



=k


(k ))



conclude that, with probability one,



lim


k !



(N



(









(N



(



+


 


:



_Proof._ The pro cess has mean matrix


Typ e


@@



N~ ��




- - =



=k


(k ))



lim inf


k !



(



N~









:



Combining this with (.) and using the fact that



+



(k ) 


N~ 


(k ) in any sampling of trees, we con






(5.1)



b oth



and lim



(N



(



=k


(k ))



+



~



=k


(k ))



~









clude that lim


k !



(N



(




 




exist and equal



k !


with probability one. 


**Remark.** This pro of applies to all the branching pro

j



M :=



cess mo dels B[



] with j - , b ecause all the pro


j


cesses B[



(�)


]



have the strict branching prop erty









for j - . It do es not apply to the branching pro

cesses B[] and B[], b ecause they have no iterate


p ossessing the strict branching prop erty. In fact


the lower b ound (.) is false for B[] and B[]



with left-eigenvector v = (; ; ; ; ; ), and M


has p ositive entries so B[ ] is p ositively regular:


compare [Lagarias and Weiss  , Theorem .].


It is certainly bounded ly branching, so part (i) of



#


We now show that the analogue of Conjecture C


is false for the \rep eated branching pro cess" mo del


using B[ ].


**Theorem** **5.2.** For any �xed - - , the branching


process B[ ] has



whenever - 


.



Theorem . applies to give, for r 


,



+



k



k



ProbfN~   

P


Since 


exp(�� ( + - )



(k ) - r


k



g - 


exp(�� ( + - )


k



k


):



) converges, we con






k =


clude that, with probability one,




  

lim


k !


  

lim


k !



�k


N~


��k


~








+



=k


(k ))




- - =



~



(k ) = 0;


(k ) = + :



lim sup



(



N



+





(5.2)



N�



k !


**204** Experimental Mathematics, Vol. 4 (1995), No. 3



_Proof._ Let W



m


k



,



, for m mo d, enumerate the num


sample values in the tails of the distributions w



b er of leaves of typ e m of a random tree of depth k


drawn from B[ ], with ro ot no de drawn uniformly


from f ; ; ; ; ; g. Set



k


that is, values that lie outside any �xed region


("; - ") in the cumulative distribution for large



enough k . Since the w k



converge weakly to w


+



, it



that,



W


so that X



k


k



; Wk ; Wk



; Wk



; Wk



; Wk



);



follows from the strict p ositivity of w on R


as k !, we have



:= (Wk



= Wk



��k


��k



N~ ��


N~ +



+ Wk



+ Wk



+ Wk



+ Wk



+ Wk



.









(k ) ! 0;


(k ) ! :



Let w



k



denote the probability distribution of the


�k



random vector (



)



W



. Now E [X



log X



] <,



k


hence the Kesten{Stigum theorem applies to show



that the distributions w



converge weakly to a lim



               

Theorem . follows. 

#

**6.** **AVERAGE LEAF COUNTS AND CONJECTURE C**


We return to the study of x + trees, and study


�uctuations in the leaf counts of such trees caused


by the branching pattern at the base of the tree, in


its �rst j levels. That is, we estimate the exp ected


                 


iting distribution w


w



k


, which is of the form


= w - v ;



where v is a constant vector and w is a one-dimen

sional p ositive random variable that is absolutely


continuous, except for a p ossible jump at the ori

gin. (The jump at the origin represents the proba

bility of extinction.) Furthermore v is the (unique)


left eigenvector corresp onding to the maximal real


eigenvalue - of the mean matrix M of the Galton{


Watson pro cess; in our case M is given in (.),


and v = e = (; ; : : : ; ).


The conditional distribution



a�l mo d


for j - .


**Theorem 6.1.** For each j - and l � 0 mo d there


j



size of pruned x + trees Tk (a) whose ro ot no de


j



lies in a �xed congruence clase l mo d


exp ected value is


X



j



j �(k +)



. This


(a)



E






k




[l mo d



] :=



N






k



a mo d



k +


j



wi := fw j initial typ e ig


has exp ectation



is a positive constant W [l mo d



] such that



�k (6.1)



j



E [w j initial typ e i] = ui



;



E






k




[l mo d



] = (W [l mo d




     

j


] + o())



where u is a right eigenvector of M, and the jump



qi



at the origin dep ends on the typ e i. The qi



are



as k ! .


_Proof._ We will use the formula (corresp onding to


j = 0)


X



just probabilities of extinction, so in the case of



B[ ] there are no jumps (all q



= 0), and each



conditional distribution wi


+



i


is strictly positive on







�k



; (6.2)



R



, by [Athreiya and Ney  , x V., Theorem



N






k



(a) =



(iv)]. (A detailed pro of of the p ositivity of w for


the single-typ e Galton{Watson pro cess app ears in


[Athreiya and Ney  , x I I., Theorem ]. See


also [Kesten and Stigum  , Lemma ].)


Now the random variables



k


          

a mo d k +


a�0 mo d


which is proved in [Lagarias and Weiss  , The

orem .].


We �rst establish recursions for the quantities







(k ) and (



�k



+





(k )



(



�k


)



N~ 


)



N~




 

Ek




[l mo d



j


]. The recursions are based on the b ot

Applegate and Lagarias: The Distribution of 3x + 1 Trees **205**



tom branching of the x + tree, which dep ends


on l mo d, and is as follows:



This yields w



(k ) =



w (k - ) +



one easily deduces






;




:



, from which


(6.4)




 

�r



(k ) =


(k ) =



��


+ O


��


+ O



�k


�k



l mo d


r


r


l mo d



j


j



j


l mo d


r


A


A


A


A


A



l mo d



j 

 


w


w



Now (.) follows for j = with



(l - ) mo d


r


 

 



j



: (6.5)



W [ mo d ] =



and W [ mo d ] =


j



For j - , let W [l mo d



] b e de�ned recursively



l  - ; ; ; mo d l  - ; mo d


This gives the recursion



in j as the unique solution to the system of linear


equations


        


W [l mo d



W [l mo d



j


] =



j


]




 

k




 


;



N



(a) = Nk 



           

            

(a) + (a mo d )Nk 

  


(a - )




 


: (6.6)



+ (l mo d )W [



(l - ) mo d


j        


j 

]



in which



] are known,



The quantities W [



(l - ) mo d



and this linear system has matrix I 


P, where



(l mo d ) :=



0 if l - ; ; ; mo d


if l   - ; mo d



P is a certain p ermutation matrix, which is clearly




 



 

P


j







invertible since (I 


P )



= I +



+ - - - .



is an indicator function for the presence of a branch


of the tree with edge lab el . Summing this recur

k +



Next, de�ne the quantities 

       


P +


[l mo d







;



k



sion over all a mo d



we get, for k - j - ,


j




 

Ek [l mo d


and set



k



j


] =


j




[l mo d


    

j    


W [l mo d



j


] + �k



] by


��


j


]







j







Ek




[l mo d



] = Ek - [l mo d



]




         

+ (l mo d )Ek - [



]: (6.3)



We claim that there are p ositive constants cj


that



(l - ) mo d



��




[



] := max


l �0 mo d






��k




[l mo d



]



:



k



If j - but - k < j then



such




 

k



j




    

] = Ek



k



j  

]:



E




[l mo d




[l mo d











j


[



] - cj



k

: (6.7)



The case j = must b e treated separately. The


recursions b ecome



�� k




  

Ek


  

Ek






k 



k 



[ mo d ] = E


[ mo d ] = E




[ mo d ];


[ mo d ] +



;



If so, then (.) follows.


For j = this holds for all k  - by (.), cho os






�k 


ing a suitable value for c



.



We prove (.) for j - by induction on j, where


for each j we verify it for all k by induction on



where (.) was used to obtain the last equation.












[ mo d ]



are de�ned recursively by



k - . The constants cj


        


We have E




[ mo d ] = =




    

and E




 












k 

:



=



=



, from which we deduce


          

  



 

]



cj



= max



cj  - ; max


�k �j



�� k [j







k



Ek




[l mo d ] = wl



(k )



Assume (.) is true for j - and all k . For j and



j . For


  

j 


for l = ; , in which w


recurrences




 - k < j, (.) holds by the de�nition of c


j - k, the recursions (.) give


        


+ (l mo d )�



�k - [l mo d



j



(k ) ob ey the


:



w


w



(k ) =


(k ) =



w


w



(k ) and w


(k - );


(k - ) +



�k [l mo d



j


] =



]



]



:




[



(l - ) mo d



k 

**206** Experimental Mathematics, Vol. 4 (1995), No. 3


In particular the recursions yield the inequality



**Corollary** **6.2.** Let D


j - , we have


+







��k



(k ) =


+











(k ). For each


j



N



��



�� k 


j  

[



�� k



k 


j


[ ] +




[



j


] 


�k


;



D


D



(k ) - Wj


    

(k ) - Wj



:= max


l �0 mo d


:= min


l �0 mo d



W [l mo d


W [l mo d



];


j


]:



This gives, by the induction hyp othesis,



]:


 


lim sup


k !


lim inf


k !
















- k 


cj 



 

cj



k 

+



�� k



j


[ ] 



- cj



since c



, completing the induction step.



j




- cj 


for any







(



j


] is O



_Proof._ Extreme values on leaf counts satisfy obvious


inequalities in relation to mean values. 

The limit j ! in Corollary . yields



(One can prove that



�� k [




   

(+")k


)



" - 0, by a similar argument.) 

j



+





+


:= lim sup Wj


j !


     


The densities W [l mo d



] are determined recur


D


D



+





(k ) - W


(k ) - W



:= lim inf Wj


j !


# +



;



sively by solving the linear system (.). For j = ,


we obtain


0



lim sup


k !


lim inf


k !



:


and W







W [ mo d ] =


W [ mo d ] =


W [ mo d ] =



; W [ mo d ] =


; W [ mo d ] =


; W [ mo d ] =



;


;


:






=


(6.8)




;



In order for Conjecture C


must satisfy


        


to hold, W



+



< : (6.10)



0 < W



< < W



We now show, for later use, that the quantities


j



W [l mo d


formula



] satisfy, for all j - , the mean value


X



This is unproved, but would follow from the Limit


Function Conjecture stated b elow.


                   

Table presents data on the extreme values Wj


+



and Wj


+



, as well as on the quantities


       

       - j



0



W [l mo d



j

] = : (6.9)



j          

         

l mo d j


l �0 mo d


This holds for j = by (.). For j - , summing


j



j




 

]�



�j



:= max


0 j       


W [l mo d


   


] - W [l


+



mo d



l �l



mo d



which b ound how fast W



are changing


j



j



and Wj



up (.) over all l mo d


X


j



we get


X



+


attaining Wj



as j ! . It also gives the quantities l mo d




   

and Wj


j   


, with l expressed in base ,


+



j 


W [l mo d



] =



mo d



]:



as well as l mo d



attaining �j



.



l mo d j


l �0 mo d



l


l 0



l 0


0



0


W [l


j 


mo d


�0 mo d



On comparing the values in Table with the ex


+







treme densities D



(k ) and D (k ) in Table , we see


+    


that by k = the values W



and W



seem to b e



Now (. ) follows by induction on j, b ecause its


left-hand side equals, by the equation just given,


X



accounting for nearly all of the observed variation


               


+







in D



(k ) and D






(k ). (Note that W


       


< D



();



this is not contradictory b ecause W



is an asymp


0


W [l



mo d



j 

j



] = :



j 


totic limit as k ! . However we must have







l 0


0



j 


l


l 0



mo d


�0 mo d








[l mo d



D



() - minl




 

E



](



)



.)



The data in Table suggest that the quantities


j



] may explain all the extremal varia


Using the quantities W [l mo d



] we can obtain



W [l mo d



asymptotic b ounds on the numb er of leaves in ex

tremal trees.



tion in leaf count sizes in an asymptotic sense. We


therefore prop ose the following conjecture.


Applegate and Lagarias: The Distribution of 3x + 1 Trees **207**






























|j|j �<br>minl (mod ) Wj|j +<br>maxl (mod ) Wj|j� +<br>maxl (mod ) j|
|---|---|---|---|
|<br><br><br><br><br><br><br><br> <br>0<br>|<br><br>0:<br><br><br>0:<br><br><br>0:<br><br><br>0:<br>0<br><br>0:0<br>0<br><br>0:0<br>00<br><br>0:	<br>00<br><br>0:	<br>00<br><br>0:	<br>00<br><br>0:	<br>00<br><br>0:	|<br><br>:<br>0<br><br>:<br>0<br><br>:	<br>00<br><br>:<br><br><br>:<br><br><br>:<br><br><br>:<br><br><br>:	0<br>0000<br><br>:0<br>00000<br><br>:<br>00000<br><br>:|{<br>0:<br><br><br>0:<br><br><br>0:0<br><br><br>0:0<br><br><br>0:0<br><br><br>0:<br><br><br>0:<br><br><br>0:0<br><br><br>0:0<br><br><br>0:0<br><br><br>0:0|



j


].



**Extremal Limit Conjecture.** D



(k ) and D


   


+



**TABLE 3.** Extreme densities W [l mo d


  


(k ) satisfy


  


martingale prop erty is that, for each residue class


j



+



and lim inf


k !



lim sup


k !



D



+


(k ) = W



D



(k ) = W



.




- mo d



,


E [Wj +



(� ) j - - - mo d



j


] = Wj



(� );



We observe that the recursion for W [l mo d



j


]



has a regular structure. These quantities interp o

late to a function de�ned almost everywhere on the


invertible -adic integers


    


which is equivalent to


X


j



j


]:


(6.12)



W [� + k 


mo d



j +


] = W [� mo d



Z



= f� Z



: - - or mo d g;


   


as we now show. We view Z



as a measure space



k =0


To establish (.), we de�ne



with the -adic measure - with �(Z


  


) = , so that


j      


j


]  - W [l mo d


j



j 


]:



X [l mo d



j


] := W [l mo d



�(Z



) =



.



P



**Theorem 6.3.** For �-almost al l - =


the limit



that for l mo d


j +



The recursion (.) for l mo d


j +



aj



Z



,



j =0



, subtracted from


j +


]


     


X [l mo d



] =



, gives




X [l mo d



j



] (6.11)



W


exists .


     
_Proof._ Let 


(� ) := lim


j !



W [� mo d


 -  


j



]



: (6.13)



+ (l mo d )X [



(l - ) mo d



We now prove by induction on j - that


X



(Z



) = is a prob


=



�, so that 


j +



j



mo d



j +


] = 0


(6.14)



] :=


j +



. The base case j = is veri�ed by



X [l + k 


ability measure. De�ne for j - the functions


   


A[l mo d


for all l mo d



k =0



Wj



: Z



! R by


Wj



direct computation, using (.). For the induction



(� ) := W [� mo d



j


];



j







step, (.) summed over l, l +


gives


         


and view fWj



: j - g as random variables on Z


 


with resp ect to 


. We claim that fWj



: j - g



A[l mo d



, and l + 

j



A[l mo d



j +


] =



j +


]



is a martingale with resp ect to the - -�elds fF


j



:



j



j - g with Fj



= fresidue classes mo d



g. The



+ (l mo d )A[



]



j




:



(l - ) mo d


**208** Experimental Mathematics, Vol. 4 (1995), No. 3


j







] vanishes by the



Since Z


that


and



The last term A[



(l - ) mo d



is compact, this conjecture also implies


+



W


W



induction hyp othesis, so the equation b ecomes the


invertible linear system



(� ) <


(� ) - 0:



W


W




  

j +


]



= 0:



(I 



  

P ) A[l mo d







= sup


   

 - Z


= inf



(� ) cannot


   


This gives (.). Substituting the de�nition of


j +



X [l mo d



] in (.) gives (.); hence fWj



:




           

          - Z


Since (.) and (.) imply that W



j - g is a martingale.


The mean value formula (. ) gives


Z



b e the constant function , we must have W


+



<



< W



, and (.0) follows. Thus the Limit Func






= E [W



tion Conjecture and the Extremal Limit Conjec

#




  

(� )d� (� ) =



E



jWj




 

j



j



] =



Wj




            

Z


for j - . Now the Martingale Convergence The

orem [Billingsley  , Theorem .] applies to



ture together imply Conjecture C



.



fWj



: j - g, so the theorem follows. 


We may de�ne the limit function W


  


by


W



(� ) = lim sup


j !




- Z


Here W



(� ) - 0 and the value + is allowed.



j



(� ) for all


]:



W [� mo d



The Martingale Convergence Theorem also gives


Z


           


(� ) d�



(� )



E [W



] =



W




 

Z


 



  

= E



jW







= E



jW




 

j



j



= : (6.15)


+



The data in Table suggest that �j


P


+



tends to 0



rapidly enough that


j



�j



<, in which case



j =0



W [� mo d


for all - Z



] would converge uniformly to W




. Therefore we prop ose:



**Limit Function Conjecture.** The function W


R is continuous and nonzero, and


j



: Z



(� )




!



W


     

for al l - Z .



(� ) = lim


j !



W [� mo d



]



If this conjecture is true, then taking the limit



as j ! in (.) shows that W


functional equation


      


(� ) satis�es the


       


W



(�) =



W



(�) + (� mo d )W



(



(� - ))



:



Finally, we note some resemblance of the recur

sion (.) to the Krasikov inequalities studied in


[Applegate and Lagarias  b].


**ACKNOWLEDGEMENT**


We are indebted to R. Pemantle for suggesting the


metho d used to prove Theorem .. We thank J.


A. Reeds and the referee for helpful comments.


**REFERENCES**


[Applegate and Lagarias  a] D. Applegate and J. C.


Lagarias, \Density b ounds for the x + problem, I:


Tree-search metho d", Math. Comp. ( ), {


.


[Applegate and Lagarias  b] D. Applegate and J. C.


Lagarias, \Density b ounds for the x + problem, I I:


Krasikov inequalities", Math. Comp. ( ), {


.


[Athreiya and Ney  ] K. B. Athreiya and P. E. Ney,


Branching Processes, Springer, New York,  .


[Billingsley   ] P. Billingsley, Probability and Mea

sure, Wiley, New York,   .


[Borovkov and Pfeifer  ] K. Borovkov and D. Pfeifer,


\Estimates for the Syracuse problem via a probabilis

tic mo del", preprint,  .


[Crandall  ] R. E. Crandall, \On the `x + '


problem", Math. Comp. ( ), { .


[Harris  ] T. E. Harris, The Theory of Branch

ing Processes, Springer, Berlin,  . Reprinted by


Dover, New York,  .



(6.16)


[Kesten and Stigum  ] H. Kesten and B. P. Stigum,


\A limit theorem for multidimensional Galton{


Watson pro cesses", Ann. Math. Stat. ( ),


{.


[Lagarias  ] J. C. Lagarias, \The x + problem


and its generalizations", Amer. Math. Monthly


( ), {.


[Lagarias and Weiss  ] J. C. Lagarias and A. Weiss,


\The x + problem: Two sto chastic mo dels", Ann.


Applied Prob. ( ),  {.


[Leavens and Vermeulen  ] G. Leavens and M. Ver

meulen, \x + search programs", Computers and


Mathematics, with Applications ( ), no. ,


 { .



Applegate and Lagarias: The Distribution of 3x + 1 Trees **209**


[Muller�  ] H. Muller,� \Das `n + ' Problem",


Mitteilungen Math. Ges. Hamburg ( ), {


.


[Rawsthorne  ] D. W. Rawsthorne, \Imitation of


an iteration", Math. Mag. ( ), {.


[Wagon  ] S. Wagon, \The Collatz problem", Math.


Intel ligencer ( ), {.


[Wirsching  ] G. J. Wirsching, \On a Markov chain


underlying the backwards Syracuse algorithm", Rev.


Roum. Math. Pure Appl. ( ), { .


[Wirsching  ] G. J. Wirsching, \The dynamical


system on the natural numb ers generated by the


n + function", Habilitationsschrift, Katholische


Universit�at Eichst�att,  .



David Applegate, AT&T Bell Lab oratories, 00 Mountain Avenue, Murray Hill, NJ 0  (david@research.att.com)


Je�rey C. Lagarias, AT&T Bell Lab oratories, 00 Mountain Avenue, Murray Hill, NJ 0  (jcl@research.att.com)


Received June 0,  ; accepted in revised form July,


