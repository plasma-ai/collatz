AUTOMATA FINITENESS CRITERION IN TERMS OF VAN DER PUT SERIES OF AUTOMATA FUNCTIONS

VLADIMIR ANASHIN

*To Professor Igor Volovich on the occasion of his 65-th birthday*

Abstract. In the paper we develop the p-adic theory of discrete automata. Every automaton A (transducer) whose input/output alphabets consist of p symbols can be associated to a continuous (in fact, 1-Lipschitz) map from p- adic integers to p integers, the automaton function fA. The p-adic theory (in particular, the p-adic ergodic theory) turned out to be very efficient in a study of properties of automata expressed via properties of automata functions. In the paper we prove a criterion for finiteness of the number of states of automa- ton in terms of van der Put series of the automaton function. The criterion displays connections between p-adic analysis and the theory of automata se- quences.

1. Introduction
The p-adic numbers, which appeared more than a century ago in Kurt Hensel’s works as a pure mathematical construction, see e.g. [7], at the end of XX century were recognized as a base for adequate descriptions of physical, biological, cogni- tive and information processing phenomena. The pioneer papers in these studies were works of Vladimirov and Volovich [12], [13], [15] followed by monograph [14]. Although the papers (and the monograph) are focused on application of the p-adic theory to mathematical physics, the impact of these works was much wider than physical models only: Inspired by these works, many scientists started applying p-adic methods to their own areas of research. Now the p-adic theory, and wider, ultrametric analysis and ultrametric dynamics, is a rapidly developing area that finds applications to various sciences (physics, biology, genetics, cognitive sciences,

# arXiv:1112.5089v1 [cs.FL] 21 Dec 2011

information sciences, computer science, cryptology, numerical methods, etc.). On the contemporary state-of-the art, the interested reader is referred to the mono- graph [2] and references therein. The current paper concerns application of p-adic methods to automata theory, the both mathematical and applied science which has numerous applications in engineering sciences, linguistics, computer science, etc. The paper displays tight connections between the p-adic theory and the theory of automata sequences. Note also that automata may be regarded as a mathematical model of the ‘causality law’, [18]; so the present paper may have some relations to physics as well.

2000 *Mathematics Subject Classification.* Primary 11E95; Secondary 11B85, 68Q70. *Key words and phrases.* Automaton, finiteness conditions, p-adic numbers, van der Put series, automata sequences. Supported in parts by Russian Foundation for Basic Research grant No 09-01-00653-a and by Chinese Academy of Sciences visiting professorship for senior international scientists grant No 2009G2-11.

2 VLADIMIR ANASHIN

By the definition, the (non-initial) automaton is 5-tuple A = 〈I, S, O,S,O〉 where I is a finite set, the input alphabet; O is a finite set, the output alphabet; S is a non- empty (possibly, infinite) set of states; S : I × S → S is a state transition function; O: I × S → O is an output function. The automaton where both input alphabet I and output alphabet O are non-empty is called the transducer, see e.g. [1]; the automaton where the input alphabet is empty whereas the output alphabet is not empty is called the generator. The initial automaton A(s₀) = 〈I, S, O,S,O,s₀〉 is an automaton A where one state s₀ ∈ S is fixed; it is called the initial state. We stress that the definition of the initial automaton A(s₀) is nearly the same as the one of Mealy automaton (see e.g. [4]) with the only important difference: the set of states S of A(s₀) is not necessarily finite. Given a non-empty alphabet A, its elements are called symbols, or letters. By the definition, a word of length n over alphabet A is a finite sequence (stretching from right to left) αn−1· · · α₁α₀, where αn−1,...,α₁,α₀ ∈ A. The empty word is a sequence of length 0, that is, the one that contains no symbols. Hereinafter the length of the word w is denoted via |w|. Given a word w = αn−1· · · α₁α₀, any word v = αk−1· · · α₁α₀, k ≤ n, is called a prefix of the word w; whereas any word u = αn−1· · · αi+1αi, 0 ≤ i ≤ n − 1 is called a suffix of the word w. Given words a = αn−1· · · α₁α₀ and b = βk−1· · · β₁β₀, the concatenation a ◦ b is the following word (of length n + k):

a ◦ b = αn−1· · · α₁α₀βk−1· · · β₁β₀.

