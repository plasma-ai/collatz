---
name: research/models_computation/weak_proper_interpretations/positive_core_reading/report
desc: |
  Independent reconstruction of L5330's observable peripheral profile,
  uniform finite-prefix comparison, stable-image reductions and rank-one
  contradictions, with precise control-map and read-set limits.
tags: []
sources: []
created: 2026-10-26T22:59:08Z
updated: 2026-10-26T22:59:08Z
---

# research/models_computation/weak_proper_interpretations/positive_core_reading/report

***

## Subject and finding

The question is whether L5330 excludes its stated positive-invertible-core,
invertible-digit, invertible-carry and rank-one strata under all the hypotheses
of L5327 and irreducibility of F+T. The deciding tests are observability of a
peripheral profile when alpha has zero coordinates and F is reducible; retention
of all finite phases and one comparison factor over arbitrarily long finite
segments; and preservation of all five invariances and ambient positivity in
the stable-image reductions.

**Focused verdict: refutation-failed.** The four exclusions survive the
commissioned attacks. The proof's
compressed observability and stable-image steps admit the deductions below
without an additional hypothesis. The consumed parts of L5326-L5329 were
re-derived, rather than adopted on the strength of their standing rows. No
counterexample or unresolved load-bearing inference was found within this
scope. This report asserts no tier, no keystone classification, and no proof
of L529 or of the Collatz conjecture.

The examination date is 2026-10-26 UTC. The supplied extraction was frozen on
2026-10-26 at 22:34:27 UTC. Its nine mathematical files are preserved under
`evidence/assets/subject/`; the [manifest](evidence/assets/subject/manifest.json)
records every source path, selected section, line interval, byte interval and
cut. That preserved text is the exact subject of this report. No substantive
change to the source text is made or assessed here.

The original subject paths have common prefix
`wiki/theory/models_computation/weak_proper_interpretations/`. Relative to that
prefix, the reading coverage is:

| Original path or source | Preserved extract | Depth and role |
| --- | --- | --- |
| `L5330_positive_core_carry_obstruction/_index.md` | `L5330_statement_conventions_scope.md` | Entire supplied statement, hypotheses and scope |
| `L5330_positive_core_carry_obstruction/_proof.md` | `L5330_full_proof.md` | Entire proof body checked |
| `L5326_reduced_joint_carry_system/_index.md` | `L5326_canonical_weakness_interface.md` | Supplied canonical row states, transitions and difference functionals re-derived |
| `L5327_carry_comparison_criterion/_index.md` | `L5327_statement_consumed_proof.md` | Canonical weakness, properness and control conventions checked; mixed-rule assertion only inspected |
| `L5328_carry_slack_rigidity/_index.md` | `L5328_statement_proof_scope.md` | Supplied slack-sum proof and its irreducibility boundary checked |
| `L5329_invertible_carry_normal_form/_index.md` | `L5329_statement_consumed_proof.md` | Normal form, canonical word identity and finite spectral phases checked |
| `L5332_no_core_carry_counterexample/_index.md` | `L5332_optional_boundary_control.md` | Displayed boundary tuple and supplied no-core/noncertificate deductions checked as controls |
| `L5329_invertible_carry_normal_form/evidence/main.py` | `L5329_phase_controls_inspection.txt` | Supplied incomplete code inspected, never imported or executed |
| `wiki/standing.md` | `supporting_standing_rows.txt` | Only supplied rows inspected; not proof premises |

The reviewer worked in a fresh context, separate from construction of the
subject. The mathematical read set was confined to these extracts and their
manifest and navigation wrapper. Operating instructions were read separately.
The mailbox was sealed and subscriptions empty at the preparation boundary;
no excluded mathematical communication, author notebook, prior verdict, live
subject page or downstream L5331 argument was read. The independent programs
use only the standard library, run with `PYTHONPATH` unset and `python -I -S`,
and explicitly reject a checkout in `sys.path`. No author program was run.

The supplied standing rows record L5326-L5329 and the optional L5332 at tier 0.
The deductions below validate only the interfaces consumed in this reading;
they do not upgrade those claims, certify their unconsumed clauses, or substitute
for the live dependency and grading requirements of a whole-statement tier
examination.

## Exact assumptions and consumed algebra

