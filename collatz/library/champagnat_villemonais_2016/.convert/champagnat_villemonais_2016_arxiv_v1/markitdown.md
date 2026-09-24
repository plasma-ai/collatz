4
1
0
2

r
p
A
4

]

R
P
.
h
t
a
m

[

1
v
9
4
3
1
.
4
0
4
1
:
v
i
X
r
a

Exponential convergence to quasi-stationary
distribution and Q-process

Nicolas Champagnat1,2, Denis Villemonais1,2

December 3, 2024

Abstract

For general, almost surely absorbed Markov processes, we obtain
necessary and suﬃcient conditions for exponential convergence to a
unique quasi-stationary distribution in the total variation norm. These
conditions also ensure the existence and exponential ergodicity of the
Q-process (the process conditioned to never be absorbed). We ap-
ply these results to one-dimensional birth and death processes with
catastrophes, multi-dimensional birth and death processes, inﬁnite-
dimensional population models with Brownian mutations and neutron
transport dynamics absorbed at the boundary of a bounded domain.

Keywords: process with absorption; quasi-stationary distribution; Q-process;
Dobrushin’s ergodicity coeﬃcient; uniform mixing property; birth and death
process; neutron transport process.

2010 Mathematics Subject Classiﬁcation. Primary: 60J25; 37A25; 60B10;
60F99. Secondary: 60J80; 60G10; 92D25.

1

Introduction

Let (Ω, (Ft)t≥0, (Xt)t≥0, (Pt)t≥0, (Px)x∈E∪{∂}) be a time homogeneous Markov
process with state space E ∪ {∂} [27, Deﬁnition III.1.1], where (E, E) is a
measurable space and ∂ (cid:54)∈ E. We recall that Px(X0 = x) = 1, Pt is the tran-
sition function of the process satisfying the usual measurability assumptions
and Chapman-Kolmogorov equation. The family (Pt)t≥0 deﬁnes a semi-
group of operators on the set B(E ∪ {∂}) of bounded Borel functions on

1Universit´e de Lorraine, IECN, Campus Scientiﬁque, B.P. 70239, Vandœuvre-l`es-Nancy

Cedex, F-54506, France

2Inria, TOSCA team, Villers-l`es-Nancy, F-54600, France.

E-mail: Nicolas.Champagnat@inria.fr, Denis.Villemonais@univ-lorraine.fr

1

E ∪ ∂ endowed with the uniform norm. We will also denote by p(x; t, dy) its
transition kernel, i.e. Ptf (x) = (cid:82)
E∪{∂} f (y)p(x; t, dy) for all f ∈ B(E ∪ {∂}).
For all probability measure µ on E ∪ {∂}, we will use the notation
(cid:90)

Pµ(·) :=

Px(·)µ(dx).

E∪{∂}
We shall denote by Ex (resp. Eµ) the expectation corresponding to Px (resp.
Pµ).

We consider a Markov processes absorbed at ∂. More precisely, we as-

sume that Xs = ∂ implies Xt = ∂ for all t ≥ s. This implies that

τ∂ := inf{t ≥ 0, Xt = ∂}

is a stopping time. We also assume that τ∂ < ∞ a.s. and for all t ≥ 0 and
x ∈ E, Px(t < τ∂) > 0.

Our ﬁrst goal is to prove that Assumption (A) below is a necessary and
suﬃcient criterion for the existence of a universal quasi-limiting distribution
α on E for the process (Xt, t ≥ 0), i.e. a probability measure α such that
for all probability measure µ on E and all A ∈ E,

lim
t→+∞

Pµ(Xt ∈ A | t < τ∂) = α(A).

(1.1)

In particular, α is also the unique quasi-stationary distribution [24], i.e. the
unique probability measure α such that Pα(Xt ∈ · | t < τ∂) = α(·) for all
t ≥ 0.

Assumption (A) There exists a probability measure ν on E such that

(A1) there exists t0, c1 > 0 such that for all x ∈ E,

Px(Xt0 ∈ · | t0 < τ∂) ≥ c1ν(·);

(A2) there exists c2 > 0 such that for all x ∈ E and t ≥ 0,

Pν(t < τ∂) ≥ c2Px(t < τ∂).

Theorem 1.1. Assumption (A) implies the existence of a probability mea-
sure α on E such that, for any initial distribution µ,

(cid:107)Pµ(Xt ∈ · | t < τ∂) − α(·)(cid:107)T V ≤ 2(1 − c1c2)(cid:98)t/t0(cid:99),
where (cid:98)·(cid:99) is the integer part function and (cid:107) · (cid:107)T V is the total variation norm.
Conversely, if there is uniform exponential convergence for the total vari-

(1.2)

ation norm in (1.1), then Assumption (A) holds true.

2

Stronger versions of this theorem and of the other results presented in

the introduction will be given in the next sections.

The quasi-stationary distribution describes the distribution of the pro-
cess on the event of non-absorption. It is well known (see [24]) that when
α is a quasi-stationary distribution, there exists λ0 > 0 such that, for all
t ≥ 0,

Pα(t < τ∂) = e−λ0t.

(1.3)

The following proposition characterizes the limiting behaviour of the ab-
sorption probability for other initial distributions.

Proposition 1.2. There exists a non-negative function η on E ∪ {∂}, pos-
itive on E and vanishing on ∂, such that

µ(η) = lim
t→∞

eλ0tPµ(t < τ∂),

where the convergence is uniform on the set of probability measures µ on E.

Our second goal is to study consequences of Assumption (A) on the
behavior of the process X conditioned to never be absorbed, usually referred
to as the Q-process (see [1] in discrete time and for example [5] in continuous
time).

Theorem 1.3. Assumption (A) implies that the family (Qx)x∈E of proba-
bility measures on Ω deﬁned by

Qx(A) = lim
t→+∞

Px(A | t < τ∂), ∀A ∈ Fs, ∀s ≥ 0,

is well deﬁned and the process (Ω, (Ft)t≥0, (Xt)t≥0, (Qx)x∈E) is an E-valued
homogeneous Markov process. In addition, this process admits the unique
invariant distribution

β(dx) =

η(x)α(dx)
E η(y)α(dy)

(cid:82)

and, for any x ∈ E,

(cid:107)Qx(Xt ∈ ·) − β(cid:107)T V ≤ 2(1 − c1c2)(cid:98)t/t0(cid:99).

The study of quasi-stationary distributions goes back to [34] for branch-
ing processes and [12, 29, 13] for Markov chains in ﬁnite or denumerable
state spaces, satisfying irreducibility assumptions. In these works, the exis-
tence and the convergence to a quasi-stationary distribution are proved using

3

spectral properties of the generator of the absorbed Markov process. This is
also the case for most further works. For example, a extensively developed
tool to study birth and death processes is based on orthogonal polynomials
techniques of [19], applied to quasi-stationary distributions in [18, 6, 30]. For
diﬀusion processes, we can refer to [26] and more recently [4, 5, 22], all based
on the spectral decomposition of the generator. Most of these works only
study one-dimensional processes, whose reversibility helps for the spectral
decomposition. Processes in higher dimensions were studied either assuming
self-adjoint generator in [5], or using abstract criteria from spectral theory
like in [26, 10] (the second one in inﬁnite dimension). Other formulations in
terms of abstract spectral theoretical criteria were also studied in [20]. The
reader can refer to [24, 11, 32] for introductory presentations of the topic.

Most of the previously cited works do not provide convergence results
nor estimates on the speed of convergence. The articles studying these
questions either assume abstract conditions which are very diﬃcult to check
in practice [29, 20], or prove exponential convergence for very weak norms [4,
5, 22].

More probabilistic methods were also developed. The older reference is
based on a renewal technique [17] and proves the existence and convergence
to a quasi-stationary distribution for discrete processes for which Assump-
tion (A1) is not satisﬁed. More recently, one-dimensional birth and death
processes with a unique quasi-stationary distribution have been shown to
satisfy (1.1) with uniform convergence in total variation [23]. Convergence
in total variation for discrete processes satisfying strong mixing conditions
was obtained in [9] using Fleming-Viot particle systems whose empirical
distribution approximates conditional distributions [33].

In this work, we obtain in Section 2 necessary and suﬃcient conditions
for exponential convergence to a universal quasi-stationary distribution for
general (virtually any) Markov processes (we state a stronger form of The-
orem 1.1). We also obtain spectral properties of the inﬁnitesimal generator
as a corollary of our main result. Our non-spectral approach and results
fundamentally diﬀer from all the previously cited references, except [23, 9]
which only focus on very speciﬁc cases. In Section 3, we show, using penal-
isation techniques [28], that the same conditions are suﬃcient to prove the
existence of the Q-process and its exponential ergodicity, uniformly in total
variation. This is the ﬁrst general result showing the link between quasi-
stationary distributions and Q-processes, since we actually prove that, for
general Markov processes, the uniform exponential convergence to a quasi-
stationary distribution implies the existence and ergodicity of the Q-process.

4

Section 4 is devoted to applications of the previous results to speciﬁc ex-
amples of processes. Our goal is not to obtain the most general criteria, but
to show how Assumption (A) can be checked in diﬀerent practical situations.
We ﬁrst obtain necessary and suﬃcient conditions for one-dimensional birth
and death processes with catastrophe in Section 4.1.1. We show next how
the method of the proof can be extended to treat several multi-dimensional
examples in Section 4.1.2. One of these examples is inﬁnite-dimensional
(as in [10]) and assumes Brownian mutations in a continuous type space.
Our last example is the neutron transport process in a bounded domain,
absorbed at the boundary (Section 4.2). This example belongs to the class
of piecewise-deterministic Markov processes, for which up to our knowledge
no results on quasi-stationary distributions are known.
In this case, the
absorption rate is unbounded, in the sense that the absorption time can-
not be stochastically dominated by an exponential random variable with
constant parameter. Other examples of Markov processes with unbounded
absorption rate can be studied thanks to Theorem 2.1. For example, the
study of diﬀusion processes on R+ absorbed at 0, or on Rd
+, absorbed at 0
or Rd
+)d is relevant for population dynamics (see for example [4, 5])
and is studied in [8]. More generally, the great diversity of applications of
the very similar probabilistic criterion for processes without absorption (see
all the works building on [25]) indicates the wide range of applications and
extensions of our criteria that can be expected.