Given an input word w = χn−1· · · χ₁χ₀ over the alphabet I, an initial transducer A(s₀) = 〈I, S, O,S,O,s₀〉 transforms w to output word w ′ = ξn−1· · · ξ₁ξ₀ over the output alphabet O as follows (cf. Figure 1): Initially the transducer A(s₀) is at the state s₀; accepting the input symbol χ₀ ∈ I, the transducer outputs the symbol ξ₀ = O(χ₀,so)∈O and reaches the state s₁ = S(χ₀,s₀)∈S; then the transducer accepts the next input symbol χ₁ ∈ I, reaches the state s₂ = S(χ₁,s₁)∈S, outputs ξ₁ = O(χ₁,s₁)∈O, and the routine repeats. Throughout the paper, ‘automaton’ mostly

state transition

s i+1= S(χi,si)

S

input · · · χi+1χisi

O output ξ i= O(χi,si) ξ i ξ i−1· · · ξ₀

Figure 1. Initial transducer, schematically

stands for ‘initial automaton’; we make corresponding remarks if not. Further in the paper we mostly consider transducers. Furthermore, throughout the paper we consider only reachable transducers; that is, we assume that all the states of an

AUTOMATA FINITENESS CRITERION 3

initial transducer A(s₀) are reachable from s₀: Given s ∈ S, there exists input word w over alphabet I such that after the word w has been feeded to the automaton A(s₀), the automaton reaches the state s. A reachable transducer is called finite if its set S of states is finite, and is called infinite if otherwise. To the initial automaton A(s₀) we put into a correspondence a family F(A) of all subautomata A(s) = 〈I, S˜, O, S,˜ O,s ˜ 〉, s ∈ S, where S˜=S˜(s) ⊂ S is the set of all states that are reachable from the state s and S,˜ O˜ are respective restrictions of the state transition and output functions S,O on I × S˜. Hereinafter in the paper the word ‘automaton’ stands for an initial transducer whose input and output alphabet consists of p symbols. We mostly assume that p is a prime although many of further results (for instance, the following Theorem 2.2) are true without this restriction and so we identify input/output symbols with the
p-element field Fp= {0, 1,...,p − 1}. Thus, for every n = 1, 2, 3,... the automaton
A(s₀) = 〈Fp, S, Fp,S,O,s₀〉 maps n-letter words over Fpto n-letter words over Fp according to the procedure described above, cf. Figure 1. We identify n-letter words over Fpwith non-negative integers in a natural way: Given an n-letter word w = χn−1χn−2· · · χ₀ (i.e., χi∈ Fpfor i = 0, 1, 2,...,n − 1), we consider w as a base-p expansion of the number χ₀ + χ₁ · p + · · · + χn−1· p n−1. In turn, the latter number can be considered as an element of the residue ring Z/p n Z modulo p n. Thus, to every automaton A there corresponds a map fn,Afrom Z/p n Z to Z/p n
Z, for every n = 1, 2, 3,....
Note that when necessary we may also identify n-letter words over Fpwith elements of F n p, the n-th Cartesian power of Fp; so further we use these one-to-one correspondences between n-letter words and residues modulo p n (as well as between the words and elements from F n

p) without extra comments.
In a similar manner, every automaton A = A(s₀) defines a map fAfrom Zpto Zp: Given an infinite word w = ...χn−1χn−2· · · χ₀ (that is, an infinite sequence) over Fpwe consider a p-adic integer whose p-adic canonical expansion is z = z(w) = χ₀ + χ₁ · p + · · · + χn−1· p n−1 + · · ·; so, by the definition, for every z ∈ Zpwe put

(1.1) δi(fA(z)) = O(δi(z),si) (i = 0, 1, 2,...),

where si= S(δi−1(z),si−1), i = 1, 2,..., and δi(z) is the i-th ‘p-adic digit’ of z; that is, the i-th term coefficient in the p-adic canonical representation of z: δ i

(z) = χi∈ Fp, i = 0, 1, 2,.... The so defined map fAis called the automaton
function (or, the automaton map) of the automaton A. The point is that the class of all automata functions that correspond to automata with p-letter input/output alphabets coincides with the class of all maps from Zpto Zpthat satisfy p-adic Lipschitz condition with a constant 1 (1-Lipschitz maps, for brevity), see further Theorem 2.2. The claim of the theorem is not a completely new result: Actually the claim can be derived from a more general result on asynchronous automata [6, Proposition 3.7]; also, in a special case p = 2 the claim was proved in [16]. Nonetheless, as we consider only synchronous automata, however, for arbitrary p, further in Section 2 we present a direct ‘p-adic’ proof of Theorem 2.2. Thus, to study automata functions one can apply various techniques of p-adic analysis. We note that the p-adic approach (and wider the non-Archimedean one) has already been successfully applied to automata theory. Seemingly the paper [8] is the first one where the p-adic techniques is applied to study automata functions;

