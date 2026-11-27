---
name: research/models_computation/relational_induction/crossing_grammar
desc: "A finite integer-anchor normal form for bounded extra odd work at a recharge exit, with exact ternary guards and incomplete coverage tests."
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T22:06:56Z
---

# research/models_computation/relational_induction/crossing_grammar

***

Use the family n=(8M-47)/3, M=2^(11r)w, K=7r+1 and
z=3^K w-17 from
[[research/models_computation/relational_induction/_index|the relational induction sketch]].
Until the K-th odd inverse, the incoming state is Cw-p with p
in the signed inverse tree of 17. This is the scope of
[[theory/models_computation/relational_induction/L8233_recharge_exit_inverse_bound/_index|the whole-value incoming obstruction]].

## Finite reduction at a bounded crossing budget

At the K-th odd inverse, write the even count as E=4r+c.
The incoming state has the form

    2^(c+1)M-p.

Let the first signed passage from p to 17 use k0 odd and e0 even
letters. The signed 17-cycle has counts (7,4), so the exact compatibility
for a later passage with counts (K,E) is

    k0=1 mod7,
    c=e0-4*(k0-1)/7,
    r>=(k0-1)/7.

By [[theory/models_computation/relational_induction/L8232_signed_seventeen_phase_bound/_index|the signed phase potential]],

    F(p)<=27+7c-4,    F(p)=floor(4 log_(3/2)(p-1)).

Thus each bounded c gives a finite integer bound on p, independent of r.
Every bounded p must be followed to 17 or actually excluded, for example
by a different cycle; a timeout leaves it unresolved. The finite instances
below all resolve by their exact trajectories.

The first anchors are p=23 at c=1, p=45,46 at c=2, and
p=90,91,92 at c=3. Their first-passage counts distinguish genuine
new stems from extra doublings. For example, p=45 has (k0,e0)=(8,6),
whereas p=46 has (1,2).

After the crossing, an inverse suffix has the form

    h=(2^a M-b)/3^s.

Its updates are

    E: (a,b,s)->(a+1,2b,s),
    O: (a,b,s)->(a+1,2b+3^s,s+1).

The exact guard is M=b*(2^a)^(-1) mod3^s, intersected with
M=7 mod9. Final integrality implies each preceding divisibility,
because 2 is a unit modulo 3. Positivity and price are checked separately.

If the suffix uses s odd steps and d even steps, its coefficient is
2^(c+1+s+d)/3^s. Strict coefficient payment against n requires

    2^(c+s+d-2)<3^(s-1).

For s<=S this bounds c and d. Equal coefficients must instead be
priced by the constant. Together with the bound on p this is a finite
screen for the stated coefficient-priced uniform clauses at z.
It does not bound S for an arbitrary successful derivation.

## Paying stems and finite residual guards

Mixed-word search also gives n=1458a+273, h=1024a+191 at clocks
1/10. At the recharge exit, the p=45 stem produces the guarded
M-family at clocks 14/25.
[[theory/models_computation/relational_induction/L8236_mixed_word_donor_substitutions/_index|The exact substitution proofs]] retain their whole constants,
native words, positive domain and strict original prices.

For r>=15, the full M=7 mod9 guard was screened at S=8 and S=12:

| S | Maximum c | Maximum integer p inspected | Compatible stems | Ternary classes | Classes left by the screen |
| --- | --- | --- | --- | --- | --- |
| 8 | 5 | 396 | 23 | 729 | 672 |
| 12 | 7 | 1636 | 90 | 59049 | 53481 |

There are 3^(S-2) classes in each row. The larger screen visits 7423
symbolic states and keeps 430 clauses after removing already covered
guards. Every clause is priced for M>=2^165, which includes all the
stated r>=15 sources. The evidence independently replays each retained
clause on a positive CRT representative using its actual forward word.

The residue M=47/8 mod3^S remains in both screens. This does not
prove that its infinite residue direction survives, or that any fixed
positive integer survives all larger budgets. Likewise, neither the
screen nor its decreasing number of uncovered classes is a cyclic trace
condition.

Fixing the endpoint is itself a restriction:
[[theory/models_computation/relational_induction/L8235_fixed_exit_minimum/_index|the exact minimum example]]
forces a later meeting for one actual positive source.
[[theory/models_computation/relational_induction/L8234_post_exit_same_center_refill/_index|The arbitrary same-center refill]]
is a required transition for a grammar that allows later physical steps.
A complete construction must control both ternary crossings and those
refills while retaining the original n. This joint trace condition is
open.

The [[research/models_computation/relational_induction/refill_calculus/_index|later-refill calculus]]
retains the full carry at subsequent endpoints. Its uniform refill clauses
pay every guarded source after the stated long or composed short refills,
including finite realizations of the zero direction that survives the
fixed-exit screens above. Its compound residual still needs a positive-anchor
supplier or a decreasing recursive trace. Thus the fixed-exit complements
must not be interpreted as persistence at every later endpoint.
