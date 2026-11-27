---
name: research/models_computation/recursive_source_guards/_limits
desc: "Exact failures of packet retracing, four fixed companions and a divisible-by-three reset head, with their surviving repairs."
tags: []
sources: []
created: 2026-10-26T21:00:00Z
updated: 2026-10-26T21:00:00Z
---

# research/models_computation/recursive_source_guards/_limits

***

These are limitations of particular links in the
[[research/models_computation/recursive_source_guards/_index|original-source guard construction]].
They leave its whole-target selection step open. Every finite witness is
recomputed by the [local evidence](evidence/_index.md).

## A cut does not force later retracing

For a source Y with literal prefix (OOE)^j, the potential argument in
[[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_proof|L5483]]
excludes smaller inverse ancestors through the equal-length cut. It does
not force every smaller ancestor after the cut to pass back through Y.
The stronger assertion is false:

    n=11643, m=9199,
    w=OOEOOE, u=EOEEOOOEOOOO,
    T^6(n)=T^12(m)=14737.

The inverse trajectory never visits n. The same literal words give the
infinite guarded family

    n=1275+5184z, m=1007+4096z=(64n-33)/81, z>=0.

Indeed 5184 is divisible by 2^6 and 4096 by 2^12, so the two literal
forward words at z=0 remain unchanged for every nonnegative z. Their
endpoint increments are both 6561z, since the words have respectively
four and eight odd letters. The initial meeting is 1615, and
n-m=268+1088z>0. This proves the entire family without extrapolating
the finite sample.

It crosses the original ternary reserve: n=60 mod81, so v3(n)=1,
whereas q(w)=4 and k(u)=8, exceeding q(w)+v3(n)=5.
The full forward and inverse paths in the evidence settle the counterexample;
an absence in a smaller packet panel would not settle the stronger claim.

For any proposed later-meeting certificate, first remove a terminal letter
of w whenever it equals the initial letter of u, and continue. This cancels
a forward step immediately undone by the inverse path and exposes the true
meeting. Four retained fractional certificates illustrate the distinction:
two trim back to OOEO, while those at n=297688059 and n=1654873083
retain the post-exit meeting word OOEOOEOOEOEOOEO. Their affine maps are
respectively 512n/729+47/81 and 2048n/2187+221/243. These are finite
positive certificates, with no claimed tail estimate or global selector.

## Four fixed clock offsets do not supply all packets

Consider only a same-clock merger to n-2 and mergers to
(n-5)/2, (n-9)/2, (n-15)/2 with clock difference one. This supplier
cannot cover every packet source. At n=711675=2^10*695-5, the first
arrival times at 1 of these five starts are

    99, 118, 109, 109, 109.

For two terminating starts with arrival times a and b, any merger with
forward clocks t and r must satisfy a-b=t-r mod2. Continue the merged
trajectories until both are in the period-two cycle {1,2} to see this.
The same-clock companion has the wrong parity, as do all three companions
at offset one. This excludes these specified offsets at every future
meeting, not merely up to a search cap. The witness itself terminates;
other offsets, other companions, and ordinary forward descent remain
available. The reset identities therefore serve as terminals of a larger
grammar, rather than constituting that grammar by themselves.

For the three-quarter companion in L5480, p+5=3(n+5)/4. The binary
packet valuation drops by two bits but the exit phase changes. A state
that remembers only the integer l discards this phase; its decrease on
one edge cannot justify recursive closure.

## A particular half-companion head is blocked

Suppose a dyadic shadow prefix ends with O followed by an odd number of
E letters. Its residue is one modulo three. The proposed local companion
(x-1)/2 then has shadow divisible by three; if its affine coefficient
retains a factor of three, its actual value is also divisible by three.
All even inverses preserve that divisibility, so no odd inverse can follow
without changing the meeting or head.

For a literal witness, n=267=2^4*17-5 has (OOE)OE endpoint 226.
The suffix EOE ends at x=85, whose half companion is 42. It has no odd
inverse at any all-even inverse clock. This refutes only that head's
purported closure. The integral-cut relay of
[[theory/models_computation/source_elimination/L5482_integral_cut_relay/_index|L5482]]
explicitly moves forward from 42 and obtains a valid merger to 35.
Its first transition leaves the stored exponent s unchanged, so a strict
decrease of s at every state transition is also not a valid invariant.

Two further completeness restrictions must be avoided. A shadow need not
remain negative: the L5481 fixed-point family begins its inverse prefix
at 11/64. Also an inverse head may use more odd letters than its suffix
alone, because the earlier packet contributes powers of three. The
coefficient s=2l+1+q-k keeps the actual available amount.

## Finite search scope

The [equal-length cut decision procedure](_cut_decision.md) can settle all
inverse clocks at certain nonnegative integral ternary anchors. Its retained
input panel consists of twelve l=3 and sixteen l=4 six-bit residual words.
For the former, anchors 27 and 81 admit certificates for every panel word;
0,3,9 admit none. For the latter, only 81 admits certificates for every
word; 0,3,9,27 admit none. All those cases have nonnegative cuts and fully
resolved finite positive endpoint sets. They are finite anchor statements.

A negative-ancestor search with a length or value cutoff does not establish
an all-clock absence result. A resource-cap outcome is undecided, never a
successful merger. Likewise, even-run forward descent must be removed
before a leaf is counted as unresolved. These distinctions matter when
reusing the six-bit trees. Increasing a depth cap alone supplies no
fixed-source persistence argument.

The two product-adic barriers in
[[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_index|L5483]]
rule out a fixed finite catalogue even at v3(n)=1. They do not rule out
unbounded recursive words. In particular, varying C to obtain a successful
guard for each packet length does not prove that the one original C
eventually enters a successful guard. That is the unresolved quantifier.
