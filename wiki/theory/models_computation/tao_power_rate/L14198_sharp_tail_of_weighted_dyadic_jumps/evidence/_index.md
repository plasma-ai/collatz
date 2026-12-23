---
name: theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/evidence
desc: |
  Exhaust all words through length 16 and every cut to check
  the residue, uniqueness across targets and probability of
  a suffix near an integer.
tags: []
sources: []
created: 2026-12-22T23:02:54Z
updated: 2026-12-22T23:06:51Z
---

# theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/evidence

[[theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/_index|..]]

[[theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/evidence/main.py --quick
~~~

Both modes use exact integers in the repository environment
and need no data files. Allow a few seconds.

For the [[theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/_proof|suffix argument]],
generate every word by appending bits. Store the numerator
$P(w)=2^dU_d$ and the probability times $4^d$. Check that
the weight and the residue modulo $2^d$ distinguish all
words of the same length, including the empty word at zero.

At each cut of every nonempty word, check the concatenation
identity. For a suffix of length $j$, test the greatest
integer $x$ strictly below $U_d$. Keep $x\ge1$ with
$U_d-x\le2^{-j}$, including even targets. Check the positive
remainder and the residue predicted by the prefix and suffix
count. No two hits at the same cut and length may share that
prefix and count, even if the targets differ. For each hit
check the suffix weight $3^{j-a}/4^j$ with $a$ ones.
For example $1110$ has offset $19/16$. Given prefix $11$,
the suffix $10$ has probability $3/16$.

Full mode uses 131,071 words through length 16 and 2,097,152
cuts of nonempty words. Quick mode uses 2,047 words through
length 10 and 20,480 such cuts. These finite checks do not
establish the tail bounds or the stopping time estimate.
