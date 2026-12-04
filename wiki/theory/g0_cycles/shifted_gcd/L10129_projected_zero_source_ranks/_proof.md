---
name: theory/g0_cycles/shifted_gcd/L10129_projected_zero_source_ranks/_proof
title: "Polynomial ranks after projecting finer zero sources"
desc: "Forgetting the fine radius still leaves unbounded ordinary sources on every fixed coarse edge, forcing every such polynomial rank to be constant."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Polynomial ranks after projecting finer zero sources

***

Use the binary map and constants of L10120 and L10126. A radius-j context
is the two-sided CRT class of L10124, with least representative rho_j
and modulus M_j. The carry is (Z-rho_j)/M_j.

Fix a coarse radius j and a particular context extension e of length
2j+2. For every J>=j+1, take all radius-J windows whose central extension
is e. Each has a positive ordinary least CRT representative z=rho_J,
so its fine carry is zero. Its prescribed future contains J+1 actual
allowed physical inputs. In particular z->Psi(z) is an ordinary edge
of the chosen coarse extension, with nonnegative ordinary coarse
carries. The original source congruence is retained: z is divisible
by 2^422 and z=K mod3^266, and the held K=50005*3^82+2^17*N gives
an ordinary positive u=2 mod243. The next coarse endpoint has the same
source property. These statements use ordinary integers, not merely
solutions modulo a finite list of primes.

These projected fine-zero sources are unbounded on EVERY fixed coarse
extension. To see this without an equidistribution assumption, fix all
unconstrained past letters and vary the J-j-1 unconstrained future
letters. There are 2^(J-j-1) different future words. A positive ordinary
integer has only one deterministic future, so their least representatives
are distinct. A bounded interval contains only finitely many ordinary
integers. Letting J grow therefore proves unboundedness. Requiring any
additional fixed finite physical lookahead leaves the same argument,
with a fixed number of additional letters removed from the free suffix.

Suppose a proposed certificate assigns a real polynomial V_w(z) to each
coarse context and requires

    V_next(Psi(z))-V_current(z)<=0

on all these projected fine-zero sources above a fixed floor. For an
extension e the left side is a fixed polynomial W_e(z). Nonpositivity
on an unbounded positive set forces either W_e=0 or a negative leading
coefficient, hence strict negativity on a whole real tail. There are
finitely many coarse extensions. L10126's unconditional complete
rational construction supplies one closed positive cycle above a common
tail threshold containing EVERY extension. The W_e values telescope
round that complete cycle. Therefore none can be strictly negative:
all W_e vanish identically. The all-A self-loop has slope alpha<1,
so its polynomial must be constant. Strong connectivity propagates
the same constant to every context. The conclusion also applies to
polynomials in the coarse affine carry coordinate.

This obstructs the following specific compression:
tagging an edge as originating at zero at some finer radius, and then
forgetting that radius and its remaining context, does not permit a
nonconstant polynomial rank. The proof needs unbounded source sets,
not a whole arithmetic progression in each such set.

The scope distinction is essential. A fine zero source follows the
prescribed J+1 physical inputs. Its first edge in the FULL sliding
radius-J graph would also prescribe one more future input. That extra
input is not implied by its origin at zero, and in the finite controls
it is forbidden. Thus the construction is NOT a family of edges from
zero in the full fine graph. It is also NOT a reachability result from
zero at the fixed coarse radius. A certificate restricted to actual
same-radius zero-source reachability remains outside this obstruction.

The exact first tests used (j,J)=(0,1),(0,2),(1,2),(1,3),(2,3),(2,4),
(2,5). They cover every coarse extension (4,16 or64 edges), with exactly
2^(2J-2j-1) distinct fine-zero sources per edge. At (2,5), each of the
64 edges has 32 such sources. Source bit lengths range from 5056 to
5076 there. At every tested pair exactly half the projected coarse
carries increase and half decrease. All physical source rows and the
exact coarse carry equations pass. At the fine radius there are zero
outgoing edges in these tests; the first unspecified valuations range
from 1 to14, not422 or423. These two conclusions are compatible and
are checked separately.


The finite checks also enumerate all zero sources at radii zero through
five. Each has exactly j+1 allowed physical inputs before leaving the
binary slice, and no outgoing full-context edge. An induction in j does
not follow: rho_(j+1)=rho_j+M_j*t_j means a finer zero has old carry t_j,
not zero. The 0 to 000 extension already has a positive 844-bit t_j.
