# Constructing Infinite Words of Intermediate Complexity

### Julien Cassaigne

Institut de Math´ematiques de Luminy CNRS UPR 9016 / FRUMAM Case 907, 163 avenue de Luminy F-13288 Marseille cedex 9

**Abstract.** We present two constructions of infinite words with a com- plexity function that grows faster than any polynomial, but slower than any exponential. The first one is rather simple but produces a word which is not uniformly recurrent. The second construction, more involved, pro- duces uniformly recurrent words and allows to choose the growth of the complexity function in a large family.

## 1 Introduction

Let *A* be a finite alphabet, and **u** *∈ A* N an infinite word on *A* with indices in N.Afactor of **u** is a finite word that occurs as a block of consecutive letters in **u**. The structure of the language *F* (**u**) of all factors of **u** plays an essential role in the combinatorial and dynamical properties of **u**, and in particular the rate of growth of the associated complexity function *p***u**: N *→* N, where *p***u**(*n*)is the number of factors of **u** of length *n* (this function was introduced in [6], but already appears under the name block growth in [10]; see also [1]). The complexity function of an infinite word is a nondecreasing function which obviously satisfies the inequality 1 *≤ p***u**(*n*) *≤* #*A* *n*. Moreover, its logarithm is sub-additive, i.e., *p***u**(*m* + *n*) *≤ p***u**(*m*)*p***u**(*n*) for all *m* and *n* in N. Not all such functions can be obtained as complexity functions, however, and characterizing the set of possible complexity functions is a challenging and probably very difficult problem. Only partial results in this direction are known currently, either explicit constructions of sequences having certain particular complexity functions [1,4], or classes of functions that cannot be complexity functions [3]. The complexity function of numerous infinite words has been computed, many of which have low complexity, i.e., *p***u**(*n*) grows at most as a polynomial function of *n*. This is in particular the case of Sturmian words [9, Chapter 2], of fixed points of substitutions [6,11], of codings of dynamical systems like interval exchanges and billiards [8], etc., see [1,9] for more examples. Other infinite words have high complexity, i.e., *p***u**(*n*) grows exponentially; for instance, words of topological entropy *h* for any *h>*0 can be constructed [7] (the topological entropy is the limit *h*top(**u**) = lim *√n→∞* ln*p***u**(*n*)*/n*). Another construction [2] yields a word of complexity *n*( 2) *n* up to a bounded factor.

M. Ito and M. Toyama (Eds.): DLT 2002, LNCS 2450, pp. 173–184, 2003. *©*c Springer-Verlag Berlin Heidelberg 2003

However, not many examples are known which have intermediate complexity,

i.e., for which *h*top(**u**) = 0 but ln*p***u**(*n*)*/*ln*n* is unbounded. Our purpose is to construct such examples. A typical intermediate complexity function would for
*√ √* instance grow as 2 *n*. We were not able to achieve *p***u**(*n*) *∼* 2 *n*, so instead we *√* will take a weaker notion of growth rate and require only that log*p***u**(*n*) *∼ n*. In the sequel, we shall denote by ln(*t*) the natural logarithm of *t*, and by log(*t*) its logarithm in base 2. Most words considered here are on the alphabet *A₂* = *{*0*,*1*}*.

## 2 First Construction

It is easy to construct a language that contains exactly 2 *k* words of length *k²*. For instance, let *Q* be the set of all words of the form

*x₁x₂*00*x₃*0000*x₄*000000*...xk*0 2*k−*2

where *x₁x₂...xk*is any word in *A* *k* 2. However, this language is not the language of factors of an infinite word. By concatenating all these words in a certain order, *√* we can obtain an infinite word with a complexity at least equal to 2 *⌈ n⌉*, but we have no guarantee that the complexity is not much higher due to new factors that appear when concatenating elements of *Q*. It is nevertheless possible to control these new factors. Let **c** = *c₀c₁c₂...* be a binary infinite word on *A₂* of maximal complexity,

i.e., *p***c**(*n*)=2
*n* for all *n*, for instance the binary Champernowne word [5]:

### c =1.10.11.100.101.110.111.1000.1001.1010.1011.1100.1101.1110.1111....

Consider the family of finite words (*qk*) defined as follows:

*q* *k*= *ck−*1*ck−*200*ck−*30000*...c₀*0 2*k−*2

so that *|qk|* = *k²*, and the infinite word **u** = *q₁q₂q₃...*obtained by concatenating them in order,

### u =1.1100.010010000.1000100001000000.1100000001000000100000000....

**Theorem 1.** The complexity function of the infinite word **u** defined above sat- isfies *√ √* 2 *⌈ n⌉* *≤ p***u**(*n*) *≤ n²*2 *⌈ n⌉* *√* for all *n ≥* 1, and consequently log*p***u**(*n*) *∼ n*.

Proof. First, let us check that *Q⊆F*(**u**), which implies the lower bound on *p***u**(*n*). Let *x* = *x₁x₂...xk*be any word in *A* *k* 2. Let ˜*x* = *xkxk−*1*...x₂x₁* be the mirror image (also called retrograde) of *x*. Then ˜*x* occurs at some position *j* in **c**, since **c** has maximal complexity, i.e., *cj*= *xk*, *cj*+1= *xk−*1, ..., *cj*+*k−*1= *x₁*. Then

Constructing Infinite Words of Intermediate Complexity

*x₁x₂*00*x₃*0000*x₄*000000*...xk*0 2*k−*2 is a prefix of *qj*+*k*: every element of *Q* is a prefix of some *qi*, therefore a factor of **u**. We now have to establish the upper bound. First observe that when 1 *≤ n ≤* 10, *√* *p***u**(*n*) *≤* 2 *n* *≤ n²*2 *⌈ n⌉*

so that we can assume that *n ≥* 11. Let us denote by *ak*the length of the prefix
*q₁q₂...qk*, namely *ak*= *|q₁q₂...qk|* = *k*(*k*+ 1)(2*k*+1)*/*6. Let *w* be any factor of
length *n* of **u**, and consider the position *j* of its first occurrence in **u**. We discuss on how the first occurrence of *w* intersects the factorisation of **u** by the *qi*’s: three cases are possible.

