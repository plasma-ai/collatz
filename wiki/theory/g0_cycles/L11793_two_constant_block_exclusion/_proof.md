---
name: theory/g0_cycles/L11793_two_constant_block_exclusion/_proof
desc: "Repeated-block cancellation, logarithmic separation and an exhaustive finite remainder."
created: 2026-10-29T05:11:14Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L11793_two_constant_block_exclusion/_proof

***

Let

    P_a(X) = (alpha X+c_a)/u,
    alpha=3^(a+4), u=2^(a+8), c_a=alpha+2^(a+1).

For 0<=a<=2 the map contracts and has positive fixed point n/d:

| a | n | d |
|---|---|---|
| 0 | 83 | 175 |
| 1 | 247 | 269 |
| 2 | 737 | 295 |

For b>=3, put beta=3^(b+4), v=2^(b+8), c_b=beta+2^(b+1).
That map expands. Consider the complete word a^r b^s, r,s>=1,
rotated to the beginning of the low block, and define

    E=(a+8)r+(b+8)s,  L=(a+4)r+(b+4)s,
    D=2^E-3^L,
    C_(b,s)=c_b (beta^s-v^s)/(beta-v),
    K=d C_(b,s)-n(v^s-beta^s).

Closure is exactly the L8696 repeated-fixed-point identity

    D(dX-n) = 2^((a+8)r) K.                 (1)

For a positive fixed point D>0, since the composite constant is positive.
For an ordinary integer X, D is odd, so (1) forces D|K. This uses the
same closed source and literal forcing one, not separate local matches.

### A uniform bound for the cancellation constant

We have

    K = (n+d c_b/(beta-v)) (beta^s-v^s) > 0.

The ratio c_b/(beta-v) decreases with b>=3. Indeed, writing z=v/beta,
it is (1+z/128)/(1-z), which increases with z, while z decreases with b.
At b=3 the ratio is 2203/139. For a=0,1,2 the corresponding upper
coefficients are respectively

    397062/139, 626940/139, 752328/139,

all below 6000. Therefore, uniformly in all four parameters,

    0 < K < 6000 * 3^((b+4)s).             (2)

### Positivity bounds all high-block parameters in terms of r

The low slope is greater than 1/4. Exact comparisons

    3^77 > 2^122,      3^11 > 2^12

give

    (beta/v)^11 > 2^(b-2)       (b>=3).

The first comparison is the base b=3 and the second advances b by one.
The closed positive composite has slope below one. Hence

    (b-2)s < 22r.

Since b+8<=(11)(b-2) for b>=3 and a+8<=10,

    E < 252r.                                  (3)

This is the bound missing from a naive two-independent-exponent census:
both b and s, as well as E, are now controlled by the low-block length r.

### Infinite tail

Consume the published Rhin Proposition, display (7), as recorded at
`library/rhin_1987_pade_effective_measures/proposition.md` and in L8696.
Its proof is not rederived here. Since E>L and D>0,

    D > 3^L/E^14.

The exact inequalities

    3^124 > 6000*(252*31)^14,
    3^4*31^14 > 32^14

give by induction

    3^(4r) > 6000*(252r)^14       for every r>=31.

Using a+4>=4 and (2)-(3) therefore gives

    D > 6000 * 3^((b+4)s) > K > 0       for r>=31.

This contradicts D|K. The cutoff is uniform in the padding labels, the
other block length and the parity of r+s.

### Complete finite remainder

For 1<=r<=30, positivity leaves the finite box

    0<=a<=2,  3<=b<=22r+1,
    1<=s<=floor((22r-1)/(b-2)).

`wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/source_restrictions/evidence/util/two_blocks.py` checks every member with exact integers. It
recomputes the composite constant and identity (1), checks (2)-(3),
and rejects by the necessary divisibility, not by a floating approximation.

| low padding a | box cases | D>0 cases |
|---|---|---|
| 0 | 62889 | 13261 |
| 1 | 62889 | 8213 |
| 2 | 62889 | 3437 |
| total | 188667 | 24911 |

None of the 24911 positive cases has D|K. Of these, 12476 have r+s odd,
the two-sheet source convention of the directed branch. The infinite tail
and this complete remainder prove the mixed two-block exclusion.

If both labels are at least three, every slope exceeds one and the
composite has no positive fixed point. If both labels are at most two,
every canonical value above five strictly decreases, so no cycle in the
nontrivial-source domain exists. Constant words have the same elementary
alternatives. This completes exclusion of sources with at most two cyclic
maximal constant-padding blocks, and of repetitions or rotations of them.

### Controls and the actual limit of this repair

Clearing a rational source by q changes its forcing and replaces K by qK.
The unit bound (2) is not a bound on qK with the same constant. The exact
word 0^5 7^2 has q=171799940911932469; its full physical clearing is
checked, and D|qK holds. The script also checks six missing-43 cleared
examples in the finite remainder. There is no contradiction to these
changed-forcing integer cycles.

The literal controls 3x-1 through 5 and 17; 5x+1 through 13 and 17;
3x+5 through 19,23,187; 3x+59 through 133,217; 3x+47 through 65;
and the trivial unit cycle all pass the native content/parity checks.
Taking each one's own complete physical return for both rows of the
cancellation identity gives K=0, which the argument permits. The special
R_B low/high slope and positive K bounds are not asserted for a control
outside that grammar. Signed cycles also do not satisfy the positive
forcing height inequality used elsewhere.

This two-block result does not classify an arbitrary source. Its exact
limitation on extension is the use of (3): after choosing one repeated low
block, the remainder of a general word may contain other contractions
as well as expansions. Positivity then does not bound its total exponent
by a constant times that chosen r, and its cancellation constant is no
longer bounded by (2). Bounds in terms of a fixed number of blocks do not
supply a bound for arbitrary switching. No such complexity bound is proved.

This excludes the stated family, not arbitrary missing-43 sources.
Parts overlap the earlier folded languages (for example, all labels at
least two); the argument also covers arbitrary high labels beside runs
of zero or one. It makes no claim of priority over the broader
literature.



**Verification.** Author-recorded proof with exact executable checks. The published Rhin premise is consumed at its recorded statement-only reading depth; neither that proof nor this conclusion has an independent review here.