+ \ (R∗

The paper ends with the proof of the main results of Section 2 and 3 in

Sections 5 and 6.

2 Existence and uniqueness of a quasi-stationary

distribution

2.1 Assumptions

We begin with some comments on Assumption (A).

When E is a Polish space, Assumption (A1) implies that Xt comes back
Indeed, there exists a
fast in compact sets from any initial conditions.
compact set K of E such that ν(K) > 0 and therefore, inf x∈E Px(τK∪{∂} <
t0) > 0, where τK∪{∂} is the ﬁrst hitting time of K ∪ {∂} by Xt. When
E = (0, +∞) or N and ∂ = 0, this is implied by the fact that the process X
comes down from inﬁnity [4] (see Section 4.1 for the discrete case).

Assumption (A2) means that the highest non-absorption probability
among all initial points in E has the same order of magnitude as the non-

5

absorption probability starting from distribution ν. Note also that (A2)
holds true when, for some A ∈ E such that ν(A) > 0 and some c(cid:48)

2 > 0,

inf
y∈A

Py (t < τ∂) ≥ c(cid:48)

2 sup
x∈E

Px (t < τ∂) .

We now introduce the apparently weaker assumption (A’) and the stronger

assumption (A”), proved to be equivalent in Theorem 2.1 below.

Assumption (A’) There exists a family of probability measures (νx1,x2)x1,x2∈E
on E such that,

(A1(cid:48)) there exists t0, c1 > 0 such that, for all x1, x2 ∈ E,

Pxi(Xt0 ∈ · | t0 < τ∂) ≥ c1νx1,x2(·) for i = 1, 2;

(A2(cid:48)) there exist a constant c2 > 0 such that for all x1, x2 ∈ E and t ≥ 0,

Pνx1,x2

(t < τ∂) ≥ c2 sup
x∈E

Px(t < τ∂).

Assumption (A”) Assumption (A1) is satisﬁed and

(A2(cid:48)(cid:48)) for any probability measure µ on E, the constant c2(µ) deﬁned by

c2(µ) :=

inf
t≥0, ρ∈M1(E)

Pµ(t < τ∂)
Pρ(t < τ∂)

is positive, where M1(E) is the set of probability measures on E.

2.2 Results

The next result is a detailed version of Theorem 1.1.

Theorem 2.1. The following conditions (i)–(vi) are equivalent.

(i) Assumption (A).

(ii) Assumption (A’).

(iii) Assumption (A”).

(iv) There exist a probability measure α on E and two constants C, γ > 0

such that, for all initial distribution µ on E,

(cid:107)Pµ(Xt ∈ · | t < τ∂) − α(·)(cid:107)T V ≤ Ce−γt, ∀t ≥ 0.

(2.1)

6

(v) There exist a probability measure α on E and two constants C, γ > 0

such that, for all x ∈ E,

(cid:107)Px(Xt ∈ · | t < τ∂) − α(·)(cid:107)T V ≤ Ce−γt, ∀t ≥ 0.

(vi) There exists a probability measure α on E such that

(cid:90) ∞

0

sup
x∈E

(cid:107)Px(Xt ∈ · | t < τ∂) − α(·)(cid:107)T V dt < ∞.

(2.2)

In this case, α is the unique quasi-stationary distribution for the pro-
cess. In addition, if either Assumption (A) or Assumption (A’) is satisﬁed,
then (iv) holds with the explicit bound

(cid:107)Pµ(Xt ∈ · | t < τ∂) − α(·)(cid:107)T V ≤ 2(1 − c1c2)(cid:98)t/t0(cid:99).

(2.3)

This result and the others of this section are proved in Section 5.

One can expect that the constant C in (iv) might depend on µ pro-
portionally to (cid:107)µ − α(cid:107)T V . This is indeed the case, but with a constant of
proportionality depending on c2(µ), deﬁned in Assumption (A2”), as shown
by the following result.

Corollary 2.2. Hypotheses (i–vi) imply that, for all probability measures
µ1, µ2 on E, and for all t > 0,

(cid:107)Pµ1(Xt ∈ · | t < τ∂) − Pµ2(Xt ∈ · | t < τ∂)(cid:107)T V ≤

(1 − c1c2)(cid:98)t/t0(cid:99)
c2(µ1) ∧ c2(µ2)

(cid:107)µ1 − µ2(cid:107)T V .

Remark 1. It immediately follows from (1.3) and (A”) that

e−λ0t ≤ sup

ρ∈M1(E)

Pρ(t < τ∂) ≤

e−λ0t
c2(α)

.

In the proof of Theorem 2.1, we actually prove that one can take

c2(α) = sup
s>0

exp

−λ0s −

Ce(λ0−γ)s
1 − e−γs

,

(2.4)

where C and γ satisfy (2.1).
Remark 2. In the case of Markov processes without absorption, Meyn and
Tweedie [25, Chapter 16] give several equivalent criteria for the exponential
ergodicity with respect to (cid:107) · (cid:107)T V . The last results can be interpreted as
an extension of these criteria to conditioned processes. Several diﬀerences
remain.

Ç

å

7

1. Contrary to the irreducible case, the equivalence between criteria (iv)

and (v) is not obvious for conditioned processes.

2. In the irreducible case, the criterion (vi) can be replaced by the weaker
assumption supx∈E (cid:107)Px(Xt ∈ ·) − α(cid:107)T V → 0 when t → +∞. Whether
(vi) can be improved in such a way remains an open problem in general.
However, if one assumes that there exists c(cid:48)
2 > 0 such that for all t ≥ 0,

inf
ρ∈M1(E)

Pρ(t < τ∂) ≥ c(cid:48)
2

sup
ρ∈M1(E)

Pρ(t < τ∂),

then one can adapt the arguments of Corollary 2.2 to prove that

sup
x∈E

(cid:107)Px(Xt ∈ · | t < τ∂) − α(·)(cid:107)T V −−−→
t→∞

0

implies (i–vi).

3. The extension to quasi-stationary distributions of criteria based on
Lyapunov functions as in [25] requires a diﬀerent approach because the
survival probability and conditional expectations can not be expressed
easily in terms of the inﬁnitesimal generator.

4. In the irreducible case, there is a weaker alternative to the Dobrushin-
type criterion of Hypothesis (A1) known as Doeblin’s condition: there
exist µ ∈ M1(E), ε < 1, t0, δ > 0 such that, for all measurable set A
satisfying µ(A) > ε,

Px(Xt0 ∈ A) ≥ δ.

inf
x∈E

It is possible to check that the conditional version of this criterion
implies the existence of a probability measure ν (cid:54)= µ such that (A1)
is satisﬁed. Unfortunately ν is far from being explicit in this case
and (A2), which must involve the measure ν, is no more a tractable
condition, unless one can prove directly (A2”) instead of (A2).

It is well known (see [24]) that when α is a quasi-stationary distribution,
there exists λ0 > 0 such that, for all t ≥ 0,

Pα(t < τ∂) = e−λ0t

and eλ0tαPt = α.

(2.5)

The next result is a detailed version of Proposition 1.2.

8

Proposition 2.3. There exists a non-negative function η on E ∪ {∂}, pos-
itive on E and vanishing on ∂, deﬁned by

η(x) = lim
t→∞

Px(t < τ∂)
Pα(t < τ∂)

= lim

t→+∞

eλ0tPx(t < τ∂),

where the convergence holds for the uniform norm on E ∪ {∂} and α(η) = 1.
Moreover, the function η is bounded, belongs to the domain of the inﬁnites-
imal generator L of the semi-group (Pt)t≥0 on (B(E ∪ {∂}), (cid:107) · (cid:107)∞) and

Lη = −λ0η.

In the irreducible case, exponential ergodicity is known to be related to a
spectral gap property (see for instance [21]). Our results imply a similar
property under the assumptions (i–vi) for the inﬁnitesimal generator L of
the semi-group on (B(E ∪ {∂}), (cid:107) · (cid:107)∞).

Corollary 2.4. If f ∈ B(E ∪ {∂}) is a right eigenfunction for L for an
eigenvalue λ, then either

1. λ = 0 and f is constant,

2. or λ = −λ0 and f = α(f )η,
3. or λ ≤ −λ0 − γ, α(f ) = 0 and f (∂) = 0.

3 Existence and exponential ergodicity of the Q-

process

We now study the behavior of the Q-process. The next result is a detailed
version of Theorem 1.3.

Theorem 3.1. Assumption (A) implies the three following properties.

(i) Existence of the Q-process. There exists a family (Qx)x∈E of probability

measures on Ω deﬁned by

lim
t→+∞

Px(A | t < τ∂) = Qx(A)

for all Fs-measurable set A. The process (Ω, (Ft)t≥0, (Xt)t≥0, (Qx)x∈E)
is an E-valued homogeneous Markov process. In addition, if X is a
strong Markov process under P, then so is X under Q.

9

(ii) Transition kernel. The transition kernel of the Markov process X under

(Qx)x∈E is given by

˜p(x; t, dy) = eλ0t η(y)
η(x)

p(x; t, dy).

In other words, for all ϕ ∈ B(E) and t ≥ 0,

˜Ptϕ(x) =

eλ0t
η(x)

Pt(ηϕ)(x)

(3.1)

where ( ˜Pt)t≥0 is the semi-group of X under Q.

(iii) Exponential ergodicity. The probability measure β on E deﬁned by

β(dx) = η(x)α(dx).

is the unique invariant distribution of X under Q. Moreover, for any
initial distributions µ1, µ2 on E,

(cid:107)Qµ1(Xt ∈ ·) − Qµ1(Xt ∈ ·)(cid:107)T V ≤ (1 − c1c2)(cid:98)t/t0(cid:99)(cid:107)µ1 − µ2(cid:107)T V ,

where Qµ = (cid:82)

E

Qx µ(dx).

Note that, as an immediate consequence of Theorem 2.1, the uniform expo-
nential convergence to a quasi-stationary distribution implies points (i–iii)
of Theorem 3.1.

We investigate now the characterization of the Q-process in term of its
inﬁnitesimal generator. A ﬁrst attempt would be to use Hille-Yoshida Theo-
rem which gives necessary and suﬃcient condition for a strongly continuous
contraction semi-group on a Banach space B to be characterized by its in-
ﬁnitesimal generator (see for example [16, Thm 1.2.6, Prop 1.2.9]). In the
context of Markov processes, a natural Banach space B can be a subspace
of (B(E), (cid:107) · (cid:107)∞). Here we cannot use this approach since, in general, ( ˜Pt)
is not strongly continuous for (cid:107) · (cid:107)∞ even if (Pt) is assumed to be a strongly
continuous contraction semi-group.

However, it is possible to characterize a semi-group using the notion of
weak inﬁnitesimal generator (see [15, Ch I.6]). Let us recall the deﬁnition
of the bounded pointwise convergence: for all fn, f in B(E ∪ {∂}), we say
that

b.p.- lim
n→∞

fn = f

10

if and only if supn (cid:107)fn(cid:107)∞ < ∞ and for all x ∈ E ∪ {∂}, fn(x) → f (x).

The weak inﬁnitesimal generator Lw of (Pt) is deﬁned as

Lwf = b.p.- lim
h→0

Phf − f
h

,

for all f ∈ B(E ∪ {∂}) such that the above b.p.–limit exists and

b.p.- lim
h→0

PhLwf = Lwf.

We call weak domain and denote by D(Lw) the set of such functions f . We
deﬁne similarly the b.p.–limit in B(E) and the weak inﬁnitesimal generator
˜Lw of ( ˜Pt) and its weak domain D( ˜Lw).

Theorem 3.2. Assume that (A) is satisﬁed. Then

D( ˜Lw) =

f ∈ B(E), ηf ∈ D(Lw) and

Lw(ηf )
η

is bounded

(3.2)

and, for all f ∈ D( ˜Lw),

®

˜Lwf = λ0f +

Lw(ηf )
η

.

´

If in addition E is a topological space and E is the Borel σ-ﬁeld, and if for
all open set U ⊂ E and x ∈ U ,

lim
h→0

p(x; t, U ) = lim
h→0

Ph1U (x) = 1,

(3.3)

then the semi-group ( ˜Pt) is uniquely determined by its weak inﬁnitesimal
generator ˜Lw.

Let us emphasize that (3.3) is obviously satisﬁed if the process X is

almost surely c`adl`ag.

4 Applications

This section is devoted to the application of Theorems 2.1 and 3.1 to discrete
and continuous examples. Our goal is to show how Assumption (A) can be
checked in diﬀerent practical situations.

11

4.1 Generalized birth and death processes

Our goal is to apply our results to generalized birth and death processes.
In subsection 4.1.1, we extend known criteria to one dimensional birth and
death processes with catastrophe. In subsection 4.1.2, we apply a similar
method to multi-dimensional and inﬁnite dimensional birth and death pro-
cesses.

4.1.1 Birth and death processes with catastrophe

We consider an extension of classical birth and death processes with pos-
sible mass extinction. Our goal is to extend the recent result from [23] on
the characterisation of exponential convergence to a unique quasi-stationary
distribution. The existence of quasi-stationary distributions for similar pro-
cesses was studied in [31].

Let X be a birth and death process on Z+ with birth rates (bn)n≥0 and
death rates (dn)n≥0 with b0 = d0 = 0 and bk, dk > 0 for all k ≥ 1. We also
allow the process to jump to 0 from any state n ≥ 1 at rate an ≥ 0. This
process is absorbed in ∂ = 0.

Theorem 4.1. Assume that supn≥1 an < ∞. Conditions (i-vi) of Theo-
rem 2.1 are equivalent to

S :=

(cid:88)

k≥1

1
dkαk

(cid:88)

l≥k

αl < ∞,

(4.1)

(cid:81)k−1

(cid:81)k

with αk =

i=1 di
Moreover, there exist constants C, γ > 0 such that

i=1 bi

/

.

(cid:107)Pµ1(Xt ∈ · | t < τ∂) − Pµ2(Xt ∈ · | t < τ∂)(cid:107)T V ≤ Ce−γt(cid:107)µ1 − µ2(cid:107)T V (4.2)

Ä

ä

Ä

ä

for all µ1, µ2 ∈ M1(E) and t ≥ 0.

The last inequality and the following corollary of Theorem 3.1 are orig-
inal results, even in the simpler case of birth and death processes without
catastrophes.

Corollary 4.2. Under the assumption that supn≥1 an < ∞ and S < ∞, the
family (Qx)x∈E of probability measures on Ω deﬁned by

lim
t→+∞

Px(A | t < τ∂) = Qx(A), ∀A ∈ Fs, ∀s ≥ 0,

(4.3)

12

is well deﬁned. In addition, the process X under (Qx) admits the unique
invariant distribution

β(dx) = η(x)α(dx)

and there exist constants C, γ > 0 such that, for any x ∈ E,

(cid:107)Qx(Xt ∈ ·) − β(cid:107)T V ≤ Ce−γt.

(4.4)

Remark 3. In view of Point 2. in Remark 1, we actually also have the
following property. Conditionally on non-extinction, X converges uniformly
in total variation to some probability measure α if and only if it satisﬁes
(i–vi).

Proof of Theorem 4.1. Let Y be the birth and death process on Z+ (without
catastrophe) with birth and death rates bn and dn from state n. The process
X and Y can be coupled such that Xt = Yt, for all t < τ∂ almost surely.

We recall (see [30]) that S < ∞ if and only if the birth and death process

Y comes down from inﬁnity, in the sense that

En(τ (cid:48)

∂) < ∞,

sup
n≥0

where τ (cid:48)

∂ = inf{t ≥ 0, Yt = 0}. More precisely, for any z ≥ 0,

En(T (cid:48)

z) =

sup
n≥z

(cid:88)

k≥z+1

1
dkαk

(cid:88)

l≥k

αl < ∞,

(4.5)

where T (cid:48)

z = inf{t ≥ 0, Yt ≤ z}.

Let us ﬁrst assume that (A1) is satisﬁed. This will be suﬃcient to prove
that S < ∞. Let z be large enough so that ν({1, . . . , z}) > 0. Then, for all
n ≥ 1,

Pn(Yt0 ≤ z) ≥ Pn(Xt0 ≤ z) ≥ Pn(Xt0 ≤ z and t0 ≤ τ∂)
≥ c1ν({1, . . . , z})Pn(t0 ≤ τ∂).

Since the jump rate of X to 0 from any state is always smaller than q = d1 +
supn≥1 an, the absorption time dominates an exponential r.v. of parameter
q. Thus Pn(t0 ≤ τ∂) ≥ e−qt0 and hence

Pn(Yt0 ≤ z) ≥ ce−qt0,

inf
n≥1

13

for some c > 0. Deﬁning θ = inf{n ≥ 0, Ynt0 ≤ z}, we deduce from the
Markov property that, for all n ≥ 1 and k ≥ 0,

Pn(θ ≥ k + 1 | θ ≥ k) ≤ sup
m>z

Pm(Yt0 ≥ z) ≤ 1 − ce−qt0.

Thus Pn(θ ≥ k) ≤ (1 − ce−qt0)k and supn≥z
By (4.5), this entails S < ∞.

En(T (cid:48)

z) ≤ supn≥z

En(t0θ) < ∞.

Conversely, let us assume that S < ∞. For all ε > 0 there exists z such

that

En(T (cid:48)

z) ≤ ε.

sup
n≥z

Therefore, supn≥z
property, supn≥z
such that

Pn(T (cid:48)
Pn(T (cid:48)

z ≥ 1) ≤ ε and, applying recursively the Markov
z ≥ k) ≤ εk. Then, for all λ > 0, there exists z ≥ 1

En(eλT (cid:48)

z ) < +∞.

sup
n≥1

(4.6)

Fix x0 ∈ E and let us check that this exponential moment implies (A2)
and then (A1) with ν = δx0. We choose λ = 1 + q + qx0, where qx0 =
ax0 + bx0 + dx0 is the the jump rate from state x0, and apply the previous
construction of z. Deﬁning the ﬁnite set K = {1, 2, . . . , z} ∪ {x0} and τK =
inf{t ≥ 0, Xt ∈ K}, we thus have

A := sup
x∈E

Ex(eλτK ∧τ∂ ) < ∞.

(4.7)

Let us ﬁrst observe that for all y, z ∈ K, Py(X1 = z)Pz(t < τ∂) ≤ Py(t +
1 < τ∂) ≤ Py(t < τ∂). Therefore, the constant C−1 := inf y,z∈K Py(X1 =
z) > 0 satisﬁes the following inequality:

sup
x∈K

Px(t < τ∂) ≤ C inf
x∈K

Px(t < τ∂),

∀t ≥ 0.

(4.8)

Moreover, since λ is larger than the jump rate of X from x0,

e−λsPx0(t − s < τ∂) ≤ Px0(Xs = x0)Px0(t − s < τ∂) ≤ Px0(t < τ∂).

For all x ∈ E, we deduce from Chebyshev’s inequality and (4.7) that

Px(t < TK∪{∂}) ≤ Ae−λt.

14

Using the last three inequalities and the strong Markov property, we have

Px(t < τ∂) = Px(t < τK ∧ τ∂) + Px(τK ∧ τ∂ ≤ t < τ∂)

Py(t − s < τ∂)Px(τK ∧ τ∂ ∈ ds)

≤ Ae−λt +

(cid:90) t

0

sup
y∈K∪{∂}
(cid:90) t

0

≤ APx0(t < τ∂) + C

Px0(t − s < τ∂)Px(τK ∧ τ∂ ∈ ds)

≤ APx0(t < τ∂) + C Px0(t < τ∂)
≤ A(1 + C)Px0(t < τ∂).

(cid:90) t

0

eλs Px(τK ∧ τ∂ ∈ ds)

This shows (A2) for ν = δx0.

Let us now show that (A1) is satisﬁed. We have, for all x ∈ E,

Px(τK < t) = Px(τK < t ∧ τ∂) = Px(t < τ∂) − Px(t < τK ∧ τ∂)

≥ e−qt − Ae−λt.

Since λ > q, there exists t0 > 0 such that

Px(τK < t0 − 1) > 0.

inf
x∈E

But the irreducibility of X and the ﬁniteness of K imply that inf y∈K Py(X1 =
x0) > 0, thus the Markov property entails

inf
x∈E

Px(Xt0 = x0) ≥ inf
x∈E

E[1τK <t0−1 inf
y∈K

Py(X1 = x0)e−qx0 (t0−1−τK )] > 0,

which implies (A1) for ν = δx0. Finally, using Theorem 2.1, we have proved
that (i–vi) holds.

In order to conclude the proof, we remark that

inf
x∈E

c2(x) ≥ inf
x∈E

Px(Xt0 = x0)c2(x0) > 0.

This justiﬁes the last part of Theorem 4.1.

4.1.2 Extensions to multi-dimensional birth and death processes

In this section, our goal is to illustrate how the previous result and proof
apply in various multi-dimensional cases, using comparison arguments. We
focus here on a few instructive examples in order to illustrate the tools of our

15

method and its applicability to a wider range of models. We will consider
three models of multi-speciﬁc populations, with competitive or cooperative
interaction within and among species.

Our ﬁrst example deals with a birth and death process in Zd

+, where each
coordinate represent the number of individuals of distinct types (or in dif-
ferent geographical patches). We will assume that mutations (or migration)
from each type (or patch) to each other is possible at birth, or during the
life of individuals. In this example, the absorbing state ∂ = 0 corresponds
to the total extinction of the population.

We consider in our second example a cooperative birth and death process
without mutation (or migration), where extinct types remain extinct forever.
In this case, the absorbing states are ∂ = Zd

+ \ Nd, where N = {1, 2, . . .}.

Our last example shows how these techniques apply to discrete popula-
tions with continuous type space and Brownian genetical drift. Such multi-
type birth and death processes in continuous type space naturally arise in
evolutionary biology [7] and the existence of a quasi-stationary distribution
of similar processes has been studied in [10].

Example 1 (Birth and death processes with mutation or migration).
We consider a d-dimensional birth and death process with type-dependent
individual birth and death rates X, where individuals compete with each
others with type dependent coeﬃcients. We denote by λij > 0 the birth
rate of an individual of type j from an individual of type i, µi > 0 the death
rate of an individual of type i and by cij > 0 the death rate of an individual
of type i from competition with an individual of type j. More precisely, if
x ∈ Zd
+, denoting by bi(x) (resp. di(x)) the birth (resp. death) rate of an
individual of type i in the population x, we have

(cid:40)

bi(x) = (cid:80)d
j=1 λjixj,
di(x) = µixi + (cid:80)d

j=1 cijxixj.

Note that ∂ = 0 is the only absorbing state for this process.

The process X can be coupled with a birth and death process Y such

that |Xt| ≤ Yt with birth and death rates

bn := n sup
i,j

λij ≥

sup
+, |x|=n

x∈Zd

d
(cid:88)

i=1

bi(x)

dn := n inf
i

µi + n2 inf
i,j

cij ≤

inf
+, |x|=n

x∈Zd

d
(cid:88)

i=1

di(x),

(4.9)

(4.10)

16

where |x| = x1 + · · · + xd. We can check that S, deﬁned in (4.1), is ﬁnite and
hence one obtains (4.6) and (4.7) exactly as in the proof of Theorem 4.1.
From these inequalities, the proof of (A2) and (A1) is the same as for The-
orem 4.1, with K = {x ∈ E, |x| ≤ z} ∪ {x0} and q = maxi µi + cii < ∞.

Hence there exists a unique quasi-stationary distribution. Moreover,

conditions (i–vi) hold as well as (4.2), (4.3) and (4.4).

Example 2 (Weak cooperative birth and death process without mutation).

We consider a d-dimensional birth and death process with type-dependent
individual birth and death rates, where individuals of the same type compete
with each others and where individuals of diﬀerent types cooperate with each
others. Denoting by λi ≥ 0 and µi ≥ 0 the individual birth and death rates,
by cii > 0 the intra-type individual competition rate and by cij ≥ 0 the
inter-type individual cooperation rate for any types i (cid:54)= j, we thus have the
following multi-dimensional birth and death rates:

(cid:40)

bi(x) = λixi + (cid:80)
di(x) = µixi + ciix2
i .

j(cid:54)=i cijxixj

This process is absorbed in ∂ = Zd

+ \ Nd.

We assume that the inter-type cooperation is weak, relatively to the
competition between individuals of same types. More formally, we assume
that, for all i ∈ {1, . . . , d},

1 −

1
d

max
i(cid:54)=j

cij + cji
2

<

d
(cid:88)

i=1

1
β2cii

,

(4.11)

where β = (cid:80)d

j=1

1
cjj

.

We claim that there exists a unique quasi-stationary distribution and

ã
that conditions (i–vi) hold as well as (4.2), (4.3) and (4.4).

Å

Indeed the same coupling argument as in the last example can be used

with bn and dn deﬁned as

bn := n max

i∈{1,...,d}

λi + n2

1 −

1
d

max
i<j

cij + cji
2

,

dn := n min

i∈{1,...,d}

µi + n2

d
(cid:88)

i=1
Å

1
β2cii
ã

.

17

From this deﬁnition, one can check that

sup
+,|,|x|=n

x∈Zd

d
(cid:88)

i=1

bi(x) ≤ max

i∈{1,...,d}

λi

d
(cid:88)

i=1

xi + max
i<j

cij + cji
2

(cid:88)

i(cid:54)=j

xixj

≤ n max

i∈{1,...,d}

λi + max
i<j

cij + cji
2

(cid:32)

n2 − n2 min

y∈Rd

+,|y|=1

(cid:33)

d
(cid:88)

i=1

y2
i

= bn

and

inf
+, |x|=n

x∈Zd

d
(cid:88)

i=1

di(x) ≥ n min

i∈{1,...,d}

µi + n2 min

y∈Rd

+,|y|=1

d
(cid:88)

i=1

ciiy2
i .

Since the function y (cid:55)→ (cid:80)d
i=1 ciiy2
at (1/c11, . . . , 1/cdd)/β, we have

i on {y ∈ Rd

+, |y| = 1} reaches its minimum

inf
+, |x|=n

x∈Zd

d
(cid:88)

i=1

di(x) ≥ dn.

Now we deduce from (4.11) that bn/dn+1 converges to a limit smaller than
1. Hence,

S(cid:48) :=

(cid:88)

k≥d

1
dkα(cid:48)
k

(cid:88)

l≥k

α(cid:48)

l < ∞,

(cid:81)k

(cid:81)k−1

Ä

ä

Ä

/

k =

i=d di

i=d bi

with α(cid:48)
. This implies that, for any λ > 0, there
exists z such that (4.6) holds. Because of the cooperative assumption, the
maximum absorption rate is given by q = maxi µi + cii < ∞ and we can
conclude following the proof of Theorem 4.1, as in Example 1.
ä

Example 3 (Inﬁnite dimensional birth and death processes).
We consider a birth and death process X evolving in the set M of ﬁnite point
measures on T, where T is the set of individual types. We refer to [10] for a
study of the existence of quasi-stationary distributions for similar processes.
i=1 δxi, the population at time t is composed of n individuals
of types x1, . . . , xn. For simplicity, we assume that T is the unit torus of Rd,
d ≥ 1, and that each individual’s type is subject to mutation during its life
according to independent standard Brownian motions in T.

If Xt = (cid:80)n

We denote by λ(x) > 0 the birth rate of an individual of type x ∈ T,
µ(x) > 0 its death rate and by c(x, y) > 0 the death rate of an individual of
type x from competition with an individual of type y, where λ, µ and c are

18

continuous functions. More precisely, if ξ = (cid:80)n
i=1 δxi ∈ M \ {0}, denoting
by b(xi, ξ) (resp. d(xi, ξ)) the birth (resp. death) rate of an individual of
type xi in the population ξ, we have

(cid:40)

b(xi, ξ) = λ(xi),
d(xi, ξ) = µ(xi) + (cid:82)

T c(xi, y)dξ(y).

This corresponds to clonal reproduction. Similarly to Example 1, we assume
that the process is absorbed at ∂ = 0 (see [7] for the construction of this
process).

We claim that there exists a unique quasi-stationary distribution and

that conditions (i–vi) hold as well as (4.2), (4.3) and (4.4).

Indeed, one can check as in example 1 that there exists t0 ≥ 0 such that

Pξ(|Supp Xt0| = 1) > 0.

inf
ξ∈M

Observe that for all measurable set Γ ⊂ T,

Pδx(X1 = δy, with y ∈ Γ) ≥ e− supx∈T(b(x,δx)+d(x,δx))Px( ˜B1 ∈ Γ),

where ˜B is a standard Brownian motion in T. Hence, deﬁning ν as the
law of δU , where U is uniform on T, there exists c1 > 0 such that, for all
measurable set A ⊂ M,

Pξ(Xt0+1 ∈ A) ≥ c1ν(A).

inf
ξ∈M

This entails (A1) for the measure ν. As in the two previous examples,
(A2) follows from similar computations as in the proof of Theorem 4.1.
∧τ∂ ) < ∞, where
In particular, there exists n0 such that supξ∈M
λ = 1 + supx∈T[µ(x) + c(x, x)] and

