---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/scope_limits
title: "Finite tests and limits of the acquisition argument"
desc: "Equivalence, running density, exact recoding witnesses and native controls distinguish finite success from a full unchanged-source supplier."
tags: []
sources: []
created: 2026-10-29T15:10:00Z
updated: 2026-10-29T15:10:00Z
---

# Finite tests and limits of the acquisition argument

***

Use positive shortcut $T$, $d(x)=v_2(x+1)$ and
$D(x)=\sup_{h\ge0}(3d(T^h(x))-2h)$. All finite values below are computed
over the complete future using the justified finite cutoff or an exact
known tail. None provides an ordinary infinite divergent input.

## Complete finite envelope certificates

For every positive integer $z$,
$$T^h(z)+1\le(3/2)^h(z+1).$$
Put $b=\operatorname{bitlength}(z+1)$. Then
$$3d(T^h(z))-2h\le3\log_2(z+1)+h\log_2(27/32).$$
At $h=13b$ this is negative because $3^{39}<2^{62}$, and it decreases
for larger $h$. The value at $h=0$ is nonnegative. Thus the finite
maximum through $13b$ is the FULL envelope, with no convergence
assumption. This is also the finite certificate supplied by
[[theory/g2_divergence/L9336_sparse_source_bank/_index|the sparse-bank consumer]].
Terminal powers of two alternatively give exact complete tails directly.

## Equivalence is not an impossibility theorem

For any property $P$ constant on positive grand orbits, the following are
equivalent: no positive integer has $P$; every $P$ grand-orbit minimum
has a smaller grand-orbit member; if $P$ is nonempty, its least original
has a smaller grand-orbit member. The first implication is vacuous.
Conversely choose the least member of a $P$ grand orbit, or the least
$P$ original. Grand-orbit invariance supplies the contradiction.

Applied to divergent H2, this shows that minimum-conditioned acquisition
is L528-equivalent. It does not prohibit proving that equivalent
statement, using global leastness elsewhere in a supplier, or making a
different smaller-output construction. It also does not reduce every
source-dependent rule to a uniform finite-height rule.

## A running density restriction is redundant

If $x_i\ge n$ through clock $t$, each odd step has ratio at most
$(3+1/n)/2$ and each even step ratio $1/2$. Thus
$$1\le x_t/n\le (3+1/n)^{O_t}/2^t.$$
The exact inequalities
$$619^{63}\le2^{100}206^{63},\qquad616^{63}>2^{100}205^{63}$$
give $O_t/t\ge63/100$ for every such clock when $n\ge206$.
The [[theory/g2_divergence/L11813_least_ancestor_clean_rises/_index|all-height clean-rise family]]
therefore also defeats fixed-height forcing augmented by this redundant
running floor. Its originals tend to infinity: otherwise one fixed
convergent original would visit unbounded terminal powers of two, which
its finite orbit to the cycle cannot do.

The stronger exact condition $3^{O_t}\ge2^t$ at every pre-descent clock
passes both ordinary fixtures $77671,94959$. Their minimum running
densities are respectively $33/52,19/30$; complete smaller-source unions
have 123330 and 150999 vertices. Their first joins are their first
descents, at 105 and 91. Each has respectively 37 and 27 full-pd clocks
of depth at most two after binary identification and before descent.
The [[theory/g2_divergence/L11816_postidentification_clean_checkpoints/_index|retained clean-checkpoint claim]]
supplies the related exact budget counterexample. These two tests do
not prove an all-height obstruction to the stronger density floor.

## Output envelopes cannot be replaced by sampled depths

For $n_k=2^{k+6}-63$, $m_k=(n_k-1)/2=32(2^k-1)$, the output after five
even steps has depth $k$. At $k=5,6,10,20,40,80,160$, exact full
envelopes are $D(n_k)=3$ and $D(m_k)=3k-10$. This finite table refutes
the additive-three bound but does not prove an all-$k$ source envelope.
L11817 supplies different families with all-parameter proofs.

Choosing between offsets one and five does not repair the additive-three
bound. At $n=43687$ the outputs $21843,21841$ have full envelopes 28,23,
while $D(n)=9$. The first forward descent is at 21, beyond bitlength 16.
No theorem excluding every finite-valued bound for the minimum of these
two output envelopes is claimed.

## Finite ordinary recoding witnesses

For the offset-one language let the code list the initial all-odd lengths.
For offset five let it list the number of $110$ blocks preceding each
mixed block. All rows use one unchanged original, a strictly smaller
integer output, and literal input/output words, with no forward descent
through the displayed prefix. Exact words and return values are retained
as inputs in `evidence/assets/fixtures.json`.

| offset | code | n | m | clocks | actual full output envelopes |
|---:|---|---:|---:|---|---|
| 1 | 12 | 26812415 | 13406207 | 24 | 3 |
| 1 | 13 | 17874943 | 8937471 | 25 | 3 |
| 1 | 12,13 | 893503481126911 | 446751740563455 | 24,49 | 39,6 |
| 1 | 13,12 | 185459524288511 | 92729762144255 | 25,49 | 36,0 |
| 5 | 5 | 101449723 | 50724859 | 26 | 9 |
| 5 | 6 | 90177531 | 45088763 | 29 | 9 |
| 5 | 5,6 | 22290340812423163 | 11145170406211579 | 26,55 | 6,10 |
| 5 | 6,5 | 41721771965022203 | 20860885982511099 | 29,55 | 6,6 |

The value ten at the third offset-five fixture's last return exceeds
the full-language bound nine. A successful finite prefix cannot supply
that bound. The later actual tape leaves the required infinite language.

## The finite return dictionary and native bookkeeping

For center $c$ and equal-length words with equal odd count, test
$2C(v)=C(u)+c(3^A-2^L)$. Complete carry dictionaries through length 16
find the first different-word return at length 12 for $c=1$, and at
length 11 for $c=5$ and $c=17$. The last center first gives
$u=11111001010,v=11101111000$. This extra palette component is only
a finite first test, not an acquisition theorem.

The native inverse guard is $2y=c\pmod q$ with predecessor
$(2y-c)/q$. Complete signed-three minima 5 and 17 and positive-five
grand minimum 5 retain that guard. Positive five's cycle minimum is
13, which is distinct from its grand minimum because $5\to13$.

For the formal odd branch the commutator of $f(x)=(x-1)/2$ is
$(c-q+2)/4$. It vanishes for positive three. Signed three has the
different commuting half map $(x+1)/2$; positive five's native odd
half map $(3x-1)/6$ is never integral. These algebraic facts alone
are not an exclusion theorem for either control. Original price,
literal output, whole future and source coverage remain separate.
