ISRAELJOURNALOFMATHEMATICS168(2008),53–91
DOI:10.1007/s11856-008-1056-4
POWERS OF RATIONALS MODULO 1
AND RATIONAL BASE NUMBER SYSTEMS∗
BY
Shigeki Akiyama
Department of Mathematics, Niigata University, Japan
e-mail: akiyama@math.sc.niigata-u.ac.jp
AND
Christiane Frougny
LIAFA, UMR 7089 CNRS
and
Universit´e Paris 8, France
e-mail: Christiane.Frougny@liafa.jussieu.fr
AND
Jacques Sakarovitch
LTCI, UMR 5141, CNRS / ENST,
46, rue Barrault, 75634 Paris Cedex 13, France
e-mail: sakarovitch@enst.fr
ABSTRACT
A new method for representing positive integers and real numbers in a
rationalbaseisconsidered. Itamountstocomputingthedigitsfromright
to left, least significant first. Everyinteger has a unique expansion. The
setofexpansionsoftheintegersisnotaregularlanguagebutnevertheless
addition can be performed by a letter-to-letter finite right transducer.
Everyrealnumberhasatleastonesuchexpansionandacountableinfinite
number of them have more than one. We explain how these expansions
can be approximated and characterize the expansions of reals that have
twoexpansions.
Theresultsthatwederivearepertinentontheirownandalsoasthey
relatetootherproblemsincombinatorics andnumber theory. Afirstex-
ampleisanewinterpretationandexpansionoftheconstantK(p)fromthe
so-called “Josephus problem.” More important, these expansions in the
base p allowustomakesomeprogressintheproblemofthedistribution
q
ofthefractionalpartofthepowersofrationalnumbers.
∗ Work partially supported by the CNRS/JSPS contract 13 569, and by the “ACI
Nouvelles Interfaces desMath´ematiques”, contract 04 312.
April 7, 2006 and in revised form January 7, 2007
53

