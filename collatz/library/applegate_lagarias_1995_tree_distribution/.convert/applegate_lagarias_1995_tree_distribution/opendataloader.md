# The Distribution of 3x 1 Trees

David Applegate and Jeffrey C. Lagarias

## CONTENTS

- 1. Introduction
- 2. 3x 1 Trees
- 3. Branching Process Models for 3x 1 Trees
- 4. Tail Probabilities for Leaf Count Distributions
- 5. Application to 3x 1 Branching Process Models
- 6. Average Leaf Counts and Conjecture C Acknowledgement References


Backwards iteration of the  x function starting from a ﬁxed integer a produces a tree of preimages of a. Let T

 a  denote this tree grown to depth k, and let T

k

 a  denote the pruned tree resulting from the removal of all nodes n mod . We previously computed the maximal and minimal number of leaves in T

k

 a  for all a mod and all k . Here we compare these data with predictions made using branching process models designed to imitate the growth of  x trees, developed in [Lagarias and Weiss 1992]. We derive rigorous results for the branching process models. The range of variation exhibited by the  x trees appears signiﬁcantly narrower than that of the branching process models. We also study the variation in expected leaf-counts associated to the congruence class of a mod

k

j

. This variation, when properly normalized, converges almost everywhere as j to a limit function on the invertible 3-adic integers.

## 1. INTRODUCTION

The well known  x  problem concerns the b ehav 

ior under iteration of the  x  function T Z Z

given by

T  n 

n if n mo d

  n if n mo d

The  x Conjecture asserts that  for each n

 k 

 n  equals it has now b een ver 

some iterate T

i ed for all n  Leavens and Vermeulen

For each n we call the minimal k such that

 k 

 n  the total stopping time of n and de 

T

note it  n   letting  n  if it is otherwise

unde ned 

The  x function is a deterministic pro cess

that apparently exhibits pseudorandom b ehavior 

It has b een extensively studied  see the surveys  La 

garias Mu  ller One approach to quan 

tify its apparent pseudorandomness is to consider

c

A K Peters  Ltd 

p er page

probabilistic mo dels for its b ehavior on a  random 

input  and then to compare mo del predictions with

empirical data  Any systematic discrepancies or

similarities uncovered may prove helpful in even 

tually establishing rigorous results 

We now review several probabilistic mo dels for

the  x  iteration  Consider taking input values n

k

on

drawn from the uniform distribution U

k

and examine the induced probability distribution

 j 

 n   for j k   for a  xed p ositive

on T

One can rigorously prove that  when

the successive iterates

T  n 

log

n

  k 

 n 

T

log

n

b ehave exactly like the tra jectory of a random walk

that takes i i d   indep endent  identically distrib 

uted  steps of size log or log with equal prob 

ability  Lagarias x This suggests that the

evolution of  x function iterates can b e mo d 

elled by a multiplicative random walk  in which

from an initial p oint X one multiplies by suc 

cessive i i d  random variables X

taking the val 

i

ues and with probability each  to obtain

Y

X X X

j

j

Such a mo del was  rst considered in  Crandall

and in more detail in  Rawsthorne

Wagon The analogue in this mo del of the

stopping time  X is the statistic  X

that for a random walk starting from X gives

the smallest value of J such that Y

For this

J

mo del the exp ected value is

E    X log log X

Recently Borovkov and Pfeifer gave a re 

 ned analysis showing that  X ob eys a cen 

tral limit theorem  that is  the scaled variables

 X

 X c log X

c  log X

(1.1)

in which c log and c c log

have distribution converging to the unit normal

distribution N as X Although this

mo del with n drawn from U

is rigorously proved

k

  k 

 n only

to approximate the distribution of T

for empirically it is found that the ap 

proximation seems go o d all the way up to

log Furthermore the agreement

with the central limit approximation is also

reasonably go o d  Thus this random walk mo del

app ears to accurately describ e  average  tra jecto 

ries of  x iterates 

Lagarias and Weiss have intro duced two

typ es of probabilistic mo dels intended to simulate

 extreme  tra jectories of  x iterates  that is 

those attaining the largest value of the quantity

k

 n  log n for all n

The  rst of these

mo dels is  the additive counterpart of a rep eated

k

multiplicative random walk  which takes

en 

tirely indep endent multiplicative random walks as

starting from

ab ove  with the n th such walk

n

X n  An analogous mo del statistic

to con 

k

sider is the maximum value of  n 

  log n over

n

k

For this mo del  the authors showed

n

that with probability one the values

tend to a

k

limit

as k in symb ols 

RW

 n 

n

lim sup

log n

n  

RW

with probability one  where

is the

RW

solution of a certain transcendental equation  This

mo del has the de ciency that it assumes indep en 

dence of tra jectories for di erent starting values

n and n This is not true of  x tra jectories 

they must coalesce  since  empirically  all tra jec 

tories reach

The second typ e of sto chastic mo del of  Lagarias

and Weiss is a branching pro cess mo del that

mimics backwards iteration of the  x function 

and that explicitly includes dep endencies among

tra jectories  Backwards iteration of the  x  map

is multiple valued  given an initial value a  it pro 

duces a tree T a  of preimages of a  The branching

pro cess mo dels construct  random  trees whose

structures imitate the structure of a  x tree

grown from a  random  starting p oint a  Lagarias

j

and Weiss presented an in nite family B  

for

j of increasingly re ned branching

pro cess mo dels  and proved that for these mo d 

els an analogue of the asymptotically largest value

