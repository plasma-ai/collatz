---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/relaxed_scope
desc: "Relaxed ternary tightness does not exclude fixed positive sources at bounded physical height; local covers and the coherent source window retain their exact scope."
tags: []
sources: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:50:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/relaxed_scope

***

## The relaxed theorem and its missing height hypothesis

[[theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/_index|L6024]]
proves that an independent all-ones binary backbone and a
positive-measure set of ternary coordinates have no guarded strict
gain, even without a real positivity restriction on candidate heads.
For each fixed candidate word, its full guard is a ternary cylinder;
adding a real source coordinate makes positivity an affine strict
inequality. A collection of unbounded candidate words is a countable
union of such conditions, not necessarily a finite union.

The actual positive representative of an all-ones prefix of length
`t>=1` and its endpoint are

\[
 r_t=2^t-1,\qquad q_t=3^t-1,\qquad
 \frac{2^t q_t}{3^t}=2^t-(2/3)^t.
\]

This physical height diverges. An independently assigned real
coordinate with formal completion `lambda+1` does not alter that
positive representative or its physical height. The tight points
constructed by L6024 do not satisfy a fixed bound on the latter.

More generally, the canonical residues of compatible binary words
satisfy `r_(t+1)=r_t` or `r_t+2^t` and are nondecreasing, using
residues in `[0,2^t)`. Positive physical height is at least the
least positive representative. If those heights are bounded by
`L` at arbitrarily large compatible depths, then after `2^t>L`
no residue can jump. The zero residue, represented positively by
`2^t`, is also excluded at those depths. The residues stabilize
to one positive integer, whose actual parity prefixes are the
given words. Its ternary coordinate must additionally be that
same integer to satisfy full joint coherence. An independent
ternary choice is not supplied by the height argument.

Thus every noninteger binary limit, periodic or aperiodic,
eventually leaves each such bounded positive-height class.
Proving relaxed tightness for a different noninteger binary word
would not repair this domain mismatch.

For a concrete test, the actual first 58 steps of `27` have
physical height below 32. Forcing the next bit to be odd gives
canonical residue `27+2^58=288230376151711771`, with height
greater than `2^58`. That branch is excluded at height 32.
The actual next bit is even; the first gain occurs at time
59, with endpoint `23=T(15)`, as the full-source certificate in
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008]]
establishes. Source `31`, by contrast, already has an incoming
gain from `27` at its time zero. One cannot replace a fixed
original source by an independently chosen word extension.

## Locality alone does not forbid an integer cover

The open set of binary words containing at least one zero is
a union of finite cylinders. It contains the parity sequence
of every positive integer, but misses the all-ones sequence.
This is a counterexample to a topological inference, not a
claim that its cylinders are gain certificates. An open union
can cover all integer points without containing their noninteger
limit points.

There is also a conditional gain illustration. If no positive
orbit diverges, each is eventually periodic. A positive plus-map
cycle has multiplier less than one, by its positive affine
carry. Thus some original prefix clock is less than one, and
the empty head is a local strict-gain certificate. Such cylinders
would cover all positive integers while still missing the
relaxed tight points. This conditional example assumes no
divergence and does not prove it.

Consequently L6024 excludes a universal gain assertion on its
relaxed domain. It does not exclude all local constructions,
arbitrary changed words, or a source-sensitive cover of the
bounded positive-integer domain.

## The finite coherent source window

Let `n_0` be the least divergent positive source, conditionally
on divergence. The finite-completion argument using L6000 gives
`L(n_0)<infinity`. Choose a source `n_*` of minimum completion
in its joining class, breaking ties by numerical source. The
candidate sources with completion at most `L(n_0)` are a finite
set of positive integers, so this minimum is attained and

\[
 n_0\leq n_*<L(n_*)\leq L(n_0).
\]

Any strict-gain source `y` into its orbit satisfies

\[
 \gamma y=L_t(n_*)-\frac{C_v}{2^M A_t}
           \leq L_t(n_*)\leq L(n_0),
 \qquad n_0\leq y<L(n_0).
\]

The carry inequality is non-strict: an empty or all-even head
has zero carry. A smaller tied source lies in `[n_0,n_*)`.
For `J_t=(x_t+1)/A_t`, an even input increases `J` by `1/A_t`
and an odd input leaves it unchanged. Since `A_t` tends to
infinity on a finite-completion divergent orbit,

\[
 L(n_0)-n_0=1+\sum_{t:\,x_t\text{ even}}\frac1{A_t}>1.
\]

A positive integer has at least one even input. The window is
finite, but this identity gives no small absolute bound on its
width and forces no member to join. The statement that a strict
gain must eventually occur is still the no-divergence input.

## Finite search and control-map boundaries

A prune based on recovery within a fixed number of future odd
steps does not certify all head lengths. The actual head from
`2^128-1` with word `1^128 0^9` reaches `(3^128-1)/2^9` and
has clock greater than one. After nine inverse evens, a
fifteen-odd recovery margin sees only `2^-9(3/2)^15<1` and
would discard that valid branch. A no-hit from such a search
does not prove an infinite tight extension.

Negation transports L6024's relaxed statement to `3x-1`.
It does not exclude that map's coherent cycle `5,7,10`, whose
multiplier is `9/8` and whose inverse-clock envelope is unbounded.
The stopped control still has `Z_4/H^2` tending to `1/36`.

For `5x+1`, the exact Haar flow has exponent one:
`5^-P clock(v)=2^-M`. At a boundary of relative clock `c<=1`
the gain probability is therefore at most `c`. The all-ones
center is `-1/3`; scaling the negative side tree by three gives
`U(m)=(5m-3)/2` at odd `m` and `m/2` at even `m`, rooted at two.
The boundary weight is `(5/4)2^(-e-i)`, with permitted `i` in
one residue class modulo four, or absent. The crude pointwise
bound is only `28/(15m)`, whose all-integer sum diverges.

Its entire first odd generation has `e=3+4j` and
`m=(2^(e+2)+3)/5`. The five initial weighted terms are
`1/6,1/768,1/3072,1/98304,0`; residues repeat with period five
and weights scale by `16^-5`. The exact total is `35296/209715`.
The [[theory/models_computation/pair_trace/L6024_relaxed_adelic_tightness/evidence/_index|L6024 evidence]]
checks this first generation only. A summable tail for the actual
tree remains unknown here. No multiplier-five tightness theorem
is claimed, and its stopped lower bound
`liminf Z_8/H^2>=1/9800` remains a required control.