All five matrices F,T,B0,B1,B2 are finite square real nonnegative matrices.
The row alpha is nonnegative and nonzero, beta is a strictly positive column,
and lambda>1. The hypotheses are entrywise:

    alpha T <= alpha B0,  alpha F^2 <= alpha B1,
    alpha F T <= alpha B2;

    B0 F <= F B0,  B0 T <= F B1,  B1 F <= F B2,
    B1 T <= T B0,  B2 F <= T B1,  B2 T <= T B2;

    F beta >= beta,  B2 beta <= T beta,
    F 1 >= lambda 1,  T 1 >= lambda 1.

The matrix M=F+T is irreducible. A positive invertible core means a real
subspace invariant under **all five matrices**, containing u>0 in ambient
coordinates, on which F,T,B0 restrict invertibly. The all-five condition in
the subject's scope is essential; invariance under just three named matrices
is not silently substituted for it. No positive coordinate basis for the
subspace is assumed.

For n>=1, b(n) is the actual binary word below its leading 1, read from left
to right, with A0=F and A1=T. Thus z(1)=alpha,
z(2m)=z(m)F and z(2m+1)=z(m)T for m>=1. The initial triple
z(3),z(4),z(5) is alpha T, alpha F^2, alpha F T. Expanding
3(2m+x)+c gives exactly the six transitions of the supplied L5326 interface.
Each carry comparison propagates one of
z(3m+c)<=z(m)Bc from m to 2m or 2m+1. This induction covers all m>=1 and
does not assume termination of any orbit.

Consequently W(n)=z(n)beta is nonincreasing on each shortcut step whose
source is at least 2. For odd sources use
W(3m+2)<=z(m)B2 beta<=z(m)T beta; for even sources use
z(m)F beta>=z(m)beta. Also

    W(n) >= min_i(beta_i) (alpha 1) lambda^|b(n)|.

This is the whole consumed portion of L5327. Its assertion concerning eleven
mixed-numeral rules is not needed or verified here.

Let R=B0+B1+B2. Adding the six nonnegative slacks yields MR-RM. Positive
left and right Perron vectors l,r of irreducible M satisfy
l(MR-RM)r=0. Every entry of MR-RM has a positive coefficient in this scalar
sum; every entry, and hence every individual slack, is zero. This verifies
the exact-equality interface of L5328. Its general odd-multiplier summation
also checks: (x,c) maps bijectively to the quotient and remainder of ax+c
upon division by two, as ax+c ranges once over 0,...,2a-1.

For L5329 work on any space where F,T,B0 are invertible and the six
equalities hold. Set U=F^-1 T and D=F^-1 U F. Direct substitution gives
B1=B0 U, B2=B0 D and

    B0 D U = U B0,
    B0 (F^-1 D F) = U B0 U,
    B0 (F^-1 D F) U = U B0 D.

Multiplying the middle relation by U and comparing with the last gives
D=U^2 after cancellation of invertible U B0. Hence

    F^-1 U F = U^2,  B0^-1 U B0 = U^3,
    F B0 = B0 F,  B1 = B0 U,  B2 = B0 U^2.

Substitution verifies the converse six equalities. Induction on the actual
binary word gives A_b(n)=F^L U^(n-2^L), where L=floor(log2 n).
Squaring and cubing permute the finite nonzero spectrum of U. Every eigenvalue
therefore has order dividing both some 2^s-1 and some 3^t-1. A common order q
is coprime to six; it need not be one. This verifies the consumed normal form,
including its nontrivial phase possibility.

## The peripheral profile is observable

First compare the positive columns u and beta. Choose 0<c<=C with
c beta<=u<=C beta. For every finite shortcut segment n to n' within the
allowed sources, weakness of W gives

    H(n') <= C W(n') <= C W(n) <= (C/c) H(n),
    H(n) = alpha A_b(n) u.

Thus K=C/c is independent of n, n', and the number of steps. No factor is
multiplied once per step. H is positive and inherits the exponential word
length lower bound. The original alpha and beta remain ambient vectors;
beta need not belong to V. The proof does not require the restricted tuple
to satisfy a new entrywise certificate in coordinates on V.

On the core, U^q is unipotent. The finite nilpotent logarithm defines
N=q^-1 log(U^q), and S=U exp(-N). Then S^q=I, N is nilpotent, S and N
commute, and conjugacy gives F^-1 N F=2N and F^-1 S F=S^2. Moving F^L
to the right in the word identity gives the exact formula

    A_b(n)|V = S^(2^(-L)n-1 mod q) exp((x-1)N) F^L|V,
    x = n/2^L.

For q=1 the residue factor is simply the identity. All these operators act
on V; their matrices in a chosen basis need not be entrywise nonnegative.