54 S. AKIYAMA, CH. FROUGNY AND J. SAKAROVITCH Isr. J.Math.
1. Introduction
Thedistributionmodulo1ofthe powersofarationalnumber,indeedtheprob-
lem of proving whether they form a dense set or not, is a frustrating ques-
tion: “This very old problem of Pisot and Vijayaraghavanis still unanswered”
writes Michel Mend´es France in [16] and he goes on: “Pisot, Vijayaraghavan
and Andr´e Weil did however show that there are infinitely many limit points”
(cf.[25],forinstance.) Withthisproblemasabackground,Mahleraskedin[15]
whether there exists a nonzero real z such that the fractional part of z(3/2)n
for n = 0,1,... fall into [0,1/2[. It is not known whether such a real, called
Z-number, does exist but Mahler showed that the set of Z-numbers is at most
countable. HisproofisbasedonthefactthatthefractionalpartofaZ-number
(if it exists) has an expansion in base 3/2 which is entirely determined by its
integral part.
Inthispaper,weintroduceandstudyanewmethodforrepresentingpositive
integers and real numbers in the base p, where p>q >2 are coprime integers.
q
WhilethisnewmethoddoesnotsolveMahler’soriginalproblem,itshedsanew
light on the question and allows us to make some progress on the commonly
studied generalization of Mahler’s problem — as we explain at the end of this
introduction.
The idea of nonstandard representation systems of numbers is far from be-
ing original and there have been extensive studies of these, from a theoretical
standpointaswellasforimprovingcomputationalgorithms. Itisworth(briefly)
recalling first the main features of these systems in order to clearly put in per-
spective and in contrastthe results we have obtained on rationalbase systems.
Many nonstandard numeration systems have been considered in the litera-
ture: [13,Vol.2,Chap.4]or[14,Chap.7],forinstance,giveextensivereferences.
Representation in integer base with signed digits was popularized in computer
arithmeticbyAvizienis[2]andcanevenbefoundearlierinaworkofCauchy[4].
Whenthebaseisanonintegerrealnumberβ >1,anynonnegativerealnumber
is given an expansion on the canonical alphabet {0,1,...,bβc} by the greedy
algorithm of R´enyi [21]; a number may have several β-representations on the
canonical alphabet, but the greedy one is the greatest in the lexicographical
order. Thesetofgreedyβ-expansionsofnumbersof[0,1[isshift-invariant,and

| Vol.168,2008 |     | RATIONAL BASE | NUMBER SYSTEMS |     |     | 55  |
| ------------ | --- | ------------- | -------------- | --- | --- | --- |
its closure forms a symbolic dynamical system called the β-shift. The proper-
ties of the β-shift are well-understood, using the so-called “β-expansion of 1”,
see [18, 14].
When β is a Pisot number1, the β number system shares many properties
withtheintegerbasecase: thesetofgreedyrepresentationsisrecognizablebya
finite automaton; the conversionbetween two alphabets of digits (in particular
| addition) | is realized | by a finite transducer | [10]. |     |     |     |
| --------- | ----------- | ---------------------- | ----- | --- | --- | --- |
In this work, we first define the p-expansion of an integer N: it is a way of
q
writingN inthebase p byanalgorithmwhichproducesleastsignificantdigits
q
| first. We | prove |     |     |     |     |     |
| --------- | ----- | --- | --- | --- | --- | --- |
Theorem 1: Every non-negative integer N has a p-expansion which is an
q
p-representation
| integer | representation. | It is the unique | finite |     | of N. |     |
| ------- | --------------- | ---------------- | ------ | --- | ----- | --- |
q
The p-expansions are not the p-representations that would be obtained by
|     | q   | q   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
p.
the classical “greedy algorithm” in base They are written on the alpha-
q
A∗
bet A = {0,1,...,p − 1}, and not every word of is admissible. These
p-expansions
share some properties with the expansions in an integer base —
q
digit set conversion is realized by a finite automaton, for instance — and are
completely different as far as other aspects are concerned. Above all, the set
p-expansions
Lp of all is not a regular language (not even a context-free one).
| q   | q   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
Byconstruction,thesetLp isprefix-closedandanyelementcanbeextended
q
(to the right) in Lp. Hence, Lp is the set of labels of the finite paths in an
|     |     | q q |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
infinite subtree Tp of the infinite full p-ary tree of the free monoid A∗. The
q
treeTp containsamaximalinfinitewordtp —maximalinthelexicographicor-
| q   |     |     | q   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
dering—whosenumericalvalueisωp. WeconsiderthesetofinfinitewordsWp,
|         |             |                   | q             |                |              | q   |
| ------- | ----------- | ----------------- | ------------- | -------------- | ------------ | --- |
|         | ofAN,       |                   |               |                | p-expansions |     |
| subset  | that        | labelthe infinite | paths ofTp as | the admissible |              |     |
|         |             |                   | q             |                | q            |     |
| of real | numbers and | we prove          |               |                |              |     |
p-expansion,
| Theorem | 2: Every | real in [0,ωp] | has exactly one |     | but | for an |
| ------- | -------- | -------------- | --------------- | --- | --- | ------ |
|         |          |                | q               | q   |     |        |
infinite countable subset of reals which have more than one such expansion.
p-expansions.
| If p>2q−1 | then | no real has more | than two |     | It is noteworthy |     |
| --------- | ---- | ---------------- | -------- | --- | ---------------- | --- |
q
p-expansioniseventuallyperiodicandthusinparticular—and
aswellthatno
q
in contrast with the expansion of reals in an integer base — no p-expansion
q
ends with 0ω or, which is the same, is finite. This is a very remarkable feature
1
Analgebraicinteger>1whoseGaloisconjugates arealllessthan1inmodulus.

| 56  | S. AKIYAMA, | CH. | FROUGNY | AND J. SAKAROVITCH |             | Isr. J.Math. |
| --- | ----------- | --- | ------- | ------------------ | ----------- | ------------ |
| p   |             |     |         |                    | p-expansion |              |
of the number system for reals and we explain how the of a real
| q      |                 |     |                      |     | q   |     |
| ------ | --------------- | --- | -------------------- | --- | --- | --- |
| number | can be computed | (in | fact, approximated). |     |     |     |
p-expansions
We shall give here two examples of the relations of the of reals
q
with other problems in combinatorics and number theory. The first one is the
so-called “Josephus problem” in which a certain constant K(p) is defined (cf.
[17, 11, 24]) which is a special case of our constant ωp (with q = p−1) and
q
| this definition | yields | a new method | for | computing K(p). |     |     |
| --------------- | ------ | ------------ | --- | --------------- | --- | --- |
The connection with the second problem, namely, the distribution of the
powersof a rationalnumber modulo 1 with whichwe opened this introduction,
is even more striking. In order to describe this connection, let us first set the
| framework | of this deeply | intriguing | problem.2 |     |     |     |
| --------- | -------------- | ---------- | --------- | --- | --- | --- |
{θn}
Koksma proved that for almost every real number θ > 1 the sequence
is uniformely distributed in [0,1], but very few results are known for specific
valuesofθ. Oneoftheseisthatifθ isaPisotnumber,thenthe abovesequence
| converges | to 0 if we identify | [0,1[ | with | R/Z. |     |     |
| --------- | ------------------- | ----- | ---- | ---- | --- | --- |
p n
Experimental results show that the distribution of for coprime pos-
q
>
itive integers p > q 2 looks more “chaotic” than the distribution of the
(cid:8)(cid:0) (cid:1) (cid:9)
fractional part of the powers of a transcendental number like e or π (cf. [26]).
The next stepinattackingthis problemhasbeento fix the rational p andto
q
| study the | distribution | of the sequence |     |     |     |     |
| --------- | ------------ | --------------- | --- | --- | --- | --- |
n
p
|     |     | f   | (z)=     | z                          |     |     |
| --- | --- | --- | -------- | -------------------------- | --- | --- |
|     |     |     | n        | q                          |     |     |
|     |     |     | (cid:26) | (cid:18) (cid:19) (cid:27) |     |     |
according to the value of the Once again, the sequence f (z) is uniformly dis-
n
tributed for almost all z >0, but nothing is known for specific values of z.
Inthesearchforz’sforwhichthesequencef (z)isnotuniformlydistributed,
n
and as already explained, Mahler considered those for which the sequence is
eventually contained in 0,1 . Mahler’s notation is generalized as follow: let I
2
be a (strict) subset of 0,1 — indeed I will be a finite union of semi-closed
(cid:2) (cid:2)
| intervals | — and write |     |     |     |     |     |
| --------- | ----------- | --- | --- | --- | --- | --- |
(cid:2) (cid:2)
p n
|          | Zp I =          | z ∈R:       | z                 | stays eventually | in I    | .   |
| -------- | --------------- | ----------- | ----------------- | ---------------- | ------- | --- |
|          | q               |             | q                 |                  |         |     |
|          |                 |             | (cid:26)          | (cid:27)         |         |     |
|          | (cid:0) (cid:1) | n           | (cid:16) (cid:17) |                  |         | o   |
| Mahler’s | problem is to   | ask whether | Z3                | 0,1 is empty     | or not. |     |
2
2
|     |     |     |     | (cid:0)(cid:2) (cid:2)(cid:1) |     |     |
| --- | --- | --- | --- | ----------------------------- | --- | --- |
2
Thispresentation isbasedontheintroductionof[3]. Thefractionalpartofanumber x
| isdenoted | by{x}. |     |     |     |     |     |
| --------- | ------ | --- | --- | --- | --- | --- |

| Vol.168,2008 |     | RATIONAL | BASE | NUMBER | SYSTEMS |     |     | 57  |
| ------------ | --- | -------- | ---- | ------ | ------- | --- | --- | --- |
Mahler’s workhas been developedin two directions: the searchfor subsets I
as large as possible such that Zp I is empty and conversely the search for
q
subsets I as small as possible such (cid:0) th (cid:1) at Zp I is nonempty.
q
Along the first line, remarkable progresshas been made by Flatto et al. ([8])
(cid:0) (cid:1)
who proved that the set of reals s such that Zp s,s+ 1 is empty, is dense
p
q
in [0,1− 1]. Recently Bugeaud [3] proved that its complement is of Lebesgue
|     | p   |     |     |     | (cid:0)(cid:2) | (cid:2)(cid:1) |     |     |
| --- | --- | --- | --- | --- | -------------- | -------------- | --- | --- |
measure 0. Along the other line, Pollington [20] showed that Z3 4 ,61 is
65 65
2
nonempty.
(cid:0)(cid:2) (cid:2)(cid:1)
Our contribution to the problem can be seen as an improvement of this last
result.
| Theorem | 3:  | >    |            |        |          |             |             |     |
| ------- | --- | ---- | ---------- | ------ | -------- | ----------- | ----------- | --- |
|         | If  | p 2q | − 1, there | exists | a subset | Yp of 0,1 , | of Lebesgue |     |
q
|              | q,   | Zp   |                     |     |             |                 |              |     |
| ------------ | ---- | ---- | ------------------- | --- | ----------- | --------------- | ------------ | --- |
| measure      | such | that | Yp is countably     |     | infinite.   | (cid:2) (cid:2) |              |     |
|              | p    |      | q q                 |     |             |                 |              |     |
|              |      |      | Y(cid:0) a(cid:1)re |     |             |                 | p-expansions |     |
| The elements | of   | Zp   | p indeed            | the | reals which | have two        |              |     |
|              |      | q    | q                   |     |             |                 | q            |     |
p
(cf. Theorem 49) and this is the reasonwhy the considerationof the number
|     |     | (cid:0) | (cid:1) |     |     |     | q   |     |
| --- | --- | ------- | ------- | --- | --- | --- | --- | --- |
system allowed to make some progress in Mahler’s problem. Coming back to
| the historical | 3/2    | case, | we have     |         |             |     |     |     |
| -------------- | ------ | ----- | ----------- | ------- | ----------- | --- | --- | --- |
| Corollary      | 4: The | set   | of positive | numbers | z such that |     |     |     |
n
3
|     |     | z   | ∈[0,1/3[∪[2/3,1[ |     | for n=0,1,2,... |     |     |     |
| --- | --- | --- | ---------------- | --- | --------------- | --- | --- | --- |
2
|              | (cid:26)  | (cid:18) (cid:19) | (cid:27) |     |     |     |     |     |
| ------------ | --------- | ----------------- | -------- | --- | --- | --- | --- | --- |
| is countably | infinite. |                   |          |     |     |     |     |     |
It is noteworthy that the expansion‘computed’ by Mahler forhis Z-numbers
happens to be exactly one of our 3-expansions — if it exists. Another way to
2
state Corollary 4 is the following. Let us denote by kxk the distance between
x and the closest integer. Corollary 4 assures that there are (infinitely many)
positive numbers x such that kx(3/2)nk < 1/3 for n = 0,1,.... This is to be
kx(3/2)nk
compared with a recent result of Dubickas [6] who showed that <
0.238117...(n = 0,1,...) implies that x = 0 — hence extending his result [5]
onthe distributionof{xαn}whichworksbasicallyforanyalgebraicnumber α.
Though there is a distance between 1/3 and 0.238117..., we expect that our
Yp is minimal in the sense that for any proper subset X of Yp which is a finite
| q   |     |     |     |     |     | q   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
union of half open intervals, Zp X is empty, an evenstronger statement than
q
Mahler’s conjecture (cf. (17) at the very end of this paper). Further study on
(cid:0) (cid:1)

58 S. AKIYAMA, CH. FROUGNY AND J. SAKAROVITCH Isr. J.Math.
the connection between Mahler’s problem and p number system is carried out
q
in [1].
∗
We have introduced and studied here a fascinating object which can be seen
frommanysides,whichraisesmanydifficultquestionsandwhosefurtherstudy
will certainly mix techniques from word combinatorics, automata theory, and
number theory.
2. Preliminaries
2.1. Finite and infinite words. An alphabet A is a finite set. Here we
consider alphabets of digits, that is, subsets of the integers. A finite sequence
of elements of A is called a word, and the set of words on A, equipped with
concatenation is the free monoid A∗. The empty word, denoted by ε, is the
identity element of A∗.
The length of a word w is equal to the length of the sequence w and is
denotedby|w|. ThesetofwordsonAoflengthn(resp.,oflengthsmallerthan
orequalton)isdenotedbyAn (resp.,A6n);theconcatenationofw repeatedn
times isdenotedbywn. Aworduisafactor ofawordw ifthereexistwordsx
and y suchthat w=xuy. If x (resp., y) is the empty word,then u is a prefix
(resp., a suffix) of w. A subset of A∗ is prefix-closed (resp., suffix-closed)
if it contains all prefixes (resp., all suffixes) of any of its elements.
Let us suppose that A is orderedby a total order written 6, which is rather
natural as our alphabets are subsets of N or Z. The set A∗ is totally ordered
by the radix order 4 defined as follows3: v ≺ w if |v| <|w|, or |v|= |w| and
there exist letters a<b such that v =uav0 and w=ubw0. The set A∗ is also
totally orderedby thelexicographic orderv defined as follows: v @w if v is
a prefix of w, or there exist letters a < b such that v = uav0 and w = ubw0.
The radix order is a well order whereas the lexicographic order is not (if A has
more than one letter). Both orders coincide for pair of words of equal length.
An infinite word over A is an infinite sequence of elements of A. In this
work,infinitewordscanbeindexedbypositive,ornegative,integers,depending
on the context; in both cases, we denote by AN the set of infinite words on A
3 Itiseasiertodescribethenonreflexivepartoftheorder.

| Vol.168,2008 |     |     | RATIONAL | BASE | NUMBER | SYSTEMS |     |     | 59  |
| ------------ | --- | --- | -------- | ---- | ------ | ------- | --- | --- | --- |
and whenever it is possible we denote infinite words by bold letters. The prefix
of length n of a is denoted a [n] , but its n-th letter is more lightly written a n .
|     | lexicographic |     | order |            |     | AN          | a @ | b        |       |
| --- | ------------- | --- | ----- | ---------- | --- | ----------- | --- | -------- | ----- |
| The |               |     |       | is defined | on  | as follows: |     | if there | exist |
letters a<b such that a=uaa0 and b=ubb0. An infinite word is said to be
eventually periodic if it is of the form uvω = uvvvvv ··· where u and v
| belong | to  | A∗. |     |     |     |     |     |     |     |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
AN
The set is equipped with the distance δ defined by: if a = (a n ) n∈N and
b = (b ) n∈N, then δ(a,b) = 2−r if a 6= b and r = min{n : a 6= b }, and
|     | n   |     |     |     |     |     |     | n n |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
δ(a,b)=0 if a=b. The topology on the set AN is then the product topology
N
(of the discrete topology on A), and it makes A a compact metric space.
|      | Automataand |     | transducers. |     |                             |     |     |     |     |
| ---- | ----------- | --- | ------------ | --- | --------------------------- | --- | --- | --- | --- |
| 2.2. |             |     |              |     | AnautomatononA,A=hQ,A,E,I,T |     |     |     | i,  |
is a labeled graph: Q is the set of vertices, traditionally called states; I and T
are two subsets of Q, the sets of initial and final states respectively; and E,
the set of edges, traditionally called transitions, labeled in A, is (or can be
seen as) a subset of Q × A × Q. The transposed of A is the automaton
| t   |     | t   |     |     | t   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
A =hQ,A,E ,T,Iiwhere(q,a,p)isinE if,andonlyif,(p,a,q)isinE. The
automaton A is deterministic if it has only one initial state, and if for every
pair (p,a) in Q×A, there exists at most one q such that (p,a,q) is in E; the
automaton A is co-deterministic if its transposed is deterministic. A state q
is accessible if there exists a path from an initial state to q, the accessible
part of A is the subgraph induced by the set of accessible states.
A successful path in A is a path whose origin is in I and its end in T. A
wordinA∗ isaccepted by Aifit isthe labelofa successfulpath. Figure1(a)
shows how automata are depicted; in particular, initial states are marked with
| incoming |     | arrows | and final | states with | outgoing | arrows. |     |     |     |
| -------- | --- | ------ | --------- | ----------- | -------- | ------- | --- | --- | --- |
An automaton (on a finite alphabet) is finite if it has a finite set of states.
A language on A, that is, a subset of A∗, is regular if it is the set of words
| accepted | by  | a finite | automaton | on  | A.  |     |     |     |     |
| -------- | --- | -------- | --------- | --- | --- | --- | --- | --- | --- |
Indeed, we shall consider automata whose transitions are labeled in A∗×B∗
— where B is another alphabet — rather than in A, and which we call trans-
ducers. Pairs of words are multiplied component wise, that is, A∗ ×B∗ is
a monoid, and the label of a (successful) path in such a transducer is a pair of
words. A transducer realizes then a relation from A∗ into B∗. Figure 1 (b)
showsatransducerQthatrealizestheintegraldivisionby3onbinaryrepresen-
tations of numbers: (f,g) is accepted by Q if f is the binary representation of

60 S. AKIYAMA, CH. FROUGNY AND J. SAKAROVITCH Isr. J.Math.
0 1 0 1
0 1 2
1 0
(a) Anautomaton forthenumbersdivisibleby3
(0,0) (1,0) (0,0) (1,1)
0 1 2
(1,1) (0,1)
(b) Atransducerforthequotientby3
Figure1. An automatonon{0,1}andanotherone on{0,1}×
{0,1}thatread, andwrite, numbers writtenin the binarysys-
tem.
an n divisible by 3 and g is the binary representation of n/3, possibly prefixed
with some 0’s.
For more definitions and results on automata theory the reader is referred
to [7], [12], or [22], to quote a few. Three more things should be added though.
First,thetransitionsofthetransducersweshallconsiderarelabeledinA×B—
we call these transducers letter-to-letter. If one retains the first component
of the labels of a letter-to-letter transducer T one gets an automaton (on A):
the underlying input automaton of T. A transducer is sequential (resp.,
co-sequential) if its underlying input automaton is deterministic (resp., co-
deterministic).
Second, we shall consider automata where the outgoing arrows are labeled,
with pairs of the form (ε,h); this means that if a path in A from i in I to t in
T is labeled with (f,g) and if the outgoing arrow from t is labeled with (ε,h),
then f is associated with gh by the relation realized by A.
Finally, the label of a path has been implicitly understood as the concatena-
tionfrom leftto rightofthelabeloftransitionsthatconstitutethepath. But
onecouldconsiderautomatawhichread(andwrite)wordsfrom right to left;
we callthem right automata, or right transducers. An example ofa trans-
ducer with these two further characteristics is the one shown at Figure 2 that

| Vol.168,2008 |     |     | RATIONAL | BASE | NUMBER | SYSTEMS |     | 61  |
| ------------ | --- | --- | -------- | ---- | ------ | ------- | --- | --- |
realizes the addition in the binary system or, more precisely, the conversion
of representations written in the digit alphabet {0,1,2} into representations
| written | in the | classical | binary | alphabet | {0,1}. |       |     |     |
| ------- | ------ | --------- | ------ | -------- | ------ | ----- | --- | --- |
|         |        |           | (1,0)  |          |        | (0,0) |     |     |
|         |        |           | (2,1)  |          |        | (1,1) |     |     |
(2,0)
(0,1)
(ε,1)
|     | Figure | 2. The | converter | from | {0,1,2}∗ | in the binary | system. |     |
| --- | ------ | ------ | --------- | ---- | -------- | ------------- | ------- | --- |
2.3. Representation ofnumbers. LetU ={u :i∈Z}beastrictlyincreas-
i
ing sequence of positive real numbers such that for any k > 0, u <
|     |     |     |     |     |     |     | k>i>−∞ | i   |
| --- | --- | --- | --- | --- | --- | --- | ------ | --- |
+∞. A representation in the system U of a nonnegative real number x on
P
afinitealphabetofdigitsD isaninfinitesequence(d ) ,withk inZand
i k>i>−∞
| every | d in D, | such | that |     |     |     |     |     |
| ----- | ------- | ---- | ---- | --- | --- | --- | --- | --- |
i
i=k
|     |     |     |     | x=  |     | d i u i . |     |     |
| --- | --- | --- | --- | --- | --- | --------- | --- | --- |
−∞
X
| It is | denoted     | by    |        |     |      |           |     |     |
| ----- | ----------- | ----- | ------ | --- | ---- | --------- | --- | --- |
|       |             |       | hxi    | =d  | ···d | .d d ···, |     |     |
|       |             |       |        | U   | k 0  | −1 −2     |     |     |
| most  | significant | digit | first. |     |      |           |     |     |
When a representationends in infinitely many zeroes, it is said to be finite,
and the trailing zeroes are omitted. When all the d i at the right of the radix
point are zeroes, the representation is said to be an integer representation.
Conversely,the numericalvalue in the system U of a wordonan alphabet of
| digits | D is given | by  | the evaluation |     | map | π:  |     |     |
| ------ | ---------- | --- | -------------- | --- | --- | --- | --- | --- |
i=k
|     |     | π: D Z | −→R, | d=(d | )        | 7−→π(d)= | d u . |     |
| --- | --- | ------ | ---- | ---- | -------- | -------- | ----- | --- |
|     |     |        |      |      | i k>i>−∞ |          | i i   |     |
−∞
X
| 3. Representation |     |     | of the | integers |     |     |     |     |
| ----------------- | --- | --- | ------ | -------- | --- | --- | --- | --- |
p
3.1. The Modified Division algorithm and the number system. Let
q
>1
p>q be two co-prime integers. Let N be any positive integer; let us write

| 62        | S. AKIYAMA, | CH. FROUGNY | AND | J. SAKAROVITCH |     | Isr. J.Math. |
| --------- | ----------- | ----------- | --- | -------------- | --- | ------------ |
| N =N and, | for i>0,    | write       |     |                |     |              |
0
| (1) |     | qN  | =pN   | +a  |     |     |
| --- | --- | --- | ----- | --- | --- | --- |
|     |     |     | i i+1 | i   |     |     |
where a is the remainder of the division of qN by p, and thus belongs to
| i   |     |     |     | i   |     |     |
| --- | --- | --- | --- | --- | --- | --- |
A={0,...,p−1}. Since N i+1 is strictly smaller than N i , the division (1) can
berepeatedonlyafinitenumberoftimes,untileventuallyN =0forsomek.
k+1
Thesequenceofsuccessivedivisions(1)fori=0toi=k isthusanalgorithm
— that in the sequel is referred to as the Modified Division, or MD algorithm
— which, given N, produces the digits a , a , ..., a k , and it holds
0 1
|     |     |     | k a | p i |     |     |
| --- | --- | --- | --- | --- | --- | --- |
i
| (2) |     | N   | =   | .   |     |     |
| --- | --- | --- | --- | --- | --- | --- |
q q
|     |     |     | i=0 (cid:18) | (cid:19) |     |     |
| --- | --- | --- | ------------ | -------- | --- | --- |
X
We will say that the word a k ···a 0 , computed from N from right to left, that
is to say least significant digit first, is a p-representation of N. Since we
q
will show that this representationis unique in Theorem 1, it will be called the
| p-expansion |          |         |          |             | p-expansion |         |
| ----------- | -------- | ------- | -------- | ----------- | ----------- | ------- |
|             | of N and | written | hNip. By | convention, | the         | of 0 is |
| q           |          |         | q        |             | q           |         |
| the empty   | word ε.  |         |          |             |             |         |
Example 1: Let p = 3 and q = 2, then A = {0,1,2} — this will be our main
3-expansionsoftheelevenfirstnonnegative
| runningexample. | Table1givesthe |     |     |     |     |     |
| --------------- | -------------- | --- | --- | --- | --- | --- |
2
integers.
|     |     |       | ε 0      |     |     |     |
| --- | --- | ----- | -------- | --- | --- | --- |
|     |     |       | 2 1      |     |     |     |
|     |     |       | 21 2     |     |     |     |
|     |     |       | 210 3    |     |     |     |
|     |     |       | 212 4    |     |     |     |
|     |     |       | 2101 5   |     |     |     |
|     |     |       | 2120 6   |     |     |     |
|     |     |       | 2122 7   |     |     |     |
|     |     | 21011 | 8        |     |     |     |
|     |     | 21200 | 9        |     |     |     |
|     |     | 21202 | 10       |     |     |     |
|     |     |       | Table 1. |     |     |     |
Following the notations of Section 2.3, let U be the sequence defined by:
i
1 p
|     |     | U ={u | =   | :i∈Z}. |     |     |
| --- | --- | ----- | --- | ------ | --- | --- |
i
q q
(cid:18) (cid:19)

| Vol.168,2008 |     | RATIONAL |     | BASE | NUMBER | SYSTEMS |     |     |     | 63  |
| ------------ | --- | -------- | --- | ---- | ------ | ------- | --- | --- | --- | --- |
We will say that U, together with the alphabet A = {0,...,p − 1}, is the
p
number system. If q = 1, it is exactly the classical number system in
q
base p.
It is to be stressed that this definition is not the classical one, the so-called
beta-expansions, see [21] and [14, Chapter 7], for the numeration system in
| p:  |     |     |     |     |     | p   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
base U is not the sequence of powers of but rather these powers divided
| q   |     |     |     |     |     | q   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
p
by q and the digits are not the integers smaller than but rather the integers
q
whose quotient by q is smaller than p. If, on the contrary, q = 1 the MD
q
algorithm gives the same expansion as the one given by the classical greedy
| algorithm, | since | the expansion |     | is unique. |     |     |     |     |     |     |
| ---------- | ----- | ------------- | --- | ---------- | --- | --- | --- | --- | --- | --- |
As stated in the following lemma, one of the main properties of the classical
| integer | base system | is  | nevertheless |     | retained. |     |     |     |     |     |
| ------- | ----------- | --- | ------------ | --- | --------- | --- | --- | --- | --- | --- |
p
Lemma 5: Letπ: A∗ →Qbetheevaluationmapassociatedwiththe number
q
Ak,
| system. | The restriction |     | of π | to  | for any k, | is injective. |     |     |     |     |
| ------- | --------------- | --- | ---- | --- | ---------- | ------------- | --- | --- | --- | --- |
Proof. Let u = a k−1 a k−2 ···a and v = b k−1 b k−2 ···b be two words of A∗ of
|               |      |                 |        | 0                 |              |                   | 0    |           |      |     |
| ------------- | ---- | --------------- | ------ | ----------------- | ------------ | ----------------- | ---- | --------- | ---- | --- |
| length k      | such | that π(u)=π(v). |        | Hence             |              |                   |      |           |      |     |
|               |      |                 | k−1    |                   | i k−1        | i                 |      |           |      |     |
|               |      |                 |        | p                 |              | p                 |      |           |      |     |
|               |      |                 | a      |                   | − b          |                   | =0   |           |      |     |
|               |      |                 |        | i                 | i            |                   |      |           |      |     |
|               |      |                 |        | q                 |              | q                 |      |           |      |     |
|               |      |                 | i=0    | (cid:18) (cid:19) | i=0          | (cid:18) (cid:19) |      |           |      |     |
|               |      |                 | X      |                   | X            |                   |      |           |      |     |
|               |      | k−1(a           | )Xi    |                   |              |                   | Z[X] |           |      | p.  |
| and therefore |      |                 | i −b i | is                | a polynomial | in                |      | vanishing | at X | =   |
|               |      | i=0             |        |                   |              |                   |      |           |      | q   |
By Gauss Lemma on primitive polynomials, it is then divisible by the minimal
P
polynomialqX−p. Contradiction,sincetheabsolutevalueoftheconstantterm
| a −b | is strictly | smaller | than | p.  |     |     |     |     |     |     |
| ---- | ----------- | ------- | ---- | --- | --- | --- | --- | --- | --- | --- |
0 0
Itisnottruethatπ isinjectiveonthewholeA∗ sinceforanyuinA∗ andany
π(0hu)
integer h it holds that: = π(u). On the other hand, Lemma 5 implies
| that this | is the | only possibility |     | and | we have: |     |     |     |     |     |
| --------- | ------ | ---------------- | --- | --- | -------- | --- | --- | --- | --- | --- |
u=0hv
| (3) π(u)=π(v) |     | and | |u|>|v| |     | =⇒  |     | with | h=|u|−|v|. |     |     |
| ------------- | --- | --- | ------- | --- | --- | --- | ---- | ---------- | --- | --- |
p-expansionwhichis
| Theorem | 1:  | Everynonnegativeinteger |     |     | N hasa |     |     |     | aninte- |     |
| ------- | --- | ----------------------- | --- | --- | ------ | --- | --- | --- | ------- | --- |
q
p-representationof
| ger representation. |     | It is | the | unique | finite |     |     | N.  |     |     |
| ------------------- | --- | ----- | --- | ------ | ------ | --- | --- | --- | --- | --- |
q
p-expansiongiventoN
| Proof. | Leta k−1 | ···a 0 | bethe |     |     |     | bytheMDalgorithm,and |     |     |     |
| ------ | -------- | ------ | ----- | --- | --- | --- | -------------------- | --- | --- | --- |
q
finite
suppose that there exists another representation of N in the system U,

64 S. AKIYAMA, CH. FROUGNY AND J. SAKAROVITCH Isr. J.Math.
of the form e e ···e .e ···e with e 6=0. Then
`−1 `−2 0 −1 −m −m
m ` m+i k m+i
p p p
q N = e = a
i i
q q q
(cid:18) (cid:19) i=−m (cid:18) (cid:19) i=0 (cid:18) (cid:19)
X X
andthereforeπ(e ···e e e ···e )=π(a a ···a 0m). Contradiction
` 0 −1 −2 −m k−1 k−2 0
between (3) and e 6=0.
−m
Thustheworda ···a ofA∗ istheuniquefinite p-representationofN (with
k 0 q
the condition that a 6=0) and we denote
k
hNip =a
k
···a
0
.
q
3.2. The set of p-expansions of the integers. Let us denote by Lp the
q q
set of p-expansions of the nonnegative integers. If q = 1, then Lp is the set
q q
of allwordsof A∗ whichdo not beginwith a 0; if we release this last condition,
we then get the whole A∗.
3.2.1. Right contexts. By construction, Lp is prefix-closed; the observation of
q
Table 1 shows that it is not suffix-closedif q 6=1. In the sequel we assume that
q 6=1, unless it is stated otherwise.
Letnandk be naturalintegersandletusdenotebyRC (n)thesetofwords
k
of length smaller than k+1 that can be suffixed to the p-expansion of n and
q
still form words of Lp:
q
RC
k
(n)={w ∈A6k :hnipw ∈Lp}.
q q
Lemma 6: Let n and m be two nonnegative integers. A word w of length k
belongs to both RC (n) and RC (m) if and only if n and m are congruent
k k
modulo qk and in this case RC (n)=RC (m). That is:
k k
hnipw ∈Lp and hmipw∈Lp ⇒ n≡m (mod qk) ⇒ RC
k
(n)=RC
k
(m).
q q q q
n o
Proof. The word hnipw belongs to Lp if and only if (p)kn+π(w) is in N, and
q q q
similarly for m. Thus:
k
p
hnipw ∈Lp and hmipw∈Lp ⇒ (n−m)∈Z ⇒ n≡m (mod qk)
q q q q q
n o (cid:18) (cid:19)
since p and q are coprime. Conversely, suppose that n ≡ m (mod qk) then
n ≡ m (mod qh) for any h 6 k. Hence for every word w of length h 6 k such
that (p)hn+π(w) is in N, so is (p)km+π(w), and RC (n)=RC (m).
q q k k

| Vol.168,2008 |     | RATIONAL | BASE | NUMBER | SYSTEMS | 65  |
| ------------ | --- | -------- | ---- | ------ | ------- | --- |
Lemma6impliesimmediatelythatthecoarsestrightregularequivalence
that saturates Lp is the identity, hence, in particular, is not of finite index. A
q
classical statement in formal language theory (see [12]) then implies
| Corollary | 7:  |       |            |     |                     |     |
| --------- | --- | ----- | ---------- | --- | ------------------- | --- |
|           | If  | q 6=1 | then Lp is | not | a regular language. |     |
q
Along the same line as Lemma 6, one can give a more precise statement on
| suffixes | that are | powers | of a given | word. |     |     |
| -------- | -------- | ------ | ---------- | ----- | --- | --- |
Lemma 8: Let w be in Lp and w = uv be a proper factorization of w. Then
q
| uvk belongs | to Lp | only | if q(k−1)|v| | divides | π(w)−π(u). |     |
| ----------- | ----- | ---- | ------------ | ------- | ---------- | --- |
q
| Proof. The | word | uvk belongs | to Lp | only | if  |     |
| ---------- | ---- | ----------- | ----- | ---- | --- | --- |
q
|     |                  |     |     | p |v|                   |     |     |
| --- | ---------------- | --- | --- | ----------------------- | --- | --- |
|     | π(uvk)−π(uvk−1)= |     |     | (π(uvk−1)−π(uvk−2))=··· |     |     |
q
(cid:18) (cid:19)
(k−1)|v|
p
|     |     |     | =   |     | (π(uv)−π(u)) |     |
| --- | --- | --- | --- | --- | ------------ | --- |
q
(cid:18) (cid:19)
| Z.    |          |             |         | q(k−1)|v| |                     |     |
| ----- | -------- | ----------- | ------- | --------- | ------------------- | --- |
| is in | And this | is possible | only if |           | divides π(uv)−π(u). |     |
Lemma 8 will be used in the sequel to show that the closure of Lp does not
q
contain eventually periodic infinite words; combined with the classical “pump-
ing lemma” (see [12]), it implies another statement related to formal language
theory:
Corollary 9: If q 6=1, then Lp is not a context-free language.
q
3.2.2. Suffixes. We observed that Lp is not suffix-closed. In fact, every word
q
of A∗ is a suffix of some words in Lp. More precisely, we have the following
q
statement.
Proposition 10: For every integer k and every word w in Ak, there exists
pk
a unique integer n, 0 6 n < such that w is the suffix of length k of the
| p-expansion |        |          |             |     | pk.         |     |
| ----------- | ------ | -------- | ----------- | --- | ----------- | --- |
|             | of all | integers | m congruent |     | to n modulo |     |
q

66 S. AKIYAMA, CH. FROUGNY AND J. SAKAROVITCH Isr. J.Math.
Proof. Given any integer n = n , the repetition k times of the division4 (1)
0
yields
(4) qkn =pkn +qkπ(a a ···a ).
0 k k−1 k−2 0
Ifwedothesameforanotherintegerm=m andsubtracttheequationweget
0
from (4),
qk(n −m )=pk(n −m )+qk(π(a a ···a )−π(b b ···b )).
0 0 k k k−1 k−2 0 k−1 k−2 0
As qk is prime with pk, and using Lemma 5, we get
(5) n−m≡0 (mod pk) ⇐⇒ a a ···a =b b ···b .
k−1 k−2 0 k−1 k−2 0
Since there are exactly pk words in Ak, each of them must appear once and
only once when n ranges from 0 to pk−1 and (5) gives the second part of the
statement.
3.2.3. The odometer. Proposition 10 can be interpreted, or reformulated, with
theconstructionofamachinethatcouldbecalled“aboostedPascalmachine”
and would be described as follows.
The mainfeatureofthe “Pascaline”,thefamousaddingmachineinventedby
young Blaise Pascal is a series of toothed wheels linked together by a special
mechanism: when a wheel finishes a full rotation, it sends to the next wheel on
the left an impulse that makes the latter move by one unit.
Think of the Pascal machine as a series — virtually extending infinitely to
the left — of wheels with a dial in front of eachwheel and everydial is marked
with p digits. The original Pascaline used 10 digits, from 0 to 9, since young
Pascalwas counting inbase 10,but anyp will be as good. Let us takep=3 as
in our running example for the remaining of this description; the digits are 0,
1 and 2. There is an arm, attached to the wheel and moving in front of the
corresponding dial.
And let us consider the machine as Pascaldesigned it, but somewhat turned
into a clock. In the beginning, every arm is vertical and points to 0. Imagine
that at every secondthe rightmostwheel moves by one unit: the armpasses in
frontof1,2,0again,1,2,etc.Whenthatarmcomesto 0again,the armofthe
secondwheelgoesto 1,andsoon. After n seconds,onereadsonthe machine a
4 If n is largeenough, this amounts to the firstk steps of the MD algorithm. Otherwise,
ni = 0 and ai = 0 for i greater than a certain j and this is not, strictly speaking, the
MDalgorithm.

| Vol.168,2008 | RATIONAL | BASE | NUMBER SYSTEMS |     | 67  |
| ------------ | -------- | ---- | -------------- | --- | --- |
certain word written on the alphabet A={0,1,2}which is exactly the writing
ofninbase3—ifweforgetallthe0’sontheleft—andconverselyeveryword
A∗
w of appears exactly once, at time π(w), where π(w) is the number whose
| writing in | base 3 is w. |     |     |     |     |
| ---------- | ------------ | --- | --- | --- | --- |
Imaginenowthatthe machineissotospeak“boosted”andthateveryquan-
tum of rotation of the wheels is 2 units instead of 1: the rightmost wheel goes
every secondfrom 0 to 2, from2 to 1, from 1 to 0, etc. and everytime the arm
ofonewheelpassesinfrontof0ofitsdial—whether itstopsthereornot—it
sends animpulse to the next wheel to the left that makes it moving by 2 units.
The sequence of words that will then turn up on the dials of the machine
p-expansions
is exactly the of integers that is the words of Lp, ordered by
|     | q   |     |     | q   |     |
| --- | --- | --- | --- | --- | --- |
length, and within the same length by the lexicographic order. If a finite such
machine were constructed (which is more realistic than an infinite one) with,
say,k wheels,the aboveresult states that its behavioris periodic, ofperiod pk,
andthateverypossibleconfigurationofthekwheelswillappearonce(andonly
| once) during | the cycle. |     |     |     |     |
| ------------ | ---------- | --- | --- | --- | --- |
The transformation of words witnessed on the boosted Pascal machine at
every impulse is the one that is realized by the machine that is usually called
the odometer of the number system: it takes as input a word v representing
a number n and outputs the word w representing the number n+1.
From the description of the boosted Pascal machine, it is easy to build a
digit-to-digit right sequential transducer that realizes the odometer for the p
q
number system. It is represented at Figure 3 for our running example.
(2,1)
(0,0)
|     | (1,1) |     | (1,0) |     |     |
| --- | ----- | --- | ----- | --- | --- |
(2,1)
(2,2)
|     |     | (0,2) | (1,0) |       |     |
| --- | --- | ----- | ----- | ----- | --- |
|     |     | 2     | 1     | 0     |     |
|     |     |       | (ε,2) | (ε,2) |     |
(0,2)
3
|     | Figure 3. The | odometer | for the number | system. |     |
| --- | ------------- | -------- | -------------- | ------- | --- |
2

| 68  | S. AKIYAMA, | CH. | FROUGNY | AND J. SAKAROVITCH |     | Isr. J.Math. |
| --- | ----------- | --- | ------- | ------------------ | --- | ------------ |
3.2.4. Order on numbers, order on words. In an integer base, the order on
integers and the radix order on the words (on the canonical alphabet) that
lexicographic
| represent | the numbers | coincide, | and | this is also | true of the |     |
| --------- | ----------- | --------- | --- | ------------ | ----------- | --- |
orderon wordsofthe same length(and with a possible prefix in0∗). The same
properties hold for the p number system, provided only the words in Lp are
q
q
considered.
Proposition 11: Let v and w be in Lp. Then v 4 w if, and only if, π(v) 6
q
π(w).
Proof. Let v = a ···a and w = b ···b be the p-expansions of the in-
|     | k−1 | 0   |     | `−1 0 | q   |     |
| --- | --- | --- | --- | ----- | --- | --- |
tegers m = π(v) and n = π(w), respectively. By Theorem 1, we already know
that v = w if, and only if, π(v) = π(w). The proof goes by induction on `,
which is (by hypothesis) greater than or equal to k. The proposition holds for
`=1.
Let us write v0 = a ···a and w0 = b ···b , and m0 = π(v0) and n0 =
|     |     | k−1 | 1   | `−1 1 |     |     |
| --- | --- | --- | --- | ----- | --- | --- |
π(w0)
| are | integers. It | holds: |     |     |     |     |
| --- | ------------ | ------ | --- | --- | --- | --- |
|     |              |        | p   | 1   |     |     |
(n0−m0)+
|     |     | n−m= |     | (b 0 −a | 0 ) |     |
| --- | --- | ---- | --- | ------- | --- | --- |
|     |     |      | q   | q       |     |     |
Nowv ≺wimpliesthateitherv0 ≺w0orv0 =w0 anda <b . Ifv0 ≺w0,then
0 0
| n0−m0 >1byinductionhypothesisandthusn−m>0sinceb |           |     |         |     | −a  | >−(p−1). |
| ----------------------------------------------- | --------- | --- | ------- | --- | --- | -------- |
|                                                 |           |     |         |     | 0   | 0        |
| If v0 =w0,                                      | then n−m= | 1(b | −a )>0. |     |     |          |
q 0 0
Corollary 12: Let v and w be in 0∗Lp and of equal length. Then v vw if,
q
| and only | if, π(v)6π(w). |     |     |     |     |     |
| -------- | -------------- | --- | --- | --- | --- | --- |
Itistobenotedalsothatthesestatementsdonotholdwithoutthehypothesis
thatv andw belongto Lp (to 0∗Lp respectively). Forinstance,π(10)=3/4<
|        |                             | q   | q   |     |     |     |
| ------ | --------------------------- | --- | --- | --- | --- | --- |
| π(2)=1 | and π(2000)=27/8<π(0212)=4. |     |     |     |     |     |
3.3. Conversion between alphabets. Anotherpropertyoftheintegerbase
p
systemsthatcarriesovertothe numbersystemisthefactthattheconversion
q
| of digits | can be realized | by a | finite (right) | transducer. |     |     |
| --------- | --------------- | ---- | -------------- | ----------- | --- | --- |
Let D be a finite alphabet of (positive or negative) digits that contains A.
The digit-set conversion is a map χ : D∗ → A∗ which commutes to the
D
evaluation map π, that is, a map which preserves the numerical value:
|     |     | ∀w ∈D∗ | π(χ | (w))=π(w). |     |     |
| --- | --- | ------ | --- | ---------- | --- | --- |
D

Vol.168,2008 RATIONAL BASE NUMBER SYSTEMS 69
Proposition 13: For any alphabet D the conversion χ is realizable by a
D
finite letter-to-letter sequential right transducer C .
D
Proof. Let U = hZ,D×A,E,{0},ωi be the (infinite) transducer whose set
D
of transitions E is defined by:
(6) z,(d,a),z0 ∈E ⇐⇒ qz+d=pz0+a.
(cid:0) (cid:1)
As z0 and a are uniquely determined for a given z and d, U is sequential.
D
If the finalfunction is defined asω(z)=hzip for everyz in N (and ω(z)=∅,
q
that is, z is not final, if z < 0), it is immediate to verify, by induction on the
lengthofthe inputwords,thatU ,seenasaright transducer,realizesthe digit
D
conversion of any word w whose numerical value is positive. Thus, it remains
to show that the accessible part C of U is finite.
D D
Without loss of generality, one can suppose that D is an interval: what
matters is the largest digit e and the smallest digit f in D, e > p−1 and
f 60, at least one of the two inequalities being strict. It follows from (6) that
fromastatez itispossibletoreachthestatez+1(resp.,thestatez−1)inU
D
if there exist d in D and a in A suchthat z = (d−a)−p /(p−q) (resp., such
that z = (d−a)+p /(p−q)).
(cid:0) (cid:1)
Thus the largest accessible positive state and the smallest accessible state
(cid:0) (cid:1)
in U are:
D
e−p f −(p−1)+p f +1
zmax = +1 and zmin = −1= −1
p−q p−q p−q
(cid:22) (cid:23) (cid:24) (cid:25) (cid:24) (cid:25)
and hence C is finite.
D
The integer addition may be seen — after digit-wise addition — as a par-
ticular case of a digit-set conversion χ with D = {0,1,...,2(p − 1)} and
D
Figure4(a)showstheconverterthatrealizesadditioninthe 3 numbersystem.
2
For reasons which will be explained in Section 5.2, we also give at Figure 4 (b)
the converter on the alphabet {−1,0,1,2}in the 3 number system (the signed
2
digit −d is denoted d¯).
Remark 14: Letus stressthat χ is definedon the whole set D∗ evenfor word
D
v such that π(v) is not an integer, and also that, if π(v) is in N, then χ (v) is
D
the unique p-representation of π(v).
q

| 70    | S.  | AKIYAMA, | CH. | FROUGNY | AND J. | SAKAROVITCH |     | Isr. J.Math. |
| ----- | --- | -------- | --- | ------- | ------ | ----------- | --- | ------------ |
| (2,0) |     | (1,0)    |     | (0,0)   |        | (0,0)       |     | (1,0)        |
| (3,1) |     | (2,1)    |     | (1,1)   |        | (1,1)       |     | (0,1)        |
| (4,2) |     | (3,2)    |     | (2,2)   |        | (2,2)       |     | (1,2)        |
(0,1)
|     | (1,2) |     | (0,2) |     |     |     | (1,2) |     |
| --- | ----- | --- | ----- | --- | --- | --- | ----- | --- |
| 2   |       | 1   |       | 0   |     | 0   |       | 1   |
|     | (4,0) |     | (3,0) |     |     |     | (2,0) |     |
| 21  |       | 2   | (4,1) |     |     |     |       |     |
(a) Theconverter fortheaddition. (b) Theconverter on{−1,0,1,2}.
3
|     | Figure | 4.  | Two converters |     | for the | number | system. |     |
| --- | ------ | --- | -------------- | --- | ------- | ------ | ------- | --- |
2
p
Remark 15: As is not a Pisotnumber (when q 6=1), the conversionfromany
q
representationontotherepresentationcomputedbythegreedyalgorithmisnot
| realized | by a finite | transducer |     | (see [14, | Ch. 7]). |     |     |     |
| -------- | ----------- | ---------- | --- | --------- | -------- | --- | --- | --- |
| 4. The   | tree Tp     |            |     |           |          |     |     |     |
q
The free monoid A∗ is classically represented as the nodes of the (infinite) full
p-arytree: everynodeislabeledbyawordinA∗ andhaspchildren,everyedge
between a node and each of its childrenis labeled by one of the letter of A and
the labelofanodeispreciselythelabelofthe(unique)paththatgoesfromthe
| root to | that node. |     |     |     |     |     |     |     |
| ------- | ---------- | --- | --- | --- | --- | --- | --- | --- |
AsthelanguageLp isprefix-closed,itcannaturallybeseenasasubtreeofthe
q
fullp-arytree,obtainedbycuttingsomeedges. ThiswillformthetreeTp (after
q
we have changed the label of nodes from words to the numbers represented by
thesewords). Thistree,or,moreprecisely,itsinfinitepaths,willbethebasisfor
the representation of reals in the p number system. We give now an ‘internal’
q
description of Tp, based on the definition of a family of maps from N to N,
q
which will proved to be effective for the study of infinite paths.
| Construction |     | of  | the tree |     | .   |     |     |     |
| ------------ | --- | --- | -------- | --- | --- | --- | --- | --- |
| 4.1.         |     |     |          | Tp  |     |     |     |     |
q
Definition 16: (i) For each a in A, let τ a : N → N be the partial map
|     | defined | by: |     |     |     |     |     |     |
| --- | ------- | --- | --- | --- | --- | --- | --- | --- |

| Vol.168,2008 |     |      | RATIONAL |            | BASE NUMBER | SYSTEMS |            |     | 71  |
| ------------ | --- | ---- | -------- | ---------- | ----------- | ------- | ---------- | --- | --- |
|              |     |      |          |            | 1 (pn+a)    | if      | 1 (pn+a)∈N |     |     |
|              |     |      |          |            | q           |         | q          |     |     |
|              |     | ∀n∈N | τ (n)=   |            |             |         |            |     |     |
|              |     |      | a        | undefined |             |         |            |     |     |
otherwise

|     |     | d(n)  |      |     |              |           | Md(n) | max{d(n)} |     |
| --- | --- | ----- | ---- | --- | ------------ | --------- | ----- | --------- | --- |
|     | We  | write | = {a | ∈A | : τ a (n) is | defined}, |       | =         | for |
the largestdigit for which τ (n) is defined, and md(n)=min{d(n)} for
a
|     | the | smallest | digit with | the | same property. |     |     |     |     |
| --- | --- | -------- | ---------- | --- | -------------- | --- | --- | --- | --- |
(ii) ThetreeTp isthelabeledinfinitetree(wherebothnodesandedgesare
q
labeled) constructed as follows. The nodes are labeled in N, and the
|     | edgesinA,therootislabeledby0. |     |     |     | Thechildrenofanodelabeledbyn |     |     |     |     |
| --- | ----------------------------- | --- | --- | --- | ---------------------------- | --- | --- | --- | --- |
are nodes labeled by τ (n) for a in d(n), and the edge from n to τ (n)
|     |            |     |     | a   |     |     |     |     | a   |
| --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | is labeled | by  | a.  |     |     |     |     |     |     |
(iii) We call path label of a node s of Tp, and write p(s), the label of the
q
|     | pathfromtherootofTp |       |      |       | tos. WedenotebyIp |      | thesubtreeofTp |     | made |
| --- | ------------------- | ----- | ---- | ----- | ----------------- | ---- | -------------- | --- | ---- |
|     |                     |       |      | q     |                   |      | q              |     | q    |
|     | of nodes            | whose | path | label | does not begin    | with | a              | 0.  |      |
For example, the first six levels of T3 and I3 are shown at Figure 5.
|     |     |     |     |     | 2   | 2   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
The very way Tp is defined implies that if two nodes have the same label,
q
theyaretherootoftwoisomorphicsubtreesofTp anditfollowsfromLemma6
q
that the converse is true, that is, two nodes which hold distinct labels are the
rootoftwo distinct subtreesofTp. As no two nodes ofIp havethe samelabel,
|     |     |     |     |     | q   |     | q   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
we have
Proposition 17: If q 6=1 no two subtrees of Ip are isomorphic.
q
Definition 16 and the MD algorithm imply directly the following facts that
will be used in the sequel, most often without explicit reference.
| Lemma | 18:                          | For every | n in | N, it   | holds: |                           |     |     |     |
| ----- | ---------------------------- | --------- | ---- | ------- | ------ | ------------------------- | --- | --- | --- |
|       | (i) md(n)=d(n)∩{0,1,...,q−1} |           |      |         | and    | Md(n)=d(n)∩{p−q,...,p−1}. |     |     |     |
|       | (ii) a∈d(n)                  | and       | a+q  | ∈A=⇒a+q | ∈d(n). |                           |     |     |     |
| (iii) | a,a+q                        | ∈d(n)=⇒τ  |      | (n)=τ   | (n)+1. |                           |     |     |     |
|       |                              |           |      | a+q     | a      |                           |     |     |     |
md(n+1)=Md(n)+q−p
| (iv) |     |     |     |     | and τmd(n+1) | (n+1)=τMd(n) |     | (n)+1. |     |
| ---- | --- | --- | --- | --- | ------------ | ------------ | --- | ------ | --- |
And finally:
|     | (v) The | label of | every | node | s of Tp is π(p(s)). |     |     |     |     |
| --- | ------- | -------- | ----- | ---- | ------------------- | --- | --- | --- | --- |
q
| In  | particular, | it follows: |     |     |     |     |     |     |     |
| --- | ----------- | ----------- | --- | --- | --- | --- | --- | --- | --- |
p
| Corollary |     | 19: ∀n∈Nd=md(n) |     |     | ⇐⇒ τ | (n)= | n . |     |     |
| --------- | --- | --------------- | --- | --- | ---- | ---- | --- | --- | --- |
d
q
(cid:24) (cid:25)

| 72  |     | S. AKIYAMA, |     | CH. FROUGNY | AND | J. SAKAROVITCH | Isr. J.Math. |
| --- | --- | ----------- | --- | ----------- | --- | -------------- | ------------ |
17
16
15
1
14
2
0 13
11
1
12
10
2 11
1
9 0
10
2
1
|     |     |     |     |     |     | 7 8 | 9   |
| --- | --- | --- | --- | --- | --- | --- | --- |
0
2
|     |     |     |     |     |     | 1 7 | 8   |
| --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | 6   | 0   |
2
1 7
|     |     |     |     |     |     | 2 6 |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
0
5
2 6
|     |     |     |     |     | 4   | 0 5 |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
1
|     |     |     |     |     |     | 4 1 | 0 5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | 2   | 4   | 1   |
|     |     |     |     |     | 3 2 |     |     |
4
3 2
|     |        |     |          |     | 0           | 3                  |       |
| --- | ------ | --- | -------- | --- | ----------- | ------------------ | ----- |
|     |        |     |          |     |             | 0                  | 2     |
|     |        |     |          | 2   |             |                    | 3     |
|     |        |     | 1        |     | 2           | 0                  |       |
|     |        |     |          |     | 1           | 2                  | 0     |
|     |        |     |          |     | 1           | 2                  |       |
|     |        |     |          |     |             | 1                  | 2     |
|     |        |     | 1        |     |             |                    | 1     |
|     |        |     |          | 1   | 1           |                    |       |
|     |        |     |          |     |             | 1 1                |       |
|     |        | 2   | 2        |     | 2           |                    | 1     |
|     |        |     |          |     | 2           | 2                  | 2     |
|     | 0      |     | 0        | 0   | 0           | 0 0                | 0     |
|     |        | 0   | 0        |     | 0 0         | 0                  | 0     |
|     | Figure | 5.  | The tree | T3, | the tree I3 | in grey and double | edge. |
|     |        |     |          | 2   | 2           |                    |       |
This statement induces the definition of the following sequence.
Definition 20: Let (G k ) k∈N be the sequence of integers defined by:
p
|         |        | G   | =1        | and | G =      | G , ∀k ∈N. |     |
| ------- | ------ | --- | --------- | --- | -------- | ---------- | --- |
|         |        |     | 0         |     | k+1 q    | k          |     |
|         |        |     |           |     | (cid:24) | (cid:25)   |     |
| It then | comes, | by  | induction | on  | k:       |            |     |

| Vol.168,2008 | RATIONAL | BASE NUMBER | SYSTEMS |     | 73  |
| ------------ | -------- | ----------- | ------- | --- | --- |
Proposition 21: The nodes of depth k in Tp, ordered by their path label in
q
the lexicographic (or radix) order, are labeled by integers from 0 to G k −1.
We shall return to the computation of the G ’s at Section 4.4.
k
4.2. Minimal and maximal words. The infinite paths in the tree Tp will
q
be used in Section 5 to define the representations of real numbers. Here we
consider only some particular infinite paths (or words) in Tp.
|     | W(n) | w(n)) |     | q   |     |
| --- | ---- | ----- | --- | --- | --- |
We denote by (resp., by the label of the infinite path that starts
from a node with label n and that follows always the edges with the maximal
(resp., minimal) digit label. Such a word is said to be a maximal word (resp.,
aminimalword)inTp. ThefollowingisadirectconsequenceofLemma18(i).
q
| Proposition | 22:                     |     |                    |     |     |
| ----------- | ----------------------- | --- | ------------------ | --- | --- |
|             | n∈N,W(n)∈{p−q,...,p−1}N |     | w(n)∈{0,...,q−1}N. |     |     |
| (i) For     | all                     |     | and                |     |     |
(ii) Conversely let u be the label of an infinite path in Tp.
q
|     | in{p−q,...,p−1}N,thenthere |     | existsannsuchthatu=W(n) |     |     |
| --- | -------------------------- | --- | ----------------------- | --- | --- |
Ifuis
andifuisin{0,...,q−1}N,thenthereexistsannsuchthatu=w(n).
(iii) For every n, the digit-wise difference between w(n +1) and W(n) is
(p−q)ω.
| Two special | cases are worth | special notations; | we note: |     |     |
| ----------- | --------------- | ------------------ | -------- | --- | --- |
|             |                 | =W(0)              | =w(1).   |     |     |
|             | tp              | and                | gp       |     |     |
|             | q               |                    | q        |     |     |
Theinfinitewordtp isthemaximalelementwithrespecttothelexicographic
q
order of the label of all infinite paths of Tp that start from the root. Since
q
τ q (0) = 1, the infinite word q gp is the minimal element with respect to the
q
lexicographic order of the label of all infinite paths of Ip that start from the
q
root. Notice that, foranyrational p,0ω isthe minimalelementwithrespectto
q
the lexicographicorderofthe labelofallinfinite paths ofTp andthat, ifq =1,
|             |                  | W(n)=(p−1)ω, | w(n)=0ω | q         |         |
| ----------- | ---------------- | ------------ | ------- | --------- | ------- |
| that is, in | an integer base, |              | and     | for every | n in N. |
| Example     | 2: For p = 3,    |              |         |           |         |
q 2
t3
|     | =212211122121122121211221 |     |     | ··· |     |
| --- | ------------------------- | --- | --- | --- | --- |
2
|     | and g3 =101100011010011010100110 |     |     | ···. |     |
| --- | -------------------------------- | --- | --- | ---- | --- |
2
| which illustrates, | in particular, | Proposition | 22 (iii). |     |     |
| ------------------ | -------------- | ----------- | --------- | --- | --- |

74 S. AKIYAMA, CH. FROUGNY AND J. SAKAROVITCH Isr. J.Math.
InSection3,wordsofLp, andthus labelsoffinite pathsofTp,wereindexed
q q
fromrightto left or,ifone prefers,fromleft to rightby decreasingnonnegative
integers, always ending with 0; the possibility of extending the indexation to
the right after the ‘radix’ point, and of using decreasing negative integers, up
to minus infinity, for indexing the ‘fractional’ part of a writing was mentioned
at Section 2.3. When we deal with infinite words that will correspond to rep-
resentations of numbers with only fractional part — as it will be the case in
the next section — we find it much more convenient to change the convention
of indexing and use the positive indices in the increasing order (and starting
from 1) from left to right.
In particular, we write
gp =g
1
g
2
g
3
···,
q
and by induction and using Corollary 19 and the fact that the label of a node
is the value of its path label it then comes:
Corollary 23: G =π(q)=1andG =π(qg g ···g )for all k ∈N.
0 k 1 2 k
4.3. Evaluation of infinite words in Tp . According to the conventionwe
q
have just taken on the indexing of infinite words, the evaluation map takes the
following form:
i
1 q
(7) ∀a=a a ···∈A N π(.a)= a .
1 2 i
q p
i>1 (cid:18) (cid:19)
X
We usetheradixpoint‘.’onthe leftofthe infinitewordinordertomarkthe
positionoftheindex0anddistinguishclearlybetweentheuseoftheevaluation
map π in equations such as Corollary 23 and (7). Let a = a a ··· be in AN
1 2
and x=π(.a). With these notations we clearly have:
h
p
(8) x=π(a a ···a .a a ···), for all h∈N
1 2 h h+1 h+2
q
(cid:18) (cid:19)
h h
q q
(9) x= lim π(a a ···a )= lim π(a )
h→∞ p
1 2 h
h→∞ p
[h]
(cid:18) (cid:19) (cid:18) (cid:19)
As in an integer base system, we have:
Proposition 24: [7] The map π: A N →R is continuous.
Notation 25: Let us denote by Wp the subset of AN that consists of the labels
q
of infinite paths starting from the root of Tp.
q

Vol.168,2008 RATIONAL BASE NUMBER SYSTEMS 75
Note that the finite prefixes of the elements of Wp are the wordsin 0∗Lp. A
q q
direct consequence of Lemma 8 is the following.
Proposition 26: If q > 1, then no element of Wp, but 0ω, is eventually
q
periodic.
From (8), it then follows:
Lemma 27: Leta=a
1
a
2
··· be inWp andx=π(.a). Then, foreveryk ∈N,
q
k
p p−1
x =π(a a ···a )+ρ (x) withρ (x)=bπ(.a a ···)c< .
1 2 k k k k+1 k+2
q p−q
$(cid:18) (cid:19) %
Proof. The statement holds because π(a
1
a
2
···a
k
) is an integer as a is in Wp
q
and the inequality is strict as no word of Wp may end in (p−1)ω.
q
We call branching a node v of Tp if it has at least two children, that is, if
q
d(π(p(v))) has at least two elements.
Lemma 28: Let v be any branching node in Tp, and n = π(p(v)) its label.
q
Leta andb =a +qbeind(n)andletm =τ (n)andm =τ (n)=m +1.
1 1 1 1 a1 2 b1 1
Write W(m )=a a ··· and w(m )=b b ···. Then, it holds
1 2 3 2 2 3
(10) π(.a a a ···)=π(.b b b ···).
1 2 3 1 2 3
Proof. Proposition 22 (iii) directly yields the computation:
i
1 q q
π(.a a a ···)−π(.b b b ···)= (−q) +(p−q)
1 2 3 1 2 3
q p p
(cid:18) i>2(cid:18) (cid:19) (cid:19)
X
and the right member is clearly equal to 0.
We then define the two real numbers ωp and γ p by:
q q
(11) ωp =π(.tp) and γ p =π(.qgp),
q q q q
and Lemma 28 implies: γ p q =π(.0tp q )= q p ωp q . The next property is a kind of
a converse of Lemma 28 but a bit more technical.
Lemma 29: Suppose q > 2 and let k and r be two integers, k > q−1 and
p−q
r = q−2 . Let n be any non negative integer and u and v two words of the
p−q
l m

76 S. AKIYAMA, CH. FROUGNY AND J. SAKAROVITCH Isr. J.Math.
same length ` such that π(u)=n and π(v)=n+k. Then
`+r
q
π(.vw(n+k))−π(.uw(n))> ωp.
p q
(cid:18) (cid:19)
Proof. The following notation, inspired by Corollary 19, will be convenient:
p
µ(n)=τmd(n) (n)=
q
n
(cid:24) (cid:25)
for n in N, and of course µi+1(n) = µ(µi(n)). The proof goes in three steps.
Since p n − q−1 6 p n, the choice of k implies, for every n in N,
q q q
l m
p p p p q−1
(n+k) − n > (n+k)− n+ >k.
q q q q q
(cid:24) (cid:25) (cid:24) (cid:25) (cid:18) (cid:19)
Thus, since the left handside is an integer,
(12) ∀n∈N µ(n+k)>µ(n)+k+1 and ∀i∈N µi(n+k)>µi(n)+k+i.
It then holds, for every n, m, and z in N:
p p p p q−1
(n+m+z) > n + m + z−2 .
q q q q q
(cid:24) (cid:25) (cid:24) (cid:25) (cid:24) (cid:25)
The choice of r implies then
p q−1 p q−1 (p−q)r−(q−2)
(k+r)−2 >k+1+ r−2 =k+r+ >k+r.
q q q q q
And it then follows, by induction on j,
(13) µj(n+k+r)>µj(n)+G +k+r,
j−1
an inequality that follows from (12) for j =1. Indeed, it holds:
p p p
µ µj(n)+G +k+r = µj(n)+ G + (k+r)
j−1 j−1
q q q
(cid:24) (cid:25)
(cid:0) (cid:1) p q−1
>µj+1(n)+G + (k+r)−2
j
q q
>µj+1(n)+G +k+r.
j
Forsakeofbrevityletuswritenowa=uw(n)andb=vw(n+k). Bydefini-
tionofw(n)andofµi(n), itcomesπ(a .)=µi(n)forh=`+i. Equation(13)
[h]
may then be rewritten as
∀j ∈N π(b .)−π(a .)>G +k+r with h=`+r+(j−1),
[h] [h] j−1

Vol.168,2008 RATIONAL BASE NUMBER SYSTEMS 77
and from (9) it follows
`+r+j−1
q
π(.b)−π(.a)> lim (G +k+r)
j−1
j→+∞ p
(cid:18) (cid:19)
q
`+r
p q
j
= lim G .
j−1
(cid:18) p (cid:19) " q j→+∞ (cid:18) p (cid:19) #
Figure 6 shows the tree T3 again. But this time every node s is given an
2
ordinate equal to π(p(s)); nodes at the same level in the tree are given the
same abscissa (as in Figure 5) and the distance between two levels of the tree
is multiplied by q when the level increases, which gives the fractal aspect.
p
4.4. The Josephus Problem. The above definitions and notations allow us
to give another expression for the integer sequence (G ) .
k k∈N
Proposition 30: For every k in N, there exists an integer e , 0 6 e < q−1,
k k p−q
such that
p
k+1
G k = γ p −e k .
q q
j (cid:18) (cid:19) k
Proof. From the definition of γ p and as in Lemma 27, it follows:
q
k+1
p
γ p =π(qg 1 ···g k .)+ π(.g k+1 g k+2 ···) =G k +e k ,
q q
j (cid:18) (cid:19) k j k
where e is an integer strictly smaller than q−1 since g is in {0,...,q−1} for
k p−q i
every i>1.
Corollary 31: If p>2q−1 then, for every k in N, G k = γ p q p q k+1 .
Remark 32: Still in the case where p > 2q−1, then for ever(cid:4)y k(cid:0)>(cid:1)1, th(cid:5)e digit
g k of the p q -expansion of γ p q is obtained as follows:
(i) compute G = pG (ii) g =qG (mod p).
k+1 q k k+1 k+1
The definition of t(cid:6)he se(cid:7)quence G k and the computation of γ p have been
q
developed not only because they are important for the description of Tp but
q
also as they relate to a classical problem in combinatorics.
Inspiredbytheso-called“Josephusproblem”,OdlyzkoandWilfconsider,for
arealα>1,theiteratesofthefunctionf(x)=dαxe: f =1andf =dαf e
0 n+1 n
forn>0. Theyshow(in[17])thatinthe caseswhereα>2,orα=2−1/q for

| 78  |     | S. AKIYAMA, |     | CH. FROUGNY | AND | J. SAKAROVITCH |     | Isr. J.Math. |
| --- | --- | ----------- | --- | ----------- | --- | -------------- | --- | ------------ |
ω3
2
1 9 2
|     |     |           |         |         |          |           | 2 6 1 2 9 1                        |      |
| --- | --- | --------- | ------- | ------- | -------- | --------- | ---------------------------------- | ---- |
|     |     |           |         |         |          |           | 40 06 0 09 0                       |      |
|     |     |           |         |         |          |           | 2 1 5 9 1 8 9                      |      |
|     |     |           |         |         |          |           | 1 2 6 0 3 9 5 8 2 8 8 7 8          | 1.5  |
|     |     |           |         |         |          |           | 1 7 2 1 0 8 6                      |      |
|     |     |           |         |         |          |           | 1 1 3 8 0 5 7 2 8 5                |      |
|     |     |           |         |         |          | 11        | 2 5 3 7 1 5 6 0 8 4                |      |
|     |     |           |         |         |          | 1         | 2 2 5 5 1 8 3                      |      |
|     |     |           |         |         |          |           | 1 6 02 4 0 3 6 2 0 5 4 2 0 8 8 1 2 |      |
|     |     |           |         |         |          | 7         | 1 8 0                              |      |
|     |     |           |         |         |          |           | 2 1 3 5 1 5 3 2 7 9                |      |
|     |     |           |         |         |          |           | 2 3 2 5 2 0 7 8                    |      |
|     |     |           |         |         |          | 1 0       | 1 5 1 3 4 0 5 1 1 7 7              |      |
|     |     |           |         |         |          | 2         | 0 2 5 0 2 0 7 7 5 6                |      |
|     |     |           |         |         |          |           | 2 2 0 3 3 1 1 7 4                  |      |
|     |     |           |         |         |          | 2         | 2 2 4 9 2 7 3                      |      |
|     |     |           |         |         |          |           | 1 3 2 0 4 8 0 7 2                  |      |
|     |     |           |         |         |          |           | 1 1 4 0 2 1 1 4 7 1 7 7 0 1        |      |
|     |     |           |         |         | 4        |           | 2 3 1 4 6 2 0 6 9                  |      |
|     |     |           |         |         |          | 0 6 0 9   | 2 0 3 0 2 4 5 1 6 8                |      |
|     |     |           |         |         |          |           | 1 0 0 2 6 7                        |      |
|     |     |           |         |         |          |           | 1 3 2 9 1 4 4 0 6 6                |      |
|     |     |           |         |         |          |           | 1 9 1 4 3 1 6 6 4 5                |      |
|     |     |           |         |         |          |           | 2 2 2 8 2 0 4 2 2 0 6 3            |      |
|     |     |           |         |         |          |           | 2 4 1 1 6 2                        |      |
|     |     |           |         |         | 2        | 8         | 0 1 2 0 1 8 0 2 7 1 2 6 1          |      |
|     |     |           |         |         |          | 1         | 2 4 0 0 6 0                        |      |
|     |     |           |         |         |          |           | 1 2 6 0 3 9 1 5 5 8 9              | 1    |
|     |     |           |         |         |          | 5         | 1 1 7 1 3 8 2 0 5 7                |      |
|     |     |           |         |         |          |           | 1 1 2 5 3 7 1 5 6                  |      |
|     |     |           |         |         |          | 1         | 1 2 2 2 5 5                        |      |
|     |     |           |         |         |          | 7         | 1 6 0 2 4 0 3 6 0 5 5 3 4          |      |
|     |     |           |         | 2       |          |           | 2 2 3 1 3 5 1 5 2                  |      |
|     |     |           |         |         | 0 3      |           | 1 0 1 5 1 3 4 2 0 5 1              |      |
|     |     |           |         |         |          | 2         | 0 2 2 2 0 3 3 1 5 0                |      |
|     |     |           |         |         |          |           | 2 2 2 4 9                          |      |
|     |     |           |         |         |          |           | 1 4 0 2 1 1 3 2 0 4 4 7 8          |      |
|     |     |           |         | 1       |          | 4 6       | 1 2 3 1 1 4 6                      |      |
|     |     |           |         |         |          | 0         | 0 9 1 2 0 0 3 0 2 0 4 5            |      |
|     |     |           |         |         |          |           | 1 3 1 2 9 1 4 4                    |      |
|     |     |           |         |         |          |           | 2 1 9 2 4 3                        |      |
|     |     |           |         |         |          |           | 2 2 2 8 1 0 4 4 1 2                |      |
|     |     |           |         |         |          | 2         | 1 8 0 1 2 0 1 8 0 2 7 4 0          |      |
|     |     |           | 1       |         |          |           | 1 2 6 2 0 3 9                      |      |
|     |     |           |         |         |          | 5         | 1 1 7 2 5 1 3 8                    |      |
|     |     |           |         |         |          | 1         | 1 1 1 1 6 2 2 4 2 3 7              |      |
|     |     |           |         |         |          |           | 7 2 0 1 0 3 3 5 6                  |      |
|     |     |           |         |         | 2        | 0 3       | 1 0 0 1 5 1 2 3 3 4                |      |
|     |     |           |         |         |          |           | 2 2 2 2 2 0 3 3                    |      |
|     |     |           |         |         | 1        |           | 2 1 1 4 0 2 1 1 3 2                |      |
|     |     |           |         |         |          | 4         | 0 6 0 9 2 0 2 3 3 0 1              |      |
|     |     |           |         |         |          |           | 1 3 1 1 0 2 9                      | 0 .5 |
|     |     |           |         |         |          |           | 2 2 1 9 2 2 8                      |      |
|     |     |           |         | 1       |          | 2         | 1 8 0 1 2 0 1 8 0 2 7              |      |
|     |     |           |         |         |          |           | 5 1 1 7 1 2 6                      |      |
|     |     |           |         |         |          |           | 1 1 1 1 1 6 2 0 2 2 4 5            |      |
|     |     |           |         |         |          | 2 3       | 7 2 1 2 3                          |      |
|     |     |           |         |         |          | 0         | 2 2 1 0 0 1 5 2 2 2                |      |
|     |     | 2         |         |         |          | 1         | 4 6 9 1 1 4 0 2 1                  |      |
|     |     |           |         |         |          |           | 0 0 1 3 1 2 0                      |      |
|     |     |           |         |         |          |           | 2 8 2 0 1 2 2 0 1 1 8 9            |      |
|     |     |           |         |         | 1        |           | 5 1 1 1 7                          |      |
|     |     |           |         |         |          |           | 1 7 1 1 1 2 1 6                    |      |
|     |     |           |         | 2       |          | 2         | 0 3 2 2 1 0 0 1 5                  |      |
|     |     |           |         |         |          | 1         | 4 0 6 0 9 1 1 1 3 4                |      |
|     |     |           |         |         |          |           | 2 1 8 2 0 1 2                      |      |
|     |     |           |         |         |          | 1         | 1 5 1 1 1                          |      |
|     |     |           |         |         | 2        |           | 2 0 3 2 7 2 1 0                    |      |
|     |     |           |         |         |          |           | 1 4 0 6 0 9                        |      |
|     |     |           |         |         |          | 1         | 2 1 5 1 7 8                        |      |
|     |     |           |         |         |          | 2         | 1 2 0 3 4 2 0 6                    |      |
|     |     |           |         |         |          |           | 1 2 2 3 1 5                        |      |
|     |     |           |         |         |          | 2         | 1 1 0 2 4                          |      |
|     |     |           |         |         |          |           | 2 1 1 2 0 3                        |      |
|     |     |           |         |         |          |           | 2 2 2 1 1 1 2                      |      |
|     | 0   |           | 0       | 0       | 0        | 0 0 0 0   | 0 0 00 0 0 0 0 2 0 0               | 0    |
|     |     | 0         |         | 0       | 0        |           |                                    |      |
|     |     | Figure 6. | Another | view on | T3 (with | four more | levels)                            |      |
2
H(α)αn
| someintegerq |     | >2,thenthereexistsaconstantH(α)suchthatf |     |     |     |     |     | n = |
| ------------ | --- | ---------------------------------------- | --- | --- | --- | --- | --- | --- |
n>0.
for all
(cid:4) (cid:5)

| Vol.168,2008 |     | RATIONAL | BASE | NUMBER | SYSTEMS |     |     | 79  |
| ------------ | --- | -------- | ---- | ------ | ------- | --- | --- | --- |
p,
Thus, we obtain the same result as in [17] for any rational α = with
q
|     |     |     | H(p | p   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
p > 2q−1, and we find ) = γ p = ωp . Our method does not yield an
|     |     |     | q   | q q | q   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
“independent” way of computing this constant, as was called for in [17], but
| the p-expansion |     | of ωp | gives at least | an easy | algorithm. |     |     |     |
| --------------- | --- | ----- | -------------- | ------- | ---------- | --- | --- | --- |
q
q
In the case where q = p −1 (the Josephus case), the constant ωp is the
q
constant K(p) in [17]. In this case the integer e of Proposition 30 is less than
k
| p−2, and | this is | the same | bound | as in [17]. |     |     |     |     |
| -------- | ------- | -------- | ----- | ----------- | --- | --- | --- | --- |
p
Example3: For = 3, the constantω3 isthe constantK(3)alreadydiscussed
|         |                                   | q 2     |            | 2   |     |     |     |     |
| ------- | --------------------------------- | ------- | ---------- | --- | --- | --- | --- | --- |
| in [17, | 11, 24]. Its                      | decimal | expansion: |     |     |     |     |     |
|         | ω3 =1.622270502884767315956950982 |         |            |     |     |     | ··· |     |
2
is recorded as Sequence A083286 in [23]. Observe that, in the same case, the
| sequence | (G ) | is Sequence | A061419 | in  | [23]. |     |     |     |
| -------- | ---- | ----------- | ------- | --- | ----- | --- | --- | --- |
k k>1
| 5. Representation |     | of  | the reals |     |     |     |     |     |
| ----------------- | --- | --- | --------- | --- | --- | --- | --- | --- |
AN
| Every infinite | word | a in | is given | a real | value x | by π: |     |     |
| -------------- | ---- | ---- | -------- | ------ | ------- | ----- | --- | --- |
x=π(.a),
p-representationofx.
| andaiscalleda |     |     |     |     | Ourpurposehereisto |     | associatewith |     |
| ------------- | --- | --- | --- | --- | ------------------ | --- | ------------- | --- |
q
every realnumber a p-representationwhich will be as canonicalas possible. In
q
contrast with what is done in Pisot base number systems, where the canonical
representation,the greedy expansion, is defined by analgorithmwhich com-
p-expansions
putes it for every real, we set these canonical a priori. Then we
q
have to prove: first, that they represent indeed the reals and, second, to what
| extent | they are canonical. |     |     |     |     |     |     |     |
| ------ | ------------------- | --- | --- | --- | --- | --- | --- | --- |
In a second part, we give an algorithmic way to compute a p-representation
q
p-representation.
| which we | call the | companion |     |     | This | representation | is  | not on |
| -------- | -------- | --------- | --- | --- | ---- | -------------- | --- | ------ |
q
the alphabet A anymore but on a larger alphabet with negative digits. We
|             |      |         |             |     | p-expansion |      |               | p-  |
| ----------- | ---- | ------- | ----------- | --- | ----------- | ---- | ------------- | --- |
| investigate | then | how one | can recover | the |             | from | the companion |     |
|             |      |         |             |     | q           |      |               | q   |
representationandit isfromtheir relationshipsthatweshallderiveinthe next
| section | the new results |     | on the power | of rational | numbers. |     |     |     |
| ------- | --------------- | --- | ------------ | ----------- | -------- | --- | --- | --- |
5.1. The p-expansions of real numbers. As announced, the set of p-
|            | q          |     |            |                      |     |     |     | q   |
| ---------- | ---------- | --- | ---------- | -------------------- | --- | --- | --- | --- |
| expansions | is defined | a   | priori and | not algorithmically. |     |     |     |     |
Definition 33: The set of expansions in the p number systems is Wp.
q
q

| 80  | S.  | AKIYAMA, | CH. | FROUGNY |     | AND J. | SAKAROVITCH |     | Isr. J.Math. |     |
| --- | --- | -------- | --- | ------- | --- | ------ | ----------- | --- | ------------ | --- |
p-expansionoftherealx=π(.a)and
| Inotherwords,anelementaofWp |     |     |     |     | isa |     |     |     |     |     |
| --------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
q q
| converselyanyelementofAN |     |     |     |                        |     |     |        | p-expansion. |     |     |
| ------------------------ | --- | --- | --- | ---------------------- | --- | --- | ------ | ------------ | --- | --- |
|                          |     |     |     | whichdoesnotbelongtoWp |     |     | isnota |              |     |     |
|                          |     |     |     |                        |     |     | q      | q            |     |     |
p-expansionsare
ThefollowingLemma34andTheorem2tellrespectivelythat
q
| not too many | nor | too | few and | vindicate | the   | definition. |     |     |     |     |
| ------------ | --- | --- | ------- | --------- | ----- | ----------- | --- | --- | --- | --- |
| Lemma        | 34: |     |         | →R        |       |             |     |     |     |     |
|              | The | map | π: Wp   | is        | order | preserving. |     |     |     |     |
q
Proof. Let a and b be in Wp. If a v b then, for every k in N, a a ···a k v
|     |     |     |     | q   |     |     |     | 1   | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
)6π(b
b 1 b 2 ···b k and then, by Corollary 12, π(a 1 a 2 ···a k 1 b 2 ···b k ). By (9),
π(.a)6π(.b).
By contrast, it follows from the examples given after Corollary 12 that the
AN
map π: → R is not order preserving. Let Xp = π(Wp). The elements of
|     |     |     |     |     |     | q   | q   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Xp arenonnegativerealnumbersless thanorequalto ωp: Xp ⊆[0,ωp](note
| q   |       |     |     |     |     |     | q   | q   | q   |     |
| --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ωp  | p−1). |     |     |     |     |     |     |     |     |     |
that <
| q       | p−q   |        |        |     |          |     |              |      |     |      |
| ------- | ----- | ------ | ------ | --- | -------- | --- | ------------ | ---- | --- | ---- |
| Theorem | 2:    |        |        |     |          |     | p-expansion, |      |     |      |
|         | Every | realin | [0,ωp] | has | at least | one |              | that | is, | Xp = |
|         |       |        |        | q   |          |     | q            |      |     | q    |
[0,ωp].
q
AN
Proof. By definition, the set Wp is the set of infinite words w in such that
q
|            |      | 0∗    |     | 0∗    | prefix-closed |     |         |     |            |     |
| ---------- | ---- | ----- | --- | ----- | ------------- | --- | ------- | --- | ---------- | --- |
| any prefix | of w | is in | Lp. | As Lp | is            |     | — since | Lp  | is prefix- |     |
|            |      |       | q   |       | q             |     |         |     | q          |     |
closed and the empty word belongs to Lp — Wp is closed (see [19]) in the
|     |     |     |     |     |     | q   | q   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
compact set AN, hence compact. Since π is continuous, Xp is closed.
q
Suppose that [0,ωp]\Xp is a nonempty open set, containing a real u. Let
|     |     | q   | q   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
y = sup{x ∈ Xp : x < u} and z = inf{x ∈ Xp : x > u}. Since Xp is closed,
|     |     | q   |     |     |     | q   |     |     | q   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
p
y and z both belong to Xp . Let a = a 1 a 2 ··· be the largest -expansion of
|     |     |     | q   |     |     |     |     | q   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
y and b = b b ··· the smallest p-expansion of z (in the lexicographic order).
1 2
q
Of course, a @ b since a 6= b. Let a ···a be the longest common prefix
|     |     |     |     |     | 1   | N   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
of a and b (with the convention that N can be 0). Set m = π(a ···a .),
|       |        |      |           |        |      |       |           |     | 1   | N   |
| ----- | ------ | ---- | --------- | ------ | ---- | ----- | --------- | --- | --- | --- |
| n=π(a | ···a a | .)   | and p=π(a |        | ···a | b .). | Then      |     |     |     |
| 1     | N      | N+1  |           | 1      | N    | N+1   |           |     |     |     |
|       | ava    | ···a | a         | W(n)@a |      | ···a  | b w(p)vb. |     |     |     |
|       |        | 1    | N         | N+1    | 1    | N     | N+1       |     |     |     |
By the choice of b, π(.a ···a a W(n)) < z, and by the choice of a, a =
|        |         |                | 1   | N N+1 |     |      |         |     |     |     |
| ------ | ------- | -------------- | --- | ----- | --- | ---- | ------- | --- | --- | --- |
| a ···a | a W(n). | Symmetrically, |     |       | b=a | ···a | b w(p). |     |     |     |
| 1 N    | N+1     |                |     |       | 1   | N    | N+1     |     |     |     |
d(m)
If a N+1 +q <b N+1 , then there exists a digit c in suchthat a N+1 +q 6
|     |     | c0  | AN  |     | c   |     | cc0 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
c < b N+1 . For any in such that = a 1 ···a N is in Wp (and there
q
| exist some), | we  | have |     |     |     |     |     |     |     |     |
| ------------ | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
a@c@b.

| Vol.168,2008 |     |     | RATIONAL | BASE | NUMBER |     | SYSTEMS |     | 81  |
| ------------ | --- | --- | -------- | ---- | ------ | --- | ------- | --- | --- |
Whatever the value of π(.c), y or z, we have a contradictionwith the extremal
| choice of | a and | b.  |     |     |     |     |     |     |     |
| --------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
If a N+1 + q = b N+1 , then p = n + 1 and z = y by Lemma 28, hence a
| contradiction. |     | And thus | Xp  | =[0,ωp]. |     |     |     |     |     |
| -------------- | --- | -------- | --- | -------- | --- | --- | --- | --- | --- |
|                |     |          |     | q        | q   |     |     |     |     |
A word in Wp is said to be eventually maximal (resp., eventually min-
q
imal) if it has a suffix which is a maximal (resp., minimal) word. From
| Lemma | 28, follows |     |     |     |     |     |     |     |     |
| ----- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
Proposition35: IfainWp iseventuallymaximal,thenx=π(.a)hasanother
| p-expansion |       |     |            | q        |     |                 |     |     |     |
| ----------- | ----- | --- | ---------- | -------- | --- | --------------- | --- | --- | --- |
|             | which | is  | eventually | minimal, |     | and conversely. |     |     |     |
q
Theorem 36: The set of reals in Xp that have more than one p-expansion is
q
|     |     |     | p-expansions |     | q   |     |     |     |     |
| --- | --- | --- | ------------ | --- | --- | --- | --- | --- | --- |
countably infinite. The of such reals are eventually maximal or
q
| eventually | minimal. |     |     |     |     |     |     |     |     |
| ---------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
We have seen, with Lemma 28, that to every branching node in Tp cor-
q
p-expansions.
| responds | a real | with | at least | two |     |     | The theorem | will thus | be  |
| -------- | ------ | ---- | -------- | --- | --- | --- | ----------- | --------- | --- |
q
| established | when | the | following | proposition |            | will | be proved. |              |     |
| ----------- | ---- | --- | --------- | ----------- | ---------- | ---- | ---------- | ------------ | --- |
| Proposition |      | 37: |           |             |            |      |            | p-expansion. |     |
|             |      | Let | x be      | a real      | in [0,ωp], | with | more than  | one          |     |
|             |      |     |           |             |            | q    |            | q            |     |
Then x has at most k +1 p-expansions, where k is the least integer strictly
q
greaterthan q−1,andcanbe associatedwith atmostk branchingnodes ofTp.
p−q
q
The smallest of these expansions is eventually maximal and the largest even-
tually minimal; the others, if any, are both eventually maximal and eventually
minimal.
p-expansions
| Proof. | Let R = | π−1(x) | ∩Wp | be  | the (closed) |     | set of | of x. | Let |
| ------ | ------- | ------ | --- | --- | ------------ | --- | ------ | ----- | --- |
|        |         |        |     | q   |              |     | q      |       |     |
p-expansion
a=a 1 a 2 ··· be the smallest and b=b 1 b 2 ··· the largest of x (in
q
the lexicographic order) and, as above, let a ···a be the longest common
|        |          |         |     |            |      | 1   | N          |     |     |
| ------ | -------- | ------- | --- | ---------- | ---- | --- | ---------- | --- | --- |
| prefix | of a and | b (with | the | convention | that | N   | can be 0). |     |     |
Letc=c c ··· beinRanddifferentfrom(andthussmallerthan)b. Wefirst
1 2
claim that it does not exist any integer h such that π(b .)−π(c .)>k+1.
|          |                    |     |        |         |              |     | [h]           | [h]     |      |
| -------- | ------------------ | --- | ------ | ------- | ------------ | --- | ------------- | ------- | ---- |
|          |                    |     |        | .)=n−1, |              |     | .)=m>n+k      |         |      |
| Suppose  | the contrary,write |     |        | π(c [h] |              | π(b | [h]           | and let | d be |
| the word | of 0∗Lp            | of  | length | h such  | that π(d)=n. |     | It then holds |         |      |
q
|     |     |     | c@dw(n)@b |     |     | w(m)vb, |     |     |     |
| --- | --- | --- | --------- | --- | --- | ------- | --- | --- | --- |
[h]

| 82        | S. AKIYAMA,          | CH. FROUGNY | AND J. SAKAROVITCH | Isr. J.Math. |
| --------- | -------------------- | ----------- | ------------------ | ------------ |
| and thus, | by Lemma 29,         |             |                    |              |
|           | π(.c)6π(.dw(n))<π(.b |             | w(m))6π(.b),       |              |
[h]
which contradicts π(.c) = π(.b) = x. This directly implies that R, which
consists of the c in Wp such that a v c v b, contains at most k+1 elements
q
and the corresponding subtree of Tp at most k branching nodes.
q
Suppose now that for an integerh greaterthan N, c is not the ‘maximal’
h+1
digit, thatis, c is smallerthanMd(π c . ). Letus write c0 =W(π c ).
|     | h+1 |     | [h] | h [h] |
| --- | --- | --- | --- | ----- |
It then holds:
|     |     |     | (cid:0) (cid:1) | (cid:0) (cid:1) |
| --- | --- | --- | --------------- | --------------- |
|     |     | c@c | c0 @b.          |                 |
[h] h
From this we deduce that the sequence of integers h such that c h+1 is not the
‘maximal’ digit is finite (and smaller than k) and thus that c is eventually
maximal. Symmetrically,any p-expansioninR thatisdifferentfrom(andthus
q
| larger than) | a is eventually | minimal. |     |     |
| ------------ | --------------- | -------- | --- | --- |
Itfollowsinparticularthatifp>2q thennorealnumber hasmorethantwo
p-expansions.
A simple combinatorial argument allows to widen the condition
q
p 3.
| — and to | recover the case | =   |     |     |
| -------- | ---------------- | --- | --- | --- |
q 2
p-
Corollary 38: If p > 2q −1, then no real number has more than two
q
expansions.
Proof. Suppose p = 2q−1 since the other cases are already settled by Propo-
p-expansions,
sition 37. If x has more than two then by Proposition 37 one is
q
both eventually maximal and eventually minimal and thus eventually written
| (cf. Proposition | 22) on | the alphabet: |     |     |
| ---------------- | ------ | ------------- | --- | --- |
{0,...,q−1}∩{p−q,...,p−1}={q−1}
reduced to one letter, since p−q =q−1. Contradiction, since no p-expansion
q
| is eventually | periodic. |     |     |     |
| ------------- | --------- | --- | --- | --- |
Remark 39: In contrast with the classical representations of reals, the finite
prefixes of a p-expansion of a real number, completed by zeroes, are not p-
q q
expansionsofrealnumbers(thoughtheycanbegivenavaluebythe functionπ
w0ω
of course), that is to say, if a non empty word w is in Lp, then the word
q
| does not | belong to Wp. |     |     |     |
| -------- | ------------- | --- | --- | --- |
q

| Vol.168,2008 |     | RATIONAL |     | BASE | NUMBER SYSTEMS |     |     | 83  |
| ------------ | --- | -------- | --- | ---- | -------------- | --- | --- | --- |
p-representation
| 5.2. The | companion |     |     |     | and the | co-converter. |     | A fea- |
| -------- | --------- | --- | --- | --- | ------- | ------------- | --- | ------ |
q
p-expansion
ture of the of the integers is that it is computed ‘least significant
q
digit first’, that is, from right to left. This is quite a reasonable process for
integers, and becomes problematic when it comes to the reals and to the com-
putationfromrighttoleftofarepresentationwhichisinfinitetotheright.5 This
p-representation
| difficulty | is somewhatovercomewiththe |     |     |     | definition | ofanother |     |     |
| ---------- | -------------------------- | --- | --- | --- | ---------- | --------- | --- | --- |
q
for the reals; it can be computed with any prescribed precision (provided we
cancomputeinQwiththesameprecision)andsomehowfromlefttoright. The
price we have to pay for this is that we use a larger alphabet of digits, contain-
ing negative digits, exactly in the same way as the Avizienis representation
of reals which uses negative digits and allows to perform addition from left to
| right (cf. | [2]). |     |              |         |     |     |     |     |
| ---------- | ----- | --- | ------------ | ------- | --- | --- | --- | --- |
| Let ψ:     | R →Z  | be  | the function | defined | by: |     |     |     |
+
p
|     |     |     | ψ(x)=q |     | x −pbxc. |     |     |     |
| --- | --- | --- | ------ | --- | -------- | --- | --- | --- |
q
|     |     |     |     | j(cid:18) | (cid:19) k |     |     |     |
| --- | --- | --- | --- | --------- | ---------- | --- | --- | --- |
Lemma 40: The function ψ is periodic of period q and for all x in R , ψ(x)
+
| belongs | to the | digit alphabet |     |     |     |     |     |     |
| ------- | ------ | -------------- | --- | --- | --- | --- | --- | --- |
C ={−(q−1),...,0,1,...,p−1}.
Proof. The function ψ is clearly periodic, of period q. It holds:
|     |     | p                 | p        | p        | p                           | p          |     |     |
| --- | --- | ----------------- | -------- | -------- | --------------------------- | ---------- | --- | --- |
|     |     | x−                | <        | bxc6     | x<                          | x +1.      |     |     |
|     |     | q                 | q        | q        | q                           | q          |     |     |
|     |     | (cid:18) (cid:19) | (cid:18) | (cid:19) | (cid:18) (cid:19) j(cid:18) | (cid:19) k |     |     |
This line being multiplied by q, the two rightmost inequalities give −q <ψ(x)
p
andconsideringthatq x −pxisnonpositive,theleftmostinequalitygives
q
| ψ(x)<p. |     |     | (cid:4)(cid:16) (cid:17) | (cid:5) |     |     |     |     |
| ------- | --- | --- | ------------------------ | ------- | --- | --- | --- | --- |
Definition 41: For every x in R , the infinite sequence ϕ(x) defined by:
+
n−1
p
| ϕ(x)=c=c |     | c ···c | ··· | with | c =ψ        | x for every | n≥1 |     |
| -------- | --- | ------ | --- | ---- | ----------- | ----------- | --- | --- |
|          |     | 1 2    | n   |      | n           |             |     |     |
|          |     |        |     |      |  (cid:18) q | !           |     |     |
(cid:19)
| is called | the companion |     | p-representation |     | of x. |     |     |     |
| --------- | ------------- | --- | ---------------- | --- | ----- | --- | --- | --- |
q
5
AsW.Allensaid: “Theinfiniteisprettyfar,especiallytowardstheend.”

84 S. AKIYAMA, CH. FROUGNY AND J. SAKAROVITCH Isr. J.Math.
ψ(x) ψ(x) 6
5
2 4
3
1 2
1
0 0
1 2 x −1 1 2 3 x
−1 −2
(a) p = 3 (b) p = 7
q 2 q 3
Figure 7. The function ψ
Ifq =1,c ispreciselythen-thdigitaftertheradixpointintheexpansionofx
n
in base p. An obvious computation yields, with the notation of Definition 41,
n n
p p
(14) π(c ···c .)= x − bxc
1 n
q q
j(cid:18) (cid:19) k (cid:18) (cid:19)
from which the name ‘companion representation’ is easily justified (recall that
{x} denote the fractional part of the number x: {x}=x−bxc):
Proposition 42: For every x in R , ϕ(x) is a p-representationof {x}.
+ q
Proof. From (9), it comes:
n n n
q q p
π(.ϕ(x))= lim π(c ···c .)= lim x −bxc=x−bxc
1 n
n→∞ p n→∞ p q
(cid:18) (cid:19) (cid:18) (cid:19) j(cid:18) (cid:19) k
since the limit when n tends to infinity of q n p n x is x.
p q
(cid:0) (cid:1) (cid:4)(cid:16) (cid:17) (cid:5)
Let x be in [0,ωp
q
], hxip
q
= a = a
1
a
2
··· its p
q
-expansion, and ϕ(x) = c =
c c ··· its companion representation. As in Lemma 27, we note ρ (x) =
1 2 n
π(.a a ···) and it holds: 0 ≤ ρ (x) < p−1. From the same lemma,
n+1 n+2 n p−q
fjor k =n and k =kn−1, and from the definition of c
n
:
n−1 n n−1
p p p
c =ψ x =q x −p x ,
n
q q q
(cid:18) (cid:19) ! (cid:22)(cid:18) (cid:19) (cid:23) $(cid:18) (cid:19) %
it comes, since qπ(a ···a )=pπ(a ···a )+a :
1 n 1 n−1 n
(15) c +pρ (x)=a +qρ (x).
n n−1 n n

| Vol.168,2008 |     |     | RATIONAL |     | BASE NUMBER |     | SYSTEMS |     | 85  |
| ------------ | --- | --- | -------- | --- | ----------- | --- | ------- | --- | --- |
Definition43: LetAp =hH,C×A,F,H,Hibetheletter-to-letter(left)trans-
q
p−1}andwhosesetoftransitions
| ducerwithsetofstatesH |     |     |     | ={h∈N|06h< |     |     |     |     |     |
| --------------------- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- |
p−q
| F is | defined               | by: |            |              |     |             |     |     |     |
| ---- | --------------------- | --- | ---------- | ------------ | --- | ----------- | --- | --- | --- |
|      |                       |     | h,(c,a),h0 |              |     | ph+c=qh0+a. |     |     |     |
| (16) |                       |     |            | ∈F           | ⇐⇒  |             |     |     |     |
| By   | comparison(cid:0)with |     |            | (6): (cid:1) |     |             |     |     |     |
| (6)  |                       |     | z,(d,a),z0 | ∈E           | ⇐⇒  | qz+d=pz0+a. |     |     |     |
we recognize that(cid:0)Ap is the(cid:1)transposed automaton of the converter C (once
C
q
the label of the states have been changed to their opposite). Equation (15)
| amounts | then | to  | the proof | of the | following. |     |     |     |     |
| ------- | ---- | --- | --------- | ------ | ---------- | --- | --- | --- | --- |
Theorem 44: Let x be a realin [0,ωp], c its companionrepresentationand a
q
p-expansion
a of x. Then (c,a) is the label of an infinite path which begins in
q
| the | state ρ | (x)=bxc | in  | the transducer |     | Ap. |     |     |     |
| --- | ------- | ------- | --- | -------------- | --- | --- | --- | --- | --- |
0
q
Let us write the digit alphabet C ={−(q−1),...,0,1,...,p−1}, the image
of the function ψ, as the disjoint union C = C ∪C ∪C with C = {−(q−
|             |     |                |     |     |       |               | 1 2 3 | 1   |     |
| ----------- | --- | -------------- | --- | --- | ----- | ------------- | ----- | --- | --- |
| 1),...,−1}, |     | C ={0,...,q−1} |     |     | and C | ={q,...,p−1}. |       |     |     |
|             |     | 2              |     |     | 3     |               |       |     |     |
If p>2q−1, the interesting case which we have alreadyconsidered, Ap has
q
then only two states. The transducer Ap is drawnat Figure 8 (a) and the case
q
p 3
| =   | at Figure |     | 8 (b) (compare |     | with Figure | 4   | (b) above). |     |     |
| --- | --------- | --- | -------------- | --- | ----------- | --- | ----------- | --- | --- |
q 2
|     |     |     |       |     |           |     | (0,0) | (1,0) |     |
| --- | --- | --- | ----- | --- | --------- | --- | ----- | ----- | --- |
|     |     |     |       |     |           |     | (1,1) | (0,1) |     |
|     |     |     | (a,a) |     | (c,c+p−q) |     | (2,2) | (1,2) |     |
∀a∈C2∪C3
|     |     |     |     | (d,d+p) |     |     | (1,2) |     |     |
| --- | --- | --- | --- | ------- | --- | --- | ----- | --- | --- |
∀b∈C3
|     |     |     |     | 0   | 1   |     | 0   | 1   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
∀c∈C1∪C2
|     |     |     |     | (b,b−q) |     |     | (2,0) |     |     |
| --- | --- | --- | --- | ------- | --- | --- | ----- | --- | --- |
∀d∈C1
|     | (a)       | ThegeneralcaseAp,p>2q−1. |      |                |      |          | (b) ThetransducerA3. |        |     |
| --- | --------- | ------------------------ | ---- | -------------- | ---- | -------- | -------------------- | ------ | --- |
|     |           |                          |      | q              |      |          |                      | 2      |     |
|     | Figure    | 8.                       | The  | transducer     | that | converts | the companion        | repre- |     |
|     | sentation |                          | into | a p-expansion. |      |          |                      |        |     |
q
The computation of the companion representation is the first step of the
“algorithm”for the computationof p-expansionsofthe realnumbers. Let xbe
q

| 86  | S. AKIYAMA, | CH. | FROUGNY | AND | J. SAKAROVITCH |     | Isr. | J.Math. |
| --- | ----------- | --- | ------- | --- | -------------- | --- | ---- | ------- |
in [0,ωp], and let c be its companion representation. Let n be a fixed (large)
q
positive integer and v =c 1 ···c n be the prefix of length n of c. When v is read
fromrighttoleftbytheconverterC C ,whichisthetransposedofAp,andtaking
q
astatesasinitialstate,theoutputisawordf(s)
oflengthnonthealphabetA
andwhichdependsupons. Themaximalcommonprefixofallthesewordsf(s)
| is the beginning | of  | all the p-expansions |     | of x. |     |     |     |     |
| ---------------- | --- | -------------------- | --- | ----- | --- | --- | --- | --- |
q
To get longer prefixes one has to make the computation again with an n0
howlargethisn0
| largerthann, | butit    | is notpossibleto      |     | knowinadvance |     |     |     | hasto |
| ------------ | -------- | --------------------- | --- | ------------- | --- | --- | --- | ----- |
| be in order  | to get a | better approximation. |     |               |     |     |     |       |
A characterization of the companion representation of the reals that have
| multiple | p-expansions | is given | now. |     |     |     |     |     |
| -------- | ------------ | -------- | ---- | --- | --- | --- | --- | --- |
q
Proposition 45: Suppose that p ≥ 2q−1. A real x has two p-expansions if
q
N
| and only | if its companion | representationis |     |     | eventually | in C | .   |     |
| -------- | ---------------- | ---------------- | --- | --- | ---------- | ---- | --- | --- |
2
Proof. Underthehypothesis,Ap hasonlytwostates,labeledwith0and1,and
q
if a digitc belongs to C (resp.,to C ), thena transitionlabeled (c,a)goesout
|            |           | 1          |     | 3   |     |     |     |     |
| ---------- | --------- | ---------- | --- | --- | --- | --- | --- | --- |
| from state | 1 (resp., | from state | 0). |     |     |     |     |     |
Let x be a real and c its companion representation. By Theorem 2, x has
|          | p-expansion | a   |     |         | (c,a) |        |          |             |
| -------- | ----------- | --- | --- | ------- | ----- | ------ | -------- | ----------- |
| at least | one         | and | by  | Theorem | 44,   | is the | label of | an infinite |
q
path in Ap.
q
If c is not eventually in CN, then there is an increasing sequence of indices
2
(n ) such that c belongs to C ∪C . The state from which the transition
| i   | ni  |     | 1   | 3   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
starts labeled (c ,.) is uniquely determined. As the transducer Ap is co-
|     | ni  |     |     |     |     |     |     | q   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
deterministic, i.e. input co-deterministic, this implies — by reading backwards
from the indices where the state is determined — that the infinite path labeled
| by (c,a) | is unique | and x can | have | only one | p-expansion. |     |     |     |
| -------- | --------- | --------- | ---- | -------- | ------------ | --- | --- | --- |
q
CN,
Assume now that c is eventually in that is, there exists N > 0 such
2
that for any n ≥ N, c belongs to C . In the transducer Ap there are no
|     |     | n   |     | 2   |     |     | q   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
transitions from state 0 to state 1, or from state 1 to state 0, with input label
in C . Thus the path with label (c,a) stays eventually in state 0 or in state
2
1. Suppose it stays eventually in state 0, that is a stays eventually in CN as
2
well, hence is a minimal word. By Proposition 35, x has another p-expansion.
q
Converselyif the pathlabeledby (c,a) stayseventuallyin state1,then astays
CN,
eventually in hence is a maximal word, and for the same reason x has
3
another p-expansion.
q

| Vol.168,2008 |                | RATIONAL | BASE | NUMBER     | SYSTEMS     |     |         |     | 87  |
| ------------ | -------------- | -------- | ---- | ---------- | ----------- | --- | ------- | --- | --- |
| 6. On        | the fractional | part     | of   | the powers | of rational |     | numbers |     |     |
Wearenowinapositiontoexplainhowthecharacterizationofthe p-expansions
q
of the reals applies to the study of the distribution of the powers of a rational
numberaspresentedintheintroduction,howitallowstoproveTheorem3and
howcloseitisfromtheoriginaldescriptionofthe‘conjectured’Z-numbers. For
that purpose, we firstgivethe descriptionof the inverseofthe function ψ —in
the case that really interest us, namely, when p>2q−1 — and for easiness of
| writing, | of the function | ψ(qx) | indeed. |     |     |     |     |     |     |
| -------- | --------------- | ----- | ------- | --- | --- | --- | --- | --- | --- |
Lemma 46: Suppose p ≥ 2q−1. For every c in C = {0,...,q−1} let k be
|     |     |     |     |     |     | 2   |     |     | c   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the unique integer in A = {0,...,p−1} such that q k c = c (mod p). Then
1k ,1(k
ψ(qx)=c if, and only if, {x} belongs to the interval c c +1) .
p p
|     |     |     |     |     |     | th(cid:2)at |     | are(cid:2) |     |
| --- | --- | --- | --- | --- | --- | ----------- | --- | ---------- | --- |
Proof. The uniqueness of k c follows from the fact p and q coprime:
| q(k−k0)= |            |            |        | =k0  |        |      | k0     |       | k0  |
| -------- | ---------- | ---------- | ------ | ---- | ------ | ---- | ------ | ----- | --- |
|          | 0 (mod     | p) implies | k      | (mod | p) and | thus | k = if | k and | are |
| both in  | A. For the | same       | reason |      |        |      |        |       |     |
ψ(qx)=qbpxc−pbqxc=c
impliesthatthereexistsauniquepair(k ,j )suchthatbpxc=k andbqxc=j
|          |        |       |        | c   | c   |     | c   |     | c   |
| -------- | ------ | ----- | ------ | --- | --- | --- | --- | --- | --- |
| and with | k in A | and j | in C . |     |     |     |     |     |     |
|          | c      | c     | 2      |     |     |     |     |     |     |
Hence ψ(qx) = c if, and only if, x ∈ 1j ,1(j +1) 1k ,1(k +1) . By
|            |       |          |        |             | q c q c |                 | p c p | c   |         |
| ---------- | ----- | -------- | ------ | ----------- | ------- | --------------- | ----- | --- | ------- |
| hypothesis | on c, | and on p | and q, | it holds    |         |                 |       |     |         |
|            |       |          |        | (cid:2)     |         | (cid:2)T(cid:2) |       |     | (cid:2) |
|            |       | 06qk     | c −pj  | c 6q−16p−q. |         |                 |       |     |         |
|            |       |          |        |             | 1j 1k   |                 | 1(k   | 1(j |         |
Dividing these inequalities by pq it comes c 6 c and c +1)6 c +1)
|         |              |     |     |     | q p |     | p   | q   |     |
| ------- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
| and the | lemma holds. |     |     |     |     |     |     |     |     |
p
Notation 47: For a fixed rational we denote by Yp the subset:
|     |     |     |     | q   |     | q   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1 1
|           |          | Yp      | =           |       | k c , (k c +1) |     |     |     |     |
| --------- | -------- | ------- | ----------- | ----- | -------------- | --- | --- | --- | --- |
|           |          |         | q           | p     | p              |     |     |     |     |
|           |          |         | 06c [       | 6q−1h |                | h   |     |     |     |
| where the | k ’s are | defined | as in Lemma |       | 46.            |     |     |     |     |
c
The set Yp is a subset of 0,1 that consists of the union of q intervals of
q
1.
| length | For instance: |     | (cid:2) | (cid:2) |     |     |     |     |     |
| ------ | ------------- | --- | ------- | ------- | --- | --- | --- | --- | --- |
p
|     |     |     |      | 1   | 2      |     |     |     |     |
| --- | --- | --- | ---- | --- | ------ | --- | --- | --- | --- |
|     |     |     | Y3 = | 0,  | ∪ ,1 . |     |     |     |     |
|     |     |     | 2    | 3   | 3      |     |     |     |     |
Lemma 46 may be reworded as ψ(qx)∈C h h h if and h only if {x}∈Yp.
2
q

| 88  |     | S. AKIYAMA, |     | CH. FROUGNY | AND | J. SAKAROVITCH | Isr. J.Math. |
| --- | --- | ----------- | --- | ----------- | --- | -------------- | ------------ |
Remark48: Looselyspeaking,thesetYp correspondstothewayofdistributing
q
as evenly as possible q intervals of length 1 inside 0,1 . Another way to
p
describeYp is,aswetrytorepresentatFigure9,tocons ider theChristoffelword
|     | q   |     |     |     |     | (cid:2) (cid:2) |     |
| --- | --- | --- | --- | --- | --- | --------------- | --- |
that connects the originto the point (p,q): this wordcontains q occurrencesof
b’sandq runsofa’s withpa’sintotal. Ifthe abscissaisscaledby 1,the firsta
p
in eachofthe q runs correspondsto one ofthe intervals that composeYp. (For
q
| Christoffel | words, |     | see [14], | for instance.) |        |     |     |
| ----------- | ------ | --- | --------- | -------------- | ------ | --- | --- |
| ψ(qx)       |        |     |           |                | ψ(qx)6 |     |     |
5
|     | 2   |     |     |     | 4   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
3
|     | 1   |     |     |     | 2   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
1
|     | 0   |            |     |              | 0   |                    |     |
| --- | --- | ---------- | --- | ------------ | --- | ------------------ | --- |
|     |     |            |     | 1 x          | −1  |                    | 1 x |
| −1  |     |            |     |              | −2  |                    |     |
|     | p 3 |            |     |              |     | p 7                |     |
| (a) | =   | k0=0,k1=2. |     |              | (b) | = k0=0,k1=5,k2=3.  |     |
|     | q 2 |            |     |              |     | q 3                |     |
|     |     | Figure     | 9.  | The function | ψ   | and the subset Yp. |     |
q
| The | generalized |     | Mahler’s | notation | is then: |     |     |
| --- | ----------- | --- | -------- | -------- | -------- | --- | --- |
|     |             |     |          |          |          | p n |     |
∀n>N
|         | Zp        | Yp              | = z                         | ≥0 ∃N    | ∈N             | z ∈Yp                               | .   |
| ------- | --------- | --------------- | --------------------------- | -------- | -------------- | ----------------------------------- | --- |
|         | q         | q               |                             |          |                | q                                   | q   |
|         |           |                 |                             |          |                | (cid:26) (cid:18) (cid:19) (cid:27) |     |
|         |           | (cid:0) (cid:1) | n                           | (cid:12) |                |                                     | o   |
| These   | notations | being           | given,(cid:12)Theorem       |          | 3 reads        | then:                               |     |
| Theorem | 3:        | If p>2q−1,      |                             | Zp Yp    | is countably   | infinite.                           |     |
|         |           |                 |                             | q        | q              |                                     |     |
| It is   | indeed    | a direct        | conseque(cid:0)nce(cid:1)of |          | the following: |                                     |     |
Theorem 49: Letp≥2q−1. A positive realz belongs to Zp Yp if andonly
|       |         | p-expansions. |     |     |     | q   | q               |
| ----- | ------- | ------------- | --- | --- | --- | --- | --------------- |
| if qz | has two |               |     |     |     |     |                 |
|       |         | q             |     |     |     |     | (cid:0) (cid:1) |
Proof. From Proposition 45 follows that a real x has two p-expansions if and
q
only if, there exists N >0 such that for any n>N, c =ψ x p n−1 belongs
|     |     |     |     |     |     | n   | q   |
| --- | --- | --- | --- | --- | --- | --- | --- |
(cid:0) (cid:0) (cid:1) (cid:1)

| Vol.168,2008 |         |          | RATIONAL |             | BASE | NUMBER | SYSTEMS |     |     | 89  |
| ------------ | ------- | -------- | -------- | ----------- | ---- | ------ | ------- | --- | --- | --- |
| to           | C , and | by Lemma |          | 46, if, and | only | if,    |         |     |     |     |
2
n−1
|     |     |     | p           | x   |         | 1   | 1      |         |     |     |
| --- | --- | --- | ----------- | --- | ------- | --- | ------ | ------- | --- | --- |
|     |     |     |             |     | ∈       | [   | k , (k | +1)[=Yp |     |     |
|     |     |     |             |     |         |     | c      | c       |     |     |
|     |     |     | ((cid:18) q | q ) |         | p   | p      |         | q   |     |
|     |     |     | (cid:19)    |     | 06c6q−1 |     |        |         |     |     |
[
| and | this concludes |     | the | proof. |     |     |     |     |     |     |
| --- | -------------- | --- | --- | ------ | --- | --- | --- | --- | --- | --- |
As one can consider arbitrarily large rationals p that meet the condition
q
| p≥2q−1, |     | it then | comes: |     |     |     |     |     |     |     |
| ------- | --- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- |
Corollary 50: For any ε > 0, there exists a rational p and a subset Yp ⊆
q
q
0,1 of Lebesgue measure less than ε such that Zp Yp is countably infinite.
|     |     |     |     |     |     |     |     | q q |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:2) Le(cid:2)t us nowcome backto the originalpaperof Mah(cid:0)ler.(cid:1)Aso-calledZ-number
n
isarealnumberz suchthatforeveryn, z 3 ∈ 0,1 . Withslightchanges
|     |     |     |     |     |     |     | 2   | 2   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
inMahler’soriginalnotation,wewritethedecompositionintointeger/fractional
|     |     |     |     |     |     | (cid:8) | (cid:0) (cid:1) (cid:9) | (cid:2) | (cid:2) |     |
| --- | --- | --- | --- | --- | --- | ------- | ----------------------- | ------- | ------- | --- |
parts as
n
3
|     |     |     |     | z   |     | =h  | +r . |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
|     |     |     |     |     |     | n   | n    |     |     |     |
2
(cid:18) (cid:19)
As r is in 0,1 , it follows that if h is even, then r is in 0,1 , and if
|     | n+1 |     | 2   |     |     | n   |     |     | n 3 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1,1
| h n | is odd, | then | r (cid:2)n is in | .                    | This implies |      | that | either   |                 |     |
| --- | ------- | ---- | ---------------- | -------------------- | ------------ | ---- | ---- | -------- | --------------- | --- |
|     |         |      | (cid:2)          | 3 2                  |              |      |      |          | (cid:2) (cid:2) |     |
|     |         |      | z                | 3(cid:2) n (cid:2) h | r            |      | r    | 1        |                 |     |
|     |         |      |                  |                      | n            | n    | n    |          |                 |     |
|     |         |      |                  | =                    | +            | with |      | ∈ 0,     |                 |     |
|     |         |      | 2                | 2                    | 2            | 2    | 2    | 6        |                 |     |
|     |         |      | (cid:18)         | (cid:19)             |              |      |      | (cid:20) | (cid:20)        |     |
or
n
|     |                 | z   | 3                 | h −1   | r      | +1       |        | r +1 | 2 3               |     |
| --- | --------------- | --- | ----------------- | ------ | ------ | -------- | ------ | ---- | ----------------- | --- |
|     |                 |     |                   | = n    | + n    |          | with   | n ∈  | ,                 |     |
|     |                 | 2   | 2                 | 2      |        | 2        |        | 2    | 3 4               |     |
|     |                 |     | (cid:18) (cid:19) |        |        |          |        |      | (cid:20) (cid:20) |     |
|     | holds according |     | to the            | parity | of h . | In other | words: |      |                   |     |
n
n
|      |     |     |          | z 3                        |     |          | 1        | 2 3               |     |     |
| ---- | --- | --- | -------- | -------------------------- | --- | -------- | -------- | ----------------- | --- | --- |
| (17) |     |     |          |                            | ∈   | 0,       |          | ,                 |     |     |
|      |     |     |          | 2 2                        |     |          | 6        | 3 4               |     |     |
|      |     |     | (cid:26) | (cid:18) (cid:19) (cid:27) |     | (cid:20) | (cid:20) | (cid:20) (cid:20) |     |     |
[
holds for all n and Theorem 49 implies that z has two 3-expansions.
2
Furthermore, under the assumption that z is a Z-number, Mahler computes
3
an‘expansion’inbase ofr ={z},whichisasequenceof0’sand1’sandshows
|     |     |     |     | 2 0 |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
w(h
it is unique for a given h 0 = bzc. In our setting, this sequence is 0 ), the
minimal wordinT3 which startsata node labelledbyh . Mahler noticedthat
0
2
hisexpansionofthefractionalpartofaZ-numbermustmeetfurtherconstraints
—suchastocontainnofactor11. TheproofofthenonexistenceofZ-numbersis
nowtransferredtothestudyoftheminimalwords,whichexist,andtotheproof
w(n)
that no integern exists suchthat meets the abovementioned constraints.

| 90  | S. AKIYAMA, |     | CH. FROUGNY | AND | J. SAKAROVITCH | Isr. J.Math. |
| --- | ----------- | --- | ----------- | --- | -------------- | ------------ |
References
[1] S.Akiyama,Mahler’sZ-numberand3/2-numbersystem,preprint.
[2] A.Avizienis,Signed-digitnumberrepresentationsforfastparallelarithmetic, IRETrans-
| actions | onelectroniccomputers10(1961), |     |     | 389–400. |     |     |
| ------- | ------------------------------ | --- | --- | -------- | --- | --- |
Linear mod one transformations and the distribution of fractional parts
[3] Y. Bugeaud,
{ξ(p)n},ActaArithmetica114(2004),
301–311.
q
[4] A. Cauchy, Sur les moyens d’´eviter les erreurs dans les calculs num´eriques, Comptes
| Rendus | del’Acad´emiedesSciences, |     | S´erieA11(1840), |     | 789–798. |     |
| ------ | ------------------------- | --- | ---------------- | --- | -------- | --- |
[5] A.Dubickas, Arithmeticpropertiesof powers ofalgebraicnumbers, TheBulletinofthe
38(2006),
| LondonMathematical |     | Society |     | 70–80. |     |     |
| ------------------ | --- | ------- | --- | ------ | --- | --- |
[6] A. Dubickas, On the distance from a rational power to the nearest integer, Journal of
| NumberTheory117(2006), |     |     | 222–239. |     |     |     |
| ---------------------- | --- | --- | -------- | --- | --- | --- |
[7] S. Eilenberg, Automata, Languages and Machines, Vol. A, Academic Press, New York,
1974.
[8] L.Flatto,J.C.LagariasandA.D.Pollington,Ontherangeoffractionalparts{ξ(p/q)n},
ActaArithmetica70(1995)125–147.
[9] A.S.Fraenkel,Systemsofnumeration,TheAmericanMathematicalMonthly92(1985),
105–114.
[10] Ch. Frougny, Representation of numbers and finite automata, Mathematical Systems
| Theory25(1992), |     | 37–60. |     |     |     |     |
| --------------- | --- | ------ | --- | --- | --- | --- |
[11] L.HalbeisenandN.Hungerbu¨ler,TheJosephus problem,Journal deTh´eoriedes Nom-
bresdeBordeaux9(1997),
303–318.
[12] J. E. Hopcroft, R. Motwani and J. D.Ullman, Introduction to Automata Theory, Lan-
guages, and Computation, Addison-Wesley Longham PublishingCo., Inc. Boston, MA,
2000.
[13] D.Knuth,TheArtofComputerProgramming,AddisonWesleypublishingCo.,Reading
Mass.-London-DonMills,Ont,1969.
[14] M. Lothaire, Algebraic Combinatorics on Words, Cambridge University Press, Cam-
bridge,2002.
[15] K.Mahler,Anunsolvedproblemonthepowersof3/2,JournaloftheAustralianMath-
Society8(1968),
| ematical |     |     | 313–321. |     |     |     |
| -------- | --- | --- | -------- | --- | --- | --- |
[16] M. Mend`es France, Remarks and problems on finite and periodic continued fractions,
| L’EnseignementMath´ematique |     |     | 39(1993), | 249–257. |     |     |
| --------------------------- | --- | --- | --------- | -------- | --- | --- |
[17] A.OdlyzkoandH.Wilf,FunctionaliterationandtheJosephusproblem,GlasgowMath-
Journal33(1991),
| ematical |     |     | 235–240. |     |     |     |
| -------- | --- | --- | -------- | --- | --- | --- |
[18] W. Parry, On the β-expansions of real numbers, Acta Mathematica Academial Scien-
| tiarumHungaricae11(1960), |     |     | 401–416. |     |     |     |
| ------------------------- | --- | --- | -------- | --- | --- | --- |
[19] D.PerrinandJ.-E.Pin,Infinitewords,PureandAppliedMathematicsVol.141,Elsevier,
Amsterdam,2004.
(3/2)n,
[20] A. D. Pollington, Progressions arithm´etiques g´en´eralis´ees et le probl`eme des
Comptes Rendusdel’Acad´emiedesSciences S´erieA292(1981), 383–384.
[21] A. R´enyi, Representations for real numbers and their ergodic properties, Acta Mathe-
| maticaAcademiaeScientarium |     |     | Hungaricae8(1957), |     | 477–493. |     |
| -------------------------- | --- | --- | ------------------ | --- | -------- | --- |

| Vol.168,2008 | RATIONAL BASE | NUMBER SYSTEMS | 91  |
| ------------ | ------------- | -------------- | --- |
[22] J.Sakarovitch,El´ementsdeth´eoriedesautomates,Vuibert,(2003).Englishtranslation:
| Elements | ofAutomataTheory,CambridgeUniversityPress,toappear. |     |     |
| -------- | --------------------------------------------------- | --- | --- |
[23] N.J.A.Sloane,TheOn-LineEncyclopediaofInteger Sequences,
http://www.research.att.com/~njas/sequences/.
| [24] R.Stephan,                      | OnasequencerelatedtotheJosephus | problem, |     |
| ------------------------------------ | ------------------------------- | -------- | --- |
| http://arxiv.org/abs/math.CO/0305348 |                                 | (2003).  |     |
[25] T.Vijayaraghavan, Onthefractionalparts ofthepowersofanumber,I,Journalofthe
15(1940),
| LondonMathematical | Society | 159–160. |     |
| ------------------ | ------- | -------- | --- |
[26] E.Weisstein,Powerfractionalparts,fromMathWorld,
http://mathworld.wolfram.com/PowerFractionalParts.html