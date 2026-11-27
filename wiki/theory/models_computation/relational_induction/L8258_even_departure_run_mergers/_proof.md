---
name: theory/models_computation/relational_induction/L8258_even_departure_run_mergers/_proof
desc: "Two complete prefix guards and arbitrary odd-run tails close even refill departures while retaining the original smaller head."
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:55:00Z
---

# theory/models_computation/relational_induction/L8258_even_departure_run_mergers/_proof

***

Words act from left to right under E(x)=x/2 on even integers and
O(x)=(3x+1)/2 on odd integers. A word with length d, k odd letters,
and carry c has affine map (3^k x+c)/2^d.

Verification is author-recorded. Let lower and upper begin at 3Y-17 and 4Y-17.
There are two prefix pairs:

    p1=OOEOOEEEOOE,  q1=OOOOOOOOEOEEEE,
    p2=OOEOEEOEOOOE, q2=OOOOOOEOEOEOEE.

Their joint guards and endpoint identities are exactly

    Y=4096u+708:  x=T_p1(3Y-17)=4374u+751,
                  y=T_q1(4Y-17), y+1=(9/2)(x+1);

    Y=4096u+2996: x=T_p2(3Y-17)=6561u+4792,
                  y=T_q2(4Y-17), y+1=3(x+1).

Here u>=0, so all the starts and endpoints are positive integers. Native
word residues, not sample identities, give the stated joint guards. In
the first family put epsilon=1; in the second put epsilon=0. Set

    s=v2(x+1)>=epsilon, w=(x+1)/2^s odd,
    z=3^s*w-1.

The two actual odd runs give

    x --O^s--> z,
    y --O^(s-epsilon)--> 3z+2.                    (10)

They terminate because x+1 is a positive integer with finite valuation.
If

    w=3^(s+1) mod4, equivalently z=2 mod4,        (11)

the native suffixes EO and EE merge at (3z+2)/4. Consequently

    3Y-17 --p_i O^s EO--> (3z+2)/4,
    4Y-17 --q_i O^(s-epsilon) EE--> (3z+2)/4.     (12)

The clocks differ by two, as required. The run parameter is unbounded;
this is one recursively parameterized rule for each prefix family, not
a list of finite mergers.

For each fixed s, (11) is one exact Y congruence modulo 2^(s+13) in
family 1 and modulo 2^(s+14) in family 2. The respective ranges are
s>=1 and s>=0. Summing these disjoint classes gives density 1/8192 for
each family and 1/4096 for their union in Y. This is also an ordinary
natural density: the remaining tail at large s lies in an affine
divisibility class of geometrically vanishing density. The geometric divisibility tail justifies the infinite union in this case.

Two explicit seeds are Y=708 and Y=64436, with s=4 and 3,
respectively. Their words have lengths 17 and 19 and merge at 2855 and
261245. In both cases every upper iterate through the merger is above
4Y-17. Exact prefix coefficients show the same on their full fixed-s
progressions Y=708 or 64436 modulo 2^17. Other s classes may have an
earlier descent in the separate P-induction; (12) still holds there.

### Composition with the original price

Use V=OOOOEOOOEEE, B=EO V^5, A=3^36, D=2^57 and the initial n,h and seven-state companion certificate from L8242:

    n=(2^(11r+3)w0-47)/3, h=(8n+27)/9<n,
    r>=37, w0>0 odd, 2^(11r+3)w0=47 mod27;

    n --OOE V^r B^(7t)--> 3Y-17,
    h --OOEO V^r (R_0...R_6)^t--> 4Y-17.

For t>=1, either new guard (11) is compatible with this source guard
and the ternary price. Explicitly, write

    f^q(X)=(a_q X+c_q)/d_q, q=7t,
    a_q=A^q, d_q=D^q,
    c_(q+1)=A c_q+(19*3^34)d_q.