Eξ(eλτKn0

Kn0 = {ξ ∈ M, |Supp(ξ)| ≤ n0}.

The new diﬃculty is to prove the following version of (4.8): there exists a
constant C > 0 such that, for all t ≥ 0, x0 ∈ T,

Pδx0

(t < τ∂) ≥ C sup
ξ∈Kn0

Pξ(t < τ∂).

(4.12)

If this holds, we conclude the proof as for Theorem 4.1.

To prove (4.12), let us ﬁrst observe that the jump rate from any state
of Kn0 is uniformly bounded from above by a constant ρ < ∞. Hence,

19

we can couple the process Xt with an exponential r.v. τ with parameter ρ
independent of the Brownian motions driving the mutations in such a way
that X does not jump in the time interval [0, τ ]. For any x ∈ Tn and any
Brownian motion B on Tn independant of τ , we have

P(x+Bτ ∧1 ∈ Γ) ≤ P(x+Bτ ∈ Γ)+P(x+B1 ∈ Γ) ≤ CLeb(Γ),

∀Γ ∈ B(Tn),

where the last inequality follows from the explicit density of Bτ [3, Eq. 1.0.5].
From this it is easy to deduce that there exists C(cid:48) < ∞ such that, for all
1 ≤ n ≤ n0, A ∈ B(Kn \ Kn−1) and ξ ∈ Kn \ Kn−1,

Pξ(Xτ ∧1 ∈ A) ≤ C(cid:48)Un(A),

where Un is the law of (cid:80)n
T. Since one also has

i=1 δUi, where U1, . . . , Un are i.i.d. uniform r.v. on

(X1 ∈ A) ≥ Pδx0

Pδx0
for a constant C(cid:48)(cid:48) independent of A, we have proved that

(|Supp(X1/2)| = n, X1 ∈ A) ≥ C(cid:48)(cid:48)Un(A),

∀A ∈ B(Kn\Kn−1)

Pδx0

(X1 ∈ A) ≥ C

sup
ξ∈Kn\Kn−1

Pξ(Xτ ∧1 ∈ A),

∀A ∈ B(Kn \ Kn−1)

for a constant C independent of A and n ≤ n0. We can now prove (4.12):
for all ﬁxed ξ ∈ Kn \ Kn−1,

Pδx0

(t + 1 < τ∂) ≥

(cid:90)

Pζ(t < τ∂)Pδx0

(X1 ∈ dζ)

Kn\Kn−1
(cid:90)

≥ C

Kn\Kn−1

Pζ(t < τ∂)Pξ(Xτ ∧1 ∈ dζ)

= CPξ(τ ∧ 1 + t < τ∂) ≥ CPξ(t + 1 < τ∂).

4.2 Absorbed neutron transport process

The propagation of neutrons in ﬁssible media is typically modeled by neu-
tron transport systems, where the trajectory of the particle is composed of
straight exponential paths between random changes of directions [14, 35].
An important problem to design nuclear devices is the so-called shielding
structure, aiming to protect humans from ionizing particles. It is in partic-
ular crucial to compute the probability that a neutron exits the shielding
structure D before its absorption by the medium [2]. This question is of
course related to the quasi-stationary behavior of neutron tranport, where
absorption corresponds to the exit of a neutron from D.

20

We consider a piecewise-deterministic process of neutron transport with
constant velocity. Let D be an open bounded domain of R2, let S2 be the
unit sphere of R2 and σ(du) be the uniform probability measure on S2. We
consider the Markov process (Xt, Vt)t≥0 in D × S2 constructed as follows:
Xt = (cid:82) t
0 Vs ds and the velocity Vt ∈ S2 is a pure jump Markov process, with
constant jump rate λ > 0 and uniform jump probability distribution σ. In
other words, Vt jumps to i.i.d. uniform values in S2 at the jump times of a
Poisson process. At the ﬁrst time where Xt (cid:54)∈ D, the process immediately
jumps to the cemetery point ∂, meaning that the process is absorbed at the
boundary of D. An example of path of the process (X, V ) is shown in Fig. 1.
For all x ∈ D and u ∈ S2, we denote by Px,u (resp. Ex,u) the distribution of
(X, V ) conditionned on (X0, V0) = (x, u) (resp. the expectation with respect
to Px,u).

Figure 1: A sample path of the neutron transport process (X, V ). The times
J1 < J2 < . . . are the successive jump times of V .

Remark 4. The assumptions of contant velocity, uniform jump distribution,
uniform jump rates and on the dimension of the process can be relaxed
but we restrict here to the simplest case to illustrate how conditions (A1)
In particular, it is easy to extend our results
and (A2) can be checked.
to variants of the process which are not reversible, for example assuming a
jump measure for V which might depend on the state of the process, but is

21

X0V0XJ1VJ1XJ5VJ5∂∂Dabsolutely continuous w.r.t. σ with density uniformly bounded from above
and below.

We denote by ∂D the boundary of the domain D, diam(D) its diameter,
and for all A ⊂ R2 and x ∈ R2, by d(x, A) the distance of x to the set A:
d(x, A) = inf y∈A |x − y|. We also denote by B(x, r) the open ball of R2
centered at x with radius r. We assume that the domain D is connected
and smooth enough, in the following sense.

Assumption (B) We assume that there exists ε > 0 such that

(B1) Dε := {x ∈ D : d(x, ∂D) > ε} is non-empty and connected;

(B2) there exists 0 < sε < tε and σ > 0 such that, for all x ∈ D \ Dε, there
exists Kx ⊂ S2 measurable such that σ(Kx) ≥ σ and for all u ∈ Kx,
x + su ∈ Dε for all s ∈ [sε, tε] and x + su (cid:54)∈ ∂D for all s ∈ [0, sε].

As illustrated by Fig. 2, assumption (B2) means that, for all x ∈ D \ Dε,

the set

Lx :=

y ∈ R2 : |y − x| ∈ [sε, tε] and

y − x
|y − x|

∈ Kx

is included in Dε and has Lebesgue measure larger than σ

2 (t2

ε − s2

ε) > 0.

®

´

Figure 2: The sets Kx and Lx of Assumption (B2).

These assumptions are true for example if ∂D is a C2 connected com-
pact manifold, since then the so-called interior sphere condition entails the
existence of a cone Kx satisfying (B2) provided ε is small enough compared
to the maximum curvature of the manifold.

22

x∂DDεKxLxsεtεTheorem 4.3. Assumption (B) implies (i–vi) in Theorem 2.1.

Proof. In all the proof, we will make use of the following notation: for all
k ≥ 1, let Jk be the k-th jump time of Vt (the absorption time is not
considered as a jump, so Jk+1 = ∞ if Jk < ∞ and Xt hits ∂D after Jk and
before the (k + 1)-th jump of Vt).

Let us ﬁrst prove (A1). The following properties are easy consequences

of the boundedness of D and Assumption (B).

Lemma 4.4. (i) There exists n ≥ 1 and x1, . . . , xn ∈ Dε such that Dε ⊂

(cid:83)n

i=1 B(xi, ε/16).

(ii) For all x, y ∈ Dε, there exists m ≤ n and i1, . . . , im distinct in {1, . . . , n}
such that x ∈ B(xi1, ε/16), y ∈ B(xim, ε/16) and for all 1 ≤ j ≤ m−1,
B(xij , ε/16) ∩ B(xij+1, ε/16) (cid:54)= ∅.

The next lemma is proved just after the current proof.

Lemma 4.5. For all x ∈ D, u ∈ S2 and t > 0 such that d(x, ∂D) > t, the
law of (Xt, Vt) under Px,u satisﬁes

Px,u(Xt ∈ dz, Vt ∈ dv) ≥

λ2e−λt
4πt

(t − |z − x|)2
t + |z − x|

1

z∈B(x,t)Λ(dz)σ(dv),

where Λ is Lebesgue’s measure on R2.

This lemma has the following immediate consequence. Fix i (cid:54)= j in
{1, . . . , n} such that B(xi, ε/16) ∩ B(xj, ε/16) (cid:54)= ∅. Then, for all x ∈
B(xi, ε/16) and u ∈ S2,

Px,u(Xε/2 ∈ dz, Vε/2 ∈ dv) ≥ Cε1

B(xj ,ε/8)∪B(xi,ε/8)(z)Λ(dz) σ(dv),

for a constant Cε > 0 independent of x, i and j.

Combining this result with Lemma 4.4, one easily deduces that for all

x ∈ Dε, u ∈ S2 and m ≥ n,

Px,u(Xmε/2 ∈ dz, Vε/2 ∈ dv) ≥ Cεcm−1

ε

1Dε(z)Λ(dz) σ(dv),

where cε = CεΛ(B(ε/16)) = Cεπε2/256. Proceeding similarly, but with a
ﬁrst time step of length in [ε/2, ε), we can also deduce from Lemma 4.5 that,
for all t ≥ nε/2,

Px,u(Xt ∈ dz, Vt ∈ dv) ≥ C(cid:48)

εc(cid:98)2t/ε(cid:99)−1

ε

1Dε(z)Λ(dz) σ(dv)

(4.13)

for a contant C(cid:48)

ε > 0.

23

This entails (A1) with ν the uniform probability measure on Dε × S2

and any t0 ≥ nε/2, but only for initial conditions in Dε × S2.

Now, assume that x ∈ D \ Dε and u ∈ S2. Let

s = inf{t ≥ 0 : x + ut ∈ Dε ∪ ∂D}.

If x + us ∈ Dε, then Px,u(Xs ∈ Dε) ≥ e−λs ≥ e−λ diam(D), and thus, combin-
ing this with (4.13), for all t ≥ nε/2,

Px,u(Xs+t ∈ dz, Vs+t ∈ dv | s + t < τ∂) ≥ Px,u(Xs+t ∈ dz, Vs+t ∈ dv)

≥ e−λ diam(D)C(cid:48)

εc(cid:98)2t/ε(cid:99)−1

ε

1Dε(z)Λ(dz) σ(dv).

If x + su ∈ ∂D,

Px,u(Xtε ∈ Dε, tε < τ∂) ≥ P(J1 < s ∧ (tε − sε), VJ1 ∈ Kx+uJ1, J2 > tε − J1)
≥ σe−λtεP(J1 < s ∧ (tε − sε)).

Hence (4.13) entails, for all t ≥ nε/2,

Px,u(Xtε+t ∈ dz, Vtε+t ∈ dv | tε + t < τ∂)

≥

≥

Px,u(Xtε ∈ Dε, tε < τ∂, Xtε+t ∈ dz, Vtε+t ∈ dv)
Px,u(t + tε < τ∂)

P(J1 < s ∧ (tε − sε))
P(J1 < s)

σe−λtεc(cid:98)2t/ε(cid:99)+1
ε

1Dε(z)Λ(dz) σ(dv).

Since, for all 0 < s ≤ diam(D),

P(J1 < s ∧ (tε − sε))
P(J1 < s)

≥

1 − e−λ(tε−sε)
1 − e−λ diam(D) > 0,

we have proved (A1) with ν the uniform probability measure on Dε × S2
and t0 = nε

2 + diam(D).

Now we come to the proof of (A2). This can be done in two steps: ﬁrst,

we prove that for all x ∈ D and u ∈ S2,

Px,u(J4 < ∞, XJ4 ∈ dz) ≤ C1D(z)Λ(dz)

(4.14)

for some constant C independent of x and u; second

Pν(J1 < ∞, XJ1 ∈ dz) ≥ c1D(z)Λ(dz)

(4.15)

for some constant c > 0.

24

Since for all k ≥ 1, conditionally on {Jk < ∞}, VJk is uniformly dis-
tributed on S2 and independent of XJk , this is enough to conclude as follows:
by (4.14) and the inequality J4 ≤ 4 diam(D) a.s., for all t ≥ 4 diam(D),

Px,u(t < τ∂) ≤ Ex,u[PXJ4
(cid:90)

(cid:90)(cid:90)

(t − 4 diam(D) < τ∂)]

≤ C

Pz,v(t − 4 diam(D) < τ∂)σ(dv)Λ(dz).

D

S2

Similarly, (4.15) entails that, for all t ≥ diam(D),

Pν(t < τ∂) ≥ c

(cid:90)(cid:90)

(cid:90)

D

S2

Pz,v(t < τ∂)σ(dv)Λ(dz),

and thus, for all t ≥ 5 diam(D),

Px,u(t < τ∂) ≤

C
c

Pν(t − 4 diam(D) < τ∂).

Now, it follows from (A1) that Pν((Xt0, Vt0) ∈ ·) ≥ c1Pν(t0 < τ∂)ν(·) and
thus

Pν(t − 4 diam(D) + t0 < τ∂) = Eν[PXt0

(t − 4 diam(D) < τ∂)]

≥ c1Pν(t − 4 diam(D) < τ∂).

Iterating this inequality as needed completes the proof of (A2).

So it only remains to prove (4.14) and (4.15). We start with (4.14). We
denote by ( ˆXt, ˆVt)t≥0 the neutron transport process in ˆD = R2, coupled
with (X, V ) such that ˆXt = Xt and ˆVt = Vt for all t < τ∂. We denote by
ˆJ1 < ˆJ2 < . . . the jumping times of ˆV . It is clear that ˆJk = Jk for all k ≥ 1
such that Jk < ∞.
Now, ˆX ˆJ4

= Y1 + Y2 + Y3 + Y4, where the r.v. Y1, . . . , Y4 are independent,
Y1 = x + uZ, where Z is an exponential r.v. of parameter λ, and Y2, Y3, Y4
are all distributed as V Z, where V is uniform on S2 and independent of
Z. Using the change of variable from polar to Cartesian coordinates, one
checks that V Z has density g(z) = λe−λ|z|
|z| w.r.t. Λ(dz), so that g ∈ L3/2(R2).
Applying twice Young’s inequality, one has g ∗ g ∗ g ∈ L∞(R2). Hence, for
all f ∈ B(R2),

Ex,u[f (XJ4); J4 < τ∂] ≤ E[f ( ˆX ˆJ4

)] ≤ (cid:107)g ∗ g ∗ g(cid:107)∞

(cid:90)(cid:90)

R2

f (z)Λ(dz).

Hence (4.14) is proved.

25

We ﬁnally prove (4.15). For all x, y ∈ R2, we denote by [x, y] the segment

delimited by x and y. For all f ∈ B(R2),

Eν[f (XJ1); J1 < ∞] =

=

≥

(cid:90)

(cid:90)(cid:90)

(cid:90)(cid:90)

Dε

S2
(cid:90)(cid:90)

Λ(dx)
Λ(Dε)
Λ(dx)
Λ(Dε)
Dε
λe−λ diam(D)
diam(D)Λ(Dε)

D
(cid:90)(cid:90)

σ(du)

(cid:90) ∞

0

[x,x+su]⊂D λe−λsf (x + su) ds
1

Λ(dz)1

[x,z]⊂D

λe−λ|z−x|
|z − x|

f (z)

Λ(dz)f (z)

D

(cid:90)(cid:90)

Dε

Λ(dx)1

[x,z]⊂D.

Now, for all z ∈ D \ Dε, using assumption (B2),
σ
2

[x,z]⊂D Λ(dx) ≥ Λ(Lz) ≥

(cid:90)(cid:90)

1

Dε

(t2

ε − s2

ε),

and for all z ∈ Dε,

(cid:90)(cid:90)

Dε

1

[x,z]⊂D Λ(dx) ≥ Λ(Dε ∩ B(z, ε)).

Since the map z (cid:55)→ Λ(Dε∩B(z, ε)) is continuous and positive on the compact
set Dε, we have proved (4.15).

Proof of Lemma 4.5. Using twice the relation: for all bounded measurable
f , k ≥ 1, t ≥ 0, x ∈ D and u ∈ S2,

Ex,u[f (Xt, Vt); Jk ≤ t < Jk+1]

=

(cid:90) t

0

dsλe−λs

(cid:90)

S2

we obtain

σ(dv)Ex+su,v[f (Xt−s, Vt−s); Jk−1 ≤ t − s < Jk],

Ex,u[f (Xt, Vt); J2 ≤ t < J3] = λ2e−λt
(cid:90) t−s

(cid:90) t

(cid:90)

(cid:90)

σ(dv)

σ(dw)

ds

S2

S2

0

0

dθf (x + su + θv + (t − s − θ)w, w).

For all x, y, z ∈ R2, we denote by [x, y, z] the triangle of R2 delimited by x,
y and z. Using the well-known fact that a point in [x, y, z] with barycentric
coordinates distributed uniformly on the simplex is distributed uniformly
on [x, y, z], we deduce that

Ex,u[f (Xt, Vt); J2 ≤ t < J3]

=

λ2t2
2

e−λt

(cid:90)

S2

σ(dv)

(cid:90)(cid:90)

σ(dw)

(cid:90)

S2

[u,v,w]

f (x + tz, w)

Λ(dz)
Λ([u, v, w])

.

26

Now, for all u, v, w ∈ S2,

Λ([u, v, w]) =

1
2

|u − w| |v − v(cid:48)| ≤ |u − w|,

where v(cid:48) is the orthogonal projection of v on the line (u, w) (see ﬁg. 3), and
where we used the fact that |v − v(cid:48)| ≤ 2.

Figure 3: The triangle [u, v, w] and the point v(cid:48).

Moreover, for ﬁxed t ≥ 0, x ∈ D, u, w ∈ S2,

(cid:90)(cid:90)

σ(dv)

(cid:90)

S2

[u,v,w]

f (x+tz, w) Λ(dz) =

1
2π

(cid:90) 2π

(cid:90)(cid:90)

dθ

0

[u,vθ,w]

f (x+tz, w)Λ(dz)

1
2π
(cid:90)(cid:90)

=

=

(cid:90) 2π

(cid:90)(cid:90)

dθ

0

B(1)

f (x + tz, w)1

z∈[u,vθ,w]Λ(dz)

f (x + tz, w)

uzwz
2π

Λ(dz),

B(1)

where vθ = (cos θ, sin θ) ∈ R2, B(r) is the ball centered at 0 of radius r of
R2, uz (resp. wz) is the symmetric of u (resp. w) with respect to z in S2
(see Fig. 4) and

uv is the length of the arc between u and v in S2.

˘

27

ı

Figure 4: Deﬁnition of uz, wz,
larger than the one marked ).

