---
name: theory/g0_cycles/L8683_common_five_padding_chart/_refutation
desc: "No one positive localized affine chart separately decodes all five padding types zero through four."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:35:00Z
---

# theory/g0_cycles/L8683_common_five_padding_chart/_refutation

The target numerator necessarily has the form

$$N_a=A3^a+B2^a,\qquad A=81s,\quad B=258\alpha-256s.$$

Literal words at $a=0$ and $a=1$ determine

$$A=N_1-2N_0,\quad B=3N_0-N_1,\quad
s=A/81,\quad\alpha=(81B+256A)/(81\cdot258).$$

There are exactly $\binom73=35$ positive words of length four and
sum eight and $\binom84=70$ of length five and sum nine. Hence
there are only 2450 possible pairs. Enumerating all of them and
retaining $\alpha>0$ with denominator supported on two and three
leaves exactly 42 distinct charts. The resulting $s=A/81$ is
automatically localized. The complete exact greedy check finds no
chart whose $N_a$ is a literal numerator for every $a=0,1,2,3,4$.

The retained entry point regenerates the words, all candidate charts,
and every failed membership test; no cached empty list is used as
evidence. This is a complete finite refutation of the one-chart
assertion. It does not exclude longer composite returns, cyclic
division absorption, changes of cut, or charts joined by additional
state-dependent identities.

There are actual positive rational sources using all five padding
types. The [[research/g0_cycles/shared_integer_values/cyclic_return_decoders/decoder_limits|122-row
mixed source]] makes the next compatibility problem concrete; its
finite chart-catalogue failure is not an unrestricted affine obstruction.