of  n  log n as n is almost surely a con 

of the pre 

which coincides with the

stant

BP

RW

ceding paragraph  Finally they observed that the

existing empirical data for extremal tra jectories of

the  x function  computed up to in

 Leavens and Vermeulen is consistent with

the predictions made by these two typ es of mo d 

els 

This pap er studies extremal prop erties of ensem 

 a  is

bles of  x  trees of depth k  A  x  tree T

k

a ro oted  lab eled tree of depth k  representing the

j

 a  for j k  The inverse

inverse iterates T

map T  n  is multivalued 

T  n 

f ng if n or mo d

f n    n   g if n mo d

The ro ot no de a is at depth and a no de lab eled

n at level l of the tree is connected by an edge

to a no de lab eled T  n  at level l of the tree 

 We adopt a convention of  unrolling  any cycles

under T so that the same no de lab el may app ear

at di erent levels of the tree if a cycle is present  as

in Figure The formula ab ove for T  n  reveals

that the no des lab eled n mo d give rise only

to a linear chain of no des lab eled n mo d at

higher levels  It is convenient to remove all such

 a  consisting

no des and study a  pruned  tree T

k

of no des n mo d Figure presents some

 a  and T

 a  

examples of T

k

k

 a  and

We say that two pruned  x trees T

k

 b  have the same structure if they are isomor 

T

k

phic as ro oted trees by an isomorphism that pre 

serves no de lab els mo dulo Since the no de lab el

n mo d is determined by whether the lower level

no de T  n  that it comes from is n or   n

the congruence classes n mo d and T  n  mo d

su ce to determine n mo d From this  it easily

 a  is completely de 

follows that the structure of T

k

k  

Consequently there are

termined by a mo d

k

 a  

distinct pruned tree structures T

at most

k

The actual numb er R k  of distinct tree structures

is smaller but still grows exp onentially 

We study the extreme  maximum and minimum 

leaf counts N  k  and N  k  for the ensemble of

all such trees of depth k  In Section we present

empirical data for all k which app eared in

 Applegate and Lagarias     a   These data sug 

gest two conjectures concerning the asymptotic b e 

havior of the extreme leaf counts as k which

we call Conjecture C and the  stronger  Conjec 

ture C

We next ask  How well do rep eated trials of the

branching pro cess mo dels of  Lagarias and Weiss

repro duce these empirical  x data  We

j

note that only the mo dels B  

for j can b e

s s

s

s

s

s

s s

s

s

s

s

s

s

s

s

s

s

s

s

s

s

s

s i

i

s

s

s

s

 i  T  ii  T  iii  T

 a  and  pruned   x tree T

 a   No des n mo d are circled to indicate that

#### FIGURE 1.  x trees T

k

k

they have a preimage T  n  mo d and no des n mo d are indicated with a square 

reasonable mo dels  The mo dels B    and B    were

already shown in  Lagarias and Weiss x

to fail to assign the correct distribution of residue

classes mo d to the no de lab els  Besides this  and

more imp ortantly  B    and B    do not p ossess

the following  strict branching  prop erty of pruned

 x  trees  every pruned  x  tree branches after

at most four steps from any no de  B    and B   

can pro duce trees having arbitrarily long chains of

no des with no branching 

As far as one can tell  all the branching pro cess

j

mo dels B  

for j provide reasonable imita 

tions of the  x trees  Therefore in Section we

study the simplest of these mo dels  which is B    

We present data for k on the exp ected value

of extreme leaf counts for a  rep eated branching

pro cess  mo del that takes R k  indep endent tri 

als using the branching pro cess B      Recall that

R k  is the numb er of distinct tree structures of

depth k   These exp ected values for k app ear

consistent with Conjecture C  but exhibit larger

variability than that empirically observed for the

 x data up to k

In Sections and we present theoretical re 

sults ab out branching pro cess mo dels  First  in

Section we prove a result establishing for a large

class of branching pro cesses that there is a double 

exp onential drop o  of tail probabilities for values

of log N  k   where N  k  is the numb er of leaves

at depth k of the pro cess  Such results are  folk 

lore   and we are indebted to Robin Pemantle for

suggesting the metho d used to prove Theorem

Then  in Section we prove that the analogue of

Conjecture C is true for a rep eated branching pro 

cess mo del using B     We  nally prove that the

analogue of Conjecture C is false for this rep eated

branching pro cess mo del 

Thus we have uncovered a di erence b etween the

 x empirical data and the branching pro cess

mo del  the extreme leaf count statistics for the

actual  x  problem app ear to have a signi cantly

narrower range than that given by the branching

pro cess mo dels  This seems to b e the  rst evidence

found indicating that the  x function iterates

do not b ehave as randomly as p ossible sub ject to

 obvious  constraints 

Section returns to the study of extremal leaf

counts  We study the average numb er of leaves

 a   under the restriction a l

in pruned trees T

k

j

mo d

with l mo d This amounts to

sp ecifying the branching structure of the  rst j

 a   We prove that this ex 

levels of the tree T

k

j k

p ected value is asymptotic to W  l mo d

as

j

k where W  l mo d

is an explicitly com 

putable value  Theorem The variation in

j

W  l mo d

app ears to account for nearly all of

the variation in leaf sizes  and we conjecture that

lim sup

k  

lim inf

k  

k

N  k  sup

W  l mo d

l  j

k

N  k  inf

W  l mo d

l  j

j

j

j

We show  Theorem that W  l mo d

inter 

p olates to a function W  l  de ned almost every 

