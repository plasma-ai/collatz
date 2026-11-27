---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/block_normalization
desc: |
  Exact transfer limits, counterexamples to universal modular exclusions, complete block graphs and unit-specific rigidity leave global source-forced normalization open.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/block_normalization

***

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|fixed-seed sketch]]
starts from one positive ordinary unit-3 cycle of maximal mean. Its literal
rows plus fixed rows supply higher-mean balance, but a new cycle requires
the entire normalization conductor to divide its numerator. This remains
the missing implication. The results below decide specific block operations
and correct overbroad exclusion arguments; they do not prove the target.
All proofs and controls here are author-recorded.

For a positive exponent word $w$, write $X_w=2^{\sum w}$,
$Y_w=3^{|w|}$, $D_w=X_w-Y_w$, and

\[
 F_w(x)=\frac{Y_wx+qC_w}{X_w},\qquad
 C_{uv}=Y_vC_u+X_uC_v.
\]

Positive integral normalization is exactly $D_w\mid qC_w$ with
$q/D_w>0$. The quotient and all ordinary intermediate states are odd.

## What the conductor gcd does and does not control

For a source budget $(k,A)$ and altered budget $(tk+l,tA+e)$,

\[
 \gcd(2^A-3^k,2^{tA+e}-3^{tk+l})
 =\gcd(2^A-3^k,2^e-3^l).
\]

Reduce modulo the first conductor and cancel the invertible factor
$3^{tk}$. For $B$ inserted fixed rows, the right side becomes
$\gcd(D,4^B-3^B)$; at $B=1$ the conductors are coprime.
Its logarithmic size is less than $2B$. An integral output with minimum
at least $M$, source mean $\alpha$ and length $L=tk+B$ must satisfy

\[
 \frac BL\le\frac{\log_2(3+1/M)-\alpha}{2-\alpha}.
\]

These are divisor-size and mean bounds. They are not an information lower
bound on every possible proof. CRT independence of freely selected
residues does not imply independence of numerators constructed from one
word and one ordinary source. Coprime conductors therefore do not rule
out every source-conditioned congruence selector.

If $u$ is a complete ordinary period at $n$, a separate exact identity is

\[
 qC_{uv}=nD_{uv}+X_u(qC_v-nD_v).
\]

Thus integrality is equivalent to $D_{uv}\mid qC_v-nD_v$. If the
absolute perturbation is smaller than $|D_{uv}|$, it must be zero.
This excludes the bounded-perturbation class. Calling a construction a
CRT rewriting or a subclass of all arrangements does not exclude its
complement or prove that it lacks a structured zero.

## Offset maximality needs its mean and lattice hypotheses

An unrestricted maximal-mean offset cycle need not resist a fixed-row
insertion. At $q=115$ the source $23$, word $(3)$, has mean $3$:

\[
 3\cdot23+115=8\cdot23.
\]

Its padded word $(3,2)$ is the ordinary cycle $55,35$, of mean $5/2$.
The source really is maximal-mean: any cycle of mean at least $3$ has
minimum at most $115/(8-3)=23$. All twelve odd starts through $23$
enter the retained cycles, whose means are $27/13,43/26,17/9,3$.
Inserting a mean-two row decreases a mean above two.

The correct transfer statement restricts to positive $q$-integral cycles
with $\log_2 3<\alpha<2$. If this set is nonempty, its maximum is
attained: for any fixed $\alpha_0>\log_2 3$, cycles above that mean
have minimum at most $q/(2^{\alpha_0}-3)$, leaving finitely many
integer minima. A maximal member in the restricted set cannot have a
$q$-integral seeded arrangement, whose mean would increase within the
same interval.

Every additional premise must actually transfer. Normalizing $x=n/q$
changes the lattice from integers to $(1/q)\mathbb Z$. Unit convergence
bounds and integer-neighbor acceptance do not follow on that lattice.
In ordinary coordinates the fixed seed is $q$, and its prime support
must be included. [[theory/g0_cycles/unit_support/L7896_primitive_offset_support/_index|L7896 shows that scaling can hide that support cost]],
but maximality in a larger offset world does not follow from maximality
in a smaller one. These distinctions leave unit-specific arithmetic
constructions open; they do not imply that only an archimedean method
could succeed.

