# Linear independence measures for values of certain q-series

### I. Rochev<sup>∗</sup>

#### Abstract

We prove, in a quantitative form, linear independence results for values of a certain class of q -series, which generalize classical q -hypergeometric series. These results refine our recent estimates.

## 1 Main result

Let K be an algebraic number field of degree κ = [K : Q], M<sup>K</sup> the set of all places of K. For v ∈ M<sup>K</sup> we normalize the absolute value | · |<sup>v</sup> as follows:

- 1. |p|<sup>v</sup> = p −1 for finite v|p;
- 2. |x|<sup>v</sup> = |x| for x ∈ Q if v|∞.

Then for α ∈ K<sup>∗</sup> we have the so-called product formula

$$\prod_{v \in \mathcal{M}_{\mathbb{K}}} |\alpha|_v^{\varkappa_v} = 1,$$

where κ<sup>v</sup> = [K<sup>v</sup> : Qv] are the local degrees.

For a vector ~α = (α0, α1, . . . , αn) ∈ K<sup>n</sup>+1 its (projective) absolute (multiplicative) height H(~α) is given by

$$H(\vec{\alpha}) = \prod_{v \in \mathcal{M}_{\mathbb{K}}} |\vec{\alpha}|_v^{\varkappa_v/\varkappa}, \qquad |\vec{\alpha}|_v = \max\{|\alpha_0|_v, |\alpha_1|_v, \dots, |\alpha_n|_v\}.$$

(In fact, by the product formula, H(·) is well defined on the projective space KP<sup>n</sup> .) In particular, for α ∈ K its absolute height is given by

$$H(\alpha) = H((1, \alpha)) = \prod_{v \in \mathcal{M}_{\mathbb{K}}} \max\{|\alpha|_{v}^{\varkappa_{v}/\varkappa}, 1\}.$$

<sup>∗</sup>Research is supported by RFBR (grant No. 09-01-00371a).

In view of the product formula, for  $\alpha \in \mathbb{K}^*$  and any  $v \in \mathcal{M}_{\mathbb{K}}$  we have the so-called fundamental inequality

$$\left|\log |\alpha|_v\right| \leqslant \frac{\varkappa}{\varkappa_v} \log H(\alpha).$$

Suppose  $q \in \mathbb{K}$  and  $w \in \mathcal{M}_{\mathbb{K}}$  satisfy  $|q|_w > 1$  and  $|q|_v \leqslant 1$  for all  $v \in \mathcal{M}_{\mathbb{K}} \setminus \{w\}$ . Further assume that polynomials  $P(x,y) \in \mathbb{K}[x,y]$ ,  $Q(x) \in \mathbb{K}[x]$  satisfy  $d := \deg_y P(x,y) \geqslant 1$  and  $P(n,q^n)Q(n) \neq 0$  for all  $n \in \mathbb{Z}_{>0}$ . Put

<span id="page-1-1"></span>
$$\Pi_n(z) = \prod_{k=1}^n P(k, z^k) / Q(k) \qquad (n \in \mathbb{Z}_{\geq 0})$$
(1.1)

and consider the function

$$f(z) = \sum_{m=0}^{\infty} \frac{z^m}{\prod_n(q)}, \qquad z \in \mathbb{C}_w,$$

where  $\mathbb{C}_w$  is the completion of the algebraic closure of  $\mathbb{K}_w$ .

The function f(z) is entire. Indeed, let

$$P(x,y) = \sum_{\nu=0}^{d} p_{\nu}(x)y^{\nu};$$

then for all sufficiently large  $n \in \mathbb{Z}_{>0}$  we have

$$|p_d(n)|_w \geqslant H(p_d(n))^{-\varkappa/\varkappa_w} \geqslant n^{-c}, \qquad c = \text{const.}$$

Hence for large n we have

$$|P(n,q^n)|_w \geqslant \frac{1}{2}n^{-c}|q|_w^{dn}$$

and the assertion follows.

In this note we prove the following theorem.

<span id="page-1-0"></span>**Theorem 1.** Assume that the polynomials P(x,y), Q(x) satisfy (at least) one of the following two conditions:

- (a)  $p_d(x)$  does not depend on x, or
- **(b)**  $p_0(x)$  and Q(x) do not depend on x.

