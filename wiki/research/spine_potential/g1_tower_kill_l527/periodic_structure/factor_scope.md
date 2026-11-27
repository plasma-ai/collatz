---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/factor_scope
desc: |
  All quotient parities, sharp formal cancellation counts, and complete finite clock tests without a residue-distribution inference.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/factor_scope

***

The exact-closure construction needs the complete integer denominator to
divide the numerator. Formal cancellation and local inverse products can
supply parts of that condition; neither gives a residue-distribution law.
This page records their exact scope and the false shortcuts they exclude.

## Inverse products with every quotient parity

Let $H_0=2^e$, $Y_j$ odd, $s_j\in\{-1,1\}$, and
$Y_jz_j=s_j+H_0w_j$ with $0<z_j<H_0$. Put $s=s_1s_2$ and
$L=s_2w_1+s_1w_2$. Expansion gives

$$Y_1Y_2z_1z_2-s=H_0(L+H_0w_1w_2).$$

Its valuation is exactly $2e$ if and only if
$L+H_0w_1w_2\equiv H_0\pmod{2H_0}$. Therefore both odd quotients require
$L\equiv0\pmod{2H_0}$; both even quotients require
$L\equiv H_0\pmod{2H_0}$; mixed parities give valuation $e$.
When the product inverts modulo $H_0^2$, it is the least positive inverse,
because $0<z_1z_2<H_0^2$. Uniqueness is not a prohibition on constructing
that inverse by a product.

Odd quotients are not necessary. The example $H_0=2$,
$(Y_1,s_1,z_1,w_1)=(3,-1,1,2)$ and
$(Y_2,s_2,z_2,w_2)=(7,-1,1,4)$ gives $v_2(21-1)=2$.
This is a local algebraic counterexample, not a native cycle. The evidence
checks all 5,400 inputs with $1\le e\le6$, odd $Y_1,Y_2$ from 3 to 31,
and all four sign choices.

For a clock-aware finite test, take $(q,s)=(3,1),(3,-1),(5,1)$,
$d\in\{1,2,3,4,8,16\}$, $h\in\{1,2\}$, $q^d>2^h$, and
$1\le u_1<u_2\le32$. Put $u=u_1+u_2$ and take the nearest signed
integer clock $N$ to $u\log_2(q^d)$, checking the product window exactly.
Retain only $N-hu=2e\ge4$. Both sign splittings and all parities are tested.

| system | clocks | signed inputs | exact odd-odd | exact even-even | exact and size $Z$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| native three | 1498 | 2996 | 0 | 0 | 0 |
| negative three | 1520 | 3040 | 4 | 5 | 0 |
| natural five | 1072 | 2144 | 8 | 6 | 0 |

No candidate in this domain reaches the full decoder. Four five-map products
pass $Z$ without the exact bit; they are not arithmetic admissions. These
finite outcomes do not establish noncomposition at other parameters. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|repunit
repair]] imposes one quotient and treats the remaining congruence structurally.

## Formal cancellation and its exact limitation

For equal-clock blocks with multipliers $X_0,Y_0$, collect their positive
numerators in an alphabet $D$. The numerator decoder is injective on blocks
with fixed length and total clock: subtract the leading odd power of $Q$;
the valuation of the residual determines the next letter, and recurse.
The last letter follows from the known clock. Thus each coefficient is one
block, rather than an unknown multiplicity of words.

[[theory/g1_tower/L10777_positive_alphabet_factor_count/_index|L10777 gives
the formal bound and its sharp equality cases]]: a monic degree-$k$ divisor
of $(x^G-1)/(x-1)$ leaves at most $|D|^{G-k}$ words. For $|D|\ge2$,
equality means the repetition factor. For $|D|=1$, every divisor attains
it; $G=4,P=x+1$ is the explicit exceptional fixture. Homogenization gives
the corresponding factor of the complete numerator, with no conclusion
about the remaining specialized integer divisor.

