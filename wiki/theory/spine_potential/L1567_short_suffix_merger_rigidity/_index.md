---
name: theory/spine_potential/L1567_short_suffix_merger_rigidity
desc: An exact ternary divisibility bound forces short paid suffix mergers to be affine identities and gives a linear clock cost for varying nonternary donor cofactors.
tags: []
sources: []
id: L1567
statement: |
  Let T be shortcut 3x+1, r,d positive integers, q a positive odd
  integer, and u,v literal finite words at 9^r-5 and q*3^d-1.
  Write their lengths as t,s, their odd counts as o_u,o_v, and
  their affine carries as c_u,c_v, so T_u(x)=(3^o_u*x+c_u)/2^t.
  Suppose their endpoints agree and put L=max(t,s).
  Regard F(P)=T_u(P-5) and G(P)=T_v(q*3^(d-2r)*P-1)
  as rational affine functions of P. Either F=G, in which case
  t=s, q=3^b for an integer b>=0,
  2r+o_u=d+b+o_v, and c_u-5*3^o_u=c_v-3^o_v;
  or F is not G and L>=min(2r+o_u,d+o_v+v_3(q))-1.
  In particular, in the nonidentity case L>=min(2r,d)-1.
  If r>=3 and the donor m=2^d*q-1 also satisfies
  J(m)<J(8^r-5), where J(2^e*w-1)=2^e*w^9 for w odd,
  then the nonidentity case satisfies
  L>((2a-3)*r-a+8/9)/(2a-1/9), a=log_2(3).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:54:00Z
updated: 2026-10-28T08:23:53Z
---

# theory/spine_potential/L1567_short_suffix_merger_rigidity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1567_short_suffix_merger_rigidity/_proof|_proof]]: The two affine rows either have identical leading terms or leave a nonzero integer divisible by a large power of three; the original donor price then forces a linear suffix clock.

***

After the literal prefixes \((110)^r\) and \(1^d\), the sources
\(8^r-5\) and \(2^dq-1\) have precisely the two rows in the statement.
The theorem charges suffix clocks after these prefixes.

[[theory/spine_potential/L1566_finite_mersenne_catalogue_barrier/_index|L1566 excludes finite catalogues of fixed suffix identities]].
One possible repair is to vary the donor's odd cofactor. This result
shows that a cofactor which is not a power of three cannot give an
originally paid merger with suffix lengths sublinear in \(r\).
Unbounded affine identities and longer source-dependent words remain
allowed; no coverage theorem is asserted.

## Verification

Author-recorded, tier 0. The elementary proof uses an exact integer
divisibility and the complete original height. It does not depend on
computational evidence or an external arithmetic theorem. No independent
examination or formalization is claimed.

## Roadmap

The short-suffix alternative and its price consequence are proved.
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|The universal original-source JOIN supplier]]
remains open. This restricted rigidity statement has no asserted
strictly weaker keystone standing.