Case 1. First, if for some *k ≥* 1 one has *j ≤ ak−*1*<ak≤ j* + *n*, i.e., if some *qk* occurs entirely inside *w*, then *n ≥|qk|* = *k²* and *j ≤ ak−*1*≤ k³/*3 *≤* *n³* */*2 */*3. Since *w* is entirely determined by *n* and *j*, the number of such factors for fixed *n* is at most *n³* */*2 */*3+1. Case 2. Assume now that for some *k ≥* 1 one has *ak−*1*<j<ak<j*+*n<ak*+1,

i.e., that the first occurrence of *w* is across the boundary between *qk*and *q* *k*+1. Then we can write *w* = *w₁w₂*, where *w₁* is a non-empty suffix of *qk* and *w₂* is a non-empty prefix of *qk*+1. There are two subcases.
Case 2a. If *k ≤* (*n*+1)*/*2, then *j<ak≤* (*n*+ 1)(*n*+ 2)(*n*+3)*/*24. As in case 1, since *w* is entirely determined by *n* and *j*, the number of such factors is at most (*n* +3) 3 */*24. Case 2b. If *k>*(*n* +1)*/*2, then *qk*ends in 0 2*k−*2, and 2*k −* 2 *≥ n*, therefore *w₁* =0 *h* for some *h*. The word *w₂* is a prefix of length *n −√*<u>h</u> of some element of *Q*, and for fixed *n − h* there are exactly 2 *⌈ n−h⌉*

possibilities for such a prefix. As 0 *√* *<h<n*, there are altogether less than *n*2 *⌈ n⌉* possibilities for *w*. Case 3. Finally, if one has *ak≤ j<j*+*n ≤ ak*+1for some *k ≥* 1, i.e., if *w* occurs inside some *qk*, there are again two subcases. Case 3a. If *w* contains at most one 1, then *w* =0 *n* or *w* =0 *h* 10 *n−h−*1, which makes *n* + 1 possibilities. Case 3b. If *w* contains at least two 1’s, then it can be written as

*h* 2*i* 2*i*+2 *h* ′ *w* =0 *ck−i−*10 *ck−i−*20*...ck−i−l*0

with 1 *≤ i* +1*<i*+ *l ≤ k*, and

*n* = *h* +(2*i* +1)+(2*i* +3)+*···*+(2*i* +2*l −* 3)+1+*h* *′*

= *h* +2*i*(*l −* 1)+(*l −* 1) 2 +1+*h* *′* *>* (*l −* 1) 2 *,*

*√* hence *l ≤ n⌉*, and also 0 *≤ h<n*and 0 *≤ i ≤* (*n −* 2)*/*2. As *w* is completely determined by the choice of *h*, *i*, and by the word *√* *c* *k−i−*1*ck−i−*2*...ck−i−l*, there are at most (*n²/*2)2 *⌈ n⌉* possibilities for *w*.

Summing all these bounds, we get *√ √* *p***u**(*n*) *≤ n³* */*2 */*3+1+(*n* +3) 3 */*24 + *n*2 *⌈ n⌉* + *n* +1+(*n²/*2)2 *⌈ n⌉* *√* *≤ n²*2 *⌈ n⌉* for *n ≥* 11 *√ √ √* since *n³* */√*2 <u>/</u>3+1+*n*+1*≤* (*n²/*8)2 *⌈ n⌉* ,(*n*+3) 3 */*24 *≤* (*n²/*8)2 *⌈ n⌉*, and *n*2 *⌈ n⌉* *≤* (*n²/*4)2 *⌈ n⌉* when *n ≥* 11.

The construction in Theorem 1 has one major drawback: it is often desired, especially for applications in ergodic theory, to have recurrent words (where every factor occurs infinitely often), and preferably uniformly recurrent words (where every factor occurs infinitely often with bounded gaps; the symbolic dynamical systems generated by such words are also called minimal [9, Chapter 1]). Unfor- tunately, the infinite word **u** is not uniformly recurrent, and not even recurrent.

**Proposition 1.** The infinite word **u** contains infinitely many factors of the form 10 *h* 11, and each of them occurs only once.

Proof. Let *j* be the smallest index such that *cj*= 1. Then *q₁q₂...qj*=0 *a* *j*, and 2(*j*+1)*k−j²−*2*j−*2 for any *k>j*, *qk*ends in 10. By construction, 11 can only occur at the beginning of some *qk*, and it does occur at the beginning of infinitely many 2(*j*+1)*k−j²−*4*j−*2 of them. Thus at each of these *qk*’s there is an occurrence of 10 11, and this word occurs nowhere else.

It is however possible, with a little modification of the construction, to ensure recurrence. Uniform recurrence is much more difficult to achieve, since it forbids the use of spacer blocks like 0 *h* : we shall see how to overcome this problem in the next section. Let us first define a recurrent infinite word **v** on the infinite alphabet N. This word, sometimes called the Infinibonacci word,ordyadic valuation word, is a very useful tool to construct infinite words with various properties. Define first a sequence of finite words *zj*on N (known as Zimin words or sesquipowers [9, Chapters 3 and 4]) by *z₁* = 0 and *zj*+1= *zjjzj*. Then **v** is the limit of the sequence of words (*zj*). Alternatively, **v** = *v₁v₂v₃...* where *vn*is the dyadic valuation of *n*, i.e., the largest integer *h* such that 2 *h* divides *n*. A prefix of **v** is as follows:

### v = 01020103010201040102010301020105010201030102010401020103....

Let now **u** *′* = *q₁q₂q₁q₃q₁q₂q₁q₄q₁q₂q₁...* be the image of **v** under the substi- tution *ψ* that maps *j* to *qj*+1, where *qj*+1is defined as before:

**u** *′* =1*.*1100*.*1*.*010010000*.*1*.*1100*.*1*.*1000100001000000*.*1*.*1100*.*1*... .*

**Theorem 2.** The infinite word **u** *′* defined above is recurrent, and its complexity function satisfies*√ √* 2 *⌈ n⌉* *≤ p***u**′(*n*) *≤ n²*2 *⌈ n⌉* *√* for all *n ≥* 1, and consequently log*p***u**′(*n*) *∼ n*.

Proof. The proof is very similar to that of Theorem 1. The lower bound is proved by exactly the same argument. For the upper bound, we can again assume that *n ≥* 11. Let *w* be any factor of length *n* of **u** *′*. We discuss again on how *w* intersects the factorisation of **u** *′* by the *qi*’s. This time, instead of the position of the first occurrence of *w* in **u** *′*, consider *k*, the smallest integer such that *w* is a factor of *ψ*(*zk*). By hypothesis, *w* is not a factor of *ψ*(*zk−*1) so it intersects *qk*(recall that *ψ*(*zk*)=*ψ*(*zk−*1)*ψ*(*k −*1)*ψ*(*zk−*1)=*ψ*(*zk−*1)*qkψ*(*zk−*1)). There are now four cases.

Case 1. Assume first that *w* = *w₁qkw₂*, where *w₁* is a suffix of *ψ*(*zk−*1) and *w₂* is a prefix of *ψ*(*zk−*1). Then *w₁* and *w₂* are entirely defined by their length, since *ψ*(*zk−*1) is both a prefix and a suffix of *ψ*(*zj*) for all *j ≥ k −* 1 (actually, *w₂* is a prefix of **u** *′*, and *w₁* a suffix of the leftward infinite word *ψ*(**v**˜)). So *w* itself is entirely defined by *h* = *|w₁|* and *k* (from which *|w₂|* can be deduced). As in case 1 of the proof of Theorem 1, *√* we have *n ≥|qk|* = *k²*,so1*≤ k ≤ n*, and 0 *≤ h<n*, therefore the number of possibilities for *w* is at most *n³* */*2. Case 2. Assume now that *w* occurs as a factor of *qkψ*(*zk−*1), without being a factor of *qk*. Then *w* = *w₁w₂*, where *w₁* is a suffix of *qk*and *w₂* is a prefix of *ψ*(*zk−*1). The factor *w* is entirely determined by *k* and *h* = *|w₂|*, with 0 *<h<n*. There are two subcases. Case 2a. If *k ≤* (*n*+1)*/*2, then the number of possibilities is at most *n*(*n*+1)*/*2. Case 2b. If *k>*(*n* +1)*/*2, then *qk*ends in 0 2*k−*2, and 2*k −* 2 *≥ n*, therefore *w₁* =0 *n−h*. Then *w* is entirely determined by *h* and there are at most *n* such factors. Case 3. Assume now that *w* occurs as a factor of *ψ*(*zk−*1)*qk*, without being a factor of *qk*. Then *w* = *w₁w₂*, where *w₁* is a suffix of *ψ*(*zk−*1) and *w₂* is a prefix of *qk*. The factor *w* is entirely determined by *w₂* and *h* = *|w₁|*, with 0 *<h<n* *√*. As in case 2b of the proof of Theorem 1, we have less than *n*2 *⌈ n⌉* possibilities for *w*. Case 4. Finally, if *w* is a factor of *qk*, then as in case 3 of the proof of Theorem 1, *√* the number of possibilities is bounded by *n* +1+(*n²/*2)2 *⌈ n⌉*.

Summing all these bounds, we get *√ √* *p***u**′(*n*) *≤ n³* */*2 + *n*(*n* +1)*/*2+*n* + *n*2 *⌈ n⌉* + *n* +1+(*n²/*2)2 *⌈ n⌉* *√* *≤ n²*2 *⌈ n⌉* for *n ≥* 11 *√ √ √* since *n³* */*2 + *n*(*n* +1)*/*2+*n* + *n* +1*≤* (*n²/*4)2 *⌈ n⌉* and *n*2 *⌈ n⌉* *≤* (*n²/*4)2 *⌈ n⌉*

### when n ≥ 11.

## 3 Second Construction

To get uniformly recurrent words, we need a new construction without arbi- trarily long spacer blocks 0 *h*. Instead, we will use prefixes of the infinite word

itself, which will be constructed in a doubly recursive way, again based on the Infinibonacci word. Also, we will choose a more general setting and construct not just one complexity function of intermediate growth, but a whole family of such functions. For simplicity, we shall use the notation *f* (*t*) *≫ g*(*t*), or *g*(*t*) *≪ f*(*t*), meaning that *g*(*t*)*/f*(*t*) tends to 0 when *t* tends to +*∞*.

**Theorem 3.** Let *ϕ*: R + *→* R + be a function such that

(i) *ϕ*(*t*) *≫* log*t*; (ii) *ϕ* is differentiable, except possibly at 0;
(iii) *ϕ* *′*

(*t*) *≪ t* *−β* for some positive constant *β*;
(iv) *ϕ* *′* is decreasing.

Then there exists a uniformly recurrent infinite word **u** *∈ A* N 2such that

### logpu(n) ∼ ϕ(n).

In particular, *ϕ*(*n*) can be taken equal to *√* *n* *α* for any *α* with 0 *<α<*1, which includes the case *ϕ*(*n*)= *n*. This construction can also be used with slower growing functions like *ϕ*(*n*) = (log(*n* + 3)) 2. More exotic functions are also possible, for instance *ϕ*(*n*)=(*n* + 10) 1*/*2+cos(ln(ln(*n*+10)))*/*4, which oscillates very slowly between *n¹* */*4 and *n³* */*4. Proof. Without loss of generality, we can assume that *ϕ*(0)=0,*ϕ*(1) = 1, and *ϕ*(*t*) *>* log*t* for all *t>*0. Note that *ϕ* is increasing and continuous, so that its inverse function *ϕ* *−*1 is well-defined. We define inductively the substitution *ψ*: N *∗* *→ A* *∗* 2and the family (*xk*)*k∈*N of prefixes of the dyadic valuation word **v** (see Section 2) as follows:

**–** *ψ*(0)=0,*ψ*(1)=1; **–** *xk*is the longest prefix of **v** such that

*|ψ*(*xk*)*|≤*max(*ϕ* *−*1 (*k* +1)*− ϕ* *−*1

(*k*) *−* 1*,*0);
**–** for all *j ≥* 1, *ψ*(2*j*)=*ψ*(*x⌊*log *j⌋*)0*ψ*(*j*) and *ψ*(2*j* +1)=*ψ*(*x⌊*log *j⌋*)1*ψ*(*j*).

Let then **u** = *ψ*(**v**). We have to prove that this indeed defines an infinite word **u** (see Lemma 1 below), and that **u** has the desired properties (see Lemmas 4 and 7 below).

**Lemma 1.** The infinite word **u** is well-defined.

Proof. We have to check that the inductive definition is correct. To determine *xk*, we need to be able to compute the length of the image under *ψ* of long enough prefixes of **v**. Obviously, the constructed substitution *ψ* will be non-erasing (the image of a letter is never the empty word), so that *|ψ*(*zi*)*|≥|zi|* =2 *i* *−*1. Since we assumed that *ϕ*(*t*) *>* log*t*,wehave*ϕ* *−*1 (*k*+1)*−ϕ* *−*1

(*k*)*−*1 *<* 2 *k*+1
*−*1 *≤|ψ*(*zk*+1)*|*. Therefore *xk*can only be a proper prefix of *zk*+1, and to determine it exactly we need only the lengths of the images of letters occurring in *zk*+1, that is up to *k*. In particular, *x₀* and *x₁* are readily defined.

Now, assume that, for some *j ≥* 1, *ψ*(*i*) is known for *i<*2*j*. We can then compute *ψ*(*x⌊*log *j⌋*) (since *⌊*log *j⌋ <* 2*j*), and we know *ψ*(*j*), therefore we can compute *ψ*(2*j*) and *ψ*(2*j* + 1).

**Lemma 2.** The sequence (*|xk|*) is nondecreasing and tends to infinity.

Proof. Let *bk*= *ϕ* *−*1 (*k* +1)*− ϕ* *−*1

(*k*) *−* 1. It can also be written as ∫*k*+1 <u>1</u>
*b* *k*= *−*1+*′ −*1*dt .* *kϕ* (*ϕ* (*t*))

As *ϕ* *′* is decreasing and tends to 0, *ϕ* is increasing and so is *ϕ* <u>1</u> ′*◦ ϕ* *−*1. Therefore the sequence (*bk*) is increasing, so that by construction *xk*is a prefix of *xk*+1 and thus (*|xk|*) is nondecreasing. Note that as *b₀* =0,*bk*is never negative and max(*bk,*0) = *bk*. The assumption *ϕ* *′*

(*t*) *≪ t* *−β*
implies that *ϕ*(*t*) *≪ t¹* *−β* *≪ t*.If(*bk*) were bounded by a constant *C*, then for all *k* we would have

*k* ∑ *−*1 *ϕ* *−*1

(*k*)= (*bi*+1)*≤ k*(*C* +1)*,* *i*=0
and consequently *ϕ*(*k*(*C* + 1)) *≥ k*, in contradiction with *ϕ*(*t*) *≪ t*. Therefore (*bk*) tends to infinity, and so does (*|xk|*).

**Lemma 3.** The sequence (*|ψ*(*j*)*|*) is nondecreasing. Moreover, for *j ≥* 1, *|ψ*(*j*)*|* depends only on *⌊*log *j⌋* and

1+*ϕ* *−*1 (*⌊*log *j⌋*) *−*log *j⌋*(1 + *ϕ* *−*1 (*⌊*log*⌊*log *j⌋⌋*)) *≤|ψ*(*j*)*|≤*1+*ϕ* *−*1 (*⌊*log *j⌋*)*.*

Proof. By construction, for all *j ≥* 1wehave*|ψ*(2*j*)*|* = *|ψ*(2*j* +1)*| > |ψ*(*j*)*|*. By induction on *k ∈* N, we deduce that *|ψ*(*j*)*|* is constant for *j* between 2 *k* and 2 *k*+1 *−* 1, and that the sequence (*|ψ*(2 *k* )*|*) is strictly increasing. More precisely, *|ψ*(2 *k*+1 )*|−|ψ*(2 *k* )*|* = *|ψ*(*xk*)*|* +1*≤ ϕ* *−*1 (*k* +1)*− ϕ* *−*1

(*k*), hence *|ψ*(*j*)*|≤*1+
*ϕ* *−*1 (*⌊*log *j⌋*). Let *a* be the letter that follows *xk*in **v**. By definition of *xk*, *|ψ*(*xka*)*| >* *ϕ* *−*1 (*k* +1)*− ϕ* *−*1

(*k*) *−* 1. As *xk*is a proper prefix of *zk*+1(see the proof of
Lemma 1), *a* is at most *k* so *|ψ*(*a*)*|≤*1+*ϕ* *−*1 (*⌊*log *k⌋*). Then

*|ψ*(*xk*)*|* = *|ψ*(*xka*)*|−|ψ*(*a*)*|* *≥ ϕ* *−*1 (*k* +1)*− ϕ* *−*1

(*k*) *−* 1 *−* (1 + *ϕ*
*−*1 (*⌊*log *k⌋*))*.*

### Summing, we get

*k* ∑ *−*1 *|ψ*(2 *k*

)*|* =1+ (*|ψ*(*xh*)*|* +1) *h*=0 *≥* 1+*ϕ* *−*1
(*k*) *− k*(1 + *ϕ*
*−*1 (*⌊*log *k⌋*))*,*

### hence the lower bound on |ψ(j)|.

**Lemma 4.** The infinite word **u** is uniformly recurrent.

Proof. Let *w* be a factor of **u**. We want to prove that *w* occurs in **u** with bounded gaps. By Lemma 2, there exists an index *k₀* such that the prefix *ψ*(*xk*0)of**u** is long enough to contain the first occurrence of *w*. Let *j₀* =2 *k* 0 +1. Then, for all *j ≥ j₀*, *ψ*(*xk*0) is a prefix of *ψ*(*x⌊*log *j−*1), which in turn, by construction of *ψ*,is a prefix of *ψ*(*j*). So *w* is a factor of *ψ*(*j*) for all *j ≥ j₀*. Let now *L* = *|ψ*(*j₀zj*0*j₀*)*|*. We claim that every factor of **u** of length *L* contains an occurrence of *w*. Let *y* be such a factor, and consider the first occurrence of *y* in **u**. Two cases are possible:

Case 1. The first occurrence of *y* intersects at least two images of letters. Then *y* = *sψ*(*r*)*p*, where *s* is a suffix of *ψ*(*j₁*), *p* is a prefix of *ψ*(*j₂*), *j₁* and *j₂* are two letters, and *j₁rj₂* is a factor of **v**. Since *|y|* = *L*, at least one of the following three inequalities holds: Case 1a. *|s|≥|ψ*(*j₀*)*|*. Then, by Lemma 3, *j₁ ≥ j₀*. Let *h* be the largest integer such that *j₁ ≥* 2 *h* *j₀*, and *j* = *⌊*2 *−h* *j₁⌋*, so that *|ψ*(*j*)*|* = *|ψ*(*j₀*)*|*. Both *s* and *ψ*(*j*) are suffixes of *ψ*(*j₁*), and *s* is longer, so *ψ*(*j*) is a suffix of *s*.As*ψ*(*j*) contains *w*,sodoes*y*. Case 1b. *|p|≥|ψ*(*j₀*)*|*. Then, by Lemma 3, *j₂ ≥ j₀*. Both *p* and *ψ*(*xk*0) are prefixes of *ψ*(*j₂*), and *p* is longer, so *ψ*(*xk*0) is a prefix of *p*.As*ψ*(*xk*0) contains *w*,sodoes*y*. Case 1c. *|ψ*(*r*)*| > |ψ*(*zj*0)*|*. Then *r* cannot be a factor of *zj*0, so it must contain some letter *j ≥ j₀* (indeed, all factors of **v** that do not contain any letter larger than or equal to *j₀* are factors of *zj*0). Then *y* contains *ψ*(*r*) which contains *ψ*(*j*) which in turn contains *w*. Case 2. The first occurrence of *y* is inside some *ψ*(*j*). Recall that

*ψ*(*j*)=*ψ*(*x⌊*log *j−*1)*eψ*(*⌊j/*2*⌋*)

where *e* = *j* mod 2 *∈ A₂*. Since this is the first occurrence of *y*,itis neither inside *ψ*(*x⌊*log *j−*1), nor inside *ψ*(*⌊j/*2*⌋*), as both have already occurred before. So *y* can be written as *y* = *sψ*(*r*)*ep*, where *s* is a suffix of *ψ*(*j₁*) for some letter *j₁*, *p* is a prefix of *ψ*(*⌊j/*2*⌋*), and *j₁r* is a suffix of *x⌊*log *j−*1. Since *|y|* = *L*, at least one of the following three inequalities hold: Case 2a. *|s|≥|ψ*(*j₀*)*|*. Then, as in case 1a above, *w* occurs in *y*. Case 2b. *|p|≥|ψ*(*j₀*)*|*. Then, as in case 1b above (with *j₂* = *⌊j/*2*⌋*), *w* occurs in *y*. Case 2c. *|ψ*(*r*)*| > |ψ*(*zj*0)*|*. Then, as in case 1c above, *w* occurs in *y*.

In all cases, we have found an occurrence of *w* in *y*.

For all *n ∈* N, define the quantities

*k*(*n*) = min*{k* : *|ψ*(2 *k* )*|≥n}*

and *m*(*n*) = min*{k* : *|ψ*(*xk−*1)*|≥n} .*

**Lemma 5.** The functions *k*(*n*) and *m*(*n*) satisfy the following relations: *k*(*n*) *∼* *ϕ*(*n*) and *m*(*n*) *≪ n* *α* for some *α>*0.

Proof. Observe first that *|ψ*(2 *k* )*|≥k* + 1, and thus *k*(*n*) *≤ n −* 1. Applying Lemma 3 successively to *j* =2 *k*(*n*) and *j* =2 *k*(*n*)*−*1 ,weget

*n ≤|ψ*(2 *k*(*n*)

)*|≤*1+*ϕ* *−*1
(*k*(*n*))

and

1+*ϕ* *−*1 (*k*(*n*) *−*1)*−* (*k*(*n*) *−*1)(1+*ϕ* *−*1 (*⌊*log(*k*(*n*) *−*1)*⌋*)) *≤|ψ*(2 *k*(*n*)*−*1 )*|≤n −*1*.*

The first line yields *k*(*n*) *≥ ϕ*(*n −* 1), which is equivalent to *ϕ*(*n*) since *ϕ* *′*

(*t*) *≪*
*ϕ*(*t*). The second one yields ( *−*1 ) *k*(*n*) *−* 1 *≤ ϕ n −* 2+(*k*(*n*) *−* 1)(1 + *ϕ* (*⌊*log(*k*(*n*) *−* 1)*⌋*)) ( *−*1 ) *≤ ϕ n* + *k*(*n*)(1 + *ϕ* (log*n*))*.*

Condition (iv), i.e., the concavity of *ϕ*, allows to replace *ϕ* with its order one expansion at *n*:

*k*(*n*) *−* 1 *≤ ϕ*(*n*)+*ϕ* *′*

(*n*)*k*(*n*)(1 + *ϕ*
*−*1 (log*n*))*.*

By condition (iii), *ϕ* *′*

(*n*) *≪ n* *−β*, and by condition (i), *ϕ*
*−*1 (log*n*) *≪ n* *η* for any *η>*0, so the order one term is neglectable with respect to *k*(*n*), and we conclude that *k*(*n*) *∼ ϕ*(*n*). In the proof of Lemma 3, we saw that

*|ψ*(*xk*)*|≥ϕ* *−*1 (*k* +1)*− ϕ* *−*1

(*k*) *−* 1 *−* (1 + *ϕ*
*−*1 (*⌊*log *k⌋*))*.*

A small computation using condition (iii) and the integral formula in the proof of Lemma 2 shows that *ϕ* *−*1 (*k* +1)*− ϕ* *−*1

(*k*) *≫* (*ϕ* *−*1
(*k*)) *β* *≫ k* *β*. Then
*k* *β* *|ψ*(*xk*)*|* +2+*ϕ* *−*1 (*⌊*log *k⌋*)*.*

Let now *k* = *m*(*n*) *−* 2, so that *|ψ*(*xk*)*|≤n −* 1. We get

(*m*(*n*) *−* 2) *β* *≪ n* +1+*ϕ* *−*1 (*⌊*log(*m*(*n*) *−* 2)*⌋*)

where the term *ϕ* *−*1 (*⌊*log(*m*(*n*) *−* 2)*⌋*) is neglectable in front of *m*(*n*) by condi- tion (i), so *m*(*n*) *≪ n¹* */β*.

For *n ∈* N, let *π*(*n*) be the total number of words of length *n* which are prefixes of *ψ*(*j*) for some *j*, and similarly *σ*(*n*) be the total number of words of length *n* which are suffixes of *ψ*(*j*) for some *j*.

**Lemma 6.** The functions *π*(*n*) and *σ*(*n*) satisfy the following relations: *σ*(*n*)= 2 *k*(*n*) and *π*(*n*) *≤* 1+*m*(*n*)2 *k*(*n*+2).

Proof. If *w* is a suffix of length *n* of *ψ*(*j*), then *j ≥* 2 *k*(*n*) (otherwise *ψ*(*j*) would be too short). Let *j* *′* = *⌊*2 *k*(*n*)*−*log *j⌋* *j⌋*, so that 2 *k*(*n*) *≤ j* *′* *<* 2 *k*(*n*)+1 and *ψ*(*j* *′* )is a suffix of *ψ*(*j*). Then *w* is the suffix of length *n* of *ψ*(*j* *′* ), and all these suffixes are different, so there are exactly 2 *k*(*n*) possibilities for *w*. If *w* is a prefix of length *n* of *ψ*(*j*), then *j ≥* 2 *k*(*n*) as above. On the other hand, if *j ≥* 2 *m*(*n*), then *|ψ*(*x⌊*log *j−*1)*|≥n* and *w* is a prefix of *ψ*(*x⌊*log *j−*1), hence of **u**, so it is uniquely defined. If 2 *k*(*n*) *≤ j<*2 *m*(*n*), then *w* is a prefix of *ψ*(*xk*)*e₁ψ*(*xk−*1)*e₂...ψ*(*xk−h*+1)*ehψ*(*xk−h*), where *k* = *⌊*log *j−*1 *<m*(*n*) *−* 1, *h* is the largest integer such that *|ψ*(*xk*)*e₁ψ*(*xk−*1)*e₂...ψ*(*xk−h*+1)*eh|≤n*, and *e₁e₂...eh∈ A* *h*

2. The integer *h* is at most *k*+ 1, with in that case the convention
*x−*1= 1. By Lemma 2,

*|ψ*(*xk*)*e₁ψ*(*xk−*1)*e₂...ψ*(*xk−h*+1)*eh|≥|ψ*(*xh−*1)*e₁ψ*(*xh−*2)*e₂...ψ*(*x₀*)*eh|*
= *|ψ*(2 *h*

)*|−*1*,*
so *|ψ*(2 *h* )*|≤n* + 1, which implies that *h<k*(*n* + 2). Since *w* is entirely defined by *k* and *e₁e₂...eh*, there are at most *m*(*n*)2 *k*(*n*+2) possibilities for such a *w*.

**Lemma 7.** The complexity function of **u** satisfies log*p***u**(*n*) *∼ ϕ*(*n*).

Proof. A lower bound is given by Lemmas 5 and 6: obviously *p*(*n*) *≥ σ*(*n*) and log*σ*(*n*)=*k*(*n*) *∼ ϕ*(*n*). Let *w* be a factor of length *n ≥* 2of**u**. As in the proof of Theorem 2, we consider *j*, the smallest integer such that *w* is a factor of *ψ*(*zj*+1). By hypothesis, *w* is not a factor of *ψ*(*zj*) so it intersects *ψ*(*j*). There are four cases, partly similar to the four cases of Theorem 2:

Case 1. Assume first that *w* = *w₁ψ*(*j*)*w₂*, where *w₁* is a suffix of *ψ*(*zj*) and *w₂* is a prefix of *ψ*(*zj*). Then *w₁* and *w₂* are entirely defined by their length, and *w* itself is entirely defined by *h* = *|w₁|* and *j*.As*|ψ*(*j*)*|≤n*,wehave *j<*2 *k*(*n*+1), so the number of possibilities for *w* is at most *n*2 *k*(*n*+1). Case 2. Assume now that *w* occurs as a factor of *ψ*(*jzj*), without being a factor of *ψ*(*j*). Then *w* = *w₁w₂*, where *w₁* is a suffix of *ψ*(*j*) and *w₂* is a prefix of ∑*n* *ψ*(*zj*). The factor *w* is entirely determined by *w₁*, so there are*h*=1*σ*(*h*) possibilities. By Lemma 6, this is bounded by *n*2 *k*(*n*). Case 3. Assume now that *w* occurs as a factor of *ψ*(*zjj*), without being a factor of *ψ*(*j*). Then *w* = *w₁w₂*, where *w₁* is a suffix of *ψ*(*zj*) and *w₂* is a prefix of ∑ *ψ*(*j*). The factor *w* is entirely determined by *w₂*, so there *n* are*h*=1*π*(*h*) possibilities. By Lemma 6, this is bounded by *n*(1 + *m*(*n*)2 *k*(*n*+2) ). Case 4. Finally, if *w* is a factor of *ψ*(*j*), necessarily (see case 2 in the proof of Lemma 4) *w* can be written as *w* = *w₁ew₂*, where *w₁* is a suffix of *ψ*(*x⌊*log *j−*1), *e* = *j* mod 2 *∈ A₂*, and *w₂* is a prefix of *ψ*(*⌊j/*2*⌋*). We now discuss on *j*.

Case 4a. If *j ≥* 2 *m*(*n*)+1, then *n ≤|ψ*(*x⌊*log *j−*2)*|*, and *w₂* is a prefix of *ψ*(*x⌊*log *j−*2), hence also of **u**, so it is entirely determined by its length. Let *j* *′* be the largest letter such that *ψ*(*j* *′* ) intersects *w₁* (viewed as a suffix of *ψ*(*x⌊*log *j−*1)): then there is a prefix *r* of *zj*′ such that *zj*′*j* *′* *r* is a suffix of *x⌊*log *j−*1, *w₁* is a suffix of *ψ*(*zj*′*j* *′*

*r*),
and *w₁* is not a suffix of *ψ*(*r*). There are again two subcases. Case 4a1. *ψ*(*j* *′*

*r*) is a proper suffix of *w₁*. Then, as in case 1 above, *w₁* is
entirely defined by its length, *j* *′*, and *|r|*.As*|ψ*(*j* *′* )*| <n*,we have *j* *′* *<* 2 *k*(*n*), so the number of possibilities for *w* is at most 2*n²*2 *k*(*n*). Case 4a2. *w₁* is a suffix of *ψ*(*j* *′*

*r*). Then *w₁* = *w₃ψ*(*r*), where *w₃* is a suffix
of *ψ*(*j* *′* ), and *w* is entirely defined by *w₃*, *|r|*, and *e* (from which *|w₂|* can be deduced). The number of possibilities is therefore at most 2*n²*2 *k*(*n*). Case 4b. If *j<*2 *m*(*n*)+1, then 1 *≤*log *j≤m*(*n*). Given its length, the word *w₁* is entirely determined by *⌊*log *j⌋*, so there are at most *m*(*n*) pos- sibilities for it. There are *π*(*|w₂|*) possibilities for *w₂* given its length, and by Lemma 6 this is bounded by 1 +*m*(*n*)2 *k*(*n*+2). Consequently the number of possibilities for *w* is at most 2*nm*(*n*)(1+*m*(*n*)2 *k*(*n*+2) ).

### Summing all these bounds, we get

*p***u**(*n*) *≤ n*2 *k*(*n*+1) + *n*2 *k*(*n*) + *n*(1 + *m*(*n*)2 *k*(*n*+2) )+ 2*n²*2 *k*(*n*) +2*n²*2 *k*(*n*) +2*nm*(*n*)(1 + *m*(*n*)2 *k*(*n*+2) ) *≤* 12*n²m*(*n*) 2 2 *k*(*n*+2) *.*

By Lemma 5, *m*(*n*) 2 *≪ n²* *α* so log(12*n²m*(*n*) 2 ) grows logarithmically in *n*, which is neglectable with respect to *ϕ*(*n*). It remains

### logpu(n) ∼ k(n +2)∼ ϕ(n).

Lemmas 1, 4, and 7 conclude the proof of Theorem 3. *√* Example. Let *ϕ*(*n*)= *n*. Then *xk*is the longest prefix of **v** such that *|ψ*(*xk*)*|≤* 2*k*. The first values of *ψ*(*j*) and *xk*are computed below:

**–** by definition, *ψ*(0) = 0 and *ψ*(1)=1; **–** *x₀* = *ε*, *ψ*(*x₀*)=*ε*, *x₁* = 01, *ψ*(*x₁*) = 01; **–** *ψ*(2) = *ψ*(*x₀*)0*ψ*(1) = 01, *ψ*(3) = *ψ*(*x₀*)1*ψ*(1) = 11, *ψ*(4) = *ψ*(*x₁*)0*ψ*(2) = 01001, *ψ*(5) = *ψ*(*x₁*)1*ψ*(2) = 01101, *ψ*(6) = *ψ*(*x₁*)0*ψ*(3) = 01011, *ψ*(7) = *ψ*(*x₁*)1*ψ*(3) = 01111; **–** *x₂* = 010, *ψ*(*x₂*) = 010 (as *ψ*(0102) = 01001 is too long), *x₃* = 01020, *ψ*(*x₃*) = 010010,

*x₄* = 0102010, *ψ*(*x₄*) = 01001010, *x₅* = 01020103, *ψ*(*x₅*) = 0100101011, *x₆* = 0102010301, *ψ*(*x₆*) = 010010101101, *x₇* = 01020103010, *ψ*(*x₇*) = 0100101011010, *x₈* = 0102010301020, *ψ*(*x₈*) = 0100101011010010, *x₉* = 010201030102010, *ψ*(*x₉*) = 010010101101001010, *x₁₀* = *x₁₁* = *x₉* (as *|ψ*(*x₉*4)*|* = 23 is too long), *x₁₂* = 01020103010201040, *ψ*(*x₁₂*) = 010010101101001010010010, etc. (the knowledge of *ψ*(0) to *ψ*(7) is enough to compute up to *x₁₈₁*); **–** *ψ*(8) = *ψ*(*x₂*)0*ψ*(4) = 010001001, etc.

Then the infinite word **u** = *ψ*(**v**), which starts as follows:

**u** =0*.*1*.*0*.*01*.*0*.*1*.*0*.*11*.*0*.*1*.*0*.*01*.*0*.*1*.*0*.*01001*.*0*.*1*.*0*.*01*.*0*.*1*.*0*.*11*.*0*.*1*.*0*.*01*...* *√* is uniformly recurrent and log*p***u**(*n*) *∼ n*.

## References

1. Jean-Paul Allouche, Sur la complexit´e des suites infinies, *Bull. Belg. Math. Soc.* **1** (1994), 133–143.
2. Georges Blanc and Noelle ¨ Bleuzen-Guernalec, Production en temps r´eel et complexit´e de structure de suites infinies, *RAIRO Inf. Th´eor. Appl.* **23** (1989), 195–216.
3. Julien Cassaigne, Special factors of sequences with linear subword complexity, in *Developments in Language Theory II (DLT’95)*, pages 25–34, World Scientific,
1996.
4. Julien Cassaigne, Complexit´e et facteurs sp´eciaux, *Bull. Belg. Math. Soc.* **4** (1997), 67–88.
5. David G. Champernowne, The construction of decimals normal in the scale of ten, *J. London Math. Soc.* **8** (1933), 254–260.
6. Andrzej Ehrenfeucht, K. P. Lee, and Grzegorz Rozenberg, Subword complexities of various classes of deterministic developmental languages without interaction, *Theoret. Comput. Sci.* **1** (1975), 59–75.
7. Christian Grillenberger, Constructions of strictly ergodic systems — I. Given entropy, *Z. Wahr. verw. Geb.* **25** (1973), 323–334.
8. Pascal Hubert, Complexit´e des suites d´efinies par des billards rationnels, *Bull.* *Soc. Math. France* **123** (1995), 257–270.
9. M. Lothaire, *Algebraic Combinatorics on Words*, Cambridge University Press,
2002.
10. Marston Morse and Gustav A. Hedlund, Symbolic dynamics, *Amer. J. Math.* **60** (1938), 815–866.
11. Jean-Jacques Pansiot, Complexit´e des facteurs des mots infinis engendr´es par morphismes it´er´es, in *ICALP ’84*, pages 380–389, *Lect. Notes Comp. Sci.* **172**, Springer-Verlag, 1984.
