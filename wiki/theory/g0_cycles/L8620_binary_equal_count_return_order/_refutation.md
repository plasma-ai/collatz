---
name: theory/g0_cycles/L8620_binary_equal_count_return_order/_refutation
desc: "Native ordinary binary paths can reverse order despite equal contracting counts; an explicit repeatable carry family supplies the counterexamples."
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:00:00Z
---

# theory/g0_cycles/L8620_binary_equal_count_return_order/_refutation

***

For a word $e=(e_1,\ldots,e_k)$ define
$\rho(e)=\sum_{j=1}^k3^{k-j}2^{e_1+\cdots+e_{j-1}}$.
The affine endpoint is $(3^kx+\rho(e))/2^a$.

For $r\ge1$ take the concatenated words

```text
alpha_r = 222222222122121  2^r  11112112211
beta_r  = 121111221211221  2^r  22212222212
```

They have counts $k=26+r$, $a=41+2r$ and satisfy

$$\rho(\alpha_r)-\rho(\beta_r)=26\,3^k+22\,2^a.$$

One exact verification uses $Y=2^dX+L$ and the native row

$$d'=d+\alpha-\beta,\qquad
L'=\frac{3L+1-2^d}{2^\beta}.$$

The prefix takes $(d,L)=(0,26)$ to $(6,-63)$; a common exponent $2$
fixes this pair; the suffix takes it to $(0,-22)$. Each branch admits
an odd residue modulo eight. These three identities prove the displayed
numerator equality for every $r$. At $r=1$, the numerators are
$422910230560837$ and $31130649462599$; $2^{43}>3^{27}$, and increasing
$r$ multiplies $2^a/3^k$ by $4/3$.

The exact native cylinder for $\alpha_r$ is

$$x\equiv(2^a-\rho(\alpha_r))3^{-k}\pmod {2^{a+1}}.$$

Choose its positive representative and put $y=x+26$. The numerator
identity gives $F^k(x)-F^k(y)=22$. Both endpoints are odd, and the
backwards native-word calculation gives precisely the two displayed
words. Positive translations by $2^{a+1}$ make both inputs positive
without changing the gap or words. At $r=1$ the canonical representative
is $x=13659610284033$, with the endpoints stated on the claim card.
The executable evidence replays every individual native step at $r=1,2,3$.

The [[theory/g0_cycles/L8621_binary_sigma_exclusion/_index|equal-gap sigma refutation]]
also supplies contracting binary order reversals with the seven-count
residual. Thus neither equal gaps nor that residual alone repairs this
claim. The paired grammar remains an additional, unrefuted hypothesis.
