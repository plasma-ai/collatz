---
name: theory/g2_divergence/L4323_three_bank_square_completion/_proof
title: Three-bank square completion with full coefficient costs — proof
desc: |
  Three-bank square completion with full coefficient costs.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Three-bank square completion with full coefficient costs — proof

***

For a row F=(A,B) evaluated at a positive integer z, let
Q(F)=2^{v2(F(z)/g)}/((|A|+|B|)/g), where g=gcd(A,B) and F(z)!=0.
The genuine rows below use
[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316's
full original-prefix convention]]. The positive lift family uses
[[theory/g2_divergence/L4320_positive_lift_cost_threshold/_index|L4320's
integral convergent lifts and compact exponent congruence]].

## Source-polynomial rows


Fix a finite parity cylinder carrying a bank, its original-prefix
rows U,V, and its alignment time M. Write X for the source variable.
For any ordinary source z in the cylinder,

    delta_E(z) = U(z)/2^M,   delta_O(z) = V(z)/2^M,
    g(z) = gcd(delta_E(z),delta_O(z)),
    barF(X) = [3 V(X) U - U(X) V]/2^M,
    barK(X) = [V(X) U - U(X) V]/2^M
            = barKappa (1,-X),
    barKappa = det(U,V)/2^M.

Here a pair such as barF(X) has two affine-polynomial components;
its evaluation on the source is a quadratic:

    barF(X)(X) = 2 U(X)V(X)/2^M.                 (1)

At a realized source, barF(z)=g(z)F_z and
barK(z)=g(z)K_z. Thus a polynomial coefficient w is realized by
the raw coefficient w*g(z), not w. This normalization is charged
throughout. Since K_z is an integer row, g(z) divides the fixed
nonzero barKappa on this cylinder. There is no free normalization
or omission of the original prefix here.

For source 704 use three retained genuine banks:

    (d; a,b,c) = (1;13,22,46), (2;12,37,41), (2;21,37,41).

The depth-one values at a+d are even; their next values at a+d+1
are the odd run exits. The moving-exit content bound uses the latter odd exits.
All selected cuts are global pd, verified against the complete
convergent orbit. All six return-word contents g_w are one. The
three constants barKappa are

    211934202803326116,
    -10422939288931920,
    -13161174558601788.

Their gcd is K=57395628=4*3^15. The three quadratics (1) have
rank three over Q. In the coefficient basis (1,X,X^2), their
determinant is exactly

    27155674270358433058777038751780181481310613274624 != 0.

The complete polynomial and row checks are in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/evidence/_index|the shared evidence]], with the exact
weights in its `assets/witnesses.json`. No giant lift integer is constructed.

## A double root without a formal common factor

Let the primitive prefix annihilator from L4320 be

    f(X)=aX+b,
    a=450283905890997363=3^37,
    b=305745598753522624=E_53-2^53.

Solving the exact 3 by 3 system for f(X)^2 gives integer weights

    w1 = -331372666864201973961298665585770496,
    w2 = 245077380026896837586222268978440127381504,
    w3 = -194784096636451123094432940064839722598400,
    c_raw = 23376147951578178112173,

with sum w_i barF_i(X)(X)=c_raw*f(X)^2. The common content of
the four polynomial coefficients in the resulting pair is
G0=489982985305533. After dividing it out the row is

    J(X) = (c*a*f(X)+kappa, c*b*f(X)-kappa*X),
    c=47708081,
    kappa=37105838495185156484416363450610479005696.       (2)

Both component polynomials are nonzero, their formal gcd is one,
and the determinant of their affine coefficient matrix is kappa^2.
In particular, the repeated root in the evaluated quadratic does
not force a repeated formal factor of the row. This directly tests
the proposed multiplicity mechanism instead of assuming that a
common polynomial factor must explain every gain.

At source 704 the actual raw coefficients are w_i*g_i with
g=(36,2160,36); their total absolute value is

    536379380266425416728910749442516866245328896.

The primitive row has precision 60 and

    Q = 1152921504606846976 /
        10141861563086428405943827969241.

At source 704+2*2^53, the same genuine banks have g=(36,432,36),
all g_w still one, and precision 58; the ratio is even smaller.
These are actual positive-source tests, not just formal matrices.
At both sources the global prefix f is much more efficient than
this unrepaired quadratic mixture.

## Full content and global pd on the lift family

The L4320 family is

    k_j=91889544775706953+300189270593998242*j,
    z_j=(2^(53+k_j)-b)/a,     j>=0.

Every member is an ordinary positive integer, agrees with 704 for
53 steps, reaches 2^k_j+1, and thereafter follows k_j zero branches
to 2. All later depths are at most one. The evidence checks every
selected cut of all THREE banks against the finite common prefix
and against this tail-depth bound. Thus all three banks, not only
the one retained in L4320, are globally pd on the entire family.
The fixed return words also retain all six g_w=1. Contacts and
full original rows are unchanged; g_i may change, but g_i divides
barKappa_i, giving the explicit finite raw-cost bound
sum |w_i|*|barKappa_i| in the evidence output.

On this family f(z_j)=2^(53+k_j). In (2), v2(kappa)=50 and
gcd(kappa,c)=1. Therefore the FULL numerical content of J(z_j)
is exactly 2^50: its 2-primary part follows by reducing J_A modulo
the higher power 2^(53+k_j), and its odd part is gcd(kappa,c).
The primitive precision is 56+2*k_j, and the remaining primitive
odd value is exactly 47708081. No content is silently discarded.