For a selected terminal congruence Y=R mod2^g, solve

    a_q*3^(7r)*w0+c_q=d_q*R mod 2^(57q+g).

The w0 coefficient is odd and therefore invertible. This congruence
contains every native B guard. Ordinary CRT with the modulus-27 price
condition supplies arbitrarily large positive integer w0. It is a finite
integer construction for every r,t,s, with no infinite orbit inferred.

Both new terminal families have Y even. Thus B fails at its first letter
E on 3Y-17, and the maximal current B run has exactly 7t blocks. These
are genuine departures outside the odd terminal guard R from
L8242, which had a further B block. Composing (12) closes a subset of
the even departure family that avoids the L8242 merger guard, without replacing h.

The total new relative density inside the base source family of L8256
(source modulus 9, B^(7t) binary guard) is 1/(3*4096). The factor 1/3
is still the original head's additional modulus-27 price; the two new
terminal families together supply the factor 1/4096. This follows by
the same odd-coefficient congruence argument, including the vanishing
valuation tail. It does not imply every departure eventually enters
one of these classes.

The source still has no physical descent below n on this whole family.
The initial prefix is covered by L8242. For B and p1,p2, every finite
prefix has a coefficient and whole-value margin above n at r=37,w0=1;
the same holds for half of each p_i endpoint. These are 82 exact rational
checks in the retained `util/departures.py`. Increasing r increases the source-side
coefficient by 3^7 versus 2^11 for n, and increasing w0 preserves each
positive margin. Each intervening B boundary increases the state, so
monotonicity covers arbitrary q. The subsequent O run increases x;
its E step stays above x/2>n, and its final O increases again. Thus the
unbounded tail has the same original-price property.

The checker reconstructs two full CRT instances with r=37,t=1. Their
sources have 826 and 829 bits; both source paths have length 826 and
head paths length 829. Their merger/original-source ratios exceed 22,
and native replay verifies every source state stays above n. These are
calibrations of the symbolic proof, not its universal warrant.

## Complementary rule and an unpaid substitution

The other half of the endpoint condition is z=0 mod4. **Proved exact
replacement:** with u1=z/4>0,

    z --EE--> u1,
    3z+2 --EO--> 9u1+2.                          (13)

Thus a next grammar can retain the actual pair (u1,9u1+2) with its
original h provenance. It may not declare this new state closed.
This explicitly names the missing branch of each unbounded rule.

The most immediate attempted repair is also exact: if u1=2v with v odd,

    u1 --EO--> k=(3u1+2)/4,
    9u1+2 --EE--> 3k-1.                          (14)

This reaches an A(k) pair, but a valid induction call must still satisfy
the original bound. **False inference:** that (14) necessarily
supplies a smaller original induction parameter.

On the complete native terminal guard Y=4804 mod65536, family 1 has
s=1, takes (13), and then (14). The literal words and parameter are

    p_bad=OOEOOEEEOOEOEEEO,
    q_bad=OOOOOOOOEOEEEEEOEE,
    k=(19683Y-54220)/65536.

The endpoints are exactly k and 3k-1. The checker lifts this cylinder
through r=37,t=1 with the same original-priced h. Its 828-bit source
has k>n>(n+1)/2, so neither original source descent nor the original
A-induction parameter can pay the call. For fixed tail words, k/n is
unbounded as r increases, since the coefficient ratio contains rho^r.
This is a counterexample to the uniform payment inference, not a proof
that this pair has no other affordable merger or relational composition.

The remaining input for (13) is therefore a deterministic, original-priced
closure or substitution for the mixed state (u1,9u1+2), together with
coverage of the other terminal cylinders. Its simplest A substitution
has been tested and fails its required price. No proof of that input is
supplied here.

Only [[theory/models_computation/relational_induction/L8242_paired_refill_run_merger/_index|L8242 supplies the original-priced source and companion prefixes]]. The local native identities require no universal helper premise. L8256 is contextual notation for the source family, not an additional dependency.
