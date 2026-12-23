---
name: theory/models_computation/L14486_residue_mixing_and_valleys_of_the_1932_permutation/_proof
desc: |
  A ternary prefix and a binary suffix leave a walk on the common
  modulus prime to six. Long stretches of small Fourier phases
  force divisibility by powers of three. On a cycle, order within
  each branch and a bound on the accumulated rounding errors
  restrict the runs between valleys.
tags: []
sources: []
created: 2026-12-23T04:44:19Z
updated: 2026-12-23T04:44:19Z
---

# theory/models_computation/L14486_residue_mixing_and_valleys_of_the_1932_permutation/_proof

***

Use the [notation of the statement](_index.md). We use only
integer arithmetic and finite Fourier sums. The inverse sends
$2j,4j+1,4j+3$ to $3j,3j+1,3j+2$ respectively, so $P$ is a
permutation of the integers fixing zero.

## 1. The two ends of a word

At $x$ the rule is one of
$$
 D(x)=2x/3,\qquad U_-(x)=(4x-1)/3,\qquad U_+(x)=(4x+1)/3
$$
according as $x$ is $0,1,2$ modulo three. A prescribed word of
$n$ letters specifies one residue $r$ modulo $3^n$. If $e$ counts
one per $D$ and two per $U_\pm$, then
$$
 P^n(r+3^n z)=P^n(r)+2^e z.
$$
Indeed, starting with the empty word, each new letter fixes
$z$ modulo three since $2^e$ is a unit there. Varying $z$
by three then multiplies the output increment by the numerator
of the next slope.

For $n\ge b+A$, sample $x$ uniformly modulo
$2^a3^{n+B}\operatorname{lcm}(u,v)$ conditional on $x=r_0$
modulo $M$. This period suffices for the joint test by the
displayed identity. The prefix of $b$ letters is fixed and
the other letters are independent and uniform. Given the word,
$P^n(x)$ modulo $3^B$ is uniform, by the free lift $z$.
The Chinese remainder theorem leaves the other prime factors
independent of this lift.

Modulo $2^A$, only the last $A$ letters matter, since their
composition has slope divisible by $2^A$ with odd denominator.
This gives the law $\nu_A$. Every binary residue has positive
mass. For a desired even residue, the last letter $D$ prescribes
one input residue modulo $2^{A-1}$. For an odd residue at
$A\ge2$, one of $U_-,U_+$ gives its class modulo four and
prescribes one input residue modulo $2^{A-2}$. For $A=1$ both
upward letters give the odd class. Induction applies because
any final string of $j$ letters determines the result modulo
$2^j$.

Conditional on the word, the input modulo $v$ is uniform over
the lifts of $r_0$ modulo $m$. Each letter permutes the classes
modulo $v$, so the output modulo $v$ is uniform over the lifts
of the corresponding output modulo $m$. We need only estimate
the latter distribution. Fix the last $A$ letters. They permute
the classes modulo $m$ and the prefix supplies a fixed initial
class. Between them are $t=n-b-A$ uniform letters.

## 2. The common modulus

Suppose $m>1$. All fractions in the arguments of characters
below use modular division. Write $e_m(z)=\exp(2\pi i z/m)$
and $\chi_k(x)=e_m(kx)$. Averaging over one letter gives
$$
 T\chi_k=\tfrac13\chi_{2k/3}
 +\tfrac23\operatorname{Re}(e_m(k/3))\chi_{4k/3}.
$$
Thus $T^t\chi_k$ is the expectation over a path of frequencies
starting at $k$, replacing the frequency by $2k/3$ or $4k/3$
with probabilities $1/3$ and $2/3$. The terminal character is
multiplied by $\operatorname{Re}(e_m(k/3))$ at each second
choice, using the current frequency before that choice.

For a nonzero frequency let $d$ be the centered representative
of $2k/3$ modulo $m$. It remains nonzero. The absolute value
of the second multiplier is $\cos(\pi |d|/m)$. At successive
frequencies we have
$$
 3d'\equiv c d\pmod m,\qquad c\in\{2,4\}.
