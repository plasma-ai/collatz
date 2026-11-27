---
name: theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_proof
desc: "Literal mixed-base simulation and the properness bound for one positive integer orbit."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_proof

***

## Canonical numerals and rules

Start at 1. Reading f,t applies x -> 2x,2x+1; reading d in {0,1,2}
applies x -> 3x+d. L and R delimit the word. The eleven rules are

    A: f0 -> 0f, f1 -> 0t, f2 -> 1f,
       t0 -> 1t, t1 -> 2f, t2 -> 2t;
    B: L0 -> Lt, L1 -> Lff, L2 -> Lft;
    D: fR -> R, tR -> 2R.

For an A rule, both adjacent pairs have the same affine action. For example,
t2 and 2t both send x to 6x+5. The B rules replace the leading values
3,4,5 by their binary expansions. Each D rule applies exactly the shortcut
map T to the whole integer: 2x becomes x, and 2x+1 becomes 3x+2.
All these values are positive integers with the actual initial digit 1.

## Finite normalization and literal steps

Let b(n) be the binary expansion of n below its leading 1. A and B terminate
on canonical words: B reduces the number of ternary digits; A preserves that
number and reduces by one the number of binary-before-ternary pairs.
Lexicographic order on these two nonnegative integers decreases. A normal
form has no ternary digit: its first ternary digit, if present, would admit
B when first, or an A carry after its preceding binary digit. Thus the normal
form is Lb(n)R, determined by the preserved integer value.

For every n>=2 there is a finite nonempty derivation

    L b(n) R ->+ L b(Tn) R.

For even n, delete its last f. For odd n, replace its last t by 2, move
that ternary digit left across every preceding binary digit using A, and
apply B at L. The result is binary and has value Tn. This explicitly proves
the required simulation; it does not rely on a termination theorem for
arbitrary noncanonical strings.

## Weak properness implies boundedness

Fix one positive integer n. Until the orbit reaches 1, the literal paths and
weakness give

    V(L b(T^j n) R) <= V(L b(n) R) = C.

Uniform binary properness supplies an integer m_0 such that every binary
word of length at least m_0 has value greater than C. Therefore all the
binary lengths encountered before 1 are smaller than m_0. A binary numeral
with m digits below its leading 1 has integer value between 2^m and
2^(m+1)-1, so these orbit values are bounded. At 1 the rewriting stops;
the actual shortcut tail is the finite cycle 1,2. This handles n=1 too.

The argument fixes one finite starting numeral and its successive actual
encodings. A density statement, a free word ensemble, or an infinite 2-adic
tail cannot replace that step.

## Semantic converse

Suppose every positive integer orbit is bounded. For a canonical word w,
every rewrite descendant represents some T^j(val(w)), since A and B preserve
value and D applies T. If its descendant has m digits, its represented
integer is at least 2^m: every digit multiplies a positive integer by at
least two and adds a nonnegative integer. The bounded orbit therefore bounds
all descendant lengths. Define

    V(LwR) = max { |u| : LwR ->* LuR }.

The set of possible lengths is nonempty and bounded, so this maximum is a
finite nonnegative integer. A one-step descendant has a subset of the initial
word's descendants, hence V is weak. The zero-step descendant gives
V(LwR)>=|w|, proving uniform properness on all canonical words.
This definition has no asserted finite matrix representation or effective
method for computing its maximum. The class-free semantic existence statement
is equivalent to boundedness; existence in a fixed finite certificate class
is a sufficient condition whose strict strength is not established here.

## Controls and the long carry chain

For 3x-1 the odd dynamic rule is tR -> 1R; 5 -> 7 -> 10 -> 5 is a
positive bounded cycle. For 5x+1 use binary/quinary conversion and the odd
rule tR -> 3R; 1 -> 3 -> 8 -> 4 -> 2 -> 1 is a bounded cycle.
Neither cycle contradicts this weak consumer. A finite growing prefix of
the second map supplies no divergence assertion.

For k>=1, the canonical numeral t^k represents 2^(k+1)-1. Its first k
shortcut steps are odd, yielding 2*3^k-1, represented by the ternary word
2^k. The next odd step and one even step give (3^(k+1)-1)/2, represented
by 1^k. Thus the complete finite chain is a necessary weak inequality,
not an infinite divergent orbit or an automatic contradiction to properness.