Let  $m \in \mathbb{Z}_{>0}$ ,  $d_0 \in \mathbb{Z}_{\geqslant d}$ . Suppose numbers  $\alpha_j \in \mathbb{K}^*$  and  $s_{j,k} \in \mathbb{Z}_{>0}$   $(1 \leqslant j \leqslant m, 0 \leqslant k < d_0)$  satisfy the following three conditions:

- (i)  $\alpha_i \alpha_j^{-1} \notin q^{\mathbb{Z}} \text{ for } i \neq j$ ,
- (ii)  $s_{j,k} \leq \deg p_d(x)$  for  $1 \leq j \leq m$  and  $d \leq k < d_0$ , and

(iii) if  $\deg p_0(x) = \deg Q(x)$ , then  $\alpha_j \notin (a/b)q^{\mathbb{Z}_{>0}}$  for all j, where a and b are the leading coefficients of  $p_0(x)$  and Q(x), respectively.

Then the numbers

$$1, f^{(\sigma)}(\alpha_j q^k)$$
  $(1 \le j \le m, 0 \le k < d_0, 0 \le \sigma < s_{j,k})$ 

are linearly independent over  $\mathbb{K}$ . Moreover, there exist (effective) positive constants  $C_0 = C_0(P, Q, q)$  and  $H_0 = H_0(P, Q, q, m, d_0, \alpha_j, s_{j,k})$  such that for any vector  $\vec{A} = (A_0, A_{j,k,\sigma}) \in \mathbb{K}^{1+\sum_{j,k} s_{j,k}} \setminus \{\vec{0}\}$  we have

$$\left| A_0 + \sum_{j=1}^m \sum_{k=0}^{d_0 - 1} \sum_{\sigma = 0}^{s_{j,k} - 1} A_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) \right|_w \geqslant |\vec{A}|_w \exp\left( -C_0 m^{2/3} (\log H)^{4/3} \right),$$

where  $H = \max\{H(\vec{A}), H_0\}$ .

In the case  $\mathbb{K} = \mathbb{Q}$ ,  $|\cdot|_w = |\cdot|$ , Q(x) = 1 the qualitative part of Theorem 1 was essentially proved by Bézivin [1]. Moreover, Bézivin's result implies that in this case the corresponding assertion is valid (with  $d_0 = 1$  and slightly more restrictive conditions posed on  $\alpha_j$ ) even if the polynomial P(x, y)does not satisfy conditions (a)–(b) of Theorem 1.

Recently the author [2] proposed a quantitative variant of Bézivin's method; in particular, a weak version of Theorem 1 was proved, with the estimate of the form  $\exp(-C_0m(\log H)^2)$ . A modification of this method was proposed in [3] for the case when the polynomials P(x,y), Q(x) do not depend on x. In this case a much stronger result than Theorem 1 is valid: the estimate for the linear form is polynomial in H and the conditions posed on q can be weakened. In [3] for simplicity only the case  $\mathbb{K} = \mathbb{Q}$ ,  $|\cdot|_w = |\cdot|$  was considered but extension to the general case is straightforward (cf., e.g., [4]).

Note that Theorem 1 allows one to describe all linear dependences (over  $\mathbb{K}$ ) among values of the function f(z) and its derivatives at points of the field  $\mathbb{K}$  (if the number q and the polynomials P(x,y),Q(x) satisfy the aforementioned conditions). Indeed, the function f(z) satisfies the functional equation

<span id="page-2-0"></span>
$$P\left(z\frac{\mathrm{d}}{\mathrm{d}z}, D_q\right)\left(f(z)\right) = P(0, 1) + Q\left(z\frac{\mathrm{d}}{\mathrm{d}z}\right)\left(zf(z)\right), \qquad D_q f(z) := f(qz), \tag{1.2}$$

