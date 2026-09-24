ELSEVIER Discrete Mathematics 148 (1996) 265-286

# **On the combinatorial structure of 3N + 1 predecessor sets**

## G/inther Wirsching 1

*Katholische Universitiit Eichstiitt, Mathematisch-Geographische Fakultiit, Ostenstrasse 26-28, D-85071 Eiehstiitt, Germany* 

Received 21 October 1992; revised 4 May 1994

#### **Abstract**

The 3n + 1 predecessor set ~(a) of an integer a consists of all integers n whose iterates *Ti(n)* eventually hit a, where T is the 3n + 1 function defined by *T(n) = n/2* if n is even, *T(n)* = (3n + 1)/2 if n is odd. This paper gives a representation of the sets ~(a) by certain sets of finite integer sequences and studies their combinatorial structure. The notion of small sequences is introduced and explored in connection with the sets ~(a). We also investigate an averaging and approximation heuristics based on small sequences.

## **O. Introduction**

*The 3n + 1 .function* is given by

$$T(n) := \begin{cases} \frac{1}{2}n, & \text{if } n \text{ is even,} \\ \frac{1}{2}(3n+1), & \text{if } n \text{ is odd,} \end{cases}$$
 (0.1)

and the 3n+ 1 *conjecture* asserts that every natural number a has some iterate *Ti(a) =*  1. A survey of results on this problem and generalizations of it appears in Lagarias [5], and more recent literature on this topic is reviewed in [6].

This paper studies the combinatorial structure of 3n ÷ 1 predecessor sets

$$\mathscr{P}(a) := \{ n \in \mathbb{Z} : a = T^k(n) \text{ for some } k \geqslant 0 \}$$

for noncyclic integers a. This is done through a representation of ~(a) as a set of certain "admissible" finite sequences of nonnegative integers, each of which serves as a description of the "history" *n, T(n) ..... Tk(n) = a* of some point n E ~(a) until its iterates hit a. Each element of such an admissible sequence associated to n E ~(a) counts the number of consecutive iterates *Ti(n) - 0* mod 2, whereas the admissible

**i** E-mail: guenther.wirsching@ku-eichstaett.de.

sequence itself has p + 1 elements if the iterates of n achieve exactly p times a value *Ti(n)* --- 1 mod 2 before they hit a.

In Section 1, the necessary calculations for the combinatorial representation of ~(a) are worked out, and some relations to previous work on the 3n ÷ 1 problem are given. Section 2 introduces the notion of "small sequences" which leads to something like a combinatorial base of the set of admissible sequences with respect to a noncyclic integer a.

The notion of small sequences is explored further in Section 3. We give an averaging and approximation heuristics based on that notion, which reveals relations of the combinatorial structure of 3n + 1 predecessor sets to the combinatorics of distribution of balls into constrained ums. Furthermore, we find that density considerations of 3n ÷ 1 predecessor sets are related to the asymptotic behaviour at the origin of a certain smooth function on the unit interval.

### **1. Admissible sequences**

To analyse the transformation T defined in (0.I) more closely, consider the set of finite sequences of nonnegative integers (just called *sequences* in the sequel),

$$\mathscr{F} := \{(\alpha_0, \ldots, \alpha_n) : \mu \in \mathbb{N}_0, \alpha_0, \ldots, \alpha_n \in \mathbb{N}_0\}$$

and define for s = (a0 ..... al~)

the length: 
$$\ell(s) := \mu \pmod{\mu + 1}$$
,  
the absolute value:  $|s| := \alpha_0 + \dots + \alpha_{\mu}$ ,  
and the norm:  $||s|| := |s| + \ell(s)$ . (1.1)

In addition, the operators

$$v_{+}(q) := 2q, \quad v_{-}(q) := \frac{2}{3}q - \frac{1}{3} \quad \text{for } q \in \mathbb{Q}$$

are needed. To a sequence s = (a0 ..... at, ) C ~, associate the operator

$$v_s := v_+^{\alpha_0} \circ (v_- \circ v_+^{\alpha_1}) \circ \cdots \circ (v_- \circ v_+^{\alpha_{\mu}}). \tag{1.2}$$

As *vs(q)* makes sense for any rational number q and any sequence s E ~, it is useful to bear in mind that, for a given integer a, we are especially interested in the sequences s which render *Vs(a)* an integer.

It is not difficult to explicate the effect of such an operator:

**Lemma 1.1.** Let 
$$q \in \mathbb{Q}$$
 and  $s = (\alpha_0, ..., \alpha_{\mu}) \in \mathcal{F}$ . Then

$$v_s(q) = c(s) \cdot q - r(s),$$

*where* 

$$c(s) := \frac{2^{\|s\|}}{3^{\ell(s)}}, \quad r(s) := \sum_{k=0}^{\mu-1} \frac{2^{k+\alpha_0+\cdots+\alpha_k}}{3^{k+1}}.$$

The numbers *c(s)* and *r(s)* are called *coefficient* and *remainder* of s, respectively.

