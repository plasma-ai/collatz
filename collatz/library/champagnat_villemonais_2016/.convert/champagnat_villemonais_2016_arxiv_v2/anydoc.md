## Exponential convergence to quasi-stationary distribution and Q-process

#### Nicolas Champagnat¹

*;*2, Denis Villemonais¹ *;*2

#### December 25, 2014

Abstract For general, almost surely absorbed Markov processes, we obtain necessary and sucient conditions for exponential convergence to a unique quasi-stationary distribution in the total variation norm. These conditions also ensure the existence and exponential ergodicity of the *Q*-process (the process conditioned to never be absorbed). We ap- ply these results to one-dimensional birth and death processes with catastrophes, multi-dimensional birth and death processes, innite- dimensional population models with Brownian mutations and neutron transport dynamics absorbed at the boundary of a bounded domain.

*Keywords:* process with absorption; quasi-stationary distribution; *Q*-process; Dobrushin’s ergodicity coecient; uniform mixing property; birth and death process; neutron transport process.

*2010 Mathematics Subject Classication.* Primary: 60J25; 37A25; 60B10; 60F99. Secondary: 60J80; 60G10; 92D25.

### 1 Introduction

Let (*;* (*Ft*)*t* 0*;* (*Xt*)*t* 0*;* (*Pt*)*t* 0*;*(P*x*)*x2E[f@g*) be a time homogeneous Markov

# arXiv:1404.1349v2 [math.PR] 23 Dec 2014

process with state space *E [f@g* [31, Denition III.1.1], where (*E; E*) is a measurable space and *@ 62 E*. We recall that P*x*(*X₀* = *x*) = 1, *Pt*is the tran- sition function of the process satisfying the usual measurability assumptions and Chapman-Kolmogorov equation. The family (*Pt*)*t* 0denes a semi- group of operators on the set *B*(*E [f@g*) of bounded Borel functions on 1 Universite de Lorraine, IECN, Campus Scientique, B.P. 70239, Vanduvre-les-Nancy Cedex, F-54506, France 2 Inria, TOSCA team, Villers-les-Nancy, F-54600, France. E-mail: Nicolas.Champagnat@inria.fr, Denis.Villemonais@univ-lorraine.fr

*E[@* endowed with the uniform norm. We will also denote by *p*(*x*;*t;dy*) its R transition kernel, *i.e. Ptf* (*x*) = *E[f@g* *f* (*y*)*p*(*x*;*t;dy*) for all *f 2B*(*E [f@g*). For all probability measure on *E [f@g*, we will use the notation Z P ( ) := P*x*( ) (*dx*)*:* *E[f@g*

We shall denote by E*x*(resp. E) the expectation corresponding to P*x*(resp.

P). We consider a Markov processes absorbed at *@*. More precisely, we as- sume that *Xs*= *@* implies *Xt*= *@* for all *t s*. This implies that
*@*:= inf*ft* 0*;Xt*= *@g*

is a stopping time. We also assume that*@< 1* P*x*-a.s. for all *x 2 E* and for all *t* 0 and *8x 2 E*, P*x*(*t <@*) *>* 0. Our rst goal is to prove that Assumption (A) below is a necessary and sucient criterion for the existence of a unique quasi-limiting distribution on *E* for the process (*Xt;t* 0), i.e. a probability measure such that for all probability measure on *E* and all *A 2E*,

lim P (*Xt2 A j t <@*) = (*A*)*;* (1.1) *t!*+*1* where, in addition, the convergence is exponential and uniform with respect to and *A*. In particular, is also the unique *quasi-stationary distribu-* *tion* [28], i.e. the unique probability measure such that P (*Xt2j t <* *@*) = ( ) for all *t* 0.

Assumption (A) There exists a probability measure on *E* such that

(A1)there exists *t₀;c₁ >* 0 such that for all *x 2 E*,

P*x*(*Xt*0*2j t₀ <@*) *c₁* ( );

(A2)there exists *c₂ >* 0 such that for all *x 2 E* and *t* 0,

P (*t <@*) *c₂*P*x*(*t <@*)*:*

Theorem 1.1. *Assumption (A) implies the existence of a probability mea-* *sure on E such that, for any initial distribution,*

*k*P (*Xt2j t <@*) ( )*k* *TV* 2(1 *c₁c₂*) *bt=t*0*c* *;* (1.2)

*where bc is the integer part function and kkTVis the total variation norm.* *Conversely, if there is uniform exponential convergence for the total vari-* *ation norm in* (1.1)*, then Assumption (A) holds true.*

Stronger versions of this theorem and of the other results presented in the introduction will be given in the next sections. The quasi-stationary distribution describes the distribution of the pro- cess on the event of non-absorption. It is well known (see [28]) that when is a quasi-stationary distribution, there exists0*>* 0 such that, for all *t* 0,

P (*t <@*) = *e* 0 *t* *:* (1.3)

The following proposition characterizes the limiting behaviour of the ab- sorption probability for other initial distributions.

Proposition 1.2. *There exists a non-negative function on E [f@g, pos-* *itive on E and vanishing on @, such that*

() = lim *e* 0 *t* P (*t <@*)*;* *t!1*

*where the convergence is uniform on the set of probability measures on E.*

Our second goal is to study consequences of Assumption (A) on the behavior of the process *X* conditioned to never be absorbed, usually referred to as the *Q*-process (see [1] in discrete time and for example [5] in continuous time).

Theorem 1.3. *Assumption (A) implies that the family* (Q*x*)*x2Eof proba-* *bility measures on dened by*

Q*x*(*A*) = lim P*x*(*A j t <@*)*; 8A 2Fs; 8s* 0*;* *t!*+*1*

*is well dened and the process* (*;* (*Ft*)*t* 0*;* (*Xt*)*t* 0*;*(Q*x*)*x2E*) *is an E-valued* *homogeneous Markov process. In addition, this process admits the unique* *invariant distribution*

<u>(x) (dx)</u>
(*dx*) = R *E*

(*y*) (*dy*)
*and, for any x 2 E,*

*k*Q*x*(*Xt2*) *k* *TV* 2(1 *c₁c₂*) *bt=t*0*c* *:*

The study of quasi-stationary distributions goes back to [38] for branch- ing processes and [12, 33, 13] for Markov chains in nite or denumerable state spaces, satisfying irreducibility assumptions. In these works, the exis- tence and the convergence to a quasi-stationary distribution are proved using

spectral properties of the generator of the absorbed Markov process. This is also the case for most further works. For example, a extensively developed tool to study birth and death processes is based on orthogonal polynomials techniques of [23], applied to quasi-stationary distributions in [22, 6, 34]. For diusion processes, we can refer to [30] and more recently [4, 5, 26], all based on the spectral decomposition of the generator. Most of these works only study one-dimensional processes, whose reversibility helps for the spectral decomposition. Processes in higher dimensions were studied either assuming self-adjoint generator in [5], or using abstract criteria from spectral theory like in [30, 10] (the second one in innite dimension). Other formulations in terms of abstract spectral theoretical criteria were also studied in [24]. The reader can refer to [28, 11, 36] for introductory presentations of the topic. Most of the previously cited works do not provide convergence results nor estimates on the speed of convergence. The articles studying these questions either assume abstract conditions which are very dicult to check in practice [33, 24], or prove exponential convergence for very weak norms [4, 5, 26]. More probabilistic methods were also developed. The older reference is based on a renewal technique [21] and proves the existence and convergence to a quasi-stationary distribution for discrete processes for which Assump- tion (A1) is not satised. More recently, one-dimensional birth and death processes with a unique quasi-stationary distribution have been shown to satisfy (1.1) with uniform convergence in total variation [27]. Convergence in total variation for processes in discrete state space satisfying strong mix- ing conditions was obtained in [9] using Fleming-Viot particle systems whose empirical distribution approximates conditional distributions [37]. Sucient conditions for exponential convergence of conditioned systems in discrete time can be found in [15] with applications of discrete generation particle techniques in signal processing, statistical machine learning, and quantum physics. We also refer the reader to [16, 17, 18] for approximations tech- niques of non absorbed trajectories in terms of genealogical trees. In this work, we obtain in Section 2 necessary and sucient conditions for exponential convergence to a unique quasi-stationary distribution for general (virtually any) Markov processes (we state a stronger form of The- orem 1.1). We also obtain spectral properties of the innitesimal generator as a corollary of our main result. Our non-spectral approach and results fundamentally dier from all the previously cited references, except [27, 9] which only focus on very specic cases. In Section 3, we show, using penal- isation techniques [32], that the same conditions are sucient to prove the existence of the *Q*-process and its exponential ergodicity, uniformly in total

variation. This is the rst general result showing the link between quasi- stationary distributions and *Q*-processes, since we actually prove that, for general Markov processes, the uniform exponential convergence to a quasi- stationary distribution implies the existence and ergodicity of the *Q*-process. Section 4 is devoted to applications of the previous results to specic ex- amples of processes. Our goal is not to obtain the most general criteria, but to show how Assumption (A) can be checked in dierent practical situations. We rst obtain necessary and sucient conditions for one-dimensional birth and death processes with catastrophe in Section 4.1.1. We show next how the method of the proof can be extended to treat several multi-dimensional examples in Section 4.1.2. One of these examples is innite-dimensional (as in [10]) and assumes Brownian mutations in a continuous type space. Our last example is the neutron transport process in a bounded domain, absorbed at the boundary (Section 4.2). This example belongs to the class of piecewise-deterministic Markov processes, for which up to our knowledge no results on quasi-stationary distributions are known. In this case, the absorption rate is unbounded, in the sense that the absorption time can- not be stochastically dominated by an exponential random variable with constant parameter. Other examples of Markov processes with unbounded absorption rate can be studied thanks to Theorem 2.1. For example, the study of diusion processes on R + absorbed at 0, or on R *d* +, absorbed at 0 or R *d* +*n* (R+) *d* is relevant for population dynamics (see for example [4, 5]) and is studied in [8]. More generally, the great diversity of applications of the very similar probabilistic criterion for processes without absorption (see all the works building on [29]) indicates the wide range of applications and extensions of our criteria that can be expected. The paper ends with the proof of the main results of Section 2 and 3 in Sections 5 and 6.

### 2 Existence and uniqueness of a quasi-stationary distribution

#### 2.1 Assumptions

We begin with some comments on Assumption (A). When *E* is a Polish space, Assumption (A1) implies that *Xt*comes back fast in compact sets from any initial conditions. Indeed, there exists a compact set *K* of *E* such that (*K*) *>* 0 and therefore, inf*x2E*P*x*(*K[f@g<* *t₀*) *>* 0, where*K[f@g*is the rst hitting time of *K [f@g* by *Xt*. When

*E* = (0*;* +*1*) or N and *@* = 0, this is implied by the fact that the process *X* *comes down from innity* [4] (see Section 4.1 for the discrete case). Assumption (A2) means that the highest non-absorption probability among all initial points in *E* has the same order of magnitude as the non- absorption probability starting from distribution. Note also that (A2) holds true when, for some *A 2E* such that (*A*) *>* 0 and some *c⁰*2*>* 0,

inf P*y*(*t <@*) *c⁰*2sup P*x*(*t <@*) *:* *y2A x2E*

We now introduce the apparently weaker assumption (A’) and the stronger assumption (A"), proved to be equivalent in Theorem 2.1 below.

Assumption (A’) There exists a family of probability measures (*x*1*;x*2)*x*1*;x*2*2E* on *E* such that,

(A1 *0* )there exists *t₀;c₁ >* 0 such that, for all *x₁;x₂ 2 E*,

P*xi*(*Xt*0*2j t₀ <@*) *c₁x*1*;x*2( ) for *i* = 1*;*2;

(A2 *0* )there exist a constant *c₂ >* 0 such that for all *x₁;x₂ 2 E* and *t* 0,

P*x* 1 *;x*2(*t <@*) *c₂* sup P*x*(*t <@*)*:* *x2E*

Assumption (A") Assumption (A1) is satised and

(A2 *00* )for any probability measure on *E*, the constant *c₂*() dened by

<u>P (t <@)</u> *c₂*() := inf *t* 0*;2M*1(*E*) P (*t <@*)

is positive, where *M₁*(*E*) is the set of probability measures on *E*.

#### 2.2 Results

The next result is a detailed version of Theorem 1.1.

Theorem 2.1. *The following conditions* (i){(vi) *are equivalent.*

(i) *Assumption* (A)*.*
#### (ii) Assumption (A’).

#### (iii) Assumption (A").

(iv) *There exist a probability measure on E and two constants C; >* 0 *such that, for all initial distribution on E,*

*k*P (*Xt2j t <@*) ( )*k* *TV* *Ce* *t* *; 8t* 0*:* (2.1)

(v) *There exist a probability measure on E and two constants C; >* 0 *such that, for all x 2 E,*
*k*P*x*(*Xt2j t <@*) ( )*k* *TV* *Ce* *t* *; 8t* 0*:*

(vi) *There exists a probability measure on E such that* Z *1* sup*k*P*x*(*Xt2j t <@*) ( )*k* *TV* *dt < 1:* (2.2) 0 *x2E*

*In this case, is the unique quasi-stationary distribution for the process.* *In addition, if Assumption (A’) is satised, then* (iv) *holds with the explicit* *bound*

*k*P (*Xt2j t <@*) ( )*k* *TV* 2(1 *c₁c₂*) *bt=t*0*c* *:* (2.3)

This result and the others of this section are proved in Section 5. One can expect that the constant *C* in (iv) might depend on pro- portionally to *k kTV*. This is indeed the case, but with a constant of proportionality depending on *c₂*(), dened in Assumption (A2"), as shown by the following result.

Corollary 2.2. *Hypotheses (i{vi) imply that, for all probability measures* 1 *;*2*on E, and for all t >* 0*,*

<u>(1 c₁c₂)</u> *bt=t*0*c* *k*P1(*Xt2j t <@*) P2(*Xt2j t <@*)*k* *TV* *k*1 2*kTV:* *c₂*(1) *^ c₂*(2)

*Remark* 1*.* It immediately follows from (1.3) and (A") that

0 *t*<u>e</u> 0 *t* *e* sup P (*t <@*) *:* (2.4) *2M*1(*E*)*c₂*()

In the proof of Theorem 2.1, we actually prove that one can take

<u>Ce</u>

(0)*s*
*c₂*() = sup exp0*s* *s* *;* (2.5) *s>*01 *e*

#### where C and satisfy (2.1).

*Remark* 2*.* In the case of Markov processes without absorption, Meyn and Tweedie [29, Chapter 16] give several equivalent criteria for the exponential ergodicity with respect to *kkTV*, among which are unconditioned versions of (iv) and (v). The last results can be interpreted as an extension of these criteria to conditioned processes. Several dierences remain.

1.In the case without absorption, the equivalence between the uncon- ditioned versions of criteria (iv) and (v) is obvious. In our case, the proof is not immediate.
2.In the case without absorption, the unconditioned version of criterion (vi) can be replaced by the weaker assumption sup*x2Ek*P*x*(*Xt2*) *kTV!* 0 when *t !* +*1*. Whether (vi) can be improved in such a way remains an open problem in general. However, if one assumes that there exists *c⁰*2*>* 0 such that for all *t* 0,
inf P (*t <@*) *c⁰*2sup P (*t <@*)*;* *2M*1(*E*) *2M* 1

(*E*)
then one can adapt the arguments of Corollary 2.2 to prove that

sup*k*P*x*(*Xt2j t <@*) ( )*k* *TV* *!* 0 *x2E t!1*

implies (i{vi).

3.The extension to quasi-stationary distributions of criteria based on Lyapunov functions as in [29] requires a dierent approach because the survival probability and conditional expectations can not be expressed easily in terms of the innitesimal generator.
4.In the irreducible case, there is a weaker alternative to the Dobrushin- type criterion of Hypothesis (A1) known as Doeblin’s condition: there exist *2M₁*(*E*), *" <* 1, *t₀; >* 0 such that, for all measurable set *A* satisfying (*A*) *> "*,
inf P*x*(*Xt*0*2 A*) *:* *x2E*

It is possible to check that the conditional version of this criterion implies the existence of a probability measure *6*= such that (A1) is satised. Unfortunately is far from being explicit in this case and (A2), which must involve the measure, is no more a tractable condition, unless one can prove directly (A2") instead of (A2).

It is well known (see [28]) that when is a quasi-stationary distribution, there exists0*>* 0 such that, for all *t* 0,

P (*t <@*) = *e* 0 *t* and *e* 0 *t* *Pt*= *:* (2.6)

The next result is a detailed version of Proposition 1.2.

Proposition 2.3. *There exists a non-negative function on E [f@g, pos-* *itive on E and vanishing on @, dened by*

<u>Px(t <@)</u> 0 *t*

(*x*) = lim = lim *e* P*x*(*t <@*)*;* *t!1* P (*t <@*) *t!*+*1*
*where the convergence holds for the uniform norm on E [f@g and* () = 1*.* *Moreover, the function is bounded, belongs to the domain of the innites-* *imal generator L of the semi-group* (*Pt*)*t* 0*on* (*B*(*E [f@g*)*; kk₁*) *and*

#### L =0:

In the irreducible case, exponential ergodicity is known to be related to a spectral gap property (see for instance [25]). Our results imply a similar property under the assumptions (i{vi) for the innitesimal generator *L* of the semi-group on (*B*(*E [f@g*)*; kk₁*).

Corollary 2.4. *If f 2 B*(*E [f@g*) *is a right eigenfunction for L for an* *eigenvalue, then either*

*1.* = 0 *and f is constant,*
*2.or* =0*and f* = (*f*)*,*
*3.or*0*,* (*f*) = 0 *and f*(*@*) = 0*.*
### 3 Existence and exponential ergodicity of the Q- process

We now study the behavior of the *Q*-process. The next result is a detailed version of Theorem 1.3.

Theorem 3.1. *Assumption (A) implies the three following properties.*

(i) Existence of the *Q*-process. *There exists a family* (Q*x*)*x2Eof probability* *measures on dened by*
lim P*x*(*A j t <@*) = Q*x*(*A*) *t!*+*1*

*for all Fs-measurable set A. The process* (*;* (*Ft*)*t* 0*;* (*Xt*)*t* 0*;*(Q*x*)*x2E*) *is an E-valued homogeneous Markov process. In addition, if X is a* *strong Markov process under* P*, then so is X under* Q*.*

(ii) Transition kernel. *The transition kernel of the Markov process X under* (Q*x*)*x2Eis given by*

0 *t*<u>(y)</u> *p*~(*x*;*t;dy*) = *e p*(*x*;*t;dy*)*:*

(*x*)
*In other words, for all ’ 2B*(*E*) *and t* 0*,*

<u>e</u>0 *t* *P* ~ *t* *’*(*x*) = *Pt*(*’*)(*x*) (3.1)

(*x*)
*where* (*P*~*t*)*t* 0*is the semi-group of X under* Q*.*

(iii) Exponential ergodicity. *The probability measure on E dened by*

#### (dx) = (x) (dx):

*is the unique invariant distribution of X under* Q*. Moreover, for any* *initial distributions*1*;*2*on E,*

*k*Q1(*Xt2*) Q2(*Xt2*)*k* *TV* (1 *c₁c₂*) *bt=t*0*c* *k*1 2*kTV;* R *where* Q = *E* Q*x*(*dx*)*.*

Note that, as an immediate consequence of Theorem 2.1, the uniform expo- nential convergence to a quasi-stationary distribution implies points (i{iii) of Theorem 3.1. We investigate now the characterization of the *Q*-process in term of its weak innitesimal generator (see [19, Ch I.6]). Let us recall the denition of the bounded pointwise convergence: for all *fn*, *f* in *B*(*E [f@g*), we say that

b.p.- lim *fn*= *f* *n!1*
if and only if sup*nkfnk₁ < 1* and for all *x 2 E [f@g*, *fn*(*x*)*! f*(*x*). The weak innitesimal generator *L* *w* of (*Pt*) is dened as

*w*<u>Phf f</u> *L f* = b.p.- lim*;* *h!*0 *h*

for all *f 2B*(*E [f@g*) such that the above b.p.{limit exists and

b.p.- lim *PhL*
*w* *f* = *L* *w* *f:* *h!*0

We call weak domain and denote by *D*(*L* *w* ) the set of such functions *f*. We dene similarly the b.p.{limit in *B*(*E*) and the weak innitesimal generator *L* ~*w*of (*P*~ *t* ) and its weak domain *D*(*L*~ *w* ).

Theorem 3.2. *Assume that (A) is satised. Then* ¤ *w* « ~*w w* <u>L (f)</u> *D*(*L*) = *f 2B*(*E*)*; f 2D*(*L*) *and is bounded* (3.2)

*and, for all f 2D*(*L*~ *w* )*,*

<u>L</u> *w*

<u>(f)</u>
*L* ~*wf* = 0 *f* + *:*

*If in addition E is a topological space and E is the Borel-eld, and if for* *all open set U E and x 2 U,*

lim *p*(*x*;*h;U*) = lim *Ph*1*U*(*x*) = 1*;* (3.3) *h!*0 *h!*0

*then the semi-group* (*P*~*t*) *is uniquely determined by its weak innitesimal* *generator L*~ *w* *.*

Let us emphasize that (3.3) is obviously satised if the process *X* is almost surely cadlag. *Remark* 3*.* One can wonder if the weak innitesimal generator can be re- placed in the previous result by the standard one. Then Hille-Yoshida The- orem would give necessary and sucient condition for a strongly continuous contraction semi-group on a Banach space *B* to be characterized by its stan- dard innitesimal generator (see for example [20, Thm 1.2.6, Prop 1.2.9]). However this is an open question that we couldn’t solve. To understand the diculty, observe that even the strong continuity of *P*~ cannot be easily deduced from the strong continuity of *P* : in view of (3.1), if *f 2 B*, we have

*P* ~ *t* *f f!* 0*,* (*Pt*(*f*) *f*)*!* 0*:* <u>1</u> *1 t!*0 *1* *t!*0

We don’t know whether the last convergence can be deduced from the strong continuity of *P* or if counter examples exist.

### 4 Applications

This section is devoted to the application of Theorems 2.1 and 3.1 to discrete and continuous examples. Our goal is to show how Assumption (A) can be checked in dierent practical situations.

#### 4.1 Generalized birth and death processes

Our goal is to apply our results to generalized birth and death processes. In subsection 4.1.1, we extend known criteria to one dimensional birth and death processes with catastrophe. In subsection 4.1.2, we apply a similar method to multi-dimensional and innite dimensional birth and death pro- cesses.

4.1.1 Birth and death processes with catastrophe We consider an extension of classical birth and death processes with pos- sible mass extinction. Our goal is to extend the recent result from [27] on the characterisation of exponential convergence to a unique quasi-stationary distribution. The existence of quasi-stationary distributions for similar pro- cesses was studied in [35]. Let *X* be a birth and death process on Z+with birth rates (*bn*)*n* 0and death rates (*dn*)*n* 0with *b₀* = *d₀* = 0 and *bk;dk>* 0 for all *k* 1. We also allow the process to jump to 0 from any state *n* 1 at rate *an*0. In particular, the jump rate from 1 to 0 is *a₁* +*d₁*. This process is absorbed in *@* = 0. Theorem 4.1. *Assume that* sup*n* 1*an< 1. Conditions* (i-vi) *of Theo-* *rem 2.1 are equivalent to*
X <u>1</u> X *S* :=*l< 1;* (4.1) *k* 1 *dk k* *l k* Q*k*Q *k* *withk*= *i*=11 *b* *i=i*=1*di:* *Moreover, there exist constants C; >* 0 *such that*

*k*P1(*Xt2j t <@*) P2(*Xt2j t <@*)*k* *TV* *Ce* *t* *k*1 2*kTV*(4.2)

#### for all1;22M₁(E) and t 0.

The last inequality and the following corollary of Theorem 3.1 are orig- inal results, even in the simpler case of birth and death processes without catastrophes.

Corollary 4.2. *Under the assumption that* sup*n* 1*an< 1 and S < 1, the* *family* (Q*x*)*x2Eof probability measures on dened by*

lim P*x*(*A j t <@*) = Q*x*(*A*)*; 8A 2Fs; 8s* 0*;* (4.3) *t!*+*1*

*is well dened. In addition, the process X under* (Q*x*) *admits the unique* *invariant distribution*

#### (dx) = (x) (dx)

*and there exist constants C; >* 0 *such that, for any x 2 E,*

*k*Q*x*(*Xt2*) *k* *TV* *Ce* *t* *:* (4.4)

*Remark* 4*.* In view of Point 2. in Remark 2, we actually also have the following property. Conditionally on non-extinction, *X* converges uniformly in total variation to some probability measure if and only if it satises (i{vi).

*Proof of Theorem 4.1.* Let *Y* be the birth and death process on Z+(without catastrophe) with birth and death rates *bn*and *dn*from state *n*. The process *X* and *Y* can be coupled such that *Xt*= *Yt*, for all *t <@*almost surely. We recall (see [34]) that *S < 1* if and only if the birth and death process *Y* comes down from innity, in the sense that

sup E*n*(*@0*) *< 1;* *n* 0

where *@0* = inf*ft* 0*; Yt*= 0*g*. More precisely, for any *z* 0,

X <u>1</u> X sup E*n*(*Tz0*) =*l< 1;* (4.5) *n z* *k z*+1 *dk k* *l k*

where *Tz0*= inf*ft* 0*; Ytzg*. Note that this equality remains true even when the sum is innite.

Let us rst assume that (A1) is satised. This will be sucient to prove that *S < 1*. Let *z* be large enough so that (*f*1*;:::;zg*) *>* 0. Then, for all *n* 1,

P*n*(*Yt*0*z*) P*n*(*Xt*0*z* and *t₀@*) *c₁* (*f*1*;:::;zg*)P*n*(*t₀@*)*:*

Since the jump rate of *X* to 0 from any state is always smaller than *q* = *d₁*+ sup*n* 1*an*, the absorption time dominates an exponential r.v. of parameter

*q*. Thus P*n*(*t₀@*) *e*
*qt*0 and hence

inf P*n*(*Yt*0*z*) *ce* *qt*0 *;* *n* 1

for some *c >* 0. Dening = inf*fn* 0*; Ynt*0*zg*, we deduce from the Markov property that, for all *n* 1 and *k* 0,

P*n*(*> k* + 1 *j > k*) sup P*m*(*Yt*0*z*) 1 *ce* *qt*0 *:* *m>z*

Thus P*n*(*> k*) (1 *ce* *qt*0 ) *k* and sup*n z*E*n*(*Tz0*) sup*n z*E*n*(*t₀*) *< 1*. By (4.5), this entails *S < 1*.

Conversely, let us assume that *S < 1*. For all *" >* 0 there exists *z* such that

sup E*n*(*Tz0*) *":* *n z*

Therefore, sup*n z*P*n*(*Tz0*1) *"* and, applying recursively the Markov property, sup*n z*P*n*(*Tz0k*) *"* *k*. Then, for all *>* 0, there exists *z* 1 such that *Tz0* sup E*n*(*e*) *<* +*1:* (4.6) *n* 1

Fix *x₀ 2 E* and let us check that this exponential moment implies (A2) and then (A1) with =*x*0. We choose = 1 + *q* and apply the previous construction of *z*. Dening the nite set *K* = *f*1*;* 2*;:::;zg[fx₀g* and*K*= inf*ft* 0*; Xt2 Kg*, we thus have

*A* := sup E*x*(*e* *K^@*

) *< 1:* (4.7)
*x2E*

Let us rst observe that for all *y;z 2 K*, P*y*(*X₁* = *z*)P*z*(*t <@*) P*y*(*t* + 1 *<@*) P*y*(*t <@*). Therefore, the constant *C* 1 := inf*y;z2K*P*y*(*X₁* =

*z*) *>* 0 satises the following inequality:
sup P*x*(*t <@*) *C* inf P*x*(*t <@*)*; 8t* 0*:* (4.8) *x2K x2K*

Moreover, since is larger than the maximum absorption rate *q*, for *t s*,

*e* *s* P*x*0(*t s <@*) P*x*0(*t s <@*) inf P*x*(*s <@*) P*x*0(*t <@*)*:* *x* 1

For all *x 2 E*, we deduce from Chebyshev’s inequality and (4.7) that

P*x*(*t <K^@*) *Ae* *t* *:*

Using the last three inequalities and the strong Markov property, we have

P*x*(*t <@*) = P*x*(*t <K^@*) + P*x*(*K^@t <@*) Z *t* *Ae* *t* + sup P*y*(*t s <@*)P*x*(*K^@2 ds*) 0 *y2K[f@g* Z *t* *A*P*x*0(*t <@*) + *C* P*x*0(*t s <@*)P*x*(*K^@2 ds*) 0 Z *t* *A*P*x*0(*t <@*) + *C* P*x*0(*t <@*) *e* *s* P*x*(*K^@2 ds*) 0 *A*(1 + *C*)P*x*0(*t <@*)*:*

This shows (A2) for =*x*0. Let us now show that (*A*1) is satised. We have, for all *x 2 E*,

P*x*(*K< t*) = P*x*(*K< t ^@*) P*x*(*t <@*) P*x*(*t <K^@*)

*e* *qt* *Ae* *t* *:*

Since *> q*, there exists *t₀ >* 0 such that

inf P*x*(*K< t₀* 1) *>* 0*:* *x2E*

But the irreducibility of *X* and the niteness of *K* imply that inf*y2K*P*y*(*X₁* = *x₀*) *>* 0, thus the Markov property entails

|x <t 1 y|q (t 1)|
|---|---|
|y2K||

inf P*x*(*Xt*0= *x₀*) inf E [1*K* 0inf P (*X₁* = *x₀*)*e* *x* 0 0 *K*] *>* 0*;* *x2E x2E*

where *qx*0= *ax*0+ *bx*0+ *dx*0is the the jump rate from state *x₀*, which implies (A1) for =*x*0. Finally, using Theorem 2.1, we have proved that (i{vi) holds. In order to conclude the proof, we use Corollary 2.2 and the fact that

inf *c₂*(*x*) inf P*x*(*Xt*0= *x₀*)*c₂*(*x*0) *>* 0*:* *x2E x2E*

This justies the last part of Theorem 4.1.

4.1.2 Extensions to multi-dimensional birth and death processes In this section, our goal is to illustrate how the previous result and proof apply in various multi-dimensional cases, using comparison arguments. We focus here on a few instructive examples in order to illustrate the tools of our method and its applicability to a wider range of models. We will consider three models of multi-specic populations, with competitive or cooperative interaction within and among species. Our rst example deals with a birth and death process in Z
*d* +, where each coordinate represent the number of individuals of distinct types (or in dif- ferent geographical patches). We will assume that mutations (or migration) from each type (or patch) to each other is possible at birth, or during the life of individuals. In this example, the absorbing state *@* = 0 corresponds to the total extinction of the population. We consider in our second example a cooperative birth and death process without mutation (or migration), where extinct types remain extinct forever. In this case, the absorbing states are *@* = Z *d* +*n* N *d*, where N = *f*1*;* 2*;:::g*. Our last example shows how these techniques apply to discrete popula- tions with continuous type space and Brownian genetical drift. Such multi- type birth and death processes in continuous type space naturally arise in evolutionary biology [7] and the existence of a quasi-stationary distribution of similar processes has been studied in [10].

*Example* 1 (Birth and death processes with mutation or migration)*.* We consider a *d*-dimensional birth and death process with type-dependent individual birth and death rates *X*, where individuals compete with each others with type dependent coecients. We denote by*ij>* 0 the birth rate of an individual of type *j* from an individual of type *i*,*i>* 0 the death rate of an individual of type *i* and by *cij>* 0 the death rate of an individual of type *i* from competition with an individual of type *j*. More precisely, if *x 2* Z *d* +, denoting by *b* *i*

(*x*) (resp. *d*
*i*

(*x*)) the birth (resp. death) rate of an
individual of type *i* in the population *x*, we have ( P *b* *i*

(*x*) = *d* *j*=1 *jixj;* *i*
P *d* *d* (*x*) =*ixi*+*j*=1*cijxixj:*

Note that *@* = 0 is the only absorbing state for this process. The process *X* can be coupled with a birth and death process *Y* such

that *jXtj Yt*with birth and death rates

|||d|
|---|---|---|
|ij||i|
|i;j|x2Z; jxj=n i=1||
|||d|
|i i;j|ij x2Z|; jxj=n i=1|

X *b* *n*:= *nd*sup sup *b* (*x*) (4.9) *d* + X *dn*:= *n*inf + *n²* inf *c* inf *d* *i*

(*x*)*;* (4.10)
*id* +

where *jxj* = *x₁*+ + *xd*. We can check that *S*, dened in (4.1), is nite and hence one obtains (4.6) and (4.7) exactly as in the proof of Theorem 4.1. From these inequalities, the proof of (A2) and (A1) is the same as for The- orem 4.1, with *K* = *fx 2 E; jxj zg[fx₀g* and *q* = max*i i*+ *cii< 1*. Hence there exists a unique quasi-stationary distribution. Moreover, conditions (i{vi) hold as well as (4.2), (4.3) and (4.4).

*Example* 2 (Weak cooperative birth and death process without mutation)*.*

We consider a *d*-dimensional birth and death process with type-dependent individual birth and death rates, where individuals of the same type compete with each others and where individuals of dierent types cooperate with each others. Denoting by*i*0 and*i*0 the individual birth and death rates, by *cii>* 0 the intra-type individual competition rate and by *cij*0 the inter-type individual cooperation rate for any types *i 6*= *j*, we thus have the following multi-dimensional birth and death rates: ( P *b* *i*

(*x*) =*ixi*+*j6*=*icijxixj*
*d* *i*

(*x*) =*ixi*+ *ciix²i:*
This process is absorbed in *@* = Z *d* +*n* N *d*. We assume that the inter-type cooperation is weak, relatively to the competition between individuals of same types. More formally, we assume that, for all *i 2f*1*;:::;dg*,

1 *cij*+ *cji*1 1 max *<* (4.11) *d i6*=*j* 2 P *d* 1 where =*j*=1 *c* *jj*. We claim that there exists a unique quasi-stationary distribution and that conditions (i{vi) hold as well as (4.2), (4.3) and (4.4).

Indeed the same coupling argument as in the last example can be used with *bn*and *dn*dened as

2<u>1 cij+ cji</u> *b* *n*:= *n* max*i*+ *n* 1 max*;* *i2f*1*;:::;dg d i<j* 2 <u>n²</u> *dn*:= *n* min*i*+ *:* *i2f*1*;:::;dg*

From this denition, one can check that

X*d*X*d*<u>c</u> <u>ij+ cji</u> X sup *b* *i*

(*x*) max*ixi*+ max *xixj*
*x2*Z*d*+*; jxj*=*n i*=1 *i2f*1*;:::;dg* *i*=1 *i<j* 2 *i6*=*j* X*d* ! <u>c</u> <u>ij+ cji</u> 2 2 2 *n* max*i*+ max *n n* min *yi*= *bn* *i2f*1*;:::;dg i<j* 2*y2*R*d* +*;jyj*=1 *i*=1

and

X*d*X*d* inf *d* *i*

(*x*) *n* min*i*+ *n²* min *ciiyi*
2 *:* *x2*Z*d*+*; jxj*=*n i* =1 *i2f*1*;:::;dg y2*R*d* +*;jyj*=1 *i*=1 P *d* 2 *d* Since the function *y 7!i*=1*ciiyi*on *fy 2* R+*; jyj* = 1*g* reaches its minimum at (1*=c₁₁;:::;*1*=cdd*)*=*, we have

X*d* inf *d* *i*

(*x*) *dn:*
*x2*Z*d*+*; jxj*=*n i* =1

Now we deduce from (4.11) that *bn=dn*+1converges to a limit smaller than

1. Hence,
X <u>1</u> X *S⁰* := *0 l0* *< 1;* *k d* *dk* *k l k*

*0* Q*k* 1Q *k* with *k* = *i*=*d* *b* *i=i*=*ddi*. This implies that, for any *>* 0, there exists *z* such that (4.6) holds. Because of the cooperative assumption, the maximum absorption rate is given by *q* = max*i i*+ *cii< 1* and we can conclude following the proof of Theorem 4.1, as in Example 1.

*Example* 3 (Innite dimensional birth and death processes)*.* We consider a birth and death process *X* evolving in the set *M* of nite point measures on T, where T is the set of individual types. We refer to [10] for a study of the existence of quasi-stationary distributions for similar processes.

P *n* If *Xt*=*i*=1 *xi*, the population at time *t* is composed of *n* individuals of types *x₁;:::;xn*. For simplicity, we assume that T is the unit torus of R *d*, *d* 1, and that each individual’s type is subject to mutation during its life according to independent standard Brownian motions in T. We denote by (*x*) *>* 0 the birth rate of an individual of type *x 2* T,

(*x*) *>* 0 its death rate and by *c*(*x;y*) *>* 0 the death rate of an individual of
type *x* from competition with an individual of type *y*, where, and *c* are P *n* continuous functions. More precisely, if =*i*=1 *xi2Mnf*0*g*, denoting by *b*(*xi;*) (resp. *d*(*xi;*)) the birth (resp. death) rate of an individual of type *xi*in the population, we have ( *b*(*xi;*) = (*xi*)*;* R *d*(*xi;*) = (*xi*) + T *c*(*xi;y*)*d*(*y*)*:*

This corresponds to clonal reproduction. Similarly to Example 1, we assume that the process is absorbed at *@* = 0 (see [7] for the construction of this process). We claim that there exists a unique quasi-stationary distribution and that conditions (i{vi) hold as well as (4.2), (4.3) and (4.4). Indeed, one can check as in example 1 that there exists *t₀* 0 such that

inf P (*j*Supp *Xt*0*j* = 1) *>* 0*:* *2M*

Observe that for all measurable set T,

P*x*(*X₁* =*y;* with *y 2*) *e* sup*x2*T(*b*(*x;x*)+*d*(*x;x*)) P*x*(*B*~1*2*)*;*

where *B*~ is a standard Brownian motion in T. Hence, dening as the law of*U*, where *U* is uniform on T, there exists *c₁ >* 0 such that, for all measurable set *A M*,

inf P (*Xt*0+1*2 A*) *c₁* (*A*)*:* *2M*

This entails (A1) for the measure. As in the two previous examples, (A2) follows from similar computations as in the proof of Theorem 4.1. *Kn*0*^@* In particular, there exists *n₀* such that sup*2M*E (*e*) *< 1*, where = 1 + sup*x2*T[ (*x*) + *c*(*x;x*)] and

#### Kn0= f 2M; jSupp( )j n₀g:

The new diculty is to prove (4.8). Since absorption occurs only from states with one individual, this is equivalent to: there exists a constant *C >* 0 such that, for all *t* 0, *x₀ 2* T,

P*x* 0 (*t <@*) *C* sup P (*t <@*)*:* (4.12) *2Kn*0

If this holds, we conclude the proof as for Theorem 4.1. To prove (4.12), let us rst observe that the jump rate from any state of *Kn*0is uniformly bounded from above by a constant *< 1*. Hence, we can couple the process *Xt*with an exponential r.v. with parameter independent of the Brownian motions driving the mutations in such a way that *X* does not jump in the time interval [0*;*]. For any *x 2* T *n* and any Brownian motion *B* on T *n* independant of, we have

P(*x*+*B^*1*2*) P(*x*+*B 2*)+P(*x*+*B₁ 2*) *C*Leb()*; 8 2B*(T *n* )*;*

where the last inequality follows from the explicit density of *B* [3, Eq. 1.0.5]. From this it is easy to deduce that there exists *C⁰ < 1* such that, for all 1 *n n₀*, *A 2B*(*Knn Kn* 1) and *2 Knn Kn* 1,

P (*X^*1*2 A*) *C⁰Un*(*A*)*;* P *n* where *Un*is the law of*i*=1 *Ui*, where *U₁;:::;Un*are i.i.d. uniform r.v. on

T. Since one also has P*x* 0 (*X₁ 2 A*) P*x*
0 (*j*Supp(*X₁=*2)*j* = *n; X₁ 2 A*) *C⁰⁰Un*(*A*)*; 8A 2B*(*KnnKn* 1)

for a constant *C⁰⁰* independent of *A*, we have proved that

P*x* 0 (*X₁ 2 A*) *C* sup P (*X^*1*2 A*)*; 8A 2B*(*Knn Kn* 1) *2KnnKn* 1

for a constant *C* independent of *A* and *n n₀*. We can now prove (4.12): for all xed *2 Knn Kn* 1, Z P*x* 0 (*t* + 1 *<@*) P (*t <@*)P*x* 0 (*X₁ 2 d*) *KnnKn* 1 Z *C* P (*t <@*)P (*X^*1*2 d*) *KnnKn* 1 = *C*P ( *^* 1 + *t <@*) *C*P (*t* + 1 *<@*)*:*

#### 4.2 Absorbed neutron transport process

The propagation of neutrons in ssible media is typically modeled by neu- tron transport systems, where the trajectory of the particle is composed of straight exponential paths between random changes of directions [14, 39]. An important problem to design nuclear devices is the so-called shielding structure, aiming to protect humans from ionizing particles. It is in partic- ular crucial to compute the probability that a neutron exits the shielding structure *D* before its absorption by the medium [2]. This question is of course related to the quasi-stationary behavior of neutron tranport, where absorption corresponds to the exit of a neutron from *D*. We consider a piecewise-deterministic process of neutron transport with constant velocity. Let *D* be an open connected bounded domain of R², let *S²* be the unit sphere of R² and (*du*) be the uniform probability measure on *S²*. We consider the Markov process (*Xt;Vt*)*t* 0in *D S²* constructed as follows: R *t* 2 *Xt*= 0 *Vsds* and the velocity *Vt2 S* is a pure jump Markov process, with constant jump rate *>* 0 and uniform jump probability distribution. In other words, *Vt*jumps to i.i.d. uniform values in *S²* at the jump times of a Poisson process. At the rst time where *Xt62 D*, the process immediately jumps to the cemetery point *@*, meaning that the process is absorbed at the boundary of *D*. An example of path of the process (*X;V*) is shown in Fig. 1. For all *x 2 D* and *u 2 S²*, we denote by P*x;u*(resp. E*x;u*) the distribution of (*X;V*) conditionned on (*X₀;V₀*) = (*x;u*) (resp. the expectation with respect to P*x;u*).

*Remark* 5*.* The assumptions of contant velocity, uniform jump distribution, uniform jump rates and on the dimension of the process can be relaxed but we restrict here to the simplest case to illustrate how conditions (A1) and (A2) can be checked. In particular, it is easy to extend our results to variants of the process where, for instance, the jump measure for *V* may depend on the state of the process, provided this measure is absolutely continuous w.r.t. with density uniformly bounded from above and below.

We denote by *@D* the boundary of the domain *D*, diam(*D*) its diameter, and for all *A* R² and *x 2* R², by *d*(*x;A*) the distance of *x* to the set *A*: *d*(*x;A*) = inf*y2Ajx yj*. We also denote by *B*(*x;r*) the open ball of R² centered at *x* with radius *r*. We assume that the domain *D* is connected and smooth enough, in the following sense.

Assumption (B) We assume that there exists *" >* 0 such that

(B1) *D"*:= *fx 2 D* : *d*(*x;@D*) *> "g* is non-empty and connected;

*∂D*

*X₀*

*V₀*

*VJ₁*

*XJ₁* *XJ₅*

*VJ₅* *∂*

Figure 1: A sample path of the neutron transport process (*X;V*). The times

*J₁ < J₂ < :::* are the successive jump times of *V*.

(B2)there exists 0 *< s"< t"*and *>* 0 such that, for all *x 2 D n D"*, there exists *KxS²* measurable such that (*Kx*) and for all *u 2 Kx*, *x* + *su 2 D"*for all *s 2* [*s";t"*] and *x* + *su 62 @D* for all *s 2* [0*;s"*].

As illustrated by Fig. 2, assumption (B2) means that, for all *x 2 D n D"*, the set ¤ « 2<u>y x</u> *Lx*:= *y 2* R : *jy xj2* [*s";t"*] and *2 Kx* *jy xj*

is included in *D"*and has Lebesgue measure larger than 2 (*t²"s²"*) *>* 0. These assumptions are true for example if *@D* is a *C²* connected com- pact manifold, since then the so-called interior sphere condition entails the existence of a cone *Kx*satisfying (B2) provided *"* is small enough compared to the maximum curvature of the manifold.

Theorem 4.3. *Assumption* (B) *implies* (i{vi) *in Theorem 2.1.*

*Proof.* In all the proof, we will make use of the following notation: for all *k* 1, let *Jk*be the *k*-th jump time of *Vt*(the absorption time is not considered as a jump, so *Jk*+1= *1* if *Jk< 1* and *Xt*hits *@D* after *Jk*and before the (*k* + 1)-th jump of *Vt*). Let us rst prove (A1). The following properties are easy consequences of the boundedness of *D* and Assumption (B).

*Dε*

*∂D*

*Kx*

*x sεtε*

*Lx*

Figure 2: The sets *Kx*and *Lx*of Assumption (B2).

Lemma 4.4. (i) *There exists n* 1 *and x₁;:::;xn2 D"such that D"* S *n* *i*=1*B*(*xi;"=*16)*.*

(ii) *For all x;y 2 D", there exists m n and i₁;:::;imdistinct in f*1*;:::;ng* *such that x 2 B*(*xi*1*;"=*16)*, y 2 B*(*xim;"=*16) *and for all* 1 *j m* 1*,* *B*(*xij;"=*16) *\ B*(*xij*+1*;"=*16) *6*=*;.*

The next lemma is proved just after the current proof.

Lemma 4.5. *For all x 2 D, u 2 S² and t >* 0 *such that d*(*x;@D*) *> t, the* *law of* (*Xt;Vt*) *under* P*x;usatises*

2 <u>e</u> *t* <u>(t jz xj)</u> 2 P*x;u*(*Xt2 dz; Vt2 dv*) 1*z2B*(*x;t*)(*dz*) (*dv*)*;* 4*t t* + *jz xj*

#### where is Lebesgue’s measure on R².

This lemma has the following immediate consequence. Fix *i 6*= *j* in *f*1*;:::;ng* such that *B*(*xi;"=*16) *\ B*(*xj;"=*16) *6*=*;*. Then, for all *x 2* *B*(*xi;"=*16) and *u 2 S²*,

P*x;u*(*X"=*2*2 dz; V"=*2*2 dv*) *C"*1*B*(*x* *j* *;"=*8)*[B*(*xi;"=*8)(*z*)(*dz*) (*dv*)*;*

for a constant *C">* 0 independent of *x*, *i* and *j*. Combining this result with Lemma 4.4, one easily deduces that for all *x 2 D"*, *u 2 S²* and *m n*,

P*x;u*(*Xm"=*2*2 dz; Vm"=*2*2 dv*) *C"c* *m* *"* 1 1*D"*(*z*)(*dz*) (*dv*)*;*

where *c"*= *C"*(*B*(*"=*16)) = *C""* 2 *=*256. Proceeding similarly, but with a rst time step of length in [*"=*2*;"*), we can also deduce from Lemma 4.5 that, for all *t n"=*2,

P*x;u*(*Xt2 dz; Vt2 dv*) *C"0c* *b"*2*t="c*1 1*D"*(*z*)(*dz*) (*dv*) (4.13)

for a contant *C"0>* 0. This entails (A1) with the uniform probability measure on *D"S²* and any *t₀ n"=*2, but only for initial conditions in *D"S²*. Now, assume that *x 2 D n D"*and *u 2 S²*. Let

*s* = inf*ft* 0 : *x* + *tu 2 D"[ @Dg:*

If *x* + *su 2 @D"*, then P*x;u*(*Xs2 @D"*) *e* *s* *e* diam(*D*), and thus, combining this with (4.13), for all *t > n"=*2,

P*x;u*(*Xs*+*t2 dz; Vs*+*t2 dv j s* + *t <@*) P*x;u*(*Xs*+*t2 dz; Vs*+*t2 dv*)

*e* diam(*D*) *C"0c* *b"*2*t="c*1 1*D"*(*z*)(*dz*) (*dv*)*:*

If *x* + *su 2 @D*,

P*x;u*(*Xt"2 D"; t"<@*) P(*J₁ < s ^* (*t"s"*)*; VJ₁ 2 Kx*+*uJ*1*; J₂ > t"*)

*e* *t"* P(*J₁ < s ^* (*t"s"*))*:*

Hence (4.13) entails, for all *t n"=*2 such that *t* + *t"s*,

P*x;u*(*Xt"*+*t2 dz; Vt"*+*t2 dv j t"*+ *t <@*) <u>Px;u(Xt"2 D"; t"<@; Xt"+t2 dz; Vt"+t2 dv)</u> P*x;u*(*t* + *t"<@*) <u>P(J₁ < s ^ (t"s"))</u>*t* *" b*2*t="c*+1 *e c"*1*D"*(*z*)(*dz*) (*dv*)*:* P(*J₁ < s*)

Since *t"*diam(*D*), we have for all 0 *< s* diam(*D*)

<u>P(J₁ < s ^ (t"s")) 1 e</u> (*t" s"*) diam(*D*) *>* 0*:* P(*J₁ < s*) 1 *e*

Hence, we have proved (A1) with the uniform probability measure on *D"S²* and *t₀* = <u>n"</u> 2 + diam(*D*). Now we come to the proof of (A2). This can be done in two steps: rst, we prove that for all *x 2 D* and *u 2 S²*,

P*x;u*(*J₄ < 1; XJ₄ 2 dz*) *C*1*D*(*z*)(*dz*) (4.14)

for some constant *C* independent of *x* and *u*; second

P (*J₁ < 1; XJ₁ 2 dz*) *c*1*D*(*z*)(*dz*) (4.15)

for some constant *c >* 0. Since for all *k* 1, conditionally on *fJk< 1g*, *VJ* *k* is uniformly dis- tributed on *S²* and independent of *XJ* *k*, this is enough to conclude as fol- lows: by (4.14) and the inequality *J₄* 4 diam(*D*) a.s. on*@> t*, for all *t* 4 diam(*D*),

P*x;u*(*t <@*) E*x;u*[P*XJ* 4 *;VJ* 4 (*t* 4 diam(*D*) *<@*)] ZZ Z *C* P*z;v*(*t* 4 diam(*D*) *<@*) (*dv*)(*dz*)*:* *D S*2

Similarly, (4.15) entails that, for all *t* diam(*D*), ZZ Z P (*t <@*) *c* P*z;v*(*t <@*) (*dv*)(*dz*)*;* *D S*2

and thus, for all *t* 5 diam(*D*),

<u>C</u> P*x;u*(*t <@*) P (*t* 4 diam(*D*) *<@*)*:* *c*

Now, it follows from (A1) that P ((*Xt*0*;Vt*0) *2*) *c₁*P (*t₀ <@*) ( ) and thus

P (*t* 4 diam(*D*) + *t₀ <@*) = E [P*Xt* 0 *;Vt*0(*t* 4 diam(*D*) *<@*)] *c₁*P (*t* 4 diam(*D*) *<@*)*:*

Iterating this inequality as needed completes the proof of (A2). So it only remains to prove (4.14) and (4.15). We start with (4.14). We denote by (*X*^*t; V*^*t*)*t* 0the neutron transport process in *D*^ = R², coupled with (*X;V*) such that *X*^*t*= *Xt*and *V*^*t*= *Vt*for all *t <@*. We denote by *J* ^ 1*< J* ^ 2*< :::* the jumping times of *V* ^. It is clear that *J*^ *k*= *Jk*for all *k* 1 such that *Jk< 1*. Now, *X*^ *J* ^ 4 = *Y₁*+*Y₂*+*Y₃*+*Y₄*, where the r.v. *Y₁;:::;Y₄* are independent, *Y₁* = *x* + *uZ*, where *Z* is an exponential r.v. of parameter, and *Y₂;Y₃;Y₄* are all distributed as *VZ*, where *V* is uniform on *S²* and independent of

*Z*. Using the change of variable from polar to Cartesian coordinates, one
<u>e</u>*jzj*3*=*2 2 checks that *VZ* has density *g*(*z*) = 2 *jzj*

w.r.t. (*dz*), so that *g 2 L* (R).

Applying twice Young’s inequality, one has *g g g 2 L¹*(R²). Hence, for all *f 2B*(R²), ZZ E*x;u*[*f* (*XJ₄*); *J₄ <@*] E[*f* (*X*^ *J* ^ 4 )] *kg g gk₁ f* (*z*)(*dz*)*:* R2

Hence (4.14) is proved. We nally prove (4.15). For all *x;y 2* R², we denote by [*x;y*] the segment delimited by *x* and *y*. For all *f 2B*(R²), ZZ Z Z *1* <u>(dx)</u>*s* E [*f* (*XJ₁*); *J₁ < 1*] = (*du*) 1[*x;x*+*su*] *De f* (*x* + *su*)*ds*

|(D|)|||
|---|---|---|---|
|D|" S|0||
||||jz xj|
|D|" D|[x;z]||
||"|D|D|

*"* 2 ZZ ZZ <u>(dx) e</u> = (*dz*)1*Df* (*z*) *"*(*D*) 2 *jz xj* diam(*D*)ZZ ZZ <u>e</u> (*dz*)*f* (*z*) (*dx*)1[*x;z*] *D:* 2 diam(*D*)(*D*)*"*

Now, for all *z 2 D n D"*, using assumption (B2), ZZ 1[*x;z*] *D*(*dx*) (*Lz*) (*t²"s²"*)*;* *D"*2

and for all *z 2 D"*, ZZ 1[*x;z*] *D*(*dx*) (*D"\ B*(*z;"*))*:* *D"*

Since the map *z 7!* (*D"\B*(*z;"*)) is continuous and positive on the compact set *D"*, we have proved (4.15).

*Proof of Lemma 4.5.* Using twice the relation: for all bounded measurable *f*, *k* 1, *t* 0, *x 2 D* and *u 2 S²*,

E*x;u*[*f* (*Xt;Vt*);*Jkt < Jk*+1] Z *t* Z = *dse* *s* (*dv*)E*x*+*su;v*[*f* (*Xt s;Vt s*);*Jk* 1*t s < Jk*]*;* 0 *S*2

we obtain

E*x;u*[*f* (*Xt;Vt*); *J₂ t < J₃*] = 2 *e* *t* Z Z Z *t* Z *t s* (*dv*) (*dw*) *ds df*(*x* + *su* + *v* + (*t s*)*w;w*)*:* *S*2*S*20 0

For all *x;y;z 2* R², we denote by [*x;y;z*] the triangle of R² delimited by *x*, *y* and *z*. Using the well-known fact that a point in [*x;y;z*] with barycentric coordinates distributed uniformly on the simplex is distributed uniformly on [*x;y;z*], we deduce that

E*x;u*[*f* (*Xt;Vt*); *J₂ t < J₃*] 2 <u>t²</u> Z Z ZZ <u>(dz)</u> = *e* *t* (*dv*) (*dw*) *f* (*x* + *tz;w*) *:* 2*S*2*S*2[*u;v;w*]([*u;v;w*])

Now, for all *u;v;w 2 S²*,

<u>1</u>*0* ([*u;v;w*]) = *ju wjjv v jju wj;* 2

where *v⁰* is the orthogonal projection of *v* on the line (*u;w*) (see g. 3), and where we used the fact that *jv v⁰j* 2.

Figure 3: The triangle [*u;v;w*] and the point *v⁰*.

Moreover, for xed *t* 0, *x 2 D*, *u;w 2 S²*, Z ZZ Z 2 ZZ <u>1</u> (*dv*) *f* (*x*+*tz;w*) (*dz*) = *d f* (*x*+*tz;w*)(*dz*) *S*2[*u;v;w*]20 [*u;v;w*] Z 2 ZZ <u>1</u> = *d f* (*x* + *tz;w*)1*z2*[*u;v;w*](*dz*) 20 *B*(1) ZZ <u>uøzwz</u> = *f* (*x* + *tz;w*) (*dz*)*;* *B*(1)2

where *v* = (cos*;*sin) *2* R², *B*(*r*) is the ball centered at 0 of radius *r* of R², *uz*(resp. *wz*) is the symmetric of *u* (resp. *w*) with respect to *z* in *S²* (see Fig. 4) and *uv*ı is the length of the arc between *u* and *v* in *S²*.

*S²* *wz*

*u* ˙ *z* *wz*

*u* *z* *z u*

*w₀* *z₀*

*u₀* *δ* *w*

Figure 4: Denition of *uz*, *wz*, *u*ø*zwz*, *z₀*, *u₀* and *w₀*. The angle marked M is

larger than the one marked ).

Fix 0 *< <* 1, and let *z₀* be the farthest point in *B*( ) from *fu;wg* (this point is unique except when the segment [*u;w*] between *u* and *w* is a diameter of *S²*). We set *u₀* = *uz*0and *w₀* = *wz*0(see Fig. 4). Note that Thales’ theorem implies that

<u>1</u> *ju₀ w₀j* = *ju wj:* 1 +

Then, for any *z 2 B*( ), we have *uz₀w uzw*, where *xyz* is the measure of the angle formed by the segments [*y;x*] and [*y;z*]. Since in addition *jz₀ u₀j* = *jz₀ w₀j* 1 and *jz uzj^jz wzj* 1, Thales’ theorem yields <u>juzwzj</u> *ju₀ w₀j:* 1 Puting everything together, we deduce that

E*x;u*[*f* (*Xt;Vt*);*J₂ t < J₃*] 2 <u>t²</u> Z ZZ <u>ju w j</u> <u>z z</u>

|t||
|---|---|
|S|B(1)|
|t||
|S|B(1)|

*e* (*dw*) *f* (*x* + *tz;w*) (*dz*) 4 2 *ju wj* 2 <u>t²</u> Z ZZ <u>(1 jzj)</u> 2 *e* (*dw*) *f* (*x* + *tz;w*) (*dz*)*:* 4 2 1 + *jzj*

This ends the proof of Lemma 4.5.

### 5 Quasi-stationary distribution: proofs of the re- sults of Section 2

This section is devoted to the proofs of Theorem 2.1 (Sections 5.1 and 5.2), Corollary 2.2 (Section 5.3), Proposition 2.3 (Section 5.4) and Corollary 2.4 (Section 5.5). In Theorem 2.1, the implications (iii)*)*(i)*)*(ii) and (iv)*)*(v)*)*(vi) are obvious so we only need to prove (ii)*)*(iv) and (vi)*)*(iii).

#### 5.1 (ii) implies (iv)

Assume that *X* satises Assumption (A’). We shall prove the result assuming (A1’) holds for *t₀* = 1. The extension to any *t₀* is immediate.

*Step 1: control of the distribution at time 1, conditionally on non-absorption* *at a later time.* Let us show that, for all *t* 1 and for all *x₁;x₂ 2 E*, there exists a probability measure*x* *t* 1 *;x*2on *E* such that, for all measurable set *A E*,

P*xi*(*X₁ 2 A j t <@*) *c₁c₂x* *t* 1 *;x*2(*A*)*;* for *i* = 1*;* 2*:* (5.1) Fix *x₁;x₂ 2 E*, *i 2f*1*;* 2*g*, *t* 1 and a measurable subset *A E*. Using the Markov property, we have

P*xi*(*X₁ 2 A* and *t <@*) = E*xi*[1*A*(*X₁*)P*X*1(*t* 1 *<@*)] = E*xi*[1*A*(*X₁*)P*X*1(*t* 1 *<@*) *j* 1 *<@*] P*xi*(1 *<@*) *c₁x*1*;x*2(1*A*( )P (*t* 1 *<@*)) P*xi*(1 *<@*)*;*

by Assumption (A1’). Dividing both sides by P*xi*(*t <@*), we deduce that

<u>Pxi(1 <@)</u> P*xi*(*X₁ 2 A j t <@*) *c₁x*1*;x*2(1*A*( )P (*t* 1 *<@*)) *:* P*xi*(*t <@*)

Using again the Markov property, we have

P*xi*(*t <@*) P*xi*(1 *<@*) sup P*y*(*t* 1 *<@*)*;* *y2E*

so that

<u>x</u> <u>1</u> <u>;x2(1A( )P (t 1 <@))</u> P*xi*(*X₁ 2 A j t <@*) *c₁ :* sup*y2E*P*y*(*t* 1 *<@*)

Now Assumption (A2’) implies that the non-negative measure

<u>x</u> <u>1</u> <u>;x2(1B( )P (t 1 <@))</u> *B 7!* sup*y2E*P*y*(*t* 1 *<@*)

has a total mass greater than *c₂*. Therefore (5.1) holds with

*t*

(*B*) = <u>x</u> <u>1</u> <u>;x2(1B( )P (t 1 <@))</u>
*x* 1 *;x*2 P (*t* 1 *<* ) *x* 1 *;x*2*@*

*Step 2: exponential contraction for Dirac initial distributions* We now prove that, for all *x;y 2 E* and *T* 0

*k*P*x*(*XT 2j T <@*) P*y*(*XT 2j T <@*)*k* *TV* 2(1 *c₁c₂*) *bT c* *:* (5.2)

Let us dene, for all 0 *s t T* the linear operator *Rs;t* *T* by

*Rs;t* *T* *f* (*x*) = E*x*(*f* (*Xt s*) *j T s <@*)

= E(*f* (*Xt*) *j Xs*= *x; T <@*)*;*

by the Markov property. For any *T >* 0, the family (*Rs;t* *T* ) 0 *s t T*is a Markov semi-group: we have, for all 0 *u s t T* and all bounded measurable function *f*,

*Ru;s* *T* (*Rs;t* *T*

*f*)(*x*) = *Ru;t* *T*
*f* (*x*)*:*

This can be proved as Lemma 12.2.2 in [15] or by observing that a Markov process conditioned by an event in its tail-eld remains Markovian (but no longer time-homogeneous).

For any *x₁;x₂ 2 E*, we have by (5.1) that*xiRs;s* *T* +1*c₁c₂x* *T* 1 *;xs*2is a positive measure whose mass is 1 *c₁c₂*, for *i* = 1*;*2. We deduce that

*R* *T* *R* *T* *x* 1 *s;s*+1 *x*2

|s;s +1 TV|||
|---|---|---|
|T|T|T|
|x s;s +1|x ;xs TV|x ;xs TV|

*k*1*R c₁c₂* 1 2 *k* + *kx*2*Rs;s* *T* +1*c₁c₂*1 2*k* 2(1 *c₁c₂*)*:*

Let1*;*2be two mutually singular probability measures on *E* and any *f* 0, we have ZZ *R* *T T* *R* *T T* *d* (*x;y*)

|R|R d|
|---|---|
|2 s;s +1 TV E|y s;s +1 TV 1 1 2 TV|

1 *s;s*+1 *x s;s*+1 2 2 2(1 *c₁c₂*) = (1 *c₁c₂*)*k k :*

Now if1and2are any two dierent probability measures (not neces- sarily mutually singular), one can apply the previous result to the mutually <u>(1 2)+(1 2)</u> singular probability measures

||||and||. Then|
|---|---|---|---|---|---|
|||(|) (E)|()|(E)|
|1|+ T|1|2|||
|1 2|s;s+1|1|2|TV||
||||1|2 +|1 2|
||||1 2|+|1 2|
|1|2||1|2 +|1|
||||1 2|||
|1 2|s;s T +1|2|s;s T +1 TV|1 2 +|1|
|1|+ 1 1 s;s T +1|2 2 s;s T +1 TV|1 2|1|2 TV|

(1 2)+(*E*) (1 2) (*E*)

<u>(2) ()</u>*T*
*R Rs;s*+1 ()+(*E*) () (*E*)

<u>() ()</u> (1 *c₁c₂*) *:* () (*E*) () (*E*) *TV*

Since (*E*) = (*E*) = 1, we have () (*E*) = (2) (*E*). So multiplying the last inequality by ()+(*E*), we deduce that

#### k()+R (1) R k

(1 *c₁c₂*)*k*() (2) *kTV:*

#### Since (2) () =, we obtain

*k R R k* (1 *c₁c₂*)*k k :*

Using the semi-group property of (*Rs;t* *T* ) *s;t*, we deduce that, for any *x;y 2 E*,

*kxR₀* *T;T* *y* *R₀* *T;T* *kTV*= *kxR₀* *T;T* 1 *RT* *T* 1*;T yR₀* *T;T* 1 *RT* *T* 1*;TkTV* (1 *c₁c₂*) *kxR₀* *T;T* 1 *yR₀* *T;T* 1 *kTV* *bT c* *:::* 2 (1 *c₁c₂*) *:*

By denition of *R₀* *T;T*, this inequality immediately leads to (5.2).

*Step 3: exponential contraction for general initial distributions* We prove now that inequality (5.2) extends to any pair of initial probability measures1*;*2on *E*, that is, for all *T* 0,

*k*P1(*XT 2j T <@*) P2(*XT 2j T <@*)*k* *TV* 2(1 *c₁c₂*) *bT c* *:* (5.3)

Let1be a probability measure on *E* and *x 2 E*. We have

*k*P1(*XT 2j T <@*) P*x*(*XT 2j T <@*)*kTV* 1 = *k*P1(*XT 2*) P1(*T <@*)P*x*(*XT 2j T <@*)*kTV* P1(*T <@*) Z 1 *k*P*y*(*XT 2*) P*y*(*T <@*)P*x*(*XT 2j T <@*)*kTVd₁*(*y*) P1(*T <@*)*y2E* Z 1 P*y*(*T <@*)*k*P*y*(*XT 2j T <@*) P*x*(*XT 2j T <@*)*kTVd₁*(*y*) P1(*T <@*)*y2E* Z 1*bT c* P*y*(*T <@*)2(1 *c₁c₂*) *d₁*(*y*) P1(*T <@*)*y2E*

2(1 *c₁c₂*) *bT c* *:*

The same computation, replacing*x*by any probability measure, leads to (5.3).

*Step 4: existence and uniqueness of a quasi-stationary distribution for X.* Let us rst prove the uniqueness of the quasi-stationary distribution. If1 and2are two quasi-stationary distributions, then we have P*i*(*Xt2jt <* *@*) =*i*for *i* = 1*;*2 and any *t* 0. Thus, we deduce from inequality (5.3) that *k*1 2*kTV*2(1 *c₁c₂*) *btc* *; 8t* 0*;*

which yields1=2. Let us now prove the existence of a QSD. By [28, Proposition 1], this is equivalent to prove the existence of a quasi-limiting distribution for *X*. So we only need to prove that P*x*(*Xt2jt <@*) converges when *t* goes to innity, for some *x 2 E*. We have, for all *s;t* 0 and *x 2 E*,

*R* *s* *P* *xPt*+*s xPtPs x* 0*;s t* P*x*(*Xt*+*s2j t* + *s <@*) = = = *s* *xPt*+*s*1*E xPtPs*1*E xR₀;sPt*1*E* = P*xR* 0 *s;s* (*Xt2j t <@*)*;* (5.4)

*s;s* <u>Psf (x)</u> where we use the identity *R₀ f* (*x*) = *Ps*1 (*x*) for the third equality. Hence *E*

*k*P*x*(*Xt2jt <@*) P*x*(*Xt*+*s2jt* + *s <@*)*kTV* = *k*P*x*(*Xt2jt <@*) P*xR* 0 *s;s*(*Xt2jt <@*)*kTV* *btc* 2 (1 *c₁c₂*)*!* 0*:* *s;t!*+*1*

In particular the sequence (P*x*(*Xt2j t <@*))*t* 0is a Cauchy sequence for the total variation norm. The space of probability measures on *E* equipped with the total variation norm is complete, so P*x*(*Xt2j t <@*) converges when *t* goes to innity to some probability measure on *E*. Finally Equation (2.3) follows from (5.3) with1= and2=. Therefore we have proved (iv) and the last statement of Theorem 2.1 con- cerning existence and uniqueness of a quasi-stationary distribution and the explicit expression for *C* and.

#### 5.2 (vi) implies (iii)

Assume that (2.2) holds with some probability measure on *E*. Let us dene

*"*(*t*) = sup*k*P*x*(*Xt2j t <@*) *k* *TV* *:* *x2E*

*Step 1: "*( ) *is non-increasing and is a quasi-stationary distribution* For all *s;t* 0, *x 2 E* and *A 2E*,

*j*P*x*(*Xt*+*s2 A j t* + *s <@*) (*A*)

<u>Exf1t<</u> <u>@</u> <u>PXt(s <@) [PXt(Xs2 A j s <@) (A)]g</u> = P*x*(*t* + *s <@*) <u>Exf1t<</u> <u>@</u> <u>PXt(s <@) jPXt(Xs2 A j s <@) (A)jg</u> P*x*(*t* + *s <@*) *"*(*s*)*:*

Taking the supremum over *x* and *A*, we deduce that the function *"*( ) is non-increasing. By (2.2), this implies that *"*(*t*) goes to 0 when *t !* +*1*. By Step 4 above, is a quasi-stationary distribution and there exists0*>* 0 such P (*t <@*) = *e*0 *t*.

*Step 2: proof of (A*2 *00* *) for* = We dene, for all *s* 0,

<u>supx2EPx(s <@)</u> 0 *s* *A*(*s*) = = *e* sup P*x*(*s <@*)*:* P (*s <@*)*:x2E*

Our goal is to prove that *A* is bounded. The Markov property implies, for *s t*,

P*x*(*t <@*) = P*x*(*s <@*) E (P*Xs*(*t s <@*) *j s <@*) *:*

By (2.2), the total variation distance between and *Lx*(*Xsj s <@*) is smaller than *"*(*s*), so

P*x*(*t <@*) P*x*(*s <@*) P (*t s <@*) + *"*(*s*) sup P*y*(*t s <@*) *:* *y2E* For *s t*, we thus have

*A*(*t*) *A*(*s*) (1 + *"*(*s*)*A*(*t s*))*:* (5.5)

The next lemma proves that

P (*t <@*) = *e* 0 *t* *c₂*() sup P*x*(*t <@*) (5.6) *x2E* for the constant *c₂*() = 1*=*sup*s>*0*A*(*s*) and concludes Step 2.

Lemma 5.1. *A function A* : R+*7!* R+*satisfying* (5.5) *for all s t is* *bounded.*

*Proof.* We introduce the non-decreasing function (*t*) = sup₀*s tAs:* It follows from (5.5) that, for all *s u t*,

*A*(*u*) (*s*) (1 + *"*(*s*) (*t s*))*:*

Since this inequality holds also for *u s*, we obtain for all *s t*,

(*t*) (*s*) (1 + *"*(*s*) (*t s*))*:* (5.7)
By induction, for all *N* 1 and *s* 0, *N* Y1 (*Ns*) (*s*) (1 + *"*(*ks*) (*s*)) *k*=1 *N* X1 !

(*s*) exp (*s*) *"*(*ks*)
*k*=1 X *1* !

(*s*) exp (*s*) *"*(*ks*)*;* (5.8)
*k*=1

P *1* where *k*=1 *"*(*ks*) *< 1* by (2.2). Since is non-decreasing, it is bounded.

*Remark* 6*.* Note that, under Assumption (v), *"*(*t*) *Ce* *t*. Using the fact that (*s*) *e*0 *s*, we deduce from (5.8) that, for all *s >* 0,

<u>Ce</u>

(0)*s*
*A*(*Ns*) exp0*s* + *s* *:* 1 *e*

#### This justies (2.5) in Remark 1.

*Step 3: proof of (A*2 *00* *)* Applying Step 3 of Section 5.1 with1= and*x*=, we easily obtain

*"*(*t*) = sup *k*P (*Xt2j t <@*) *k* *TV* *:* *2M*1(*E*)

Let be a probability measure on *E*. For any *s* 0, let us dene*s*( ) = P (*Xs2j s <@*). We have *kskTV"*(*s*) and so

P*s*(*t s <@*) P (*t s <@*) *"*(*s*) sup P*x*(*t s <@*) *x2E*

0 (*t s*)<u>"(s)</u>0(*t s*) *e e* *c₂*()

by (5.6). Since *"*(*s*) decreases to 0, there exists *s₀* such that *"*(*s₀*)*=c₂*() = 1*=*2. Using the Markov property, we deduce that, for any *t s₀*,

P (*t <@*) = P*s* 0 (*t s₀ <@*)P (*s₀ <@*)

<u>e</u>0 (*t s*0) P (*s₀ <@*)*:* 2 Therefore, by (5.6), we have proved that

P (*t <@*) *c₂*() sup P*x*(*t <@*) *x2E* for <u>1</u> 0 *s* 0 *c₂*() = *c₂*()*e* P (*s₀ <@*) *>* 0*:* 2

*Step 4: construction of the measure in (A1)* We dene the measure as the inmum of the family of measures (*xR₀* 2 *;t*2*t*)*x2E*, as dened in the next lemma, for a xed *t* such that *c₂*() 2*"*(*t*). To prove (*A*1) for *t₀* = 2*t*, we only need to check that is a positive measure.

Lemma 5.2. *Let* (*x*)*x2Fbe a family of positive measures on E indexed by* *an arbitrary set F. For all A 2E, we dene* ( *n* ) X

(*A*) = inf*xi*(*Bi*) *j n* 1*; x₁;:::;xn2 F; B₁;:::;Bn2E partition of A :*
*i*=1

*Then is the largest non-negative measure on E such thatxfor all* *x 2 F and is called the inmum measure of* (*x*)*x2F.*

*Proof of Lemma 5.2.* Clearly (*A*) 0 for all *A 2E* and (*;*) = 0. Let us prove the-additivity. Consider disjoints measurable sets *A₁;A₂;:::* and dene *A* = *[k k n*

|A. Let B₁;:::;B|be a measurable partition of A. Then||
|---|---|---|
|n|1 n|1|
|i=1 x|i k=1 i=1 x|k k=1|
|k=1|k||

X X X X *i*

(*B*) =*i*(*Bi\ A*) (*Ak*)*:*
P *1* Hence (*A*) (*A*). Fix *K* 1 and *>* 0. For all *k 2 f*1*;:::;Kg*, let (*Bik*)*i2f*1*;:::;n* *k* *g*be a partition of *Ai*and (*x* *k*

*i*)*i2f*1*;:::;nkg*be such that
X *nk* (*Ak*) *x* *k* (*Bik*) *k* *:* *i*2 *i*=1

Then

X *K*X*K*X*nk*[*K* !!

|(A|)||A|
|---|---|---|---|
|||x|k|
|k=1|k=1|i=1|k=1|

*kk* (*Bik*)*k k:* *i*2

Since, for any *x₀ 2 F*,

[ *K*[*K* !!

(*A*) *Ak*+*x*0*A n Ak;* *k*=1 *k*=1
choosing *K* large enough, (*A*) *[* *K* *k*=1 *Ak*+. Combining this with the previous inequality, we obtain

X *1*

(*A*) (*Ak*) (*A*) 2*:* *k*=1
This concludes the proof that is a non-negative measure.

Let us now prove that is the largest non-negative measure on *E* such that*x*for all *x 2 F*. Let ^ be another measure such that ^*x*. Then, for all *A 2E* and *B₁;:::;Bn*a measurable partition of *A* and *x₁;:::;xn2 F*,

X *n*X*n* ^(*A*) = ^(*Bi*)*xi*(*Bi*)*:* *i*=1 *i*=1

Taking the inmum over (*Bi*) and (*xi*) implies that ^.

Let us now prove that is a positive measure. By (5.4), for any *x 2 E*, *t* 0 and *A E* measurable,

*R²* *t*

(*A*) = P *t;t* (*X 2 Ajt <* )
*x* 0*;*2*t xR* 0 *t @* R *t* R <u>E</u> <u>Py(Xt2 A)xR₀;t(dy)</u> = *t* *:* *E* P*y*(*t <@*)*xR₀;t*(*dy*)

By Step 2, we have Z *R²* *t*

(*A*) *c* ()*e*
0 *t* P (*X 2 A*) *R* *t* (*dy*)*:* *x* 0*;*2*t* 2 *y t x* 0*;t* *E*

We set*t;x* + = (*xR₀* *t;t* ) +. Using the inequality (between measures) *R* *t* +, *x* 0*;t t;x* Z *R²* *t*

(*A*) *c* () (*A*) *c* ()*e*
0 *t* P (*X 2 A j t <* )P (*t <* ) + (*dy*)*:* *x* 0*;*2*t* 2 2 *y t @ y @ t;x* *E*

Since*t;x* + is a positive measure, Step 2 implies again Z *R²* *t*

(*A*) *c* () (*A*) P (*X 2 A j t <* )
+ (*dy*) *x* 0*;*2*t* 2 *y t @ t;x* Z *E*

= *c₂*() (*A*)*yR₀* *t;t*

(*A*)*t;x* + (*dy*)
*E* Z *c₂*()*t;x* +

(*E*) (*A*)*yR₀*
*t;t*

(*A*) (*A*)*t;x*
+ (*dy*) Z *E*

(*c₂*() *"*(*t*)) (*A*)*yR₀* *t;t*

(*A*) (*A*)*t;x*
+ (*dy*)*;* *E* +

where the inequality*t;x* +

(*E*) *"*(*t*) follows from (2.2). Moreover*t;x*
+ = (*xR₀* *t;t* ) +, therefore Z *R²* *t*

(*A*) (*c* () *"*(*t*)) (*A*) *R*
*t*

(*A*) (*A*) (*dy*)*:*
*x* 0*;*2*t* 2 *y* 0*;t* + *E*

Hence, for all *B₁;:::;Bn*a measurable partition of *E* and all *x₁;:::;xn2 E*,

X *n*Z X*n* *R² t*(*B*) (*c* () *"*(*t*)) (*E*) *R* *t*

(*B*) (*B*) (*dy*)*:*
*x* *i* 0*;*2*t i* 2 *y* 0*;t i i* + *i*=1 *E i* =1

Now X *n* *R* *t*

(*B*) (*B*) *R*
*t*

(*B*) (*B*) *"*(*t*)*:*
*y* 0*;t i i* + *y* 0*;t i i* *TV* *i*=1

Therefore (*E*) *c₂*() 2*"*(*t*) *>* 0. This concludes the proof of Theorem 2.1.

#### 5.3 Proof of Corollary 2.2

Assume that the hypotheses of Theorem 2.1 are satised and let1*;*2be two probability measures and *t* 0. Without loss of generality, we assume that P1(*t <@*) P2(*t <@*) and prove that

<u>(1 c₁c₂)</u> *bt=t*0*c* *k*P1(*Xt2j t <@*) P2(*Xt2j t <@*)*k k*1 2*kTV:* *c₂*(1)

#### Using the relation

|(|) )P|+ (|) P|
|---|---|---|---|
|1 1|2 +|1|2 + t|
|1|1 2|2|2 1|

1 *Pt*= (*t;*

the similar one for2*Pt*and ()+= ()+, we can write

<u>1</u> <u>Pt 2Pt</u> =1*Pt* 2*Pt;* (5.9) 1 *Pt*1*E* 2*Pt*1*E*

where1and2are the positive measures dened by

(1 2)+ 1= 1 *Pt*1*E*

and

(2 1)+1 1 2= + (1(1 2)+) *:* 2 *Pt*1*E* 2*Pt*1*E* 1*Pt*1*E*

We immediately deduce from(5.9), that1*Pt*1*E*=2*Pt*1*E*, so that

1 <u>2</u> *k*1*Pt* 2*PtkTV*=1*Pt*1*EPtPt* 1 *Pt*1*E* 2*Pt*1*E TV* 2(1 *c₁c₂*) *bt=t*0*c* 1 *Pt*1*E:*

Since

<u>(1 2)+Pt1E</u> 1*Pt*1*E*= 1*Pt*1*E* <u>sup2M (E)Pt1E k1 2kTV</u> <u>1</u> (1 2)+(*E*) 1*Pt*1*E*2*c₂*(1)

by denition of *c₂*(1), the proof of Corollary 2.2 is complete.

#### 5.4 Proof of Proposition 2.3

*Step 1: Existence of.* For all *x 2 E* and *t* 0, we set

<u>Px(t <@)</u>*t* 0 *t*(*x*) = = *e* P*x*(*t <@*)*:* P (*t <@*)

#### By the Markov property

0(*t*+*s*) *t*+*s*(*x*) = *e* E*x*(1*t<@*P*Xt*(*s <@*)) =*t*(*x*)E*x*(*s*(*Xt*) *j t <@*) *:* R *00* By (A2), (*y*) (*dy*) is uniformly bounded by 1*=c₂*() in *s* and in *2* *E s* *M₁*(*E*). Therefore, by (2.1),

<u>C</u>*t* *j*E*x*(*s*(*Xt*) *j t <@*) (*s*)*j e :* *c₂*()

#### Since, (s) = 1, we obtain

<u>C</u>*t* sup*jt*+*s*(*x*)*t*(*x*)*j e :* 2 *x2Ec₂*()

That implies that (*t*)*t* 0is a Cauchy family for the uniform norm and hence converges uniformly to a bounded limit. By Lebesgue’s theorem, () = 1. It only remains to prove that (*x*) *>* 0 for all *x 2 E*. This is an immediate *00* consequence of (A2).

*Step 2: Eigenfunction of the innitesimal generator.* We prove now that belongs to the domain of the innitesimal generator *L* of the semi-group (*Pt*)*t* 0and that

#### L =0: (5.10)

For any *h >* 0, we have by the dominated convergence theorem and Step 1,

<u>Ex(PX</u> <u>h</u> <u>(t <@))</u> *Ph*(*x*) = E*x*( (*Xh*)) = lim *:* *t!1* P (*t <@*)

We have P (*t <@*) = *e*0 *h* P (*t* +*h <@*). Hence, by the Markov property,

0 *h*<u>Px(t + h <@)</u> *Ph*(*x*) = lim *e* *t!1* P (*t* + *h <@*)

= *e* 0 *h*

(*x*)*:*
Since is uniformly bounded, it is immediate that

<u>Ph</u> *kk1* *!*0*:* *h h!*0

By denition of the innitesimal generator, this implies that belongs to the domain of *L* and that (5.10) holds.

#### 5.5 Proof of Corollary 2.4

Since *Lf* = *f*, we have E*x*(*f* (*Xt*)) = *Ptf* (*x*) = *e* *t* *f* (*x*). When *f* (*@*) *6*= 0, taking *x* = *@*, we see that = 0 and, taking *x 6*= *@*, the left hand side converges to *f* (*@*) and thus *f* is constant. So let us assume that *f* (*@*) = 0. By property (v),

<u>Ptf (x)</u>

(*f*)*!* 0
*Pt*1*E*(*x*) *t!*+*1*

uniformly in *x 2 E* and exponentially fast. Assume rst that (*f*) *6*= 0, then by Proposition 2.3,

<u>e</u> ( +0)*t* <u>f (x)</u> *!* (*f*)*; 8x 2 E:*

(*x*) *t!*+*1*
We deduce that =0and *f* (*x*) = (*f*) (*x*) for all *x 2 E [f@g*. Assume nally that (*f*) = 0, then, using (2.4) to give a lower bound for 1*=Pt*1*E*(*x*), we deduce that

( + +0)*t*<u>e</u> *t* <u>Ptf (x)</u> *c₂*()*e f* (*x*)*; 8x 2 E;* *Pt*1*E*(*x*)

where the right hand side is bounded by property (v) of Theorem 2.1. Thus + +00.

### 6 Q-process: proofs of the results of Section 3

We rst prove Theorem 3.1 in Subsection 6.1 and then Theorem 3.2 in Subsection 6.2.

#### 6.1 Proof of Theorem 3.1

*Step 1: existence of the Q-process* Q*xand expression of its transition kernel.* We introduce*t*= 1*t<* *@* and dene the probability measure

*;x* <u>t</u> *Qt*= P*x;* E*x*(*t*)

*;x* so that the *Q*-process exists if and only if *Qt*admits a proper limit when *t !1*. We have by the Markov property

<u>Ex(tjFs) 1s<</u> <u>@</u> <u>PXs(t s <@)</u> = *:* E*x*(*t*) P*x*(*t <@*)

By Proposition 2.3, this is uniformly bounded and converges almost surely to

0 *s*<u>(Xs)</u> *Ms*:= 1*s<* *@* *e :*

(*x*)
By the dominated convergence Theorem, we obtain that

#### Ex(Ms) = 1:

By the penalisation’s theorem of Roynette, Vallois and Yor [32, Theo- rem 2.1], these two conditions imply that *M* is a martingale under P*x*and *;x* that *Qt*(*s*) converges to E*x*(*Ms*1*s*) for all*s2Fs*when *t !1*. This means that Q*x*is well dened and

<u>dQx</u> = *Ms:* *d*P*x F* *s*

In particular, the transition kernel of the *Q*-process is given by

0 *t*<u>(y)</u> *p*~(*x*;*t;dy*) = *e p*(*x*;*t;dy*)*:*

(*x*)
Let us now prove that (Q*x*)*x2E*denes a Markov process, that is

EQ*x*(*f* (*Xt*) *jFs*) = EQ*x*(*f* (*Xt*) *j Xs*)*;*

for all *s < t* and all *f 2B*(*E*). One easily checks from the denition of the conditional expectation that

*Ms*EQ*x*(*f* (*Xt*) *jFs*) = E*x*(*Mtf* (*Xt*) *jFs*)

By denition of *Mt*and by the Markov property of P*x*, we deduce that

*Ms*EQ*x*(*f* (*Xt*) *jFs*) = E*x*(*Mtf* (*Xt*) *j Xs*)*:*

Since E*x*(*Mtf* (*Xt*) *j Xs*) = *Ms*EQ*x*(*f* (*Xt*) *j Xs*), this implies the Markov property for the *Q*-process. The same proof gives the strong Markov prop- erty of *X* under (Q*x*)*x2E*provided that *X* is strong Markov under (P*x*)*x2E*. This concludes parts *i*) and *ii*) of Theorem 3.1.

*Step 2: exponential ergodicity of the Q-process.* Let us rst check that is invariant for *X* under Q. By (2.6) and (3.1), we have for all *t* 0 and *’ 2B*(*E*)

( *P*~*t’*) = *e* 0 *t* (*Pt*(*’*)) = (*’*)*:*

Since is bounded, is well dened and is an invariant distribution for *X* under Q. By (5.1) and the semi-group property of (*Rs;t* *T* ) *s;t*, we have for all1*;*2*2* *M₁*(*E*) and all *t T*

*R* *T* *R* *T* (1 *c c*) *bt=t*0*c* *k k :* 1 0*;t* 2 0*;t* *TV* 1 2 1 2 *TV*

By denition of *R₀* *T;t* and by dominated convergence when *T !1*, we obtain

*k*Q1(*Xt2*) Q2(*Xt2*))*kTV*(1 *c₁c₂*) *bt=t*0*c* *k*1 2*kTV:*

Taking2=, this implies that *X* is exponentially ergodic under Q with unique invariant distribution.

#### 6.2 Proof of Theorem 3.2

*Step 1: computation of L*~ *w* *and a rst inclusion in* (3.2)*.* Let us rst show that ¤ *w* « ~*w w* <u>L (f)</u> *D*(*L*) *f 2B*(*E*)*; f 2D*(*L*) and is bounded *:*

Let *f* belong to the set in the r.h.s. of the last equation. We have

*P* ~ *hf f e* 0 *h* *Ph*(*f*) *f e*0 *h* 1 = + *f :* (6.1) *h h h*

<u>P</u> <u>~</u> <u>h</u> <u>f f</u>~*w* So, obviously, *h* converges pointwise to *L f*. By [19, I.1.15.C], Z *t* *Pt*(*f*) *f* = *PsL* *w*

(*f*)*ds:*
0

Since *jL* *w*

(*f*)*j C* for some constant *C >* 0 and *Ps*= *e*0
*s*, we obtain

<u>e</u>0 *t* <u>1</u> *jPt*(*f*) *fj C :* 0

Therefore the r.h.s. of (6.1) is uniformly bounded. Finally, *L*~ *w* *f* is the <u>P</u> <u>~</u> <u>h</u> <u>f f</u>

b.p.{limit of
*h*. It only remains to check that b.p.-lim*P*~*hL*~ *w* *f* = *L*~ *w*

*f*. Since *L*~
*w* *f* is bounded, we only have to prove the pointwise convergence. We have

<u>L</u> *w*

<u>(f) e</u>0
*h* *P* ~ *hL* ~*wf* = 0 *P* ~ *hf* + *P* ~ *h*=0*P* ~ *hf* + *PhL* *w*

(*f*)
where the last equality comes from (3.1). Since *f 2D*(*L* *w* ), the pointwise convergence is clear. *Step 2: the second inclusion in* (3.2)*.* Let *f 2D*(*L*~ *w* ). We have b.p.{convergence in (6.1) and, since and *f* are <u>Ph(f) f</u> bounded, *h*

b.p.{converges to some limit *g 2B*(*E [f@g*) (recall that
by convention *f* (*@*) = 0) such that

*g* = *L*~ *w* *f*0*f:*

Let us check that b.p.-lim*Phg* = *g*. Since *g* is bounded, we only have to prove the pointwise convergence. We have

*Phg* = *Ph*( *L*~ *w*

*f*)0*Ph*(*f*) = *e*
0 *h* *P* ~ *hL* ~*wf* 0 *Ph*(*f*)*;*

by (3.1). Since *f 2D*(*L*~ *w* ), the rst term converges pointwise *L*~ *w*

*f*. The
second term converges to0*f* since we have proved the b.p.{convergence <u>Ph(f) f</u> of *h*. We deduce that

b.p.- lim *Ph*(*g*) = *L*~
*w* *f*0*f* = *g:* *h!*0

Thus *f 2D*(*L* *w* ) and *L* *w*

(*f*) = *L*~ *w*
*f*0*f*, so that *jL* *w*

(*f*)*j C* for
some constant *C >* 0. *Step 3: characterization of* (*P*~*t*) *by L*~ *w* We assume that *E* is a topological space and that *E* is the Borel-eld. By [19, Thm II.2.3], the result follows if (*P*~*t*) is stochastically continuous, *i.e.*, for all open set *U E* and all *x 2 U*,

*P* ~ *h*1*U*(*x*)*!* 1*:* *h!*0

By (3.1), we have

<u>e</u>0 *t* <u>e</u>0 *t* <u>k k₁</u> *P* ~ *t* 1*Uc* (*x*) = *Pt*( 1*Uc*)(*x*) *Pt*(1*Uc*)(*x*)*:*

(*x*) (*x*)
The results follows from the assumption (3.3).

Acknowledgements: We are grateful to the anonymous referee for con- structive comments and suggestions.

### References

[1]K. B. Athreya and P. E. Ney. *Branching processes*. Springer-Verlag, New York, 1972. Die Grundlehren der mathematischen Wissenschaften, Band 196.

[2]F. Bachoc, A. Bachouch, and L. Len^otre. Hasting-Metropolis algorithm on Markov chains for small-probability estimation. Preprint, 2014.

[3]A. N. Borodin and P. Salminen. *Handbook of Brownian motion|facts* *and formulae*. Probability and its Applications. Birkhauser Verlag, Basel, second edition, 2002.

[4]P. Cattiaux, P. Collet, A. Lambert, S. Martnez, S. Meleard, and

J. San Martn. Quasi-stationary distributions and diusion models in population dynamics. *Ann. Probab.*, 37(5):1926{1969, 2009.
[5]P. Cattiaux and S. Meleard. Competitive or weak cooperative stochastic lotka-volterra systems conditioned to non-extinction. *J. Math. Biology*, 60(6):797{829, 2010.

[6]J. A. Cavender. Quasi-stationary distributions of birth-and-death pro- cesses. *Adv. Appl. Probab.*, 10(3):570{586, 1978.

[7]N. Champagnat and S. Meleard. Invasion and adaptive evolution for individual-based spatially structured populations. *J. Math. Biol.*, 55(2):147{188, 2007.

[8]N. Champagnat and D. Villemonais. Exponential convergence to quasi- stationary distribution for one-dimensional and multi-dimensional dif- fusions. In progress, 2014.

[9]B. Cloez and M.-N. Thai. Quantitative results for the Fleming-Viot particle system in discrete space. *ArXiv e-prints*, Dec. 2013.

[10]P. Collet, S. Martinez, S. Meleard, and J. San Martin. Quasi-stationary distributions for structured birth and death processes with mutations. *Probability Theory and Related Fields*, 151:191{231, 2011.

[11]P. Collet, S. Martnez, and J. San Martn. *Quasi-stationary distribu-* *tions*. Probability and its Applications (New York). Springer, Heidel- berg, 2013. Markov chains, diusions and dynamical systems.

[12]J. N. Darroch and E. Seneta. On quasi-stationary distributions in ab- sorbing discrete-time nite Markov chains. *J. Appl. Probability*, 2:88{ 100, 1965.

[13]J. N. Darroch and E. Seneta. On quasi-stationary distributions in absorbing continuous-time nite Markov chains. *J. Appl. Probability*, 4:192{196, 1967.

[14]R. Dautray and J.-L. Lions. *Mathematical analysis and numerical* *methods for science and technology. Vol. 6*. Springer-Verlag, Berlin,

1993. Evolution problems. II, With the collaboration of Claude Bardos, Michel Cessenat, Alain Kavenoky, Patrick Lascaux, Bertrand Mercier, Olivier Pironneau, Bruno Scheurer and Remi Sentis, Translated from the French by Alan Craig.
[15]P. Del Moral. *Mean eld simulation for Monte Carlo integration*, vol- ume 126 of *Monographs on Statistics and Applied Probability*. CRC Press, Boca Raton, FL, 2013.

[16]P. Del Moral and A. Doucet. Particle motions in absorbing medium with hard and soft obstacles. *Stochastic Analysis and Applications*, 22(5):1175{1204, 2004.

[17]P. Del Moral and A. Guionnet. On the stability of interacting pro- cesses with applications to ltering and genetic algorithms. *Annales de* *l’Institut Henri Poincare*, 37(2):155{194, 2001.

[18]P. Del Moral and L. Miclo. Branching and interacting particle systems approximations of feynman-kac formulae with applications to non-linear ltering. *Seminaire de Probabilites XXXIV, Lecture Notes in Mathe-* *matics, Springer*, 1729:1{145, 2000.

[19]E. B. Dynkin. *Markov processes. Vols. I, II*, volume 122 of *Trans-* *lated with the authorization and assistance of the author by J. Fabius,*

*V. Greenberg, A. Maitra, G. Majone. Die Grundlehren der Mathema-* *tischen Wissenschaften, Bande 121*. Academic Press Inc., Publishers, New York, 1965.
[20]S. N. Ethier and T. G. Kurtz. *Markov processes*. Wiley Series in Probability and Mathematical Statistics: Probability and Mathemati- cal Statistics. John Wiley & Sons Inc., New York, 1986. Characteriza- tion and convergence.

[21]P. A. Ferrari, H. Kesten, S. Martinez, and P. Picco. Existence of quasi- stationary distributions. A renewal dynamical approach. *Ann. Probab.*, 23(2):501{521, 1995.

[22]P. Good. The limiting behavior of transient birth and death processes conditioned on survival. *J. Austral. Math. Soc.*, 8:716{722, 1968.

[23]S. Karlin and J. L. McGregor. The dierential equations of birth-and- death processes, and the Stieltjes moment problem. *Trans. Amer. Math.* *Soc.*, 85:489{546, 1957.

[24]R. Knobloch and L. Partzsch. Uniform conditional ergodicity and in- trinsic ultracontractivity. *Potential Analysis*, 33:107{136, 2010.

[25]M. Ledoux. *The concentration of measure phenomenon*, volume 89 of *Mathematical Surveys and Monographs*. American Mathematical Soci- ety, Providence, RI, 2001.

[26]J. Littin C. Uniqueness of quasistationary distributions and discrete spectra when *1* is an entrance boundary and 0 is singular. *J. Appl.* *Probab.*, 49(3):719{730, 2012.

[27]S. Martinez, J. San Martin, and D. Villemonais. Existence and unique- ness of a quasi-stationary distribution for Markov processes with fast return from innity. *J. Appl. Probab.*, 2013. to appear.

[28]S. Meleard and D. Villemonais. Quasi-stationary distributions and pop- ulation processes. *Probability Surveys*, 2012. To appear.

[29]S. Meyn and R. Tweedie. *Markov chains and stochastic stability*. Cam- bridge University Press New York, NY, USA, 2009.

[30]R. G. Pinsky. On the convergence of diusion processes conditioned to remain in a bounded region for large time to limiting positive recurrent diusion processes. *Ann. Probab.*, 13(2):363{378, 1985.

[31]L. C. G. Rogers and D. Williams. *Diusions, Markov processes, and* *martingales. Vol. 1*. Cambridge Mathematical Library. Cambridge Uni- versity Press, Cambridge, 2000. Foundations, Reprint of the second (1994) edition.

[32]B. Roynette, P. Vallois, and M. Yor. Some penalisations of the Wiener measure. *Jpn. J. Math.*, 1(1):263{290, 2006.

[33]E. Seneta and D. Vere-Jones. On quasi-stationary distributions in discrete-time Markov chains with a denumerable innity of states. *J.* *Appl. Probab.*, 3:403{434, 1966.

[34]E. A. van Doorn. Quasi-stationary distributions and convergence to quasi-stationarity of birth-death processes. *Adv. in Appl. Probab.*, 23(4):683{700, 1991.

[35]E. A. van Doorn. Conditions for the existence of quasi-stationary dis- tributions for birth-death processes with killing. *Stochastic Process.* *Appl.*, 122(6):2400{2410, 2012.

[36]E. A. van Doorn and P. K. Pollett. Quasi-stationary distributions for discrete-state models. *European J. Oper. Res.*, 230(1):1{14, 2013.

[37]D. Villemonais. General approximation method for the distribution of markov processes conditioned not to be killed. *ESAIM: Probability and* *Statistics*, eFirst, 2 2014.

[38]A. M. Yaglom. Certain limit theorems of the theory of branching ran- dom processes. *Doklady Akad. Nauk SSSR (N.S.)*, 56:795{798, 1947.

[39]A. Zoia, E. Dumonteil, and A. Mazzolo. Collision densities and mean residence times for *d*-dimensional exponential ights. *Phys. Rev. E*, 83:041137, Apr 2011.