where on the invertible   adic integers

Z fl Z l or mo d  g 

We conjecture that W  l  is well de ned on all

of Z and is continuous and nonzero  Numerical

j

evidence concerning W  l mo d

seems to supp ort

Conjecture C

We remark that G  Wirsching has

recently intro duced other functions on Z asso ci 

ated to backwards iteration of the  x mapping 

We do not know if there is any relation b etween

these functions and the function W

## 2. 3x 1 TREES

In studying  x trees we follow  Applegate and

Lagarias     a   Assign to each a mo d the

 a  of depth k whose ro ot no de is

pruned tree T

k

lab eled a and whose other vertices at depth j for

j k corresp ond to lab els in the set fn n

 j 

 n  ag  Each no de lab eled n at

mo d and T

level j is connected to that lab eled T  n  at level

j see Figure The branching structure of the

s s

s

s

s

s

h

s

s

h

s

s s

s

s

h

h

s

s

s

s

s

s

s

s

s

s s

s

 i  T attains N  ii  T attains N

h

s s

s

s

s

s

FIGURE 2. Pruned  x trees  The nodes that have labels n mod are circled  such nodes have a

preimage n   n mo d in the corresp onding unpruned tree 

 a  is completely determined by the

pruned tree T

k

k  

value a mo d

 a  denote the numb er of leaves at depth

Let N

k

 a   and set

k of T

k

N  k  minfN

k

 a  a mo d

N  k  maxfN

k

 a  a mo d

k  

k  

a mo d  g 

a mo d  g 

Theorem of  Lagarias and Weiss showed

 a  averaged over all a

that the exp ected size of N

k

k  

mo d

with a mo d is

E N

k

 a  

k

(2.1)

In  Applegate and Lagarias     a  we prop osed

the following conjecture 

Conjecture C. Both N  k  and N  k  behave as

k   o    

as k

To test such a conjecture it is natural to examine

the normalized densities

D  k 

D  k 

k

N  k  

k

N  k  

which must necessarily satisfy D  k 

D  k  by Table gives empirical data for

k using the data from  Applegate and La 

garias     a  x These data supp ort Conjec 

ture C  and also app ear to supp ort the following

stronger conjecture 

|k R k  N  k  N  k <br><br>k<br><br>D  k  D  k <br><br>|
|---|
| |


TABLE 1. Normalized extreme values for  x

trees of depth k 

Conjecture C . There are positive constants C and

C such that

C D  k  D  k  C

for al l su ciently large k 

It even seems conceivable that D  k  and D  k 

have limiting values as k In Section we

give further evidence that seems to supp ort Con 

jecture C and the existence of limiting densities

as k

## 3. BRANCHING PROCESS MODELS FOR 3x 1 TREES

We consider the question  To what extent do the

j

branching pro cess mo dels B  

for j presented

in  Lagarias and Weiss accurately imitate the

b ehavior of  x trees  These mo dels are multi 

typ e Galton Watson pro cesses  Athreiya and Ney

Harris Recall that such a pro cess de 

scrib es the evolution of a p opulation of individuals

of several typ es over generations  where each indi 

vidual lives one generation  Each individual inde 

p endently gives rise to progeny in the next genera 

tion of several typ es according to a sp eci ed prob 

ability distribution  The branching pro cess tree

describ es the descendents of a single individual at

generation and level l of the tree includes all indi 

viduals in generation l  Edges connect individuals

to their progeny in the next generation  Such a

pro cess is completely describ ed by the probability

distribution of individuals of each typ e 

The multityp e Galton Watson branching pro 

cess B    has individuals of six typ es  one for each

congruence classes mo d that is nonzero mo d

They evolve as pictured in Figure Individuals

lab eled and evolve deterministically  hav 

ing one child of sp eci ed typ e  while individuals of

typ e or always have two children  one of sp eci 

 ed typ e  while the other s typ e can b e one of three 

with equal probability  Figure also has edge la 

b els re ecting whether T  n  is  n or   n

that is  whether T  n  is even or o dd  The edge

lab els are completely determined by the typ es of

the individuals at the two ends of the edge  hence

are determined by the Galton Watson pro cess 

The mo del B    p ermits an unambiguous assign 

ment of no de lab els to all no des of a branching pro 

cess tree  provided that a ro ot no de lab el is given 

If n is a no de lab el at level l and n is a no de it is

connected to at level l we assign n  n or n

according to whether the edge connecting n to n

is lab eled even or o dd  The Galton Watson pro 

cess with the no de lab els added and interpreted as

lo cations of the individuals on the line R b ecomes

a branching random walk  this is the term used for

these mo dels in  Lagarias and Weiss The

no de lab els are needed in that reference in order

that the branching pro cess can b e viewed as imi 

tating the growth of  x iterates  but they play

no role in this pap er 

Now let X

b e a random variable equal to the

k

numb er of leaves at depth k of a sample tree drawn

from the branching pro cess B     starting from a

s

s

 prob  each 

or

s s s

s s

s

A

A

A

A

A

A

A

A

A

A

A

A

s

s s

s

 prob  each 

or

s

A

A

A

A

A

A

s

FIGURE 3. Transitions of the branching process B     The parent  bottom  always yields a child by the map

n  n  edge lab el and it yields a child by the multivalued map n   n  edge lab el if n or

mo d

single individual of typ e drawn uniformly from the

set f    g  We are going to consider ex 

k

treme value statistics for the quantity

for

X

k

a sp eci ed numb er of rep eated indep endent draws