Nonperiodic formal cancellation occurs. At $Q=3$, the four blocks
$(1,3),(1,3),(3,1),(3,1)$ have numerators $(5,5,11,11)$ and
$C(x)=(1+x)(5+11x^2)$. The full word is nonperiodic; its numerator is
80525 and denominator 58975. The factor $X_0+Y_0=16+9=25$ cancels,
leaving $3221/2359$, which is rational and not integral. Thus cancellation
alone is not repetition, and neither cancellation nor positivity proves
integer closure.

## Six complete finite clock decisions

For a cycle with least bank $M$ at specified $(Q,s,t,N)$, multiplying
its edges gives the necessary bounds

$$(QM+1)^t\ge2^N M^t\quad(s=1),\qquad
(QM-1)^t\le2^N M^t\quad(s=-1).$$

Each predicate holds for an initial interval of positive $M$. Integer-power
binary search finds its exact last member. Starting at every odd natural-unit
$M$ in that interval, take exactly $t$ deterministic steps and reject a bank
below $M$, a below-floor valuation, or excess clock. Every cycle at the given
clock has a minimum representative in this list. Thus this is a complete
finite decision at those clocks, not a source cap assumed without proof.

| system | depth | period | clock | largest least bank | cycles |
| --- | ---: | ---: | ---: | ---: | ---: |
| native three | 3 | 5 | 24 | 1 | 0 |
| native three | 4 | 14 | 89 | 1 | 0 |
| negative three | 3 | 4 | 19 | 10 | 0 |
| negative three | 4 | 3 | 19 | 2 | 0 |
| natural five | 3 | 30 | 209 | 13 | 0 |
| natural five | 4 | 38 | 353 | 1 | 0 |

Five control clocks recover the native fixed point, the negative-three
$(1,2)$ cycle, the $9x-1$ fixed point, and all three standard five-map
cycles. For word counts below 20000, independent complete word enumeration
agrees with the minimum-bank procedure. No absence outside these clocks
follows.

## Counting is not an arithmetic exclusion

For a native cycle at floor $h$, the number of words at length $t$ and
clock $N$ is $W_h(t,N)=\binom{N-ht+t-1}{t-1}$ when $N\ge ht$.
At $d\ge16$, the integer product window gives $N/t<1.6d$: the bound
$(3^d+1)^5<2^{8d}$ follows already at 16 and its ratio decreases with $d$.
The standard binomial estimate, $t/(t-1)$ raised to $t-1$ being at most
Euler's number $\mathrm e$, yields

$$W_h(t,N)\le\mathrm e(4.35d)^{t-1}.$$

For $t=1$ this follows directly. For $t>1$ bound the binomial's upper
index by $N$ and use $1.6\mathrm e<4.35$.
The published separation in
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] and
$\exp(x)-1>x$ give

$$\Delta=2^N-3^{dt}>
\frac{3^{dt}\ln2}{360(dt)^{13.3}}.$$

These are counting and denominator inequalities only. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/arithmetic_selection|repetition
counterexamples]] show why a small ratio $W_h/\Delta$ is not cycle absence.
A primitive-word restriction still needs an independent theorem controlling
residual divisibility. A heuristic number of correlation bits is not a proved
lower bound on algebraic construction complexity.

An additional independent parity penalty is also unjustified. With odd tolls
and every letter at least one, exact closure already makes the rotated banks
odd and every valuation exact, by the rotation argument of
[[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762]]. The same
argument permits varying odd multipliers and tolls: modulo two each rotated
numerator and the closure denominator are odd, and the edge numerator equals
its assigned power of two times an odd next bank. Thus a further factor
$2^{-t}$ is not an exact price for parity. The native fixed point
$4\cdot1=3\cdot1+1$ is the smallest control. No numerical mean ceiling for
L3789 is inferred. Also $v_2(3^d-1)=v_2(d)+2$ holds only for even $d$;
for odd $d$ the value is one.

The formal count and local identities are proved at author standing. The
finite decisions have exactly their stated scope. An arithmetic selection
rule and the full positive-integer decoder remain open.
