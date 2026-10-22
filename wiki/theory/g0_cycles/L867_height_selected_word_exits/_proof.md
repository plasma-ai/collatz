---
name: theory/g0_cycles/L867_height_selected_word_exits/_proof
desc: Bounds for binary-height selected words, an all-anchor positive zero exclusion using L328 and a finite descent reduction, and the resulting one-or-two-copy exit bound.
tags: []
sources: []
created: 2026-10-21T06:49:28Z
updated: 2026-10-21T06:49:28Z
---

# theory/g0_cycles/L867_height_selected_word_exits/_proof

[[theory/g0_cycles/L867_height_selected_word_exits/_index|..]]

***

This proves [[theory/g0_cycles/L867_height_selected_word_exits/_index|L867]]
at author standing. Let $T(u)=(3u+1)/2$ on odd integers and $T(u)=u/2$
on even integers. Write $h(u)=\lfloor\log_2u\rfloor+1$ for positive $u$.

## Selection and size

Fix positive odd $x$, put $H=h(x)$, and let $w$ stop at the first complete
raw-run boundary at time $a\geq H$. Denote the preceding boundary by
$s<H$, the last climb length by $k$, its starting value by $z$, and its
even descent length by $e$. Thus $a=s+k+e$. Positive odd climbs are finite:
an odd step multiplies $u+1$ by $3/2$, so their exact length is
$\nu_2(u+1)$. Positive even descents are finite as well.

For every positive $u$, $T(u)+1\leq(3/2)(u+1)$. Since $x+1\leq2^H$,

$$
z+1\leq(3/2)^s2^H,\qquad
k=\nu_2(z+1)\leq H+s\log_2(3/2)\leq H+3s/5.
$$

The last weak bound uses $3^5<2^8$. Put $t=s+k$. Then
$t\leq H+8s/5<13H/5$, so the total odd count obeys $K\leq t<13H/5$.
The final peak $v=T^t(x)$ satisfies $v<(3/2)^t2^H$. Therefore

$$
e=\nu_2(v)\leq\log_2v<H+3t/5,\qquad
a=t+e<H+8t/5<129H/25.
$$

Each of the $m-1$ raw runs before time $s$ has at least two steps.
Thus $2(m-1)\leq s<H$, giving $m\leq\lceil H/2\rceil$.
In particular, $x<2^H\leq2^a$.

## A selected-word period has few odd steps relative to its minimum

Suppose now that $x\geq3$ and $N_w(x)=0$. By
[[theory/g0_cycles/L865_exact_repeated_word_exits/_index|L865]], the word
is an actual period at $x$. Let $n$ be its global minimum. It is odd and
at least 3: even inputs decrease, and a period containing 1 lies in the
actual cycle $1,2$, whose only odd member is 1.

The minimum occurs at a raw-run boundary. Choose an occurrence between
the initial boundary and time $s$, inclusive; if $n=x$, use the initial
boundary. This choice is possible because each raw run rises and then
falls, with its minimum at one of its endpoints. Let $Q$ count the odd
steps from $x$ to that occurrence of $n$, and $P$ the odd steps from $n$
to the last climb entrance $z$. Then

$$
K=P+Q+k,\qquad P,Q\geq0,\qquad P+Q\leq s.
$$

Let $E_Q$ and $E_P$ count the even steps on the respective paths from
$x$ to $n$ and from $n$ to $z$, and put $E=E_Q+E_P+e$. Thus
$s=P+Q+E_P+E_Q$ and $a=K+E$. Set $h=h(n)$. The exact comparisons
$3^5<2^8$ and $3^{12}>2^{19}$ give

$$
\frac7{12}<\log_2(3/2)<\frac35.
$$

Odd steps multiply $u+1$ by $3/2$. At an even step, all inputs satisfy
$u\geq n\geq3$, so

$$
\frac{T(u)+1}{u+1}=\frac{u+2}{2u+2}
\leq\frac58<2^{-2/3};
$$

the last comparison is $4\cdot5^3<8^3$. Applying these bounds along
the paths from $n$ to $z$ and from $n$ through $z$ to the terminal $x$,

$$
k\leq\log_2(z+1)\leq h+\frac35P-\frac23E_P,
$$

