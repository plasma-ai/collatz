---
name: research/g0_cycles/cyclic_lag_minors/contextual_heights/shadow_bridges
desc: "Complete rational sources near an ordinary local shadow, positive terminal defects and the exact limits of small-tail replacement."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/contextual_heights/shadow_bridges

***

Fix finite positive ordinary prefix and suffix maps

    P(x)=a x+b, P(n)=u;
    Q(y)=g y+d, Q(v)=n,

where n is an integer, u,v>n, and every intermediate local label exceeds
n. Here a,g>0 and b,d>=0, with explicit two-three denominators; g is a
suffix multiplier, while the literal forcing remains one. Insert L
one-rows followed by E zero-rows between them. Put

    rho=3^L/2^(L+E).

The middle map is rho*(x+1)-2^(-E), so the complete fixed minimum is

    m=(g*rho*(b+1)+d-g*2^(-E))/(1-a*g*rho).          (C)

For rho_*=v/(u+1), one has 0<a*g*rho_*<1, and the limiting value of (C)
is n. Irrationality of log_2(3/2) makes L log_2(3/2) modulo one dense,
so there are arbitrarily large L and positive E with rho approaching
rho_*. Also 2^(-E) tends to zero. Thus these complete positive rational
cycles can approach n arbitrarily closely while retaining the prescribed
forward and backward ordinary context.

For sufficiently large L,E the local strict minimum inequalities persist;
the middle increases and then decreases, with both endpoints above m.
A unique longest zero run proves primitivity. For L>v_2(u+1), n cannot
be the actual fixed minimum: its ordinary image u cannot support L odd
rows. Hence the nearby source is nonordinary, without assuming L526.
This is an actual closed-source construction, not an open path.

### First test against the bin repair — proved counterexample at its scope

Take n=1279 and the same ordinary contexts as L2980:

    p=(1,1,1,1,1,1,1,3,2,1,1,2), sum p=16;
    s=(2,2,4,2,2,5,2,5,2,3,2,2), sum s=33.

Their endpoints are u=10381 and v=20663873. The directed multiplier test
selects L=136701,E=79954. The odd word is

    p, 1 repeated (L-1) times, E+1, s.

Its complete totals are (A,K)=(216704,136725), and exact reconstruction
gives

    m=1279.3118298968197...,
    q>1, with 216695 bits,
    m=1279 mod (2^16*3^12).

The root is the strict positive minimum and the source is primitive.
The 64-bin interval is [1270.510307...,1286.206227...], so 1279 survives
both endpoints. It also survives J=1,2,4,8,16,32. The tail of the depth
mass beyond depth 80 is bounded outward by its count times 2^(-80),
so no tiny term is silently discarded.

The error below one half suffices for this counterexample.
No quantitative rate of the density construction is claimed.

This defeats a proposed **root-only** repair based on these specified
contexts and bin heights. It does not defeat additional phases or longer
contexts, and it does not assert failure of every possible source bound.

### Best immediate bridge repair — tested, and it still has a coincidence

To avoid relying on an all-one middle, consider a middle of
fixed choices of 110 and 101. Their maps are (9x+5)/8 and (9x+7)/8.
Their normalized forcing series converges to a number in [5,7]; the same
multiplier-density argument permits a closed minimum near 1279.

The retained witness uses 160294 blocks and E=27227 final zero rows.
It has (A,K)=(508158,320612), m=1278.4518167915123..., and 64-bin
interval [1269.881520...,1286.131081...], still containing the same
ordinary local lift. Its exact block choices are preserved in
`evidence/assets/mixed_bridge_choices.txt`.

This attempt does **not** produce a word beyond coincidence certificates.
The fully paid pair at shortcut phases (9,72) has a common 32-row factor
and a positive height margin of about 14.420 bits; its strict inequality
was rechecked with exact rational heights. The root itself has a window
crossing at h=18, R=132351, against upper bound 1286.131....

Post-mortem: removing a constant run does not remove low-phase repeated
factors. These constructions refute only fixed-root-context suppliers.
They positively support continuing with adaptive phases; they cannot
justify calling all such phase selection impossible.

## Positive terminal-tail certificate

[[theory/g0_cycles/L2985_positive_terminal_tail_defect/_index|L2985 supplies the exact defect identity and invariant interval]].

For n=1279 and the same p,s, a directed multiplier choice gives

    N=763, E=1141, (A,K)=(7294,4602).

Every selected renormalized coordinate remains in I. The terminal value
is 2.508719842..., and exact rational arithmetic proves

    0 < 1279-m < 2^(-1143),
    log2(1279-m)=-1144.520374... .