$$
If both absolute values are below $m/7$, this is integer
equality since $3+4=7$. If $H=1+\lceil\log_3 m\rceil$
successive frequencies all had such small representatives,
multiplication of the equalities would give $3^{H-1}\mid d$
at the first frequency, impossible.

In each block of $H$ choices, stop just before the first choice
with $|d|\ge m/7$. This time exists on every path, and the
choice is still fresh. The conditional mean absolute multiplier
there is at most $\rho=(1+2\cos(\pi/7))/3$. All other factors
have absolute value at most one. Conditioning at block starts
therefore gives
$$
 \|T^t\chi_k\|_\infty\le\rho^{\lfloor t/H\rfloor}
 \qquad(k\ne0).
$$
Fourier inversion of a point indicator sums these bounds over
$m-1$ frequencies with coefficient modulus $1/m$. This proves
the relative error bound modulo $m$. It survives the fixed
suffix permutation and uniform lifting. Summing over suffixes
with the desired binary output and including the independent
ternary output gives the stated bound. For $m=1$ the uniform
lifting already gives equality.

## 3. Exactness and periodic sets

For $m>1$, conditional on the input class the output modulo
$m$ is a function of $n-b$ uniform letters. Its probabilities
cannot all equal $1/m$ since $m$ does not divide $3^{n-b}$.
Thus exactness for all output classes fails at every finite
$n\ge b+A$. For $b,A\ge1$, take $M=3^b$, $N=2^A$, and
condition on $x=0$ modulo $M$. At $n=b+A-1$ the first $b$
letters are $D$. The output is divisible by $2^A$ exactly when
the last $A$ letters are $D$, since an upward letter gives an
odd output and each $D$ adds one factor of two. The conditional
probability is $3^{1-A}$ instead of $\nu_A(0)=3^{-A}$.

For any two residue classes the conditional probability of
reaching the second from the first is strictly positive at all
sufficiently late dates. For nonempty open sets $U,V$ in the
topology generated by residue classes, choose one such class
in each. Then $P^n(U)$ meets $V$ for all sufficiently large
$n$. If a power $P^h$, $h\ne0$, permutes
the parts of a partition, the block containing zero is fixed
by $P^{|h|}$. If that block and any other both contain a residue
class, apply the preceding positivity at large multiples of
$|h|$. This contradicts disjointness.

## 4. Cyclic words and valleys

Above one, $D$ strictly decreases the input and each upward
letter strictly increases it. The range above one is invariant.
On the union of the two upward classes $P$ is strictly increasing
as a function of its input, since even the smallest possible
numerator increment is $4-2>0$. It is strictly increasing on
the downward class as well. If the binary word of a least lap
were a proper power, the iterate through one copy would permute
its distinct copy starts in increasing order. It must fix them,
contradicting minimality.

A lap above one must use both directions. Each valley is even
because it follows $D$, and is prime to three. For $i$ upward
steps starting at $w$, followed by $j$ downward steps to $w'$,
iteration gives
$$
 \frac{w'}{\lambda}-w
 =\sum_{\ell=0}^{i-1}\frac{\varepsilon_\ell 3^\ell}{4^{\ell+1}},
 \qquad \varepsilon_\ell\in\{-1,1\}.
$$
The sum of the absolute values is $1-(3/4)^i<1$. This gives
unique even rounding.
If $\lambda<1$, then $w'<\lambda(w+1)<w+1$, so $w'\le w$.
If $\lambda>1$, then $w'>\lambda(w-1)>w-1$, so $w'\ge w$.
Equality of the slope to one is impossible. Thus distinct
valleys give the asserted sign, and a lap with at least two
valleys must use both signs.

If every $i\le j$, each $\lambda\le(8/9)^i\le8/9$.
Only one valley is possible and $w=w'<8(w+1)/9$ gives $w<8$.
If every $i\ge2j$, each $\lambda\ge(32/27)^j\ge32/27$.
Again there is one valley and $w>32(w-1)/27$ gives $w<32/5$.
In either case the only candidates are $2,4$. Direct substitution
gives the laps $(2,3)$ and $(4,5,7,9,6)$, with run pairs $(1,1)$
and $(3,2)$ respectively. Only the first meets the first condition
and neither meets the second.
