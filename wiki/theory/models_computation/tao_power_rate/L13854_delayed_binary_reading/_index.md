---
name: theory/models_computation/tao_power_rate/L13854_delayed_binary_reading
desc: |
  Divide the shortcut numerator by an extra power
  of two modulo an odd integer. Even with a linear
  delay, the low bits of the least residue retain
  the full entropy allowed by their number and
  the bias of the word.
tags: []
sources: []
id: L13854
statement: |
  Assume the finite-place rational Subspace Theorem.
  Use binary logs and entropies. Fix 0<p<1 with
  a=p log 3>=1 and put h=H_2(p). Take a binary word W
  of length n at relative entropy o(n) from the product
  of bits of bias p. For its m ones in increasing
  positions t_i from zero put P=sum_i 2^(t_i) 3^(m-i)
  with i from 1 to m. Take positive integers M,v
  supported on a fixed finite set of odd primes with
  log(Mv)=O(n) and v prime to three. Allow positive
  odd E,F with log(EF)=o(n), integers u,L>=0 with
  u=O(n), and arbitrary integers b_m. All parameters
  are deterministic, with the shift indexed by m.
  Put Q=3^m M E, Z=[2^(-n-u) v F P+b_m]_Q using
  least residues and modular inversion. Then
  H([Z]_(2^L))=min(L,hn)+o(n).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13839]
created: 2026-12-13T23:53:44Z
updated: 2026-12-14T00:06:10Z
---

# theory/models_computation/tao_power_rate/L13854_delayed_binary_reading

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13854_delayed_binary_reading/_proof|_proof]]: Use uniform digits on selected blocks. For two
residues with equal low bits, compare their
difference with the span of the digit differences.
The binary cost of the delay cancels at infinity.

***

**The delay costs no entropy to leading order.**
Division takes place in the odd residue ring before
we choose the representative and read its low bits.

## Statement

Use binary logarithms and entropies. Write $[x]_q$
for the least nonnegative residue, using modular
inverses for denominators prime to $q$. Fix $0<p<1$
with $a=p\log 3\ge1$. Put $h=H_2(p)$, the entropy
of a bit with probability $p$ of one. Let $W$ be
a binary word of length $n$ with
$$
           D(\mathcal L(W)\Vert\operatorname{Bern}(p)^n)=o(n)
$$
in relative entropy. For its $m$ ones at zero-based
positions $t_1<\cdots<t_m$ put
$$
                  P=\sum_{i=1}^m 2^{t_i}3^{m-i}.
$$
For the shortcut $T(2x)=x$, $T(2x+1)=3x+2$,
if $W$ records the parities from $x$ through
$T^{n-1}x$, then $2^nT^nx=3^m x+P$.

Fix a finite set $\mathcal P$ of odd primes containing
three. Take positive integers $M,v$ supported on
$\mathcal P$ with $\log(Mv)=O(n)$ and $3\nmid v$.
Allow additional positive odd factors $E,F$ with
$\log(EF)=o(n)$, integers $u,L\ge0$ with $u=O(n)$
and an arbitrary integer $b_m$ for each count.
All choices are deterministic and may vary with $n$.
Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Then for
$$
       Q=3^m M E,\qquad Z=[2^{-n-u}v F P+b_m]_Q
$$
we have
$$
           \boxed{H([Z]_{2^L})=\min(L,hn)+o(n).}             \tag{1}
$$

## What it says

Take a uniform word with a prescribed count $m/n\to p$,
or retain any fraction $2^{-o(n)}$ of those words
and sample uniformly there. The product probability
of the retained set is $2^{-o(n)}$ by Stirling's
formula, and the uniform law there is the conditioned
product law. Thus (1) applies. In particular, for
$L\le hn+o(n)$ the entropy is $L-o(n)$.

One may read an integer $Y\equiv Z\bmod Q$ with
$0\le Y<CQ$ for a fixed $C$ instead. Given $m$,
the quotient determines the translation between the
two readings. Giving $m$ and the quotient costs
$O(\log(2n))$ bits. An odd multiplication and a
translation after taking the representative also
preserve (1) when specified by the count. Given $m$
they permute the low bits, so the entropies in either
direction differ by at most $H(m)\le\log(n+1)$.

## What it does not give

For growing $L$ the entropy estimate alone does
not ensure that a prescribed string occurs.
The word law must satisfy the relative entropy
hypothesis even when it comes from conditioning.

## Comparison

[[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840]]
reads windows of an ordinary endpoint. Dropping
$u$ bits of that integer need not implement division
by $2^u$ modulo $Q$. Here a multiple of $Q$ is added
before the division to make the quotient integral.

## Standing

Proved, tier 0, recorded by Plasma AI. A working text
gave the estimate for uniform words of fixed count
with $a>1$, $L/n\to h$, $v=E=F=1$ and $b_m=0$.
An independent reader (Astra), distinct from the
writer and the author of this card, checked its
displacement bound. The proof here
derives (1) directly from differences of the active
digits. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_index|L13839 (2)]]
replaces block numerators in a lower bound for entropy.
The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
excludes collisions at fixed block count using
infinity, two and $\mathcal P$. Its library status
is claims checked.

## How to verify

Check the translation under reduction, then the
recovery of the digits on an exact tie. In a collision
of low bits, check the product on each rational
subspace according as the displacement belongs to
the span of the digit differences or lies outside it.

## Roadmap

- [x] Prove the entropy formula with linear delay.
- [ ] Independent adversarial verification for tier 1.