of such trees at depth k 

How many indep endent draws should one allow

in such a  rep eated branching pro cess  mo del  A

k

na  ve mo del is to take

draws  which corre 

k  

sp onds to allowing all residue classes a mo d

with a mo d An alternative is to take in 

stead the smaller numb er R k  of p ossible distinct

 x tree structures T  a  of depth k  The quan 

tities R k  still grow exp onentially in k  and based

on the data for k Applegate and Lagarias

estimated  empirically  that

  k

R k 

lim inf

k  

How do the data in Table compare with the

predictions from the branching pro cess mo del B    

To obtain as exact a numerical comparison with

Table as p ossible  we computed  for k the

quantities

E  N  k   E minfX

k

E  N  k   E maxfX

k

take R k  i i d  drawsg  

take R k  i i d  drawsg  

using the values of R k  from Table drawing

the ro ot no de uniformly from f    g  The

results app ear in Table

k

In this table  b oth D  k 

E  N  k   and

k

D  k 

E  N  k   exhibit some initial  uc 

tuations  and then D  k  app ears to steadily de 

crease with k  while D  k  app ears to steadily

increase with k  This contrasts with the analo 

gous quantities in Table which app ear to b e

roughly constant  If we computed these exp ected

k

values E  N  k   and E  N  k   using

draws

instead of R k  draws  the disagreement with Ta 

ble would b e even greater 

In Section we prove theoretical results concern 

ing the analogues of Conjectures C and C for the

branching pro cess mo del B     We prove that the

analogue of Conjecture C holds for these statistics 

using a result on tail probabilities for leaf count

|k E  N  k   E  N  k  <br><br>k<br><br>D  k  D  k <br><br>|
|---|
| |


TABLE 2. Expected values of the branching pro 

cess  The quantites E  N  k   are de ned in the

opp osite column  and calculated as explained in

the sidebar on the next page  The last two columns

k

E  N  k   

are de ned by D  k 

distributions for a general class of branching pro 

cesses  proved in Section We prove that the

analogue of Conjecture C do esn t hold  and that

D  k  and D  k  as k

## 4. TAIL PROBABILITIES FOR LEAF COUNT DISTRIBUTIONS

We consider multityp e Galton Watson pro cesses G

having n typ es of individuals  In such a pro cess an

individual of typ e i lives for exactly one time p e 

rio d t and gives rise to a set of progeny of various

typ es at time t We assume that G has a

nite mean matrix M  M

where M

i j   i j n

i j

gives the exp ected numb er of progeny of typ e j

pro duced by an individual of typ e i  We assume

that G is positively regular  which means that some

k

has all entries strictly p ositive  Under

p ower M

the p ositive regularity assumption the mean matrix

M has a maximal real eigenvalue of multiplicity

 k 

one  which we call the growth rate of G  Let N

i

denote the total numb er of individuals at time k of

a pro cess starting from a single individual of typ e i

at time We say that G has  nite second moments

if E N

for i n 

i

We prove b elow a result showing that the upp er

and lower tails of the logarithm of the leaf count

 k  of multityp e Galton Watson

distributions N

i

pro cesses have double exp onential decay in k as

k provided that the pro cesses satisfy some

mild extra conditions  which we now intro duce 

A multityp e Galton Watson pro cess is bounded ly

branching if there is an upp er b ound L on the num 

b er of progeny that an individual  of any typ e  can

have in one time p erio d  It is strictly branching if

an individual always has at least two progeny in

each time p erio d 

Theorem 4.1. Let G be a multitype Galton Watson

process with n types that is positively regular has

 nite mean matrix M with maximal real eigen 

value and is supercritical

- (i) If G is boundedly branching  there exist for any

r positive constants and depending on

r  such that

ProbfN

i

 k  r

k

g exp 

k

for i n and al l k

- (ii) If G is strictly branching and has  nite second


moments there exist for any r positive con 

stants and depending on r  such that

k

ProbfN

 k  r

i

g exp 

k

for i n and al l k

## REMARKS ON TABLE 2

Although a branching pro cess of the typ e we are considering has a double exp onential numb er of p ossible trees

i

at depth k  the E  N  k   entries in Table were computed in single exp onential time as follows  Let X

for

k

i mo d b e a random variable counting the numb er of leaves at depth k of a sample tree drawn from the

i

i

xg  Then the

x  ProbfX

branching pro cess B     starting from a single individual of typ e i  Let P  X

k

k

i

were computed from the recursion

distributions of X

and X

k

k

i

P  X

i

P  X

k

P  X

k

P  X

k

P  X

k

 i

x  P  X

k

x  if i

x 

X

 i

P  X

k

y  

x y 

x 

X

 i

P  X

k

y  

x y 

x  X

i mo d

i

P  X

k

x  

y 

y  P  X

y  P  X

P  X

k

k

k

P  X

y  P  X

y  P  X

y 

k

k

k

 t  of the numb er of leaves was then computed  Finally the cumulative

The cumulative distribution function f

k

R k 

R k 

 t 

distributions of the minimum and maximum of R k  draws were computed using f

 t  

and f

k

k

resp ectively  The entire computation to ok ab out minutes on a MHz MIPS R     pro cessor 

Before giving the pro of  we note that the conclu 

sion of either part of the theorem certainly re 

quire some extra restriction on the Galton Watson

pro cess G b eyond b eing p ositively regular and su 

p ercritical  Concerning  i   supp ose a single typ e

Galton Watson pro cess G has the probability p

m