uzwz, z0, u0 and w0. The angle marked

is

(cid:77)

Fix 0 < δ < 1, and let z0 be the farthest point in B(δ) from {u, w}
(this point is unique except when the segment [u, w] between u and w is a
diameter of S2). We set u0 = uz0 and w0 = wz0 (see Fig. 4). Note that
Thales’ theorem implies that

˘

|u0 − w0| =

1 − δ
1 + δ

|u − w|.

uz0w ≤
Then, for any z ∈ B(δ), we have
xyz is the measure
of the angle formed by the segments [y, x] and [y, z]. Since in addition
|z0 − u0| = |z0 − w0| ≤ 1 and |z − uz| ∧ |z − wz| ≥ 1 − δ, Thales’ theorem
yields

uzw, where

|uz − wz|
1 − δ

≥ |u0 − w0|.

‘

’

‘

28

uwu0w0uzwzzz0S2δ˙uzwzPuting everything together, we deduce that

Ex,u[f (Xt, Vt);J2 ≤ t < J3]

≥

≥

λ2t2
4π
λ2t2
4π

e−λt

e−λt

(cid:90)

S2

(cid:90)

S2

(cid:90)(cid:90)

(cid:90)(cid:90)

σ(dw)

σ(dw)

B(1)

B(1)

f (x + tz, w)

