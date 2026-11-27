---
name: theory/g0_cycles/L11795_affine_source_residue/_proof
desc: "Every solvable affine congruence satisfied by a reduced rational source is its residue class."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11795_affine_source_residue/_proof

***

If d does not divide B, no integer M satisfies the congruence. Otherwise divide
by d and write A'=A/d, B'=B/d and L=h/d. Then gcd(A',L)=1 and

    A'n+B'q = 0 mod L.

If a prime p divided q and L, this relation and the invertibility of A'
would give p|n, contrary to gcd(n,q)=1. Thus gcd(q,L)=1. Multiplying
A'M+B'=0 mod L by q and using the source relation yields qM=n mod L.
The converse follows by the same calculation and the invertibility of q.
This includes A=0: a solvable congruence then has L=1. A finite family
with no empty member has the common rational residue n/q at every modulus,
so its intersection is exactly qM=n modulo their least common multiple.

## Actual matched constraints and the scope distinction

For one closed rational unit source x_i=n_i/q, use the same q at every
phase. A segment of length l and exponent sum s has unit numerator C_ij
and content g=gcd(C_ij,2^s-3^l), which is coprime to six. Its actual row gives

    3^l(n_j-n_i) = q C_ij-(2^s-3^l)n_j,

so g divides n_j-n_i. Substitution of actual affine prefix and matching
maps, with their denominators cleared, supplies the source hypothesis above.
Endpoint parity and incoming congruences likewise use the same numerator
rows with their full forcing q. They cannot be obtained by pretending the
cleared numerators have forcing one. The lemma classifies each such necessary
congruence; it does not supply a violated congruence at an arbitrary ordinary
height, or the margin needed for a strict real image.

There is a useful distinction from literal forward/backward substitution.
Put f_j(M)=(3^j M+C_0j)/2^S_j and
b_j(M)=(2^(E-S_j)M-C_jm)/3^(m-j), with D=2^E-3^m and C=C_0m.
Segment content divides f_j-f_i coefficientwise in its localized ring, and

    f_j-b_j = -(D M-C)/(2^S_j 3^(m-j)).

Consequently the effective modulus of this forward/backward condition is
g/gcd(g,gcd(C,D)), when it is solvable. This formula does not apply after
replacing an endpoint by a matched opposite affine expression, which need
only equal its literal forward image at the closed source.

For example, the single padded return P_1=(243M+247)/512 closes at247/269.
Its full physical word is (1,3,1,2,1,1,1,2,1,5). At cuts (0,3,5,8),
Y=(27M+31)/32 and the opposite endpoints are2M+1 and4Y-1. The last
segment has content5, and its constraint is

    M-(4Y-1)=(-19M-23)/8 = 0 mod5,

or M=3 mod5. The full numerator and determinant are247*755 and269*755,
so the forward/backward formula would incorrectly give modulus1 here.
On the complete minimum-above-five source `coprime_contents_61`, rotation
to the least physical phase gives a second counterexample at cuts
(0,21,417,438), cross edge1: the actual constraint is M=0 mod5 while
the inapplicable formula gives modulus1. The exact replay retains both.

Neither this correction nor the residue classification is an impossibility
theorem for source-dependent matched certificates. In particular an adaptive
choice of congruence, its uniform existence, and a real-height estimate remain
separate obligations. Fixed finite lists cannot be silently replaced by an
unbounded family, and rational congruence soundness does not prove a claim
about the existence of positive integer cycles.

**Verification.** Elementary author-recorded proof. The finite matched
examples and native signed and changed-forcing controls are checked by the
linked exact replay; this is not independent review.
