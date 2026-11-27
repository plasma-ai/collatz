---
name: theory/models_computation/L5827_reserve_boundary_window/_proof
desc: "A final-charge bound forces a shared cycle prefix, and finite endpoint enumeration computes every surviving boundary head."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T12:45:00Z
---

# theory/models_computation/L5827_reserve_boundary_window/_proof

***

Use the conventions of
[[theory/models_computation/L5824_negative_reserve_minima/_proof|the negative reserve theorem]].
Write $\delta=Y+3$, $\alpha_0=(8/9)^{\lfloor K/2\rfloor}$ and
$B=\alpha_0\delta-3=F_K(Y)$. The empty word ensures that F_L exists
as an attained nonnegative integer minimum. The
[[theory/models_computation/L5822_ranked_inverse_budget/_proof|ranked inverse query]]
decides any comparison with it, without a P-depth cutoff.

## Every improvement has a bounded-charge cut

In coordinates w=y+1, a word with a divisions has form alpha*w-D with
$0\leq D/\alpha\leq E_a=(1/3)(3/2)^a$. For a<=K+e and K>=e+3,

$$\frac{2+E_a}{\delta}\leq\frac2{3^K}
+\frac{(3/2)^e}{3\,2^K}\leq\frac2{27}+\frac1{24}
=\frac{25}{216}<\frac18.$$

An endpoint below B therefore requires
$\alpha<(8/7)\alpha_0$. Since $\alpha^2=2^s(8/9)^a$,

$$2^s<\frac{64}{49}(9/8)^{a-2\lfloor K/2\rfloor}
\leq\frac{64}{49}(9/8)^{e+\epsilon},$$

so its final charge s is at most s_e. It must use more than K divisions,
by the exact within-reserve minimum. Stop immediately after its K-th
division. At most e remaining divisions can lower charge by at most e;
P only increases it. Thus the charge at the cut is at most e+s_e, has
parity epsilon, and is at most S_e. Guards still transfer to the integer
shadow -3 through this cut.

The shadow word at the cut consists of initial UV pairs and a reduced
head. The head has at most H_e divisions, so every word improving B
starts with at least j=(K-H_e)/2 pairs when K>H_e. Its endpoint is
therefore retained after normalization to Z. The complete original cycle
giving B is retained as well. Discarded words cannot improve B, which proves

$$F_{K+e}(Y)=F_{H_e+e}(Z).$$

Actual integrality is preserved by every UV pair and every later literal
guard. The original comparison threshold is never replaced by Z.

## Finite complete computation of the window

For a reduced head of charge s<=S, the potential gives
$2\leq v\leq2(3/2)^S$. Enumerate its finitely many possible integer
endpoints. Each has at most one reduced head, because reversing it follows
the deterministic map

$$v\mapsto\begin{cases}3v/2&v\text{ even},\\
(3v-1)/4&v=3\pmod4,\\(v-1)/4&v=1\pmod4.\end{cases}$$

The accumulated inverse charges on these reverse moves are respectively
-1,+1,+4. Stop at 2 or 3; at 3 prepend the inverse U from 2. Reject a
state below 2 or a state at which, with accumulated charge c,

$$v_{\rm current}(3/2)^c>2(3/2)^S.$$

The rejection is necessary: a missing inverse prefix would imply
$v_{\rm current}\leq2(3/2)^{s_{\rm total}-c}$. The tested quantity is
nondecreasing on reverse traversal. Off the 2,3 cycle each reverse U/P
increases it by at least 15/14, unless it enters a state below 2, already
rejected. Every consecutive reverse V run is finite because the binary
valuation decreases. The procedure consequently terminates without any
assumption that all native negative trajectories converge.

For a direct bound, let h count P and U away from v=2 in a reduced head.
Then $(14/15)^h\geq(2/3)^S$. Since $(14/15)^6<2/3$, h<6S for S>=1.
There is at most one exceptional U from v=2, and s>=0 gives
$\#V\leq4\#P+\#U$. Thus a<=4h+2, proving H<=24S+2. At S=0
only the empty reduced head remains. The relevant parity class always
contains the empty head or the head U, respectively.

## Exact small windows and logical scope

For e=1,...,12 the computed pairs (even K, odd K) are

```text
(0,1), (2,1), (2,1), (2,1), (2,1), (2,3),
(4,3), (4,5), (10,11), (12,11), (12,11), (12,11).
```

The evidence reconstructs each full finite endpoint set and its attaining
head. It also compares full and compressed minima in 675 complete queries.
These tests do not supply the general cutoff; the preceding proof does.

Normalization decreases K until a bounded frontier remains. The literal
fallback then terminates by L5822. A forward move to a new meeting need not
decrease either quantity. Hence this is an exact inner grammar and not an
outer proof of universal capture.