f (x + tz, w)

|uz − wz|
|u − w|
(1 − |z|)2
1 + |z|

Λ(dz)

Λ(dz).

This ends the proof of Lemma 4.5.

5 Quasi-stationary distribution: proofs of the re-

sults of Section 2

This section is devoted to the proofs of Theorem 2.1 (Sections 5.1 and 5.2),
Corollary 2.2 (Section 5.3), Proposition 2.3 (Section 5.4) and Corollary 2.4
(Section 5.5). In Theorem 2.1, the implications (iii)⇒(i)⇒(ii) and (iv)⇒(v)⇒(vi)
are obvious so we only need to prove (ii)⇒(iv) and (vi)⇒(iii).

5.1

(ii) implies (iv)

Assume that X satisﬁes Assumption (A’). We shall prove the result assuming
(A1’) holds for t0 = 1. The extension to any t0 is immediate.

Step 1: control of the distribution at time 1, conditionally on non-absorption
at a later time.
Let us show that, for all t ≥ 1, there exists a probability measure νt
E such that, for all x1, x2 ∈ E and for all measurable set A ⊂ E,

x1,x2 on

Pxi (X1 ∈ A | t < τ∂) ≥ c1c2νt

x1,x2(A), for i = 1, 2.

(5.1)

Fix x1, x2 ∈ E, i ∈ {1, 2}, t ≥ 1 and a measurable subset A ⊂ E. Using the
Markov property, we have

Pxi (X1 ∈ A and t < τ∂) = Exi [1A(X1)PX1 (t − 1 < τ∂)]

= Exi [1A(X1)PX1 (t − 1 < τ∂) | 1 < τ∂] Pxi (1 < τ∂)
≥ c1νx1,x2 (1A(·)P· (t − 1 < τ∂)) Pxi (1 < τ∂) ,

by Assumption (A1’). Dividing both sides by Pxi (t < τ∂), we deduce that

Pxi (X1 ∈ A | t < τ∂) ≥ c1νx1,x2 (1A(·)P· (t − 1 < τ∂))

Pxi (1 < τ∂)
Pxi (t < τ∂)

.

29

Using again the Markov property, we have

Pxi (t < τ∂) ≤ Pxi (1 < τ∂) sup
y∈E

Py (t − 1 < τ∂) ,

so that