4 VLADIMIR ANASHIN

the paper deals with linearity conditions of automata maps. For application of the non-Archimedean methods to automata and formal languages see expository paper [10] and references therein; for applications to automata and group theory see [6, 5]. In [16, 18, 17] the 2-adic methods are used to study binary automata (the ones whose input/output alphabet is F₂), in particular, to obtain the finiteness criterion for these automata. In monograph [2] the p-adic ergodic theory is studied (see numerous references therein) aiming at applications to computer science and cryptography (in particular, to automata theory, to pseudorandom number gener- ation and to stream cipher design) as well as to applications in other areas like quantum theory, cognitive sciences and genetics. The central result of the paper is the finiteness criterion for automata in terms van der Put series of automata function, Theorem 4.2. Compared to the finiteness criterion from [17], our’s criterion

- is more general (p is arbitrary prime, and not only p = 2 as in [17]);
- is more convenient, as the criterion from [17] is in terms of values of func- tions δi(fA), i = 0, 1, 2,..., which are difficult (or even impossible) to obtain from standard p-adic representations of functions; whereas our’s directly uses one of these standard representations, the van der Put series.
## The paper is organized as follows:

- In Section 2 we show that the class of all automata functions of au- tomata with p-letter input/output alphabets coincides with the class of all 1-Lipschitz functions defined on Zpand valuated in Zp.
- In Section 3 we remind basic facts about van der Put series; for instance, the criterion if a function is 1-Lipschitz, in terms of its van der Put series.
- In Section 4 we prove main result of the paper, the automaton finiteness criterion in terms of van der Put series of the automaton function.
- We conclude in Section 5.
2. Automata functions = 1-Lipschitz functions
In the section, we prove that automata functions constitutes the class of all 1-Lipschitz functions. We first remind a characterization of 1-Lipschitz functions f : Zp→ Zpvia properties of coordinate functions; the latter are functions δi(f (x)) defined on Zpand valuated in Fp= {0, 1,...,p − 1}. The i-th coordinate function is merely a value of coefficient of the i-th term in a canonical p-adic expansion of f (x).

Proposition 2.1 (cf. [2, Proposition 3.35]). A function f : Zp→ Zpis 1-Lipschitz if and only if for every i = 1, 2,... the i-th coordinate function δi(f (x)) does not depend on δi+k(x), for all k = 1, 2,....

Theorem 2.2. The automaton function fA(s0): Zp→ Zpof the automaton A(s₀) = 〈Fp, S, Fp,S,O,s₀〉 is 1-Lipschitz. Conversely, for every 1-Lipschitz function f : Zp→ Zpthere exists an automaton A(s₀) = 〈Fp, S, Fp,S,O,s₀〉 such that f = fA(s0).

Proof. As si= S(δi−1(z)),si−1) for every i = 1, 2..., the i-th output symbol ξ i= δi(fA(z)) depends only on input symbols χ₀,χ₁,...,χi; that is

δ i (fA(z)) = ψi(δ₀(z),δ₁(z),...,δi(z))

for all i = 0, 1, 2,... and for suitable maps ψi: F ip+1 → Fp. That is, f = fA(s0): Zp→ Zpis of the form

∑ ∞∑∞ (2.2) f : x = χip i 7→ f (x) = ψi(χ₀,...,χi)p i. i=0 i=0 By Proposition 2.1 this means that the function fA(s0)is 1-Lipschitz. Conversely, let f : Zp→ Zpbe a 1-Lipschitz map; the by Proposition 2.1 f may be represented in the form (2.2) for suitable maps ψi: F ip+1 → Fp. We now construct an automaton A(s₀) = 〈Fp, S, Fp,S,O,s₀〉 such that fA(s0)= f. Let F ⋆ pbe a set of all non-empty words over the alphabet Fp. We consider these words as base-p expansions of numbers from N = {1, 2, 3,...} and enumerate all these words by integers 1, 2, 3,... in lexicographical order in accordance with the natural order on Fp: 0<1<2< · · · < p − 1. This way we establish a one-to-one correspondence between the words w ∈ F ⋆ Pand integers i ∈ N: w ↔ ν(w), i ↔ ω(i) (ν(w) ∈ N, ω(i) ∈ F ⋆ p ). Note that ν(ω(i)) = i, ω(ν(w)) = w for all i ∈ N and all non-empty words from w ∈ F ⋆ p. Assume that ω(0) is empty word. Now put S = N₀ = {0, 1, 2, 3,...}, the set of all states of the automaton A under construction, and take the initial state s₀ = 0. The state transition function S is defined as follows:

