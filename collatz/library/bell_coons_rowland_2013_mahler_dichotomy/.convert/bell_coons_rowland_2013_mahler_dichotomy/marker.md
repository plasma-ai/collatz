# The Rational-Transcendental Dichotomy of Mahler Functions

Jason P. Bell Department of Mathematics Simon Fraser University Burnaby, BC Canada [jpb@math.sfu.ca](mailto:jpb@math.sfu.ca)

Michael Coons School of Mathematical and Physical Sciences The University of Newcastle Callaghan, NSW Australia

[Michael.Coons@newcastle.edu.au](mailto:Michael.Coons@newcastle.edu.au)

Eric Rowland LaCIM Universit´e du Qu´ebec `a Montr´eal Montr´eal, QC Canada [rowland@lacim.ca](mailto:rowland@lacim.ca)

To Jean-Paul Allouche on his (2 + 3 + 1 + 9 + 5) · 3-th birthday.

#### Abstract

In this paper, we give a new proof of a result due to B´ezivin that a D-finite Mahler function is necessarily rational. This also gives a new proof of the rationaltranscendental dichotomy of Mahler functions due to Nishioka. Using our method of proof, we also provide a new proof of a Pólya-Carlson type result for Mahler functions due to Randé; that is, a Mahler function which is meromorphic in the unit disk is either rational or has the unit circle as a natural boundary.

#### 1 Introduction

The Thue-Morse sequence  $\{t(n)\}_{n\geq 0}$  over the alphabet  $\{-1,1\}$  is given by  $t(n)=(-1)^{s(n)}$  where s(n) is the number of 1s in the base 2 expansion of the number n. Using this definition it is immediate that the sequence  $\{t(n)\}_{n\geq 0}$  is 2-automatic. That is, there is a deterministic finite automaton that takes the base 2 expansion of n as input and outputs the value t(n) (see Figure 1); the definition of an automatic sequence will be discussed in more detail below.

<span id="page-1-0"></span>Figure 1: The generating 2-automaton of the Thue-Morse sequence.

It is also immediate using the definition that the Thue-Morse sequence is the unique sequence given by t(0) = 1, t(2n) = t(n) and t(2n+1) = -t(n). Thus, writing the generating power series for t(n) as  $T(z) = \sum_{n>0} t(n)z^n$ , we have that T(z) satisfies the functional equation

$$(1-z)T(z^2) = T(z).$$

The *Thue-Morse number* is the evaluation of the generating power series for  $\{t(n)\}_{n\geq 0}$  at z=1/2; that is, the number  $T(1/2)=\sum_{n\geq 0}t(n)2^{-n}$ . Due to the nature of the construction of the Thue-Morse sequence and the functional equation satisfied by its generating power series, the Thue-Morse number and those numbers with similar attributes are a natural class of numbers to consider from the perspectives of transcendental number theory and Diophantine approximation.

Focusing on the functional equation aspect, in the late 1920s and early 1930s, Mahler [6, 7, 8] showed that if  $F(z) \in \mathbb{Q}[[z]]$  satisfies

<span id="page-1-1"></span>
$$a(z)F(z^k) = b(z)F(z) \tag{1}$$

for some  $a(z), b(z) \in \mathbb{Q}[z]$  and F(z) is transcendental over  $\mathbb{Q}(z)$ , then for all but finitely many algebraic points  $\alpha$  in radius of convergence of F(z),  $F(\alpha)$  is transcendental over  $\mathbb{Q}$ . One of the main goals of Mahler's above-cited work was to provide a proof of the transcendence of the Thue-Morse number, a goal which Mahler accomplished [6]. Extensions of Mahler's work in this area have been, and are still, a vital area of research in number theory under the heading *Mahler's method*. In this paper, we are concerned with the following generalization of (1).

Let k ≥ 2 be a positive integer. We say that a function F(z) ∈ C[[z]] is k-Mahler (or sometimes just Mahler) provided there exist a non-negative integer d and polynomials a0(z), . . . , ad(z) ∈ C[z] with a0(z)ad(z) 6= 0 such that

<span id="page-2-0"></span>
$$a_0(z)F(z) + a_1(z)F(z^k) + \dots + a_d(z)F(z^{k^d}) = 0.$$
 (2)

The functional equation in [\(2\)](#page-2-0) is called a Mahler-type functional equation. Loxton and van der Poorten [\[5\]](#page-10-3) claimed an analogue of Mahler's above-mentioned result for functions F(z) ∈ Z[[z]] satisfying [\(2\)](#page-2-0), although their proof is not complete [\[2,](#page-10-4) remark following Corollary 2].

One may also wish to possibly avoid the functional equation approach and focus on generalizing the automatic aspect inspired by the Thue-Morse sequence. While the definition of automaticity based on computability by finite state automata is useful in a computational setting, we will use an equivalent and combinatorial (or sequential) definition which is more suitably generalized in a mathematical context. Let f := {f(n)}n≥<sup>0</sup> be a sequence with values in a ring R. We define the k-kernel of f to be the set

$$\{ \{ f(k^l n + r) \}_{n \ge 0} : l \ge 0 \text{ and } 0 \le r < k^l \}.$$

Given k ≥ 2, we say a sequence f is k-automatic if and only if the k-kernel of f is finite. Note that by the definition, an automatic sequence can only take on a finite number of values. To expand the notion of automatic sequences to sequences which can have values from an infinite set, we take the following definition from Allouche and Shallit [\[1\]](#page-10-5). We say that a sequence f taking values in a Z-module R is a k-regular sequence (or just k-regular) provided there exist a finite number of sequences over R, say {f1, . . . ,fm}, with the property that every sequence in the k-kernel of f is a Z-linear combination of the f<sup>i</sup> ; that is, f is k-regular provided the k-kernel of f is contained in a finitely generated Z-module. We say that the series P n≥0 f(n)z n is k-regular (resp. k-automatic) when f is k-regular (resp. k-automatic). Note that with these definitions in mind, it is easy to see that any k-automatic function is also k-regular.

While the generalizations put forth in the preceding two paragraphs seem to branch into unrelated territories, they are in fact closely related. Indeed, in 1994 Becker [\[2\]](#page-10-4) showed that a k-regular series is k-Mahler; this was previously known for k-automatic series [\[5\]](#page-10-3). Thus to consider questions of transcendence of regular or automatic numbers, it may be enough to focus on Mahler's method. In the application of Mahler's method, as in the approach of Loxton and van der Poorten [\[5\]](#page-10-3), one must have in hand a transcendence result for the series F(z). Fortunately, Nishioka [\[9,](#page-10-6) Theorem 5.1.7] established a rational-transcendental dichotomy for solutions of certain systems of functional equations; in particular, a k-Mahler function F(z) ∈ C[[z]] is either rational or transcendental. Also in 1994, B´ezivin [\[3,](#page-10-7) Th´eor`eme 1-3] provided an extension of the special case of Nishioka's theorem to differentiably finite power series. Recall that a function is said to be differentiably finite (or D-finite) if it satisfies a homogeneous linear differential equation with polynomial coefficients [\[11\]](#page-10-8).