therefore, for any  $\alpha \in \mathbb{K}^*$  and  $s \geqslant \deg p_d(x)$  the number  $f^{(s)}(\alpha)$  can be expressed as a linear combination of the numbers 1,  $f^{(\sigma)}(\alpha)$  with  $0 \leqslant \sigma < \deg p_d(x)$ , and  $f^{(\sigma)}(\alpha q^{-\nu})$  with  $1 \leqslant \nu \leqslant d$  and  $\sigma \geqslant 0$ . It follows that, given numbers  $\beta_1, \ldots, \beta_l \in \mathbb{K}^*$  and  $t \in \mathbb{Z}_{>0}$ , there exist  $\alpha_j$  and  $s_{j,k}$  satisfying the conditions of Theorem 1 such that the numbers  $f^{(\tau)}(\beta_j)$   $(1 \leqslant j \leqslant l, 0 \leqslant \tau < t)$  can be expressed as linear combinations of  $1, f^{(\sigma)}(\alpha_j q^k)$   $(1 \leqslant j \leqslant m, 0 \leqslant k < d_0, 0 \leqslant \sigma < s_{j,k})$ . Hence

any relation

$$B_0 + \sum_{j=1}^{l} \sum_{\tau=0}^{t-1} B_{j,\tau} f^{(\tau)}(\beta_j) = 0$$

can be rewritten in the form

$$A_0 + \sum_{j=1}^m \sum_{k=0}^{d_0 - 1} \sum_{\sigma=0}^{s_{j,k} - 1} A_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) = 0,$$