## Same-conductor exchanges can be nontrivial

Let $Q,S$ have the same length and exponent sum. Expanding concatenation
numerators gives

\[
 C_{PQRS}-C_{PSRQ}=-X_P(C_Q-C_S)D_{QR}.
\]

The two words have the same conductor $D$. If the first is $q$-integral,
the second is integral exactly when

\[
 \frac{D}{\gcd(D,q)}\mid(C_Q-C_S)D_{QR}.
\]

Moreover $\gcd(D,D_{QR})=\gcd(D_{QR},D_{PS})$, by reducing the
product budget modulo $D_{QR}$. A small product can force a trivial
exchange, but that magnitude condition is essential.

For an explicit nonrotation example take

\[
 P=(1,2,2),\ Q=(1,3,1),\ R=(2,2,1),\ S=(2,1,2),\quad q=1753.
\]

Here $D=517135=295\cdot1753$, $C_{PQRS}=3149125$ and
$C_{PSRQ}=3168005$. Their difference is $-32\cdot2\cdot295$.
The reduced conductor is $295>1$, yet both words are ordinary and not
rotations. Their states are

```text
(10675,16889,13105,10267,16277,6323,
 10361,8209,6595,10769,8515,13649)
(10739,16985,13177,10321,8179,13145,
 10297,8161,6559,10715,16949,6575)
```

The target contains $16949=17\cdot997$, and $17$ is absent from the
source. Both means are $5/3$. Thus the example corrects a universal
exchange exclusion but supplies neither a mean increase nor a fixed
support rank. The exact test covers 840 nontrivial exchanges among the
six length-three words of exponent sum five and finds 176 with reduced
conductor greater than one. This finite domain is not a classification
of all exchanges.

## Old-factor cancellation and repeated normalization

For $D>1$, choosing $B$ as the order of $4/3$ modulo $D$ makes
$D\mid4^B-3^B$, hence $D$ divides every altered conductor with budget
$(tk+B,tA+2B)$. Repetition makes $B/(tk+B)$ arbitrarily small. For
$(1,1,1,4)$, $D=47$ and $B=23$; at $t=10^8$ the fraction is
$23/400000023<5.6\cdot10^{-7}$. This is an overlap and sparsity
test, not a source satisfying every unit minimum/mean restriction.

For an ordinary source, its full-period affine map is the identity modulo
any divisor $M$ of $D$ with $M\mid qC$. If $M$ is coprime to six and
$3^B\equiv4^B\pmod M$, then $B$ fixed-row maps are also the identity
modulo $M$. Arbitrary shuffles of whole periods and those seed rows
cancel $M$ in both the new numerator and conductor. At offset $59$,
source $(1,2,2,2,2,1)$ and $M=5,B=4$, two such shuffles cancel $5$
but retain denominator $45077747$. Cancellation of the old factor is
not cancellation of the quotient conductor.

For a word repeated $h$ times,

\[
 C_{w^h}=C_w\frac{X^h-Y^h}{X-Y},\qquad D_{w^h}=X^h-Y^h.
\]

Its rational fixed point is unchanged. For the retained word
$(1,1,1,4)$ repeated $47^j$ times, the numerator and conductor have
47-adic valuations $j$ and $j+1$, respectively, leaving $65/47$.
The binomial expansion of $(Y+(X-Y))^{47}-Y^{47}$ shows the conductor
valuation increases by exactly one at each repetition by $47$; the
numerator follows from the quotient above. Thus arbitrarily strong
prescribed modular cancellation does not force ordinary normalization.
An affine map modulo an integer coprime to six belongs to a finite group
and has a power equal to the identity there; this also leaves its
unchanged rational fixed point nonintegral when it began nonintegral.

## The offset-47 control is complete at every seeded length

For a positive offset-$47$ cycle of mean at least $7/4$, its minimum
$n$ obeys $(3n+47)^4\ge128n^4$. The ratio $3+47/n$ decreases with
$n$, and the inequality holds at $129$ but fails at $130$. Every such
cycle therefore has an odd minimum at most $129$.