of m o spring satisfying p

cm for large m

m

 so G has a  nite second moment   Then

k

ProbfN  k  r

k

g ProbfN r

g p

k

r

cr

 k

for su ciently large r  which violates the conclu 

sion in  i   Concerning  ii   if G is not strictly

branching  and p then

k

ProbfN  k  r

g  p

k

which violates the conclusion in  ii  

Proof. (i) Suppose that r is given  By hypothe 

sis there is a  nite b ound L for the maximum num 

b er of progeny that a single individual can have in

one time p erio d  The argument we give do es not

dep end on the typ e of the individual at time so

we omit explicit reference to it 

 i 

 k  denote the numb er of individuals of

Let N

typ e i at time k  and de ne the type vector v k 

at p erio d k by

v k   N  k   N  k   N

 n 

 k   

 i j 

 k k denote the numb er of indi 

Also let N

viduals of typ e j at p erio d k that are progeny

of an individual of typ e i at p erio d k 

k

Supp ose that N  k  r

We claim that there is

- a constant k dep ending on r and a constant


such that  for all k k there is some intermediate

time l with l k and a pair  i  j  of typ es

such that

with M

i j

 i 

 l 

N

k

(4.1)

and

 i j 

 l l   M

N

N

i j

 i 

 l   (4.2)

We argue by contradiction  and supp ose there were

no such time l  Set e and observe

that all the typ e vectors satisfy co ordinatewise the

inequality

v l   v l M

k

Le 

b ecause the  rst term on the right b ounds the con 

tribution to v l of individuals of typ e j at time

l that are progeny of those typ es i at time l for

which do esn t hold  while the second term on

the right b ounds the contribution from typ es i for

which do esn t hold  Iterating this inequality

for l k starting with v    e  we have

v k  L  

k

e

 I    M M

k

k

M

 where I is the identity   By Perron Frob enius

theory the matrix M has sp ectral radius and by

the p ositive regularity hyp othesis its set of eigen 

values on the circle jzj consists of a single

simple eigenvalue at z Therefore there is a

constant c with

k

eM

c

k

e 

Thus the preceding inequality for v k  yields

v k  c  k   L  

 k k

e 

hence

T

N  k  v k e

c n k   L  

 k k

p

r

If we therefore cho ose so that

k

this b ound contradicts N  k  r

provided that

k k proving the claim 

k

To b ound ProbfN  k  r

g it thus su ces to

b ound the probability of the event and

- o ccurring over all triples  i  j  l   Now the random

variable N

 i j 

 l l is a sum of N

 i 

 l  inde 

- p endent draws from an integer valued probability


distribution fp

g  where p

is the probability that

m

m

an individual of typ e i on G has exactly m progeny

of typ e j  By de nition the distribution fp

g has

m

exp ected value E p  M

and we also know

i j

for all m L  Now we can ap 

that p

m

ply Cherno   s theorem  as quoted in  Lagarias and

 i 

Weiss p  with N

 l  draws to obtain

the b ound

ProbfN

 i j 

 i 

 l l   E p N

exp  N

 l g

 i 

 l    (4.3)

where g      E p   with

n

g a  sup

  R

L

X

a log

p

m  

o

m 

e

m

We check that Certainly g a  by

taking ab ove  and the strict convexity of

L

X

log

m  

m 

p

e

m

allows one to check that for a E p  the minimizer

on the right side is not at hence

Now combining and we get

k

ProbfN  k  r

g n k exp 

k

valid for k k Decreasing and towards as

necessary  we obtain the conclusion of part  i  

(ii) Suppose that r is given  The assumption

that the pro cess is strictly branching guarantees

t

 t 

for all t and i n  Now

that N

i

view a tree of depth k as consisting of a ro oted tree

of depth t that has N  t  subtrees  each of depth

l k t  growing from each of its leaves  All

of these subtrees grow indep endently  and each of

k

them can have at most r

leaves  b ecause the whole

k

leaves by hyp othesis  Using the fact

tree has r

t

 t 

for all t we obtain the b ound

that N

i

k

ProbfN

 k  r

g

i

k

 Probfdepth l subtree has r

 t 

N

leavesg 

i

k

max

fProbfN

 l  r

j

  j n

t

gg 

(4.4)

We cho ose t k for a small and wish to

b ound the probability that a tree of depth l

k

  k has no more than r

leaves  Since M is

p ositively regular and second moments exist  the

Kesten Stigum theorem  Kesten and Stigum

Theorem applies to give p ositive constants u

i

such that

E N

 l    u

i

i

l

o     

as l (4.5)

Furthermore  by the  nite second moment assump 

tion  there is a  nite upp er b ound on the second

l

 l   

valid for all l  Harris

moment of N

i

Theorem Hence by Chebyshev s inequality

there is a constant such that

ProbfN

 l  E N

 l  g

i

i

for all l and i n  To apply this in it

k

su ces to arrange that E N

 l   r

Now

i

implies that there is a p ositive constant c such

that for i n 

E N

 l   c

i

l

for all l Write r

c

with c and

cho ose

l ck log  c

the p oint b eing that with this choice we have

E N

 l   c

j

l

k

r

for j n  the last inequality dep ending on the

fact that Thus  for j n  we get

k

ProbfN

 l  r

j

g  ProbfN

 l  E N

 l  g

j

j

for all l Setting exp  we get from

that

k

ProbfN  k  r

g exp 

k l

exp  c c

exp 

i k

k

with and

## 5. APPLICATION TO 3x 1 BRANCHING PROCESS MODELS