where A0, Aj,k,σ are certain linear combinations of B0, Bj,τ . It follows from Theorem [1](#page-1-0) that the coefficients B0, Bj,τ must satisfy the system of linear equations A<sup>0</sup> = Aj,k,σ = 0. In other words, all linear dependences among values of the function f(z) and its derivatives at points of the field K follow from the functional equation [\(1.2\)](#page-2-0).

Theorem [1](#page-1-0) is a simple consequence of results of [\[2\]](#page-10-1). Since the case deg<sup>x</sup> P(x, y) = deg Q(x) = 0 was considered in [\[3\]](#page-10-2), in what follows we assume that deg<sup>x</sup> P(x, y) + deg Q(x) > 0. In Section [2](#page-3-0) we summarize the required results from [\[2\]](#page-10-1). In Section [3](#page-6-0) we use them to construct auxiliary linear forms. In the final section Theorem [1](#page-1-0) is proved.

## <span id="page-3-0"></span>2 Summary

Let m ∈ Z><sup>0</sup> , d<sup>0</sup> ∈ Z<sup>&</sup>gt;<sup>d</sup> , α<sup>j</sup> ∈ K<sup>∗</sup> (1 6 j 6 m), sj,k ∈ Z><sup>0</sup> (1 6 j 6 m, 0 6 k < d<sup>0</sup> ). By ~x denote the vector of variables ~x = (x0, xj,k,σ), where 1 6 j 6 m, 0 6 k < d<sup>0</sup> , 0 6 σ < sj,k . Furthermore, put

<span id="page-3-2"></span><span id="page-3-1"></span>
$$s_j = \max_{0 \leqslant k < d_0} s_{j,k} \qquad (1 \leqslant j \leqslant m),$$
$$S = s_1 + \ldots + s_m.$$

Consider the polynomials

$$u_n = u_n(z, \vec{x}) = \sum_{j=1}^m \sum_{k=0}^{d_0 - 1} \sum_{\sigma = 0}^{s_{j,k} - 1} \sigma! \binom{n}{\sigma} (\alpha_j z^k)^{n - \sigma} x_{j,k,\sigma} \in \mathbb{K}[z, \vec{x}], \tag{2.1}$$

$$v_n = v_n(z, \vec{x}) = \Pi_n(z) \cdot \left( x_0 + \sum_{k=0}^n \frac{u_k(z, \vec{x})}{\Pi_k(z)} \right) \in \mathbb{K}[z, \vec{x}],$$
 (2.2)

<span id="page-3-3"></span>where Πn(z) is given by [\(1.1\)](#page-1-1).

#### 2.1 First case

Suppose the polynomial P(x, y) satisfies condition (a) of Theorem [1,](#page-1-0) i. e.,

$$P(x,y) = p_d y^d + \sum_{\nu=0}^{d-1} p_{\nu}(x) y^{\nu}, \qquad p_d \in \mathbb{K}^*.$$

Put  $h = \deg Q(x)$ ,

$$g_1 = \max\left\{\max_{1 \le \nu \le d} \frac{\deg p_{d-\nu}(x)}{\nu}, \frac{h}{d}\right\} > 0.$$

Further, let  $\mathcal{B}$  be the backward shift operator given by

$$\mathcal{B}(\xi(n)) = \xi(n-1).$$

For  $1 \leq j \leq m$  and  $k \in \mathbb{Z}$  introduce the difference operator

$$\mathcal{A}_{k,j} = \mathcal{I} - \alpha_j q^k \mathcal{B},$$

where  $\mathcal{I}$  is the identity operator,  $\mathcal{I}(\xi(n)) = \xi(n)$ .

Finally, for  $l \ge 0$ ,  $n \ge (S + mh)l + m \sum_{k=0}^{l-1} \lfloor g_1 k \rfloor$  put

$$v_{l,n}(\vec{x}) = \prod_{k=0}^{l-1} \prod_{j=1}^{m} \mathcal{A}_{d_0-1-d-k,j}^{s_j+h+\lfloor g_1 k \rfloor} \left( v_n(q, \vec{x}) \right) := \left( \prod_{k=0}^{l-1} \prod_{j=1}^{m} \mathcal{A}_{d_0-1-d-k,j}^{s_j+h+\lfloor g_1 k \rfloor} \right) \left( v_n(q, \vec{x}) \right) \in \mathbb{K}[\vec{x}].$$

Then we have the following lemma.

<span id="page-4-0"></span>**Lemma 1.** Assume that  $\vec{\omega} = (\omega_0, \vec{\omega}_1) = (\omega_0, \omega_{j,k,\sigma}) \in \mathbb{C}_w^{1+\sum_{j,k} s_{j,k}}$  satisfies

$$\omega_0 + \sum_{j=1}^m \sum_{k=0}^{d_0 - 1} \sum_{\sigma=0}^{s_{j,k} - 1} \omega_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) = 0.$$

Then for all  $l \ge 0$ ,  $n \ge (S + mh)l + m \sum_{k=0}^{l-1} \lfloor g_1 k \rfloor$  we have the estimate

$$|v_{l,n}(\vec{\omega})|_w \le |\vec{\omega}_1|_w |q|_w^{-ln+mg_1l^3/6+c(n+1)},$$

where the constant c > 0 depends only on the polynomials P, Q and the numbers  $q, m, d_0, \alpha_j, s_{j,k}$ .

Proof. See [2, Lemma 3.2]. 
$$\Box$$

Remark 1. Note that an estimate of the form

$$|v_{l,n}(\vec{\omega})|_w \ll_l |\vec{\omega}_1|_w |q|_w^{-ln+cn}$$

is trivial. Indeed, we have

$$v_n(q,\vec{\omega}) = -\sum_{j=n+1}^{\infty} \frac{u_j(q,\vec{\omega})}{\prod_{k=n+1}^{j} P(k,q^k)/Q(k)} = \sum_{j=1}^{m} \sum_{k=0}^{d_0-1} \sum_{\sigma=0}^{s_{j,k}-1} \omega_{j,k,\sigma} A_{j,k,\sigma},$$

where every  $A_{j,k,\sigma}$  has an asymptotic expansion of the form

$$A_{j,k,\sigma} \sim \sum_{i=0}^{\infty} P_i(n) (\alpha_j q^{k-d-i})^n$$
 as  $n \to \infty$ ,

with  $P_i(z) \in \mathbb{K}[z]$ , deg  $P_i \leqslant \sigma + h + g_1 i$ . The required estimate follows immediately.

#### <span id="page-5-0"></span>2.2 Second case

In this subsection we assume that the polynomials  $p_0(x) = p_0$  and Q(x) = 1 do not depend on x. Put

$$\varepsilon_0 = \begin{cases} 0 & \text{if } p_0 = 0, \\ 1 & \text{if } p_0 \neq 0, \end{cases}$$
$$g_2 = \max_{1 \leq \nu \leq d} \frac{\deg p_{\nu}(x)}{\nu} > 0.$$

For  $0 \leq j \leq m$  and  $k \in \mathbb{Z}$  introduce the difference operator

$$\mathcal{A}_{k,j} = \begin{cases} \mathcal{I} - p_0 z^k \mathcal{B} & \text{if } j = 0, \\ \mathcal{I} - \alpha_j z^k \mathcal{B} & \text{if } 1 \leqslant j \leqslant m, \end{cases}$$

where  $\mathcal{I}, \mathcal{B}$  are same as above. Note that if  $p_0 = 0$ , then  $\mathcal{A}_{k,0} = \mathcal{I}$ .

For  $l \ge 0$ ,  $n \ge (S + \varepsilon_0)l + (m + \varepsilon_0) \sum_{k=0}^{l-1} \lfloor g_2 k \rfloor$  put

$$v_{l,n} = v_{l,n}(z, \vec{x}) = \prod_{k=0}^{l-1} \prod_{j=0}^{m} \mathcal{A}_{k,j}^{s_j + \lfloor g_2 k \rfloor}(v_n) \in \mathbb{K}[\vec{x}][z], \qquad s_0 := 1.$$

Define the (z-) order of a formal Laurent series  $\xi(z) = \sum_{n \in \mathbb{Z}} a_n z^n \neq 0$  as

$$\operatorname{ord}_{z} \xi(z) = \min\{n \mid a_{n} \neq 0\};$$

furthermore, put  $\operatorname{ord}_z 0 = +\infty$ .

Then the following assertion holds.

<span id="page-5-1"></span>**Lemma 2.** For all  $l \ge 0$ ,  $n \ge (S + \varepsilon_0)l + (m + \varepsilon_0) \sum_{k=0}^{l-1} \lfloor g_2 k \rfloor$  we have

ord<sub>z</sub> 
$$v_{l,n} \ge ln - (m + \varepsilon_0)g_2l^3/6 - c(n+1)$$
,

where the constant c > 0 depends only on the polynomial P and the numbers  $m, d_0, s_{j,k}$ .

Proof. See [2, Lemma 3.3].

### 2.3 Non-vanishing lemma

For  $n \ge 1$  put

$$V_n = V_n(z, \vec{x}) = \det(v_{i+j})_{i,j=0}^{n-1} \in \mathbb{K}[z, \vec{x}].$$

Then we have the following non-vanishing lemma.

<span id="page-6-4"></span>**Lemma 3.** Assume that the polynomials P,Q and the numbers  $\alpha_j, s_{j,k}$  satisfy the conditions of Theorem 1,  $\vec{\omega} \in \mathbb{C}_w^{1+\sum_{j,k} s_{j,k}} \setminus \{\vec{0}\}$ . Then for any  $n_0 \in \mathbb{Z}_{>0}$  there is an integer n within the range  $n_0 \leqslant n \leqslant c_1 n_0 + c_0$  such that  $V_n(q, \vec{\omega}) \neq 0$ , where  $c_1 = c_1(P,Q), c_0 = c_0(Q, m, d_0, s_{j,k})$  are certain positive constants.

<span id="page-6-0"></span>Proof. See [2, Lemma 4.3].

## 3 Main proposition

We begin with some notation. Suppose

$$A(\vec{z}) = A(z_1, \dots, z_n) = \sum_{\vec{v}} A_{\vec{v}} z_1^{\nu_1} \dots z_n^{\nu_n} \in \mathbb{K}[\vec{z}]$$

is a polynomial; then for  $v \in \mathcal{M}_{\mathbb{K}}$  we put

$$|A|_{v} = \begin{cases} \sum_{\vec{\nu}} |A_{\vec{\nu}}|_{v} & \text{if } v \mid \infty, \\ \max_{\vec{\nu}} |A_{\vec{\nu}}|_{v} & \text{if } v \nmid \infty. \end{cases}$$

Furthermore, put

$$H(A) = \prod_{v \in \mathcal{M}_{\mathbb{K}}} |A|_{v}^{\varkappa_{v}/\varkappa},$$

$$H_{w}(A) = \prod_{v \in \mathcal{M}_{\mathbb{K}} \setminus \{w\}} |A|_{v}^{\varkappa_{v}/\varkappa}.$$

In the following proposition we assume the hypotheses of Theorem 1; we also keep the notation from the previous section.

<span id="page-6-2"></span><span id="page-6-1"></span>**Proposition 1.** There exists a constant  $g_0 = g_0(P,Q) \in \mathbb{Z}_{>0}$  such that for any positive integers l, n with  $n \ge mg_0l^2 + Sl$  there is a linear form  $L_{l,n}(\vec{x}) \in \mathbb{K}[\vec{x}]$  satisfying the following three conditions:

1. For any  $\vec{\omega} = (\omega_0, \vec{\omega}_1) = (\omega_0, \omega_{j,k,\sigma}) \in \mathbb{C}_w^{1+\sum_{j,k} s_{j,k}}$  such that

$$\omega_0 + \sum_{j=1}^m \sum_{k=0}^{d_0 - 1} \sum_{\sigma=0}^{s_{j,k} - 1} \omega_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) = 0$$

we have

$$|L_{l,n}(\vec{\omega})|_w \leqslant |\vec{\omega}_1|_w |q|_w^{-ln+mg_0l^3/2+O(n)}.$$

<span id="page-6-3"></span>2. The following estimates are valid:

$$H(L_{l,n}) \leqslant H(q)^{dn^2/2 + O(n^{3/2})},$$
  
 $H_w(L_{l,n}) \leqslant H(q)^{O(n \log n)}.$ 

<span id="page-7-0"></span>3. For any  $\vec{\omega} \in \mathbb{C}_w^{1+\sum_{j,k} s_{j,k}} \setminus \{\vec{0}\}$  and  $l_0, n_0 \in \mathbb{Z}_{>0}$  with  $n_0 \geqslant mg_0l_0^2 + Sl_0$  there exists an integer n with  $n_0 \leqslant n \leqslant g_0n_0 + O(1)$  such that  $L_{l_0,n}(\vec{\omega}) \neq 0$ .

The constants in the Landau symbols  $O(\cdot)$  depend only on  $P, Q, q, m, d_0, \alpha_j, s_{j,k}$ .

Remark 2. In fact, the inequality  $n \leq g_0 n_0 + O(1)$  in condition 3 of Proposition 1 can be replaced by  $n \leq n_0 + O(l_0)$  (cf., e.g., [3, Section 3]).

The proof of the proposition is divided into two parts according to whether the polynomials P, Q satisfy condition (a) or (b) of Theorem 1. Before we proceed let us make some preliminary remarks.

Without loss of generality we can assume that  $Q(x) \in \mathbb{Z}_{\mathbb{K}}[x]$ . Furthermore, let  $D \in \mathbb{Z}_{>0}$  be a general denominator of the numbers  $\alpha_i$  and coefficients of the polynomial P(x, y). Put

$$I_n = D^n \prod_{k=1}^n Q(k) \in \mathbb{Z}_{\mathbb{K}} \setminus \{0\}.$$

It follows from (2.1)–(2.2) that  $I_n v_n \in \mathbb{Z}_{\mathbb{K}}[z, \vec{x}]$ . Moreover,  $v_n$  is homogeneous in  $\vec{x}$  with  $\deg_{\vec{x}} v_n = 1$ ,  $\deg_z v_n = dn^2/2 + O(n)$ .

#### 3.1 Case (a)

We keep the notation from Subsection 2.1. Let us show that we can take

$$L_{l,n}(\vec{x}) = q^{\sum_{k=0}^{l-1} \sum_{j=1}^{m} (s_j + h + \lfloor g_1 k \rfloor)(k+1)} v_{l,n}(\vec{x}).$$

It follows from Lemma 1 that condition 1 of the proposition holds (provided that  $g_0$  is large enough).

Further, since

$$L_{l,n}(\vec{x}) = \prod_{k=0}^{l-1} \prod_{j=1}^{m} (q^{k+1} \mathcal{I} - \alpha_j q^{d_0 - d} \mathcal{B})^{s_j + h + \lfloor g_1 k \rfloor} (v_n(q, \vec{x})),$$

it is readily seen that  $I_n L_{l,n}(\vec{x}) = A(q, \vec{x})$  for some polynomial  $A(z, \vec{x}) \in \mathbb{Z}_{\mathbb{K}}[z, \vec{x}]$  with  $\deg_z A \leqslant dn^2/2 + mg_1l^3/3 + O(n) = dn^2/2 + O(n^{3/2})$ . Hence for finite  $v \in \mathcal{M}_{\mathbb{K}}$  we have

$$|L_{l,n}|_v \leq |I_n|_v^{-1} \max\{|q|_v, 1\}^{dn^2/2 + O(n^{3/2})}$$

For a polynomial  $A(\vec{z}) = A(z_1, \dots, z_n) = \sum_{\vec{v}} A_{\vec{v}} z_1^{\nu_1} \dots z_n^{\nu_n} \in \mathbb{K}[\vec{z}]$  put

$$\mathcal{L}(A) = \sum_{\vec{\nu}} \overline{A_{\vec{\nu}}},$$

where  $\alpha = \max_{v \mid \infty} |\alpha|_v$  (in other words,  $\alpha$  is the maximum of absolute values of  $\alpha$ 's conjugates). It follows from (2.1)–(2.2) that  $\mathcal{L}(v_n) \leq \exp(O(n \log n))$ . Hence for archimedean  $v \in \mathcal{M}_{\mathbb{K}}$  we have

$$|v_n(q,\cdot)|_v \le \max\{|q|_v,1\}^{dn^2/2 + O(n)} \exp(O(n\log n)).$$

This implies that

$$|L_{l,n}|_v \leq \max\{|q|_v, 1\}^{dn^2/2 + O(n^{3/2})} \exp(O(n\log n)).$$

Taking into account the estimate

$$\prod_{v \nmid \infty} |I_n|_v^{-\varkappa_v/\varkappa} = \prod_{v \mid \infty} |I_n|_v^{\varkappa_v/\varkappa} \leqslant \boxed{I_n} \leqslant \exp(O(n \log n))$$

and recalling that  $|q|_v \leq 1$  for all  $v \neq w$ , we obtain condition 2 of the proposition.

Condition 3 follows from Lemma 3. Indeed, if  $v_{l_0,n}(\vec{\omega}) = 0$  for all n with  $n_0 \leqslant n \leqslant N_0$ , then we have  $V_n(q,\vec{\omega}) = 0$  for  $n_0 + 1 \leqslant n \leqslant N_0/2 + 1$ .

This concludes the proof of the proposition in the first case.

#### 3.2 Case (b)

Without loss of generality, we can assume that Q(x) = 1.

We keep the notation from Subsection 2.2. Let us show that we can take

$$L_{l,n}(\vec{x}) = q^{-\operatorname{ord}_z v_{l,n}} v_{l,n}(q, \vec{x}).$$

Suppose  $\vec{\omega} = (\omega_0, \vec{\omega}_1) = (\omega_0, \omega_{j,k,\sigma}) \in \mathbb{C}_w^{1+\sum_{j,k} s_{j,k}}$  satisfies

$$\omega_0 + \sum_{j=1}^m \sum_{k=0}^{d_0 - 1} \sum_{\sigma=0}^{s_{j,k} - 1} \omega_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) = 0.$$

This implies that

$$|v_n(q,\vec{\omega})|_w = \left| -\sum_{j=n+1}^{\infty} \frac{u_j(q,\vec{\omega})}{\prod_{k=n+1}^{j} P(k,q^k)/Q(k)} \right|_w \le |\vec{\omega}_1|_w |q|_w^{O(n)}.$$

Therefore,

$$|v_{l,n}(q,\vec{\omega})|_w \leqslant |\vec{\omega}_1|_w |q|_w^{(m+\varepsilon_0)g_2l^3/3+O(n)},$$

and condition 1 of the proposition follows from Lemma 2.

Further, we have

$$I_n v_{l,n} \in \mathbb{Z}_{\mathbb{K}}[z, \vec{x}],$$
  

$$\deg_z v_{l,n} \leqslant dn^2/2 + O(n^{3/2}).$$

Therefore, if  $v \nmid \infty$ , then

$$|L_{l,n}|_v \leq |I_n|_v^{-1} \max\{|q|_v, 1\}^{dn^2/2 + O(n^{3/2})}.$$

Moreover,

$$\mathcal{L}(v_{l,n}) \leqslant \exp(O(n\log n)),$$

hence for  $v \mid \infty$  we have

$$|L_{l,n}|_v \le \max\{|q|_v, 1\}^{dn^2/2 + O(n^{3/2})} \exp(O(n\log n)).$$

These estimates imply condition 2 of the proposition.

Condition 3 follows from Lemma 3.

Proposition 1 is proved.

### 4 Proof of Theorem 1

Take  $n_0 = mg_0l^2 + Sl$ , where  $l \in \mathbb{Z}_{>0}$  will be chosen later. It follows from Proposition 1 that there is an integer n with  $mg_0l^2 + O(l) \leqslant n \leqslant mg_0^2l^2 + O(l)$  such that  $L_{l,n}(\vec{A}) \neq 0$ . By the product formula, we have

$$|L_{l,n}(\vec{A}\,)|_w^{\varkappa_w/\varkappa} = \prod_{v \in \mathcal{M}_{\mathbb{K}} \setminus \{w\}} |L_{l,n}(\vec{A}\,)|_v^{-\varkappa_v/\varkappa} \geqslant \prod_{v \in \mathcal{M}_{\mathbb{K}} \setminus \{w\}} \left(|L_{l,n}|_v|\vec{A}\,|_v\right)^{-\varkappa_v/\varkappa} = |\vec{A}\,|_w^{\varkappa_w/\varkappa} \left(H_w(L_{l,n})H(\vec{A}\,)\right)^{-1},$$

therefore,

$$|L_{l,n}(\vec{A})|_w \geqslant |\vec{A}|_w \left(H_w(L_{l,n})H\right)^{-\varkappa/\varkappa_w} \geqslant |\vec{A}|_w H^{-\varkappa/\varkappa_w} |q|_w^{O(l^2\log l)}.$$

Let  $\vec{\omega} = (\omega_0, \omega_{j,k,\sigma})$  be given by

$$\omega_{j,k,\sigma} = A_{j,k,\sigma},$$

$$\omega_0 = -\sum_{j=1}^m \sum_{k=0}^{d_0-1} \sum_{\sigma=0}^{s_{j,k}-1} \omega_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k).$$

It follows from Proposition 1 that

$$|L_{l,n}(\vec{\omega})|_w \leqslant |\vec{A}|_w |q|_w^{-ln+mg_0l^3/2+O(n)} \leqslant |\vec{A}|_w |q|_w^{-mg_0l^3/2+O(l^2)}$$
.

Take  $l = \left\lfloor \left( \frac{3 \log H}{m g_0 \log H(q)} \right)^{1/3} \right\rfloor$ . Then we have

$$|L_{l,n}(\vec{\omega})|_w \leqslant \frac{1}{2}|L_{l,n}(\vec{A})|_w,$$

provided  $H_0$  (and hence H) is sufficiently large. Therefore,

$$|L_{l,n}(\vec{A}) - L_{l,n}(\vec{\omega})|_w \geqslant \frac{1}{2} |L_{l,n}(\vec{A})|_w \geqslant \frac{1}{2} |\vec{A}|_w (H_w(L_{l,n})H)^{-\varkappa/\varkappa_w}.$$

On the other hand, we have

$$|L_{l,n}(\vec{A}) - L_{l,n}(\vec{\omega})|_w \le |L_{l,n}|_w |A_0 - \omega_0|_w.$$

Thus,

$$\left| A_0 + \sum_{j=1}^m \sum_{k=0}^{d_0 - 1} \sum_{\sigma = 0}^{s_{j,k} - 1} A_{j,k,\sigma} f^{(\sigma)}(\alpha_j q^k) \right|_w = |A_0 - \omega_0|_w \geqslant \frac{1}{2} |\vec{A}|_w (H(L_{l,n})H)^{-\varkappa/\varkappa_w},$$

and Theorem 1 follows from Proposition 1.

### <span id="page-10-0"></span>References

- <span id="page-10-1"></span>[1] J.-P. BÉZIVIN, "Indépendance linéaire des valeurs des solutions transcendantes de certaines équations fonctionnelles II", *Acta Arith.* **55**:3 (1990), 233–240.
- <span id="page-10-2"></span>[2] I. ROCHEV, "Linear independence of values of certain q-series" (in Russian), *Izv. RAN. Ser. Mat.* **75**:1 (2011), 181–224; http://mi.mathnet.ru/eng/izv4062.
- <span id="page-10-3"></span>[3] I. ROCHEV, "New linear independence measures for values of q-hypergeometric series", preprint, available at arXiv: 1006.5413v1.
- [4] O. Sankilampi, K. Väänänen, "On the values of Heine series at algebraic points", *Results Math.* **50**:1–2 (2007), 141–153; DOI: 10.1007/s00025-006-0240-2.