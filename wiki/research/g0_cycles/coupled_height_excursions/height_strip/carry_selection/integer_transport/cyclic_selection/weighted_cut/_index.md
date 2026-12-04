---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/weighted_cut
desc: "Word-weighted product bounds give exact two-sided cut certificates; their universal supply from the ordinary S/U source remains open."
tags: []
sources: []
created: 2026-10-28T08:35:41Z
updated: 2026-10-28T08:35:41Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/weighted_cut

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/weighted_cut/evidence/_index|evidence/]]: Exact source-word replay, weighted cut envelopes, retained failures and ordinary comparison controls.

***

The [physical context-width test](../cut_coupling.md) needs an upper bound
on a repeated context's diameter. Keeping the actual prefix growth factors
in the product estimate gives a stronger conditional certificate. Its
inequality is proved below, and exact finite tests are retained. No theorem
forces the certificate on an arbitrary globally least ordinary unit source.
The [complete signed correction](../composition.md) remains an alternative
with its own open target-selection step.

## Scope and literal prefix coordinates

Let e be a primitive positive exponent word of length n=2t and total s=2a,
with 3^t<2^a<4^t. Its unique rational unit cycle is positive. A proposed
ordinary source in this domain has distinct odd phase values x_i, and its
minimum m is at least three: the phase one belongs to the fixed odd cycle.
Nonconstant absolute half-height is part of the source domain of interest,
although the conditional certificate itself does not need that restriction.

At each possible minimum phase r, propagate the actual literal prefix:

```text
x_i=lambda_(r,i)*m+beta_(r,i),
lambda_(r,r+j)=3^j/2^(e_r+...+e_(r+j-1)),
beta_(r,r+j)=rho(e_r,...,e_(r+j-1))/2^(e_r+...+e_(r+j-1)).
```

Use 0<=j<n and cyclic indices. All lambda are positive and all beta are
nonnegative. No affine endpoint or cycle seam is edited.

Let B be the least positive integer satisfying

```text
(3B+1)^n < 2^s B^n.
```

Multiplying the source equations shows m<B. This exact scalar bound needs
no external linear-forms theorem. It also gives
x_max+1 <= (3/2)^(n-1)*(m+1), but the latter width estimate is too weak
on the three named controls below.

## A word-weighted minimum bound

Define

```text
C_r=sum_i min(1,1/lambda_(r,i)),
R=2^s/3^n > 1,
epsilon=(2^s-3^n)/(2^s+3^n).
```

Since r is a minimum and beta is nonnegative,
x_i>=max(1,lambda_(r,i))*m. Therefore

```text
log R=sum_i log(1+1/(3x_i)) < C_r/(3m).
```

For R>1, log R>=2(R-1)/(R+1). The difference vanishes at R=1 and has
nonnegative derivative (R-1)^2/(R*(R+1)^2). Consequently

```text
m < C_r/(6*epsilon)
  = C_r*(2^s+3^n)/(6*(2^s-3^n)).                         (1)
```

The usual scalar estimate replaces every summand of C_r by one. Keeping
these individual factors is essential to the tested repair.

The minimum property also gives m<=beta_(r,i)/(1-lambda_(r,i)) whenever
lambda_(r,i)<1. Let U_r be the minimum of all those bounds, B, and the
right side of (1). Discard a root with U_r<3. The actual minimum root of
an ordinary source remains, with m in [3,U_r]. The closed interval is a
safe enlargement even when one of its upper bounds is strict.

## A two-sided quotient certificate

For distinct phases i,j, let l be their maximal common forward exponent
length and c its total. Let b be the smaller exponent at their first
mismatch, and set d_ij=c+b. Let p_ij be their common backward exponent
length. Primitivity ensures that the first mismatch exists.

[[theory/g0_cycles/L2699_cyclic_cut_valuation_certificates/_index|The cyclic-cut first-mismatch identity]]
gives v2(x_i-x_j)=d_ij. Transport through the common backward word gives
3^p_ij dividing x_i-x_j when the physical phases are integers. Since two
and three are coprime,

```text
(x_i-x_j)/(2^d_ij*3^p_ij)
```

is a nonzero integer on an ordinary primitive source. Its absolute value
is at least one. Rational or 2-adic source values do not supply this
Archimedean lower bound.

For each remaining root define

```text
A_(r,ij)=lambda_(r,i)-lambda_(r,j),
B_(r,ij)=beta_(r,i)-beta_(r,j),
E_(r,ij)=max(|3*A_(r,ij)+B_(r,ij)|,
            |U_r*A_(r,ij)+B_(r,ij)|)/(2^d_ij*3^p_ij),
E_r=min_(i<j) E_(r,ij),
E(e)=max_(remaining r) E_r.
```

If no root remains, the minimum inequalities already exclude the source.
Otherwise **E(e)<1 excludes an ordinary primitive unit source with word e**.
Indeed, absolute values of affine functions attain their maxima on an
interval at an endpoint. At the actual minimum root, the selected nonzero
integer quotient would have magnitude below one. This proves the conditional
certificate; it does not prove its premise on every source word.

A sufficient coefficient form uses

```text
K_(r,ij)=|A_(r,ij)|/(2^d_ij*3^p_ij),
J_(r,ij)=|B_(r,ij)|/(2^d_ij*3^p_ij).
```

For a remaining root U_r>=3, so the triangle inequality gives

```text
E_(r,ij) <= U_r*K_(r,ij)+J_(r,ij)
          <= C_r*K_(r,ij)/(6*epsilon)+J_(r,ij).         (2)
```

Finding a pair with the middle expression below one for every possible
minimum root is another sufficient supplier. The root constraints must
remain coupled to the word and its coefficients.

## Exact controls and a failed simplification