The word is positive, primitive, and minimum-rooted. Every middle block
has only two even rows, so no intermediate label is below one quarter of
its block start; the prefix endpoint exceeds 4m. The final zero tail
decreases to the positive ordinary-suffix neighborhood, all above m.
The unique longest zero run proves primitivity. Both literal seams and
the independent finite numerator identity were checked exactly.

The 64-bin interval is [1270.428010...,1286.553372...]; it still contains
the ordinary local lift 1279 on [-33,16]. Thus the positive terminal-tail
bound resolves a case which that fixed context and coarse interval alone
cannot resolve, even when the actual minimum is extraordinarily close to
the surviving integer.

The conductor has 7285 bits. Literal clearing gives q(m-1279), a nonzero
integer of 6141 bits in absolute value. The q cost restores the ordinary
floor. The decimal display m=1279.0 is only rounding: the exact defect is
strictly positive, as certified by (T). The actual 763 digits and their
eight-row words are preserved in `evidence/assets/ifs_tail_digits.json`.

A separate literal-row replay rebuilds all 7294 labels from the retained
word, checks every parity and closing equation, their distinctness, the
minimum, and the same strict defect without using the tail-coordinate
calculation. The defect has valuations (20,12); its cleared two-three norm
is a positive integer of 6102 bits. All labels clear with the same q.

### Remaining tail-selection gap — open and explicit

This proves a source-conditioned certificate family, not that every source
has its decomposition or a nonzero terminal state. If the shadow n is the
actual ordinary minimum, exact closure makes the corresponding terminal
defect zero. A valid global argument must force a positive terminal
coordinate, obtain a different paid witness when the coordinate reaches
zero or leaves I, or construct a smaller nontrivial ordinary target.

The original generic stress words are not asserted to consist of this
fixed block alphabet followed by a long zero tail. No coverage theorem or
exit-to-descent theorem has been proved. The ordered block renormalization retains its terminal zero case.
No argument asserts that an arbitrary closed word remains in the positive
invariant interval.


## Ordinary branch rigidity and charged tail replacement


**Standing: the branch-rigidity lemma is proved; the proposed integral
branch-changing repair fails.**

For shortcut words of length a with the same odd count k, write

    U_w(x) = (3^k*x + S_w)/2^a.

Their numerators are distinct modulo 2^a. If two words first differ at
shortcut position t, their common earlier terms in S cancel, the first
different term is 2^t times an odd number, and all later terms have a
factor 2^(t+1). Thus v2(S_w-S_v)=t<a. Equivalently, one ordinary starting
integer has at most one integral branch in a fixed-total alphabet. An
endpoint division cannot repair an earlier parity failure: its remaining
odd multipliers preserve the offending power-of-two denominator.

This is the missing arithmetic constraint in the real IFS of the positive terminal-tail construction.
Its twenty-eight digits are indeed distinct modulo 256. The ordinary
shadow 1279 follows the retained prefix to 10381. Its next eight actual
shortcut bits are

    10010000,

with two odd rows, and endpoint 365. None of the six-odd alphabet's
twenty-eight digits makes its endpoint integral. The selected positive-tail
source first differs from the shadow at shortcut row 20. Its least residue
is 1049855 modulo 2097152, already above the 64-bin upper height
1286.55337204.... The shadow itself first goes below 1279 at row 23.

Consequently the positive tail remains a valid paid certificate for its
constructed rational family, but this first example is already excluded
by a short root residue. It is not evidence of a new uniform source of
nonvanishing at an ordinary zero terminal coordinate. Real branching in
the invariant interval cannot simply replace ordinary branch selection.

The exact late-change formula makes the other repair equally precise.
Keep both outside contexts, N eight-row blocks, and E closing zero rows.
Let R=729/256, let g be the affine slope of the actual suffix, and let
lambda be the complete closing multiplier. Changing only digits with
indices j>=J changes the fixed source by

    Delta m = (g*2^-E/(256*(1-lambda))) sum_(j>=J) R^(N-1-j) Delta B_j.

Every two distinct full words with these totals give different sources.
Since the digit span is 1995, the exact absolute upper bound is

    g*2^-E * (1995/473) * (R^(N-J)-1)/(1-lambda).       (P1)

For the retained 763-block source this is 0.546703083574... at J=6.
Any nontrivial change after those six blocks moves the source by a
nonzero amount less than one. If the original source were ordinary, the
new source could not be another ordinary integer. The last-digit change
2660 -> 665 has log2 absolute movement -1142.88515248.... This rules out
the small-tail-change descent at exactly that scope; it does not rule out
larger changes, another alphabet, or a different ordinary-target map.

`evidence/util/tail_rigidity.py` checks these identities and thirteen native or cleared
zero-terminal controls. The ordinary controls really do have zero full
defect; positivity of an artificially selected IFS tail cannot exclude
them. Full forcing and multiplier changes are kept.