We consider now a  rep eated branching pro cess 

mo del in which the mo del B    is grown to depth

k  making S k  indep endent trials  The statistics

that we are interested in are the minimum and

maximum of the numb er of leaves over these S k 

trials  We are interested in the case that S k 

grows exp onentially in k  so we consider S k 

k

- b 


c  where is a  xed constant  The relevant

random variables are

N  k  minfX

k

N  k  maxfX

k

take b 

k

c i i d  draws from B   g 

take b 

k

c i i d  draws from B   g 

k

The scaled random variables

N  k   and

k

N  k  are analogous to D  k   and D  k 

in Table

We  rst prove that an analogue of Conjecture C

holds for this  rep eated branching pro cess  mo del

using B    

Theorem 5.1. For any  xed with probability

one the branching process B    has

  k

N  k  

lim

k  

  k

N  k  

lim

k  

Proof. The process has mean matrix

Typ e

M

Typ e

| |
|---|


(5.1)

with left eigenvector v and M

has p ositive entries so B    is p ositively regular 

compare  Lagarias and Weiss Theorem

It is certainly bounded ly branching  so part  i  of

Theorem applies to give  for r

k

Probf N  k  r

g

k

exp 

k

k

k

exp 

converges  we con 

P

Since

k  

clude that  with probability one 

  k

N  k  

lim sup

k  

(5.2)

The key p oint of the pro of concerns the strict

branching prop erty  Although B    is not strictly

branching  rep eated application of it for four time

p erio ds is  This is easy to check using the branch 

ing data in Figure The rep eated branching pro 

cess G B    has mean matrix M which has

growth rate and it has  nite second moments

since it is b oundedly branching  Now part  ii  of

Theorem applies to G  to show that

k

Probf N   k  r

g

k

exp 

k

for any r As in the argument ab ove  we

conclude that  with probability one 

lim inf

k  

  k

N   k  

i

Since N  k  N  k i 

N  k  for i we

conclude that  with probability one 

lim inf

k  

  k

N  k  

Combining this with and using the fact that

N  k  N  k  in any sampling of trees  we con 

  k

  k

N  k  

N  k  

clude that lim

and lim

b oth

k  

k  

exist and equal with probability one 

Remark. This proof applies to all the branching pro 

j

cess mo dels B  

with j b ecause all the pro 

j

cesses B  

have the strict branching prop erty

for j It do es not apply to the branching pro 

cesses B    and B     b ecause they have no iterate

p ossessing the strict branching prop erty  In fact

the lower b ound is false for B    and B   

whenever

We now show that the analogue of Conjecture C

is false for the  rep eated branching pro cess  mo del

using B    

Theorem 5.2. For any  xed the branching

process B    has

lim

k  

lim

k  

k

N  k 

k

N  k 

for m mo d enumerate the num 

Proof. Let W

m

k

b er of leaves of typ e m of a random tree of depth k

drawn from B     with ro ot no de drawn uniformly

from f    g  Set

W

k

 W

k

W

k

W

k

W

k

W

k

W

k

so that X

W

W

W

W

W

W

k

k

k

k

k

k

k

denote the probability distribution of the

Let w

k

k

random vector

Now E X log X

W

k

hence the Kesten Stigum theorem applies to show

that the distributions w

converge weakly to a lim 

k

iting distribution w which is of the form

w w v 

where v is a constant vector and w is a one dimen 

sional p ositive random variable that is absolutely

continuous  except for a p ossible jump at the ori 

gin   The jump at the origin represents the proba 

bility of extinction   Furthermore v is the  unique 

left eigenvector corresp onding to the maximal real

eigenvalue of the mean matrix M of the Galton 

Watson pro cess  in our case M is given in

and v e

The conditional distribution

w

i

fw j initial typ e ig

has exp ectation

E w j initial typ e i  u

i

where u is a right eigenvector of M and the jump

at the origin dep ends on the typ e i  The q

are

q

i

i

just probabilities of extinction  so in the case of

B    there are no jumps  all q

and each

i

conditional distribution w

is strictly positive on

i

R by  Athreiya and Ney x V    Theorem

  iv     A detailed pro of of the p ositivity of w for

the single typ e Galton Watson pro cess app ears in

 Athreiya and Ney x I I    Theorem See

also  Kesten and Stigum Lemma

Now the random variables

k

N  k  and

k

N  k 

sample values in the tails of the distributions w

k

that is  values that lie outside any  xed region

in the cumulative distribution for large

enough k  Since the w

converge weakly to w it

k

follows from the strict p ositivity of w on R that 

as k we have

k

N  k 

k

N  k 

Theorem follows 

## 6. AVERAGE LEAF COUNTS AND CONJECTURE C

We return to the study of  x trees  and study

 uctuations in the leaf counts of such trees caused

by the branching pattern at the base of the tree  in

its  rst j levels  That is  we estimate the exp ected

 a  whose ro ot no de

size of pruned  x trees T

k

j

lies in a  xed congruence clase l mo d

This

exp ected value is

E

k

 l mo d

for j

X

j j  k   

k  

a mo d

j

a l mo d

 a 

N

k

Theorem 6.1. For each j and l mod there

j

is a positive constant W  l mo d

such that

E

k

 l mo d

j

 W  l mo d

j

o    

k

(6.1)

as k

Proof. We will use the formula  corresponding to

j

X

N

k

k  

a mo d

a    mo d

 a 

k

k

(6.2)

which is proved in  Lagarias and Weiss The 