Let rho be the spectral radius of the original ambient F. Its row-growth
condition implies rho>=lambda>1. In Frobenius block form, each eigenvalue of
modulus rho is peripheral in an irreducible diagonal block of spectral radius
rho. Such phases are roots of unity: after Perron diagonal normalization,
equality in the triangle inequality propagates an eigenvector phase along
each directed edge, and every directed cycle imposes a root-of-unity equation.
Choose p to kill all these phases, and also to be a multiple of the order of
2 modulo q, taking that order to be one when q=1. With h the largest
peripheral Jordan block size minus one,
Jordan expansion gives

    F^L/(rho^L L^h) -> C_j >= 0  for L=j mod p.

At least one C_j is nonzero. On a Jordan block rho zeta I+D of size h+1,
the surviving term is zeta^j (rho zeta)^(-h) D^h/h!, which is nonzero;
similarity cannot cancel a nonzero block of the limiting operator. This
argument allows both reducible F and h>0. Since u>0, some C_j u is nonzero
and nonnegative. It lies in V because
each F^L u lies in the closed finite-dimensional invariant subspace V.

For j modulo p and r modulo q set

    P_jr(x) = alpha S^(2^(-j)r-1 mod q) exp((x-1)N) C_j u.

Each P_jr is a real polynomial. For every x in (1,2), integers n=r mod q
of length L=j mod p approximate x 2^L with bounded error. Taking the normalized
limit of H(n)>0 proves P_jr(x)>=0. It is not necessary that alpha itself see
every C_j u.

Here is the full observability deduction. Choose j with v=C_j u nonzero.
Irreducibility gives alpha M^t v>0 for some 0<=t<=d-1. Expanding M^t as
a sum of nonnegative digit words yields a fixed word w of length t with
alpha A_w v>0. Let m be the integer whose canonical word is w. For
n=m 2^L with L=j mod p, the word is exactly w followed by L zeros. Therefore

    H(m 2^L)/(rho^(L+t) (L+t)^h)
        -> rho^(-t) alpha A_w C_j u > 0.

In the exact profile formula these same integers have the fixed indices
j'=j+t mod p and r'=m 2^j mod q, and fixed mantissa x=m/2^t. The positive
limit is P_(j',r')(x). If x=1, polynomial continuity gives positivity on a
neighboring interval inside (1,2). Thus at least one profile is nonzero on an
open interval, even with arbitrary zero coordinates in alpha.

The strongest attempted failure was to make alpha invisible to the leading
Perron/Jordan part of F. An exact stress example is

    F = [[2,1],[0,2]],  T = [[0,2],[2,0]],
    alpha = (0,1),  u = (1,1)^T,
    C = [[0,1/2],[0,0]].

Here alpha C u=0, but alpha T C u=1 and
F^L/(2^L L)=C+I/L. The fixed prefix succeeds exactly as above, including
the total-length shift L+1. This pair tests the observability argument only;
it is not asserted to satisfy the carry system. If joint irreducibility is
removed, F=T=diag(2,4), alpha=(1,0) hides the leading mode under every word.
The report therefore retains joint irreducibility at this step.

## Finite odd prefixes retain every phase

Fix k before taking any length limit. For prescribed j,r and x in (1,2), the
congruences n=-1 mod 2^k and n=r mod q define one class modulo 2^k q.
Along L=j mod p, choose a member of this class within 2^k q of x 2^L.
Its relative error tends to zero, so it has the required length and mantissa
for all sufficiently large L. Every source in its first k odd steps exceeds
1, and the endpoint is exactly

    n' = (3/2)^k (n+1) - 1.

This is a construction of a positive integer for each fixed finite prefix,
not of one integer carrying infinitely many prescribed steps.