Exact paths from all 65 odd starts in this range enter eight cycles,
whose means are $7/4$, $2$, or $18/7$. There is no mean strictly
between $7/4$ and $2$. Every arrangement of $t\ge1$ copies of
$(1,1,1,4)$ and $B\ge1$ twos has mean in precisely that interval.
None normalizes integrally at offset $47$, at any length or ordering.
The separate 2600 distributions of $B=23$ into four gaps also fail
literally. This is a complete offset control, not a unit-cycle theorem.

## Finite graphs and the surviving global domain

[[theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/_index|L7897 decides every concatenation length for any specified finite equal-budget family]].
Its interval and residue enumeration use actual ordinary integer states.
For a seeded unit family, each block has at most one candidate input.
[[theory/g0_cycles/unit_support/L7898_unit_binary_block_rigidity/_index|L7898 reduces every binary unit family to repetition or alternation]],
with the two full conductor conditions for the alternating case.
[[theory/g0_cycles/unit_support/L7899_smooth_spread_rigidity/_index|L7899 excludes mixed unit concatenations confined to half the length and exponent budget]].
These statements permit an individually integral block and do not
exclude all global families.

Original source vertices do not force closure. Even if all arrangements
of $t$ copies of the source multiset and $B$ twos are allowed, the next
$tk+B$ actual exponents from source state $n_i$ consist of $t$ source
periods and the next $B$ original exponents. The state is eligible only
when those extra exponents are all two. Such edges traverse runs of twos;
a closed component would traverse a whole original period with only
twos, the trivial source. A successful seeded graph cycle must therefore
use new ordinary states outside the original cycle and its forward basin.

Three-block coupling is possible at an offset even with one augmented
multiset. Take

\[
 u=(1,2,2,1,2,2),\quad v=(2,1,2,1,2,2),\quad
 w=(1,2,2,2,1,2).
\]

Their numerators are $1357,1519,1549$. At $q=2617$ they form the
boundary cycle $13267,12913,13075$, although
$2617(1549-1357)<1024^2$. The underlying odd orbit has primitive
length nine; the length-18 word traverses it twice. This prevents an
extension of the binary conclusion to a ternary alphabet. At unit
offset, the same family has effective spread $32<1024$ and cannot mix.

There is a genuine ordinary-source version at $q=34021=13\cdot2617$.
Source word $(1,2,1,2,2)$ has states

\[
 (834823,1269245,960439,1457669,1101757).
\]

Each of $u,v,w$ uses its multiset plus one two. Their individual fixed
points are $782483/5$, $51677899/295$, $52698529/295$, all nonintegral,
but their concatenation has primitive cycle

\[
 (172471,275717,215293,169975,271973,212485,167869,134407,218621).
\]

The mean rises from $8/5$ to $5/3$. The offset was selected to clear
both normalizations, so this is not a unit-source construction, and the
source is not maximal-mean. The target introduces primes
$7,37,67,127,167,211,251,349,467,523,13267,16561,20921$
outside the source support even after including two, three and all offset
primes. The smaller fixed-anchor cut family has 51 candidate states and
no cycle. The successful example uses the larger rearrangement class.

Conversely, a global family can escape the spread restriction without
supplying closure. All 30 permutations of the multiset of $(1,1,1,4,1)$
plus one two have $(L,E)=(6,10)$, numerator extremes $697,5699$ and
$g=g_s=2$. The unit effective spread is $2501>1024$, but its graph
has zero candidate inputs. At offset $13$, where the source is ordinary,
the graph has four candidates and no cycle. This counterexample concerns
the inference from a wide spread to graph closure, not a hypothesis
asserting an unknown nontrivial unit source.

## Standing and next link

The remaining supplier must use the ordinary unit source to force either
an individually integral seeded word or a closed component on new states
in a global family outside the exact restrictions. Merely repeating
blocks, clearing the old conductor, exhibiting a wide spread, or counting
fewer words than the conductor does not supply it. No theorem here
excludes all primitive source-conditioned selectors.

The separate support-counting branch still needs a distinct-row excess
with its full rank and signature charges. The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/mixed_pell_balance|same-sign mixed-Pell system]]
still needs all literal junction equations, coefficient return and both
scalar characters. Fixed-row occupation does not replace endpoint matching.

All mathematical inputs and exact ordinary equations are rebuilt by
`wiki/theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/evidence/main.py`.
Its finite classifications have the minimum bounds stated above; its
bounded searches imply no universal selector or independent verification.