The limiting ratios are

    Q(J)/Q(f) -> 133928358659262782137089 /
                 6374867108559105480982264375985,
    Q(J)/z_j -> 79766443076872509863361 /
                 6374867108559105480982264375985.

Thus the doubled valuation does produce an unbounded ratio on
varying sources, at a very large fixed raw budget, but is less
efficient than ordinary prefix reconstruction. This is a control
on a family of convergent sources; it supplies no cofinal estimate
on one divergent positive orbit.

## Genuine zero-row removal of the odd multiplier

The odd multiplier c in (2) can be removed exactly. The arithmetic
uses [[theory/g2_divergence/L4321_joint_zero_completion/_index|L4321's joint zero-row congruence]].

Write rawKappa=G0*kappa. For the unnormalized combination the
allowed kernel multiplier is rawKappa+K*h, with all its raw lifts
retained. The Bezout vector

    (-55784597,-1134292714,0)

has dot product K with the three barKappa_i. The equation that
makes the entire pair divisible by c_raw is

    c_raw*kappa1 = rawKappa mod K.

Here gcd(c_raw,K)=243 and the congruence is soluble. Its solution
set for delta:=a*b-kappa1 is exactly

    delta = 0 mod 236196.                                (3)

For any chosen delta in this class, put

    h=(c_raw*(a*b-delta)-rawKappa)/K,
    t_i=h*Bezout_i.

The actual raw first-row weights are w_i*g_i, and the actual raw
zero-row weights are t_i*g_i. Their sum, before normalization, is
exactly c_raw times

    T_delta(X) = (a^2 X+2ab-delta, b^2+delta X),
    T_delta(X)(X) = (aX+b)^2.                            (4)

This is a full charged realization, not a saturated row presented
as though it were free. The displayed Bezout realization is not
claimed to minimize raw coefficient cost.

For delta=0, all numerical odd content on the pure-power lift
family disappears, and

    Q(T_0)/z_j -> 1,
    Q(T_0)/Q(f) -> (a+b)/a.

The components still have formal gcd one. The zeros needed to
realize this direction have an enormous explicit cost: at 704 the
displayed representative has total raw coefficient cost

    136714642580927087019074317452709275143050292807918212543693248.

Its ratio at 704 remains small because f(704)=2^55*8807 and the
odd square 8807^2 survives. So the repair succeeds on the lift
family but does not justify an odd-content claim on its original
source. The next repair removes that square as well.

## Actual-source completion and height

For fixed z and n=az+b=2^N*q with q positive odd, the row (4)
has pure-power primitive value exactly when

    delta = 2*a*n-a^2*z mod q^2.                         (5)

This is simply the divisibility of its first coefficient by q^2;
its value n^2 then makes the second coefficient divisible too.
Here q=8807 and gcd(q^2,236196)=1, so (3) and (5) have a
joint solution. The spacing is

    236196*8807^2 = 18320129160804.

The full actual height is

    |a^2*z+2ab-delta| + |b^2+delta*z|.

For z>1 it is a convex function minimized over real delta at
delta=-b^2/z. Checking the two neighbouring representatives of
the exact joint coset therefore gives the least height within
that coset, without claiming a least-cost raw lift. The selected
representative at z=704 is

    delta=-132784618120951782858024035764332.

The resulting primitive row and value are

    (460963854628447055089710263067, -4622912),
    e=2^108=324518553658426726783156020576256.

Its exact ratio is

    Q = 324518553658426726783156020576256 /
        460963854628447055089714885979,
    704-Q = 3259152960 / 460963854628447055089714885979 > 0.

Every raw coefficient is reconstructed by `util/source_polynomials.py`
in the shared evidence;
the displayed realization has total absolute raw coefficient cost

    136847252689043041201392344537075843854924719088449277625928132.

This example proves that neither the constant odd multiplier nor
the odd square of the prefix value is an unavoidable obstruction
for charged three-bank mixtures. It reaches the fixed source's
consumer ceiling from below and does not exceed it. The large
coefficients are fully charged, and the value is explicitly nonzero.

## Scope of the polynomial span

The map from affine-polynomial rows (A(X),B(X)) to A(X)X+B(X)
maps a four-dimensional Q-vector space onto the quadratics. Its
kernel is Q*(1,-X). The three independent quadratics displayed above
and any one nonzero genuine kernel row consequently span that
whole four-dimensional space. After clearing denominators any
desired affine-polynomial row has some integral raw realization.

Even a congruence obstruction for one chosen target multiplier
can be cleared at extra coefficient cost. If a rationally obtained
integer row is c*f^2 with kernel constant kappa0, multiply that
initial combination by K. To reach K*c*(a*f+kappa1,
b*f-kappa1*X), the required kernel change is
K*(c*kappa1-kappa0), which the Bezout vector realizes integrally.
Thus merely finding membership in this rational span cannot be
the missing H2 occurrence theorem. A quantitative charged claim
can still be meaningful; this observation does not prohibit one.

The construction and both content completions are exact. They do not
produce a fixed-source contradiction or require a local near-cycle
multiplier. Rational span membership alone supplies no useful bound on
the charged coefficients or the final primitive height.