(2.3) S(r,i) = ν(r ◦ ω(i)),

where i = 0, 1, 2,... and r ∈ Fp. That is, S(r,i) is the number of the word r ◦ ω(i) that is a concatenation of the word ω(i) (the word that has number i), the prefix, with the single-letter word r, the suffix. Now consider a one-to-one map θn(χn−1· · · χ₁χ₀) = (χ₀,χ₁,...,χn−1) from the n-letter words onto F n pand define the output function of the automaton A as follows:

(2.4) O(r,i) = ψ|ω(i)|(θ|ω(i)|+1(r ◦ ω(i))),

where i = 0, 1, 2,... and r ∈ Fp. As both f and fA(s0)are 1-Lipschitz, thus continuous with respect to p-adic metric, and as N₀ is dense in Zp, to prove that f = fA(s0)is suffices to show that

(2.5) fA(s0)( ˜w) ≡ f ( ˜w) (mod p |w|) )

for all finite non-empty words w ∈ F ⋆ p, where w˜∈N₀ stands for a integer whose base-p expansion is w. We prove that (2.5) holds for all w ∈ F ⋆ ponce |w| = n > 0 by induction on n. If n = 1 then w˜∈Fp; so once w is feeded to A, the automaton reaches the state S(w, 0) = ν(w) (cf. (2.3)) and outputs O(w, 0) = ψ₀(θ₁(w)) = f ( ˜w) mod p (cf. (2.4)), see (2.2). Thus, (2.5) holds in this case. Now assume that (2.5) holds for all w ∈ F ⋆ psuch that |w| = n < k and prove that (2.5) holds also when |w| = n = k. Represent w = r ◦ v, where r ∈ Fpand |v| = n − 1. By the induction hypothesis, after the word v has been feeded to A, the automaton reaches the state ν(v) and outputs the word v₁ of length n − 1 such that ˜v₁ ≡ f (˜v) mod p n−1. Next, being feeded by the letter r, the automaton (which is in the state ν(v) now) outputs the letter O(r,ν(v)) = ψ|ω(ν(v))|(θ|ω(ν(v))|+1(r ◦ ω(ν(v)))) = ψ|v|(θ|v|+1(r ◦ v)). This means that once feeded by w, the automaton A(s₀) outputs the word v₂ = (ψ|v|(θ|v|+1(r◦v)))◦v₁. However, ˜v₂ ≡ f ( ˜w) (mod p n ), cf. (2.2).

6 VLADIMIR ANASHIN

Note 2.3. From the proof of Theorem 2.2 it is clear that the mapping

f n,A(s0): Z/p n Z→Z/p n Z

is just a reduction modulo p n of the automaton function fA(s0): fn,A(s0)= fA(s0)mod p n
for all n = 1, 2, 3,....

We remind that the reduction map modulo p n is the map modp n : Zp→ Z/p n Z n ∑−1 i n such that x mod p = in=0 δ i

(x)p; that is, the map modp just deletes all terms
starting with the n-th one in the canonical p-adic expansion of x. Note that modp n

is a continuous ring epimorphism of Zponto the residue ring Z/p n

Z. Thus, given a
1-Lipschitz map f : Zp→ Zp, the reduction modulo p n f mod p n : Z/p n Z→Z/p n Z such that (f mod p n )(x) = f (x) mod p n is well defined by Proposition 2.1; that is, the so defined map f mod p n does not depend on the choice of representatives in co-sets with respect to the ideal p n Zp. Further, given a 1-Lipschitz function f : Zp→ Zpvia Afwe denote an initial transducer 〈Fp, S, Fp,S,O,so〉 whose automaton function is f; that is, fAf= f. Note that the automaton Afis not unique: There are many automata that has the same automaton function. However, this non-uniqueness will not cause misun- derstanding since in the paper we are mostly interested with automata functions rather than with ‘internal structure’ (e.g., with state sets, state transition and output functions, etc.) of automata themselves.