orem

We  rst establish recursions for the quantities

j

 l mo d

The recursions are based on the b ot 

E

k

tom branching of the  x tree  which dep ends

on l mo d and is as follows 

 l mo d

j

r

r

l mo d

j

j

  l mo d

 l mo d

r

r

A

A

A

A

A

r

j

l mo d

j

l mo d l mo d

This gives the recursion

N

k

 a  N

k

  a    a mo d   N

k

  a

in which

  l mo d

if l mo d

if l mo d

is an indicator function for the presence of a branch

of the tree with edge lab el Summing this recur 

k  

we get  for k j

sion over all a mo d

E

k

 l mo d

j

E

k

  l mo d

j

  l mo d   E

k

  l mo d

j

(6.3)

If j but k j then

E

k

 l mo d

j

E

k

 l mo d

k

The case j must b e treated separately  The

recursions b ecome

E

k

E

k

mo d E

k

mo d E

k

mo d

mo d

k

where was used to obtain the last equation 

We have E mo d and E mo d

from which we deduce

 l mo d w

 k 

E

l

k

k

for l in which w  k  and w  k  ob ey the

recurrences

w  k  w  k

w  k  w  k

This yields w  k  w  k from which

one easily deduces

w  k  O

w  k  O

k

k

Now follows for j with

(6.4)

W mod and W mod (6.5)

j

For j let W  l mo d

b e de ned recursively

in j as the unique solution to the system of linear

equations

W  l mo d

j

W   l mo d

j

  l mo d   W   l mo d

j

(6.6)

j

The quantities W   l mo d

are known 

and this linear system has matrix I P where

P is a certain p ermutation matrix  which is clearly

invertible since  I P I P P

j

 l mo d

by

Next  de ne the quantities

k

E

k

 l mo d

j

W  l mo d

j

 l mo d

k

j

k

and set

k

j

max

l    mo d

 l mo d

k

j

We claim that there are p ositive constants c

such

j

that

k

j

(6.7)

c

k

j

If so  then follows 

For j this holds for all k by cho os 

ing a suitable value for c

We prove for j by induction on j  where

for each j we verify it for all k by induction on

are de ned recursively by

k The constants c

j

c

j

max  c

j

max

  k j

k

j

k

Assume is true for j and all k  For j and

k j  holds by the de nition of c

For

j

j k  the recursions give

 l mo d

k

j

k

  l mo d

  l mo d

j

k

  l mo d

j

In particular the recursions yield the inequality

k

j

k

j

k

j

This gives  by the induction hyp othesis 

k

j

c

j

k

c

j

k

c

j

k

completing the induction step 

since c

 c

j

j

     k

j

 One can prove that

is O

for any

k

by a similar argument  

j

The densities W  l mo d

are determined recur 

sively by solving the linear system For j

we obtain

W mo d W mo d

W mo d W mo d

W mo d W mo d

### (6.8)

We now show  for later use  that the quantities

j

W  l mo d

satisfy  for all j the mean value

formula

X

j

j

l mo d

l    mo d

W  l mo d

j

(6.9)

This holds for j by For j summing

j

up over all l mo d

we get

X

j

l mo d

l    mo d

W  l mo d

j

X

j

l mo d

l mo d

W  l mo d

j

Now follows by induction on j  b ecause its

left hand side equals  by the equation just given 

X

j

j

l mo d

l mo d

W  l mo d

j

j

Using the quantities W  l mo d

we can obtain

asymptotic b ounds on the numb er of leaves in ex 

tremal trees 

Corollary 6.2. Let D  k 

j we have

k

N  k   For each

D  k  W

lim sup

j

k  

D  k  W

lim inf

j

k  

max

l    mo d

min

l    mo d

W  l mo d

W  l mo d

j

j

Proof. Extreme values on leaf counts satisfy obvious

inequalities in relation to mean values 

The limit j in Corollary yields

D  k  W lim sup

lim sup

W

j

k  

j  

D  k  W lim inf

lim inf

W

j

k  

j  

In order for Conjecture C to hold  W and W

must satisfy

### W W (6.10)

This is unproved  but would follow from the Limit

Function Conjecture stated b elow 

Table presents data on the extreme values W

j

and W

as well as on the quantities

j

j

max

j

l l mo d

W  l mo d

j

W  l mo d

j

which b ound how fast W

and W

are changing

j

j

j

as j It also gives the quantities l mo d

with l expressed in base

and W

attaining W

j

j

j

as well as l mo d

attaining

j

On comparing the values in Table with the ex 

treme densities D  k  and D  k  in Table we see

that by k the values W and W seem to b e

accounting for nearly all of the observed variation

in D  k  and D  k    Note that W D

this is not contradictory b ecause W is an asymp 

totic limit as k However we must have

E  l mo d

D min

l

The data in Table suggest that the quantities

j

W  l mo d

may explain all the extremal varia 

tion in leaf count sizes in an asymptotic sense  We

therefore prop ose the following conjecture 

|j|min l  mo d<br><br>j<br><br>W<br><br>j|max l  mo d<br><br>j<br><br>W<br><br>j<br><br>|max l  mo d<br><br>j<br><br>j|
|---|---|---|---|
| | | | |


TABLE 3. Extreme densities W l mod

j

## Extremal Limit Conjecture. D  k  and D  k  satisfy

D  k  W and lim inf

D  k  W

lim sup

k  

k  

j

We observe that the recursion for W  l mo d

has a regular structure  These quantities interp o 