Proof. (Induction on l t -- ((s)). If # = 0, that is s = (ct0), then *vs(q) = 2~°q = c(s).q;*  the sum in the formula for *r(s)* is empty, hence *r(s) = O.* 

Now let s = (ct0 ..... ~) and s' = (~0 ..... ~i,-I ). Then, using the induction hypothesis,

$$v_{s}(q) = v_{s'} \circ \left(v_{-} \circ v_{+}^{\alpha_{\mu}}\right)(q) = v_{s'} \left(\frac{2}{3} \cdot 2^{\alpha_{\mu}} q - \frac{1}{3}\right)$$

$$= c(s') \left(\frac{2^{1+\alpha_{\mu}}}{3} q - \frac{1}{3}\right) - r(s') = \frac{2^{\|s'\|+1+\alpha_{\mu}}}{3^{\ell(s')+1}} q - \left(r(s') + \frac{2^{\|s'\|}}{3^{\ell(s')+1}}\right).$$

Observing that **I]s][ = [Is'l] + 1 + ~l, and ((s) = ((s') + l,** and evaluating

$$r(s') + \frac{2^{\|s'\|}}{3^{\ell(s')+1}} = \sum_{k=0}^{\mu-2} \frac{2^{k+\alpha_0+\cdots+\alpha_k}}{3^{k+1}} + \frac{2^{\mu-1+\alpha_0+\cdots+\alpha_{\mu-1}}}{3^{\mu}} = r(s),$$

the result follows. []

Lemma 1.1 is just a reversed form of Proposition 4 in [l ].

The definition of the operators vs associated to a sequence s E ~ induces a certain composition and an order relation on the set of sequences: if s = (~0 ..... :tu) and t = (fl0 ..... flu), their *concatenation* is given by

$$s \cdot t := (\alpha_0, \ldots, \alpha_{\mu-1}, \alpha_{\mu} + \beta_0, \beta_1, \ldots, \beta_{\nu})$$

such that

$$v_{s\cdot t}=v_s\circ v_t.$$

Obviously, there is a neutral element n -- (0), and also left and right cancellation are valid,

$$t \cdot r = t \cdot s \Rightarrow r = s, \qquad t \cdot r = s \cdot r \Rightarrow t = s.$$

Length, absolute value, and norm are additive,

$$\ell(s \cdot t) = \ell(s) + \ell(t), \qquad |s \cdot t| = |s| + |t|, \qquad ||s \cdot t|| = ||s|| + ||t||,$$

and coefficient and remainder fulfill

$$\begin{pmatrix} c(s \cdot t) \, r(s \cdot t) \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} c(s) \, r(s) \\ 0 & 1 \end{pmatrix} \cdot \begin{pmatrix} c(t) \, r(t) \\ 0 & 1 \end{pmatrix}.$$

The order relation defined by

$$t \leqslant s :\iff$$
 there is an  $r \in \mathscr{F}$  such that  $s = r \cdot t$  (1.3)

is transitive and reflexive.

A sequence s is called *admissible with respect to* a E ?7 if *vt(a)* E 77 for any sequence t satisfying t ~ s. Given a E 77, we use the notation

$$\mathscr{E}(a) := \{ s \in \mathscr{F} : s \text{ admissible w.r.t. } a \}.$$

If s E ~f(a), we say that *vs(a)* is a predecessor of *a alon9 the sequence s,* or that s is *associated to* the predecessor *vs(a).* 

Admissible sequences w.r.t, a describe the possible predecessors of a in a 3n + 1 process. To be more precise, we give a couple of lemmas.

**Lemma** 1.2. *Let a E 77 and s E g(a). Then* TIIsll *(vs(a)) = a.* 

Proof. (Induction on Ilsll). If IIsll = 0 then s = (0), and there is nothing to prove. Now suppose that s --- (s0 ..... ~u) # (0). Then s can be written as a concatenation s = t. s' such that Iltll -- 1 and IIs'll = Ilsl[ - 1.

*Case* 1:c~0 = 0. This implies t = (0,0) and s I = (~l ..... ~u), which means

$$v_t = v_- \Rightarrow v_s = v_- \circ v_{s'}.$$

s admissible w.r.t. 
$$a \Longrightarrow v_s(a) \in \mathbb{Z}$$
 and  $s'$  admissible w.r.t.  $a$ , since  $s' \leqslant s$ 

$$\Longrightarrow v_-(v_{s'}(a)) \in \mathbb{Z} \text{ and } T^{\|s'\|}(v_{s'}(a)) = a, \tag{1.4}$$

the last assertion being the induction hypothesis. By definition of v\_,

$$v_{-}(y) \in \mathbb{Z} \iff y \equiv 2 \mod 3.$$
 (1.5)

Therefore, putting y := *Vs,(a),* (1.4) implies y = 3n + 2. Hence *v\_(y)* = 2n + 1, and (0.1) gives

$$T(v_{-}(y)) = \frac{1}{2}(3v_{-}(y) + 1) = y.$$

This, in turn, proves

$$T^{\|s\|}(v_s(a)) = T^{\|s'\|} \circ T(v_-(v_{s'}(a))) = T^{\|s'\|}(v_{s'}(a)) = a.$$

*Case* 2:s0 > 0. This means t = (1) and s ~ -- (co0 - 1,~l ..... ~u), and thus *vt = v+.*  Since s r is admissible **w.r.t, a,** the induction hypothesis implies again *Tlls'll(vs,(a)) = a.*  Similar to the first case, we see that *vs(a) = vt (vs,(a)) = 2Vs,(a)* is even, whence one can use **(0.1)** to obtain again the equation

$$T^{\|s\|}(v_s(a)) = T^{\|s'\|} \circ T(2v_{s'}(a)) = T^{\|s'\|}(v_{s'}(a)) = a. \quad \Box$$

An integer a is called *noncyclic* if it occurs exactly once in its own 3n 4- 1 trajectory #-(a), that is, if *Tn(a) # a* for any n E ~.

Lemma 1.3. *Let a E 7/ be noncyclic and let s,t E g(a), s ¢ t. Then Vs(a) ¢* vt(a).

Proof. Suppose *vs(a) = vt(a)* =: y. Then, by Lemma 1.1, *TIIsll(y)* = TIItll(y) = a.

*Case* 1:I1~11--Iltll. Using induction on I[sll it is straightforward to prove s = t. *Case* 2: II~lI ~ Iltll. Changing notation if necessary, assume that Ilsll < I[tll. Since a = THsll(y), one concludes immediately

$$a = T^{\|t\|}(y) = T^{\|t\| - \|s\|} \circ T^{\|s\|}(y) = T^{\|t\| - \|s\|}(a).$$

This conflicts with the assumption that a is noncyclic. []

Thus, for a E 7/ noncyclic, the "evaluation" map

$$\varepsilon^a: \mathscr{E}(a) \to \mathscr{P}(a), \qquad s \mapsto v_s(a)$$
 (1.6)

is bijective. In view of the applications in the next section we need a filtered version of these maps. To be explicit, denote

$$\mathcal{P}_n(a) := \left\{ y \in \mathcal{P}(a) : 2^{n-1} a < y \le 2^n a \right\},\$$

$$\mathcal{E}_n(a) := \left\{ s \in \mathcal{E}(a) : 2^{n-1} < c(s) \le 2^n \right\}.$$
(1.7)

Lemma 1.4. *Let a, n E ~. Then there is a map* 

$$i_n^a:\mathscr{E}_n(a)\to\mathscr{P}_n(a)$$

*which is injective if a is noncyclic.* 

Proof. If s E *gn(a)* then, by Lemma 1.1,

$$v_s(a) = c(s) \cdot a - r(s) \le c(s) \cdot a \le 2^n a$$

since *r(s)>10.* Thus there exists exactly one integer 9~ ~> 0 such that

$$2^{n-1}a < 2^{g_s}v_s(a) \leqslant 2^n a. \tag{1.8}$$

Now put

$$u_n^{\prime\prime}(s) := 2^{g_s} v_s(a).$$
 (1.9)

To see injectivity, let *s,t E 8,(a)* and suppose z~(s) = z~(t). Consequently, by (1.9),

$$v_{(g_s)\cdot s}(a) = 2^{g_s}v_s(a) = 2^{g_t}v_t(a) = v_{(g_t)\cdot t}(a).$$

If a is noncyclic this implies by Lemma 1.3

$$(g_s) \cdot s = (g_t) \cdot t. \tag{1.10}$$

Now it follows

$$2^{g_s}c(s)=c((g_s)\cdot s)=c((g_t)\cdot t)=2^{g_t}c(t)\Longrightarrow c(s)=2^{g_t-g_s}c(t).$$

Because 2 "-1 < *c(s),c(t)~2",* this means *9t = 9s,* which gives by left cancellation of (1.10) the desired relation s = t. []

There is a slight difference between the evaluation map e a of (1.6) and the maps z a of Lemma 1.4, and things would look nicer if

$$i_n^a = \varepsilon^a \mid_{\mathscr{E}(a)}$$
 for any  $a, n \in \mathbb{N}$ , a noncyclic. (1.11)

Clearly, statement (1.11) would be false if a were cyclic. To include cyclic numbers, call a sequence *s E 8(a) minimal* if

$$v_{s'}(a) = v_s(a) \Longrightarrow s \leqslant s',$$

and denote by J¢'(a)c 8(a) the set of minimal admissible sequences w.r.t.a. Now a completely satisfactory refinement of (1.11 ) would be

$$i_n^a \mid_{\mathscr{E}_n(a) \cap \mathscr{M}(a)} = \varepsilon^a \mid_{\mathscr{E}_n(a) \cap \mathscr{M}(a)} \quad \text{for any } a, n \in \mathbb{N}.$$
 (1.12)

But this is a rather strong statement. In fact, (1.12) is logically stronger than the *coefficient stoppin9 time conjecture* due to Terras [7].

For n E I~, Terras defines the *stoppin9 time* 

$$\chi(n) := \inf \{ k \in \mathbb{N} : T^k(n) < n \} \text{ with } \inf \emptyset := \infty,$$

and the *z-stoppin9 time* (later called *coefficient stoppin9 time* by Lagarias [5])

$$\tau(n) := \inf \left\{ k \in \mathbb{N} : \lambda_k(n) < 1 \right\},\,$$

where 2k(n) = 2-k3 u, and/t denotes the number of steps of the form *T(x)* = ½(3x+ 1) during the 3n + 1 process *Tk(n) = T o ... o T(n).* Now Conjecture 2.9 of [7], which Lagarias calls the *coefficient stoppin9 time conjecture,* reads

$$\tau(n) = \chi(n)$$
 holds for all integers  $n \ge 2$ . (1.13)

Since the set defining x(n) is a subset of the set defining *z(n),* one can infer that *T(n)<~g(n )* [7]. Note that 2k(n) is intimately connected with the coefficients *c(s)* of Lemma 1.1: if *s E g~(Tk(n))* is the (uniquely existing) sequence s of norm k satisfying *vs(Tk(n)) = n* then

$$\lambda_k(n) = 2^{-k} 3^{\mu} = \frac{3^{\ell(s)}}{2^{\|s\|}} = \frac{1}{c(s)}.$$

**Proposition** 1.5. *Suppose* (1.12) *is true. Then the coefficient stoppin9 time conjecture*  (1.13) *holds also.* 

Proof. To prove (1.13), it suffices to show that

$$T^{\tau(n)} < n \text{ for any } n \in \mathbb{N}.$$

To this end, fix n E N and denote a := *T~")(n).* Then there is a sequence s E J#(a) such that

$$n = v_s(a)$$
 and  $\lambda_{\tau(n)}(n) = \frac{1}{c(s)}$ . (1.14)

Since 2~(n)(n) < 1, this means *c(s)* > 1, whence there is an integer n>~l such that s ~ ~,(a).

Now (1.12) implies by (1.9) that *gs* = 0. By (1.8), it follows that *Vs(a) > 2"-la>~a*  whence, by (1.14) and the choice of a,

$$T^{\tau(n)}(n) = a < v_s(a) = n. \quad \Box$$

In the remaining part of this section, a characterization of the numbers a E 7/ with respect to which a given sequence s is admissible is developed.

Lemma 1.6. *Let s E ~ and a E Z. Then* 

s admissible w.r.t. 
$$a \iff v_s(a) \in \mathbb{Z}$$
.

Proof. The implication =~ is immediate.

To prove ¢=, suppose *vs(a)* E 7/ and choose a sequence t ~ s. Then Lemma 1.1 implies

$$v_t(a) \in \left(\frac{1}{3}\right)^{\ell(t)} \mathbb{Z}.$$

On the other hand, using (1.3) we know that there is a sequence Y satisfying s = Y- t, and (0,1) and Lemma 1.1 yield

$$v_s(a) = v_{\tilde{s}}(v_t(a)) = c(\tilde{s}) v_t(a) - r(\tilde{s}) \Longrightarrow v_t(a) = \frac{3^{\ell(\tilde{s})}}{2^{\|\tilde{s}\|}} (v_s(a) + r(\tilde{s})) \in (\frac{1}{2})^{\|\tilde{s}\|} \mathbb{Z},$$

because 3t(~br(F) is an integer.

Combining these two gives

$$v_t(a) \in \left(\frac{1}{2}\right)^{\|\tilde{s}\|} \mathbb{Z} \cap \left(\frac{1}{3}\right)^{\ell(t)} \mathbb{Z} = \mathbb{Z},$$

where the last equality is due to the fact that 2 I1~11 and 3 tu) are coprime. []

Corollary 1.7. *For any s E o~ there is a unique* y E {0 .... ,3 ~(') - 1 } *such that s admissible w.r.t, a ,,t---> a = y* mod 3 t(').

**Proof.** By Lemma 1.1,

$$v_s(a) = c(s) \cdot a - r(s) = \frac{1}{3\ell(s)} \left( 2^{\|s\|} a - 3^{\ell(s)} r(s) \right).$$

Since  $b := 3^{\ell(s)} r(s)$  is an integer, one concludes using Lemma 1.6:

s admissible w.r.t. 
$$a \iff v_s(a) \in \mathbb{Z} \iff \lambda_s(a) = 2^{\|s\|} a - b \equiv 0 \mod 3^{\ell(s)}$$
.

Because  $2^{||r||}$  and  $3^{\ell(t)}$  are coprime, this congruence has a unique solution  $a \mod 3^{\ell(s)}$ .  $\square$ 

In a sense, this corollary resembles and extends Crandall's lemma 4.3 [2].

#### 2. Small sequences and money changing

Corollary 1.7 characterizes completely the numbers  $x \in \mathbb{Z}$  with respect to which a given sequence is admissible. Moreover, Corollary 1.7 lays the basis for a closer analysis of the set of sequences which are admissible w.r.t. a given number  $a \in \mathbb{Z}$ . This section is devoted to explicate this.

Put

$$\mathscr{S} := \left\{ (\alpha_0, \dots, \alpha_\mu) \in \mathscr{F} : \alpha_i < 2 \cdot 3^{i-1} \text{ for } i = 0, \dots, \mu \right\}$$
 (2.1)

and call the members of  $\mathscr S$  small sequences (note that, for  $(\alpha_0,\ldots,\alpha_\mu)\in\mathscr S$  one has necessarily  $\alpha_0=0$  since the  $\alpha_i$ 's are nonnegative integers). It will be convenient to have the abbreviation

$$\mathscr{S}_{\mu} := \{ s \in \mathscr{S} : \ell(s) = \mu \} \quad \text{for } \mu \geqslant 0.$$
 (2.2)

For later use, we note here that (2.1) implies

$$|s| \le \sum_{i=1}^{\mu} (2 \cdot 3^{i-1} - 1) = 3^{\mu} - 1 - \mu \quad \text{for } s \in \mathcal{S}_{\mu}$$
 (2.3)

There is a canonical mapping

$$\kappa: \mathscr{F} \to \mathscr{S}, \qquad (\beta_0, \dots, \beta_u) \mapsto (0, \alpha_1, \dots, \alpha_u)$$

where  $\alpha_i \equiv \beta_i \mod 2 \cdot 3^{i-1}$ ,  $0 \le \alpha_i < 2 \cdot 3^{i-1}$  for  $i = 1, ..., \mu$ .

**Lemma 2.1.** Let  $s \in \mathcal{F}$  and  $a \in \mathbb{Z}$ . Then

s admissible w.r.t.  $a \iff \kappa(s)$  admissible w.r.t. a.

Proof. (Induction on/~ = ~(s)). # = 0 means s = (So) and x(s) = (0).

s admissible w.r.t. 
$$a \iff a, 2^{\alpha_0}a = v_s(a) \in \mathbb{Z} \iff a = v_{\kappa(s)}(a) \in \mathbb{Z}$$
  
 $\iff \kappa(s)$  admissible w.r.t.  $a$ .

p ~ p+ 1: let s = (~0 ..... ~u+l), t = (c~0 ..... ~,) and r = (0,~+1). Hence s = *t.r,*  r ~ s, and

$$s$$
 admissible w.r.t.  $a \Longleftrightarrow a, v_s(a), v_r(a) \in \mathbb{Z}$  by Lemma 1.6  $\Longleftrightarrow a, v_t(v_r(a)), v_r(a) \in \mathbb{Z}$   $\Longleftrightarrow a \in \mathbb{Z}$  and  $t$  admissible w.r.t.  $v_r(a)$  by Lemma 1.6  $\Longleftrightarrow a \in \mathbb{Z}$  and  $\kappa(t)$  admissible w.r.t.  $v_r(a)$ ,

by the induction hypothesis since ~(t) -- #.

Now, for i -- 1 ..... # + 1, let fli be the unique integer satisfying

$$\alpha_i \equiv \beta_i \bmod 2 \cdot 3^{i-1}, \quad 0 \leqslant \beta_i < 2 \cdot 3^{i-1}. \tag{2.4}$$

Then *x(s)* = (0, ill ..... flu+l) and *x(t) = (O, fll,...,fl~,),* and, with the notation *r'* := (0, fl~+l ), one has *x(s) = x(t). r ~.* Because of the equivalence

$$\kappa(s) = \kappa(t) \cdot r'$$
 admissible w.r.t.  $a \iff \kappa(t)$  admissible w.r.t.  $v_{r'}(a)$ ,

the remaining point of the proof is to show

$$\kappa(t)$$
 admissible w.r.t.  $v_{r'}(a) \iff \kappa(t)$  admissible w.r.t.  $v_{r}(a)$ .

Since, by Lemma 1.7,

*x(t)* admissible w.r.t, z ¢==~ x(t) admissible w.r.t, y for any y - z mod 3 ~',

this amounts to proving that

$$v_{r'}(a) \equiv v_r(a) \bmod 3^{\mu}. \tag{2.5}$$

An easy way to see (2.5) is to observe first that, for *y,z* E 2~ and y = 2 mod 3 (which is by (1.5) equivalent to *v\_(y) E ?7)* 

$$y \equiv z \mod 3^{\mu+1} \iff 2y - 1 \equiv 2z - 1 \mod 3^{\mu+1}$$

$$\iff 3v_{-}(y) \equiv 3v_{-}(z) \mod 3^{\mu+1}$$

$$\iff v_{-}(y) \equiv v_{-}(z) \mod 3^{\mu}. \tag{2.6}$$

By (2.4) for i =/~ + 1 and the fact that 2 2"y' -\_- l mod 3 ~+l, one obtains

$$2^{\alpha_{\mu+1}}a \equiv 2^{\beta_{\mu+1}}a \bmod 3^{\mu+1}$$

which induces by (2.6) the desired congruence

$$v_{r'}(a) = v_{-}(2^{\beta_{\mu+1}}) \equiv v_{-}(2^{\alpha_{\mu+1}}a) = v_{r}(a) \bmod 3^{\mu}.$$

Lemma 2.1 provides a means to calculate the cardinality of the set of all sequences of g(a) associated to the predecessors x of a having exactly m values Ti(x) =- 0 rood 2 before they hit a, formally:

$$\mathscr{A}_m(a) := \left\{ t \in \mathscr{E}(a) : |t| = m \right\}. \tag{2.7}$$

Clearly *~¢m(a)* is finite since, by Lemma 1.1,

$$t \in \mathscr{A}_m(a) \Longrightarrow 2^m(\frac{2}{3})^{\ell(t)}a > v_t(a) \geqslant 1 \Longrightarrow \ell(t) < \frac{m \log 2 + \log a}{\log 3 - \log 2}.$$

Now consider the partitions of a given number m of the special form

$$m = k_0 + k_1 \cdot 2 \cdot 3^0 + k_2 \cdot 2 \cdot 3^1 + \dots + k_{\mu} \cdot 2 \cdot 3^{\mu - 1}. \tag{2.8}$$

If s = (~0 ..... 0~u) is a small sequence and k = (k0 ..... ku) a (/~ + 1)-tuple fulfilling (2.8), the sequence

$$f(s,k) := (\alpha_0 + k_0, \alpha_1 + 2 \cdot 3^0 \cdot k_1, \dots, \alpha_{\mu} + 2 \cdot 3^{\mu-1} \cdot k_{\mu}) \in \mathscr{F}$$

satisfies

$$\kappa(f(s,k)) = s \text{ and } |f(s,k)| = |s| + m.$$
 (2.9)

This makes it reasonable to fix ideas by introducing a notation

$$p_{\mu}(m) := \left| \left\{ (k_0, \dots, k_{\mu}) \in \mathscr{F} : k_0 + \sum_{i=1}^{\mu} 2 \cdot 3^{i-1} \cdot k_i = m \right\} \right| \text{ for } m, \mu \in \mathbb{N}_0.$$
 (2.10)

The numbers p~,(m) have the following vivid interpretation: suppose we are given coins of the/~ + 1 different values

$$1.2 \cdot 3^{0}, 2 \cdot 3^{1}, \dots, 2 \cdot 3^{\mu-1},$$

and assume that of each value sufficient coins have been supplied. Then *pu(m)* is the number of different ways to change a cheque for the value m using only these coins; thereby two paying patterns have to be considered as equal if, for any value ki, the number of coins of value ki is equal in the two paying patterns.

Now the cardinality of the set d~(a) of (2.7) can easily be calculated. To do this, denote the set of sequences of *dm(a)* along which the predecessors of a take exactly m ÷/t iterates to get to a,

$$\mathcal{B}_{m,\mu}(a) := \left\{ t \in \mathcal{A}_m(a) : \ell(t) = \mu \right\},\tag{2.11}$$

and the set of small sequences of length /1 which are admissible w.r.t, a,

$$\mathscr{G}_{\mu}(a) := \{ s \in \kappa(\mathscr{E}(a)) : \ell(s) = \mu \} = \mathscr{S}_{\mu} \cap \mathscr{E}(a). \tag{2.12}$$

With (2.9), one now gets the formula

$$|\mathcal{B}_{m,\mu}(a)| = \sum_{s \in \mathcal{G}_{\mu}(a)} p_{\mu}(m - |s|) \tag{2.13}$$

or, since *,~'m(a) = U~m,l,(a)* and with if(a):= x(g(a)) = Gaily(a),

$$|\mathscr{A}_m(a)| = \sum_{s \in \mathscr{G}(a)} \pi_{\ell(s)}(m - |s|).$$

Lemma 2.2. *Let a E 7/ and Ix >~ 1. Then* 

$$\mathscr{G}_{\mu}(a) \neq \emptyset \iff \mathscr{G}_{\mu+1}(a) \neq \emptyset.$$

Proof. ¢= is obvious. To prove =>, let s = (0,~1 .... ,c¢~) E ffF,(a) and denote t := **(~l** ..... ~) such that s = (0, 0). t (here kt >~ 1 is essential).

*Case* 1: *v~( a ) =- 0* mod 3. Then

$$v_s(a) = 3m \implies v_t(a) = v_-^{-1}(v_s(a)) = \frac{1}{2}(3v_s(a) + 1) = \frac{1}{2}(9m + 1)$$
  
 $\implies v_t(a) \equiv 5 \mod 9$  (2.14)

Let

$$s' = (0, \beta_1, \dots, \beta_{\mu+1}) := (0, 1, 2) \cdot t = (0, 1, 2 + \alpha_1, \alpha_2, \dots, \alpha_{\mu}).$$

Using the definition (2.1) it is easily verified that s ~ E 5 e. It remains to show that s' is also admissible w.r.t.a. To do this, observe that

$$v_{s'}(a) = v_{-}(2v_{-}(2^{2}v_{t}(a)))$$

and write *vt(a)* = 9n + 5 (by (2.14)). Hence

$$2v_{-}(4v_{t}(a)) = \frac{2}{3}(2 \cdot 4 \cdot (9n+5) - 1) = 48n + 26 \equiv 2 \mod 3,$$

and *vs,(a) E ?7* follows by (1.5). Now one iiafers that s' E ~u+l(a) from Lemma 1.6. *Case* 2: *vs(a)* ~- 1 rood 3. Then, for s' := (0, 1). s, one has

$$v_{s'}(a) = v_{-}(2v_{s}(a)) \in \mathbb{Z}$$
 by (1.5),

hence s' E f#s,+l(a).

Case 3: 
$$v_s(a) \equiv 2 \mod 3$$
. Similarly,  $s' := (0,0) \cdot s \in \mathscr{G}_{\mu+1}(a)$ .  $\square$ 

Corollary 2.3. *For a E 77, a =- 0* rood 3 ~ if(a) = f#0(a).

Proof. By definition (2.1), 6el = {(0,0),(0, 1)}. Using again (1.5),

$$v_{(0,0)}(a) = v_{-}(a) \in \mathbb{Z} \iff a \equiv 2 \mod 3,$$
  
 $v_{(0,1)}(a) = v_{-}(2a) \in \mathbb{Z} \iff a \equiv 1 \mod 3.$ 

Thus

$$a \equiv 0 \mod 3 \iff \mathscr{G}_1(a) = \emptyset \iff \mathscr{G}_{\mu}(a) = \emptyset \text{ for all } \mu \geqslant 1,$$

the last equivalence being supplied by Lemma 2.2. []

An immediate consequence of this corollary is a description of the predecessor set of a number divisible by 3:

$$a \equiv 0 \mod 3 \iff \mathscr{P}(a) = \{2^n a : n \in \mathbb{N}_0\}.$$

This is exactly Lemma 2 of Krasikov [4].

Moreover, it is possible to obtain information on the set of predecessors of any other noncyclic number a E /%1. To state this, recall the definition of ~(a) in (1.7). In addition, it is convenient to extend the definition of *pu(m)* in (2.10) to numbers r E ~ instead of m:

$$p_{\mu}(r) := \begin{cases} 0 & \text{if } r < 0, \\ p_{\mu}([r]) & \text{if } r \geqslant 0, \end{cases}$$

where [r] := sup {n E 7/: n ~< r} is the Gaul5 bracket.

**Theorem** 2.4. *Let a,n E ~, assume that a is noncyclic, and put* 2 = log 2 (3). *Then* 

$$|\mathscr{P}_n(a)| \geqslant \sum_{s \in \mathscr{G}(a)} p_{\ell(s)} (n + \lambda \ell(s) - |s|).$$

Note that the sum on the right-hand side must be finite, despite the fact that, unless a - 0 mod 3, the set C~(a) is infinite by Lemma 2.2 and its corollary. On the other hand, it seems to be not easy to get an explicit formula giving the number of terms in this sum in dependence of a.

Proof. Because a is assumed to be noncyclic, Lemma 1.4 provides an injective map z a : d'n(a) ~ ~n(a). Hence it suffices to estimate I&(a)l.

$$t \in \mathscr{E}_{n}(a) \iff 2^{n-1} < c(t) \leq 2^{n} \quad \text{by } (1.7)$$

$$\iff 2^{n-1} < 2^{|t|} \left(\frac{2}{3}\right)^{\ell(t)} \leq 2^{n}$$

$$\iff n - 1 < |t| + \log_{2}\left(\frac{2}{3}\right) \ell(t) \leq n$$

$$\iff n - \log_{2}\left(\frac{2}{3}\right) \ell(t) - 1 < |t| \leq n - \log_{2}\left(\frac{2}{3}\right) \ell(t)$$

$$\iff |t| = [n + \lambda \ell(t)]$$

by definition of the GauB bracket [.]. Using this equivalence,

$$|\mathscr{E}_{n}(a)| = \sum_{\mu=0}^{\infty} |\{t \in \mathscr{E}_{n}(a) : \ell(t) = \mu\}| = \sum_{\mu=0}^{\infty} |\mathscr{B}_{[n+\lambda\mu],\mu}(a)|$$

$$= \sum_{\mu=0}^{\infty} \sum_{s \in \mathscr{G}_{\mu}(a)} p_{\mu}(n+\lambda\mu-|s|) \quad \text{by (2.13)}$$

$$= \sum_{\mu=0}^{\infty} \sum_{s \in \mathscr{G}_{\mu}(a)} p_{\mu}(n+\lambda\mu-|s|)$$

$$= \sum_{s \in \mathscr{G}(a)} p_{\ell(s)}(n+\lambda\ell(s)-|s|).$$

This completes the proof. []

The intention of Theorem 2.4 is to give a hint for a decision whether or not there are numbers a having a predecessor set ~(a) with positive natural density. Indeed, in order to prove a statement like

$$\liminf_{n \to \infty} \frac{1}{2^n} |\{x \in \mathcal{P}(a) : x \leqslant 2^n a\}| > 0$$

$$\tag{2.15}$$

it would suffice to establish existence of a 6 > 0 such that

$$2^{n}\delta \leqslant \sum_{s \in \mathscr{G}(a)} p_{\ell(s)}(n + \lambda \ell(s) - |s|) \leqslant |\mathscr{P}_{n}(a)| \quad \text{for } n \in \mathbb{N}.$$
 (2.16)

For this reason, we are next looking for more information on the growth behaviour of the p~,. This can be studied by means of the classical device using "generating functions", see, for instance, [3]. It is not difficult to write down the generating functions for the Pl,: Denote for definiteness

$$c_0 = 1$$
 and  $c_{\mu} = 2 \cdot 3^{\mu - 1}$  for  $\mu \geqslant 1$ .

Then, by (2.10), we have the Taylor expansion

$$f_{\mu}(z) = \frac{1}{(1 - z^{c_0})(1 - z^{c_1}) \cdots (1 - z^{c_{\mu}})} = \sum_{m=0}^{\infty} p_{\mu}(m) z^m.$$
 (2.17)

Here fu is a meromorphic function on the complex plane, all of whose singularities are lying on the unit circle. Thus, the above power series has radius of convergence rl, = 1, and the formula of Cauchy and Hadamard gives

$$\limsup_{m \to \infty} \sqrt[m]{p_{\mu}(m)} = \frac{1}{r_{\mu}} = 1 \quad \text{for each } \mu \geqslant 0.$$
 (2.18)

Moreover, as the product in (2.17) converges as p --~ cc whenever Izl < 1, we have

$$\limsup_{m \to \infty} \sqrt[m]{p_{\infty}(m)} = 1 \quad \text{where} \quad p_{\infty}(m) = \max_{\mu \geqslant 0} p_{\mu}(m).$$

Retuming to relation (2.16), one concludes from (2.18) that each individual term in the sum of (2.16) does not grow sufficiently fast. Indeed, a relation

$$2^n \delta \leq p_{\ell(s)}(n + \lambda \ell(s) - |s|)$$
 for  $n \in \mathbb{N}$ ,

for some 6 > 0 and a sequence s E f~(a), would imply

$$\liminf_{n\to\infty} \sqrt[n]{p_{\ell(s)}(n+\lambda \ell(s)-|s|)} \geqslant 2.$$

With (2.18), this means that the part of a predecessor set ~(a) generated by just one small sequence s (via money changing) is very meager. This suggests that an essential part of a predecessor set consists of integers corresponding to a small sequence.

### **3. Averaging and small sequences**

In this section we discuss a special averaging procedure based on the notion of small sequences. This procedure has been designed to get some information on the asymptotic behaviour of 3n + 1 predecessor sets. On the way, it leads to interesting combinatorics.

We investigate 3n + 1 predecessor sets in view of the formula given in Theorem 2.4. Denote for p E t~0, k E Z, and a E Q

$$g_a(k,\mu) := \begin{cases} |\{s \in \mathcal{G}_{\mu}(a) : |s| = k\}| & \text{if } k \geqslant 0 \text{ and } a \in \mathbb{Z}, \\ 0 & \text{otherwise.} \end{cases}$$
(3.1)

*ga(k, p)* counts the number of small sequences s = (a0 ..... au) with Is[ = a0 +"" +ctu = k, which are admissible w.r.t.a. In other words, *ga(k,p)* counts the number of integers b which reach a after exactly k + p iterations of T, and during these iterations take exactly p intermediate values which are odd integers, and which, moreover, correspond to a small sequence, which means that between two consecutive odd integers in the trajectory of b, there are not "too many" even integers. We note that such an integer b corresponds to a small sequence s with *c(s)* = 2u+k/3 u, and we are interested in counting the number of such b for which *2"- 1 a < b <. 2na.* Theorem 2.4 gives a lower estimate of this number.

We rewrite the estimate of Theorem 2.4 in terms of the 9a(k,p):

$$|\mathscr{P}_n(a)| \geqslant \sum_{s \in \mathscr{Y}(a)} p_{\ell(s)}(n + \lambda \ell(s) - |s|) = \sum_{\mu=0}^{\infty} \sum_{k=0}^{\infty} p_{\mu}(n + \lambda \mu - k) g_a(k, \mu), \quad (3.2)$$

where the constant  $\lambda = \log_2\left(\frac{3}{2}\right)$  has been used. As a first step, we replace

$$p_{\mu}(n + \lambda \mu - k)$$
 by 
$$\begin{cases} 1 & \text{if } n + \lambda \mu - k \geqslant 0, \\ 0 & \text{otherwise} \end{cases}$$

in that formula. By (3.2), we infer that we have

$$S_a(n) := \sum_{\mu=0}^{\infty} \sum_{k=0}^{n+[\lambda\mu]} g_a(k,\mu) \leq |\mathscr{P}_n(a)|. \tag{3.3}$$

That is,  $S_a(n)$  provides a lower estimate for the number of 3n + 1 predecessors less than  $2^n a$  and greater than  $2^{n-1} a$  of a noncyclic integer a > 0.

We remark that the usual heuristics for the 3n+1 problem indicate that most trajectories run forward have half their iterates even and half odd. Hence one expects that the dominant term in the sum  $S_a(n)$  should occur for terms  $g_a(k, \mu)$  having

$$k \approx \mu \approx \frac{\ln 2}{\ln \left(\frac{4}{3}\right)} n. \tag{3.4}$$

Assuming the 3n + 1 conjecture to be true, any single term  $g_a(k, \mu)$  satisfying (3.4) should (heuristically) be of size at least  $(2 - \varepsilon)^n$  as  $n \to \infty$ , for any fixed  $\varepsilon > 0$ .

We shall in this section study what happens when we approximate the sums  $S_a(n)$  by "averaging". The idea of averaging is to get rid of the variable a in formula (3.3). First, since we know by Corollary 2.3 that  $g_a(k,\mu)=0$  if  $a\equiv 0 \mod 3$  and  $\mu\geqslant 1$ , it seems to be reasonable to throw away the numbers  $a\equiv 0 \mod 3$  before averaging. This means, we should average over the set  $\{a\in\mathbb{Z}: a\not\equiv 0 \mod 3\}$  but such a procedure is not well-defined as this is an infinite set. But we know by Corollary 1.7 that

$$g_a(k,\mu) = g_b(k,\mu)$$
 if  $a \equiv b \mod 3^{\mu}$ .

Thus, we may consider

$$g(k,\mu) := \frac{1}{2 \cdot 3^{\mu-1}} \sum_{a=0}^{3^{\mu}-1} g_a(k,\mu) \quad \text{for } k \in \mathbb{Z}, \, \mu \in \mathbb{N},$$
 (3.5)

as an "average" of  $g_a(k, \mu)$  over all numbers  $a \not\equiv 0 \mod 3$ .

The subsequent couple of lemmas prepares the study of this function.

**Lemma 3.1.** Let  $a, \mu \in \mathbb{Z}$ ,  $a \not\equiv 0 \mod 3$ ,  $\mu \geqslant 1$ , and  $s = (\alpha_0, \dots, \alpha_{\mu-1}) \in \mathscr{S}_{\mu-1}$ . Then there is exactly one  $\alpha_{\mu} \geqslant 0$  such that  $(\alpha_0, \dots, \alpha_{\mu}) \in \mathscr{G}_{\mu}(a)$ .

**Proof.** It is well known that the multiplicative group  $\mathcal{I}(3^{\mu})$  of invertible residue classes mod  $3^{\mu}$  is cyclic and that the residue class 2 (mod  $3^{\mu}$ ) is a generator. Hence, because a and  $3^{\mu}$  are coprime, the numbers

$$2^{i}a$$
,  $i = 0, \dots, 2 \cdot 3^{\mu-1} - 1$ 

run once through the set of invertible residue classes mod  $3^{\mu}$ .

On the other hand, Corollary 1.7 implies that there is a y E J(3 ~) such that

$$(\alpha_0, \dots, \alpha_{\mu-1}, 0) \in \mathscr{E}(b) \iff b \equiv y \bmod 3^{\mu}. \tag{3.6}$$

By Corollary 2.3, y ~ 0 mod 3, that is, y is invertible mod3 u.

Thus there is exactly one aj, with 0~<ct~ < 2 • 3 I'-1 satisfying 2~ = y mod 3 ~. By (3.6), (0~0 ..... au-l,0) is admissible w.r.t. 2~a. This implies that (a0 ..... au) E g(a) which completes the proof. []

Corollary 3.2. *For a, I z E ~-, a ~ 0* mod 3,/z >~ 1, *one has* 

$$|\mathscr{G}_{\mu}(a)| = 2^{\mu-1} \cdot 3^{(\mu-1)(\mu-2)/2}.$$

Proof. By Lemma 3.1, I~(a)l = I~u-~l. The definition of ~--1 in (2.2) and (2.1) gives

$$|\mathscr{S}_{\mu-1}| = \prod_{i=1}^{\mu-1} (2 \cdot 3^{i-1}) = 2^{\mu-1} \cdot 3^{0+1+\cdots+(\mu-2)}. \quad \Box$$
 (3.7)

By Lemma 3.1, it is possible to investigate the function g of (3.5) through the function

$$\psi(k,\mu) := |\{s \in \mathcal{S}_{\mu} : |s| = k\}| \quad \text{for integers } k,\mu. \tag{3.8}$$

The number ~k(k,/~) can be interpreted as the number of different ways to distribute k indiscernible balls into *~ urns Ul ..... U u,* subject to the constraints that, for i = 1,... ,p, the number of balls distributed to the urn Ui must be less than 2 • 3 i-I .

Lemma 3.3. *Let k, lz be integers with I~ >1 1. Then* 

- **(i) ~p(k,p) # 0 ~ O~<k < 3 u-** #,
- (ii) ~k(k,/z) = ~--~k-e.a,-'<j~<k ~(J,# -- 1),
- (iii) ~,(k,/~) = ¢(3 ~ -/t 1 k,/~),
- (iv) ~(k,p) = 2 u-1 *3 (u-l)(u-2)/2 ~* 3 ~-1 -/~<k < 2.3 ~-1.

**Proof. (i)** is clear by **(2.3).** 

(ii) Let r := (a0 ..... %-1) E 6~u\_1, and define F := (0%...,%\_1,k - [r[) for given k E ~. By (2.1),

$$\tilde{r} \in \mathcal{S}_{u} \iff 0 \leq k - |r| \leq 2 \cdot 3^{\mu - 1} - 1 \iff k \geq |r| \geq k - 2 \cdot 3^{\mu - 1} + 1.$$

This gives a one--one correspondance

$$\left\{ \tilde{r} \in \mathcal{S}_{\mu} : |\tilde{r}| = k \right\} \leftrightarrow \left\{ r \in \mathcal{S}_{\mu-1} : k - 2 \cdot 3^{\mu-1} < |r| \leqslant k \right\}. \tag{3.9}$$

(iii) Let 
$$s = (\alpha_0, ..., \alpha_\mu) \in \mathscr{S}_\mu$$
. Then  $\tilde{s} := (0, \beta_1, ..., \beta_\mu)$  with

$$\beta_i := 2 \cdot 3^{i-1} - 1 - \alpha_i$$
 for  $i = 1, ..., \mu$ 

is also a small sequence. Because [g[ = ~I'=1(2.3 i-l - 1 -~i) = 3" - 1 -#- Is[, there is a one-one correspondance

$${s \in \mathscr{S}_{\mu} : |s| = k} \leftrightarrow {\tilde{s} \in \mathscr{S}_{\mu} : |\tilde{s}| = 3^{\mu} - 1 - \mu - k}.$$

(iv) By the definitions in (2.2) and (2.1),

$$r \in \mathcal{S}_{\mu-1} \Longrightarrow 0 \leqslant |r| \leqslant \sum_{i=1}^{\mu-1} (2 \cdot 3^{i-1} - 1) = 3^{\mu-1} - \mu.$$

Therefore, the set on the fight-hand side of (3.9) is equal to 5e,\_l if and only if k-2.3u-1 <0andk>/3 "-l-#.Thisisequivalentto3u-l-tt~<k<2.3 "-1 . []

## Corollary 3.4. *With the definition* (3.5),

- **(i)** *g(k,p)#O.:* **:.0~<k< 3 ~'-#,**
- (ii) *9(k,p)=* ~-2.3,,--, <j~k 9(J,P- 1)/3,
- (iii) *9(k,#)* = 9(3" # 1 k,#),

(iv) 
$$g(k,\mu) = 2^{\mu-2} \cdot 3^{(\mu-1)(\mu-4)/2} \iff 3^{\mu-1} - \mu \le k < 2 \cdot 3^{\mu-1}$$
.

**Proof. Immediate by** observing

$$\psi(k,\mu) = 2 \cdot 3^{\mu-1} \cdot g(k,\mu), \tag{3.10}$$

which follows from (3.5) and Corollary 1.7. []

The next step is to investigate the asymptotic behaviour of the function 9 as/z tends to infinity. To this end, define

$$\phi_{\mu}: \mathbb{R} \to \mathbb{R}, \quad \phi_{\mu}(x) := c_{\mu} \cdot \psi\left( [d_{\mu}x], \mu \right),$$

where c, and d, are chosen such that

$$supp(\phi_{\mu}) = [0, 1]$$
 and  $\int_{0}^{1} \phi_{\mu}(x) dx = 1$ .

By (i) of Lemma 3.3,

$$\psi([x],\mu) \neq 0 \iff 0 \leqslant x < 3^{\mu} - \mu$$

which implies **d. = 3" -** it. On the other hand.

$$\frac{1}{c_{\mu}} = \int_{0}^{1} \psi\left(\left[d_{\mu}x\right], \mu\right) dx = \sum_{i=0}^{3^{\mu} - \mu - 1} \frac{1}{3^{\mu} - \mu} \psi(i, \mu) = \frac{2^{\mu} \cdot 3^{\mu(\mu - 1)/2}}{3^{\mu} - \mu},\tag{3.11}$$

using (3.7), (3.8), and (i) of Lemma 3.3. Hence

$$\phi_{\mu}(x) = \frac{3^{\mu} - \mu}{2^{\mu} \cdot 3^{\mu(\mu-1)/2}} \,\psi\left(\left[(3^{\mu} - \mu)x\right], \mu\right) \quad \text{for } x \in \mathbb{R}. \tag{3.12}$$

Theorem 3.5. *The sequence (dpu)u~ converoes uniformly, as I~ ~ ~, to a nonneoatire cg~-function (a on ff~ satisfyin9* 

- (i) supp(~b) = [0, 1] *and f~ (a(x)dx = 1,*
- (ii) q~(x) *=* 23\_ 3x *f3x-2 (a(~) d¢ for any x E ~,*
- (iii) ~b(x) = 4>(1  *x) for any x E ~,*
- (iv) tp(x) = 3 *]br ½ <~x<~.*

We sketch an argument to prove this theorem in the appendix; a rigorous proof is given in [8]. Moreover, it is proved in the appendix that ~b is uniquely determined by the conditions (i) and (ii) of the theorem. So far, the study of the "average" *9(k,#)*  defined in (3.5) has revealed a connection to an interesting problem in combinatorics.

To see how to use the information collected up to now to discover something on 3n + 1 predecessor sets, we return to our basic inequality (3.3)

$$S_a(n) = \sum_{\mu=0}^{\infty} \sum_{k=0}^{n+[\lambda\mu]} g_a(k,\mu) \leqslant |\mathscr{P}_n(a)|.$$

According to the discussion at the end of Section 2, the growth behaviour of *Sa(n)*  when n ~ cx~ is related to the "size" of the predecessor set ~(a); a weak type of positive density of ~(a) would follow if

$$\limsup_{n \to \infty} \frac{S_a(n)}{2^n} > 0. \tag{3.13}$$

To use our results on the averages *9(k,p),* we add the following:

Conjecture 3.6. In some sense, 9a(k,#) ~ 9(k,/z) for large #.

There are some reasons why it should be possible to formulate this conjecture precisely, and to settle it [9]. The averaging procedure consists in using this conjecture and replacing throughout ga by # in the sum defining *Sa(n)* to get

$$A_n := \sum_{\mu=0}^{\infty} \sum_{k=0}^{n+(\lambda\mu)} g(k,\mu) \approx S_a(n).$$
 (3.14)

According to parts (ii) and (iv) of Corollary 3.4,

$$\sum_{k=0}^{n+[\lambda\mu]} g(k,\mu) = \begin{cases} 3 g(n+[\lambda\mu], \mu+1) & \text{if } n+\lambda\mu < 3^{\mu-1} - \mu, \\ 3 \cdot 2^{\mu-2} \cdot 3^{(\mu-1)(\mu-4)/2} & \text{otherwise.} \end{cases}$$

For abbreviation, let

$$K(n,\mu) = \min\left\{n + [\lambda\mu], 3^{\mu-1} - \mu\right\}. \tag{3.15}$$

Then A, is a single sum

$$A_n = \sum_{\mu=0}^{\infty} 3 g(K(n,\mu), \mu + 1). \tag{3.16}$$

We use the function ~b of Theorem 3.5 to approximate the *g(k,* It): by convergence,

$$\phi(k) \approx c_{\mu} \cdot \psi\left(\left[d_{\mu}k\right], \mu\right) \quad \text{for large } \mu.$$
 (3.17)

Merging (3.10) into this, one obtains with (3.11)

$$g(k,\mu) = \frac{\psi(k,\mu)}{2 \cdot 3^{\mu-1}} \approx \frac{1}{2 \cdot 3^{\mu-1} \cdot c_{\mu}} \phi\left(\frac{k}{d_{\mu}}\right) = \frac{2^{\mu} \cdot 3^{(\mu-1)(\mu-2)/2}}{3^{\mu} - \mu} \phi\left(\frac{k}{3^{\mu} - \mu}\right)$$
$$\approx 2^{\mu} \cdot 3^{(\mu^{2} - 5\mu + 2)/2} \phi\left(3^{-\mu}k\right).$$

So we arrive at

$$g(K(n,\mu),\mu+1) \approx 2^{\mu+1} \cdot 3^{(\mu^2-3\mu-2)/2} \phi \left(3^{-(\mu+1)}K(n,\mu)\right),$$

and we infer the approximation

$$A_n \approx \sum_{\mu=0}^{\infty} 2^{\mu+1} \cdot 3^{\mu(\mu-3)/2} \phi \left( 3^{-(\mu+1)} K(n,\mu) \right) =: \tilde{A}_n. \tag{3.18}$$

To get a relation like (3.13) in the approximation (3.18), we should have that An grows like 2" for large n. But, in fact, it is not even known whether the sum defining A, is convergent or divergent. To illustrate the situation, consider the following estimate.

Lemma 3.7. *Let dp be given by Theorem 3.5. Then* 

$$\phi(3^{-\mu}x) \leq 4^{-\mu} \cdot 3^{-\mu(\mu-3)/2}x^{\mu} \phi(x) \quad \text{for} \quad 0 \leq x \leq \frac{1}{9}.$$

Proof. If 0~<3x~< 1, we derive from (iii) of Theorem 3.5 that

$$\phi(x) = \frac{3}{2} \int_0^{3x} \phi(\xi) \,\mathrm{d}\xi.$$

To estimate the integral, compute the derivatives:

$$\phi'(x) = \frac{9}{2} \phi(3x)$$
 if  $0 \le x \le \frac{1}{3}$ ,

and

$$\phi''(x) = \frac{9}{2} \frac{d}{dx} \phi'(3x) = \frac{3^5}{2^2} \phi(9x) \text{ if } 0 \le x \le \frac{1}{9}.$$

This gives *~)"(x)>~O* if0~<x~<~, from which we conclude that ~b is a convex function on that interval. Hence the graph of \$ lies below the line connecting (0, ~b(0)) = (0, 0) and (x, \$(x)), and we can estimate the integral by the area of the triangle:

$$\phi\left(\frac{x}{3}\right) = \frac{3}{2} \int_0^x \phi(\xi) \, \mathrm{d}\xi \leqslant \frac{3x \, \phi(x)}{4},$$

which is the desired inequality if g = 1. The induction step is

$$\phi \left( 3^{-(\mu+1)} x \right) = \phi \left( 3^{-1} \left( 3^{-\mu} x \right) \right) \leqslant \frac{3}{4} \cdot 3^{-\mu} x \cdot \phi \left( 3^{-\mu} x \right)$$

$$\leqslant 4^{-1} \cdot 3^{-\mu+1} x \cdot 4^{-\mu} \cdot 3^{-\mu(\mu-3)/2} x^{\mu} \phi(x)$$

$$= 4^{-(\mu+1)} \cdot 3^{-(\mu+1)(\mu-2)/2} x^{\mu+1} \phi(x). \quad \Box$$

It is instructive to see why this lemma does not suffice to show finiteness of An in (3.18). To apply the lemma, we have to find ~ and x~<~ such that 3-ax = 3-(~+l)K(n,p). Putting x = ~, we get

$$\tilde{\mu} = \mu - \left(\frac{\ln K(n, \mu)}{\ln 3} + 1\right).$$

By Lemma 3.7, we come to the estimate

$$\begin{split} \phi\left(3^{-(\mu+1)}K(n,\mu)\right) &= \phi\left(3^{-\tilde{\mu}-2}\right) \\ &\leq \exp\left(-\frac{1}{2}\,\tilde{\mu}^2 + \left(\frac{3}{2}\,\ln 3 - \ln 4 - \ln 9\right)\,\tilde{\mu}\right)\,\phi\left(\frac{1}{9}\right) \\ &= \exp\left(-\frac{1}{2}\,\mu^2 + \left(\frac{\ln K(n,\mu)}{\ln 3} + 1 - \frac{1}{2}\,\ln 3 - \ln 4\right)\mu + \gamma(n,\mu)\right)\phi\left(\frac{1}{9}\right) \end{split}$$

where

$$\gamma(n,\mu) = \left(\frac{\ln K(n,\mu)}{\ln 3} + 1 - \frac{1}{2} \ln 3 - \ln 4\right) \left(\frac{\ln K(n,\mu)}{\ln 3} + 1\right)$$

is bounded below. We use this to estimate a single term in the sum (3.18):

$$2^{\mu+1} \cdot 3^{\mu(\mu-3)/2} \phi \left(3^{-(\mu+1)} K(n,\mu)\right)$$

$$\leq \exp \left(\left(\frac{\ln K(n,\mu)}{\ln 3} + 1 - 2\ln 3 - \ln 2\right) \mu + \gamma(n,\mu)\right) \phi \left(\frac{1}{9}\right)$$

This term tends to +oo if V --+ oc, because we see by (3.15) that the coefficient of V is positive if p is sufficiently large.

Now, as we are not able to prove convergence of the sum (3.18), one could try to show its divergence. For this sake, one would need a lower estimate for the asymptotic behaviour of ~b when x \ 0. It is possible (with some sophistication) to derive such an estimate, but it seems to be more difficult to find one which proves divergence of the sum (3.18).

To conclude, let as return to the original 3n + 1 problem. The relation between it and the stuff considered in this section is, roughly speaking, the following. Any sufficiently precise estimates concerning Conjecture 3.6 and the asymptotics of ~b when x ~ 0 convey new informations on 3n + 1 predecessor sets.

## **Appendix: Sketch of a Proof of Theorem 3.5**

Denote by ~ = LI([0, 1]) the Banach space of integrable function on R whose support is contained in the unit interval, consider the linear operator

$$T: \mathcal{B} \to \mathcal{B}, \quad Tf(x) := \int_{3x-2}^{3x} f(\xi) \,\mathrm{d}\xi,$$

and denote for abbreviation

$$I(f) := \int_0^1 f(\xi) \,\mathrm{d}\xi \quad \text{for} \quad f \in \mathscr{B}.$$

Clearly, the function 4~ of Theorem 3.5 is a fixed point of 7".

It is easy to see that T is integral-preserving, i.e. *I(Tf) = I(f)* for each f E ~. Now let f E ~ be such that *I(f)* = 0. Then

$$||Tf(x)||_{1} = \int_{0}^{1/3} \left| \frac{3}{2} \int_{0}^{3x} f(\xi) \, d\xi \right| \, dx + \int_{1/3}^{2/3} \left| \frac{3}{2} I(f) \right| \, dx + \int_{2/3}^{1} \left| \frac{3}{2} \int_{3x-2}^{1} f(\xi) \, d\xi \right| \, dx$$

$$= \frac{3}{2} \int_{0}^{1/3} \left( \left| \int_{0}^{3x} f(\xi) \, d\xi \right| + \left| \int_{3x}^{1} f(\xi) \, d\xi \right| \right) \, dx \leqslant \frac{1}{2} ||f||_{1}.$$

Hence, T is a contraction on the hyperplane

$$\mathcal{H} = \{ f \in \mathcal{B} : I(f) = 0 \},$$

from which we infer that the fixed point q~ E ~ is uniquely determined by T~b = ~b and I(q~) = 1. Moreover, for any given f E ~ the sequence *(Tnf)ne~* converges in .~ to *I(f)¢.* 

Now a proof of Theorem 3.5 may be effected by the following device: First construct a sequence of integral-preserving, linear operators T u on ~ with the properties

- (i) q~u+l -- Tu~u for each p E N.
- (ii) *(T~Lf)~N* converges to *Tf* for each f E ~, and this convergence is uniform on sets of uniformly bounded functions.
- (iii) There is a 0 < 1 such that IITjII~ ~011flll for each f E ~ and each #~>#0, for some sufficiently large #0.

Then it is possible to derive from these properties that the sequence (~bu) converges in L l to ~b. Finally, as we know *that* the ~b u are monotone functions on each of the **I 2** intervals [0, ½], [~,~], and [3,1], we can employ a little exercise in real analysis to infer uniform convergence from L 1 convergence.

## **References**

- [I] C. BShm and G. Sontacchi, On the existence of cycles of given length in integer sequences like *xn+t = xn/2* ifxn even, and xn+l = 3xn + 1 otherwise, Atti Accad. Naz. Lincol CI. Sci. Fis., Mat. e Nat., Rend. ser. 8 LXIV (1978) 260-264.
- [2] R.E. Crandall. On the *"3x+l'"* problem, Math. Comp. 32 (1978) 1281-1292.
- [3] G.H. Hardy and E.M. Wright, An Introduction to the Theory of Numbers (Oxford University Press, Oxford, 5th ed., 1979).
- [4] I. Krasikov, How many numbers satisfy the 3x+l conjecture? Intemat. J. Math. Math. Sci. 12 (1989) 791-796.
- [5] J.C. Lagarias, The 3x+l problem and its generalizations, Amer. Math. Monthly 92 (1985) 3-21.
- [6] J.C. Lagarias, 3x+l Problem Annotated Bibliography 1991
- [7] R. Tetras, A stopping time problem on the positive integers, Acta Arith. 30 (1976) 241-252.
- [8] G. Wirsching, Balls in constrained urns, preprint, Kate Univ. Eichst~tt, 1992.
- [9] G. Wirsching, A Markov chain underlying the backward Syracuse algorithm, Rev. Roumuine Math. Pures Appl. 39 (1994) 915-926.