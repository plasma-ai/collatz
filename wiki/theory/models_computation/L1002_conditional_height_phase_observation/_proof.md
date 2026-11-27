---
name: theory/models_computation/L1002_conditional_height_phase_observation/_proof
desc: "Bounded integer coefficients and overlapping composition chains prove the conditional-height observation inequality."
tags: []
sources: []
created: 2026-10-24T21:00:00Z
updated: 2026-10-24T21:00:00Z
---

# theory/models_computation/L1002_conditional_height_phase_observation/_proof

[[theory/models_computation/L1002_conditional_height_phase_observation/_index|..]]

***

Write $e(t)=\exp(2\pi i t)$.

## Bounded integer coefficients

Let $s_1>\cdots>s_r=0$ be nonnegative integers whose consecutive
gaps are at most $L\geq2$. There are integers $c_i$ such that

$$
\sum_{i=1}^r c_i3^{i-1}2^{s_i}=1,\qquad |c_i|\leq 2^L. \tag{1}
$$

The case $r=1$ uses $c_1=1$. Otherwise start with $R_1=1$.
For $i<r$, choose $c_i$ in the residue class
$c_i2^{s_i}\equiv R_i\pmod3$ nearest to $R_i/2^{s_i}$, and set
$R_{i+1}=(R_i-c_i2^{s_i})/3$. The distance to that class is at most
$3/2$, so $|R_{i+1}|\leq2^{s_i-1}$. For $i\geq2$ this gives

$$
|c_i|\leq 2^{s_{i-1}-s_i-1}+\frac32
\leq 2^{L-1}+\frac32\leq2^L.
$$

The first coefficient satisfies the same bound. Set $c_r=R_r$;
its bound follows from $s_{r-1}\leq L$. Telescoping the recurrences
proves (1). When every gap is two, integrality improves the bound to
$|c_i|\leq3$, hence $\sum c_i^2\leq9r$.

## Chains in a height fiber

Let $m=2^j\geq8$, $7m/4\leq h\leq9m/4$ and $L=2j$.
Let $\mathcal C$ be the positive compositions of $h$ into $m$ parts,
and $M=|\mathcal C|=\binom{h-1}{m-1}$. Let $\mathcal B$ consist of
the positive compositions $b$ of $h-1$ with $b_m=1$ and $b_i\leq L$
for $i<m$. For each $b$, the $m$ vectors $a^{(i)}=b+e_i$ belong to
$\mathcal C$, where $e_i$ is the $i$th coordinate vector.

Direct cancellation in the definition of $N$ gives

$$
N(a^{(i+1)})-N(a^{(i)})
=3^{i-1}2^{\sum_{v=i+1}^m b_v}
=2\,3^{i-1}2^{s_i},\qquad
s_i=\sum_{v=i+1}^{m-1}b_v. \tag{2}
$$

The $m-1$ exponents decrease to zero with gaps at most $L$.
By (1), twice their integer combination is 2 and its square coefficient
cost is at most $m4^L=m^5$.

Put $z_i=e(tN(a^{(i)}))$ and $\psi=M^{-1}\sum_{a\in\mathcal C}e(tN(a))$.
For unit complex numbers $u_i$ and integer $c_i$,
$|1-\prod u_i^{c_i}|\leq\sum |c_i||1-u_i|$.
Apply this to $u_i=z_{i+1}/z_i$ and use Cauchy--Schwarz and (2):

$$
|1-e(2t)|^2
\leq m^5\sum_{i<m}|z_{i+1}-z_i|^2
\leq4m^5\sum_{i\leq m}|z_i-\psi|^2. \tag{3}
$$

Each $a\in\mathcal C$ occurs in at most $m$ pairs $(b,i)$, because
$b=a-e_i$. Summing (3) over $\mathcal B$ therefore yields

$$
|\mathcal B|\,|1-e(2t)|^2
\leq4m^6 M(1-|\psi|^2). \tag{4}
$$

## Number of good bases

Without the upper bound $L$, the number of bases is
$M_0=\binom{h-3}{m-2}$ and

$$
\frac{M_0}{M}=\frac{(m-1)(h-m)}{(h-1)(h-2)}\geq\frac7{54}. \tag{5}
$$

Indeed $m-1\geq7m/8$, $h-m\geq3m/4$ and
$(h-1)(h-2)\leq(9m/4)^2$.
For a uniform composition of $h-2$ into $m-1$ positive parts,

$$
\Pr(b_i>L)=\frac{\binom{h-3-L}{m-2}}{\binom{h-3}{m-2}}
\leq\left(\frac{h-m-1}{h-3}\right)^L
\leq(3/5)^L. \tag{6}
$$

A binomial with an insufficient upper argument is zero. Otherwise the
ratio is a product of $L$ decreasing factors, which proves its first
bound. The last bound follows from $2h\leq5m-4$, valid in the stated
range. The union bound is at most
$m(3/5)^L=(18/25)^j<1/2$, since $j\geq3$. Consequently
$|\mathcal B|/M\geq7/108>1/16$. Inserting this into (4) proves

$$
1-|\psi_{m,h}(t)|^2\geq\frac{|1-e(2t)|^2}{64m^6}.
$$

## Modular application and controls

Set $Y_m=\sum_i3^{i-1}2^{-A_i}$ in $\mathbb Z/q\mathbb Z$, with
$q$ odd. Taking $t=-\eta 2^{-h}/q$, using an integer representative
of the inverse, gives

$$
1-\left|\mathbb E[e_q(-\eta Y_m)\mid A_m=h]\right|^2
\geq\frac{|1-e_q(-\eta2^{-(h-1)})|^2}{64m^6}. \tag{7}
$$

Here $e_q(x)=e(x/q)$. No power of three reduces the observed conductor.
The full fiber is essential; the chains in (2) need not preserve a word's
multiset. Tree-orbit averaging cannot be substituted into (4).

Negating $Y_m$ conjugates every character and preserves the inequality.
Replacing 3 by 5 also preserves the proof: choose the nearest class
modulo five in (1), divide the residual by five, and use
$|c_i|\leq2^{L-1}+5/2\leq2^L$ for $L\geq3$. Here $L\geq6$.
These controls show the local observation does not distinguish the
individual positive-integer convergence problem. The global estimate
needed for that research route remains unproved.