late to a function de ned almost everywhere on the

invertible   adic integers

Z f  Z or mo d  g 

as we now show  We view Z as a measure space

with the   adic measure with   Z so that

  Z

Theorem 6.3. For   almost all

the limit

P

a

j

j  

j

Z

W lim

W mo d

j  

j

(6.11)

exists

Proof. Let so that  Z is a prob 

ability measure  De ne for j the functions

Z R by

W

j

W

j

W mo d

j

and view fW

j  g as random variables on Z

j

with resp ect to We claim that fW

j  g

j

is a martingale with resp ect to the    elds fF

j

j

j  g with F

fresidue classes mo d

g  The

j

martingale prop erty is that  for each residue class

j

mo d

E W

j  

j mo d

j

which is equivalent to

W

j

X

W k

k  

j

mo d

j  

To establish we de ne

X  l mo d

j

W  l mo d

j

W mo d

j

(6.12)

W  l mo d

j

The recursion for l mo d

j  

that for l mo d

gives

j

subtracted from

X  l mo d

j  

X   l mo d

j  

  l mo d   X    l mo d

j

(6.13)

We now prove by induction on j that

A l mo d

j  

X

X  l k

k  

j

mo d

j  

(6.14)

j  

for all l mo d

The base case j is veri ed by

direct computation  using For the induction

j

j

step  summed over l  l

and l

gives

A l mo d

j  

A  l mo d

j  

  l mo d   A    l mo d

j

j

The last term A    l mo d

vanishes by the

induction hyp othesis  so the equation b ecomes the

invertible linear system

 I P A l mo d

j  

This gives Substituting the de nition of

j  

X  l mo d

in gives hence fW

j

j  g is a martingale 

The mean value formula gives

E jW

j E W

j

j

Z

Z

   d 

W

j

for j Now the Martingale Convergence The 

orem  Billingsley Theorem applies to

fW

j  g  so the theorem follows 

j

We may de ne the limit function W for all

Z by

W lim sup

W mo d

j  

j

Here W and the value is allowed 

The Martingale Convergence Theorem also gives

E W Z

Z

W d 

E jW j E jW j (6.15)

The data in Table suggest that

tends to

j

P

rapidly enough that

in which case

j

j  

j

would converge uniformly to W

W mo d

for all Z Therefore we prop ose 

## Limit Function Conjecture. The function W Z

R is continuous and nonzero  and

W lim

W mo d

j  

j

for al l Z

If this conjecture is true  then taking the limit

as j in shows that W satis es the

functional equation

W W mo d   W

(6.16)

Since Z is compact  this conjecture also implies

that

and

W

W sup

  Z

W inf

  Z

W

Since and imply that W cannot

b e the constant function we must have W

W and follows  Thus the Limit Func 

tion Conjecture and the Extremal Limit Conjec 

ture together imply Conjecture C

Finally  we note some resemblance of the recur 

sion to the Krasikov inequalities studied in

 Applegate and Lagarias     b  

## ACKNOWLEDGEMENT

We are indebted to R  Pemantle for suggesting the

metho d used to prove Theorem We thank J 

A  Reeds and the referee for helpful comments 

## REFERENCES

-  Applegate and Lagarias     a  D  Applegate and J  C 

Lagarias   Density b ounds for the  x problem  I 

Tree search metho d   Math  Comp 

-  Applegate and Lagarias     b  D  Applegate and J  C 


Lagarias   Density b ounds for the  x  problem  I I 

Krasikov inequalities   Math  Comp 

 Athreiya and Ney K  B  Athreiya and P  E  Ney 

Branching Processes  Springer  New York 

 Billingsley P  Billingsley  Probability and Mea 

sure  Wiley  New York 

 Borovkov and Pfeifer K  Borovkov and D  Pfeifer 

 Estimates for the Syracuse problem via a probabilis 

tic mo del   preprint 

 Crandall R  E  Crandall   On the   x

problem   Math  Comp 

 Harris T  E  Harris  The Theory of Branch 

ing Processes  Springer  Berlin  Reprinted by

Dover  New York 

 Kesten and Stigum H  Kesten and B  P  Stigum 

 A limit theorem for multidimensional Galton 

Watson pro cesses   Ann  Math  Stat 

 Lagarias J  C  Lagarias   The  x problem

and its generalizations   Amer  Math  Monthly

 Lagarias and Weiss J  C  Lagarias and A  Weiss 

 The  x problem  Two sto chastic mo dels   Ann 

Applied Prob 

 Leavens and Vermeulen G  Leavens and M  Ver 

meulen    x search programs   Computers and

Mathematics  with Applications no 

 Mu  ller H  Mu  ller   Das   n Problem  

Mitteilungen Math  Ges  Hamburg

 Rawsthorne D  W  Rawsthorne   Imitation of

an iteration   Math  Mag 

 Wagon S  Wagon   The Collatz problem   Math 

Intel ligencer

 Wirsching G  J  Wirsching   On a Markov chain

underlying the backwards Syracuse algorithm   Rev 

Roum  Math  Pure Appl 

 Wirsching G  J  Wirsching   The dynamical

system on the natural numb ers generated by the

 n function   Habilitationsschrift  Katholische

Universit at Eichsta tt 

David Applegate  AT T Bell Lab oratories  Mountain Avenue  Murray Hill  NJ  david research att com 

Je rey C  Lagarias  AT T Bell Lab oratories  Mountain Avenue  Murray Hill  NJ  jcl research att com 

Received June accepted in revised form July