Pxi (X1 ∈ A | t < τ∂) ≥ c1

νx1,x2 (1A(·)P· (t − 1 < τ∂))

supy∈E

Py (t − 1 < τ∂)

.

Now Assumption (A2’) implies that the non-negative measure

B (cid:55)→

νx1,x2 (1B(·)P· (t − 1 < τ∂))

supy∈E

Py (t − 1 < τ∂)

has a total mass greater than c2. Therefore (5.1) holds with

νt
x1,x2(B) =

νx1,x2 (1B(·)P· (t − 1 < τ∂))

Pνx1,x2

(t − 1 < τ∂)

Step 2: exponential contraction for Dirac initial distributions
We now prove that, for all x, y ∈ E and T ≥ 0

(cid:107)Px (XT ∈ · | T < τ∂) − Py (XT ∈ · | T < τ∂)(cid:107)T V ≤ 2(1 − c1c2)(cid:98)T (cid:99).

(5.2)

We give its proof here for sake of completeness. Let us deﬁne, for all 0 ≤
s ≤ t ≤ T the linear operator RT

s,t by

RT

s,tf (x) = Ex(f (Xt−s) | T − s < τ∂)

= E(f (Xt) | Xs = x, T < τ∂),

by the Markov property. We begin by proving that, for any T > 0, the family
(RT
s,t)0≤s≤t≤T is a Markov semi-group. We have, for all 0 ≤ u ≤ s ≤ t ≤ T ,

RT

u,s(RT

s,tf )(x) = Ex(EXs−u(f (Xt−s) | T − s < τ∂) | T − u < τ∂).

For any bounded measurable function g, the Markov property implies that

Ex (g(Xs−u)1T −u<τ∂ ) = Ex
= Ex

(cid:0)g(Xs−u)PXs−u(T − u − (s − u) < τ∂)(cid:1)
(cid:0)g(Xs−u)PXs−u(T − s < τ∂)(cid:1)

30

Applying this equality to g : y (cid:55)→ Ex(f (Xt−s) | T − s < τ∂), we deduce that

RT

u,s(RT

s,tf )(x) =

=

Ex(EXs−u(f (Xt−s)1T −s<τ∂ ))
Px(T − u < τ∂)

Ex(f (Xt−s+(s−u))1

T −s+(s−u)<τ∂ ))

Px(T − u < τ∂)

= RT

u,tf (x),

where we have used the Markov property a second time. Thus the family
(RT

s,t)0≤s≤t≤T is a semi-group.
For any x1, x2 ∈ E, we have by (5.1) that δxiRT

x1,x2 is a
positive measure whose mass is smaller than 1 − c1c2, for i = 1, 2. We
deduce that

s,s+1 − c1c2νT −s

(cid:13)
(cid:13)δx1RT
(cid:13)

s,s+1 − δx2RT

(cid:13)
(cid:13)
(cid:13)T V

s,s+1
≤ (cid:107)δx1RT
≤ 2(1 − c1c2).

s,s+1 − c1c2νT −s
x1,x2

(cid:107)T V + (cid:107)δx2RT

s,s+1 − c1c2νT −s
x1,x2

(cid:107)T V

Let µ1, µ2 be two mutually singular probability measures on E and any

f ≥ 0, we have

(cid:13)
(cid:13)µ1RT
(cid:13)

s,s+1 − µ2RT

s,s+1

(cid:90)(cid:90)

(cid:13)
(cid:13)
(cid:13)T V

≤

E2

(cid:13)
(cid:13)δxRT
(cid:13)

s,s+1 − δyRT

s,s+1

(cid:13)
(cid:13)
(cid:13)T V

dµ1 ⊗ dµ2(x, y)

≤ 2(1 − c1c2) = (1 − c1c2)(cid:107)µ1 − µ2(cid:107)T V .

Now if µ1 and µ2 are any two diﬀerent probability measures (not neces-
sarily mutually singular), one can apply the previous result to the mutually
singular probability measures

(µ1−µ2)+(E) and (µ1−µ2)−

(µ1−µ2)−(E) . Then

(µ1−µ2)+

(cid:13)
(cid:13)
(cid:13)
(cid:13)
(cid:13)

(µ1 − µ2)+
(µ1 − µ2)+(E)

RT

s,s+1 −

RT

s,s+1

(cid:13)
(cid:13)
(cid:13)
(cid:13)
(cid:13)T V

(µ1 − µ2)−
(µ1 − µ2)−(E)
(cid:13)
(cid:13)
(cid:13)
(cid:13)
(cid:13)

≤ (1 − c1c2)

(µ1 − µ2)+
(µ1 − µ2)+(E)

−

(µ1 − µ2)−
(µ1 − µ2)−(E)

(cid:13)
(cid:13)
(cid:13)
(cid:13)
(cid:13)T V

.

Since µ1(E) = µ2(E) = 1, we have (µ1 − µ2)+(E) = (µ1 − µ2)−(E). So
multiplying the last inequality by (µ1 − µ2)+(E), we deduce that

(cid:107)(µ1 − µ2)+RT

s,s+1 − (µ1 − µ2)−RT

s,s+1(cid:107)T V

≤ (1 − c1c2)(cid:107)(µ1 − µ2)+ − (µ1 − µ2)−(cid:107)T V .

31

Since (µ1 − µ2)+ − (µ1 − µ2)− = µ1 − µ2, we obtain

(cid:107)µ1RT

s,s+1 − µ2RT

s,s+1(cid:107)T V ≤ (1 − c1c2)(cid:107)µ1 − µ2(cid:107)T V .

Using the semi-group property of (RT

s,t)s,t, we deduce that, for any x, y ∈ E,

(cid:107)δxRT

0,T − δyRT

0,T (cid:107)T V = (cid:107)δxRT

0,T −1RT

T −1,T − δyRT

0,T −1RT

T −1,T (cid:107)T V

≤ (1 − c1c2) (cid:107)δxRT
≤ . . . ≤ 2 (1 − c1c2)(cid:98)T (cid:99) .

0,T −1 − δyRT

0,T −1(cid:107)T V

By deﬁnition of RT

0,T , this inequality immediately leads to (5.2).

Step 3: exponential contraction for general initial distributions
We prove now that inequality (5.2) extends to any pair of initial probability
measures µ1, µ2 on E, that is, for all T ≥ 0,

(cid:107)Pµ1 (XT ∈ · | T < τ∂) − Pµ2 (XT ∈ · | T < τ∂)(cid:107)T V ≤ 2(1 − c1c2)(cid:98)T (cid:99). (5.3)

Let µ1 be a probability measure on E and x ∈ E. We have

(cid:107)Pµ1(XT ∈ · | T < τ∂) − Px(XT ∈ · | T < τ∂)(cid:107)T V

=

≤

1
Pµ1(T < τ∂)
1
Pµ1(T < τ∂)
1
Pµ1(T < τ∂)
1
Pµ1(T < τ∂)
≤ 2(1 − c1c2)(cid:98)T (cid:99).

≤

≤

(cid:90)

(cid:90)

y∈E

y∈E

y∈E

(cid:107)Pµ1(XT ∈ ·) − Pµ1(T < τ∂)Px(XT ∈ · | T < τ∂)(cid:107)T V
(cid:90)

(cid:107)Py(XT ∈ ·) − Py(T < τ∂)Px(XT ∈ · | T < τ∂)(cid:107)T V dµ1(y)

Py(T < τ∂)(cid:107)Py(XT ∈ · | T < τ∂) − Px(XT ∈ · | T < τ∂)(cid:107)T V dµ1(y)

Py(T < τ∂)2(1 − c1c2)(cid:98)T (cid:99)dµ1(y)

The same computation, replacing δx by any probability measure,
to (5.3).

leads

Step 4: existence and uniqueness of a quasi-stationary distribution for X.
Let us ﬁrst prove the uniqueness of the quasi-stationary distribution. If α1
and α2 are two quasi-stationary distributions, then we have Pαi(Xt ∈ ·|t <
τ∂) = αi for i = 1, 2 and any t ≥ 0. Thus, we deduce from inequality (5.3)
that

(cid:107)α1 − α2(cid:107)T V ≤ 2(1 − c1c2)(cid:98)t(cid:99), ∀t ≥ 0,

32

which yields α1 = α2.

Let us now prove the existence of a QSD. By [24, Proposition 1], this
is equivalent to prove the existence of a quasi-limiting distribution for X.
So we only need to prove that Px(Xt ∈ ·|t < τ∂) converges when t goes to
inﬁnity, for some x ∈ E. We have, for all s, t ≥ 0 and x ∈ E,

Px (Xt+s ∈ · | t + s < τ∂) =

=

δxPt+s
δxPt+s1E

δxPtPs
δxPtPs1E
0,s (Xt ∈ · | t < τ∂) ,

= PδxRs

=

δxRs

0,sPt
0,sPt1E

δxRs

(5.4)

where we use the identity Rs

0,sf (x) = Psf (x)

Ps1E (x) for the third equality. Hence

(cid:107)Px(Xt ∈ ·|t < τ∂) − Px(Xt+s ∈ ·|t + s < τ∂)(cid:107)T V
= (cid:107)Px(Xt ∈ ·|t < τ∂) − PδxRs
≤ 2 (1 − c1c2)(cid:98)t(cid:99) −−−−−→
s,t→+∞

0.

0,s(Xt ∈ ·|t < τ∂)(cid:107)T V

In particular the sequence (Px(Xt ∈ · | t < τ∂))t≥0 is a Cauchy sequence for
the total variation norm. The space of probability measures on E equipped
with the total variation norm is complete, so Px(Xt ∈ · | t < τ∂) converges
when t goes to inﬁnity to some probability measure α on E.

Finally Equation (2.3) follows from (5.3) with µ1 = µ and µ2 = α.
Therefore we have proved (iv) and the last statement of Theorem 2.1 con-
cerning existence and uniqueness of a quasi-stationary distribution and the
explicit expression for C and γ.

5.2

(vi) implies (iii)

Assume that (2.2) holds with some probability measure α on E. Let us
deﬁne

ε(t) = sup
x∈E

(cid:107)Px(Xt ∈ · | t < τ∂) − α(cid:107)T V .

Step 1: ε(·) is non-increasing and α is a quasi-stationary distribution

33

For all s, t ≥ 0, x ∈ E and A ∈ E,

|Px(Xt+s ∈ A | t + s < τ∂) − α(A)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
Ex {1t<τ∂

Ex {1t<τ∂

=

≤

PXt(s < τ∂) [PXt(Xs ∈ A | s < τ∂) − α(A)]}

PXt(s < τ∂) |PXt(Xs ∈ A | s < τ∂) − α(A)|}

Px(t + s < τ∂)

Px(t + s < τ∂)

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

≤ ε(s).

Taking the supremum over x and A, we deduce that the function ε(·) is
non-increasing. By (2.2), this implies that ε(t) goes to 0 when t → +∞. By
Step 4 above, α is a quasi-stationary distribution and there exists λ0 > 0
such Pα(t < τ∂) = e−λ0t.

Step 2: proof of (A2(cid:48)(cid:48)) for µ = α
We deﬁne, for all s ≥ 0,

A(s) =

supx∈E

Px(s < τ∂)

Pα(s < τ∂).

= eλ0s sup
x∈E

Px(s < τ∂).

Our goal is to prove that A is bounded. The Markov property implies, for
s ≤ t,

Px(t < τ∂) = Px(s < τ∂) E (PXs(t − s < τ∂) | s < τ∂) .

By (2.2), the total variation distance between α and Lx(Xs | s < τ∂) is
smaller than ε(s), so

Px(t < τ∂) ≤ Px(s < τ∂) E

Pα(t − s < τ∂) + ε(s) sup
y∈E

Py(t − s < τ∂)

For s ≤ t, we thus have

Ç

A(t) ≤ A(s) (1 + ε(s)A(t − s)) .

The next lemma proves that

Pα(t < τ∂) = e−λ0t ≥ c2(α) sup
x∈E

Px(t < τ∂)

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

s < τ∂

.

å

(5.5)

(5.6)

for the constant c2(α) = 1/ sups>0 A(s) and concludes Step 2.
Lemma 5.1. A function A : R+ (cid:55)→ R+ satisfying (5.5) for all s ≤ t is
bounded.

34

