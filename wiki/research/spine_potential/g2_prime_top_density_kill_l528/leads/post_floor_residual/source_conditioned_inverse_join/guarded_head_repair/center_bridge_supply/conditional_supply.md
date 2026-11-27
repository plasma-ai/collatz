---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/conditional_supply
desc: "The endpoint law conditioned on a literal parity word retains its planted ternary cylinder; summable ambient hazards do not exclude first supply."
tags: []
sources: []
created: 2026-10-27T09:30:02Z
updated: 2026-10-27T09:30:02Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/conditional_supply

***

Fix a length-$t$ word $w$, its canonical binary residue $r$, its odd
count $O$, and $a=F_w(r)$. Every positive realizer is $n=r+2^tq$ for
an appropriate integer $q$, and

\[
 x_t=a+3^Oq.
\]

Uniform $q$ modulo $3^d$ is uniform in the one endpoint cylinder
$a+3^O\mathbb Z_3$ at modulus $3^{O+d}$. If $\mu$ is ambient Haar
measure and $\mu_w$ is this normalized conditional measure, then

\[
 \mu_w(E)=3^O\mu(E\cap(a+3^O\mathbb Z_3)).
\]

Consequently [[theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/_index|L6010's ambient inverse-clock estimate]] implies, for every $\lambda>0$, only

\[
 \mu_w\{K\geq\lambda A_t\}
 \leq\min(1,3^O/(\lambda A_t)^2),
\]

not the unconditioned $(\lambda A_t)^{-2}$. Restricting further to
unit original sources retains two classes modulo three and adds a
normalization factor $3/2$ to that crude bound. The original head
itself supplies $K\geq A_t$ throughout the conditional cylinder.
This is a direct check against accidentally treating endpoints as
ambient Haar.

CRT makes extra *source* ternary digits uniform over complete periods.
It does not remove the planted endpoint conductor, and a finite
positive interval may contain no complete period. In particular it
provides no estimate at the one fixed integer being attacked.
Word-dependent gains are not confined to moduli exceeding the source:
for even $k\geq4$, every actual $1^k00$ cylinder has the unit donor
$1^{k-2}01$ from $m=3(n+1)/4-1$, with gain $4/3$, on arbitrarily
large positive lifts. This is compatible with CRT uniformity.

Even a valid summable sequence of event probabilities does not exclude
one forced first event: finitely many disjoint events can cover the
whole space. Summability constrains infinitely many occurrences, not
the existence of a first gain. No exclusion of source-specific
high-state supply follows from these upper bounds.

A finite-window contradiction using only unit noncontraction and
unit tightness through $W(n)$ must take $W(31)\geq56$: source 31 is
tight through time 55 and first gains at time 56. This refutes no
implication that also assumes finite completion, since 31 converges.
It also excludes neither a different window function nor a construction
using the actual source. Difficulty is not an impossibility theorem.

Several elementary facts help state the remaining scope accurately.
Finite completion on an infinite orbit forces $x_t,A_t\to\infty$:
a bounded orbit repeats, a positive cycle has clock less than one and
infinite completion, and $A_t=x_t/L_t\geq x_t/L$. Thus every fixed
low-clock set is finite. A local bridge of clock $G$ at splice $s$
pays only when $G>A_s$ (or at equality with a smaller source). This
bounds such splice positions; it bounds meeting times only with an
additional hypothesis such as the bounded-tail result of L6031.

Distinct positive sources $m,n<L$ cannot share arbitrarily long complete
parity prefixes: agreement through $h$ means $2^h\mid n-m$, hence
$2^h<L$. This applies to complete source parity vectors, not vectors
truncated at a chosen join. It does not supply a head meeting the
original orbit.

In the fixed binary cylinder the incoming source numerator is
$2^M a-C_v+2^M3^Oq$. For $P<O$, integrality and unit status are
word-determined. At $P=O$ the extra unit digit depends on the source
modulo 3. At $P=O+d$, integrality reads the source modulo $3^d$ and
unit status modulo $3^{d+1}$. Positivity still reads the real size.
These exact dependencies locate information; they do not force a good
residue at the chosen integer.

All deductions here are author-recorded. L6010 is consumed only for
its ambient upper bound. The retained finite test checks every word
of lengths one through seven and a complete 27-class source period.
It also replays the whole-cylinder counterexample at a very large lift.
