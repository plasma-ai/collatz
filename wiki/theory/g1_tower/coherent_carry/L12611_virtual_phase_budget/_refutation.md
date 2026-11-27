---
name: theory/g1_tower/coherent_carry/L12611_virtual_phase_budget/_refutation
desc: The exact 51-letter source prefix and globally evaluated terminal energy that exceed the proposed budget.
tags: []
sources: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T19:37:44Z
---

# theory/g1_tower/coherent_carry/L12611_virtual_phase_budget/_refutation

***

For $H=\operatorname{bitlength}(x+1)$, the virtual argument at phase $j$
has at most $H+2j$ bits. Thus
$V(3^j(x+1)-1)\le(H+2j)(H+2j+1)/2$.
After subtracting $16j^2$, this upper bound is negative and decreasing
for $j\ge H$. Phase zero is nonnegative, so testing $0\le j<H$
evaluates the infinite maximum exactly. The same quadratic bound gives
$0\le\Phi(x)\le H(H+1)$.

Take $M=103561<2^{17}$ and the complete 51-letter parity word

```text
101110111111111111111110101011111011011110000101001
```

Its odd count is 37 and its carry is $931972408610411125$. Exact forward
iteration gives

$$
x_{51}=20709116,\qquad
2^{51}x_{51}=3^{37}\,103561+931972408610411125,
$$

$$
D(51)=193,\qquad\Phi(M)=8,\qquad\Phi(x_{51})=73.
$$

Both maximizing phases are zero, but all phases below their proved
cutoffs are checked. Hence

$$
\Phi(x_{51})-\Phi(M)+D(51)-102=156>153=17\cdot18/2.
$$

The source is unchanged throughout; it reaches $131071$ at clock 6,
starting a depth-17 run. The failure occurs later and includes the
entire prefix. For this particular orbit the depth-only excess
$D(N)-2N$ has maximum 115 at clock 21, below 153. The counterexample
therefore does not settle the depth-only version.