Put a=3/2, delta=log2(a), eta=log2(rho)>0. Away from the finitely many
length boundaries for fixed k, let ell=floor(log2(a^k x)). Then n' has
length L+ell for large L, residue r'=a^k(r+1)-1 modulo q, and limiting
mantissa a^k x/2^ell. The factor (L+ell)^h/L^h tends to one. Passing to
limits in the single-factor comparison gives

    rho^ell P_(j+ell,r')(a^k x/2^ell) <= K P_jr(x).

The residue formula means modular inverses of two; it does not discard q.
Define G_jr(y)=2^(-eta y) P_jr(2^y), 0<y<1. The inequality becomes

    a^(eta k) G_(j',r')(y') <= K G_jr(y).

The coordinate Y=j+y modulo p advances by k delta, and r advances by k
iterations of r maps to (3r+1)/2 modulo q. This affine map is a permutation
because q is coprime to six. If r has cycle length v, times k divisible by
v return the same residue and rotate Y by v delta modulo p. The rotation is
irrational: rationality of delta would equate a positive power of three
with a power of two.

Choose Y inside a profile's positive interval and off the countably many
boundary orbits. A closed smaller interval has G bounded below by some
epsilon>0. Irrational rotation returns to that interval at unbounded positive
times divisible by v, with the same j cell and residue r. The left side is
then at least a^(eta k) epsilon, whereas the right side is fixed. This is
the contradiction. Neither a global positive lower bound on every profile nor
continuity across adjacent length cells is needed.

## Stable images preserve all required structure

If F and T are invertible, exact carries give
B1=T B0 T^-1 and B2=F^-1 B1 F. Let I1=im B0. Commutation gives F I1=I1.
The equality F B1=B0 T gives im B1=F^-1 I1=I1; conjugacy by T therefore
gives T I1=I1. Also im B2=I1. Thus all carries map I1 into itself and both
digits are bijective there. Applying the same algebra to the restricted
operators proves inductively that Ik=im B0^k is invariant under all five
matrices and both digits are bijective on it. This induction is algebraic;
it never assumes nonnegative coordinates in a basis of Ik.

The initial B0 comparison and row growth imply B0 is nonzero. A nonzero
nonnegative column v of B0 lies in I1. Since I1 is M-invariant,
sum_(t=0)^(d-1) M^t v belongs to I1 and is strictly positive by
irreducibility. A zero row of B0 would force that coordinate to vanish
throughout I1, so B0 has no zero row. It therefore sends every strictly
positive vector to a strictly positive vector; each Ik contains B0^k 1>0.
When the image sequence stabilizes, B0 is bijective there. This is a positive
invertible core, contrary to the preceding argument.

If instead all three carries are invertible, B0 T=F B1 and F B0=B0 F
give im T=im F=:J1. The carry B0 preserves J1 bijectively by its
commutation with F. Carry B2 does so by its commutation with T, and
B1 F=F B2 gives B1 J1=J1. Both digits map J1 into itself. The restricted
carry maps remain bijective; restricting the same identities therefore gives
im(T|J1)=im(F|J1). Iteration yields common invariant spaces Jk=im F^k
with every carry bijective and T Jk=F Jk=J_(k+1). At stabilization both
digits are bijective too. Finally F^k 1>=lambda^k 1>0 belongs to Jk.
This supplies the prohibited core, without asserting positivity of arbitrary
restricted matrix entries.

Exact three-dimensional stress tuples in the independent check have image
ranks 2,1,1. They test the repeated restriction, all five invariances,
strictly positive image vectors and the final bijections for each reduction.
They satisfy the algebraic reduction hypotheses, not all certificate
inequalities; the latter would contradict the result being examined.

## Rank-one digits give separate contradictions

Every carry is nonzero: each initial left side has positive total mass by
row growth and nonzero alpha. The argument that two strictly positive
eigenvectors of a nonnegative matrix have the same eigenvalue needs no
irreducibility. Bound one positive vector above and below by multiples of the
other, apply powers of the matrix, and take roots of the resulting fixed
comparison bounds.

If F=u v^T has rank one, row growth allows u>0, v>=0 and
f=v^T u>=lambda>1. Exact equalities give B0 u=b0 u and B1 u=b1 u,
with b0,b1>0 because u is strictly positive and the carries are nonzero.
The relation B1 T=T B0 supplies the second positive eigenvector T u of
B1, so b0=b1=:b. The initial B1 inequality evaluated at u gives b>=f^2.
Also B2 u=(b/f) T u, and B2 commutes with T. Thus

    B2^k u = (b/f)^k T^k u.

Commutation and B2 beta<=T beta give B2^k beta<=T^k beta. Bounding beta
above and below by positive multiples of u bounds (b/f)^k independently
of k, because T^k u>0. Hence b<=f, contradicting b>=f^2>f.

If T=x y^T has rank one, x>0, y>=0 and t=y^T x>=lambda>1. Equalities
give B2 x=b2 x, B1 x=b1 x, and B1 F x=b2 F x. Positivity of x and
F x yields b1=b2=:b>0. The same commuting-power terminal comparison gives
b<=t. Further B0 x=(b/t) F x. Evaluating the initial B0 and B2
inequalities at x gives

    (b/t) alpha F x >= t alpha x,
    b alpha x >= t alpha F x.

Both scalar factors alpha x and alpha F x are strictly positive, so
multiplication and cancellation yield b^2>=t^3, inconsistent with b<=t
and t>1. These are independent rank-one arguments, not assertions that a
rank-one digit automatically gives a common positive core.

Each digit has positive row sums, so its rank is at least one. Excluding rank
one leaves both ranks at least two. In dimension two this makes both digits
invertible, already excluded. The dimensional consequence d>=3 therefore
survives separately from the main exclusion.

## Controls and the remaining boundary

For 3x-1 the multiplier remains three, so the same three carry equalities
and the same normal form apply. The terminal odd comparison uses B1 beta
instead of B2 beta. The first k odd steps use n=1 mod 2^k and end at
(3/2)^k(n-1)+1. The residue permutation is r maps to (3r-1)/2.
Thus the positive-core rotation contradiction and the two stable-image
reductions transfer. The two rank-one proofs above explicitly use the
3x+1 terminal B2 condition; this report does not certify them unchanged for
the different terminal condition.

For 5x+1 the supplied general convention is a=5,b=3, with five carries.
The three-carry normal form is not its algebra. A first-k-odd congruence is

    n = -S_k (5^k)^(-1) mod 2^k,
    S_k = sum_(i=0)^(k-1) 5^(k-1-i) 2^i,
    2^k n' = 5^k n + S_k.

It combines with any odd finite modulus by CRT. If a model for that map
supplied an analogous observable profile with q coprime to ten, its residue
map (5r+1)/2 would be a permutation and log2(5/2) would give the same
rotation obstruction. That conditional profile observation does not establish
a five-carry normal-form theorem here. No divergence assertion about 5x+1 is
used or inferred.

The exact checks retain the shortcut cycles 1,2 for 3x+1; 5,7,10 for
3x-1; and 1,3,8,4,2 for 5x+1. Weak scalar values are permitted to be equal
around cycles. Properness plus weakness bounds an orbit when the criterion
holds; it does not by itself identify a terminal cycle or prove convergence
to 1. Arbitrarily large finite growth factors from different starting
integers contradict the specified value class, not the existence of bounded
integer cycles.

The supplied L5332 tuple has strictly positive rank-two digits, exact carries,
minimum digit row sum 21/8, carry ranks (2,4,2), and B2<=T. The exact check
confirms that its two digit images have zero intersection. Any subspace on
which both digits are invertible lies in that intersection, so there is no
nonzero common invertible core. This defeats a proposed automatic-core
extension of the stable-image reasoning, not L5330's stated hypothesis.

The same tuple is not a certificate: the initial B1 comparison fails for
alpha=e1, and the supplied stronger noncertificate argument checks. Its common
left row l=(1,1,1,1) satisfies lF=lT=4l. For any allowed nonzero alpha,
the two rows alpha F and alpha T are strictly positive and bounded above and
below by fixed positive multiples of l. Every nonempty canonical value is
therefore between fixed positive multiples of 4^L. The actual finite prefixes
2^k-1 to 3^k-1, k>=2, have unbounded length increase and contradict weakness.
No missing initial condition is inferred from the boundary example.

The precise remaining boundary is higher-dimensional singular moving-image
models without a positive common invertible core, or jointly reducible models.
These are unexcluded by this reading, not established as feasible. Signed
matrices, quadratic readouts and other joint-cone constructions are outside
the examined class. No argument downstream of the frozen subject was read.

## Independent finite evidence and limits

The [evidence instructions](evidence/_index.md) give the exact standard-library
command. The independently written program checks 510 canonical products in
order-five and order-seven phase representations, 511 products with a
nonconstant nilpotent polynomial profile, the hidden Jordan mode above, both
repeated stable-image examples, the rational boundary tuple, and 3,984
CRT/prefix instances spanning the three control maps. These are exact integer
or rational calculations. The bounded-cycle checks and a deliberately corrupted
phase tuple provide negative controls. The corrupted tuple is required to exit
nonzero even under Python optimization.

These finite checks can expose dropped phases, transposed products, incorrect
length normalization, lost invariances, and incompatible congruences. They do
not prove the universal spectral limit, irrational recurrence, or nonexistence
theorem; the preceding mathematical deductions supply those arguments. No
numerical approximation, claimed infinite orbit, hidden uniformity in k, or
unreviewed external paper is a premise.

The reading supports precisely the stated exclusions under the full
nonnegativity, positivity, row-growth, carry, initial, terminal and
irreducibility assumptions. It does not settle existence outside those
strata, certify unconsumed clauses of the supporting claims, or warrant a
change to any claim's tier.
