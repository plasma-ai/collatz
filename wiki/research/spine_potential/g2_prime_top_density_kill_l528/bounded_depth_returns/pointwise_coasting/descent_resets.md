---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/descent_resets
title: "Unit tails and a descent-reset repair"
desc: "A ternary residue obstruction excludes one-halving returns on unit tails; allowing two halvings and an output descent yields one completely classified positive reset."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Unit tails and a descent-reset repair

***

The [repeated-word tests](repeated_word_bridges.md) leave arbitrary
long output advances open. These author arguments first remove the
output-word restriction from a specific residue obstruction, then test
a repair with a different input word and an explicit output valley.

## A one-halving return cannot occur on two ternary unit tails

For an odd prime $q$ and $c\in\{-1,1\}$, every actual state after
the first odd step of $T_{q,c}$ is nonzero modulo $q$. The odd step
gives $c/2$ modulo $q$; each subsequent even step preserves a nonzero
residue, and a subsequent odd step again gives $c/2$.

Suppose positive-three tails past their first odd steps are on the row
$y=x-1$. Both values are three-adic units, so $x\equiv2\pmod3$.
If the next input step is even, then $x/2\equiv1\pmod3$.
A return to the same row would need output value $x/2-1$, which is
zero modulo three. No future output time can have that value.

This excludes every output word and every output clock for that row
and input step, including nonexact advances and internal dips.
The restriction to two post-odd unit tails is essential. The signed
reflected row $y=x+1$ has the same obstruction: $x\equiv1\pmod3$
forces $x/2+1\equiv0\pmod3$. For positive five, two nonzero
residues differing by one leave several possible input residues, and
the target after one halving need not be zero modulo five.

The residue proof establishes the invariant. The evidence checks it on
300 fixed sources and 80 steps per source for each of the three maps,
covering 23704 post-odd states per map. The obstruction is ternary but
does not distinguish positive and negative three.

## The two-halving repair is classified completely

Use input `00`, starting at $x=4z$ and ending at $z$.
Output starts at $4z-1$, takes `11` to $9z-1$, then is allowed the
entire word $0^r(110)^p(10)^q$ to reach $z-1>0$.
This initial descent creates a genuine extra valley parameter.

[[theory/g2_divergence/L9339_descent_reset_classification/_index|L9339]]
proves that the only positive actual reset is
$(r,p,q,z)=(2,0,3,29)$. Divisibility of the expanding-block shadow
forces $8^p\mid u+5$, with $u=(9z-1)/2^r$.
The resulting exponentially small multiplier defect conflicts with
L328 unless $p\le99$; positivity then gives $r\le26$, $q\le61$.
The complete 167400-triple box has only three integer roots, of which
only $z=29$ is positive with positive output target.

The reset reaches $(29,28)$ from $(116,115)$ with input/output
clocks 2 and 10. The remaining words `100` and `001` merge at 11.
More generally these three-step words merge the row $y=x-1$ whenever
$x\equiv5\pmod8$, at $(3x+1)/8$; substituting $x=8k+5$ checks
every parity and both endpoints. The full output envelopes at 115
and 28 are 6 and 5. No intervening output state is omitted.

Both reset states have an explicit route to the component of 1,2.
Thus the whole classified family cannot be an unbounded divergent
supplier, independently of whether this single reset has a paid
prehistory. This is a proved failure of the particular repaired
construction, not a finite-search forecast about all bridges.

## Original payment and cousin controls

The endpoint pair $(116,115)$ is not itself the originally paid pair
needed by the main sketch. The entrance words
$1^d01000000011$ and $1^{d-1}00011101000$, for $1\le d\le96$,
give no positive integral half-source prehistory of that pair.
A separate complete backward census through depth 32 gives 59885
ancestors of 116 and 31322 ancestors of 115, with no pair $n=2m+1$
at any two clocks at most 32. The two clocks are independent in the
test. This is a finite negative result, not an assertion about infinite
backward trees; no asymptotic ancestor construction is proposed.

The cousin controls use boxes $0\le r,p,q\le64$ only.
For signed three, with row $y=x+1$ and the same word family, the
positive reset is $x=28,z=7$, with output word `11000` taking 29
to 8. It is the reflection of the negative $z=-7$ root in L9339.
For positive five use prefix `10`, expanding block `10`, and
contracting block `001`. The two positive legal resets in that box
start at $x=276$ and $x=20$. Their words are `100001001` and
`1000010`. In the first case output source 275 is divisible by five;
in the second input source 20 is divisible by five. Neither pair is
already in two post-odd unit tails. No complete quinary classification
is inferred from these finite controls.

## Consequence for the original-source sketch

The added valley escapes the one-halving obstruction and gives a legal
nonexact reset. It still cannot supply unbounded values: one integral
state must pay the divisibility of a long initial repeated block, and
the exact finite reduction exhausts the family.

Arbitrary interleavings can lack such a long initial repeated block.
Different input words and other endpoint rows also remain outside the
classification. No unbounded ordinary construction in those classes
is proved here. The missing step is actual occurrence for one fixed
paid pair with the complete output future, not a larger finite cutoff.
The [source-surgery obstruction](source_surgery.md) additionally requires
any smaller-source construction to change sufficiently early histories.

The [evidence driver](evidence/_index.md) runs both author implementations
of the complete box, literal paths, full-depth checks, all stated control
boxes, and the finite prehistory census from `util/descent_resets.py`.