3. Van der Put series of 1-Lipschitz functions
Now we remind definition and some properties of van der Put series, see e.g. [9, 11] for details. Given a continuous function f : Zp→ Zp, there exists a unique sequence B₀,B₁,B₂,... of p-adic integers such that

∑ ∞ (3.6) f (x) = Bmχ(m,x) m=0 for all x ∈ Zp, where { −n 1, if |x − m| p ≤ p χ(m,x) = 0, otherwise

and n = 1 if m = 0; n is uniquely defined by the inequality p n−1 ≤ m ≤ p n − 1 otherwise. The right side series in (3.6) is called the van der Put series of the
function f. Note that the sequence B₀,B₁,...,Bm,... of van der Put coefficients of
the function f tends p-adically to 0 as m → ∞, and the series converges uniformly
on Zp. Vice versa, if a sequence B₀,B₁,...,Bm,... of p-adic integers tends p-
adically to 0 as m → ∞, then the the series in the right part of (3.6) converges uniformly on Zpand thus define a continuous function f : Zp→ Zp. The number n in the definition of χ(m,x) has a very natural meaning; it is just the number of digits in a base-p expansion of m ∈ N₀: ⌊ ⌋ logpm = (the number of digits in a base-p expansion for m) − 1; ⌊ ⌋ ⌊ ⌋ therefore n = logpm + 1 for all m ∈ N₀ (that is why we assume logp0 = 0). Note that coefficients Bmare related to the values of the function f in the following way: Let m = m₀ +... + mn−2p n−2 + mn−1p n−1 be a base-p expansion

for m, i.e., mj∈ {0,...,p − 1}, j = 0, 1,...,n − 1 and mn−16= 0, then
{ f (m) − f (m − mn−1p n−1 ), if m ≥ p; (3.7) Bm= f (m), if otherwise.

It worth noticing also that χ(m,x) is merely a characteristic function of the ball B p −⌊logp m⌋−1(m) = m + p⌊ logpm⌋−1 Zpof radius p −⌊logpm⌋−1 centered at m ∈ N₀: (3.8) { { 1, if x ≡ m (mod p⌊ logpm⌋+1

); 1, if x ∈ B
p −⌊logp m⌋−1(m); χ(m,x) = = 0, if otherwise 0, if otherwise

Theorem 3.1 (Anashin-Khrennikov-Yurova, [3]). The function f : Zp→ Zpis 1-Lipschitz if and only if it can be represented as

∑ ∞ (3.9) f (x) = bmp⌊ logpm⌋χ(m,x),

m=0

where bm∈ Zpfor m = 0, 1, 2,...

4. Main theorem
We first remind some notions and facts from the theory of automata sequences following [1]. An infinite sequence a = (ai) ∞ i=0over a finite alphabet A, #A = L < ∞, is called p-automatic if there exists a finite transducer T = 〈Fp, S, A,S,O,s₀〉 such that for all n = 0, 1, 2,..., if T is feeded by the word χkχk−1· · · χ₀ which is a base-p expansion of n = χ₀ + χ₁p + · · · χkp k, χk6= 0 if n 6= 0, then the k-th output symbol of T is an; or, in other words, such that δk A (fT(n)) = anfor all n ∈ N₀, where k = ⌊logpn⌋ and δk A

(r) stands for the k-th digit in the base-L expansion of r.
The p-kernel of the sequence a is the set kerp(a) of all subsequences (ajpm+t) ∞ j=0, m = 0, 1, 2,..., 0 ≤ t < p m.

Theorem 4.1 (Automaticity criterion, cf. [1, Theorem 6.6.2]). Let p ≥ 2; then the sequence a is p-automatic if and only if its p-kernel is finite.

Now we are able to state the main result of the paper:

Theorem 4.2 (Automata finiteness criterion). Given a 1-Lipschitz function f : Zp→ Zprepresented by van der Put series (3.9),

∑ ∞ f (x) = bmp⌊ logpm⌋χ(m,x),

m=0

the function f is the automaton function of a finite automaton if and only if the following conditions hold simultaneously:

(i) all coefficients bm, m = 0, 1, 2,..., constitute a finite subset Bf⊂Q∩Zp, and (ii) the p-kernel of the sequence (bm)
∞ m=0is finite.

Note 4.3. Condition (ii) of the theorem is equivalent to the condition that the sequence (bm) ∞ m=0is p-automatic, cf. Theorem 4.1.

8 VLADIMIR ANASHIN

Now we are going to present equivalent statement of Theorem 4.2, in terms of formal power series. Given a q-element field Fq, denote via Fq[[X]] the ring of formal power series in variable X over Fq: {} ∑ ∞ Fq[[X]] = aiX i : ai∈ Fq; i=0 denote via Fq((X)) the ring of formal Laurent series over Fq: { ∞ } ∑ Fq((X)) = aiX i : n₀ ∈ N₀,ai∈ Fq. i=−n₀ Denote via Fq(X) the field of (univariate) rational functions over Fq: {} u(X) Fq(X) = : u(X),v(X) ∈ Fp[X],u(X) 6= 0, v(X)

where Fp[X] is the ring of polynomials in variable X over Fq. As the field Fq((X)) contains a subfield Fq(X∑), it is possible to define algebraicity over Fq(X): A formal ∞ i Laurent series F (X) = i=−n0 aiX is algebraic over Fp(X) if and only if there exist d ∈ N and polynomials u₀(X),...,ud(X ) ∈ Fp[X], not all zero, such that in the field Fq((X)) the following identity holds:

u₀(X) + u₁(X ) · F (X) + · · · + ud(X ) · (F (X)) d = 0.

Now we remind Christol’s theorem, [1, Theorem 12.2.5]:

Theorem 4.4 (Christol). Let p be a prime, and let a = (ai) ∞ i=0be infinite sequence over a finite non-empty alphabet A. The sequence a is p-automatic if and only if there exists an integer ℓ ∈ N and an injection τ :A→Fpℓ such that the formal ∑∞ i power series i=0 τ (ai)X is algebraic over Fpℓ(X).

By Christol’s theorem, we now may replace condition (ii) from the statement of Theorem 4.2 by equivalent one, thus getting an equivalent finiteness criterion:

Theorem 4.5 (Automata finiteness criterion, equivalent). Given a 1-Lipschitz function f : Zp→ Zprepresented by van der Put series (3.9), the function f is the automaton function of a finite automaton if and only if the following conditions hold simultaneously:

(i) all coefficients bm, m = 0, 1, 2,..., constitute a finite subset Bf⊂Q∩Zp, and (ii) under a suitable injection τ : Bf→ Fpℓ, the formal power series
∑ ∞ τ (bm)X m

m=0 over Fpℓ is algebraic over Fpℓ(X).

Proof of Theorem 4.2. Given a 1-Lipschitz function f, for n ∈ N₀, k ≥ ⌊logpn⌋ + 1 consider functions fn,k: Zp→ Zpdefined as follows: 1 (k k) f n,k(z) =kf (n + p z) − (f (n) mod p); z ∈ Zp. p The function f is an automaton function of a finite automaton if and only if in the collection F of functions fn,k(n ∈ N₀, k ∈ N, k ≥ ⌊logpn⌋ +1) contains only finitely

many pairwise distinct functions: Note that fn,kis the automaton function that corresponds to the automaton A(s(nk)) = 〈Fp, S, Fp,S,O,s(nk)〉, where s(nk)∈S is the state the automaton A = Af= 〈Fp, S, Fp,S,O,s₀〉 reaches after it has been feeded with the input word nk(of length p k ) that corresponds to a base-p expansion of n (so the word nkmay contain some leading zeros that correspond to higher order digits of the expansion). Note that by Theorem 3.1, bn+pks= p1 k(f (n + p k

s) − f (n)) =
p1 k(f (n + p k

s) −
(f (n) mod p k )) − p1 k(f (n) − (f (n) mod p k )) = fn,k(s) − fn,k(0) if n ≤ p k − 1 and s ∈ {1, 2,...,p − 1}, cf. (3.7); so the finiteness of F implies that in the sequence (bm) ∞ m=0there are only finitely many pairwise distinct terms. We proceed with this in mind. Take n ∈ N₀ and k ≥ ⌊logpn⌋ + 1. By (3.9), the value f (n + p k

z) can be
represented as f (n + p k

z) = An,k(z) + Bn,k(z), where p ∑ k −1
(4.10) An,k(z) = bmp ⌊logpm⌋ χ(m,n + p k

z);
m=0 ∑ ∞ (4.11) Bn,k(z) = bmp ⌊logpm⌋ χ(m,n + p k

z).
m=pk

By (3.8), once m ≤ p k − 1, the equality χ(m,n + p k

z) = 0 holds if and only if m 6≡ n
(mod p ⌊logpm⌋+1 ); and once m ≥ p k, the equality χ(m,n + p k

z) = 0 holds if and
only if m 6≡ n (mod p ⌊logpm⌋+1 ) (note that ⌊logpm⌋ + 1 ≥ k + 1 under conditions of the latter case); thus

(4.12) p ∑ k −1 An,k(z) = bmp ⌊logpm⌋ χ(m,n); m=0 (4.13) ∑ ∞ ∑ ∞ Bn,k(z) = bn+pktp k+⌊logpt⌋ χ(n + p k t,n + p k

z) = bn+pktp
k+⌊logpt⌋ χ(t,z). t=1 t=1

From here in particular it follows that An,k(z) does not depend on z and that Bn,k(z) ≡ 0 (mod p k ) for all z ∈ Zp; consequently,

1 (k) (4.14) fn,k(z) = k An,k(0) + Bn,k(z) − (An,k(0) mod p) = Cn,k+ Dn,k(z), p

where 1 (k) (4.15) Cn,k= k An,k(0) − (An,k(0) mod p); p ∑ ∞ (4.16) Dn,k(z) = bn+pktp ⌊logpt⌋ χ(t,z). t=1

Note that from (4.16) it follows that Dn,k(0) = 0 (cf. (3.8)), so from (4.14) we deduce that fn,k(0) = Cn,k. Thus, we have obtained the following criterion of the finiteness of the number of distinct functions in the collection F: There are only finite number of pairwise

10 VLADIMIR ANASHIN

distinct functions fn,k∈ F, n ∈ N₀, k ≥ ⌊logpn⌋ + 1, if and only if the following two conditions hold simultaneously:

1. There are only finitely many pairwise distinct constants Cn,k∈ Zp, n ∈ N₀, k ≥ ⌊logpn⌋ + 1.
2. There are only finitely many pairwise distinct functions Dn,k: Zp→ Zp, n ∈ N₀, k ≥ ⌊logpn⌋ + 1.
However, since representation (4.16) is a (unique) van der Put expansion of the function Dn,k, condition 2 is equivalent to the condition that in the sequence (bn) ∞ n=0 there are only finitely many pairwise distinct subsequences (bn+pkt) ∞ t=1, where k ≥ ⌊logpn⌋ + 1, n ∈ N₀. In turn, the latter condition is equivalent to the condition that there are only finitely many pairwise distinct subsequences (bn+pkt) ∞ t=0, n ∈ N₀, k ∈ N. Note that if the condition holds, there are only finitely many pairwise distinct terms bmin the sequence (bm) ∞ m=0. Consider condition 1. Note that for k ≥ ⌊logpn⌋ + 1 we have that

p ∑ k −1 p ⌊logp ∑ n⌋+1 −1 (4.17) bmp ⌊logpm⌋ χ(m,n) = bmp ⌊logpm⌋ χ(m,n) m=0 m=0

since χ(m,n) = 0 once ⌊logpm⌋ > ⌊logpn⌋, cf. (3.8). Thus, An,k(z) does not depend on k (and on z as we have already shown); so denoting the right hand side in (4.17) via A(n), we have that Cn,k= p −k (A(n) − ((A(n)) mod p k )), cf. (4.15) and (4.12). From here by (3.8) we get that Cn,k= p −k (bn− (bnmod p k )) once n is such that ⌊logpn⌋ = 0. Consequently, given n ∈ {0, 1,...,p − 1}, the finiteness of the number of pairwise distinct Cn,k, where k ≥ ⌊logp0⌋ + 1 = 1, is equivalent to the condition that the sequence (δi(bn)) ∞ i=0is eventually periodic, that is, to the condition that b n∈ Q ∩ Zp. Using this as a base for induction on ⌊logpn⌋, assuming that all bn∈ Q∩Zpfor n such that ⌊logpn⌋ < N, we see that, given n such that ⌊logpn⌋ = N, the finiteness of the number of pairwise distinct Cn,k= p −k (A(n) − ((A(n)) mod p k )) for k ≥ ⌊logpn⌋ + 1 = N + 1 is equivalent to the condition that A(n) ∈ Q ∩ Zp. However, in view of (3.8) from the definition of A(n) it follows that

p ⌊log ∑ p n⌋−1 A(n) = bnp ⌊logpn⌋ + bmp ⌊logpm⌋ χ(m,n). m=0

The left side sum is in Q ∩ Zpby induction hypothesis; so bnp ⌊logpn⌋ ∈ Q ∩ Zpand whence bn∈Q∩Zpsince bn∈ Zp. We finally have prowed that conditions 1–2 hold simultaneously if and only if the following conditions hold simultaneously:

1 ′. All coefficients bm, m = 0, 1, 2,..., constitute a non-empty finite subset (denoted as Bf) in Q ∩ Zp. 2 ′. There are only finitely many pairwise distinct subsequences (bn+pkt) ∞ t=0, n ∈ N₀, k ∈ N, k ≥ ⌊logpn⌋ + 1; that is, the p-kernel of the sequence (bm) ∞ m=0is finite. This ends the proof.

5. Discussion
In the paper, we found finiteness conditions for an automaton in terms of van der Put series of the automaton function. Any automaton function of a transducer with p-letter input/output alphabets can be considered as a continuous (with respect to the p-adic distance) map from p-adic integers to p-adic integers. The van der Put series is a standard representation for continuous p-adic maps. The paper discloses relations between the p-adic theory and the theory of automata sequences.

References

[1] J.-P. Allouche and J. Shallit. *Automatic Sequences. Theory, Applications, Generalizations*. Cambridge Univ. Press, 2003. [2] V. Anashin and A. Khrennikov. *Applied Algebraic Dynamics*, volume 49 of *de Gruyter Ex-* *positions in Mathematics*. Walter de Gruyter GmbH & Co., Berlin—N.Y., 2009. [3] V. S. Anashin, A. Yu. Khrennikov, and E. I. Yurova. Characterization of ergodicity of p-adic dynamical systems by using van der Put basis. *Doklady Mathematics*, 83(3):306–308, 2011. [4] W. Brauer. *Automatentheorie*. B. G. Teubner, Stuttgart, 1984. [5] R. I. Grigorchuk. Some topics in the dynamics of group actions on rooted trees. *Proc. Steklov* *Institute of Mathematics*, 273:64–175, 2011. [6] R. I. Grigorchuk, V. V. Nekrashevich, and V. I. Sushchanskii. Automata, dynamical systems, and groups. *Proc. Steklov Institute Math.*, 231:128–203, 2000. [7] K. Hensel. Uber eine neue ¨ Begr¨undung der Theorie der algebraischen Zahlen. *Jahresbericht* *der Deutschen Mathematiker-Vereinigung*, 6(3):83–88, 1897. [8] A. G. Lunts. The p-adic apparatus in the theory of finite automata. *Problemy Kibernetiki*, 14:17–30, 1965. In Russian. [9] K. Mahler. p*-adic numbers and their functions*. Cambridge Univ. Press, 1981. (2nd edition). [10] J.-E. Pin. Profinite methods in automata theory. In *Symposium on Theoretical Aspects of* *Computer Science — STACS 2009*, pages 31–50, Freiburg, 2009. [11] W. H. Schikhof. *Ultrametric calculus*. Cambridge University Press, 1984. [12] V. S. Vladimirov and I. V. Volovich. Superanalysis 1. Differential calculus. *Teoret. Mat. Fiz.*, 59:3–27, 1984. [13] V. S. Vladimirov and I. V. Volovich. Superanalysis 2. Integral calculus. *Teoret. Mat. Fiz.*, 60:169–198, 1984. [14] V. S. Vladimirov, I. V. Volovich, and E. I. Zelenov. p*-adic Analysis and Mathematical Physics*. Scientific, Singapore, 1994. [15] I. V. Volovich. p-adic string. *Class. Quant. Grav.*, 4:83–87, 1987. [16] J. Vuillemin. On circuits and numbers. *IEEE Trans. on Computers*, 43(8):868–879, 1994. [17] J. Vuillemin. Finite digital synchronous circuits are characterized by 2-algebraic truth tables. In *Advances in computing science-ASIAN 2000*, volume 1961 of *Lecture Notes in Computer* *Science*, pages 1–7, 2000. [18] J. Vuillemin. Digital algebra and circuits. In *Verification:Theory and Practice*, volume 2772 of *Lecture Notes in Computer Science*, pages 733–746, 2003.

Institute for Information Security, Moscow State University, Leninskie Gory, 1, 119991 Moscow, Russia *E-mail address*: anashin@iisi.msu.ru; vladimir.anashin@u-picardie.fr