Proof. We introduce the non-decreasing function ψ(t) = sup0≤s≤t As. It
follows from (5.5) that, for all s ≤ u ≤ t,

A(u) ≤ ψ(s) (1 + ε(s)ψ(t − s)) .

Since this inequality holds also for u ≤ s, we obtain for all s ≤ t,

ψ(t) ≤ ψ(s) (1 + ε(s)ψ(t − s)) .

(5.7)

By induction, for all N ≥ 1 and s ≥ 0,

ψ(N s) ≤ ψ(s)

N −1
(cid:89)

k=1

(1 + ε(ks)ψ(s))

(cid:32)

≤ ψ(s) exp

ψ(s)

(cid:32)

≤ ψ(s) exp

ψ(s)

N −1
(cid:88)

(cid:33)

ε(ks)

k=1
∞
(cid:88)

k=1

(cid:33)

ε(ks)

,

(5.8)

where (cid:80)∞

k=1 ε(ks) < ∞ by (2.2).

Since ψ is non-decreasing, it is bounded.

Remark 5. Note that, under Assumption (v), ε(t) ≤ Ce−γt. Using the fact
that ψ(s) ≤ eλ0s, we deduce from (5.8) that, for all s > 0,

A(N s) ≤ exp

λ0s +

Ce(λ0−γ)s
1 − e−γs

.

This justiﬁes (2.4) in Remark 1.

Step 3: proof of (A2(cid:48)(cid:48))
Applying Step 3 of Section 5.1 with µ1 = ρ and δx = α, we easily obtain

Ç

å

ε(t) = sup

ρ∈M1(E)

(cid:107)Pρ(Xt ∈ · | t < τ∂) − α(cid:107)T V .

Let µ be a probability measure on E. For any s ≥ 0, let us deﬁne µs(·) =
Pµ(Xs ∈ · | s < τ∂). We have (cid:107)µs − α(cid:107)T V ≤ ε(t) and so

Pµs(t − s < τ∂) ≥ Pα(t − s < τ∂) − ε(s) sup
x∈E

Px(t − s < τ∂)

≥ e−λ0(t−s) −

ε(s)
c2(α)

e−λ0(t−s)

35

by (5.6). Since ε(s) decreases to 0, there exists s0 such that ε(s0)/c2(α) =
1/2. Using the Markov property, we deduce that, for any t ≥ s0,

Pµ(t < τ∂) = Pµs0

(t − s0 < τ∂)Pµ(s0 < τ∂)

≥

e−λ0(t−s0)
2

Pµ(s0 < τ∂).

Therefore, by (5.6), we have proved that

for

Pµ(t < τ∂) ≥ c2(µ) sup
x∈E

Px(t < τ∂)

c2(µ) =

1
2

c2(α)eλ0s0Pµ(s0 < τ∂) > 0.

Step 4: construction of the measure ν in (A1)
By (5.4), for any x ∈ E, t ≥ 0 and A ⊂ E measurable,

δxR2t

0,2t(A) = P
(cid:82)

δxRt

0,t

(Xt ∈ A|t < τ∂)

Py(Xt ∈ A)δxRt
Py(t < τ∂)δxRt

0,t(dy)
0,t(dy)

.

E
(cid:82)

E

=

By Step 2, we have

δxR2t

0,2t(A) ≥ c2(α)eλ0t

(cid:90)

E

Py(Xt ∈ A)δxRt

0,t(dy).

We set ν+
t,x = (α − δxRt
(between measures) δxRt

0,t)+ and ν−
t,x = (α − δxRt
0,t ≥ α − ν+
t,x,
(cid:90)

0,t)−. Using the inequality

δxR2t

0,2t(A) ≥ c2(α)α(A) − c2(α)eλ0t

Py(Xt ∈ A | t < τ∂)Py(t < τ∂)ν+

t,x(dy).

E

Since ν+

t,x is a positive measure, Step 2 implies again

δxR2t

0,2t(A) ≥ c2(α)α(A) −

= c2(α)α(A) −

≥ c2(α)α(A) −

(cid:90)

E

(cid:90)

E

(cid:90)

E

Py(Xt ∈ A | t < τ∂)ν+

t,x(dy)

δyRt

0,t(A)ν+

t,x(dy)

α(A) + ν−
t,y(A)
(cid:90)

ν+
t,x(dy)

≥

c2(α) − ν+

t,x(E)

α(A) −

ν−
t,y(A)ν+

t,x(dy).

E

Ä
36
ä

Ä

ä

(The measurability of ν−
of the measure ν−
ν+
t,x = (α − δxRt

0,t)+ ≤ α. Therefore

t,y(A) with respect to y is ensured by the construction
t,x(E) ≤ ε(t). Moreover

t,y.) By (2.2), for all x ∈ E, ν+

δxR2t

0,2t(A) ≥ (c2(α) − ε(t)) α(A) −

(cid:90)

E

ν−
t,y(A)α(dy).

Since ν−

t,y(E) ≤ ε(t), we have

(c2(α) − ε(t)) α(·) −

(cid:90)

E

ν−
t,y(·)α(dy)

(E)

+

Å

≥ (c2(α) − ε(t)) α(E) −

≥ c2(α) − 2ε(t) > 0

ã

(cid:90)

E

ν−
t,y(E)α(dy)

for t = t0 large enough. For such t0, we deduce that (A1) holds for

ν =

(c2(α) − ε(t0)) α(·) − (cid:82)

(c2(α) − ε(t0)) α(·) − (cid:82)

t0,y(·)α(dy)

E ν−
t0,y(·)α(dy)

E ν−

+

.

+
(E)

5.3 Proof of Corollary 2.2

Ä

ä

Assume that the hypotheses of Theorem 2.1 are satisﬁed and let µ1, µ2 be
two probability measures and t ≥ 0. Without loss of generality, we assume
that Pµ1(t < τ∂) ≥ Pµ2(t < τ∂) and prove that

Ä

ä

(cid:107)Pµ1 (Xt ∈ · | t < τ∂) − Pµ2 (Xt ∈ · | t < τ∂)(cid:107) ≤

(1 − c1c2)(cid:98)t/t0(cid:99)
c2(µ1)

(cid:107)µ1 − µ2(cid:107)T V .

Using the relation

µ1Pt = (µ1 − (µ1 − µ2)+)Pt + (µ1 − µ2)+Pt,

the similar one for µ2Pt and µ1 − (µ1 − µ2)+ = µ2 − (µ2 − µ1)+, we can write

µ1Pt
µ1Pt1E

−

µ2Pt
µ2Pt1E

= α1Pt − α2Pt,

(5.9)

where α1 and α2 are the positive measures deﬁned by

α1 =

(µ1 − µ2)+
µ1Pt1E

37

and

α2 =

(µ2 − µ1)+
µ2Pt1E

+

1
µ2Pt1E

−

1
µ1Pt1E

× (µ1 − (µ1 − µ2)+) .

We immediately deduce from(5.9), that α1Pt1E = α2Pt1E, so that

(cid:107)α1Pt − α2Pt(cid:107)T V = α1Pt1E

Å

(cid:13)
(cid:13)
(cid:13)
(cid:13)

ã
α1
Pt −
α1Pt1E

α2
α2Pt1E

Pt

(cid:13)
(cid:13)
(cid:13)
(cid:13)T V

≤ 2(1 − c1c2)(cid:98)t/t0(cid:99)α1Pt1E.

Since

α1Pt1E =

(µ1 − µ2)+Pt1E
µ1Pt1E

≤ (µ1 − µ2)+(E)

supρ∈M1(E) ρPt1E
µ1Pt1E

≤

(cid:107)µ1 − µ2(cid:107)T V
2c2(µ1)

by deﬁnition of c2(µ1), the proof of Corollary 2.2 is complete.

5.4 Proof of Proposition 2.3

Step 1: Existence of η.
For all x ∈ E and t ≥ 0, we set

ηt(x) =

Px(t < τ∂)
Pα(t < τ∂)

= eλ0tPx(t < τ∂).

By the Markov property

ηt+s(x) = eλ0(t+s)Ex (1t<τ∂

PXt(s < τ∂))

= ηt(x)Ex (ηs(Xt) | t < τ∂) .

By (A2(cid:48)(cid:48)), (cid:82)
M1(E). Therefore, by (2.1),

E ηs(y)ρ(dy) is uniformly bounded by 1/c2(α) in s and in ρ ∈

|Ex (ηs(Xt) | t < τ∂) − α(ηs)| ≤

C
c2(α)

e−γt.

Since, α(ηs) = 1, we obtain

|ηt+s(x) − ηt(x)| ≤

sup
x∈E

C

c2(α)2 e−γt.

38

That implies that (ηt)t≥0 is a Cauchy family for the uniform norm and hence
converges uniformly to a bounded limit η. By Lebesgue’s theorem, α(η) = 1.
It only remains to prove that η(x) > 0 for all x ∈ E. This is an immediate

consequence of (A2(cid:48)(cid:48)).

Step 2: Eigenfunction of the inﬁnitesimal generator.
We prove now that η belongs to the domain of the inﬁnitesimal generator L
of the semi-group (Pt)t≥0 and that

Lη = −λ0η.

(5.10)

For any h > 0, we have by the dominated convergence theorem and Step 1,

Phη(x) = Ex (η(Xh)) = lim
t→∞

Ex (PXh(t < τ∂))
Pα(t < τ∂)

.

We have Pα(t < τ∂) = e−λ0hPα(t + h < τ∂). Hence, by the Markov property,

Phη(x) = lim
t→∞

e−λ0h

Px(t + h < τ∂)
Pα(t + h < τ∂)

= e−λ0hη(x).

Since η is uniformly bounded, it is immediate that

Phη − η
h

(cid:107)·(cid:107)∞−−−→
h→0

−λ0η.

By deﬁnition of the inﬁnitesimal generator, this implies that η belongs to
the domain of L and that (5.10) holds.

5.5 Proof of Corollary 2.4

Since Lf = λf , we have Ex(f (Xt)) = Ptf (x) = eλtf (x). When f (∂) (cid:54)= 0,
the left hand side converges to f (∂), which does not depend on x and thus
λ = 0 and f is a constant. So let us assume that f (∂) = 0. By property (v),

Ptf (x)
Pt1E(x)

− α(f ) −−−−→
t→+∞

0

uniformly in x ∈ E and exponentially fast. Assume ﬁrst that α(f ) (cid:54)= 0, then
by Proposition 2.3,

e(λ+λ0)tf (x)
η(x)

−−−−→
t→+∞

α(f ), ∀x ∈ E.

39

We deduce that λ = −λ0 and f (x) = α(f )η(x) for all x ∈ E ∪ {∂}. Assume
ﬁnally that α(f ) = 0, then

c2(α)e(γ+λ+λ0)t ≤

eγtPtf (x)
Pt1E(x)

, ∀x ∈ E,

where the right hand side is bounded by property (v). Thus γ + λ + λ0 ≤ 0.

6 Q-process: proofs of the results of Section 3

We ﬁrst prove Theorem 3.1 in Subsection 6.1 and then Theorem 3.2 in
Subsection 6.2.

6.1 Proof of Theorem 3.1

Step 1: existence of the Q-process Qx and expression of its transition kernel.
We introduce Γt = 1t<τ∂ and deﬁne the probability measure

QΓ,x

t =

Γt
Ex (Γt)

Px,

so that the Q-process exists if and only if QΓ,x
t → ∞. We have by the Markov property

t

admits a proper limit when

Ex (Γt | Fs)
Ex (Γt)

=

1s<τ∂

PXs (t − s < τ∂)
Px (t < τ∂)

.

By Proposition 2.3, this is uniformly bounded and converges almost surely
to

Ms := 1s<τ∂ eλ0s η(Xs)
η(x)

.

By the dominated convergence Theorem, we obtain that

Ex (Ms) = 1.

t

By the penalisation’s theorem of Roynette, Vallois and Yor [28, Theo-
rem 2.1], these two conditions imply that M is a martingale under Px and
that QΓ,x
(Λs) converges to Ex (Ms1Λs) for all Λs ∈ Fs when t → ∞. This
means that Qx is well deﬁned and
dQx
dPx Fs

= Ms.

40

In particular, the transition kernel of the Q-process is given by

˜p(x; t, dy) = eλ0t η(y)
η(x)

p(x; t, dy).

Let us now prove that (Qx)x∈E deﬁnes a Markov process, that is

