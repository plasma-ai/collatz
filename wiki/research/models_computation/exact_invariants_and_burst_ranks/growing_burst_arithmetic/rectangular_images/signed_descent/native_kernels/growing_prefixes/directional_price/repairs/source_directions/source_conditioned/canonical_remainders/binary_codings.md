---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/binary_codings
desc: "Integer and rational coding scopes, exact involution, paid repetition and limits of row-volume arguments."
tags: []
sources: []
created: 2026-10-29T04:30:24Z
updated: 2026-10-29T04:30:24Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/binary_codings

All arguments and finite tests have author standing. The three infinite binary exclusions remain open.

## 2. Correct Cantor formulation, with necessary scope repairs

Fix one of (p,q)=(9,8),(243,128),(2187,2048), c=p-q and beta=q/p.
All q are powers of TWO. The completion is Q_2, not a field Q_q for a
composite q. In the ordinary 2-adic metric, |beta|_2=1/q. Define

    C = { -(c/p) sum_(j>=0) e_j beta^j : e_j in {0,1} } in Z_2.

The two inverse branches beta z and beta z-c/p have disjoint residue
classes 0 and -1 modulo q. The coding is injective. An actual integer path
q y_(j+1)=p y_j+c e_j gives this series at every shift. Conversely, if its
series is an integer y0, the forward bank puts each y_j in Z[1/q]; the
shifted series puts it in Z_2. Their intersection is Z. This proves exactly

    infinite integer binary path from y0  iff  y0 belongs to C intersect Z.

The involution y -> -1-y, e -> 1-e commutes with the chart. Positive states
strictly grow, so excluding positive integer paths is equivalent to

    C intersect Z = {0,-1}.                         (IC)

Eventually periodic digit strings have their rational value in [-1,0],
because the inverse branches preserve that real interval. Thus their only
integer values are the two fixed points. The Cantor dimension is log2/log q
in the 2-adic metric; that dimension does not exclude any particular integer.

Two tempting stronger formulations fail or remain unproved:

### Rational versus integer exclusion

The assertion that ALL RATIONAL points of C lie in [-1,0] implies (IC),
but the converse has not been proved. A rational a/D in C with D odd
gives the integer recurrence q z'=p z+D c e after multiplication by D.
Its carry is D c, not c. The required target at 243/128 has the additional
coset 106 mod115; at 2187/2048 it has 0 mod139. Neither one-coset exclusion
nor (IC) is known to imply the all-rational strengthening. No equivalence between the useful-row supplier, this rational strengthening,
the native GE coset and the full-complexity conjecture is established.

### Exact distance

The asserted equality dist_2(y,C)=q^(-n(y)) is false in the ordinary
2-adic metric. If n legal steps end at the first illegal state z, and
q=2^a, put t=max(v2(z),v2(z+1))<a. Then exactly

    dist_2(y,C)=2^(-a n-t).

The closest next branch is represented by 0 or -1; earlier different
branches are farther away. In particular q^(-n-1)<dist_2(y,C)<=q^(-n).
At p/q=9/8, y=2 has n=0 and distance 1/2, not 1. This is an explicit
counterexample to the stated equality, not to binary exclusion.

For q=2 and any odd p>2 the two branch images cover Z_2. Thus C=Z_2 and
every positive integer survives in the corresponding expanding binary map.
This is an infinite ordinary-source control. Proper residue omission, not
merely bounded digits, positive growth and integrality, must enter an exclusion.

## 3. Exact polynomial involution; no free truncated sign flip

Let E_M=sum_(j<M)e_j X^j and A E_M-P=0 modulo X^m, m<=M. Put

    Atilde=(1-X)A,       Ptilde=A-(1-X)P.

For complemented digits, Atilde Ecomp-Ptilde=0 modulo X^m. With
G_y(A,P)=p y A(beta)+c P(beta), exact evaluation gives

    G_(-1-y)(Atilde,Ptilde)=-(c/p) G_y(A,P).

If d bounds the two old degrees and d+1 the new ones, their cleared source
values satisfy Ztilde=-c Z. The q conductor is unchanged since gcd(c,q)=1.
Subsequent primitive reduction must still divide the complete coefficient
content. This is a proved polynomial version of the involution.

Leaving A unchanged and replacing P by A(1+...+X^(M-1))-P does NOT give an
exact sign flip: its source value is -G_y(A,P)-p beta^M A(beta). The
untruncated rational function A/(1-X)-P is valid but is not a polynomial
pair with a free degree budget. The tests check 1536 exact polynomial/value
cases, including the degree-clearing factor, rather than only orbit commutation.

