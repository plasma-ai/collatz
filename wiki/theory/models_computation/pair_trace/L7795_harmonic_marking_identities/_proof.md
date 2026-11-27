---
name: theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_proof
desc: "Proof of the harmonic mark expansion, positive loss and original-source normalization."
tags: []
sources: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:00:00Z
---

# theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_proof

***

This proves the
[[theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_index|stated identities]].
Operators act by pullback: $EF(r,q)=F(E(r,q))$, and $EO$ applies $E$
first and then $O$. Every descendant of $(2,3)$ has $0<r<q$ and
$q=3^{o+1}$.

## Marking and the signed root

The identity $c^o=(1+(c-1))^o$ gives the coefficient formula in the
statement. Choose $k$ distinct positions uniformly and force them odd;
leave all other positions free, with weight $1/2$ for each choice.
A word with $o$ odd positions occurs $\binom ok$ times. Its mean terminal
$f$ is therefore exactly $M_{n,k}$. This is finite symmetrization, not
a probability law for the future parities of a fixed orbit.

Let $a=(3/2)^{1/4}=bc$. The weights in L7778 are
$\beta=b/2$ and $\gamma=3a/2$. Since $D_0=f/q$, a word with $o$ odds
contributes

$$
 \frac{\beta^{n-o}\gamma^o}{3^{o+1}}f
   =\frac{b^n}{3\,2^n}c^o f.
$$

Summing gives the first formula for $w_n$. With
$z=(c-1)/(c+1)$,

$$
 \frac{P_n(c)}{(1+c)^n}
 =\sum_{k=0}^n\binom nk z^k(1-z)^{n-k}M_{n,k}.          \tag{1}
$$

The factor $1/3$ and the term $-\log q$ in $f$ are essential.
In the naturally ordered initial residue sum,

$$
 D_0(r,q)=\lim_{X\to\infty}
 \left(\sum_{\substack{1\le m\le X\\m\equiv r\ (q)}}\frac1m
       -\frac1q\sum_{1\le m\le X}\frac1m\right)
 =\frac{L(r/q)-\log q}{q}.
$$

The logarithm comes from the progression cutoff $X/q$. It is not an
optional centering convention.

## Positive loss with every boundary retained

The series defining $L$ can also be written

$$
 L(t)=\sum_{\ell\ge0}
 \left(\frac1{\ell+t}-\frac1{\ell+1}\right).
$$

Pairing even and odd denominators in finite partial sums, then using
$H_{2M}-H_M\to\log2$, proves

$$
 L(t/2)+L((t+1)/2)=2L(t)+2\log2.                       \tag{2}
$$

The normalized even and odd children are the two arguments in (2),
except that the odd child's argument is increased by $1/(6q)$.
Before this increase its argument is $y/(2q)$, with $y$ as in the
statement. Subtraction of the absolutely convergent differences gives

$$
 \Delta(r,q)=L(y/(2q))-L(y/(2q)+1/(6q))
   =\sum_{\ell\ge0}\frac{2q}{(y+2q\ell)(3y+6q\ell+1)}>0. \tag{3}
$$

The child logarithms sum to $2\log q+\log3$. Thus (2)--(3) yield
$Jf=f+\log(4/3)/2-\Delta/2$. Iterating the identity at the root proves
the claimed formula for $M_{n,0}=J^nf(2,3)$.

If $\ell_n=(J^n\Delta)(2,3)$, a further exact consequence is

$$
 M_{n+2,0}-M_{n,0}
  =\log(4/3)-(\ell_n+\ell_{n+1})/2.                   \tag{4}
$$

Positivity alone gives the useful unconditional bound
$M_{n,0}\le f(2,3)+n\log(4/3)/2$.
It does not give $\ell_n+\ell_{n+1}\ge2\log(4/3)$.

## One ordinary source at every horizon

Write $x_n=T^n(m)$, $\lambda_n=3^{o_n}/2^n$ and
$\theta_n=x_n/\lambda_n$. Positive affine composition gives

$$
 \theta_n=m+\sum_{\substack{u<n\\x_u\ {\rm odd}}}\frac1{3\lambda_u}.
$$

Hence at an odd input

$$
 \frac1{\theta_n}-\frac1{\theta_{n+1}}
       =\frac{\lambda_n}{x_n(3x_n+1)},                 \tag{5}
$$

and at an even input the difference is zero.

For each length-$n$ word there is exactly one integer
$1\le m<3\cdot2^n$, $m\equiv2\pmod3$, with those parities.
The canonical realizer bound of
[[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_proof|L7778]]
gives terminal state $(x_n,3^{o_n+1})$.
All its positive lifts have images $r+qj$, $j\ge0$.
The odd images are precisely $y+2q\ell$.
Because $2q/2^n=6\lambda_n$, averaging (3) over all words yields

$$
 \ell_n=6\sum_{\substack{m\ge1,\ m\equiv2\ (3)\\x_n(m)\ {\rm odd}}}
          \frac{\lambda_n(m)}{x_n(m)(3x_n(m)+1)}.
$$

For fixed $n$ this is a finite union of convergent reciprocal-square
progressions. Equation (5) proves the source formula in the statement.
No limit in $n$ has been exchanged with the infinite source sum.
In particular, the residue tree does not license replacing the same fixed
integer by a new CRT representative at each horizon.
