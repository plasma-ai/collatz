ELSEVIER

Discrete Mathematics 148 (1996) 265–286

DISCRETE  
MATHEMATICS

# On the combinatorial structure of $3N + 1$ predecessor sets

Günther Wirsching<sup>1</sup>

*Katholische Universität Eichstätt, Mathematisch-Geographische Fakultät, Ostenstrasse 26-28,  
D-85071 Eichstätt, Germany*

Received 21 October 1992; revised 4 May 1994

---

## Abstract

The  $3n + 1$  predecessor set  $\mathcal{P}(a)$  of an integer  $a$  consists of all integers  $n$  whose iterates  $T^i(n)$  eventually hit  $a$ , where  $T$  is the  $3n + 1$  function defined by  $T(n) = n/2$  if  $n$  is even,  $T(n) = (3n + 1)/2$  if  $n$  is odd. This paper gives a representation of the sets  $\mathcal{P}(a)$  by certain sets of finite integer sequences and studies their combinatorial structure. The notion of small sequences is introduced and explored in connection with the sets  $\mathcal{P}(a)$ . We also investigate an averaging and approximation heuristics based on small sequences.

---

## 0. Introduction

The  $3n + 1$  function is given by

$$T(n) := \begin{cases} \frac{1}{2}n, & \text{if } n \text{ is even,} \\ \frac{1}{2}(3n + 1), & \text{if } n \text{ is odd,} \end{cases} \quad (0.1)$$

and the  $3n + 1$  conjecture asserts that every natural number  $a$  has some iterate  $T^i(a) = 1$ . A survey of results on this problem and generalizations of it appears in Lagarias [5], and more recent literature on this topic is reviewed in [6].

This paper studies the combinatorial structure of  $3n + 1$  predecessor sets

$$\mathcal{P}(a) := \{n \in \mathbb{Z} : a = T^k(n) \text{ for some } k \geq 0\}$$

for noncyclic integers  $a$ . This is done through a representation of  $\mathcal{P}(a)$  as a set of certain “admissible” finite sequences of nonnegative integers, each of which serves as a description of the “history”  $n, T(n), \dots, T^k(n) = a$  of some point  $n \in \mathcal{P}(a)$  until its iterates hit  $a$ . Each element of such an admissible sequence associated to  $n \in \mathcal{P}(a)$  counts the number of consecutive iterates  $T^i(n) \equiv 0 \pmod{2}$ , whereas the admissible sequence itself has  $\mu + 1$  elements if the iterates of  $n$  achieve exactly  $\mu$  times a value  $T^i(n) \equiv 1 \pmod{2}$  before they hit  $a$ .

---

<sup>1</sup> E-mail: guenther.wirsching@ku-eichstaett.de.

In Section 1, the necessary calculations for the combinatorial representation of  $\mathcal{P}(a)$  are worked out, and some relations to previous work on the  $3n + 1$  problem are given. Section 2 introduces the notion of “small sequences” which leads to something like a combinatorial base of the set of admissible sequences with respect to a noncyclic integer  $a$ .

The notion of small sequences is explored further in Section 3. We give an averaging and approximation heuristics based on that notion, which reveals relations of the combinatorial structure of  $3n + 1$  predecessor sets to the combinatorics of distribution of balls into constrained urns. Furthermore, we find that density considerations of  $3n + 1$  predecessor sets are related to the asymptotic behaviour at the origin of a certain smooth function on the unit interval.

## 1. Admissible sequences

To analyse the transformation  $T$  defined in (0.1) more closely, consider the set  $\mathcal{F}$  of finite sequences of nonnegative integers (just called *sequences* in the sequel),

$$\mathcal{F} := \{(\alpha_0, \dots, \alpha_\mu) : \mu \in \mathbb{N}_0, \alpha_0, \dots, \alpha_\mu \in \mathbb{N}_0\},$$

and define for  $s = (\alpha_0, \dots, \alpha_\mu)$ 

$$\begin{aligned} \text{the length : } \quad \ell(s) &:= \mu \quad (\text{not } \mu + 1), \\ \text{the absolute value : } |s| &:= \alpha_0 + \dots + \alpha_\mu, \\ \text{and the norm : } \quad \|s\| &:= |s| + \ell(s). \end{aligned} \tag{1.1}$$

In addition, the operators

$$v_+(q) := 2q, \quad v_-(q) := \frac{2}{3}q - \frac{1}{3} \quad \text{for } q \in \mathbb{Q}$$

are needed. To a sequence  $s = (\alpha_0, \dots, \alpha_\mu) \in \mathcal{F}$ , associate the operator

$$v_s := v_+^{\alpha_0} \circ (v_- \circ v_+^{\alpha_1}) \circ \dots \circ (v_- \circ v_+^{\alpha_\mu}). \tag{1.2}$$

As  $v_s(q)$  makes sense for any rational number  $q$  and any sequence  $s \in \mathcal{F}$ , it is useful to bear in mind that, for a given integer  $a$ , we are especially interested in the sequences  $s$  which render  $v_s(a)$  an integer.

It is not difficult to explicate the effect of such an operator:

**Lemma 1.1.** *Let  $q \in \mathbb{Q}$  and  $s = (\alpha_0, \dots, \alpha_\mu) \in \mathcal{F}$ . Then*

$$v_s(q) = c(s) \cdot q - r(s),$$

where

$$c(s) := \frac{2\|s\|}{3^{\ell(s)}}, \quad r(s) := \sum_{k=0}^{\mu-1} \frac{2^{k+\alpha_0+\dots+\alpha_\mu}}{3^{k+1}}.$$

The numbers  $c(s)$  and  $r(s)$  are called *coefficient* and *remainder* of  $s$ , respectively.

**Proof.** (Induction on  $\mu = \ell(s)$ ). If  $\mu = 0$ , that is  $s = (\alpha_0)$ , then  $v_s(q) = 2^{\alpha_0}q = c(s) \cdot q$ ; the sum in the formula for  $r(s)$  is empty, hence  $r(s) = 0$ .

Now let  $s = (\alpha_0, \dots, \alpha_\mu)$  and  $s' = (\alpha_0, \dots, \alpha_{\mu-1})$ . Then, using the induction hypothesis,

