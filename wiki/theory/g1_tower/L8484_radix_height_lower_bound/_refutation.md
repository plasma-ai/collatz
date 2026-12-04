---
name: theory/g1_tower/L8484_radix_height_lower_bound/_refutation
desc: A height-proportional radix-length bound fails on unrestricted integral banks.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# theory/g1_tower/L8484_radix_height_lower_bound/_refutation

***

For any fixed $h\ge1$, set $b=2^h$, $a=q^h$ and
$$
C_h=qb-1,\qquad L=bu,\qquad
n_L=\frac{q^L+C_h}{b},\qquad u\ge1.
$$
This works for $q=3$ and also for natural $q=5$.

Euler's congruence $q^{2^h}\equiv1\pmod{2^{h+1}}$ shows that
$n_L=q+(q^L-1)/b$ is an odd integer. Reduction of
$bn_L=q^L+C_h$ modulo $q$ shows that $n_L$ is prime to $q$.
Also $0<C_h<2q^h$, $C_h$ is an odd unit modulo $q$, and $L\ge h$.
Therefore $C_h$ is exactly the selected odd representative of $bn_L$
modulo $q^h$. Removing the full valuation gives
$$
R_h(n_L)=\frac{bn_L-C_h}{q^L}=1.
$$
For all sufficiently large $u$, the bank is above the stopping
threshold, so exactly one update is performed. Meanwhile
$\log_2 n_L\longrightarrow\infty$, contradicting the proposed
positive height-proportional lower bound.

## Scope of the refutation

These banks are unrestricted positive integral inputs. They are not
asserted to equal the special closing banks
$(2^K-c_{\rm end})/q^{d_{\rm end}}$ of L8483. A lower bound exploiting
that power-of-two restriction remains open. Positivity, natural
coprimality and contraction alone do not provide it.

The explicit family also works in the natural-five positive domain.
The negative control's different stopping map and its compression
criterion are given in the proof of L8483; no sign separation is
deduced from this refutation.
