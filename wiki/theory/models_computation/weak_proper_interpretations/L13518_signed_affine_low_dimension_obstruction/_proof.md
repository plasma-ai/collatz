---
name: theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/_proof
desc: |
  Proof that the value L(n) plus the squared norm of a real affine
  binary state fails a comparison along the shortcut map in dimensions
  one, two and three: the setting and the four-set criterion, polynomial
  growth of the states at integers prime to three, the case of bounded
  linear products, dimension one, dimension two by common triangular
  coordinates and two families of integer segments, dimension three by
  the invariant flags of a real pair, the controls, and what the
  argument uses.
tags: []
sources: []
created: 2026-12-01T02:00:33Z
updated: 2026-12-01T02:23:33Z
---

# theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/_proof

[[theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/_index|..]]

This page holds the argument for
[[theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/_index|L13518]].
It is author-recorded. The Setting fixes the objects. Section 1, called
the polynomial reduction below, bounds the growth of the states at
integers prime to three. Section 2, the bounded-product argument,
excludes pairs whose linear parts have bounded products, in every
dimension. Sections 3, 4 and 5 treat dimensions one, two and three.
Section 6 holds the controls and section 7 says what the argument uses.
Equation numbers start again in each section.

## Setting

**The map.** $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$,
on the positive integers, so $T(2m)=m$ and $T(2m+1)=3m+2$. Put
$L(n)=\lfloor\log_2 n\rfloor$.

**The value.** Fix a dimension $d\ge1$, a start $s\in\mathbb R^d$,
real $d\times d$ matrices $A_0,A_1$ and vectors
$c_0,c_1\in\mathbb R^d$. Put $G_iv=A_iv+c_i$ and

$$
z(1)=s,\qquad z(2m+i)=G_i\,z(m)\quad(m\ge1,\ i=0,1),\qquad
W(n)=L(n)+\|z(n)\|^2 ,
$$

with the Euclidean norm. So $z(n)$ is obtained from $s$ by applying
$G_0$ or $G_1$ for each binary digit of $n$ below its leading one, the
highest digit first. Since $W(n)\ge L(n)$, each set $\{n:W(n)\le c\}$
is finite, whatever the maps are. The value is **weak** when it does not
rise along $T$ at any $n\ge2$, that is, when

$$
W(2m)\ge W(m)\qquad\text{and}\qquad W(2m+1)\ge W(3m+2)
\qquad\text{for every }m\ge1 .
$$

[[theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system/_index|L5326 proves that a weak value with finite sublevel sets bounds every orbit of $T$]].
A weak value of the form above would therefore prove that no orbit
diverges.

**Theorem.** Let $1\le d\le3$. For every $s$, $A_0$, $A_1$, $c_0$,
$c_1$ there is an integer $m\ge1$ with

$$
W(2m)<W(m)\qquad\text{or}\qquad W(2m+1)<W(3m+2).
$$

The integer $m$ depends on the parameters, and the proof gives no bound
for it.

**The same statement for other readouts.** For a positive definite
quadratic form $Q$ and a number $\lambda>0$, the value
$\lambda L(n)+Q(z(n))$ is weak exactly when $L(n)+\|z'(n)\|^2$ is,
where $z'=\lambda^{-1/2}Mz$ and $Q(v)=\|Mv\|^2$; and $z'$ obeys an
affine recursion of the same kind. So the theorem covers these readouts.
It does not cover a form that is only semidefinite.

**The criterion with four sets.** The
[[research/models_computation/weak_proper_interpretations/signed_affine_construction|research page for this construction]]
asks for a certificate of weakness of the following kind. Put

$$
q(m)=\bigl(z(m),z(3m),z(3m+1),z(3m+2)\bigr),\qquad
\delta(m)=\bigl(L(3m)-L(m),\,L(3m+1)-L(m),\,L(3m+2)-L(m)\bigr).
$$

The triple $\delta(m)$ takes the four values $111,112,122,222$, and

$$
q(2m)=(G_0a,G_0b,G_1b,G_0c),\qquad q(2m+1)=(G_1a,G_1c,G_0e,G_1e)
\qquad\text{for }q(m)=(a,b,c,e),
$$

since $6m+1=2(3m)+1$, $6m+2=2(3m+1)$, $6m+3=2(3m+1)+1$,
$6m+4=2(3m+2)$ and $6m+5=2(3m+2)+1$; the triple changes by
$(u,v,w)\mapsto(u,u,v)$ and $(u,v,w)\mapsto(v,w,w)$. A certificate is
four sets $I_\delta\subseteq(\mathbb R^d)^4$ with
$q(1)=(s,G_1s,G_0G_0s,G_1G_0s)\in I_{122}$, closed under these two
maps with the change of index, such that every $(a,b,c,e)\in I_{(u,v,w)}$
satisfies

$$
1+\|G_0a\|^2-\|a\|^2\ge0,\qquad 1-w+\|G_1a\|^2-\|e\|^2\ge0 .
$$

By induction on the binary numeral, $q(m)\in I_{\delta(m)}$ for every
$m\ge1$, and the two inequalities at $q(m)$ are $W(2m)\ge W(m)$ and
$W(2m+1)\ge W(3m+2)$. So a certificate makes the value weak, and the
theorem says that no certificate exists for $d\le3$, for any four sets
at all.

**Conventions of the proof.** Suppose, for a contradiction, that the
value is weak.

Write $b(n)$ for the binary digits below the leading 1. A word acts on a column in reading order, so the last digit matrix is the leftmost factor. Its length $N=|b(n)|$ equals $L(n)$. A *unit* integer is coprime to three. Along any forward shortcut segment with all sources at least two weakness gives $W(x)\ge W(y)$ for a segment from $x$ to $y$.

The argument first bounds the growth of all reached states at unit integers. It then treats uniformly bounded linear parts, the lower dimensions, and each possible invariant flag of a real three-dimensional pair. Real affine coordinate changes carry along the original positive definite norm. In a calculation of a state divided by $N^h$, $h\ge1$, a fixed readout offset disappears. At comparable lengths, separated leading norms on that scale give squared norms differing at order $N^{2h}$, which dominates a length difference of order $N$.

A word meets a finite **frequency test** when its sliding frequencies for specified binary blocks are within given tolerances of $2^{-\ell}$ for blocks of length $\ell$. Tests on macroscopic intervals require this on every subinterval of length at least a prescribed $\eta N$. A quantity written $o(N^h)$ *in the fair limit* means that, for each error tolerance, finitely many tests give that relative accuracy for all sufficiently long words under consideration. When a filter estimate uses a rational period of denominator $3^t$, first choose the fixed tests and $t$, then the numeral lengths. The argument states separately the estimates that are exact at fixed $t$.

**Reduction to the reached span.** The states $z(n)$ span an affine
subspace, which both maps preserve. With the foot of the perpendicular
from the origin as the new origin, $\|z(n)\|^2$ is a constant plus the
squared norm inside that subspace. So one may assume that the reached
states span $\mathbb R^d$ affinely, at the price of a smaller $d$.

**Three inputs from the corpus.** The comparisons use actual integers
supplied by three claims.

- [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|L5334 gives integers that reach a repeated word by odd steps and then even steps, with binary words whose periods are nearly fair]].
- [[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|L5348 gives segments on which the length grows by a fixed factor, with a closed finite set of endpoint states]].
- The construction in the section "Exact integer endpoints with a free
  common suffix" of
  [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_proof|the proof of L8281]]
  gives such segments with a prescribed odd suffix at both ends. The
  proof below uses that construction and not the statement of L8281,
  whose readout is another one.

Section 7 says where each is used, and where the proof of one is used
beyond its statement.

## 1. Polynomial growth on the ternary units

**Lemma.** Suppose the value $W=L+\|z\|^2$ of the Setting is weak, in any dimension. There are $C,D<\infty$ such that

$$
 \|z(n)\|\le C(1+L(n))^D\qquad(3\nmid n).
$$

There is a reachable, observable real linear representation for the vector equal to $(z(n),1)$ on the units modulo three and zero elsewhere in which every product of $N$ digit matrices has norm at most $C(1+N)^D$. In particular, on the affine span reached from $s$, the odd map has only eigenvalues of modulus at most one after homogenization.

The proof uses L5334 on the representation that records just the units. This permits exponential behavior confined to unobserved states at the outset.

### 1.1 A representation observed on the units

Work with columns and let $M_b$ be the affine digit map with a homogeneous last coordinate. In a direct sum of three copies of this space track the state

$$
 X(n)=e_{n\bmod3}\otimes(z(n),1).
$$

Digit $b$ sends block $r$ to $2r+b\bmod3$ by $M_b$. The output map $J$ retains the two unit blocks and kills block zero. Use the span of the actual $X(n)$ and quotient by the intersection of the kernels of $J$ after all finite digit continuations, including the empty one. This intersection is invariant. Denote the induced digit matrices by $B_0,B_1$, the quotient state by $x(n)$, the dimension by $m$, and the induced output again by $J$. Thus the states span, and every nonzero vector is detected by some continuation. These facts persist over the complex numbers. The norm of $Jx(n)$ on a unit is $\|(z(n),1)\|$. Using quotient Euclidean norms, $\|x(n)\|\le\|(z(n),1)\|$ for every $n$. One may sum the retained blocks to obtain a single output copy of the vector, since an actual state occupies exactly one block. For that output take the additional quotient by its unobservable subspace after the product bound below. The resulting representation is reachable and observable, and its induced product norms satisfy the same bound.

### 1.2 An elementary product bound

Let $R$ be the supremum, over all nonempty words $u$, of $\rho(B_u)^{1/|u|}$. It is finite since the digit matrices are fixed. Set $R_0=\max(1,R)$. Take a finite common invariant flag over the complex numbers whose diagonal factors are irreducible. Every diagonal product of length $N$ has norm $\le C_0R_0^N$, with $C_0\ge1$ common to the finitely many factors.

Here is a proof of the linear algebra used in this assertion. On an irreducible complex factor $E$, the unital algebra $\mathcal A$ spanned by word products equals $\operatorname{End}(E)$. For independent $v_1,\ldots,v_h$, prove by induction that $(Av_1,\ldots,Av_h)$ ranges over $E^h$. For one vector this is irreducibility. For the next vector, projection to the preceding $h-1$ coordinates is surjective. Its kernel in the last coordinate is an invariant subspace. If it is zero, the range is the graph of a linear map $E^{h-1}\to E$ commuting with $\mathcal A$. Each component is scalar, since a commuting complex endomorphism has an invariant eigenspace. Substituting $A=I$ would express $v_h$ in terms of its predecessors. Thus the kernel is $E$ and the induction follows. A basis for $E$ gives the algebra assertion.

Choose finitely many fixed word products $Q_i$ spanning that matrix algebra. Nondegeneracy of the trace pairing implies $\|P\|\le C\max_i|\operatorname{tr}(P Q_i)|$ for all $P$ on the factor. For a word product of length $N$, each trace is bounded by $\dim(E)R_0^{N+|Q_i|}$, since the eigenvalues on a diagonal factor occur in the whole product. This proves the assertion. Expanding a block of a triangular product uses at most $m-1$ off-diagonal digit entries. The number of choices is at most $C(1+N)^{m-1}$. Consequently

$$
 \|B_w\|\le C(1+|w|)^{m-1} R_0^{|w|}.                              \tag{1}
$$

### 1.3 One common word makes every normalized block small if $R>1$

Assume $R>1$. For $k\ge1$ take $j=2+\lceil\log_2(3^k)\rceil$. For every prefix integer $P\ge1$ the interval $[P2^j+1,(P+1)2^j]$ contains a multiple $3^ku$ with $3\mid u$. Indeed it consists of $2^j\ge4\cdot3^k$ consecutive integers. Put $Y=3^ku-1$ and $X=2^ku-1$. Both are units modulo three. From $X$, exactly $k$ successive odd shortcuts reach $Y$. The binary numeral of $Y$ consists of $P$ followed by a word $w$ of length $j$. Also $u\le8(P+1)$, so $L(X)\le L(P)+k+4$. Since $Y>X$ the comparison gives $\|(z(Y),1)\|\le\|(z(X),1)\|$.

Use (1) at $X$, where the output observes the whole affine state. The result, uniformly in $P$ and $k$, is

$$
 R^{-(L(P)+j)}\|x(Y)\|
 \le C(1+L(P)+k)^{m-1} R^{k-j}.                                    \tag{2}
$$

In particular, the right side tends exponentially to zero whenever $L(P)=O(k)$.

Choose a basis $R^{-L(P_i)}x(P_i)$ of actual normalized prefix states, $1\le i\le m$. Start with the empty common suffix. For $i=1,\ldots,m$, apply (2) to the numeral $P_i$ followed by the common suffix constructed so far, and append the resulting $j$-bit word to the common suffix. At stage $i$ the prefix has length at most $\max L(P_i)+(i-1)j$. The normalized image of the $i$th basis vector is exponentially small after this stage. By (1) every subsequent normalized product of length at most $mj$ can enlarge it by at most $C(1+mj)^{m-1}$. Hence the finished word $w_k$ satisfies

$$
 R^{-|w_k|}\|B_{w_k}\|\longrightarrow0.
$$