EQx (f (Xt) | Fs) = EQx (f (Xt) | Xs) ,

for all s < t and all f ∈ B(E). One easily checks from the deﬁnition of the
conditional expectation that

MsEQx (f (Xt) | Fs) = Ex (Mtf (Xt) | Fs)

By deﬁnition of Mt and by the Markov property of Px, we deduce that

MsEQx (f (Xt) | Fs) = Ex(Mtf (Xt) | Xs).

Since Ex (Mtf (Xt) | Xs) = MsEQx (f (Xt) | Xs), this implies the Markov
property for the Q-process. The same proof gives the strong Markov prop-
erty of X under (Qx)x∈E provided that X is strong Markov under (Px)x∈E.

This concludes parts i) and ii) of Theorem 3.1.

Step 2: exponential ergodicity of the Q-process.
Let us ﬁrst check that β is invariant for X under Q. By (2.5) and (3.1), we
have for all t ≥ 0 and ϕ ∈ B(E)

α(η ˜Ptϕ) = eλ0tα(Pt(ηϕ)) = α(ηϕ).

Since η is bounded, β is well deﬁned and is an invariant distribution for X
under Q.

By (5.1) and the semi-group property of (RT

s,t)s,t, we have for all µ1, µ2 ∈

M1(E) and all t ≤ T

(cid:13)
(cid:13)µ1RT
(cid:13)

0,t − µ2RT
0,t

(cid:13)
(cid:13)
(cid:13)T V

≤ (1 − c1c2)(cid:98)t/t0(cid:99)(cid:107)µ1 − µ2(cid:107)T V .

By deﬁnition of RT

0,t and by dominated convergence when T → ∞, we obtain

(cid:107)Qµ1(Xt ∈ ·) − Qµ2(Xt ∈ ·)) (cid:107)T V ≤ (1 − c1c2)(cid:98)t/t0(cid:99)(cid:107)µ1 − µ2(cid:107)T V .

Taking µ2 = β, this implies that X is exponentially ergodic under Q with
unique invariant distribution β.

41

6.2 Proof of Theorem 3.2

Step 1: computation of ˜Lw and a ﬁrst inclusion in (3.2).
Let us ﬁrst show that

D( ˜Lw) ⊃

f ∈ B(E), ηf ∈ D(Lw) and

Lw(ηf )
η

is bounded

.

Let f belong to the set in the r.h.s. of the last equation. We have

®
˜Phf − f
h

=

eλ0h
η

Ph(ηf ) − ηf
h

+ f

eλ0h − 1
h

.

´

(6.1)

So, obviously,

˜Phf −f
h

converges pointwise to ˜Lwf . By [15, I.1.15.C],

Pt(ηf ) − ηf =

(cid:90) t

0

PsLw(ηf )ds.

Since |Lw(ηf )| ≤ Cη for some constant C > 0 and Psη = eλ0sη, we obtain

|Pt(ηf ) − ηf | ≤ C

eλ0t − 1
λ0

η.

Therefore the r.h.s. of (6.1) is uniformly bounded. Finally, ˜Lwf is the
b.p.–limit of

.

˜Phf −f
h

It only remains to check that b.p.-lim ˜Ph ˜Lwf = ˜Lwf . Since ˜Lwf is

bounded, we only have to prove the pointwise convergence. We have

˜Ph ˜Lwf = λ0 ˜Phf + ˜Ph

Lw(ηf )
η

= λ0 ˜Phf +

eλ0h
η

PhLw(ηf )

where the last equality comes from (3.1). Since ηf ∈ D(Lw), the pointwise
convergence is clear.
Step 2: the second inclusion in (3.2).
Let f ∈ D( ˜Lw). We have b.p.–convergence in (6.1) and, since η and f are
bounded, Ph(ηf )−ηf
b.p.–converges to some limit g ∈ B(E ∪ {∂}) (recall that
by convention ηf (∂) = 0) such that

h

g = η ˜Lwf − λ0ηf.

Let us check that b.p.-lim Phg = g. Since g is bounded, we only have to
prove the pointwise convergence. We have

Phg = Ph(η ˜Lwf ) − λ0Ph(ηf ) = ηe−λ0h ˜Ph ˜Lwf − λ0Ph(ηf ),

42

by (3.1). Since f ∈ D( ˜Lw), the ﬁrst term converges pointwise η ˜Lwf . The
second term converges to −λ0ηf since we have proved the b.p.–convergence
of Ph(ηf )−ηf

. We deduce that

h

b.p.- lim
h→0

Ph(g) = η ˜Lwf − λ0ηf = g.

Thus ηf ∈ D(Lw) and Lw(ηf ) = η ˜Lwf − λ0ηf , so that |Lw(ηf )| ≤ Cη for
some constant C > 0.
Step 3: characterization of ( ˜Pt) by ˜Lw
We assume that E is a topological space and that E is the Borel σ-ﬁeld. By
[15, Thm II.2.3], the result follows if ( ˜Pt) is stochastically continuous, i.e.,
for all open set U ⊂ E and all x ∈ U ,

˜Ph1U (x) −−−→
h→0

0.

By (3.1), we have

˜Pt1U c(x) =

eλ0t
η(x)

Pt(η1U c)(x) ≤

eλ0t(cid:107)η(cid:107)∞
η(x)

Pt(1U c)(x).

The results follows from the assumption (3.3).

References

[1] K. B. Athreya and P. E. Ney. Branching processes. Springer-Verlag,
New York, 1972. Die Grundlehren der mathematischen Wissenschaften,
Band 196.

[2] F. Bachoc, A. Bachouch, and L. Lenˆotre. Hasting-Metropolis algorithm
on Markov chains for small-probability estimation. Preprint, 2014.

[3] A. N. Borodin and P. Salminen. Handbook of Brownian motion—facts
and formulae. Probability and its Applications. Birkh¨auser Verlag,
Basel, second edition, 2002.

[4] P. Cattiaux, P. Collet, A. Lambert, S. Mart´ınez, S. M´el´eard, and
J. San Mart´ın. Quasi-stationary distributions and diﬀusion models in
population dynamics. Ann. Probab., 37(5):1926–1969, 2009.

[5] P. Cattiaux and S. M´el´eard. Competitive or weak cooperative stochastic
lotka-volterra systems conditioned to non-extinction. J. Math. Biology,
60(6):797–829, 2010.

43

[6] J. A. Cavender. Quasi-stationary distributions of birth-and-death pro-

cesses. Adv. Appl. Probab., 10(3):570–586, 1978.

[7] N. Champagnat and S. M´el´eard.

Invasion and adaptive evolution
for individual-based spatially structured populations. J. Math. Biol.,
55(2):147–188, 2007.

[8] N. Champagnat and D. Villemonais. Exponential convergence to quasi-
stationary distribution for one-dimensional and multi-dimensional dif-
fusions. In progress, 2014.

[9] B. Cloez and M.-N. Thai. Quantitative results for the Fleming-Viot

particle system in discrete space. ArXiv e-prints, Dec. 2013.

[10] P. Collet, S. Martinez, S. M´el´eard, and J. San Martin. Quasi-stationary
distributions for structured birth and death processes with mutations.
Probability Theory and Related Fields, 151:191–231, 2011.

[11] P. Collet, S. Mart´ınez, and J. San Mart´ın. Quasi-stationary distribu-
tions. Probability and its Applications (New York). Springer, Heidel-
berg, 2013. Markov chains, diﬀusions and dynamical systems.

[12] J. N. Darroch and E. Seneta. On quasi-stationary distributions in ab-
sorbing discrete-time ﬁnite Markov chains. J. Appl. Probability, 2:88–
100, 1965.

[13] J. N. Darroch and E. Seneta. On quasi-stationary distributions in
absorbing continuous-time ﬁnite Markov chains. J. Appl. Probability,
4:192–196, 1967.

[14] R. Dautray and J.-L. Lions. Mathematical analysis and numerical
methods for science and technology. Vol. 6. Springer-Verlag, Berlin,
1993. Evolution problems. II, With the collaboration of Claude Bardos,
Michel Cessenat, Alain Kavenoky, Patrick Lascaux, Bertrand Mercier,
Olivier Pironneau, Bruno Scheurer and R´emi Sentis, Translated from
the French by Alan Craig.

[15] E. B. Dynkin. Markov processes. Vols. I, II, volume 122 of Trans-
lated with the authorization and assistance of the author by J. Fabius,
V. Greenberg, A. Maitra, G. Majone. Die Grundlehren der Mathema-
tischen Wissenschaften, B¨ande 121. Academic Press Inc., Publishers,
New York, 1965.

44

[16] S. N. Ethier and T. G. Kurtz. Markov processes. Wiley Series in
Probability and Mathematical Statistics: Probability and Mathemati-
cal Statistics. John Wiley & Sons Inc., New York, 1986. Characteriza-
tion and convergence.

[17] P. A. Ferrari, H. Kesten, S. Martinez, and P. Picco. Existence of quasi-
stationary distributions. A renewal dynamical approach. Ann. Probab.,
23(2):501–521, 1995.

[18] P. Good. The limiting behavior of transient birth and death processes
conditioned on survival. J. Austral. Math. Soc., 8:716–722, 1968.

[19] S. Karlin and J. L. McGregor. The diﬀerential equations of birth-and-
death processes, and the Stieltjes moment problem. Trans. Amer. Math.
Soc., 85:489–546, 1957.

[20] R. Knobloch and L. Partzsch. Uniform conditional ergodicity and in-

trinsic ultracontractivity. Potential Analysis, 33:107–136, 2010.

[21] M. Ledoux. The concentration of measure phenomenon, volume 89 of
Mathematical Surveys and Monographs. American Mathematical Soci-
ety, Providence, RI, 2001.

[22] J. Littin C. Uniqueness of quasistationary distributions and discrete
spectra when ∞ is an entrance boundary and 0 is singular. J. Appl.
Probab., 49(3):719–730, 2012.

[23] S. Martinez, J. San Martin, and D. Villemonais. Existence and unique-
ness of a quasi-stationary distribution for Markov processes with fast
return from inﬁnity. J. Appl. Probab., 2013. to appear.

[24] S. M´el´eard and D. Villemonais. Quasi-stationary distributions and pop-

ulation processes. Probability Surveys, 2012. To appear.

[25] S. Meyn and R. Tweedie. Markov chains and stochastic stability. Cam-

bridge University Press New York, NY, USA, 2009.

[26] R. G. Pinsky. On the convergence of diﬀusion processes conditioned to
remain in a bounded region for large time to limiting positive recurrent
diﬀusion processes. Ann. Probab., 13(2):363–378, 1985.

[27] L. C. G. Rogers and D. Williams. Diﬀusions, Markov processes, and
martingales. Vol. 1. Cambridge Mathematical Library. Cambridge Uni-
versity Press, Cambridge, 2000. Foundations, Reprint of the second
(1994) edition.

45

[28] B. Roynette, P. Vallois, and M. Yor. Some penalisations of the Wiener

measure. Jpn. J. Math., 1(1):263–290, 2006.

[29] E. Seneta and D. Vere-Jones. On quasi-stationary distributions in
discrete-time Markov chains with a denumerable inﬁnity of states. J.
Appl. Probab., 3:403–434, 1966.

[30] E. A. van Doorn. Quasi-stationary distributions and convergence to
quasi-stationarity of birth-death processes. Adv. in Appl. Probab.,
23(4):683–700, 1991.

[31] E. A. van Doorn. Conditions for the existence of quasi-stationary dis-
tributions for birth-death processes with killing. Stochastic Process.
Appl., 122(6):2400–2410, 2012.

[32] E. A. van Doorn and P. K. Pollett. Quasi-stationary distributions for
discrete-state models. European J. Oper. Res., 230(1):1–14, 2013.

[33] D. Villemonais. General approximation method for the distribution of
markov processes conditioned not to be killed. ESAIM: Probability and
Statistics, eFirst, 2 2014.

[34] A. M. Yaglom. Certain limit theorems of the theory of branching ran-

dom processes. Doklady Akad. Nauk SSSR (N.S.), 56:795–798, 1947.

[35] A. Zoia, E. Dumonteil, and A. Mazzolo. Collision densities and mean
residence times for d-dimensional exponential ﬂights. Phys. Rev. E,
83:041137, Apr 2011.

46