$$
s<\log_2(x+1)
\leq h+\frac35(P+k)-\frac23(E_P+e).
$$

Here $s<H$ implies $s\leq H-1\leq\log_2x<\log_2(x+1)$;
no minimum assumption on the anchor $x$ was made. Substituting the first
bound into the second gives

$$
\frac P{25}+Q+\frac{31}{15}E_P+E_Q+\frac23e<\frac85h,
\qquad
\frac P{25}+Q+\frac23E<\frac85h.
$$

Multiplication of the positive cycle step ratios gives $2^a>3^K$,
so $E>K\log_2(3/2)>7K/12$. Also
$K=P+Q+k\leq h+8P/5+Q$. Combining these inequalities,

$$
\frac{K-h-Q}{40}+Q+\frac7{18}K<\frac85h,
\qquad
149K+351Q<585h.
$$

Since $Q\geq0$, this proves $K<(585/149)h<4h$.

This applies to the selected word even if it traverses a primitive cycle
more than once.

## Reduce the minimum to a finite interval

Let $u_1,\ldots,u_K$ be the odd inputs in that period, counted with
multiplicity. Multiplying the actual step ratios gives

$$
\Lambda=a\ln2-K\ln3
=\sum_{j=1}^K\ln\left(1+\frac1{3u_j}\right),
\qquad 0<\Lambda<\frac K{3n}.
$$

Use the exact interface of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] at
$(p,q)=(a,K)$:
$|\log_2 3-a/K|>1/(360K^{143/10})$.
Because $\Lambda>0$ and $\ln2>1/2$, this yields

$$
\Lambda>\frac1{720K^{133/10}},\qquad
n<240K^{143/10}.
$$

L328 is consumed with its qualified derivation-from-Rhin standing; this
argument does not reconstruct Rhin's transcendence theorem.
Combining $2^{h-1}\leq n$ with $K<4h$ gives

$$
2^{h-1}<240(4h)^{143/10}.
$$

The following two exact integer comparisons rule out every $h\geq140$:

$$
2^{1390}>240^{10}560^{143},\qquad
141^{15}<2\cdot140^{15}.
$$

The first settles $h=140$ after taking positive tenth powers. The second
shows that $2^{h-1}/h^{143/10}$ increases for all integers $h\geq140$,
since $(1+1/h)^{143/10}<(141/140)^{15}<2$. Thus $h<140$ and $K<560$.

For each such $K$ put $p_K=3^K$, let $a_K=h(p_K)$, and set $q_K=2^{a_K}$.
This is the smallest power of 2 greater than $p_K$. For the actual
$q=2^a>p_K$, the elementary inequality $\ln t>1-1/t$ for $t>1$ gives

$$
n<\frac{Kq}{3(q-p_K)}
\leq\frac{Kq_K}{3(q_K-p_K)}.
$$

The [exact evidence](evidence/main.py) checks

$$
Kq_K<300000(q_K-p_K)
\qquad(1\leq K<560).
$$

Hence $n<100000$. The same program iterates $T$ literally from every
odd $3\leq n<100000$ until a value strictly below $n$ is reached.
Every one of the 49999 starts descends; the longest required path has
135 steps. A step cap is only a failing guard: reaching it raises an
error and proves nothing. These finite checks, after the proved
reduction, exclude the hypothetical global minimum. Therefore
$N_w(x)\ne0$ for every positive odd $x\geq3$.

## Bound the number of copies

Write $q=2^a$, $p=3^K$, and $N=(p-q)x+c$. L865 gives
$|N|<3^a(x+1)\leq6^a$. Three actual copies with odd endpoint would
require $\nu_2(N)\geq3a+1$, and thus
$|N|\geq2^{3a+1}>6^a$, a contradiction. At least the first copy is
actual by construction, so the maximal number is one or two.

If $p<q$, then $(q-p)x<q^2$ because $x<q$. The all-odd formal word
maximizes the affine constant at fixed length, so
$0<c\leq3^a-2^a<q^2$. Therefore
$|N|=|c-(q-p)x|<q^2$. Two actual copies with odd endpoint would instead
require $|N|\geq2q^2$. Thus a contracting selected word occurs exactly
once from its anchor.

The proof pays for copies of this chosen word only. Reselecting at its
exit changes the coordinate, and no decrease for that change is asserted.
