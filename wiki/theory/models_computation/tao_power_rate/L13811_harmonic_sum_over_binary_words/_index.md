---
name: theory/models_computation/tao_power_rate/L13811_harmonic_sum_over_binary_words
desc: |
  A harmonic sum over all binary words measures truncated
  entry times. Full convergence is equivalent to matching
  the uniform main term on one sequence of scales.
tags: []
sources: []
id: L13811
statement: |
  For an integer S>=1 put n=128S. For each binary word of
  length n with j ones at zero-based positions b_1<...<b_j,
  let P=sum_i 3^(j-i) 2^b_i and t=3^(-S)(2^n-P) mod 2^(n+1),
  using the modular inverse and the least nonnegative residue.
  Let H_S sum 1/t over the words with 2^(n-2S)<=t<2^n.
  Put E_S=H_S-S ln 2. For T(2x)=x, T(2x+1)=3x+2, let tau(z)
  be the first time z reaches {1,2}, allowing zero and infinity.
  Then E_S is bounded below and 1+max(E_S,0) is comparable to
  1+sum_(z>=1) min(tau(z),S)/z^2 with absolute constants.
  All positive integers reach one exactly when liminf H_S/S<=ln 2.
  [map: shortcut]
status: proved
tier: 0
depends_on: [L13786]
created: 2026-12-12T23:06:34Z
updated: 2026-12-12T23:08:59Z
---

# theory/models_computation/tao_power_rate/L13811_harmonic_sum_over_binary_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13811_harmonic_sum_over_binary_words/_proof|_proof]]: Project a random series onto a circle. A telescoping
identity counts all times through a specified odd
return. Integration over the width gives the harmonic
weight and truncation gives the finite word sum.

***

**The main term for uniform residues is a lower bound up to
a constant. Any positive integer missing one would increase
the leading coefficient.**

## Statement

Take an integer $S\ge1$ and put $n=128S$. For each binary
word $w$ of length $n$ with ones at zero-based positions
$b_1<\cdots<b_j$, form the integers
$$
 P_w=\sum_{i=1}^j3^{j-i}2^{b_i},\qquad
 t_w=3^{-S}(2^n-P_w)\bmod 2^{n+1}.
$$
Take the empty sum to be zero. Use the modular inverse
and the least nonnegative residue. Put
$$
 H_S=\sum_{w:\ 2^{n-2S}\le t_w<2^n}\frac1{t_w},
                 \qquad E_S=H_S-S\ln 2 .
$$
There is no restriction on $j$. Repeated residues count
with their full multiplicity.

Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ and let $\tau(z)$
be the first time the positive integer $z$ reaches $\{1,2\}$,
allowing zero and infinity. With absolute constants,
$$
 E_S\ge-O(1),\qquad 1+(E_S)_+\asymp
        1+\sum_{z\ge1}\frac{\min(\tau(z),S)}{z^2}.               \tag{1}
$$
Here $x_+=\max(x,0)$. Consequently
$$
 \begin{aligned}
 &\text{all positive integers reach one}
       &&\Longrightarrow H_S/S\longrightarrow\ln2,\\
 &\text{some positive integer misses one}
       &&\Longrightarrow\liminf_S H_S/S>\ln2 .
 \end{aligned}                                                 \tag{2}
$$
Also $E_S$ is bounded above along some unbounded sequence
exactly when $\sum_z\tau(z)/z^2$ is finite.

## The uniform comparison

If each of the $2^n$ words were assigned a uniform residue
modulo $2^{n+1}$, the expected sum would be
$$
            \frac12\sum_{2^{n-2S}\le t<2^n}\frac1t
                     = S\ln2+O(2^{2S-n}).
$$
The proof makes no uniformity assumption. The difference
from this main term measures the mean shortfall of the
time of the $S$th odd return from $2S$ under a fixed law
on odd starts.

[[theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_index|L13787]]
tests individual ternary classes with a different real cutoff.
[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_index|L13810]]
tests entry times using parity at one time. The comparison
here covers the ledger, theory, research and library on
word residues, harmonic weights and entry times.

## Standing

Proved, tier 0, recorded by Plasma AI. The proof uses the
stationary density, its uniform approximation and its values
on odd integers from
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
The matching upper estimate in (2) remains open.

## How to verify

Check the change of denominator under each affine branch,
then the range of times obtained on summing over depths.
Keep the shift at the last odd return. Check the ends of
the harmonic interval when replacing the stationary series
by a finite word.

## Roadmap

- [x] Compare the harmonic sum with truncated entry times.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove the upper bound along one sequence of scales.
