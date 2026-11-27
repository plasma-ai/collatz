---
name: theory/g2_divergence/L9405_binary_macro_ceiling_dictionary/_proof
title: "Binary macro paths are ordinary restricted ceiling paths — proof"
desc: "Literal branch composition, integrality and a convergent real tail give the normalized recurrence and its exact shadow."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# Binary macro paths are ordinary restricted ceiling paths — proof

***

The two seven-clock compositions are

$$
G_0(x)=\frac{243x+287}{128},\quad x\equiv91\pmod{128},
\qquad
G_1(x)=\frac{243x+251}{128},\quad x\equiv39\pmod{128}.
$$

Their literal guards follow by reading the seven parities, or by the
carry recursion $C_{we}=3^eC_w+e2^{|w|}$. Their outputs are respectively
$175$ and $76$ modulo $243$, hence $4$ modulo nine.
A subsequent macro starts at $3$ modulo four. Thus every block start
after the first on an infinite path is $31$ modulo $36$.

Write $x=36v-5$ and $Y=115v-9=(115x+251)/36$.
Substitution gives $128Y'=243Y+115\epsilon$.
The current literal guards, together with the next normalized start,
are exactly $Y\equiv0$ or $-1\pmod{128}$, with $\epsilon=0$ or $1$
respectively. In those cases this is $\lceil243Y/128\rceil$.
The coset $Y\equiv106\pmod{115}$ is preserved, because
$243\equiv128\equiv13\pmod{115}$ and $13$ is invertible.
Conversely this coset gives positive integer
$x=(36Y-251)/115\equiv31\pmod{36}$, and substitution back into
the guards supplies the literal macro. This proves the existence
equivalence. Dropping the first block matters; unnormalized finite
survival counts need not agree.

Each macro has multiplier $r>1$ and positive additive term.
Every within-macro prefix has multiplier at least one and
nonnegative additive term. Hence an infinite positive source diverges.
The odd runs, including junctions, have length two or three. Thus
$d\le3$ and $D\le9$; a length-three run in each block begins at a
pd clock with $D=3d=9$.

## Periodic digits cannot complete a positive ordinary source

Suppose a tail repeats a word of length $\ell$. Its block map is
$Y\mapsto(p^\ell Y+C_\ell)/q^\ell$, where
$0\le C_\ell\le p^\ell-q^\ell$.
Let $b=C_\ell/(p^\ell-q^\ell)\in[0,1]$.
Its denominator is odd, and repeated blocks give

$$
Y_{i+j\ell}+b=r^{j\ell}(Y_i+b).
$$

The left side is a two-adic integer for every $j$. The right side
therefore forces $v_2(Y_i+b)\ge j\ell v_2(q)$ for every $j$.
Hence $Y_i+b=0$, contradicting positivity. Both digits consequently
occur infinitely often on any hypothetical positive path.

## The real shadow and ordinary residues

Iteration gives a convergent positive limit
$C=Y_0+(R/p)\sum_{j\ge0}\epsilon_j(q/p)^j$.
Consequently

$$
\phi_i=C r^i-Y_i=\frac Rp
 \sum_{j\ge0}\epsilon_{i+j}(q/p)^j,\qquad 0<\phi_i<1.
$$

The current guard makes $M_i=(Y_i+\epsilon_i)/q$ integral.
Since $Y_{i+1}=pM_i-\epsilon_i$,

$$
qM_{i+1}-pM_i=\epsilon_{i+1}-\epsilon_i,\qquad
h_i=\frac{\phi_i-\epsilon_i}{q}.
$$

If $\epsilon_i=0$, then $0<\phi_i<q/p$, and if $\epsilon_i=1$,
then $R/p<\phi_i<1$. These give the strict bounds and signs for $h$.
Finally $13^{-1}\equiv62\pmod{115}$ and
$62\cdot106\equiv17\pmod{115}$ give
$M_i\equiv17+62\epsilon_i\pmod{115}$.

All these integer variables refer to one unchanged ordinary source.
The existence of arbitrary finite CRT lifts is not used to infer
any positive infinite path.