## 7. Repetition and residue-gap attacks at their actual scope

The complete periodic-continuation budget remains

    q^J <= p^u(p^h-q^h)(y0+1)

for a prefix of length u followed by period h through J, including a partial
last period. It excludes continuations that beat the ORIGINAL source price.
It does not force such a continuation on an arbitrary binary word.

The requested first test exhaustively constructs the 2^n legal residues
modulo q^n for n<=20 by depth-first recursion; it stores only the minima.
For each minimum it follows the actual source to failure and checks every
periodic interval. Coset minima use CRT before minimization. The largest
ratio q^J/[p^u(p^h-q^h)(y0+1)] on each 20-step minimizing survivor is:

| Domain | least 20-survivor source bits | log2 largest paid-repeat ratio |
| --- | ---: | ---: |
| 9/8, all positive starts | 39.175198 | -26.032632 |
| 243/128, all positive starts | 118.480681 | -81.498732 |
| 243/128, 106 mod115 | 124.992703 | -83.163250 |
| 2187/2048, 0 mod139 | 207.787113 | -160.663954 |

For the required GE coset the exact least 20-survivor is
42320696565383753730142410189463477631 with word 10110001001001011101.
Every such computed source changes with the horizon. These results neither
refute nor support an eventual repetition theorem at ONE infinite source.
They refute any claim that the displayed finite repetitions already pay.
The minima are calibration only, not tangible progress toward infinite exclusion.

The strongest elementary repetition input was also re-derived: equal
length-k blocks at i<j give q^k | (y_j-y_i), whereas
0<y_j-y_i< (p/q)^j(y0+1). A contradiction requires early repetitions at a
specified source-paid rate. The binary alphabet permits exponentially many
blocks and supplies no such rate. Dubickas's published linear complexity
lower bound has the same limitation. Saying that approximation closes exactly the low-complexity codings is
too broad: only the stated
paid repetitions or a cited theorem with its actual hypotheses is available.
The full-complexity conjecture implies these exclusions; no converse is held.

For a non-approximative repair, reducing the update modulo p gives
 y_(j+1)=-e_j mod p, so there is at most one predecessor as well as one
successor. The exact bank couples the past p conditions and future q
conditions. This deterministic partial bijection does not force a forward
exit. At q=2 it has infinite positive ordinary paths; at the required
ratios, full-digit ceiling sources are infinite ordinary controls with
larger alphabets. Any proof for the binary charts must use the omitted
q-residues. A finite local prohibition is impossible because every finite
binary word has a guarded ordinary realizer. A fixed-source global residue
escape estimate remains open. The positive inverse and complementary
saturation in the companion source-quotient construction were the concrete arithmetic repairs attempted
on this gap; their exact failure is the remaining norm of the useful coset.

## 8. Row geometry: repair the claimed blanket obstruction

For any nonzero integer polynomial D and C=(qX-p)D, one has the stronger
bound ||C||_1>=p+q. Write a_i=|d_i|, a_(-1)=a_(n+1)=0. Reverse triangle
gives

    ||C||_1 >= sum_i |p a_i-q a_(i-1)|
             = (p-q)sum_i a_i+2 sum_i(q a_(i-1)-p a_i)_+
             >= (p-q)sum_i a_i+2q a_n >= p+q.

A monomial D attains equality. Thus the claimed weaker p+1 bound survives.
For T:R^w -> R^(w-1) with (Tx)_i=q*x_(i+1)-p*x_i, the exact
(w-1)-dimensional volume of the zonotope T([-rho,rho]^w) is

    (2 rho)^(w-1) (p^w-q^w)/(p-q).

At rho=1/p it exceeds 2^(w-1). Below 1/p that volume eventually falls below
2^(w-1). This is a comparison of volumes, not a converse lattice-emptiness
theorem and not a universal threshold for every row method. A large
single-row interval likewise does not prove the failure of all coupled
constraints, nonlinear moments or source-dependent increasing windows.

Consequently a conclusion that this rules out the entire class of
local real-linear OR moment-row approaches and leaves only one global
mechanism is unsupported. The held obstruction is to the stated local
size-only inference. The finite-word realizability obstruction is also
local/changing-source. Neither pays or disproves the fixed-source BQ estimate.
This scope repair leaves mixed moment and source-aware global constructions
open at their explicit prices.