$$\begin{aligned} v_s(q) &= v_{s'} \circ (v_{-} \circ v_{+}^{\alpha_\mu})(q) = v_{s'} \left( \frac{2}{3} \cdot 2^{\alpha_\mu} q - \frac{1}{3} \right) \\ &= c(s') \left( \frac{2^{1+\alpha_\mu}}{3} q - \frac{1}{3} \right) - r(s') = \frac{2\|s'\|+1+\alpha_\mu}{3^{\ell(s')+1}} q - \left( r(s') + \frac{2\|s'\|}{3^{\ell(s')+1}} \right). \end{aligned}$$

Observing that  $\|s\| = \|s'\| + 1 + \alpha_\mu$  and  $\ell(s) = \ell(s') + 1$ , and evaluating

$$r(s') + \frac{2\|s'\|}{3^{\ell(s')+1}} = \sum_{k=0}^{\mu-2} \frac{2^{k+\alpha_0+\dots+\alpha_k}}{3^{k+1}} + \frac{2^{\mu-1+\alpha_0+\dots+\alpha_{\mu-1}}}{3^\mu} = r(s),$$

the result follows.  $\square$ 

Lemma 1.1 is just a reversed form of Proposition 4 in [1].

The definition of the operators  $v_s$  associated to a sequence  $s \in \mathcal{F}$  induces a certain composition and an order relation on the set of sequences: if  $s = (\alpha_0, \dots, \alpha_\mu)$  and  $t = (\beta_0, \dots, \beta_v)$ , their *concatenation* is given by

$$s \cdot t := (\alpha_0, \dots, \alpha_{\mu-1}, \alpha_\mu + \beta_0, \beta_1, \dots, \beta_v)$$

such that

$$v_{s \cdot t} = v_s \circ v_t.$$

Obviously, there is a neutral element  $n = (0)$ , and also left and right cancellation are valid,

$$t \cdot r = t \cdot s \Rightarrow r = s, \quad t \cdot r = s \cdot r \Rightarrow t = s.$$

Length, absolute value, and norm are additive,

$$\ell(s \cdot t) = \ell(s) + \ell(t), \quad |s \cdot t| = |s| + |t|, \quad \|s \cdot t\| = \|s\| + \|t\|.$$

and coefficient and remainder fulfill

$$\begin{pmatrix} c(s \cdot t) & r(s \cdot t) \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} c(s) & r(s) \\ 0 & 1 \end{pmatrix} \cdot \begin{pmatrix} c(t) & r(t) \\ 0 & 1 \end{pmatrix}.$$

The order relation defined by

$$t \leq s :\Leftrightarrow \text{there is an } r \in \mathcal{F} \text{ such that } s = r \cdot t \quad (1.3)$$

is transitive and reflexive.

A sequence  $s$  is called *admissible with respect to  $a \in \mathbb{Z}$*  if  $v_t(a) \in \mathbb{Z}$  for any sequence  $t$  satisfying  $t \leq s$ . Given  $a \in \mathbb{Z}$ , we use the notation

$$\mathcal{E}(a) := \{s \in \mathcal{F} : s \text{ admissible w.r.t. } a\}.$$

If  $s \in \mathcal{E}(a)$ , we say that  $v_s(a)$  is a predecessor of  $a$  *along the sequence  $s$* , or that  $s$  is *associated to the predecessor  $v_s(a)$* .

Admissible sequences w.r.t.  $a$  describe the possible predecessors of  $a$  in a  $3n+1$  process. To be more precise, we give a couple of lemmas.

**Lemma 1.2.** *Let  $a \in \mathbb{Z}$  and  $s \in \mathcal{E}(a)$ . Then  $T^{\|s\|}(v_s(a)) = a$ .*

**Proof.** (Induction on  $\|s\|$ ). If  $\|s\| = 0$  then  $s = (0)$ , and there is nothing to prove.

Now suppose that  $s = (\alpha_0, \dots, \alpha_\mu) \neq (0)$ . Then  $s$  can be written as a concatenation  $s = t \cdot s'$  such that  $\|t\| = 1$  and  $\|s'\| = \|s\| - 1$ .

*Case 1:  $\alpha_0 = 0$ .* This implies  $t = (0, 0)$  and  $s' = (\alpha_1, \dots, \alpha_\mu)$ , which means

$$v_t = v_- \Rightarrow v_s = v_- \circ v_{s'}.$$

$$\begin{aligned} s \text{ admissible w.r.t. } a &\Rightarrow v_s(a) \in \mathbb{Z} \text{ and } s' \text{ admissible w.r.t. } a, \text{ since } s' \leq s \\ &\Rightarrow v_-(v_{s'}(a)) \in \mathbb{Z} \text{ and } T^{\|s'\|}(v_{s'}(a)) = a, \end{aligned} \quad (1.4)$$

the last assertion being the induction hypothesis. By definition of  $v_-$ ,

$$v_-(y) \in \mathbb{Z} \Leftrightarrow y \equiv 2 \pmod{3}. \quad (1.5)$$

Therefore, putting  $y := v_{s'}(a)$ , (1.4) implies  $y = 3n + 2$ . Hence  $v_-(y) = 2n + 1$ , and (0.1) gives

$$T(v_-(y)) = \frac{1}{2}(3v_-(y) + 1) = y.$$

This, in turn, proves

$$T^{\|s\|}(v_s(a)) = T^{\|s'\|} \circ T(v_-(v_{s'}(a))) = T^{\|s'\|}(v_{s'}(a)) = a.$$

*Case 2:  $\alpha_0 > 0$ .* This means  $t = (1)$  and  $s' = (\alpha_0 - 1, \alpha_1, \dots, \alpha_\mu)$ , and thus  $v_t = v_+$ . Since  $s'$  is admissible w.r.t.  $a$ , the induction hypothesis implies again  $T^{\|s'\|}(v_{s'}(a)) = a$ . Similar to the first case, we see that  $v_s(a) = v_t(v_{s'}(a)) = 2v_{s'}(a)$  is even, whence one can use (0.1) to obtain again the equation

$$T^{\|s\|}(v_s(a)) = T^{\|s'\|} \circ T(2v_{s'}(a)) = T^{\|s'\|}(v_{s'}(a)) = a. \quad \square$$

An integer  $a$  is called *noncyclic* if it occurs exactly once in its own  $3n+1$  trajectory  $\mathcal{T}(a)$ , that is, if  $T^n(a) \neq a$  for any  $n \in \mathbb{N}$ .

**Lemma 1.3.** *Let  $a \in \mathbb{Z}$  be noncyclic and let  $s, t \in \mathcal{E}(a)$ ,  $s \neq t$ . Then  $v_s(a) \neq v_t(a)$ .*

**Proof.** Suppose  $v_s(a) = v_t(a) =: y$ . Then, by Lemma 1.1,  $T^{\|s\|}(y) = T^{\|t\|}(y) = a$ .

*Case 1:  $\|s\| = \|t\|$ .* Using induction on  $\|s\|$  it is straightforward to prove  $s = t$ .

*Case 2:  $\|s\| \neq \|t\|$ .* Changing notation if necessary, assume that  $\|s\| < \|t\|$ . Since  $a = T^{\|s\|}(y)$ , one concludes immediately

$$a = T^{\|t\|}(y) = T^{\|t\|-\|s\|} \circ T^{\|s\|}(y) = T^{\|t\|-\|s\|}(a).$$

This conflicts with the assumption that  $a$  is noncyclic.  $\square$ 

Thus, for  $a \in \mathbb{Z}$  noncyclic, the “evaluation” map

$$\mathcal{E}^a : \mathcal{E}(a) \rightarrow \mathcal{P}(a), \quad s \mapsto v_s(a) \tag{1.6}$$

is bijective. In view of the applications in the next section we need a filtered version of these maps. To be explicit, denote

$$\begin{aligned} \mathcal{P}_n(a) &:= \{y \in \mathcal{P}(a) : 2^{n-1}a < y \leq 2^n a\}, \\ \mathcal{E}_n(a) &:= \{s \in \mathcal{E}(a) : 2^{n-1} < c(s) \leq 2^n\}. \end{aligned} \tag{1.7}$$

**Lemma 1.4.** *Let  $a, n \in \mathbb{N}$ . Then there is a map*

$$v_n^a : \mathcal{E}_n(a) \rightarrow \mathcal{P}_n(a)$$

*which is injective if  $a$  is noncyclic.*

**Proof.** If  $s \in \mathcal{E}_n(a)$  then, by Lemma 1.1,

$$v_s(a) = c(s) \cdot a - r(s) \leq c(s) \cdot a \leq 2^n a$$

since  $r(s) \geq 0$ . Thus there exists exactly one integer  $g_s \geq 0$  such that

$$2^{n-1}a < 2^{g_s} v_s(a) \leq 2^n a. \tag{1.8}$$

Now put

$$v_n^a(s) := 2^{g_s} v_s(a). \tag{1.9}$$

To see injectivity, let  $s, t \in \mathcal{E}_n(a)$  and suppose  $v_n^a(s) = v_n^a(t)$ . Consequently, by (1.9),

$$v_{(g_s), s}(a) = 2^{g_s} v_s(a) = 2^{g_t} v_t(a) = v_{(g_t), t}(a).$$

If  $a$  is noncyclic this implies by Lemma 1.3

$$(g_s) \cdot s = (g_t) \cdot t. \tag{1.10}$$

Now it follows

$$2^{g_s} c(s) = c((g_s) \cdot s) = c((g_t) \cdot t) = 2^{g_t} c(t) \implies c(s) = 2^{g_t - g_s} c(t).$$

Because  $2^{n-1} < c(s), c(t) \leq 2^n$ , this means  $g_t = g_s$ , which gives by left cancellation of (1.10) the desired relation  $s = t$ .  $\square$ 

There is a slight difference between the evaluation map  $\varepsilon^a$  of (1.6) and the maps  $i_n^a$  of Lemma 1.4, and things would look nicer if

$$i_n^a = \varepsilon^a|_{\mathcal{E}(a)} \quad \text{for any } a, n \in \mathbb{N}, a \text{ noncyclic.} \quad (1.11)$$

Clearly, statement (1.11) would be false if  $a$  were cyclic. To include cyclic numbers, call a sequence  $s \in \mathcal{E}(a)$  *minimal* if

$$v_s(a) = v_s(a) \implies s \leq s',$$

and denote by  $\mathcal{M}(a) \subset \mathcal{E}(a)$  the set of minimal admissible sequences w.r.t.  $a$ . Now a completely satisfactory refinement of (1.11) would be

$$i_n^a|_{\mathcal{E}_n(a) \cap \mathcal{M}(a)} = \varepsilon^a|_{\mathcal{E}_n(a) \cap \mathcal{M}(a)} \quad \text{for any } a, n \in \mathbb{N}. \quad (1.12)$$

But this is a rather strong statement. In fact, (1.12) is logically stronger than the *coefficient stopping time conjecture* due to Terras [7].

For  $n \in \mathbb{N}$ , Terras defines the *stopping time*

$$\chi(n) := \inf \{k \in \mathbb{N} : T^k(n) < n\} \quad \text{with } \inf \emptyset := \infty,$$

and the  $\tau$ -stopping time (later called *coefficient stopping time* by Lagarias [5])

$$\tau(n) := \inf \{k \in \mathbb{N} : \lambda_k(n) < 1\},$$

where  $\lambda_k(n) = 2^{-k} 3^\mu$ , and  $\mu$  denotes the number of steps of the form  $T(x) = \frac{1}{2}(3x+1)$  during the  $3n+1$  process  $T^k(n) = T \circ \dots \circ T(n)$ . Now Conjecture 2.9 of [7], which Lagarias calls the *coefficient stopping time conjecture*, reads

$$\tau(n) = \chi(n) \quad \text{holds for all integers } n \geq 2. \quad (1.13)$$

Since the set defining  $\chi(n)$  is a subset of the set defining  $\tau(n)$ , one can infer that  $\tau(n) \leq \chi(n)$  [7]. Note that  $\lambda_k(n)$  is intimately connected with the coefficients  $c(s)$  of Lemma 1.1: if  $s \in \mathcal{E}(T^k(n))$  is the (uniquely existing) sequence  $s$  of norm  $k$  satisfying  $v_s(T^k(n)) = n$  then

$$\lambda_k(n) = 2^{-k} 3^\mu = \frac{3^{\ell(s)}}{2^{\|s\|}} = \frac{1}{c(s)}.$$

**Proposition 1.5.** *Suppose (1.12) is true. Then the coefficient stopping time conjecture (1.13) holds also.*

**Proof.** To prove (1.13), it suffices to show that

$$T^{\tau(n)} < n \quad \text{for any } n \in \mathbb{N}.$$

To this end, fix  $n \in \mathbb{N}$  and denote  $a := T^{\tau(n)}(n)$ . Then there is a sequence  $s \in \mathcal{M}(a)$  such that

$$n = v_s(a) \quad \text{and} \quad \lambda_{\tau(n)}(n) = \frac{1}{c(s)}. \tag{1.14}$$

Since  $\lambda_{\tau(n)}(n) < 1$ , this means  $c(s) > 1$ , whence there is an integer  $n \geq 1$  such that  $s \in \mathcal{E}_n(a)$ .

Now (1.12) implies by (1.9) that  $g_s = 0$ . By (1.8), it follows that  $v_s(a) > 2^{n-1}a \geq a$  whence, by (1.14) and the choice of  $a$ ,

$$T^{\tau(n)}(n) = a < v_s(a) = n. \quad \square$$

In the remaining part of this section, a characterization of the numbers  $a \in \mathbb{Z}$  with respect to which a given sequence  $s$  is admissible is developed.

**Lemma 1.6.** *Let  $s \in \mathcal{F}$  and  $a \in \mathbb{Z}$ . Then*

$$s \text{ admissible w.r.t. } a \iff v_s(a) \in \mathbb{Z}.$$

**Proof.** The implication  $\Rightarrow$  is immediate.

To prove  $\Leftarrow$ , suppose  $v_s(a) \in \mathbb{Z}$  and choose a sequence  $t \leq s$ . Then Lemma 1.1 implies

$$v_t(a) \in \left(\frac{1}{3}\right)^{\ell(t)} \mathbb{Z}.$$

On the other hand, using (1.3) we know that there is a sequence  $\tilde{s}$  satisfying  $s = \tilde{s} \cdot t$ , and (0.1) and Lemma 1.1 yield

$$v_s(a) = v_{\tilde{s}}(v_t(a)) = c(\tilde{s}) v_t(a) - r(\tilde{s}) \implies v_t(a) = \frac{3^{\ell(\tilde{s})}}{2^{\|\tilde{s}\|}} (v_s(a) + r(\tilde{s})) \in \left(\frac{1}{2}\right)^{\|\tilde{s}\|} \mathbb{Z},$$

because  $3^{\ell(\tilde{s})} r(\tilde{s})$  is an integer.

Combining these two gives

$$v_t(a) \in \left(\frac{1}{2}\right)^{\|\tilde{s}\|} \mathbb{Z} \cap \left(\frac{1}{3}\right)^{\ell(t)} \mathbb{Z} = \mathbb{Z},$$

where the last equality is due to the fact that  $2^{\|\tilde{s}\|}$  and  $3^{\ell(t)}$  are coprime.  $\square$ 

**Corollary 1.7.** *For any  $s \in \mathcal{F}$  there is a unique  $y \in \{0, \dots, 3^{\ell(s)} - 1\}$  such that*

$$s \text{ admissible w.r.t. } a \iff a \equiv y \pmod{3^{\ell(s)}}.$$

**Proof.** By Lemma 1.1,

$$v_s(a) = c(s) \cdot a - r(s) = \frac{1}{3^{\ell(s)}} \left( 2^{\|s\|} a - 3^{\ell(s)} r(s) \right).$$

Since  $b := 3^{\ell(s)} r(s)$  is an integer, one concludes using Lemma 1.6:

$$s \text{ admissible w.r.t. } a \iff v_s(a) \in \mathbb{Z} \iff \lambda_s(a) = 2^{\|s\|} a - b \equiv 0 \pmod{3^{\ell(s)}}.$$

Because  $2^{\|r\|}$  and  $3^{\ell(t)}$  are coprime, this congruence has a unique solution  $a \pmod{3^{\ell(s)}}$ .  $\square$ 

In a sense, this corollary resembles and extends Crandall's lemma 4.3 [2].

## 2. Small sequences and money changing

Corollary 1.7 characterizes completely the numbers  $x \in \mathbb{Z}$  with respect to which a given sequence is admissible. Moreover, Corollary 1.7 lays the basis for a closer analysis of the set of sequences which are admissible w.r.t. a given number  $a \in \mathbb{Z}$ . This section is devoted to explicate this.

Put

$$\mathcal{S} := \{(\alpha_0, \dots, \alpha_\mu) \in \mathcal{F} : \alpha_i < 2 \cdot 3^{i-1} \text{ for } i = 0, \dots, \mu\} \quad (2.1)$$

and call the members of  $\mathcal{S}$  *small* sequences (note that, for  $(\alpha_0, \dots, \alpha_\mu) \in \mathcal{S}$  one has necessarily  $\alpha_0 = 0$  since the  $\alpha_i$ 's are nonnegative integers). It will be convenient to have the abbreviation

$$\mathcal{S}_\mu := \{s \in \mathcal{S} : \ell(s) = \mu\} \quad \text{for } \mu \geq 0. \quad (2.2)$$

For later use, we note here that (2.1) implies

$$|s| \leq \sum_{i=1}^\mu (2 \cdot 3^{i-1} - 1) = 3^\mu - 1 - \mu \quad \text{for } s \in \mathcal{S}_\mu \quad (2.3)$$

There is a canonical mapping

$$\kappa : \mathcal{F} \rightarrow \mathcal{S}, \quad (\beta_0, \dots, \beta_\mu) \mapsto (0, \alpha_1, \dots, \alpha_\mu)$$

where  $\alpha_i \equiv \beta_i \pmod{2 \cdot 3^{i-1}}$ ,  $0 \leq \alpha_i < 2 \cdot 3^{i-1}$  for  $i = 1, \dots, \mu$ .

**Lemma 2.1.** *Let  $s \in \mathcal{F}$  and  $a \in \mathbb{Z}$ . Then*

$$s \text{ admissible w.r.t. } a \iff \kappa(s) \text{ admissible w.r.t. } a.$$

**Proof.** (Induction on  $\mu = \ell(s)$ ).  $\mu = 0$  means  $s = (\alpha_0)$  and  $\kappa(s) = (0)$ .

$$\begin{aligned} s \text{ admissible w.r.t. } a &\iff a, 2^{\alpha_0} a = v_s(a) \in \mathbb{Z} \iff a = v_{\kappa(s)}(a) \in \mathbb{Z} \\ &\iff \kappa(s) \text{ admissible w.r.t. } a. \end{aligned}$$

 $\mu \rightarrow \mu + 1$ : let  $s = (\alpha_0, \dots, \alpha_{\mu+1})$ ,  $t = (\alpha_0, \dots, \alpha_{\mu})$  and  $r = (0, \alpha_{\mu+1})$ . Hence  $s = t \cdot r$ ,  $r \leq s$ , and

$$\begin{aligned} s \text{ admissible w.r.t. } a &\iff a, v_s(a), v_r(a) \in \mathbb{Z} && \text{by Lemma 1.6} \\ &\iff a, v_t(v_r(a)), v_r(a) \in \mathbb{Z} \\ &\iff a \in \mathbb{Z} \text{ and } t \text{ admissible w.r.t. } v_r(a) && \text{by Lemma 1.6} \\ &\iff a \in \mathbb{Z} \text{ and } \kappa(t) \text{ admissible w.r.t. } v_r(a), \end{aligned}$$

by the induction hypothesis since  $\ell(t) = \mu$ .

Now, for  $i = 1, \dots, \mu + 1$ , let  $\beta_i$  be the unique integer satisfying

$$\alpha_i \equiv \beta_i \pmod{2 \cdot 3^{i-1}}, \quad 0 \leq \beta_i < 2 \cdot 3^{i-1}. \quad (2.4)$$

Then  $\kappa(s) = (0, \beta_1, \dots, \beta_{\mu+1})$  and  $\kappa(t) = (0, \beta_1, \dots, \beta_{\mu})$ , and, with the notation  $r' := (0, \beta_{\mu+1})$ , one has  $\kappa(s) = \kappa(t) \cdot r'$ . Because of the equivalence

$$\kappa(s) = \kappa(t) \cdot r' \text{ admissible w.r.t. } a \iff \kappa(t) \text{ admissible w.r.t. } v_r(a),$$

the remaining point of the proof is to show

$$\kappa(t) \text{ admissible w.r.t. } v_r(a) \iff \kappa(t) \text{ admissible w.r.t. } v_r(a).$$

Since, by Lemma 1.7,

$$\kappa(t) \text{ admissible w.r.t. } z \iff \kappa(t) \text{ admissible w.r.t. } y \quad \text{for any } y \equiv z \pmod{3^\mu},$$

this amounts to proving that

$$v_{r'}(a) \equiv v_r(a) \pmod{3^\mu}. \quad (2.5)$$

An easy way to see (2.5) is to observe first that, for  $y, z \in \mathbb{Z}$  and  $y \equiv 2 \pmod{3}$  (which is by (1.5) equivalent to  $v_-(y) \in \mathbb{Z}$ )

$$\begin{aligned} y \equiv z \pmod{3^{\mu+1}} &\iff 2y - 1 \equiv 2z - 1 \pmod{3^{\mu+1}} \\ &\iff 3v_-(y) \equiv 3v_-(z) \pmod{3^{\mu+1}} \\ &\iff v_-(y) \equiv v_-(z) \pmod{3^\mu}. \end{aligned} \quad (2.6)$$

By (2.4) for  $i = \mu + 1$  and the fact that  $2^{2 \cdot 3^\mu} \equiv 1 \pmod{3^{\mu+1}}$ , one obtains

$$2^{\alpha_{\mu+1}} a \equiv 2^{\beta_{\mu+1}} a \pmod{3^{\mu+1}}$$

which induces by (2.6) the desired congruence

$$v_{r'}(a) = v_-(2^{\beta_{\mu+1}}) \equiv v_-(2^{\alpha_{\mu+1}}a) = v_r(a) \pmod{3^\mu}. \quad \square$$

Lemma 2.1 provides a means to calculate the cardinality of the set of all sequences of  $\mathcal{E}(a)$  associated to the predecessors  $x$  of  $a$  having exactly  $m$  values  $T^i(x) \equiv 0 \pmod{2}$  before they hit  $a$ , formally:

$$\mathcal{A}_m(a) := \{t \in \mathcal{E}(a) : |t| = m\}. \quad (2.7)$$

Clearly  $\mathcal{A}_m(a)$  is finite since, by Lemma 1.1,

$$t \in \mathcal{A}_m(a) \implies 2^m \left(\frac{2}{3}\right)^{\ell(t)} a > v_t(a) \geq 1 \implies \ell(t) < \frac{m \log 2 + \log a}{\log 3 - \log 2}.$$

Now consider the partitions of a given number  $m$  of the special form

$$m = k_0 + k_1 \cdot 2 \cdot 3^0 + k_2 \cdot 2 \cdot 3^1 + \dots + k_\mu \cdot 2 \cdot 3^{\mu-1}. \quad (2.8)$$

If  $s = (\alpha_0, \dots, \alpha_\mu)$  is a small sequence and  $k = (k_0, \dots, k_\mu)$  a  $(\mu + 1)$ -tuple fulfilling (2.8), the sequence

$$f(s, k) := (\alpha_0 + k_0, \alpha_1 + 2 \cdot 3^0 \cdot k_1, \dots, \alpha_\mu + 2 \cdot 3^{\mu-1} \cdot k_\mu) \in \mathcal{F}$$

satisfies

$$\kappa(f(s, k)) = s \quad \text{and} \quad |f(s, k)| = |s| + m. \quad (2.9)$$

This makes it reasonable to fix ideas by introducing a notation

$$p_\mu(m) := \left| \left\{ (k_0, \dots, k_\mu) \in \mathcal{F} : k_0 + \sum_{i=1}^\mu 2 \cdot 3^{i-1} \cdot k_i = m \right\} \right| \quad \text{for } m, \mu \in \mathbb{N}_0. \quad (2.10)$$

The numbers  $p_\mu(m)$  have the following vivid interpretation: suppose we are given coins of the  $\mu + 1$  different values

$$1, 2 \cdot 3^0, 2 \cdot 3^1, \dots, 2 \cdot 3^{\mu-1},$$

and assume that of each value sufficient coins have been supplied. Then  $p_\mu(m)$  is the number of different ways to change a cheque for the value  $m$  using only these coins; thereby two paying patterns have to be considered as equal if, for any value  $k_i$ , the number of coins of value  $k_i$  is equal in the two paying patterns.

Now the cardinality of the set  $\mathcal{A}_m(a)$  of (2.7) can easily be calculated. To do this, denote the set of sequences of  $\mathcal{A}_m(a)$  along which the predecessors of  $a$  take exactly  $m + \mu$  iterates to get to  $a$ ,

$$\mathcal{B}_{m, \mu}(a) := \{t \in \mathcal{A}_m(a) : \ell(t) = \mu\}, \quad (2.11)$$

and the set of small sequences of length  $\mu$  which are admissible w.r.t.  $a$ ,

$$\mathcal{G}_\mu(a) := \{s \in \kappa(\mathcal{E}(a)) : \ell(s) = \mu\} = \mathcal{S}_\mu \cap \mathcal{E}(a). \quad (2.12)$$

With (2.9), one now gets the formula

$$|\mathcal{B}_{m,\mu}(a)| = \sum_{s \in \mathcal{G}_\mu(a)} p_\mu(m - |s|) \quad (2.13)$$

or, since  $\mathcal{A}_m(a) = \bigcup \mathcal{B}_{m,\mu}(a)$  and with  $\mathcal{G}(a) := \kappa(\mathcal{E}(a)) = \bigcup \mathcal{G}_\mu(a)$ ,

$$|\mathcal{A}_m(a)| = \sum_{s \in \mathcal{G}(a)} \pi_{\ell(s)}(m - |s|).$$

**Lemma 2.2.** *Let  $a \in \mathbb{Z}$  and  $\mu \geq 1$ . Then*

$$\mathcal{G}_\mu(a) \neq \emptyset \iff \mathcal{G}_{\mu+1}(a) \neq \emptyset.$$

**Proof.**  $\Leftarrow$  is obvious. To prove  $\Rightarrow$ , let  $s = (0, \alpha_1, \dots, \alpha_\mu) \in \mathcal{G}_\mu(a)$  and denote  $t := (\alpha_1, \dots, \alpha_\mu)$  such that  $s = (0, 0) \cdot t$  (here  $\mu \geq 1$  is essential).

Case 1:  $v_s(a) \equiv 0 \pmod{3}$ . Then

$$\begin{aligned} v_s(a) = 3m &\implies v_t(a) = v_-^{-1}(v_s(a)) = \frac{1}{2}(3v_s(a) + 1) = \frac{1}{2}(9m + 1) \\ &\implies v_t(a) \equiv 5 \pmod{9} \end{aligned} \quad (2.14)$$

Let

$$s' = (0, \beta_1, \dots, \beta_{\mu+1}) := (0, 1, 2) \cdot t = (0, 1, 2 + \alpha_1, \alpha_2, \dots, \alpha_\mu).$$

Using the definition (2.1) it is easily verified that  $s' \in \mathcal{S}$ . It remains to show that  $s'$  is also admissible w.r.t.  $a$ . To do this, observe that

$$v_{s'}(a) = v_- (2v_-(2^2v_t(a)))$$

and write  $v_t(a) = 9n + 5$  (by (2.14)). Hence

$$2v_-(4v_t(a)) = \frac{2}{3}(2 \cdot 4 \cdot (9n + 5) - 1) = 48n + 26 \equiv 2 \pmod{3},$$

and  $v_{s'}(a) \in \mathbb{Z}$  follows by (1.5). Now one infers that  $s' \in \mathcal{G}_{\mu+1}(a)$  from Lemma 1.6.

Case 2:  $v_s(a) \equiv 1 \pmod{3}$ . Then, for  $s' := (0, 1) \cdot s$ , one has

$$v_{s'}(a) = v_-(2v_s(a)) \in \mathbb{Z} \quad \text{by (1.5),}$$

hence  $s' \in \mathcal{G}_{\mu+1}(a)$ .

Case 3:  $v_s(a) \equiv 2 \pmod{3}$ . Similarly,  $s' := (0, 0) \cdot s \in \mathcal{G}_{\mu+1}(a)$ .  $\square$ 

**Corollary 2.3.** *For  $a \in \mathbb{Z}$ ,  $a \equiv 0 \pmod{3} \iff \mathcal{G}(a) = \mathcal{G}_0(a)$ .*

**Proof.** By definition (2.1),  $\mathcal{S}_1 = \{(0, 0), (0, 1)\}$ . Using again (1.5),

$$v_{(0,0)}(a) = v_-(a) \in \mathbb{Z} \iff a \equiv 2 \pmod{3},$$

$$v_{(0,1)}(a) = v_-(2a) \in \mathbb{Z} \iff a \equiv 1 \pmod{3}.$$

Thus

$$a \equiv 0 \pmod{3} \iff \mathcal{G}_1(a) = \emptyset \iff \mathcal{G}_\mu(a) = \emptyset \text{ for all } \mu \geq 1,$$

the last equivalence being supplied by Lemma 2.2.  $\square$ 

An immediate consequence of this corollary is a description of the predecessor set of a number divisible by 3:

$$a \equiv 0 \pmod{3} \iff \mathcal{P}(a) = \{2^n a : n \in \mathbb{N}_0\}.$$

This is exactly Lemma 2 of Krasikov [4].

Moreover, it is possible to obtain information on the set of predecessors of any other noncyclic number  $a \in \mathbb{N}$ . To state this, recall the definition of  $\mathcal{P}_n(a)$  in (1.7). In addition, it is convenient to extend the definition of  $p_\mu(m)$  in (2.10) to numbers  $r \in \mathbb{R}$  instead of  $m$ :

$$p_\mu(r) := \begin{cases} 0 & \text{if } r < 0, \\ p_\mu([r]) & \text{if } r \geq 0, \end{cases}$$

where  $[r] := \sup \{n \in \mathbb{Z} : n \leq r\}$  is the Gauß bracket.

**Theorem 2.4.** *Let  $a, n \in \mathbb{N}$ , assume that  $a$  is noncyclic, and put  $\lambda = \log_2\left(\frac{3}{2}\right)$ . Then*

$$|\mathcal{P}_n(a)| \geq \sum_{s \in \mathcal{G}(a)} p_{\ell(s)}(n + \lambda \ell(s) - |s|).$$

Note that the sum on the right-hand side must be finite, despite the fact that, unless  $a \equiv 0 \pmod{3}$ , the set  $\mathcal{G}(a)$  is infinite by Lemma 2.2 and its corollary. On the other hand, it seems to be not easy to get an explicit formula giving the number of terms in this sum in dependence of  $a$ .

**Proof.** Because  $a$  is assumed to be noncyclic, Lemma 1.4 provides an injective map  $v_n^a : \mathcal{E}_n(a) \rightarrow \mathcal{P}_n(a)$ . Hence it suffices to estimate  $|\mathcal{E}_n(a)|$ .

$$\begin{aligned} t \in \mathcal{E}_n(a) &\iff 2^{n-1} < c(t) \leq 2^n && \text{by (1.7)} \\ &\iff 2^{n-1} < 2^{|t|} \left(\frac{2}{3}\right)^{\ell(t)} \leq 2^n \\ &\iff n-1 < |t| + \log_2\left(\frac{2}{3}\right) \ell(t) \leq n \\ &\iff n - \log_2\left(\frac{2}{3}\right) \ell(t) - 1 < |t| \leq n - \log_2\left(\frac{2}{3}\right) \ell(t) \\ &\iff |t| = [n + \lambda \ell(t)] \end{aligned}$$

by definition of the Gauß bracket  $[\cdot]$ . Using this equivalence,

$$\begin{aligned}
 |\mathcal{E}_n(a)| &= \sum_{\mu=0}^{\infty} |\{t \in \mathcal{E}_n(a) : \ell(t) = \mu\}| = \sum_{\mu=0}^{\infty} |\mathcal{B}_{[n+\lambda\mu], \mu}(a)| \\
 &= \sum_{\mu=0}^{\infty} \sum_{s \in \mathcal{B}_\mu(a)} p_\mu(n + \lambda\mu - |s|) \quad \text{by (2.13)} \\
 &= \sum_{\mu=0}^{\infty} \sum_{s \in \mathcal{B}_\mu(a)} p_\mu(n + \lambda\mu - |s|) \\
 &= \sum_{s \in \mathcal{B}(a)} p_{\ell(s)}(n + \lambda \ell(s) - |s|).
 \end{aligned}$$

This completes the proof.  $\square$ 

The intention of Theorem 2.4 is to give a hint for a decision whether or not there are numbers  $a$  having a predecessor set  $\mathcal{P}(a)$  with positive natural density. Indeed, in order to prove a statement like

$$\liminf_{n \rightarrow \infty} \frac{1}{2^n} |\{x \in \mathcal{P}(a) : x \leq 2^n a\}| > 0 \tag{2.15}$$

it would suffice to establish existence of a  $\delta > 0$  such that

$$2^n \delta \leq \sum_{s \in \mathcal{B}(a)} p_{\ell(s)}(n + \lambda \ell(s) - |s|) \leq |\mathcal{P}_n(a)| \quad \text{for } n \in \mathbb{N}. \tag{2.16}$$

For this reason, we are next looking for more information on the growth behaviour of the  $p_\mu$ . This can be studied by means of the classical device using “generating functions”, see, for instance, [3]. It is not difficult to write down the generating functions for the  $p_\mu$ : Denote for definiteness

$$c_0 = 1 \quad \text{and} \quad c_\mu = 2 \cdot 3^{\mu-1} \quad \text{for } \mu \geq 1.$$

Then, by (2.10), we have the Taylor expansion

$$f_\mu(z) = \frac{1}{(1 - z^{c_0})(1 - z^{c_1}) \cdots (1 - z^{c_\mu})} = \sum_{m=0}^{\infty} p_\mu(m) z^m. \tag{2.17}$$

Here  $f_\mu$  is a meromorphic function on the complex plane, all of whose singularities are lying on the unit circle. Thus, the above power series has radius of convergence  $r_\mu = 1$ , and the formula of Cauchy and Hadamard gives

$$\limsup_{m \rightarrow \infty} \sqrt{p_\mu(m)} = \frac{1}{r_\mu} = 1 \quad \text{for each } \mu \geq 0. \tag{2.18}$$

Moreover, as the product in (2.17) converges as  $\mu \rightarrow \infty$  whenever  $|z| < 1$ , we have

$$\limsup_{m \rightarrow \infty} \sqrt[m]{p_\infty(m)} = 1 \quad \text{where} \quad p_\infty(m) = \max_{\mu \geq 0} p_\mu(m).$$

Returning to relation (2.16), one concludes from (2.18) that each individual term in the sum of (2.16) does not grow sufficiently fast. Indeed, a relation

$$2^n \delta \leq p_{\ell(s)}(n + \lambda \ell(s) - |s|) \quad \text{for } n \in \mathbb{N},$$

for some  $\delta > 0$  and a sequence  $s \in \mathcal{G}(a)$ , would imply

$$\liminf_{n \rightarrow \infty} \sqrt[n]{p_{\ell(s)}(n + \lambda \ell(s) - |s|)} \geq 2.$$

With (2.18), this means that the part of a predecessor set  $\mathcal{P}(a)$  generated by just one small sequence  $s$  (via money changing) is very meager. This suggests that an essential part of a predecessor set consists of integers corresponding to a small sequence.

### 3. Averaging and small sequences

In this section we discuss a special averaging procedure based on the notion of small sequences. This procedure has been designed to get some information on the asymptotic behaviour of  $3n + 1$  predecessor sets. On the way, it leads to interesting combinatorics.

We investigate  $3n + 1$  predecessor sets in view of the formula given in Theorem 2.4. Denote for  $\mu \in \mathbb{N}_0$ ,  $k \in \mathbb{Z}$ , and  $a \in \mathbb{Q}$ 

$$g_a(k, \mu) := \begin{cases} |\{s \in \mathcal{G}_\mu(a) : |s| = k\}| & \text{if } k \geq 0 \text{ and } a \in \mathbb{Z}, \\ 0 & \text{otherwise.} \end{cases} \quad (3.1)$$

 $g_a(k, \mu)$  counts the number of small sequences  $s = (\alpha_0, \dots, \alpha_\mu)$  with  $|s| = \alpha_0 + \dots + \alpha_\mu = k$ , which are admissible w.r.t.  $a$ . In other words,  $g_a(k, \mu)$  counts the number of integers  $b$  which reach  $a$  after exactly  $k + \mu$  iterations of  $T$ , and during these iterations take exactly  $\mu$  intermediate values which are odd integers, and which, moreover, correspond to a small sequence, which means that between two consecutive odd integers in the trajectory of  $b$ , there are not “too many” even integers. We note that such an integer  $b$  corresponds to a small sequence  $s$  with  $c(s) = 2^{\mu+k}/3^\mu$ , and we are interested in counting the number of such  $b$  for which  $2^{n-1}a < b \leq 2^n a$ . Theorem 2.4 gives a lower estimate of this number.

We rewrite the estimate of Theorem 2.4 in terms of the  $g_a(k, \mu)$ :

$$|\mathcal{P}_n(a)| \geq \sum_{s \in \mathcal{G}(a)} p_{\ell(s)}(n + \lambda \ell(s) - |s|) = \sum_{\mu=0}^{\infty} \sum_{k=0}^{\infty} p_\mu(n + \lambda \mu - k) g_a(k, \mu), \quad (3.2)$$

where the constant  $\lambda = \log_2 \left(\frac{3}{2}\right)$  has been used. As a first step, we replace

$$p_\mu(n + \lambda\mu - k) \quad \text{by} \quad \begin{cases} 1 & \text{if } n + \lambda\mu - k \geq 0, \\ 0 & \text{otherwise} \end{cases}$$

in that formula. By (3.2), we infer that we have

$$S_a(n) := \sum_{\mu=0}^{\infty} \sum_{k=0}^{n+[\lambda\mu]} g_a(k, \mu) \leq |\mathcal{P}_n(a)|. \quad (3.3)$$

That is,  $S_a(n)$  provides a lower estimate for the number of  $3n + 1$  predecessors less than  $2^n a$  and greater than  $2^{n-1} a$  of a noncyclic integer  $a > 0$ .

We remark that the usual heuristics for the  $3n + 1$  problem indicate that most trajectories run forward have half their iterates even and half odd. Hence one expects that the dominant term in the sum  $S_a(n)$  should occur for terms  $g_a(k, \mu)$  having

$$k \approx \mu \approx \frac{\ln 2}{\ln \left(\frac{4}{3}\right)} n. \quad (3.4)$$

Assuming the  $3n + 1$  conjecture to be true, any single term  $g_a(k, \mu)$  satisfying (3.4) should (heuristically) be of size at least  $(2 - \varepsilon)^n$  as  $n \rightarrow \infty$ , for any fixed  $\varepsilon > 0$ .

We shall in this section study what happens when we approximate the sums  $S_a(n)$  by “averaging”. The idea of averaging is to get rid of the variable  $a$  in formula (3.3). First, since we know by Corollary 2.3 that  $g_a(k, \mu) = 0$  if  $a \equiv 0 \pmod{3}$  and  $\mu \geq 1$ , it seems to be reasonable to throw away the numbers  $a \equiv 0 \pmod{3}$  before averaging. This means, we should average over the set  $\{a \in \mathbb{Z} : a \not\equiv 0 \pmod{3}\}$  – but such a procedure is not well-defined as this is an infinite set. But we know by Corollary 1.7 that

$$g_a(k, \mu) = g_b(k, \mu) \quad \text{if } a \equiv b \pmod{3^\mu}.$$

Thus, we may consider

$$g(k, \mu) := \frac{1}{2 \cdot 3^{\mu-1}} \sum_{a=0}^{3^\mu-1} g_a(k, \mu) \quad \text{for } k \in \mathbb{Z}, \mu \in \mathbb{N}, \quad (3.5)$$

as an “average” of  $g_a(k, \mu)$  over all numbers  $a \not\equiv 0 \pmod{3}$ .

The subsequent couple of lemmas prepares the study of this function.

**Lemma 3.1.** *Let  $a, \mu \in \mathbb{Z}$ ,  $a \not\equiv 0 \pmod{3}$ ,  $\mu \geq 1$ , and  $s = (\alpha_0, \dots, \alpha_{\mu-1}) \in \mathcal{S}_{\mu-1}$ . Then there is exactly one  $\alpha_\mu \geq 0$  such that  $(\alpha_0, \dots, \alpha_\mu) \in \mathcal{G}_\mu(a)$ .*

**Proof.** It is well known that the multiplicative group  $\mathcal{S}(3^\mu)$  of invertible residue classes  $\pmod{3^\mu}$  is cyclic and that the residue class 2  $\pmod{3^\mu}$  is a generator. Hence, because  $a$  and  $3^\mu$  are coprime, the numbers

$$2^i a, \quad i = 0, \dots, 2 \cdot 3^{\mu-1} - 1$$

run once through the set of invertible residue classes  $\pmod{3^\mu}$ .

On the other hand, Corollary 1.7 implies that there is a  $y \in \mathcal{S}(3^\mu)$  such that

$$(\alpha_0, \dots, \alpha_{\mu-1}, 0) \in \mathcal{E}(b) \iff b \equiv y \pmod{3^\mu}. \quad (3.6)$$

By Corollary 2.3,  $y \not\equiv 0 \pmod{3}$ , that is,  $y$  is invertible  $\pmod{3^\mu}$ .

Thus there is exactly one  $\alpha_\mu$  with  $0 \leq \alpha_\mu < 2 \cdot 3^{\mu-1}$  satisfying  $2^{\alpha_\mu} \equiv y \pmod{3^\mu}$ . By (3.6),  $(\alpha_0, \dots, \alpha_{\mu-1}, 0)$  is admissible w.r.t.  $2^{\alpha_\mu} a$ . This implies that  $(\alpha_0, \dots, \alpha_\mu) \in \mathcal{E}(a)$  which completes the proof.  $\square$ 

**Corollary 3.2.** *For  $a, \mu \in \mathbb{Z}$ ,  $a \not\equiv 0 \pmod{3}$ ,  $\mu \geq 1$ , one has*

$$|\mathcal{G}_\mu(a)| = 2^{\mu-1} \cdot 3^{(\mu-1)(\mu-2)/2}.$$

**Proof.** By Lemma 3.1,  $|\mathcal{G}_\mu(a)| = |\mathcal{S}_{\mu-1}|$ . The definition of  $\mathcal{S}_{\mu-1}$  in (2.2) and (2.1) gives

$$|\mathcal{S}_{\mu-1}| = \prod_{i=1}^{\mu-1} (2 \cdot 3^{i-1}) = 2^{\mu-1} \cdot 3^{0+1+\dots+(\mu-2)}. \quad \square \quad (3.7)$$

By Lemma 3.1, it is possible to investigate the function  $g$  of (3.5) through the function

$$\psi(k, \mu) := |\{s \in \mathcal{S}_\mu : |s| = k\}| \quad \text{for integers } k, \mu. \quad (3.8)$$

The number  $\psi(k, \mu)$  can be interpreted as the number of different ways to distribute  $k$  indiscernible balls into  $\mu$  urns  $U_1, \dots, U_\mu$ , subject to the constraints that, for  $i = 1, \dots, \mu$ , the number of balls distributed to the urn  $U_i$  must be less than  $2 \cdot 3^{i-1}$ .

**Lemma 3.3.** *Let  $k, \mu$  be integers with  $\mu \geq 1$ . Then*

- (i)  $\psi(k, \mu) \neq 0 \iff 0 \leq k < 3^\mu - \mu$ ,
- (ii)  $\psi(k, \mu) = \sum_{k-2 \cdot 3^{\mu-1} < j \leq k} \psi(j, \mu - 1)$ ,
- (iii)  $\psi(k, \mu) = \psi(3^\mu - \mu - 1 - k, \mu)$ ,
- (iv)  $\psi(k, \mu) = 2^{\mu-1} \cdot 3^{(\mu-1)(\mu-2)/2} \iff 3^{\mu-1} - \mu \leq k < 2 \cdot 3^{\mu-1}$ .

**Proof.** (i) is clear by (2.3).

(ii) Let  $r := (\alpha_0, \dots, \alpha_{\mu-1}) \in \mathcal{S}_{\mu-1}$ , and define  $\tilde{r} := (\alpha_0, \dots, \alpha_{\mu-1}, k - |r|)$  for given  $k \in \mathbb{Z}$ . By (2.1),

$$\tilde{r} \in \mathcal{S}_\mu \iff 0 \leq k - |r| \leq 2 \cdot 3^{\mu-1} - 1 \iff k \geq |r| \geq k - 2 \cdot 3^{\mu-1} + 1.$$

This gives a one-one correspondence

$$\{\tilde{r} \in \mathcal{S}_\mu : |\tilde{r}| = k\} \leftrightarrow \{r \in \mathcal{S}_{\mu-1} : k - 2 \cdot 3^{\mu-1} < |r| \leq k\}. \quad (3.9)$$

(iii) Let  $s = (\alpha_0, \dots, \alpha_\mu) \in \mathcal{S}_\mu$ . Then  $\tilde{s} := (0, \beta_1, \dots, \beta_\mu)$  with

$$\beta_i := 2 \cdot 3^{i-1} - 1 - \alpha_i \quad \text{for } i = 1, \dots, \mu$$

is also a small sequence. Because  $|\tilde{s}| = \sum_{i=1}^\mu (2 \cdot 3^{i-1} - 1 - \alpha_i) = 3^\mu - 1 - \mu - |s|$ , there is a one-one correspondance

$$\{s \in \mathcal{S}_\mu : |s| = k\} \leftrightarrow \{\tilde{s} \in \mathcal{S}_\mu : |\tilde{s}| = 3^\mu - 1 - \mu - k\}.$$

(iv) By the definitions in (2.2) and (2.1),

$$r \in \mathcal{S}_{\mu-1} \implies 0 \leq |r| \leq \sum_{i=1}^{\mu-1} (2 \cdot 3^{i-1} - 1) = 3^{\mu-1} - \mu.$$

Therefore, the set on the right-hand side of (3.9) is equal to  $\mathcal{S}_{\mu-1}$  if and only if  $k - 2 \cdot 3^{\mu-1} < 0$  and  $k \geq 3^{\mu-1} - \mu$ . This is equivalent to  $3^{\mu-1} - \mu \leq k < 2 \cdot 3^{\mu-1}$ .  $\square$ 

**Corollary 3.4.** *With the definition (3.5),*

- (i)  $g(k, \mu) \neq 0 \iff 0 \leq k < 3^\mu - \mu$ ,
- (ii)  $g(k, \mu) = \sum_{k-2 \cdot 3^{\mu-1} < j \leq k} g(j, \mu - 1)/3$ ,
- (iii)  $g(k, \mu) = g(3^\mu - \mu - 1 - k, \mu)$ ,
- (iv)  $g(k, \mu) = 2^{\mu-2} \cdot 3^{(\mu-1)(\mu-4)/2} \iff 3^{\mu-1} - \mu \leq k < 2 \cdot 3^{\mu-1}$ .

**Proof.** Immediate by observing

$$\psi(k, \mu) = 2 \cdot 3^{\mu-1} \cdot g(k, \mu), \tag{3.10}$$

which follows from (3.5) and Corollary 1.7.  $\square$ 

The next step is to investigate the asymptotic behaviour of the function  $g$  as  $\mu$  tends to infinity. To this end, define

$$\phi_\mu : \mathbb{R} \rightarrow \mathbb{R}, \quad \phi_\mu(x) := c_\mu \cdot \psi([d_\mu x], \mu),$$

where  $c_\mu$  and  $d_\mu$  are chosen such that

$$\text{supp}(\phi_\mu) = [0, 1] \quad \text{and} \quad \int_0^1 \phi_\mu(x) dx = 1.$$

By (i) of Lemma 3.3,

$$\psi([x], \mu) \neq 0 \iff 0 \leq x < 3^\mu - \mu,$$

which implies  $d_\mu = 3^\mu - \mu$ . On the other hand,

$$\frac{1}{c_\mu} = \int_0^1 \psi([d_\mu x], \mu) dx = \sum_{i=0}^{3^\mu-\mu-1} \frac{1}{3^\mu - \mu} \psi(i, \mu) = \frac{2^\mu \cdot 3^{\mu(\mu-1)/2}}{3^\mu - \mu}, \tag{3.11}$$

using (3.7), (3.8), and (i) of Lemma 3.3. Hence

$$\phi_\mu(x) = \frac{3^\mu - \mu}{2^\mu \cdot 3^{\mu(\mu-1)/2}} \psi([(3^\mu - \mu)x], \mu) \quad \text{for } x \in \mathbb{R}. \quad (3.12)$$

**Theorem 3.5.** *The sequence  $(\phi_\mu)_{\mu \in \mathbb{N}}$  converges uniformly, as  $\mu \rightarrow \infty$ , to a nonnegative  $\mathcal{C}^\infty$ -function  $\phi$  on  $\mathbb{R}$  satisfying*

- (i)  $\text{supp}(\phi) = [0, 1]$  and  $\int_0^1 \phi(x) dx = 1$ ,
- (ii)  $\phi(x) = \frac{3}{2} \int_{3x-2}^{3x} \phi(\xi) d\xi$  for any  $x \in \mathbb{R}$ ,
- (iii)  $\phi(x) = \phi(1-x)$  for any  $x \in \mathbb{R}$ ,
- (iv)  $\phi(x) = \frac{3}{2}$  for  $\frac{1}{3} \leq x \leq \frac{2}{3}$ .

We sketch an argument to prove this theorem in the appendix; a rigorous proof is given in [8]. Moreover, it is proved in the appendix that  $\phi$  is uniquely determined by the conditions (i) and (ii) of the theorem. So far, the study of the “average”  $g(k, \mu)$  defined in (3.5) has revealed a connection to an interesting problem in combinatorics.

To see how to use the information collected up to now to discover something on  $3n + 1$  predecessor sets, we return to our basic inequality (3.3)

$$S_a(n) = \sum_{\mu=0}^{\infty} \sum_{k=0}^{n+[\lambda\mu]} g_a(k, \mu) \leq |\mathcal{P}_n(a)|.$$

According to the discussion at the end of Section 2, the growth behaviour of  $S_a(n)$  when  $n \rightarrow \infty$  is related to the “size” of the predecessor set  $\mathcal{P}(a)$ ; a weak type of positive density of  $\mathcal{P}(a)$  would follow if

$$\limsup_{n \rightarrow \infty} \frac{S_a(n)}{2^n} > 0. \quad (3.13)$$

To use our results on the averages  $g(k, \mu)$ , we add the following:

**Conjecture 3.6.** In some sense,  $g_a(k, \mu) \approx g(k, \mu)$  for large  $\mu$ .

There are some reasons why it should be possible to formulate this conjecture precisely, and to settle it [9]. The averaging procedure consists in using this conjecture and replacing throughout  $g_a$  by  $g$  in the sum defining  $S_a(n)$  to get

$$A_n := \sum_{\mu=0}^{\infty} \sum_{k=0}^{n+[\lambda\mu]} g(k, \mu) \approx S_a(n). \quad (3.14)$$

According to parts (ii) and (iv) of Corollary 3.4,

$$\sum_{k=0}^{n+[\lambda\mu]} g(k, \mu) = \begin{cases} 3g(n + [\lambda\mu], \mu + 1) & \text{if } n + \lambda\mu < 3^{\mu-1} - \mu, \\ 3 \cdot 2^{\mu-2} \cdot 3^{(\mu-1)(\mu-4)/2} & \text{otherwise.} \end{cases}$$

For abbreviation, let

$$K(n, \mu) = \min \{ n + [\lambda\mu], 3^{\mu-1} - \mu \}. \quad (3.15)$$

Then  $A_n$  is a single sum

$$A_n = \sum_{\mu=0}^{\infty} 3 g(K(n, \mu), \mu + 1). \quad (3.16)$$

We use the function  $\phi$  of Theorem 3.5 to approximate the  $g(k, \mu)$ : by convergence,

$$\phi(k) \approx c_{\mu} \cdot \psi([d_{\mu}k], \mu) \quad \text{for large } \mu. \quad (3.17)$$

Merging (3.10) into this, one obtains with (3.11)

$$\begin{aligned} g(k, \mu) &= \frac{\psi(k, \mu)}{2 \cdot 3^{\mu-1}} \approx \frac{1}{2 \cdot 3^{\mu-1} \cdot c_{\mu}} \phi\left(\frac{k}{d_{\mu}}\right) = \frac{2^{\mu} \cdot 3^{(\mu-1)(\mu-2)/2}}{3^{\mu} - \mu} \phi\left(\frac{k}{3^{\mu} - \mu}\right) \\ &\approx 2^{\mu} \cdot 3^{(\mu^2 - 5\mu + 2)/2} \phi(3^{-\mu}k). \end{aligned}$$

So we arrive at

$$g(K(n, \mu), \mu + 1) \approx 2^{\mu+1} \cdot 3^{(\mu^2 - 3\mu - 2)/2} \phi(3^{-(\mu+1)}K(n, \mu)),$$

and we infer the approximation

$$A_n \approx \sum_{\mu=0}^{\infty} 2^{\mu+1} \cdot 3^{\mu(\mu-3)/2} \phi(3^{-(\mu+1)}K(n, \mu)) =: \tilde{A}_n. \quad (3.18)$$

To get a relation like (3.13) in the approximation (3.18), we should have that  $\tilde{A}_n$  grows like  $2^n$  for large  $n$ . But, in fact, it is not even known whether the sum defining  $\tilde{A}_n$  is convergent or divergent. To illustrate the situation, consider the following estimate.

**Lemma 3.7.** *Let  $\phi$  be given by Theorem 3.5. Then*

$$\phi(3^{-\mu}x) \leq 4^{-\mu} \cdot 3^{-\mu(\mu-3)/2} x^{\mu} \phi(x) \quad \text{for } 0 \leq x \leq \frac{1}{9}.$$

**Proof.** If  $0 \leq 3x \leq 1$ , we derive from (iii) of Theorem 3.5 that

$$\phi(x) = \frac{3}{2} \int_0^{3x} \phi(\xi) d\xi.$$

To estimate the integral, compute the derivatives:

$$\phi'(x) = \frac{9}{2} \phi(3x) \quad \text{if } 0 \leq x \leq \frac{1}{3},$$

and

$$\phi''(x) = \frac{9}{2} \frac{d}{dx} \phi'(3x) = \frac{3^5}{2^2} \phi(9x) \quad \text{if } 0 \leq x \leq \frac{1}{9}.$$

This gives  $\phi''(x) \geq 0$  if  $0 \leq x \leq \frac{1}{9}$ , from which we conclude that  $\phi$  is a convex function on that interval. Hence the graph of  $\phi$  lies below the line connecting  $(0, \phi(0)) = (0, 0)$  and  $(x, \phi(x))$ , and we can estimate the integral by the area of the triangle:

$$\phi\left(\frac{x}{3}\right) = \frac{3}{2} \int_0^x \phi(\xi) d\xi \leq \frac{3x \phi(x)}{4},$$

which is the desired inequality if  $\mu = 1$ . The induction step is

$$\begin{aligned} \phi(3^{-(\mu+1)}x) &= \phi(3^{-1}(3^{-\mu}x)) \leq \frac{3}{4} \cdot 3^{-\mu}x \cdot \phi(3^{-\mu}x) \\ &\leq 4^{-1} \cdot 3^{-\mu+1}x \cdot 4^{-\mu} \cdot 3^{-\mu(\mu-3)/2}x^\mu \phi(x) \\ &= 4^{-(\mu+1)} \cdot 3^{-(\mu+1)(\mu-2)/2}x^{\mu+1} \phi(x). \quad \square \end{aligned}$$

It is instructive to see why this lemma does not suffice to show finiteness of  $\tilde{A}_n$  in (3.18). To apply the lemma, we have to find  $\tilde{\mu}$  and  $x \leq \frac{1}{9}$  such that  $3^{-\tilde{\mu}}x = 3^{-(\mu+1)}K(n, \mu)$ . Putting  $x = \frac{1}{9}$ , we get

$$\tilde{\mu} = \mu - \left( \frac{\ln K(n, \mu)}{\ln 3} + 1 \right).$$

By Lemma 3.7, we come to the estimate

$$\begin{aligned} \phi(3^{-(\mu+1)}K(n, \mu)) &= \phi(3^{-\tilde{\mu}-2}) \\ &\leq \exp\left(-\frac{1}{2}\tilde{\mu}^2 + \left(\frac{3}{2}\ln 3 - \ln 4 - \ln 9\right)\tilde{\mu}\right) \phi\left(\frac{1}{9}\right) \\ &= \exp\left(-\frac{1}{2}\mu^2 + \left(\frac{\ln K(n, \mu)}{\ln 3} + 1 - \frac{1}{2}\ln 3 - \ln 4\right)\mu + \gamma(n, \mu)\right) \phi\left(\frac{1}{9}\right) \end{aligned}$$

where

$$\gamma(n, \mu) = \left( \frac{\ln K(n, \mu)}{\ln 3} + 1 - \frac{1}{2}\ln 3 - \ln 4 \right) \left( \frac{\ln K(n, \mu)}{\ln 3} + 1 \right)$$

is bounded below. We use this to estimate a single term in the sum (3.18):

$$\begin{aligned} &2^{\mu+1} \cdot 3^{\mu(\mu-3)/2} \phi(3^{-(\mu+1)}K(n, \mu)) \\ &\leq \exp\left(\left(\frac{\ln K(n, \mu)}{\ln 3} + 1 - 2\ln 3 - \ln 2\right)\mu + \gamma(n, \mu)\right) \phi\left(\frac{1}{9}\right). \end{aligned}$$

This term tends to  $+\infty$  if  $\mu \rightarrow \infty$ , because we see by (3.15) that the coefficient of  $\mu$  is positive if  $\mu$  is sufficiently large.

Now, as we are not able to prove convergence of the sum (3.18), one could try to show its divergence. For this sake, one would need a lower estimate for the asymptotic behaviour of  $\phi$  when  $x \searrow 0$ . It is possible (with some sophistication) to derive such an estimate, but it seems to be more difficult to find one which proves divergence of the sum (3.18).

To conclude, let us return to the original  $3n+1$  problem. The relation between it and the stuff considered in this section is, roughly speaking, the following. Any sufficiently precise estimates concerning Conjecture 3.6 and the asymptotics of  $\phi$  when  $x \searrow 0$  convey new informations on  $3n + 1$  predecessor sets.

### Appendix: Sketch of a Proof of Theorem 3.5

Denote by  $\mathcal{B} = L^1([0, 1])$  the Banach space of integrable function on  $\mathbb{R}$  whose support is contained in the unit interval, consider the linear operator

$$T : \mathcal{B} \rightarrow \mathcal{B}, \quad Tf(x) := \int_{3x-2}^{3x} f(\xi) d\xi,$$

and denote for abbreviation

$$I(f) := \int_0^1 f(\xi) d\xi \quad \text{for } f \in \mathcal{B}.$$

Clearly, the function  $\phi$  of Theorem 3.5 is a fixed point of  $T$ .

It is easy to see that  $T$  is integral-preserving, i.e.  $I(Tf) = I(f)$  for each  $f \in \mathcal{B}$ . Now let  $f \in \mathcal{B}$  be such that  $I(f) = 0$ . Then

$$\begin{aligned} \|Tf(x)\|_1 &= \int_0^{1/3} \left| \frac{3}{2} \int_0^{3x} f(\xi) d\xi \right| dx + \int_{1/3}^{2/3} \left| \frac{3}{2} I(f) \right| dx + \int_{2/3}^1 \left| \frac{3}{2} \int_{3x-2}^1 f(\xi) d\xi \right| dx \\ &= \frac{3}{2} \int_0^{1/3} \left( \left| \int_0^{3x} f(\xi) d\xi \right| + \left| \int_{3x}^1 f(\xi) d\xi \right| \right) dx \leq \frac{1}{2} \|f\|_1. \end{aligned}$$

Hence,  $T$  is a contraction on the hyperplane

$$\mathcal{H} = \{f \in \mathcal{B} : I(f) = 0\},$$

from which we infer that the fixed point  $\phi \in \mathcal{B}$  is uniquely determined by  $T\phi = \phi$  and  $I(\phi) = 1$ . Moreover, for any given  $f \in \mathcal{B}$  the sequence  $(T^n f)_{n \in \mathbb{N}}$  converges in  $\mathcal{B}$  to  $I(f)\phi$ .

Now a proof of Theorem 3.5 may be effected by the following device: First construct a sequence of integral-preserving, linear operators  $T_\mu$  on  $\mathcal{B}$  with the properties

- (i)  $\phi_{\mu+1} = T_\mu \phi_\mu$  for each  $\mu \in \mathbb{N}$ .
- (ii)  $(T_\mu f)_{\mu \in \mathbb{N}}$  converges to  $Tf$  for each  $f \in \mathcal{B}$ , and this convergence is uniform on sets of uniformly bounded functions.
- (iii) There is a  $\theta < 1$  such that  $\|T_\mu f\|_1 \leq \theta \|f\|_1$  for each  $f \in \mathcal{H}$  and each  $\mu \geq \mu_0$ , for some sufficiently large  $\mu_0$ .

Then it is possible to derive from these properties that the sequence  $(\phi_\mu)$  converges in  $L^1$  to  $\phi$ . Finally, as we know that the  $\phi_\mu$  are monotone functions on each of the intervals  $[0, \frac{1}{3}]$ ,  $[\frac{1}{3}, \frac{2}{3}]$ , and  $[\frac{2}{3}, 1]$ , we can employ a little exercise in real analysis to infer uniform convergence from  $L^1$  convergence.

**References**

- [1] C. Böhm and G. Sontacchi, On the existence of cycles of given length in integer sequences like  $x_{n+1} = x_n/2$  if  $x_n$  even, and  $x_{n+1} = 3x_n + 1$  otherwise, *Atti Accad. Naz. Lincol Cl. Sci. Fis., Mat. e Nat., Rend. ser. 8 LXIV* (1978) 260–264.
- [2] R.E. Crandall. On the “3x+1” problem, *Math. Comp. 32* (1978) 1281–1292.
- [3] G.H. Hardy and E.M. Wright, An Introduction to the Theory of Numbers (Oxford University Press, Oxford, 5th ed., 1979).
- [4] I. Krasikov, How many numbers satisfy the 3x+1 conjecture? *Internat. J. Math. Math. Sci.* 12 (1989) 791–796.
- [5] J.C. Lagarias, The 3x+1 problem and its generalizations, *Amer. Math. Monthly* 92 (1985) 3–21.
- [6] J.C. Lagarias, 3x+1 Problem Annotated Bibliography 1991
- [7] R. Terras, A stopping time problem on the positive integers, *Acta Arith.* 30 (1976) 241–252.
- [8] G. Wirsching, Balls in constrained urns, preprint, *Kath. Univ. Eichstätt*, 1992.
- [9] G. Wirsching, A Markov chain underlying the backward Syracuse algorithm, *Rev. Roumuine Math. Pures Appl.* 39 (1994) 915–926.