<span id="page-2-1"></span>Theorem 1 (B´ezivin [\[3\]](#page-10-7)). Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function. If F(z) is D-finite, then F(z) is a rational function.

<span id="page-2-2"></span>Rand´e in his doctoral thesis [\[10\]](#page-10-9) proved a P´olya-Carlson type theorem for Mahler functions. Unfortunately, Rand´e's result has not appeared in the literature.

**Theorem 2** (Randé [10]). Let  $k \geq 2$  be an integer and  $F(z) \in \mathbb{C}[[z]]$  be a k-Mahler function. Then F(z) is a rational function or it has the unit circle as a natural boundary.

In this paper, we provide new proofs of the theorems of Bézivin and Randé. These theorems appear here in English for the first time. We note that the main ingredient of our proofs of Theorems 1 and 2 is that a meromorphic k-Mahler function is necessarily rational.

### 2 Rational-transcendental dichotomy

<span id="page-3-0"></span>We use the following result of Dumas [4, Theorem 31].

**Theorem 3** (Structure Theorem of Dumas [4]). A k-Mahler function is the quotient of a series and an infinite product which are k-regular and analytic in the unit disk. That is, if F(z) is the solution of the Mahler functional equation

$$a_0(z)F(z) + a_1(z)F(z^k) + \dots + a_d(z)F(z^{k^d}) = 0,$$

where  $a_0(z)a_d(z) \neq 0$ , the  $a_i(z)$  are polynomials, then there exists a k-regular series H(z) such that

$$F(z) = \frac{H(z)}{\prod_{j \ge 0} \Gamma(z^{k^j})},$$

where  $a_0(z) = \rho z^{\delta_0} \Gamma(z)$ , with  $\rho \neq 0$  and  $\Gamma(0) = 1$ .

Dumas' theorem yields the following immediate corollary, which we note here as a lemma. We denote the open ball of radius r > 0 centered at the origin by B(0, r).

**Lemma 4.** Let  $k \geq 2$  be an integer and let  $F(z) \in \mathbb{C}[[z]]$  be a k-Mahler function. Then F(z) has a positive radius of convergence.

*Proof.* Let  $k \geq 2$  be an integer and  $F(z) \in \mathbb{C}[[z]]$  be a k-Mahler function satisfying, say,

$$\sum_{j=0}^{d} a_j(z) F(z^{k^j}) = 0,$$

for  $a_j(z) \in \mathbb{C}[z]$  with  $a_0(z)a_d(z) \neq 0$ . Noting that a k-regular series is analytic in the unit disk (see Allouche and Shallit [1, Theorem 2.10]), Theorem 3 gives that F(z) converges in B(0,r), where  $r \in (0,1)$  is the minimal distance from 0 to a nonzero root of  $a_0(z)(z-1)$ .  $\square$ 

<span id="page-3-1"></span>**Lemma 5.** Let  $k \geq 2$  be an integer and let  $F(z) \in \mathbb{C}[[z]]$  be a k-Mahler function. The function F(z) is meromorphic if and only if it has finitely many singularities. Moreover, if F(z) is not meromorphic then it has infinitely many non-polar singularities on the unit circle.

*Proof.* Let  $k \geq 2$  be an integer and  $F(z) \in \mathbb{C}[[z]]$  be a k-Mahler function satisfying, say,

$$\sum_{j=0}^{d} a_j(z) F(z^{k^j}) = 0,$$

for  $a_i(z) \in \mathbb{C}[z]$  with  $a_0(z)a_d(z) \neq 0$ . Write

<span id="page-4-0"></span>
$$F(z^{k^d}) = -\sum_{i=0}^{d-1} \frac{a_i(z)}{a_d(z)} F(z^{k^j}).$$
(3)

Suppose that F(z) is not meromorphic on the plane, and let  $\alpha = Re^{i\vartheta}$  be a non-polar singularity of F(z) with  $R \geq 1$  minimal and  $\vartheta \in [0, 2\pi)$ ; note that such a minimal singularity exists since the singularity set is closed and F(z) has only polar singularities in the unit circle (see Theorem 3).

We note here that the case R>1 cannot occur. To see this, suppose that  $z=Re^{i\vartheta_0}$  is a non-polar singularity of F(z) of minimal distance R>1 to the origin and  $\vartheta_0\in[0,2\pi)$ . Then  $F(z^{k^d})$  has a non-polar singularity at  $z=R^{k^{-d}}e^{i\vartheta_0k^{-d}}$ , and so by (3) it must be the case that the right-hand side of (3) has a non-polar singularity at  $z=R^{k^{-d}}e^{i\vartheta_0k^{-d}}$ . Since this cannot be contributed by the rational functions, there is some  $j_0\in\{0,\ldots,d-1\}$  such that  $F(z^{k^{j_0}})$  has a non-polar singularity at  $z=R^{k^{-d}}e^{i\vartheta_0k^{-d}}$ , which in turns implies that F(z) has a non-polar singularity at  $z=R^{k^{-d+j_0}}e^{i\vartheta_0k^{-d+j_0}}$ . Since  $R^{k^{-d+j_0}}< R$  and R was chosen minimally we arrive at a contradiction. Thus it must be the case that R=1.

Supposing that R=1, we will show that F(z) has infinitely many singularities on the unit circle. To this end suppose that F(z) has a non-polar singularity at  $z=e^{i\vartheta_0}$  with  $\vartheta_0\in(0,2\pi]$ . Then  $F(z^{k^d})$  has a non-polar singularity at  $z=e^{i\vartheta_0k^{-d}}$ , and so by (3) it must be the case that the right-hand side of (3) has a non-polar singularity at  $z=e^{i\vartheta_0k^{-d}}$ . Since this cannot be contributed by the rational functions, there is some  $j_0\in\{0,\ldots,d-1\}$  such that  $F(z^{k^{j_0}})$  has a non-polar singularity at  $z=e^{i\vartheta_0k^{-d}}$ , which in turns implies that F(z) has a non-polar singularity at  $z=e^{i\vartheta_0k^{-d+j_0}}$ . Now set

$$\vartheta_1 := \vartheta_0 k^{-d+j_0},$$

and repeat this process to construct an infinite sequence of distinct non-polar singularities  $\{e^{i\vartheta_n}\}_{n\geq 0}$  of F(z) with the property that

$$\lim_{n \to \infty} e^{i\vartheta_n} = 1. \tag{4}$$

Thus if F(z) has finitely many singularities, it is meromorphic. Note also, we have shown that if F(z) has a non-polar singularity, then it has a non-polar singularity at z = 1, since the singularity set is closed and the polar singularities are isolated.

On the other hand, suppose that F(z) is meromorphic and for the sake of a contradiction, suppose that it has infinitely many singularities. We may assume that there is a sequence of these singularities, say  $\{R_n e^{i\vartheta_n}\}_{n\geq 0}$ , which tend to infinity in modulus, since if not there would be an accumulation point of singularities and that accumulation point would be a non-isolated singularity, which would contradict that F(z) is meromorphic. We will show that under these conditions the function F(z) has infinitely many singularities in a bounded region. To this end, let L > 1 be fixed, but large enough so that all zeros of the polynomials  $a_0(z), \ldots, a_d(z)$  have modulus strictly less than L. Let  $M \in \mathbb{N}$  be such that M > 1 and  $\alpha = Re^{i\vartheta}$  is a singularity of F(z) with  $L^{k^{Md}} \leq R < L^{k^{(M+1)d}}$  and  $\vartheta \in (0, 2\pi]$ . Define the region

$$\mathcal{S}(M) := \left\{ z \in \mathbb{C} : |z| \in [L, L^{k^{2d}}], \arg z \in \left(0, \frac{2\pi}{k^{(M-1)d}}\right] \right\}.$$

Note that we have assumed without loss of generality that there are infinitely many such M (and  $\alpha$ ) with the above constraints and so to prove this direction of the lemma it is enough to show that there is a singularity of F(z) in  $\mathcal{S}(M)$  for such an M as this implies that there are infinitely many singularities in the annulus  $|z| \in [L, L^{k^{2d}}]$ .

To this end, using (3) as above, since  $\alpha = Re^{i\vartheta}$  is a singularity of F(z),  $R^{k^{-d}}e^{i\vartheta k^{-d}}$  is a singularity of  $F(z^k)$  and so for some  $j_1 \in \{0, \ldots, d-1\}$ ,  $R^{k^{-d+j_1}}e^{i\vartheta k^{-d+j_1}}$  is a singularity of F(z). Continuing in this manner, we have that for some  $j_1, \ldots, j_m \in \{0, \ldots, d-1\}$ ,  $R^{k^{-md+j_1+\cdots+j_m}}e^{i\vartheta k^{-md+j_1+\cdots+j_m}}$  is a singularity of F(z) for each m. Now let n be such that  $nd - (j_1 + \cdots + j_n) \in [(M-1)d, Md)$ ; note that since  $md - (j_1 + \cdots + j_m)$  grows at least by 1 and at most by d for each increment in m such an n exists in [M, Md]. Set

$$\alpha_M := R^{k^{-nd+j_1+\cdots+j_n}} e^{i\vartheta k^{-nd+j_1+\cdots+j_n}}.$$

Since  $L^{k^{Md}} < R < L^{k^{(M+1)d}}$ , we have

$$L^{k^{Md-nd+j_1+\dots+j_n}} < R^{k^{-nd+j_1+\dots+j_n}} < L^{k^{(M+1)d-nd+j_1+\dots+j_n}},$$

and since  $nd - (j_1 + \cdots + j_n) \in [(M-1)d, Md)$ , we thus have

$$L < R^{k^{-nd+j_1+\cdots+j_n}} < L^{k^{(M+1)d-(M-1)d}} = L^{k^{2d}}.$$

Thus  $|\alpha_M| \in [L, L^{k^{2d}}]$ . Also,

$$0 < \arg \alpha_M = \frac{\vartheta}{k^{nd - (j_1 + \dots + j_n)}} \le \frac{2\pi}{k^{(M-1)d}}.$$

Hence  $\alpha_M \in \mathcal{S}(M)$ . Since  $\alpha_M$  is a singularity, we obtain the result.

**Lemma 6.** Let  $k \geq 2$  be an integer and  $F(z) \in \mathbb{C}[[z]]$  be a k-Mahler function. If F(z) is entire, then F(z) is a polynomial.

*Proof.* Let  $k \geq 2$  be an integer and  $F(z) \in \mathbb{C}[[z]]$  be an entire k-Mahler function satisfying

$$\sum_{j=0}^{d} a_j(z) F(z^{k^j}) = 0,$$

for  $a_j(z) \in \mathbb{C}[z]$  with  $a_0(z)a_d(z) \neq 0$ . As in the proof of Lemma 5, write

$$F(z^{k^d}) = -\sum_{j=0}^{d-1} \frac{a_j(z)}{a_d(z)} F(z^{k^j}).$$
(5)

<span id="page-5-0"></span>

Pick L > 1 such that all of the zeros of  $a_d(z)$  are in the open disk B(0, L) of radius L centered at the origin. Notice that since the  $a_i(z)$  are polynomials, there is an N > 1 and a constant C > 1 such that for  $|z| \ge L$ , we have

<span id="page-5-1"></span>
$$\max_{0 \le i \le d-1} \left\{ \left| \frac{a_i(z)}{a_d(z)} \right| \right\} < C|z|^N; \tag{6}$$

in particular, the value N = max0≤i≤d−1{deg ai(z), 2} is sufficient.

For ℓ ≥ 0 denote

$$M_{\ell} := \max \left\{ |F(z)| : |z| = L^{k^{\ell}} \right\},$$

where L is as chosen above. Using [\(5\)](#page-5-0), [\(6\)](#page-5-1), and the Maximum Modulus Theorem, we have for j ≥ d that

$$M_j \le d \cdot C(L^{k^{j-d}})^N M_{j-1} \le C dL^{Nk^j} M_{j-1}.$$

Thus recursively, we have for each n ≥ d that

$$M_n \le M_{d-1} (Cd)^n L^{Nk^{n+1}}.$$

But since L > 1, this implies that there is some constant b > 0 such that for n ≥ d we have

$$M_n \leq L^{bk^n}$$
.

Now let m ≥ b + 2 be a natural number, fix an α ∈ C and consider

$$F^{(m-1)}(\alpha) = \frac{1}{2\pi i} \int_{\gamma_n} \frac{F(z)}{(z-\alpha)^m} dz,$$

where γ<sup>n</sup> is the circle of radius L k n with n large enough so that α is inside the circle of radius L k n /2 centered at the origin. Then for all z on γ<sup>n</sup> we have that

$$\frac{|z|}{2} \le |z - \alpha|.$$

Thus for n large enough, we have

$$|F^{(m-1)}(\alpha)| \leq \frac{1}{2\pi} \cdot 2\pi L^{k^n} \cdot \frac{2^m M_n}{(L^{k^n})^m} = \frac{2^m M_n}{(L^{k^n})^{m-1}} \leq 2^m L^{k^n(b-m+1)}.$$

Recall that m ≥ b + 2 so that the above gives that

$$|F^{(m-1)}(\alpha)| \le \frac{2^m}{L^{k^n}}.$$

Since n can be taken arbitrarily large, we have that F (m−1)(α) = 0. But α ∈ C was arbitrary, and so F (m−1)(z) is identically zero; hence F(z) is a polynomial.

<span id="page-6-1"></span>Theorem 7. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function. If F(z) has only finitely many singularities, then F(z) is a rational function.

Proof. Let k ≥ 2 be an integer and F(z) ∈ C[[z]] be a k-Mahler function satisfying

<span id="page-6-0"></span>
$$\sum_{j=0}^{d} a_j(z) F(z^{k^j}) = 0, \tag{7}$$

for  $a_j(z) \in \mathbb{C}[z]$  with  $a_0(z)a_d(z) \neq 0$ . If F(z) has only finitely many singularities, then there is a non-zero polynomial  $q(z) \in \mathbb{C}[z]$  such that q(z)F(z) is entire. For  $j \in \{0, \ldots, d-1\}$  set

$$q_j(z) := \frac{1}{q(z^{k^j})} \prod_{i=0}^d q(z^{k^i}) \in \mathbb{C}[z].$$

Multiplying (7) by  $\prod_{i=0}^d q(z^{k^i}) \in \mathbb{C}[z]$  we then have that

$$\sum_{j=0}^{d} a_j(z)q_j(z)q(z^{k^j})F(z^{k^j}) = 0,$$

where since q(z) is not identically zero we have that  $a_0(z)q_0(z)a_d(z)q_d(z) \neq 0$ . Hence q(z)F(z) is an entire k-Mahler function and thus, by the preceding lemma, a polynomial. This proves that F(z) is a rational function.

Proof of Theorem 1. A D-finite series has finitely many singularities; namely, if F(z) satisfies  $p_0(z)F(z)+p_1(z)F'(z)+\cdots+p_m(z)F^{(m)}(z)=0$  then each singularity of F(z) is a zero of  $p_m(z)$ . An application of Theorem 7 provides the desired result.

The following corollary is a result of Nishioka [9, Theorem 5.1.7].

**Corollary 8** (Nishioka [9]). Let  $k \geq 2$  be an integer and  $F(z) \in \mathbb{C}[[z]]$  be a k-Mahler function. If F(z) is algebraic, then F(z) is a rational function.

*Proof.* An algebraic series is D-finite; see Stanley [11, Theorem 2.1].

#### 3 A Pólya-Carlson type result

Proof of Theorem 2. Suppose that  $F(z) \in \mathbb{C}[[z]]$  is k-Mahler and not rational. By the structure theorem, we have that F(z) has only polar singularities in the unit disk. Note that we have already shown that if F(z) is meromorphic, then it is a rational function, so we may suppose that there is some non-polar singularity of F(z). By Lemma 5 we have that there are infinitely many non-polar singularities of F(z) on the unit circle.

Let S be the closure of the non-polar singularities of F(z) on the unit circle. We will show that S is the entire unit circle. Towards a contradiction, suppose there are points  $\beta, \gamma \in S$  with arg  $\beta < \arg \gamma$  such that the points on the small arc of the unit circle strictly between  $\beta$  and  $\gamma$  are not singularities of F(z).

<span id="page-7-0"></span>Let

$$\sum_{i=0}^{d} p_i(z) F(z^{k^i}) = 0 \tag{8}$$

be a non-trivial Mahler functional equation for F(z) which is minimal with respect to d, and define the vector space

$$V := \sum_{i \ge 0} \mathbb{C}(z) F(z^{k^i}).$$

It is quite easy to see that V has dimension d as a C(z)-vector space since d is minimal with respect to the relation [\(8\)](#page-7-0). Indeed, suppose that

$$\sum_{i=0}^{n} q_i(z) F(z^{k^i}) \in V$$

with qn(z) 6= 0 and n ≥ d. Then multiplying by 1 and subtracting zero using [\(8\)](#page-7-0), we have that

$$\begin{split} \sum_{i=0}^n q_i(z) F(z^{k^i}) &= \sum_{i=0}^{n-1} q_i(z) F(z^{k^i}) \\ &+ \frac{1}{p_d(z^{k^{n-d}})} \left( p_d(z^{k^{n-d}}) q_n(z) F(z^{k^n}) - q_n(z) \sum_{i=0}^d p_i(z^{k^{n-d}}) F(z^{k^{n-d+i}}) \right) \\ &= \sum_{i=0}^{n-1} q_i(z) F(z^{k^i}) - \frac{1}{p_d(z^{k^{n-d}})} \left( q_n(z) \sum_{i=0}^{d-1} p_i(z^{k^{n-d}}) F(z^{k^{n-d+i}}) \right) \\ &\in \sum_{i=0}^{n-1} \mathbb{C}(z) F(z^{k^i}). \end{split}$$

Continuing in this manner shows that

$$\sum_{i=0}^{n} q_i(z) F(z^{k^i}) \in \sum_{i=0}^{d-1} \mathbb{C}(z) F(z^{k^i}).$$

Thus dim<sup>C</sup>(z) V ≤ d. Since d was chosen minimally so that [\(8\)](#page-7-0) holds, we have that dim<sup>C</sup>(z) V = d.

Similarly, for all integers L > 0, the C(z)-vector space

$$\sum_{i=0}^{d-1} \mathbb{C}(z) F(z^{k^{i+L}})$$

is d-dimensional, and since it is a subspace of V it is equal to V .

<span id="page-8-0"></span>Thus since F(z) ∈ V , there are then polynomials q0,L(z), . . . , qd,L(z) with q0,L(z) nonzero such that

$$q_{0,L}(z)F(z) = \sum_{i=1}^{d} q_{i,L}(z)F(z^{k^{i+L-1}}).$$
(9)

Since S is the closure of the non-polar singularities, and polar singularities are isolated, we can pick a non-polar singularity α of F(z) as close as we wish to β. Pick such an α and an L > 0 big enough so that αω<sup>j</sup> is in the arc between β and γ for j = 1, . . . , d + 1 where ω := e 2πi/k<sup>L</sup> . Notice that q0,L(z)F(z) has a non-polar singularity at z = α since q0,L(z) is nonzero.

Define

$$W := \left\{ (s_1(z), \dots, s_d(z)) \in \mathbb{C}(z)^d : \right.$$

$$\sum_{i=0}^d s_i(z) F(z^{k^{i+L-1}}) \text{ has at most a polar singularity at } z = \alpha \right\}.$$

<span id="page-9-0"></span>Note that W is a  $\mathbb{C}(z)$ -vector space. Then sending  $z \mapsto \omega^j z$  in (9) for  $j = 1, \ldots, d+1$ , we have

$$q_{0,L}(\omega^{j}z)F(\omega^{j}z) = \sum_{i=1}^{d} q_{i,L}(\omega^{j}z)F((\omega^{j}z)^{k^{i+L-1}}).$$
(10)

By construction, the left-hand side of (10) has no non-polar singularity at  $z=\alpha$ . Since  $\omega$  is a  $k^L$ th root of unity,  $F((\omega^j z)^{k^{i+L-1}}) = F(z^{k^{i+L-1}})$  for all j and all  $i \geq 1$ , and thus

$$\mathbf{u}_j(z) := (q_{1,L}(\omega^j z), \dots, q_{d,L}(\omega^j z)) \in W$$

for j = 1, ..., d + 1. Since  $\dim_{\mathbb{C}(z)} W < d + 1$ , there is some  $t \in \{1, ..., d + 1\}$  such that

<span id="page-9-1"></span>
$$\mathbf{u}_{t}(z) = g_{1}(z)\mathbf{u}_{1}(z) + \cdots + g_{t-1}(z)\mathbf{u}_{t-1}(z).$$

In other words, we have that

$$q_{i,L}(\omega^t z) = g_1(z)q_{i,L}(\omega z) + \dots + g_{t-1}(z)q_{i,L}(\omega^{t-1}z)$$
(11)

for each  $i = 1, \ldots, d$ .

Replacing z with  $\omega z$ , using (11) gives that

$$\mathbf{u}_{t+1}(z) := (q_{1,L}(\omega^{t+1}z), \dots, q_{d,L}(\omega^{t+1}z)) \in W.$$

Continuing, we get that  $\left(q_{1,L}(\omega^{k^L}z), \dots, q_{d,L}(\omega^{k^L}z)\right) \in W$ . Since  $\omega^{k^L} = 1$ , we have that

$$(q_{1,L}(z),\ldots,q_{d,L}(z))\in W,$$

and thus (9) gives that  $q_{0,L}(z)F(z)$  is non-singular at  $z=\alpha$ , a contradiction. This proves the theorem.

#### 4 Acknowledgements

We thank Jean-Paul Bézivin for pointing out his paper to us and the referee for a careful reading. The research of J. P. Bell was supported by NSERC grant 31-611456 and the research of M. Coons was supported in part by a Fields-Ontario Fellowship and NSERC.

## <span id="page-10-5"></span>References

- <span id="page-10-4"></span>[1] J.-P. Allouche and J. O. Shallit, The ring of k-regular sequences, Theoret. Comput. Sci. 98 (1992), 163–197.
- <span id="page-10-7"></span>[2] P.-G. Becker, k-regular power series and Mahler-type functional equations, J. Number Theory 49 (1994), 269–286.
- [3] J.-P. B´ezivin, Sur une classe d'equations fonctionnelles non lin´eaires, Funkcialaj Ekvacioj 37 (1994), 263–271.
- <span id="page-10-10"></span>[4] P. Dumas, R´ecurrences Mahl´eriennes, Suites Automatiques, Etudes Asymptotiques ´ , Institut National de Recherche en Informatique et en Automatique (INRIA), Rocquencourt, 1993, Th`ese, Universit´e de Bordeaux I, Talence, 1993.
- <span id="page-10-3"></span><span id="page-10-0"></span>[5] J. H. Loxton and A. J. van der Poorten, Arithmetic properties of automata: regular sequences, J. Reine Angew. Math. 392 (1988), 57–69.
- <span id="page-10-1"></span>[6] K. Mahler, Arithmetische Eigenschaften der L¨osungen einer Klasse von Funktionalgleichungen, Math. Ann. 101 (1929), 342–366.
- [7] K. Mahler, Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen, Math. Z. 32 (1930), 545–585.
- <span id="page-10-2"></span>[8] K. Mahler, Uber das Verschwinden von Potenzreihen mehrerer Ver¨anderli ¨ chen in speziellen Punktfolgen, Math. Ann. 103 (1930), 573–587.
- <span id="page-10-6"></span>[9] Ku. Nishioka, Mahler Functions and Transcendence, Lecture Notes in Mathematics, Vol. 1631, Springer-Verlag, 1996.
- <span id="page-10-9"></span>[10] B. Rand´e, Equations Fonctionnelles de Mahler et Applications aux Sui ´ tes p-r´eguli`eres, Institut National de Recherche en Informatique et en Automatique (INRIA), Rocquencourt, 1992, Th`ese, Universit´e de Bordeaux I, Talence, 1992.
- <span id="page-10-8"></span>[11] R. P. Stanley, Differentiably finite power series, European J. Combin. 1 (1980), 175–188.

2010 Mathematics Subject Classification: Primary 30D05 Secondary 11B37, 05A15. Keywords: Mahler function, finite automata, k-regular sequence.

(Concerned with sequence [A010060.](http://oeis.org/A010060))

Received July 3 2012; revised version received October 2 2012. Published in Journal of Integer Sequences, March 2 2013.

Return to [Journal of Integer Sequences home page.](http://www.cs.uwaterloo.ca/journals/JIS/)