The [evidence](evidence/_index.md) reconstructs 45 input evaluations:
16 named source controls, nine explicit stress words, twelve retained
full-U controls and eight further full-U evaluations. Rotations may repeat;
these are not independent samples or exhaustive source coverage. All have
E(e)<1, with some excluded already by the minimum bounds.

For the three context-width controls, the stronger bounds are:

| Control | Literal forward-width bound | Weighted two-sided bound |
| --- | --- | --- |
| W1016 | 669763/8388608 | 513372680440391/38559162405224448 |
| W2337 | 1280473/100663296 | 2494294133/527254421504 |
| corridor233 | 1591/55296 | 62311/4525461 |

The literal forward-width column propagates each possible minimum over
0<=m<=B and bounds W/(2*3^l*(k-1)) in a common forward context. The
coarser estimate using only x_max+1<=(3/2)^(n-1)*(m+1) fails to force a
cut on all three controls.

The retained stress word `word_82_130_1` is primitive, with n=82,s=130 and
B=1193. Every forward context fails the strict width test: its minimum
actual rational ratio is

```text
48656333659161702553636419132889969529 /
30850002954640544008749537869623167415 > 1.
```

Thus an unconditional rational-word forward-context supplier is false.
The source has minimum above 160, S denominator 420491770248316829 and
U denominator 73366484524589889635; it does not refute ordinary-source
supply. Adding backward contexts but omitting (1) leaves the minimum-root
envelope at 16157/8192>1. The weighted repair gives E(e)<11/40, with
worst surviving root 80 and upper bound approximately 162.118.

For the pairs selected by this complete envelope, replacing U_r in (2)
by C_r/(6*epsilon) raises the largest upper bound to approximately 1.581.
Keeping U_r gives approximately 0.273448. The tested implementation cannot
discard the other minimum-phase constraints. This is a failure of the
selected-pair upper bound, not proof that every alternative pair fails.

The eight further full-U evaluations all have normalized minimum at least
three. They include the
[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|forcing-125 and forcing-251 empty-half-cell controls]],
whose weighted envelopes are approximately 0.009711 and 0.004774. Their
smallest actual two-sided quotients are 1/125 and 1/251. Their ordinary
unit S is absent. These exclusions as unit sources do not construct
half targets at their actual forcing.

The denominator-11, denominator-24917 and denominator-1753 near-sources
have ordinary S and U denominators 11,24917,1753. Forcing-59 and
forcing-2741 have U denominators 59 and 2741. W1016 and W2337 have integral
unit U but S denominators 6487 and 43295774645. The evidence retains these
same-source premise checks while evaluating the new word-dependent bound.

At general positive odd forcing f and odd multiplier mu, replace lambda
by mu^j/2^prefix and beta by the corresponding forcing-f affine term.
The analogue of (1) is

```text
m < f*C_r*(2^s+mu^n)/(2*mu*(2^s-mu^n)).
```

The ordinary quotient divisor becomes 2^d_ij*mu^p_ij. Replaying the
16 named controls at their actual forcing and the three retained 5x+1
cycles produces no false strict cut. For the three 3x-1 cycles,
2^s/3^n<1, so the positive-forcing logarithmic bound is inapplicable;
their ordinary spacing law still holds. None of these six primitive
comparison cycles has the even-even antecedent. This is not a proof of
whole-target sign or multiplier separation. Nonclosing local reset paths
and L1078 cannot be subjected to a cyclic product estimate as though they
were closed sources.

## Conductor refinement and leastness scope

For g=gcd(t,a), put X=2^(a/g), Y=3^(t/g). Then

```text
D*M=product_(d divides 2g) Phi_d(X,Y).
```

At (t,a)=(10,16), the factors are 13,499,124585; at (6,10) they are
5,59,1753. These factor tests identify the same missing conductors on
the named controls. Full cumulative prime-power requirements recover
ordinary source membership, not a periodic target seam. Separate factor
divisibilities can lose a prime power: for X=32,Y=27,2g=10 the factors
5,59,3841105,811921 have product five times their lcm. This does not
refute a possible inequality between cyclotomic phase coordinates.

Leastness checks at changed forcing cannot restrict competing words to
s<2n without qualification. At forcing 1909, that band has minimum
nonfixed period seven, represented by (1,1,1,1,1,1,6), but

```text
415 -> 1577 -> 415,
3*415+1909=2*1577,
3*1577+1909=16*415
```

is a nonfixed period-two cycle with s=5>=2n. The evidence exhausts all
shorter words in the stated slope band. A band-minimal census therefore
cannot be called a global least-cycle census. Absence within its band
may still exclude globally least sources in that same band.

For g dividing D, a positive t-word of total a yields a forcing-g target
exactly when (D/g) divides its ordinary numerator. In particular g=D
always supplies a shorter nonfixed cycle because a/t<2. For general g,
word counts divided by D/g are not a source-conditioned distribution and
do not prove zero-residue occupancy. The
[exact target-count discussion](../../target_counts.md) retains this
limitation; no count-based prohibition on correlated full-U selection is
established.

## Standing and remaining input

The conditional inequalities and finite checks are author-recorded. No new
independent verification or universal source-selection theorem is asserted.
The still-missing input is a proof that the admitted ordinary S and full
unoriented U, on one closed positive unit source, force E(e)<1 or the
pruned coefficient inequality in (2). The positive affine/product estimates
do not themselves use the M-conductor. Leastness can consume an actual
shorter ordinary cycle but cannot select from a relaxed target set.

The weighted certificate is sufficient, not asserted necessary or strictly
weaker than the original target. A failure E(e)>=1 would not refute target
selection. The tested repair remains a concrete continuation; constant-height
and omitted primitive-parity coverage remain separate.