This bound holds in any fixed norm. In particular choose one word $w_*$ for which the normalized norm on every diagonal factor of section 1.2 is less than $1/(2C_0)$.

### 1.4 Inverse periods force a strict decrease of the spectral ceiling

Write $l=|w_*|$. In any length-$N$ word with at least $\eta N$ disjoint occurrences of $w_*$, every diagonal block product has norm at most $C_0 R^N 2^{-\eta N}$. This follows by using the diagonal bound $C_0$ on the normalized gaps and $1/(2C_0)$ at each occurrence. In the full triangular expansion each off-diagonal letter can spoil at most one of these disjoint occurrences. There are at most $m-1$ such letters per term. Applying the same gap argument on the resulting diagonal intervals gives

$$
 \|B_v\|\le C(1+N)^{m-1} R^N 2^{-\eta N}                            \tag{3}
$$

for all such words $v$, with a larger fixed $C$.

Fix any nonempty word $u$ with $\lambda=\rho(B_u)>1$. Choose a complex eigenvector for an eigenvalue of modulus $\lambda$ and a fixed suffix $s'$ whose output detects that vector. Expand the vector in finitely many actual prefix states. By the triangle inequality, some fixed prefix $p$ on an infinite subsequence of $h$ satisfies

$$
 \|Jx(n_h)\|\ge c\lambda^h,\qquad n_h=\operatorname{value}(1p u^h s').
$$

These $n_h$ are units, since $J$ vanishes at nonunits. Apply L5334 at a sufficiently large fixed inverse depth. On an infinite subsequence it gives actual unit ancestors $a_h$ with $W(a_h)\ge W(n_h)$ and $L(a_h)=h|u|+O(1)$. Their binary words have bounded end pieces around an increasingly long periodic middle. By the fair-period conclusion of L5334 choose the depth so that the cyclic frequency of $w_*$ in that middle period exceeds $2^{-l-1}$. For all large selected $h$ the full word then has at least $\eta L(a_h)$ disjoint occurrences, for instance with $\eta=2^{-l-3}/l$, by greedy left-to-right selection. The depth and the end bounds may depend on $u,p,s'$. The chosen $\eta$ does not.

Since $L(a_h)-L(n_h)=O(1)$ and the observed norms at $n_h$ grow exponentially, $\|Jx(a_h)\|\ge c'\lambda^h$ eventually. Apply (3) to $a_h$, take $h$th roots and then $|u|$th roots. This gives $\rho(B_u)^{1/|u|}\le R2^{-\eta}$ for every word with spectral radius above one. Hence $R\le\max(1,R2^{-\eta})$, contradicting $R>1$. Equation (1) now gives the asserted polynomial bound.

Finally, the numerals $(p+1)2^k-1$ are units for at least one parity class of $k$ for every fixed $p$. Their affine states are the $k$th odd iterates of $z(p)$. Polynomial growth on that class implies polynomial growth on the other class by one more application of the fixed odd map, apart from the first term. The homogenized reached states span the original reachable linear space, so all powers of the odd digit there are polynomially bounded. This proves the eigenvalue assertion.

## 2. Uniformly bounded products of the linear parts

**Lemma.** If all products of the linear parts $A_0,A_1$ are bounded in one fixed norm, the value of the Setting is not weak. The dimension, the start and the translations are arbitrary.

Two arithmetic inputs are used below. L5334 supplies unit ancestors of a pumped unit numeral with binary word consisting, up to bounded end pieces, of increasingly many digits of a fixed rational period. The periods approach fair binary block frequencies as the inverse depth increases. In the arithmetic part of L8281's proof, for any fixed odd suffix $g$ there are positive native segments $x\to y$ with both endpoints ending in $g$, $L(y)/L(x)\to 2\log_2(3)/(1+\log_2(3))>1$, and with both words as fair on all fixed blocks as prescribed. These are statements about actual integers. Removing a fixed suffix preserves the limiting frequency tests.

Write $C$ for a common product norm bound that includes the identity. Put $\bar A=(A_0+A_1)/2$ and let $\bar c$ be the mean translation. The powers of $\bar A$ are bounded by $C$, so its eigenvalue 1, if present, is semisimple. Decompose $\bar c=d+(I-\bar A)t$, with $\bar A d=d$. Translate the coordinate origin to $t$. The new translations have mean $d$. Adding back $t$ at the end contributes a bounded term to the state.

Let $E$ be the span of $A_u d-d$ over all words $u$. It is invariant under both digit maps' linear parts. For a uniformly random length-$N$ word $w$, let $m_N=\mathbb E\|A_w d\|^2$. In law we can add independent factors on the right. Their conditional mean preserves $A_w d$, so $m_N$ is nondecreasing and bounded. For every fixed $j$,

$$
 \mathbb E_{w,\,|u|=j}\|A_w(A_u d-d)\|^2=m_{N+j}-m_N\longrightarrow0.
$$

Using a finite spanning set of differences, this gives $\mathbb E\|A_w|_E\|^2\to0$. If $d\ne0$, then $d\notin E$, since otherwise $\mathbb E A_w d\to0$ whereas $\mathbb E A_w d=d$. In particular the distance from $A_w d$ to $E$ is the fixed positive distance from $d$ to $E$.

In the quotient by $E$, the image $[d]$ is fixed by each digit. Subtract $N[d]$ from the quotient state after $N$ digits. It now has a bounded-product linear recursion with translations of mean zero. Starting at zero, its expected squared norm on $j$ fair independent bits is at most $C'j$. Indeed the translation inserted at each position is multiplied by the product of the later digits. Revealing digits from the end, the contributions have conditional mean zero and bounded second moments, so the cross terms vanish.

It follows that on sufficiently fair words of length $N$ the quotient error is as small a fraction of $N$ as desired. In detail, split a word into length-$j$ blocks, leaving at most $2j$ end digits. The error norm is bounded by $C'$ times the sum of the error norms generated within these blocks, plus $O(j+1)$. Average the bound over the $j$ offsets. Each internal length-$j$ window occurs once. Fair sliding frequencies at this fixed $j$ give an upper bound for the relative error of $C''/\sqrt j$ plus an arbitrarily small frequency error and $O(j/N)$. All constants multiplying $1/\sqrt j$ are independent of $j$. The original centered state has norm at most $C'''(N+1)$ on every word, by its affine expansion.

If $d=0$, apply this small relative error to the unit ancestors in L5334 of the all-ones numerals along an infinite unit subsequence. Their lengths differ from the targets by a fixed amount once the inverse depth is fixed. On the all-ones numerals the odd orbit must be unbounded by L8283. For a power-bounded linear part the affine odd iterates are $k v+O(1)$ for a fixed $v\ne0$, by the eigenspace decomposition at 1. Thus the ancestors have too little squared norm for weakness. Choose the block length and then the inverse depth before taking $k$ to infinity.

If $d\ne0$, choose a fixed word $g$ such that $\|A_g|_E\|$ is as small as desired. It can end in 1 by appending that digit to a sufficiently effective word. For a fair word of length $N$ preceding $g$, the argument in the quotient and orthogonal projection give a decomposition of its centered state as $N d+e+r$, with $e\in E$, $\|e\|\le C_1(N+1)$ and $\|r\|\le\epsilon N$ for large $N$. The constant $C_1$ is independent of $g,\epsilon$. After $g$, the state divided by $N$ differs from $A_g d$ by at most $C_1\|A_g|_E\|+C\epsilon+o(1)$. The fixed translation for $g$ and restoration of $t$ are absorbed by $o(1)$. The norms of $A_g d$ are bounded above and bounded away from zero independently of $g$. Choose $g$ and the error tolerance so that the fixed length ratio in L8281 makes the norm at $y$ strictly larger than at $x$. Their lengths also increase, contradicting weakness.

## 3. Dimension one

**Lemma.** For arbitrary real numbers $s,a,b,c_0,c_1$, set $z(1)=s$, $z(2m)=a z(m)+c_0$, $z(2m+1)=b z(m)+c_1$ and $W(n)=L(n)+z(n)^2$, where $L(n)=\lfloor\log_2 n\rfloor$. There is an integer $m\ge1$ such that $W(2m)<W(m)$ or $W(2m+1)<W(3m+2)$.

### 3.1 Reduction to an expanding odd map

Suppose both comparisons hold everywhere. [[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_index|L8284]]
excludes $a=0$, since the zero linear part is then nilpotent. If the orbit of $s$ under the odd map is bounded,
[[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|L8283]]
applies. This covers $|b|<1$, $b=-1$, and any initial fixed point. If $b=1$ and $c_1\ne0$, the odd map is a translation and $a\ne0$ acts invertibly on the drift line. L8283 excludes this case too.

It remains to handle $r=|b|>1$. Put $t=c_1/(1-b)$, $y(n)=z(n)-t$ and $c=c_0+(a-1)t$. The recursions now read

$$
 y(2m)=a y(m)+c,\qquad y(2m+1)=b y(m),\qquad y(1)\ne0.
$$

We retain the original readout $L+(t+y)^2$.

### 3.2 A ternary dilation bound

Write $U(p)=|y(p-1)|$ for integers $p\ge2$. For $k\ge1$ the odd integer $p2^k-1$ takes one shortcut step to $3p2^{k-1}-1$. The two centered states are $b^k y(p-1)$ and $b^{k-1}y(3p-1)$. Their lengths differ by at most one. Divide the weak comparison by $r^{2(k-1)}$ and let $k\to\infty$. The fixed offset and all terms linear in the centered state disappear. Thus

$$
 U(3p)\le r U(p)\qquad(p\ge2).                                      \tag{1}
$$

At least one of $U(6),U(15)$ is positive. Otherwise $y(5)=b y(2)=0$ and $y(14)=a y(7)+c=0$. From $y(2)=a y(1)+c=0$ and $y(7)=b^2 y(1)$ we would get $a(b^2-1)y(1)=0$, impossible. Fix $p\in\{2,5\}$ with $U(3p)>0$. Equation (1) gives $U(p)>0$.

### 3.3 The two slopes have equal absolute value

Write $s_2(h)$ for the number of ones in $h\ge0$. For fixed $p\ge2,h\ge0$,

$$
 \lim_{N\to\infty} r^{-N} U(p2^N-h)
   =U(p) (|a|/r)^{s_2(h)}.                                         \tag{2}
$$

To verify this, choose a positive $j$ with $h<2^j$. The binary numeral of $p2^N-1-h$ begins with $p-1$, followed by $N-j$ ones and the $j$-bit complement of $h$. In that last word, exactly $s_2(h)$ digits apply the zero map. The slope of that word is $a^{s_2(h)}b^{j-s_2(h)}$ and its translation is fixed as $N$ varies. Taking absolute values and dividing by $r^N$ gives (2), for either sign of $b$.

Apply (1) at $p2^N-h$ and (2) on both sides. With $q=|a|/r>0$,

$$
 q^{s_2(3h)-s_2(h)}\le r U(p)/U(3p)\qquad(h\ge0).
$$

Let $H_j=\sum_{i=0}^{j-1}64^i$. The discrepancies for $h=H_j$ and $h=11 H_j$ are respectively $j$ and $-j$. Each base-64 block is independent, with $1\mapsto3$ and $11\mapsto33$ in decimal. Hence $q=1$.

### 3.4 An expanding prefix contradicts (1)

Both digit maps now have absolute slope $r>1$. Appending any $j$ digits to a numeral $P$ gives

$$
 |y(P2^j+u)|\ge r^j\left(|y(P)|-\frac{|c|}{r-1}\right),
 \qquad 0\le u<2^j.                                                   \tag{3}
$$

Indeed, each digit sends magnitude $x$ to at least $rx-|c|$. Choose $P$ by appending sufficiently many ones to 1, so the parenthesis in (3) is some $e>0$.

For $k\ge1$, put $j=1+\lceil\log_2(3^k)\rceil$. Then $2\le 2^j/3^k<4$. The interval $[P2^j+1,(P+1)2^j]$ contains a multiple $3^k u_k$, with $2\le u_k\le4(P+1)$. Its predecessor has binary prefix $P$ and exactly $j$ further digits. Equations (3) and (1) imply

$$
 e r^j\le U(3^k u_k)\le r^k\max_{2\le u\le4(P+1)} U(u).
$$

But $j-k\to\infty$, a contradiction. This completes the dimension-one exclusion.

## 4. Dimension two

**Lemma.** For $d=1,2$, all $s\in\mathbb R^d$ and all real affine digit maps, the value $L(n)+\|z(n)\|^2$ fails a native weak comparison. Dimension one was proved above. Below, a linear coordinate change transports the Euclidean norm to its positive definite quadratic form. All comparisons continue to use that form.

### 4.1 Preliminaries

Restrict to the affine span of the reached states. Assume this is a plane. The odd orbit of **every** actual prefix state is unbounded. Otherwise $(p+1)2^k-1$, formed by appending $k$ ones to $p$, has value $k+O_p(1)$, but its $k$ successive odd steps end at $(p+1)3^k-1$ of length $k\log_2 3+O_p(1)$. This is the prefix version of L8283's bounded-odd argument.

By the polynomial bound on units, the states at units modulo three grow at most polynomially in their lengths. The points with polynomially growing iterates under $G_0$ form an affine subspace $H$ containing every unit state, since all zero extensions of a unit are units. It is an affine subspace by homogenization and the generalized eigenspace decomposition. If the linear part of $G_0$ has an eigenvalue of modulus greater than one, $H$ is proper. The odd orbit of $z(2)$ consists entirely of states in residue 2 modulo three and is unbounded. It therefore spans $H$ if $H$ is proper, making $H$ a line preserved by $G_1$. Also $G_0H\subset H$ and $s\in H$, contradicting the plane assumption.

Thus $G_0^j$ has polynomially bounded homogeneous matrix entries. An odd multiple of three has a unit binary parent. Stripping the trailing zeros from an arbitrary multiple of three now bounds its state polynomially too. Differences of actual states span the linear plane. Applying an identical word to both endpoints of such a difference shows that *all* products of the linear parts grow at most polynomially with word length.

If the real linear action is irreducible, these linear products are uniformly bounded. One elementary justification is to triangularize over $\mathbb C$. A complex irreducible action has the trace bound of section 1.2 with $R_0=1$. A complex invariant line in a real irreducible plane and its distinct conjugate give a diagonalization, with both diagonal products bounded. Section 2 excludes these possibilities, as well as reducible bounded products.

In the remaining common real triangular coordinates write the digit updates as

$$
 X'=a_i X+u_i Y+c_i,\qquad Y'=b_iY+d_i,\qquad i=0,1.
$$

All $|a_i|,|b_i|\le1$. Call a scalar pair *unit* here if both its entries have absolute value one. A pair that is not unit has a letter on which its absolute value is at most some $\delta<1$. The two coordinates, their signs, and their translations are unrestricted by this terminology.

### 4.2 Integer segments and bit averages used below

Put $\theta=\log_2 3$. Two families suffice.

1. For $q=3^t$ and $k+1$ a multiple of $2\cdot3^t$, set $c=(2^{k+1}-1)/q$ and $x=2^t c-1$. From $x$, $t$ odd steps and one even step reach $2^k-1$. The integer $c$ is odd. Its $k+1$ padded binary digits are whole repetitions of the period of $1/q$. The canonical word of $x$ has this periodic bulk, a one-bit change from $c$ to $c-1$, and $t$ terminal ones, up to removal of bounded leading padding. Here $L(x)=k+O_t(1)$. By the odd spectral conclusion of the reduction, the unbounded odd orbit in a real plane has norm at least $c_*k$ along these all-ones targets for large $k$, for some $c_*>0$. Indeed an unbounded power of a single affine matrix with spectral radius at most one has a nonzero leading polynomial term on a peripheral generalized eigenspace. Projecting onto that complex generalized eigenspace bounds its norm below by a positive constant times $k$ for every sufficiently large $k$. Distinct eigenvalues have separate projections.

2. For fixed $q=3^t$, use integers $a$ in $[2^M,2^{M+1})$, $M=\lfloor K\theta\rfloor+C$ with fixed $C$, satisfying $a2^{K+1}\equiv1\bmod q$. Set

$$
 x=2^t(a2^{K+1}-1)/q-1,\qquad y=a3^K-1.
$$

There are $t$ odd steps, one even step and $K$ odd steps from $x$ to $y$. Their lengths are $(1+\theta)K+O_t(1)$ and $2\theta K+O_t(1)$. Any fixed number $R$ of matched low bits may be required. For $K$ large the residue of $x$ modulo $2^R$ is independent of $a$ by its formula. Impose $a\equiv(x+1)3^{-K}\bmod2^R$. These congruences are compatible. Take $R>t$ so that $a$ is even.

   We use the binary block calculation in L5348 and in the arithmetic part of L8281. Writing $a=qQ+\rho$, $0<\rho<q$, gives $x$ as a high block $Q$ followed, up to bounded digit changes, by a long block from the rational period of $\rho/q$ and the final $t$ ones. Indeed $(\rho2^{K+1}-1)/q$ is the integer part of $2^{K+1}\rho/q$, and the later subtraction of 1 changes its last bit if it is odd, or a bounded run of bits at fixed $q$. The high block $Q$ and both blocks of $y$ split at bit $M$ have distributions bounded by fixed multiples of the uniform binary block laws of their lengths. For $Q$ this follows from counting an interval in a fixed residue class. The low block of $y$ follows by invertibility of $3^K$ modulo $2^M$. The high-block fibers have size at most $2^M/(q2^R3^K)+O(1)$. The number of allowed $a$ is asymptotic to $2^{M-R}/q$. The constants can depend on fixed $q,R$. Thus events of probability tending to one for uniform bits hold simultaneously for all three random blocks. After stripping the fixed low $R$ bits of $y$, the remaining $M-R$ low bits have density at most $2q$ relative to uniform bits for all sufficiently large $K$, independently of $R$. This last bound follows by injectivity in the low block and the same count. No independence between endpoints is required.

Here are the averaging details. Each cyclic period of a unit numerator modulo $q=3^t$ visits all units, by the order of 2 modulo $q$ in L5334. It has equal numbers of zeros and ones, by pairing residues $r,q-r$. Put $H=\lceil\log_2 q\rceil$. Every $H$-bit window contains both digits because the real mantissa at its start is $r/q$ with $1/q\le r/q\le1-1/q$ and $2^{-H}<1/q$. For $h\le H$, the proportion of any given $h$-bit window is at most $C2^{-h}$, since the interval contains at most $q2^{-h}+1$ integers, and the period has $2q/3$ positions. For each fixed $h$ the proportions tend to $2^{-h}$ as $t$ grows, uniformly in the unit numerator. For fixed $t$ a long piece of a repeated period has its cyclic averages up to vanishing end errors. Uniform random blocks have their fair fixed-window averages with probability tending to one, also on every subinterval of length at least a fixed positive fraction of their length. This follows, for example, by partitioning into finitely many macroscopic pieces and using the variance bound for fixed-window indicators. The same assertions hold across finitely many concatenated pieces by discarding short boundary portions.

We use signed sums of a bounded weight depending on at most $J$ preceding bits and the present bit, with each weight multiplied by the product of the subsequent letter signs $\sigma_i\in\{1,-1\}$. If both signs are positive, the sum per bit tends to the fair mean of the weight as the window frequencies approach fair. If a sign is negative, the sum per bit tends to zero. For the latter assertion, split the word into fixed length-$h$ pieces, restart the weight at each boundary, and use absolute values on the individual signed sums. The boundary error is at most $2J\max|f|$ per piece. Average over the $h$ offsets to use ordinary sliding-window frequencies. The fair expected absolute signed sum on a piece is $O_J(\sqrt h+1)$. If both signs equal $-1$, the alternating weights have bounded mean sum and variance $O_J(h)$ by finite dependence. If the signs are opposite, the second moment is $O_J(h)$ because in cross terms at positions separated by more than $J+1$ a free intervening fair sign has mean zero. This proves the claimed estimates by choosing $h$ large first. They hold uniformly at macroscopic subintervals when those are tested. Shorter intervals have the trivial length bound.

### 4.3 Both scalar pairs unit

For any digit word $w$ the linear diagonals give a phase in the finite group generated by $(a_i,b_i)$. On phase-identity words the shear $U_w$ of the upper linear part and the lower translation $D_w$ are each additive under concatenation. If both are nonzero on some identity-phase word $w$, iterating it $k$ times gives upper coordinate with quadratic leading coefficient $U_wD_w/2$, independently of the starting state. This follows by summing the previous lower coordinate at each iteration. Such a pumped numeral can be made a unit on an infinite subsequence by a fixed suffix (use the empty word or a single 1). Its leading upper coefficient survives since the upper slope is a sign.

On words approaching fair frequencies on macroscopic subintervals, the upper coordinate divided by $N^2$ approaches one constant, and the lower coordinate divided by $N^2$ tends to zero. More precisely, the constant is zero unless both $b_i=1$ and both $a_i=1$. If all four equal 1 the constant is $\mu_d\mu_u/2$, with $\mu_d=(d_0+d_1)/2$ and $\mu_u=(u_0+u_1)/2$. Indeed if the lower sign is nontrivial, the signed-sum estimate gives $\max_{j\le N}|Y_j|=o(N)$ in the fair limit. The upper recursion then gives $o(N^2)$. Otherwise $Y_j=\mu_d j+o(N)$ uniformly. The sum of $j u_i$ times the subsequent signs, divided by $N^2$, tends to zero for nontrivial upper sign, and to $\mu_u/2$ for trivial upper sign, by the same signed-sum estimates on subintervals (or summation by parts). The little-oh assertions here mean errors smaller than any prescribed fraction after choosing the finite fairness tests, then the lengths.

If this constant is zero, use L5334 on the pumped unit targets just constructed. The fair inverse sources have too small a quadratic coefficient. If the constant is nonzero, the expanding integer endpoints of family 2 have the same leading vector to arbitrarily small relative error. Their fixed length ratio strictly above one contradicts weakness.

If no identity-phase word has both $U_w,D_w\ne0$, one of the two additive functions vanishes on every identity-phase word. Otherwise concatenate a word on which only the first is nonzero with one on which only the second is nonzero. If all shears vanish there, every linear product is bounded, since every phase has one fixed completing suffix with invertible linear part. Use the bounded-product argument of section 2. If all lower translations vanish there, the value of $Y$ after a word depends only on its phase, by appending its fixed completion. More explicitly, the lower affine action factors through the finite phase group and has a common fixed point (average its finite orbit). In centered lower coordinates $Y=b_wY_0$. The upper coordinate now has two scalar signed sums and a bounded remainder. One sum accounts for translations and uses the upper signs $a_i$, while the terms $u_i b_{\rm prefix}Y_0$ can be written as the total lower sign $b_w$ times a signed sum with subsequent signs $a_i b_i$ and single-letter weights $u_i b_iY_0$. A fixed lower-origin shift is absorbed in the translations. Thus on fair words $X/N$ is within arbitrarily small error of $\alpha+\beta b_w$ for constants $\alpha,\beta$. $\alpha$ can be nonzero only if both $a_i=1$, and $\beta$ only if $a_i=b_i$ for both letters. If both constants can be nonzero, all $b_i=1$, so the expression is constant. In all cases its absolute value has one common limit. A zero limit contradicts family 1. A positive limit contradicts family 2. In this case $Y$ is bounded, so the transported quadratic norm has the same leading coefficient for either upper sign.

### 4.4 Both scalar pairs have a contracting letter

In family 1 each repeated period contains both letters. Its triangular linear product has both diagonal entries of modulus strictly below one. Iterates of the period affine map are bounded, and the end pieces are fixed at fixed $t$ (or have only finitely many choices). This contradicts the linearly growing odd target.

### 4.5 Lower scalar unit and upper scalar with a contracting letter

On fair words $Y/N$ approaches $\beta=(d_0+d_1)/2$ if $b_0=b_1=1$, and zero otherwise. When $b_0=b_1=1$, the convergence to $\beta$ is exact in the long-length limit for every fixed $t$: on family 1 because the periods are exactly balanced, and on family 2 for the selected samples, whose random blocks have asymptotically fair one-bit frequencies.

On family 2 this is a statement about selected values of $a$, and it is false for some admissible ones. Take $t=1$, $R=2$, $K\equiv5\bmod6$ and $a=9\cdot2^{\lfloor K\theta\rfloor}+10$. Both endpoints end in $01$ and the source is prime to three, but the high block $\lfloor a/3\rfloor$ has four ones, and the proportion of ones in the source tends to $1/(2(1+\theta))$ and not to $1/2$. The selection is made with the marginal counts of section 4.2, before $a$ is chosen: for each of the boundedly many block lengths use the mass bound of that block alone, and intersect the good events of the two endpoints. One good pair of endpoints suffices for the contradiction.

If $|a_0|<1$, the even comparison gives a uniform bound $|X|\le C(1+|Y|)$ on actual states. Indeed $j$ consecutive even steps read in reverse give $\|z\|\le\|G_0^jz\|+\sqrt j$. On the upper coordinate line the homogeneous linear action is $a_0^j$, so choose a fixed $j$ with $|a_0|^j<1/2$ and apply the triangle inequality to the two coordinate components. If $\beta=0$, this already contradicts family 1.

For the other possibility $|a_0|=1, |a_1|<1$, consider family 1. Before its last $t$ ones, the upper coordinate in absolute value is at most $C(t+1)(k+1)$, with $C$ independent of $t$. Each $H$-bit interval of its periodic bulk contains a 1, all lower states are $O(k+t+1)$, and the geometric sum for a stable upper filter is at most $H/(1-|a_1|)$, up to a fixed terminal bit and leading padding removal. Here $k\to\infty$ at fixed $t$. The last $t$ ones multiply that bound by $|a_1|^t$. Their driving lower coordinates, divided by $k$, are small if $\beta=0$ because the prefix differs by only $O(t)$ positions from the full word, each lower sign has modulus one, and the geometric sum on the ones is at most $1/(1-|a_1|)$. The signed-sum estimate makes their relative size tend to zero as $t$ grows. This again contradicts family 1.

It remains that $\beta\ne0$ and the lower digits both have slope $+1$. Use family 2 with $t$ fixed, and a matched final word $g$ of length $R>t$ which will be chosen large at this fixed $t$. The bits of $x$ immediately before its terminal $t$ ones are eventually periodic to the left with period a cyclic shift of the period of $1/q$, up to a bounded number of end bits. This follows also from the fixed congruence $x\equiv-1-2^t/q\bmod 2^R$. Its periodic portion contains both letters. Thus $a_g$, the product of its upper slopes, tends to zero as $R\to\infty$ at fixed $t$.

For the input to $g$ at $x$ the upper coordinate is at most $C_t L(x)$ for large $K$, uniformly in fixed $R$ sufficiently large. Its preceding long periodic piece contains a contraction every $H$ positions. Its initial upper state is $O(K^2)$, its subsequent forcing is $O(K)$, and its periodic length tends to infinity. At $y$ we may require an upper coordinate of at most $C_t L(y)$ before $g$ as well. Conditional on the fixed low bits, the $M-R$ bits just before $g$ have density at most $2q$ relative to uniform. Their incoming upper state is $O(K^2)$ and every forcing is $O(K)$. For independent fair bits the expected absolute product of $j$ upper slopes is $\vartheta^j$ with $\vartheta=(|a_0|+|a_1|)/2<1$. The expected upper magnitude at the end is consequently at most $2q(O(K^2)\vartheta^{M-R}+O(K)/(1-\vartheta))$, even if the incoming state is dependent. Markov's inequality gives the required bound with probability at least $3/4$, with $C_t$ independent of $R$. The one-bit frequency tests on the random blocks have probability tending to one, so both requirements can be met.

Across the fixed word $g$ the lower states divided by endpoint length approach $\beta$ at both endpoints. The upper forcing along $g$, divided by length, therefore approaches one common number $h_g$. The possible error from the incoming upper coordinate is at most $C_t|a_g|$. The terminal vectors divided by length are accordingly close to $(h_g,\beta)$. Its norm is uniformly bounded away from zero because $\beta\ne0$. Choose $R$ sufficiently large and then the lengths sufficiently large. Their ratio $2\theta/(1+\theta)>1$ forces larger norm at $y$, contradicting weakness.

### 4.6 Upper scalar unit and lower scalar with a contracting letter

Put $\delta=|b_i|<1$ for one contracting letter $i$. The lower affine recursion is a scalar linear filter. In the upper increment $u_iY+c_i$ approximate the preceding lower coordinate by running its last $J$ digits from zero. On the arithmetic families, the time-average absolute error can be made arbitrarily small by taking $J$ large, then $t$ large, then the lengths large. The following bounds justify this order and the use of the random blocks.

On a cyclic rational period, the contribution from a translation $h$ places back is at most $C\delta^{N_i(h)}$, where $N_i(h)$ counts the contracting letter among the intervening $h$ bits. For $h\le H$, its cyclic average is at most $C'((1+\delta)/2)^h$ by the window bound above. For $h>H$, reserve one $H$-block and count at least one contraction in each further full $H$-block. The sum of the average bounds over $h\ge J$ is therefore at most $C''(\vartheta^J+H\vartheta^H/(1-\delta))$ when $J\le H$, with $\vartheta=(1+\delta)/2$. Endpoint errors from a partial period vanish at fixed $t$ as the length tends to infinity. The filter on a fixed periodic word forgets any incoming state geometrically per period.

On an independent fair block, the average truncation error has limiting upper bound $C\vartheta^J/(1-\vartheta)$ in probability. For precision, truncate first at a larger fixed $B$, use the law of large numbers for the finite-window segment $J\le h<B$, and bound the probability of excess from $h\ge B$ by its expectation $C\vartheta^B/(1-\vartheta)$ divided by the desired excess. Send $B$ to infinity. The same result holds for each block law with fixed bounded density. A zero-start filter has tight terminal value on such a block, by its bounded expected absolute value for fair bits. At seams of the finitely many random and periodic blocks one can bound all incoming values in probability at fixed $t,R$. Periodic terminal values are bounded by $O_t(1)$ plus the decaying incoming term. Bounded initial terms have vanishing average effect, by the same contraction estimates or by discarding a fixed initial segment and then letting its length increase. Fixed end digits do not affect a normalized sum. These estimates also give $Y_{\rm end}/N\to0$ in probability, and deterministically on family 1 at fixed $t$.

For the truncated upper increment use the signed-sum estimate with the upper signs $a_i$. If at least one sign is negative, its normalized rate is zero in the fair limit. If both are positive, its rate is the fair mean of the truncated increment. Those means converge to a finite $\mu$ as $J\to\infty$ by the geometric bound. Thus the upper state divided by length can be made arbitrarily close to one common real number (zero or $\mu$) on both arithmetic families. A zero rate contradicts the linearly growing odd target of family 1. A nonzero rate contradicts the expanding endpoints of family 2. This exhausts the dimension-two cases.

## 5. Dimension three

### 5.1 Reduction to a polynomially bounded linear semigroup

The lower-dimensional results also hold when weakness is assumed only at sources prime to three. Every shortcut from a unit modulo three lands at a unit. The polynomial reduction already uses unit starts. It gives an odd slope of modulus at most one in dimension one. Bounded odd powers from *any* prefix $p$ are impossible, by applying the all-odd segment to the infinite unit subsequence of $(p+1)2^k-1$. If the even slope has modulus at most one, the bounded-product argument of section 2 applies with the arithmetic qualification in the next paragraph. If the even slope is expanding, polynomial growth along the zero extensions forces every unit state to equal its unique fixed point. This contradicts the unbounded odd iterates from the unit prefix 2, all in residue 2. A constant state already fails on the unit edge $7\to11$.

In dimension two the argument with the proper line $H$ in the preliminaries of the dimension-two proof still applies. The powers of the odd map starting at 2 stay in residue 2. Family 1 there consists of unit sources, and in family 2 simply impose $a2^{K+1}\equiv1\bmod3q$ to make $x$ a unit. The extra fixed congruence does not affect any density or local window limit (replace the bound $2q$ by $6q$). The even bound on the upper state is needed only at the unit inverse sources. L5334 itself supplies unit ancestors. In the bounded-product argument of section 2 the free-suffix arithmetic from L8281 uses $x=(2^{s+1}(a2^K-1)-C)/3^o$. Once the congruence modulo $3^o$ has made $x$ integral, the three lifts of $a$ modulo $3^{o+1}$ give all three residues of $x$ modulo 3 since the coefficient $2^{s+1+K}$ is a unit. Keep one nonzero residue as well as the original dyadic congruence. This fixed extra condition preserves all the estimates. This completes the units-only qualification.

Now take $d=3$ and restrict to the reached affine span. Write $F$ for the zero linear part. Let $H$ be the affine space of points whose zero iterates grow at most polynomially. It contains every unit state by the polynomial reduction. In coordinates with origin in $H$, project onto $H$ along the expanding generalized eigenspaces of $F$. Write $P$ for this affine projection. It commutes with $G_0$. If $e=z(n)-Pz(n)$ is nonzero, $3\mid n$. The states reached by appending $j$ zeros and then 1 to $n$ are units and polynomially bounded in $j$. The same bound holds for $G_1 G_0^j Pz(n)$. Hence $A_1 F^j e$ is polynomially bounded in $j$, where $A_1$ is the odd linear part. Its characteristic roots have modulus greater than one, so the sequence vanishes identically. For example, its generating function has radius at least one but its only possible poles are reciprocals of expanding eigenvalues. After their cancellation the sequence is eventually zero, then zero by the invertible recurrence on the expanding space. Thus $Pz(n)$ follows the actual affine recursion with maps $PG_i|_H$. On units the states are unchanged. Using the point of $H$ nearest the readout origin as the new origin changes the squared norm by a constant. If $H$ is proper, the units-only result applies.

The odd target in family 1 of the dimension-two argument has norm at least $c_* k$ here as well. Its state is the $(k-1)$st affine odd iterate of the start. Bounded odd powers of that start contradict the all-odd comparison, and the homogenized odd matrix has spectral radius at most one. Some peripheral generalized eigenspace therefore has a last nonzero Jordan term of degree $r\ge1$ on this start. On that complex space the projection of the state equals a unit-modulus scalar to the power $k-1$ times a vector polynomial of degree $r$. Its norm is at least $c k^r$ for all large $k$, and the projection is a bounded linear operator. This proves the lower bound on every required subsequence.

We can therefore assume that $F$ has no expanding eigenvalue. Every odd multiple of three has a unit binary parent. Applying polynomially bounded zero powers after this last odd digit gives polynomial state bounds at multiples of three as well. Differences of actual states span the reached linear space, giving polynomial norm bounds for every linear word product. Each real irreducible diagonal factor in dimensions at most three has uniformly bounded products. The trace argument in section 1.2 proves this for a complex irreducible factor. A real irreducible factor of dimension two can instead have two conjugate invariant lines, which diagonalize it. To see that a real irreducible factor of dimension three is complex irreducible, consider the possible complex invariant subspaces. An invariant line and its conjugate would give a nonzero proper real invariant space. A complex invariant plane and its conjugate either agree or intersect in a conjugation-invariant line. The bounded-product argument of section 2 disposes of an irreducible full linear action. We treat a plane and a scalar, or three real scalar diagonal factors.

### 5.2 Testing a prescribed suffix by long division

Given a prescribed $N$-bit word $w$ of value $v$, vary $P$ over $q=3^t$ consecutive integers beginning at $Lq$, with fixed $L\ge1$. In the long division of $P2^N+v$ by $q$, the incoming remainder at each position of $w$ is uniform modulo $q$, since each previous digit permutes the remainders. The next $h$ quotient bits for a specified input substring of value $b$ have value $\lfloor(2^h r+b)/q\rfloor$. Thus each $h$-bit output has probability within $1/q$ of $2^{-h}$.

For any prescribed short-block fairness tests, ask that they hold also on all intervals of at least $\eta N$ bits, with fixed $\eta>0$. Pick $h$ so large that a random $h$-block fails stronger short-block tests with very small probability, then $q$ so large that the same holds uniformly in the prescribed word. The expected fraction of positions starting bad $h$-windows is small. Markov gives a fraction greater than $2/3$ of $P$ for which this fraction is less than any prescribed tolerance relative to $\eta$. Counting short windows inside the good $h$-windows, and discarding $O(h)$ end positions, gives the required tests on every macroscopic interval. Since $2/3$ of $P$ make $Y=P2^N+v$ a unit, some good $P$ does so. Choose $j=O_q(1)$ with $2^jY=-1\bmod 3q$, as in L5334. The actual ancestor

$$
 X=2^t(2^jY+1)/q-1
$$

takes $t$ odd and $j$ even steps to $Y$. Its numeral is precisely that of $\lfloor2^jY/q\rfloor$ followed by $t$ ones, so it contains the tested quotient word with $O_{q,L}(1)$ end digits. Its length is $N+O_{q,L}(1)$. This allows arbitrary, even nonperiodic, maximizing suffixes whenever the influence of a bounded prefix is of lower order.

A second version keeps the fixed initial state for targets $1 u_1^{n_1 k}\cdots u_p^{n_p k}$ with fixed words and positive $n_i$. For each fixed $q$, take $k$ divisible by the orders of the word permutations on residues modulo $3q$. Each powered segment returns the remainder of the prefix integer to 1, and the target is a unit. During a segment $u_i^{n_i k}$, long division gives the initial digits of the binary expansion of $(1+0.\overline{u_i})/q$ in base two, where the bar means periodic repetition after the binary point. For sufficiently large $t$ this is a nondyadic rational. Its fixed numerator and fixed original odd denominator give uniform convergence of the periodic block frequencies to fair as $t$ grows, by the arithmetic period calculation in L5334. There are finitely many segments. At fixed $t$, bounded preperiods, suffixes and segment boundaries affect a vanishing proportion of bits as $k$ grows. The same unit inverse padding gives an actual near-fair ancestor of length $\sum_i n_i k|u_i|+O_t(1)$.

### 5.3 Two further properties of the expanding integer samples

Use family 2 of the dimension-two proof, with $\theta=\log_2 3$. When a long reset is wanted, allow $R=O_t(\log K)$ matched low bits and put $M=\lfloor(K+t)\theta\rfloor+R+C$ with fixed $C$ sufficiently large. The low $R$ bits of $x$ are fixed by

$$
 x\equiv-1-2^t/q\pmod {2^R}.
$$

Beyond a fixed final part this low suffix, extended towards the left, repeats a cyclic shift of the period of $1/q$. This follows by summing its geometric binary series, or by the congruence $(2^{2q/3}-1)/q\in\mathbb Z$ and long division. It contains both letters, and for sufficiently large $t$ contains any specified fixed word in each period. The extra congruence on $a$ to match it at $y$ is unchanged. The two lengths still have ratio tending to $2\theta/(1+\theta)$.

In the high block $Q=\lfloor a/q\rfloor$ the final $R$ bits are fixed. After stripping them its remaining bits have bounded density relative to uniform bits. The high block $\lfloor y/2^M\rfloor$ has the same bounded-density property by the fiber count, since $2^M/(q2^R3^K)$ is now bounded above and below by positive constants. The low $M-R$ free bits just above the prescribed suffix of $y$ have density at most $2q$. The two fixed strings of $O_t(\log K)$ bits have negligible length. In the filter arguments below they are used either only to count single letters, or to apply a periodic stable terminal filter. Their effects at other junctions are specified where needed.

At fixed $R,t$ both endpoints can also be required to start with any prescribed prefix, with a density bound *independent of that prefix* for the free bits immediately following it. Here is the explicit leading-prefix calculation. Let $P_0$ be the integer given by the desired prefix, including the leading 1. Write $d_0=R+C$, $M=\lfloor(K+t)\theta\rfloor+d_0$ and choose the integer $j$ with $2^M\le qP_0 2^j<2^{M+1}$. Choose $K$ arbitrarily large with $\epsilon=\{(K+t)\theta\}>0$ so small that $2^\epsilon(P_0+1/2)<P_0+3/4$. Such choices exist by irrationality of $\theta$. Take $Q$ uniformly from the admissible residue class in

$$
  (P_0+1/4)2^j\le Q < (P_0+1/2)2^j,\qquad a=qQ+\rho.
$$

This interval for $Q$ replaces the restriction $2^M\le a<2^{M+1}$ of family 2 and need not lie inside it: for $q=9$ and $P_0=7$, $qP_0=63$ and the interval can lie above $2^{M+1}$. The stride is $2^R$, or $3\cdot2^R$ with the extra unit congruence. Thus there are at least $c\,2^{j-R}$ choices for large $K$ with absolute $c>0$. Throughout, $a$ is comparable to $2^M$ and the interval for $a$ has width less than $2^M$. The $x$ high block starts with $P_0$ followed by $j$ bits. The $y$ high block equals

$$
 h_*=\lfloor(a3^K-1)/2^M\rfloor=2^{-d_0}2^\epsilon Q+O(1).
$$

It starts with $P_0$ followed by $j-d_0$ bits for large $K$. Each $h_*$ has at most $1+2^{d_0-R}$ preimages, by the stride and the slope. Thus its individual postprefix strings have probability at most $C'2^{-(j-d_0)}$. After stripping the last $R$ prescribed bits of $Q$, each remaining postprefix string has probability at most $C'2^{-(j-R)}$. The same absolute $C'$ works independently of $P_0$, since $d_0\ge R$. The low random block of $y$ retains bounded density at each *fixed* prefix because multiplication by $3^K$ is injective there on the chosen interval. That bound may depend on $P_0$; it is used only with the prefix fixed. These separate bounds suffice even when the high blocks are dependent.

### 5.4 A bounded irreducible plane and a scalar

Let $B_0,B_1$ denote the two plane actions and $C$ a uniform bound on their products. The transposed matrices and the matrices multiplied by letter signs also have bounded products and act irreducibly. Their arithmetic mean has no nonzero fixed vector. Indeed, for such a fixed vector $d$ the martingale calculation in the bounded-product argument of section 2 shows that $E=\operatorname{span}\{B_wd-d\}$ is invariant and $d\notin E$. Irreducibility forces $E=0$, which makes the line through $d$ invariant. Thus $I-\bar B$ is invertible and an affine recursion on this plane can be centered to have zero mean translation. The block estimate in the same argument shows that its displacement is $o(N)$ on words approaching fair frequencies. It applies on macroscopic subintervals and to the transposed and sign-twisted actions as well.

First suppose no word product on the plane is arbitrarily small. Every product has spectral radius one, as otherwise its powers tend to zero. The compact closure has the same property. If all determinants have absolute value one, inverses are in the closure by recurrence of powers of each bounded matrix with determinant of modulus one. This compact group preserves an inner product, by averaging. Otherwise even powers of a determinant-contracting member have a rank-one idempotent limit $v\ell$ with $\ell v=1$. For every closure member $S$, $\rho(v\ell S)=1$, hence $|\ell S v|=1$. Two independent covectors $\ell S_i$ exist by irreducibility, so the orbit of $v$ lies in a finite set. Two independent elements of that orbit form a basis. Their images lie in the same finite set, making the semigroup finite.

For either a finite linear semigroup or a subgroup of planar isometries, an affine displacement from zero is uniformly bounded or has maximum of order at least $cN$ on length-$N$ words for all large $N$. For a finite semigroup, read the affine translation sum backwards, accumulating vectors $P c_i$ on the finite graph $P\mapsto P B_i$. Unboundedness requires a reachable directed cycle with nonzero weight. In the planar isometry case consider all words with orientation-preserving linear part. Their rotations commute. If two such affine words fail to commute, their concatenations $uv,vu$ have the same linear part and distinct translations differing by $e\ne0$. Choose either block at each of $k$ positions. The diameter of the possible translations is at least $c k$ because, in an orthonormal basis, one coordinate has sum of absolute projections of the $k$ rotated copies of $e$ at least $k\|e\|/2$. If all those affine maps commute, a nonidentity rotation makes all of them fix its center. If there is no such rotation, they are translations, with a nonzero one already giving linear escape. The orientation-reversing coset is bounded whenever the positive one is, by completing with one fixed orientation-reversing word. Finally in any common nonexpansive norm the length-$N$ maxima of displacement are subadditive, so their quotient by $N$ has a limit. A positive limsup gives the stated lower bound at all large lengths. The norm $\sup_w\|B_w v\|$ is one such norm. This also proves the dichotomy for scalar signs, and for the dual and sign-twisted plane actions.

#### A scalar with a contracting letter

If the scalar is above the plane, the lower affine plane has relative displacement approaching zero on near-fair words. For a contracting upper zero slope the even comparison bounds the upper magnitude by $C'(1+\|Y\|)$, where $Y$ is the lower state, as in dimension two. Otherwise the upper one slope contracts. In family 1 the plane state is $O(N)$ on all words. Before the last $t$ ones the upper state is $O((t+1)N)$ by contraction each $H=\lceil\log_2(3^t)\rceil$ bits in the periodic bulk. The last $t$ ones suppress this by a geometric factor. Their lower driving states are $o(N)$ in the fair limit, by the block estimate on prefixes. Family 1 contradicts the linearly growing odd target.

If the scalar is below the plane, its affine state is the stable scalar filter of the two-dimensional proof. Its contributions to the upper translations may be replaced, with arbitrarily small time-average absolute error, by weights of fixed finite windows on the rational periods and random blocks there. The plane products have uniformly bounded norm, so this also bounds the upper error divided by $N$. A bounded finite-window vector weight $f$ inserted into the irreducible upper plane has rate zero on near-fair words. Here are details. For a uniform block split positions into a fixed lag $J+1$ of residue classes, where $J$ is the number of bits of past used by $f$. In any one class group the digits into independent consecutive blocks of length $J+1$. The contribution from that class is a bounded-product affine recursion with block digit matrix $B_{\rm block}$ and block translation a bounded function of that block. If $I-\bar B^{J+1}$ is invertible, centering and the mean-square argument from the bounded-product argument of section 2 give expected norm $O_J(\sqrt N+1)$. If it is not, use instead a block size $h>J$ with $h\equiv1$ modulo the order of every root of unity among the eigenvalues of $\bar B$. Then $I-\bar B^h$ is invertible, since 1 is not an eigenvalue of $\bar B$. The first and last incomplete blocks cause bounded errors. Splitting into all $h$ classes proves sublinear expected norm. The usual offset-and-window estimate, with $O(J)$ boundary costs and bounded subsequent products, proves sublinear upper displacement on near-fair words. Family 1 again contradicts the linear odd growth.

#### A unit scalar and a plane with no reset

Here a unit scalar means its two slopes are signs. In a two-block linear triangular product, measure the shear from the lower block to the upper block. Its norm is $O(N)$, as is the lower affine translation norm. The dichotomy above applies to both. When the scalar is below the plane, divide the shear column by the product of the lower signs to get an affine plane recursion. For an upper scalar, divide the shear row by its upper sign and read the word backwards to get the dual affine recursion. In the latter case the lower translation uses the ordinary plane action.

If both maxima are linear, there are words of the same length $N$ with lower displacement at least $cN$, and words with shear at least $cN$. Insert a bounded connector between them so that the shear on the latter acts on the former displacement with norm at least $c' N^2$. For a lower plane, irreducibility implies that a finite set of products sends any nonzero lower vector to a spanning family, with a uniform lower bound on the maximum pairing by compactness. For a lower scalar no connector is needed. If a single block already has upper displacement of order $N^2$ on a subsequence, use it. Otherwise the two individual upper displacements are $o(N^2)$ and the connector formula gives a quadratic displacement for the concatenation. Dependence on any fixed, bounded-length initial prefix costs $O_P(N)$ because the linear products have just one coupling and the diagonal products are bounded.

On near-fair words upper displacement is $o(N^2)$. For a lower plane, its own partial displacements are $o(N)$ uniformly, by the mean-zero block argument, and the upper recursion sums them. For a lower scalar with cumulative signs $s_i$, write its state as $s_i l_i$, where $l_i$ has bounded successive differences. For an interval, the upper response to a scalar input following just those signs is an affine displacement for the sign-twisted irreducible plane, up to endpoint signs. On near-fair words the norms of all such interval responses are $o(N)$, also after multiplying by the bounded products past the interval. Summation by parts with the bounded increments of $l_i$ bounds the whole response by $o(N^2)$. The division test applied to the quadratic target now gives a contradiction.

A bounded shear makes all linear products bounded, which the bounded-product argument of section 2 excludes. If the lower scalar affine displacement is bounded, the scalar signs have a common affine fixed point (average over the bounded affine isometry group). After centering, the lower state is its initial value times the cumulative sign. The upper is a sum of two bounded-product affine responses, for the original and the sign-twisted irreducible planes, up to a terminal sign. Both are sublinear on near-fair inputs. Use family 1.

It remains in this case that a lower plane has bounded affine displacement. When the linear action lies in a compact group, the bounded affine semigroup also has compact group closure. Averaging an orbit gives a common affine fixed point. In centered coordinates the lower input is $B_{\rm prefix}Y_0$. For an upper sign, the shear row divided by total sign is an affine response of the sign-twisted dual plane on reversed digits. Its relative norm is arbitrarily small on near-fair words by the mean-zero argument. Reversal preserves the frequency tests. Thus the only possible linear upper rate is the ordinary scalar signed translation rate. Zero contradicts family 1 and nonzero contradicts the expanding family.

For a finite linear plane action, bounded affine translations yield a finite affine action by the finite backwards graph. Every reachable cycle has zero sum, so only simple-path sums are needed. The lower state and cumulative upper sign form a deterministic finite automaton. Within an accessible bottom strongly connected component, the upper coordinate divided by its cumulative sign is a sum of bounded transition weights. Its fair rate on any sufficiently fair word that starts there is the stationary mean. Indeed, let $P$ be the transition matrix for fair independent letters, $f$ the conditional mean of a weight by current state and $\mu$ its stationary mean. The equation $(I-P)v=f-\mu$ has a bounded solution on this finite irreducible component, since the kernel of $I-P$ consists of constants and its left kernel is spanned by the stationary law. Subtracting $\mu$ from the sum leaves a bounded endpoint term and a sum of bounded martingale differences. Its expected absolute value is $O(\sqrt N+1)$. Taking the maximum over all possible initial states costs at most the finite number of states in this expectation. The offset-and-window argument then applies on deterministic words and on each tested interval, even when the state at a block boundary depends on the preceding input.

Choose a fixed prefix entering the component. If its mean is nonzero, take both expanding endpoints with that leading prefix to obtain the same absolute rate and a contradiction. If the mean is zero, use the division test with $w=1^N$ and with the leading quotient $L$ chosen to enter the component. All possible target prefixes have odd linear growth bounded below uniformly. Their lower and sign states take just finitely many values, so under repeated ones those data become periodic after bounded time. With the cumulative sign removed the top coordinate then increases by a fixed translation per period. That translation is nonzero on every actually reached such cycle, since every actual prefix has an unbounded odd orbit. Its absolute rate has a positive minimum across these finitely many cycles. Initial upper magnitudes affect only the bounded remainder at fixed $q,L$. The zero-rate sources contradict this lower bound.

#### A unit scalar below a resettable plane

Suppose a plane word product can be made arbitrarily small. Choose a word so small that every period containing it is a strict contraction on the plane (use the uniform product bound before and after it). For sufficiently large fixed $t$ it occurs in the period of $1/3^t$. Write $P_t=2\cdot3^{t-1}$. The maximum gap $g_t$ between disjoint occurrences in the period is $o(P_t)$. Indeed for any fixed large window length, the fraction of windows avoiding the reset approaches the fair fraction, which tends to zero with window length. A gap occupying a fixed fraction of the period would violate this. The sum of norms of products over suffix lengths at any phase of the repeated period is $O(g_t+1)$, by geometric contraction at disjoint resets with uniformly bounded gaps between their endpoints. One can take a reset with norm $<1/(2C^2)$ and group each occurrence with the preceding intervening product.

On family 1 the signed scalar below the plane has a drift per bit of zero, of order $O(1/P_t)$, or the fair scalar mean $\beta=(d_0+d_1)/2$ when both signs are positive. For opposite signs the period sign is negative, since each letter occurs $3^{t-1}$ times, so successive periods cancel. With two negative signs the alternating discrepancy is $O(1)$ per period because even and odd positions visit respectively the two unit classes modulo three among remainders modulo $3^t$, and each binary half-interval contains equal counts up to a constant. These estimates are uniform in the phase. If the fair scalar rate is zero, in the periodic bulk the scalar is $O_t(1)+O(N/P_t)$. The upper response is bounded by this times $O(g_t+1)$, and the final $t$ ones add at most $O(t)$ times the scalar bound, plus $O_t(1)$. With $N\to\infty$ first this gives relative norm tending to zero as $t\to\infty$, contrary to family 1.

If $\beta\ne0$, the signs are positive and the scalar divided by endpoint length tends to $\beta$ in expanding family 2, by the exactly balanced period and the random one-bit frequencies. Use a common suffix $R=O_t(\log K)$ containing sufficiently many periods to contract the plane by at least $K^{-3}$. Its incoming state is $O(K^2)$. The lower coordinate changes by $O(R)$ across the suffix. At fixed $t$ the upper response coefficients from the right-hand end are absolutely summable by the periodic reset, and converge to one fixed linear response as $R$ grows. Hence the two states divided by their respective lengths tend to the same vector with lower component $\beta\ne0$. This contradicts length expansion.

#### A unit scalar above a resettable plane

Translate the actual seed to zero. For a word $w$ write its affine action as

$$
 (X,Y)\longmapsto (\sigma_w X+U_wY+g_w,\ B_wY+D_w).
$$

Here $U_w$ is a row, $D_w$ a column, $\sigma_w$ is a sign and $\|U_w\|+\|D_w\|\le C(1+|w|)$. Put $F(n)=\max_{|w|\le n}|g_w|$. Irreducibility gives finitely many connector words $h$ such that $\max_h|U B_h D|\ge c\|U\|\|D\|$ for every row and column. Expand $g_{p h q}$ using the affine formula. Its terms besides $U_q B_hD_p$ are signed copies of $g_p,g_q,g_h$, a fixed row on $D_p$ and $U_q$ on a fixed column. Consequently

$$
 \|U_q\|\|D_p\|\le C\{F(|p|+|q|+C)+1+|p|+|q|\}.                 \tag{1}
$$

Appending a bounded number $a$ of digits also shows $F(n+a)\le F(n)+O_a(n+1)$.

Choose an unbordered word $u$ (no proper nonempty prefix is a suffix) so small on the plane that any word ending with $u$ has plane norm $\le1/2$. This can be done by surrounding a sufficiently small product $v$ with $0^j1$ and a final 1, where $j>|v|$. The two extra products have norms bounded independently of $j$. Parse a word at the ends of its occurrences of $u$, retaining the final incomplete piece. These occurrences cannot overlap. All the completed pieces contract the plane by $1/2$.

We first prove $F(n)=O(1+n)$. If it fails, choose strict record integers $N$ for $K_N=\max_{j\le N}(1+F(j))/(1+j)$, those at which $(1+F(N))/(1+N)$ exceeds every earlier value, with $K_N\to\infty$. At a strict record $F(N)>F(N-1)$, so a word giving $F(N)$ has length exactly $N$; take one. Varying a fixed-length prefix changes its upper output by $O_P(N+1)$. For a word of length $N+O_t(1)$, expand the upper translation over the parsed pieces $w_i$ of lengths $l_i$. There is one signed term $g_{w_i}$ per piece and one signed cross term per $j<i$ of the form

$$
 U_{w_i}B_{w_{i-1}}\cdots B_{w_{j+1}}D_{w_j}.
$$

Its magnitude is bounded by $C 2^{-(i-j-1)} K_N(1+l_i+l_j)$ by (1). The constants in this bound can be chosen independent of the fixed $t$ for all sufficiently large $N$ at fixed $t$. For lengths below $N$ apply the record bound and the fixed connector cost, and between $N$ and $N+O_t(1)$ use $F(N+O_t(1))\le F(N)+O_t(N+1)$. The same record bound applies to a single piece.

Fix a cutoff $b$. The terms on pieces of length at most $b$, including pairs of two such pieces, contribute at most $C_b N$, by the geometric distance factor. The terms incident on any longer piece contribute in all at most $C K_N\sum_{l_i>b}l_i$. For endpoints of a pair that are both long, allocate each length separately. The length of a short partner is at most the long length. The geometric series has a fixed sum. On sufficiently fair words the fraction of bits in pieces longer than $b$ can be made arbitrarily small by increasing $b$ and the fairness tests. For example each such gap has, apart from $O(|u|)$ end bits, no occurrence of $u$. At least half its positions start an avoiding window of length $\lfloor b/3\rfloor-O(|u|)$ if $b$ is sufficiently large. The fair frequency of such windows tends to zero, including the terminal incomplete piece. The division test now supplies a near-fair actual ancestor of the maximizing suffix with a prefix from a fixed finite range. Its upper displacement is at most $\epsilon C K_N N+C_bN$, and its lower displacement is $O(N)$. The target has upper magnitude $F(N)-O_t(N)$. Choosing $\epsilon$ small contradicts weakness. This proves the linear bound.

With this bound (1) has $C(1+l_i+l_j)$ in place of the record-dependent factor. We show that on sufficiently fair words the upper displacement per bit approaches a single constant. Discard terms which touch a long piece or cross one. Terms with a long endpoint cost $O(\sum_{l_i>b} l_i)$ as above. For a crossed long piece with both endpoints short, the total is $O(b)$ per such piece, since at distance $d$ there are at most $d$ pairs crossing it and each costs $C(1+2b)2^{-(d-1)}$. Also discard pairs separated by more than $J$ pieces, at total cost $O(2^{-J}N)$. The surviving absolute errors per bit can be made arbitrarily small in this order.

The remaining contribution is a bounded finite-window weight per digit, with the product of the upper signs of the subsequent digits. Assign it at the end of its last piece. Unbordered occurrences mark all boundaries intrinsically, and at most $J+2$ successive pieces, each of length at most $b$, are needed to reconstruct a term and the intervening products. A window of $(J+3)(b+|u|+1)$ digits suffices. First and terminal short-piece exceptions cost $O_{b,J}(1)$. The signed-window estimate in the two-dimensional proof therefore gives one fair rate to the truncated sum. The rates for shrinking errors converge to a common real number, as seen by testing on arbitrarily long fair words simultaneously meeting two finite lists of tests. The lower component per bit tends to zero in the same fair limit because its norm is bounded by a constant times the maximum piece length plus a constant, by the geometric resets. A zero upper rate contradicts inverse family 1, a nonzero rate contradicts expanding family 2. This completes the plane cases.

### 5.5 Triangular real actions

Include the affine constant as the last coordinate. A linear diagonal coordinate is called unit when its two slopes are signs, and stable when at least one has absolute value strictly below one. All individual slopes have modulus at most one. We give some scalar estimates used for the finite case split.

**Stable scalar filters.** A consecutive triangular block of $s=1$ or $2$ stable scalar coordinates has an affine expansion into impulse responses. A response over $h$ digits has at most $C(1+h)^s$ paths. Each path consists of at most $s$ contiguous diagonal runs, separated by at most $s-1$ bounded entries. For fair independent bits its expected absolute size, summed over paths, is at most $C(1+h)^s\vartheta^h$ for some $\vartheta<1$ (increase $\vartheta$ slightly if a diagonal is zero on both letters). On a unit rational period modulo $q=3^t$, use again $H=\lceil\log_2 q\rceil$. The same average bound up to a fixed factor holds for $h\le H$ by the cell count. For $h\ge H$ one diagonal run has length at least $\lfloor H/3\rfloor$ when $H$ is large. Reserve such a subrun. Apart from at most a fixed number of $H$-blocks, every further complete $H$-block in a diagonal run contracts by a fixed factor $\delta<1$, since it contains both digits. Thus the cyclic average over a path has a factor $\vartheta^{\lfloor H/3\rfloor}$ and a factor $\delta^{\max(0,\lfloor h/H\rfloor-O(1))}$. The bound summed over $h\ge H$ is a polynomial in $H$ times an exponentially small quantity in $H$. Without the reserved subrun the same calculation gives a *pointwise* polynomial in $H$ bound on the full sum of stable response norms. Over a further $t$ ones these bounds increase by at most a polynomial in $t$ by triangularity.

Consequently a bounded input weight into such a block, as read out to a subsequent integrating coordinate, can be truncated to the preceding $J$ bits with arbitrarily small time-average absolute error, first taking $J$ large, then $t$ large. For uniform random blocks this uses the finite-window law and the expected tail exactly as in dimension two. A fixed bounded density preserves convergence in probability. Stable endpoint states are tight for fixed parameters. On the long rational block, a bounded incoming state is forgotten exponentially per period. With the logarithmically long matching suffix, the free random pieces still have bounded density after stripping the fixed bits. An $O_t(\log K)$ fixed piece between two bulk pieces can produce only a polynomial in $\log K$ from bounded stable inputs. The following stable periodic or random block forgets this with $o(K)$ integrated cost. Dependence on a polynomially large starting state becomes negligible in probability after $l=\lceil(\log K)^2\rceil$ random bits. Among disjoint two-bit cells a positive fraction equal 01 except with exponentially small probability in $l$, by the binomial bound for independent bits. Bounded density preserves this estimate. At most one such cell can straddle an off-diagonal transition on a path through two stable coordinates. Every other 01-cell on the path gives a contraction. Thus the product norm on that initial string is bounded by a polynomial in $l$ times a geometrically decreasing factor in $l$. At the junction after fixed bits in the high $Q$ block the incoming stable state is only polynomial in $\log K$, so even this initial cost is $o(K)$. These estimates apply to absolute values and to partial sums on macroscopic intervals.

For clarity about rates, consider a unit coordinate above such stable filters, with bounded translations at the bottom. Its increment before multiplication by subsequent signs is approximated in time average by a finite-window function. Thus its relative displacement has a common limiting rate in the fair limit, zero unless its two signs are positive. On the particular reciprocal period of family 1 there is a stronger error estimate. Truncate at $J=\lfloor H/4\rfloor$, so the truncation error in the periodic mean is exponentially small times a polynomial in $H$ by the preceding bounds. The truncated weight is bounded by a polynomial in $J$. Its mean differs from the fair mean by $O(\operatorname{poly}(J)2^J/q)$, since the count of units in each binary cell differs from its ideal count by $O(1)$. If exactly one sign is negative, the period sign is negative, so two repeats cancel. For two negative signs the even and odd positions visit the two residue classes of units modulo three separately. On each class the same cell estimate holds, giving exponentially small alternating mean. Thus the absolute error in the relative drift, in the $K\to\infty$ limit for family 1, is $\epsilon_t$ with $\operatorname{poly}(t)\epsilon_t\to0$ for every fixed polynomial. Bounded end runs at fixed $t$ do not change the normalized sum. The estimate applies on partial intervals of the periodic bulk up to $O_t(1)$ end errors, by summing full periods or pairs of periods.

The same statements apply to forcing that also contains characters of the finite group of cumulative *unit* signs. For a character $\chi$, move its value at a prefix to the end by multiplying by the character of the present and subsequent letters. This only twists subsequent signs, changes fixed-window weights, and introduces one terminal sign. In a stable filter, a character multiplying an input translation can likewise be moved forward to the time at which that filter is read, leaving bounded extra signs on the intervening response path. The absolute truncation estimates are unaffected. Every function of an elementary abelian sign group is a finite real linear combination of its characters (the usual sign Fourier basis). In a final scalar integrator with sign $\sigma_i$, a character term can have nonzero fair rate only if $\chi(i)=\sigma_i$ on both generators. All such terms therefore have the same terminal sign, and their total leading absolute value is independent of the terminal phase.

**The estimates are for the arithmetic samples.** The estimates above on stable filters are proved for the periodic pieces of the two families and for selected free pieces, with the selection of section 4.5. They are not statements about every word that passes finitely many fairness tests. For example, let the digit 1 reset $Z$ to zero and the digit 0 add one to it, and let a second coordinate add up the earlier values of $Z$. Append $m\asymp N^{2/3}$ zeros to many repeats of a de Bruijn cycle whose order grows and whose period is $o(N)$. Every fixed fairness test on macroscopic intervals still holds, and the second coordinate gains at least $m(m-1)/2$, which is not $o(N)$. The argument of section 5.4 for arbitrary maximizing words obtains its own bound on long pieces and does not use these estimates.

**Stable coordinates above a main unit coordinate.** In expanding family 2 a stable block above a coordinate with nonzero linear rate can be matched at both endpoints. Use a common suffix of logarithmic length composed, beyond a fixed final part, of whole periods as described above. At fixed $t$, enough periods reduce the stable block product below $K^{-5}$, since its triangular period matrix has spectral radius less than one. The incoming state is at most $O(K^3)$ here by the triangular affine expansion. The terminal impulse-response coefficients on that suffix are absolutely summable at fixed $t$ and converge to a common filter as the number of periods grows. A scalar leading input divided by endpoint length changes by $o(1)$ across this suffix, up to its successive signs, since the remaining increments are bounded or come from lower stable states tight at entry and at most polynomial in $\log K$ there. The same reasoning applies to a quadratic leading input divided by length squared, with increments $O(K)$ per bit, and to a fixed vector of leading inputs. Therefore the terminal stable coordinates are the same linear function of the leading input at the two endpoints, up to $o(1)$ at fixed $t$. For an input that differs by a terminal sign, the relative signs along the shared suffix are identical and the whole leading vector differs at most by that sign. If the actual scalar rates at the two endpoints are within $\epsilon$ of one nonzero $\mu$, their ratio differs from one by $O(\epsilon/|\mu|)$ even if the common linear filter has large norm, because the full vectors are those two scalar multiples of the *same* vector, which has the retained unit coordinate. A unit drift driven by lower stable filters can have a small mismatch between the rational bulk and the random bulk. The preceding estimates make it arbitrarily small by choosing $t$ first. Linear rates of the unfiltered positive-sign scalar counters agree exactly at fixed $t$, since the period is balanced.

#### Zero, one or three unit scalar layers

With zero unit layers, the period in inverse family 1 is strictly stable on the whole linear space, so the source affine states are bounded at fixed $t$. With one unit layer, the stable block below it has dimension at most two and provides precisely the bounded-translation filter just estimated. If the fair unit rate is zero, on the periodic bulk of family 1 its magnitude is $O_t(1)+O(\epsilon_t K)$. The stable block above it has pointwise response sum bounded by a polynomial in $t$. This remains true after the final $t$ digits. Thus every coordinate divided by $K$ becomes arbitrarily small, contradicting the odd target. If its rate is nonzero, use expanding family 2 with a matched stable terminal block. The lower stable coordinates divided by length tend to zero. The retained unit rate and the common terminal filter give strictly increasing norm by the length ratio.

If all linear layers are unit, use the following finite-group argument, valid in any upper triangular dimension with sign diagonals. Let $\xi=(s,1)$, and take one invertible word lift $C_g$ of each diagonal-group phase $g$, with $C_e=I$. The products $U$ of words of identity phase are unipotent. Let $J$ be the span of $U-I$. It is closed under multiplication since $(V-I)(U-I)=VU-I-(U-I)-(V-I)$. Its elements are strictly upper triangular. For a digit taking phase $g$ to $g'$, $C_{g'}^{-1}M_i C_g=I+D(g,i)$ with $D(g,i)\in J$. Choose a word product $H$ of phase $(g')^{-1}$. Then $C_{g'}^{-1}M_i C_g=(H C_{g'})^{-1}(H M_i C_g)$. Both products in parentheses have identity phase, and the finite geometric formula for the inverse of $I+D$ keeps that inverse in $I+J$. Let $p$ be the largest integer with $J^p\xi\ne0$, allowing $p=0$. The complete word state is $C_g$ times the ordered product of these $I+D$ factors on $\xi$. Thus $p=0$ gives bounded states, impossible.

On near-fair words the degree-$p$ term divided by $N^p$ approaches $\bar D^p\xi/p!$ before the terminal $C_g$, where $\bar D$ is the fair stationary mean of $D(g,i)$ on the finite phase group. The finite-chain Poisson and block estimate above gives this mean uniformly on all macroscopic subintervals, for every starting phase. After partitioning the word into $m$ equal intervals, tuples with a repeated interval contribute $O(1/m)$ after normalization. For distinct intervals the ordered sum factors as the product of the interval sums. Take first the fairness limit and then $m\to\infty$. Terms of degree below $p$ vanish. If this vector is nonzero, apply L5348 to the phase DFA. Its nonempty set of terminal phases has an expanding source from every member and all targets stay in the set. Use a source minimizing the positive norm of $C_g\bar D^p\xi$ over that set. The finite group supplies a uniform positive lower bound, so the fairness tolerance can be chosen before the set is obtained. All these vectors have zero homogeneous last coordinate. For example, choose $1<r<2\log_2(3)/(1+\log_2(3))$ as a lower bound for the length ratio. If $c$ is the minimum leading norm over all phases, including the factor $1/p!$, relative-scale errors below $(r^p-1)c/(2(r^p+1))$ preserve a strict increase. This contradicts weakness.

If the vector is zero, choose $U_1,\ldots,U_p$ with $(U_p-I)\cdots(U_1-I)\xi\ne0$. In $U_p^{n_p k}\cdots U_1^{n_1 k}\xi$ the degree-$p$ coefficient is a polynomial in the $n_i$ whose coefficient of $n_p\cdots n_1$ is that nonzero vector. This follows by writing $U_i^{n_i k}=\exp(n_i k\log U_i)$. Higher powers in any logarithm give more than $p$ factors from $J$ in the indicated coefficient. Some positive integers $n_i$ make the polynomial nonzero. The fixed-seed multiblock inverse test now compares quadratically or more generally polynomially growing targets of exact norm order $k^p$ to arbitrarily small normalized degree-$p$ sources. This is impossible for every $p\ge1$.

#### Two unit scalar layers and one stable scalar

Denote the upper unit coordinate by $X$, the lower unit coordinate by $Y$, and the stable coordinate by $Z$. We first describe the quadratic test, then treat the alternatives where there is no quadratic pump.

On the arithmetic samples the leading $N^2$ coefficient in the unit layers is a constant vector supported on $X$, to arbitrarily small relative-scale error as the fairness parameter increases. Here and below this means an *absolute* error after division by $N^2$, also when the constant is zero. If $Z$ is above both, this is exactly the two-unit-layer computation in dimension two. If $Z$ is below both, $Y$ integrates a stable-filter input. The signed-window estimates give $Y_i=m i+o(N)$ on partial intervals in the fair limit, with $m=0$ unless both $Y$ signs are positive. The same estimates apply on partial intervals by discarding intervals shorter than a prescribed fraction of $N$. For a stable-filter input the time-average absolute tail bound on the whole word controls *every* partial sum error. The fixed-window part is bounded per bit. The unit upper shear on $Y$ is a single-letter weight. Summing its signed contributions to $X$ gives the same computation as in dimension two with $m$ in place of the lower translation mean. The direct stable-filter and constant increments are $o(N^2)$.

If $Z$ is between the two unit layers, the lower $Y$ is an ordinary signed counter. Its partial states are $m i+o(N)$ in the same sense. The linear response from $Y$ to $Z$ and thence into the upper increment can be truncated to the last $J$ bits. Dividing the drive by $N$ bounds its magnitude, so the geometric time-average tail estimate applies unchanged. For fixed $J$ replace each $Y_{i-h}$ in this local expression by $m i$ at cost $o(N)+O_J(1)$ in a single increment in the fair limit. More precisely the error is bounded by a fixed $J$-dependent constant times the maximal partial-sum error. Choose the tests for that error after $J$. Integrating this local weight against $i/N$, with the upper suffix signs, gives a constant quadratic coefficient, zero for nontrivial upper sign. This follows by summation by parts from the signed-window estimates on subintervals. The driven stable and lower coordinates themselves are $o(N^2)$ at the endpoints because their periodic stable gains are bounded at fixed $t$. On the random blocks the scalar filter's normalized terminal gain tends to zero even by the maximum-run bound. (With probability tending to one the longest run without a fixed scalar contracting letter is $O(\log N)$.) The semigroup of the two unit signs appearing in these arguments is finite.

The constants in these limits can be written explicitly. Bars denote fair single-letter means, and $\mathbf1_s$ is 1 if both lower unit slopes are $+1$, otherwise 0. Define $\mathbf1_\sigma$ in the same way for the upper unit slopes. With the stable coordinate in the middle, write $Y'=s_iY+d_i$, $Z'=b_iZ+v_iY+f_i$, $X'=\sigma_i X+u_i Z+w_iY+c_i$. The successive truncated weights multiplying $Y$ in the upper increment have fair means

$$
 \bar w+\bar u\,\bar v\sum_{j=0}^{J-1}\bar b^j.
$$

This follows by independence of the different digit positions in the *fair block average*. Since $|\bar b|<1$, the quadratic coefficient is $\tfrac12\mathbf1_\sigma\mathbf1_s\bar d(\bar w+\bar u\bar v/(1-\bar b))$. With the stable coordinate at the bottom, write $Z'=b_i Z+f_i$, $Y'=s_iY+v_iZ+d_i$, $X'=\sigma_iX+u_iY+w_iZ+c_i$. The corresponding coefficient is $\tfrac12\mathbf1_\sigma\bar u\mathbf1_s(\bar d+\bar v\bar f/(1-\bar b))$. The preceding absolute error estimates justify passage from each finite $J$ to these limits on the integer samples.

These quadratic estimates hold as well for the fixed-seed pumped inverse test. The main quotient periods there have denominator an odd factor fixed by the pumped word times a growing power of three. L5334 gives ordinary fair frequencies. The geometric truncation estimate extends to them. Their period length is at least a positive fixed multiple of the denominator, by the order modulo its growing power of three. Counting all residues bounds window probabilities up to the logarithm of the denominator by $C_u2^{-h}$. Every sufficiently long logarithmic window contains both bits. The constants may depend on the fixed pumped word. At fixed $t$ the extra inverse end pieces have bounded length. If $Z$ is below $X$, then across these pieces $X_{\rm end}=\sigma_{\rm end}X_{\rm bulk}+O_t(N)$, where $\sigma_{\rm end}$ is the product of the upper signs on them, since the other states are $O_t(N)$ there. A negative $\sigma_{\rm end}$ reverses the accumulated sum and keeps its magnitude, which is all the test uses. If $Z$ is above both, an even contracting stable slope gives $|Z|\le C(1+\|(X,Y)\|)$ by the even comparison. Otherwise the odd stable slope contracts and the final $t$ ones suppress the incoming $Z$. Just before these ones, $|Z|\le C_u(1+t)N^2$ for large $N$. The main period's runs have length $O_u(t+1)$, and the quotient digits from the subsequent even padding are from a unit numerator modulo $q$, whose runs also have length $O(t+1)$. The input after the leading digit consists only of pumped copies, with the padding handled as in the division test. The unit coordinates are $O(N^2)$ on all words, and have a small normalized quadratic coefficient throughout the fixed final end pieces when the fair coefficient vanishes. This proves that a zero coefficient gives arbitrarily small normalized whole norm on these inverse sources.

A nonzero coefficient contradicts the expanding samples. For a stable coordinate above $X$, match the logarithmically long terminal filter. In this case a nonzero quadratic coefficient requires ordinary positive-sign lower and upper counters, and their principal coefficients use only one-bit means, exact on the balanced periods. In the other positions the stable state is of lower order. A zero coefficient excludes any fixed identity-phase word whose repetitions have upper unit growth of order $k^2$, by the pumped inverse test. In what follows assume there is no such word. Phases can include both unit signs. Words of identity phase form a monoid. Any word can be completed to it by one of finitely many fixed suffixes.

**Stable coordinate above both.** In the lower two unit coordinates, identity-phase shear and lower translation are additive. As in dimension two, one of them vanishes identically on identity-phase words. If the shear vanishes, there are finitely many two-dimensional linear products, since completing by the same invertible suffix shows they coincide for each phase. They preserve an inner product by averaging over that finite group, so the invariant real line has an invariant orthogonal complement in that product. In fixed split coordinates each lower component is an ordinary signed scalar counter. Its nonzero fair rate requires positive signs, and the joint leading vector is then fixed. If the lower translation vanishes on identity-phase words, the bottom state is a constant plus its cumulative sign times a constant. The other unit coordinate is a sum of two signed scalar counters as calculated in the dimension-two proof. Its fair rate vector is fixed up to a single terminal sign. In both cases a zero leading vector gives relative unit states $O(1/P_t)$ in the long-period limit of family 1, by the exact balancing and the alternating residue count. This remains true as a partial-period bound $O_t(1)+O(K/P_t)$. A stable upper filter with gain polynomial in $t$ therefore gives too small a norm for the linear odd target. For a nonzero fair vector the expanding samples have matching stable terminal filters. Signed components with a nonzero common rate evolve along the fixed suffix by their known signs up to $o(N)$. In the finite-bottom case the sole nonzero component can differ by a single overall sign. In the split case the principal nonzero components have positive signs. Any discrepancy in the other components from the periodic bulk is $O(1/P_t)$ relative to length. The stable terminal gains are polynomial in $t$. Thus the norm increases for sufficiently large $t$ and then $K$. This closes this position.

**A loop calculation for the other positions.** Consider first identity-phase affine maps on a pair $(V,Z)$ of the form

$$
 V'=V+eZ+f,\qquad Z'=bZ+d .
$$

Call a word contracting here if $|b|<1$. For a contracting word its steady upper increment is $f+e d/(1-b)$. If this increment is zero on every contracting identity-phase word, then either the original digit maps have a common affine fixed point or there is an affine functional with $V$ coefficient 1 that is multiplied by the upper digit sign under each digit. This assertion allows a finite auxiliary group of unit signs in the definition of identity phase.

Indeed put $c=d/(1-b)$ and $h=e/(b-1)$. For a zero-drift loop the upper increment equals $h(Z'-Z)$. Compose two contracting loops and follow their lower states at the fixed point of the composition. The net upper increment is $(h_1-h_2)$ times the first lower displacement, which vanishes exactly when $c_1=c_2$. Therefore every pair has equal $h$ or equal $c$. If two $c$'s differ, all $h$'s agree, and otherwise all $c$'s agree. In the latter case all contracting identity-phase words fix $(0,c)$. Appending any identity-phase word after a fixed contracting one proves the same for every identity-phase word. In the former case all contracting identity-phase words fix the covector $V-hZ$, and placing a fixed contracting word after an arbitrary identity-phase word extends the assertion to all such words.

To pass from identity phase to digits, first suppose $\xi_*=(0,c,1)$ is fixed by the identity-phase words. For each phase $g$ its images by words of phase $g$ form a singleton. An invertible inverse-phase completion detects equality. If none exists, all phase-$g$ products have zero lower slope too, since a nonzero one would give an invertible inverse-phase product by taking a suitable power. Applying a phase-$g$ word after an inverse-phase word to $\xi_*$ shows its constant lower image is $c$. Thus the images in question lie on a horizontal line, where the inverse-phase completion is still injective because the upper slope is a sign. The finitely many images are permuted by the digits (with multiplicity by phase), so their average gives a common affine fixed point. For the covector case apply this same fixed-vector argument to transposed products with the order of coordinates reversed, normalizing each transposed digit by its upper sign to make the last coordinate fixed. The stable scalar still has absolute slope $|b_i|$, the other exterior sign is a unit, and reversing the word does not affect identity phase. The common fixed vector, with last coordinate 1, becomes a common affine covector with leading coefficient 1, transforming by the original upper sign.

We also need a way of obtaining zero drift on *all* these loops. Suppose a plain scalar $S_w$ is additive on identity-phase words and a filtered drift $D_w$ is the steady upper increment just defined on their contracting members. If a nonzero product $S_wD_w$ is excluded on every contracting word of identity phase, either $S$ vanishes on every identity-phase word or all contracting identity-phase words have $D_w=0$. To see this, any nonzero plain increment can be arranged on a contracting identity-phase word by adding a fixed contracting identity-phase word to a suitable power. If $D_v\ne0$ for some contracting word $v$, then $S_v=0$. For a contracting $u$ with $S_u\ne0$ the composite $u v^k$ has $S_{uv^k}=S_u$. At its lower fixed point its upper increment is $kD_v+O_{u,v}(1)$. The lower fixed points at the joining times stay bounded and the errors during the repeats of $v$ sum geometrically. This is a contradiction for large $k$.

**Stable coordinate between $X$ and $Y$.** The plain quantity $S_w$ is the bottom translation on identity-phase words. For the filtered quantity take the homogeneous three-by-three *linear* matrix on $(X,Z,Y)$ and divide each digit by its bottom sign. The last coordinate is then fixed, giving exactly the affine $(V,Z)$ system above. Its steady upper increment is the effective shear from $Y$ to $X$. For an identity-phase contracting word in the original affine system write

$$
 Y'=Y+S,\qquad Z'=bZ+vY+d,\qquad X'=X+uZ+wY+c .
$$

Its effective shear is $D=w+uv/(1-b)$. Under repeats, $Z-(v/(1-b))Y$ stays bounded by a geometric recursion, so the quadratic coefficient in $X$ is $DS/2$. It has been excluded.

If $S$ vanishes, the bottom affine scalar is a constant plus its cumulative sign times a constant. The middle stable scalar then has bounded forcing depending on a finite character. The top unit integrator is exactly a signed finite-window approximation with stable filters and sign characters as estimated above. Only it can have linear size on the arithmetic samples. A zero rate contradicts family 1 and a nonzero absolute rate contradicts family 2.

If the filtered drift vanishes, the loop calculation gives either a common vector with last coordinate 1 or a common covector with first coefficient 1 for the normalized matrix action, with the digit signs restored. In original linear coordinates this splits off a unit scalar summand. For the vector case its line complements the invariant upper coordinate plane. For the covector case its invariant kernel complements the invariant upper coordinate line. The complementary two-dimensional linear block has one stable and one unit diagonal, in their inherited order (by restriction or quotient). The affine translations split into fixed translations in these summands. A scalar signed counter and a stable/unit pair now run side by side. For a unit above a stable coordinate its fair linear rate has zero stable component and is nonzero only for positive unit signs. For a unit below a stable coordinate use the common terminal filter. The driving nonzero scalar rate also requires positive signs. A nonzero vector of rates in the retained unit components increases the norm on expanding samples. The only terminal filter affects its own scalar driver and is common to both endpoints. For the filtered-integrator alternative there is no growing filter above that rate. Rate errors on family 1 vanish even after any polynomial in $t$, by the scalar estimates. Thus zero rates contradict the odd target. The fixed linear similarity retains positive definiteness throughout.

**Stable coordinate below both unit layers.** The plain $S_w$ is the shear from $Y$ to $X$ of the linear two-unit action. The filtered drift $D_w$ is that of the affine pair $(Y,Z)$ itself. On repetitions of an identity-phase contracting word the stable input converges geometrically to its fixed point, $Y=kD_w+O(1)$ and the quadratic coefficient in $X$ is $S_wD_w/2$. This product has again been excluded. If $S$ vanishes on identity-phase words, the upper two-unit linear action is a finite group and splits into scalar sign lines, as above. They are two integrators driven by the same stable scalar. Apply the filtered-sum estimates componentwise. Nonzero rates require positive signs and form a fixed vector. Zero rates contradict family 1.

Suppose instead that the filtered drift vanishes. A common affine covector in $(Y,Z)$ makes that linear combination a fixed initial value times a cumulative sign. Use it in place of $Y$. The remaining top scalar integrates a finite sign term, a stable scalar term and a constant with its own subsequent signs. The character estimates give a single common absolute rate, with vanishing relative stable and bounded-sign components. The two families exclude it.

It remains to handle a common affine fixed point in the lower pair. Translate to it, and denote the slopes of $X,Y,Z$ by $\sigma_i,s_i,b_i$. Then

$$
 Z'=b_i Z,\qquad Y'=s_iY+v_i Z,\qquad X'=\sigma_i X+u_iY+d_iZ+c_i .
$$

For a prefix of length $j$ let $s_{[j]}$ be its cumulative middle sign and put $\Gamma_j=Y_j/s_{[j]}$. Its next increment is bounded by $C|Z_0|\prod_{h\le j}|b_{i_h}|$. Fix a stable digit $e$ with $|b_e|<1$. For every finite prefix word $p$ the number $\Gamma(p e^\infty)$ exists by geometric convergence.

For this common-prefix argument write $g=\Gamma(p e^\infty)$. On the expanding integer samples require both numerals to have leading tail $p e^h$ for a large fixed $h$. With probability bounded away from zero both $\Gamma_j$ stay within any prescribed error of $g$ throughout the rest of both words and both bulk words meet the required fairness tests. Here are details of the uniformity in $h$. The residual starting $|Z|$ is at most $|Z_0||b_e|^h$. After the prescribed prefix, the expectation of the sum of absolute prefix products in the free part of either leading random block is bounded by a constant times $\sum_{j\ge0}((|b_0|+|b_1|)/2)^j$, by the common-prefix density estimate. Choosing $t,R$ first and the dyadic interval inside the designated prefix as above makes this constant independent of $h$. With probability tending to one the free block contains a positive fraction of the stable letter. Its remaining prefix product is exponentially small in $K$, so even the sum over all remaining $O(K)$ positions costs $o(1)$. Markov's inequality, with a fixed large multiple of the expectation, applies to both high blocks simultaneously. Then $h$ makes the actual errors as small as required. The signed-sum fairness tests for the random words still have probability tending to one on the restricted interval. The rational portion can be made as fair as desired by selecting $t$ first. The direct $d_iZ$ terms are negligible after normalization. The sum of their absolute inputs is bounded on the same choices.

Replacing $Y_{j-1}$ by $s_{[j-1]} g$ in the upper sum now has arbitrarily small error per bit. Its fair normalized rate has the form

$$
 \alpha+\beta s_{\rm word}\,g .
$$

Here $\alpha$ can be nonzero only if $\sigma_i=1$ on both letters, and $\beta$ only if $\sigma_i=s_i$ on both. This is the signed-window identity with weights $c_i$ and $u_i s_i$. If both coefficients can be nonzero then $s_{\rm word}=1$, so the absolute rate depends only on $g$. The lower components are bounded on these choices after the fixed prefix. Any nonzero such rate violates weakness on the expanding samples. The absolute expression must therefore vanish for *every* $\Gamma(p e^\infty)$.

In inverse family 1, at each fixed $t$ the canonical growing bulk starts at a fixed phase of its repeated binary period. Its limiting $\Gamma$ on the infinite periodic continuation exists, say $g_t$, with $|g_t|=O(t+1)$ since a contraction appears in every $H$ bits. Replacing $\Gamma_j$ by $g_t$ in the normalized upper sum has vanishing error as $k\to\infty$ at fixed $t$ by convergence and Cesàro averaging. The bounded terminal digits do not affect the relative magnitude. The value $g_t$ is a limit of $\Gamma(p e^\infty)$ by truncating that periodic continuation and then repeating $e$. The residual product tends to zero. Its fair absolute expression consequently vanishes too. The two one-letter signed sums of the actual periodic bulk differ from their fair rates, up to their terminal signs, by $O(1/P_t)$ in the long-length limit. Thus the actual relative upper magnitude is at most $O((1+|g_t|)/P_t)$, tending to zero. This contradicts the linearly growing odd target and finishes the last position.

All real reachable dimensions up to three have been exhausted. This proves the theorem.

## 6. Controls

The native odd identity used in the polynomial bound is

$$
  T^k(2^k u-1)=3^k u-1.
$$

For $u=3,k=1$ it uses the edge $5\to 8$. This one comparison locates the first changed arithmetic premise on each control.

| Odd rule on the control | Successor of 5 | Consequence for the argument |
|---|---:|---|
| Bounded control, $2m+1\mapsto2m$ | 4 | The descendant $3u-1$ from the growth argument is absent. Taking $s=0$ and both digit maps zero gives $W=L$ on all positive integers. Its even and odd slacks are exactly 1 and 0. |
| $3x-1$ shortcut | 7 | The odd iterate is $(3x-1)/2$, changing the affine constant in both integer families. The cycles through 5 and 17 are consistent with weak comparison around a bounded cycle. |
| $5x+1$ shortcut | 13 | The multiplier in the iterate and in the division modulus changes. A constant value still passes every comparison restricted to a bounded cycle. |
| Divergent control, odd $n\mapsto(3n+3)/2$ for $n\equiv1\bmod4$ and $(3n+1)/2$ otherwise | 9 | At $5\equiv1\bmod4$ the numerator is $3\cdot5+3$. The single constant $+1$ required in the inverse congruence already fails. |

Every comparison between different numerals in the proof is justified by a forward segment of one positive integer. Sliding windows estimate matrix products and signed sums within those numerals. The proof uses weak comparisons along integer edges, so strict rule propagation through a right context, reachability of nonnumeral strings and the cycle identity play no role. The conclusion concerns the real affine format through dimension three.

The first failing parity varies on open parameter sets. In dimension one, take both maps zero. With $s=2$, the even slack at 2 is $-3$. With $s=0$, the even slack at 2 is 1 and the odd slack at 3 is $-1$. These strict signs persist in neighborhoods of the two pairs, by continuity in every entry.

## 7. What the argument uses, and what it does not give

**Claims of the corpus.** Each is author-recorded at tier 0.

- [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|L5334]],
  as stated, in sections 1.4, 2, 4.3 and 5.5: integers prime to three
  that reach a pumped numeral, with nearly fair periods. Two facts are
  taken from inside
  [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_proof|its proof]]:
  the order of 2 modulo $3^t$, in section 4.2, and the calculation of
  the periods, which section 5.2 applies to a target with several pumped
  words. The statement of L5334 has one pumped word. L5334 has a Lean
  proof.
- [[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|L5348]],
  as stated, in section 5.5 for three unit layers. The block calculation
  inside
  [[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_proof|its proof]]
  is used for family 2 in section 4.2. L5348 has a Lean proof.
- [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_proof|The proof of L8281]],
  for the construction of segments with a free common suffix, in
  sections 2 and 5.1. The statement of L8281 is not used.
- [[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|L8283]],
  as stated, in sections 2 and 3.1: a bounded orbit of the start under
  the odd map is excluded, and so is an odd translation whose drift the
  even linear part moves invertibly. L8283 has a Lean proof.
- [[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_index|L8284]],
  as stated, in section 3.1: a nilpotent even linear part is excluded.

[[theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system/_index|L5326]]
is not used. It gives the claim its meaning: a weak value would bound
every orbit.

**Where the argument is not a deterministic statement about words.**
The estimates of sections 4.5, 4.6 and 5.5 on family 2 hold for selected
values of the parameter $a$, chosen by counting, and those on stable
filters hold for the periodic pieces and the selected free pieces of the
two families. Neither holds for every admissible integer or for every
word that passes finitely many fairness tests; the examples in sections
4.5 and 5.5 show this.

**What it does not give.**

- Dimension four and higher are open: the argument runs through the
  invariant flags of a real pair in dimension at most three.
- Readouts that are not $L$ plus a positive definite quadratic form of
  an affine state are not covered.
- Nothing follows on the orbits of $T$. The non-existence of a
  certificate of this form says nothing on divergent orbits or on
  cycles.
- No bound is given for the integer at which a given value fails. The
  proof takes limits in the depth $t$ and in the lengths.
