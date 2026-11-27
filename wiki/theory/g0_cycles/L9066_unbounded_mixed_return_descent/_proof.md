---
name: theory/g0_cycles/L9066_unbounded_mixed_return_descent/_proof
desc: "A literal full-divisor supplier for arbitrary S2 runs in a restricted mixed return language."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9066_unbounded_mixed_return_descent/_proof

***

For w=(e_0,...,e_(K-1)), write s_i=sum_(j<i)e_j and
N(w)=sum_(i=0)^(K-1) 3^(K-1-i)2^s_i. Then
N(UV)=3^K(V)N(U)+2^A(U)N(V), and
2^e_0 N(rotation(w))=3N(w)+D(w).
Thus the full gcd with D is unchanged by rotation. For the empty word,
K=A=N=D=0. Every nonempty positive-exponent word has odd numerator and
conductor prime to six. At a closed rational point the successive odd
states have exactly the prescribed valuations.
Define H(x)=(499x+149)/486 and the literal targets

    V_(0,0)=111412,       V_(1,0)=111122312,
    Q=1113, Z=1132,
    V_(0,r)=111321 Q^(r-1) Z,       r>=1,
    V_(1,r)=111122221 Q^(r-1) Z,    r>=1.

Every pair R,V has the same separate K,A. The two r=0 identities
are immediate evaluations. For either epsilon and r>=1, source
numerator, target numerator and conductor are linear combinations
of81^(r-1) and64^(r-1), by concatenation and the common cell(4,6)
of S2,Q. Hence all satisfy X_(r+2)=145X_(r+1)-5184X_r.
Checking r=1,2 proves486N(V)=499N(R)+149D(R) for every r.
The six exact base rows are recomputed by util/return_certificates.py.

Equivalently F_V H=H F_R. Concatenating complete returns gives
the same identity at the entire original D. Since486 is a unit
modulo D, taking gcd after dividing by G gives exactly the stated
factor G*gcd(499,D/G); it cannot be silently dropped rationally.

If the original point x is an integer, H(x) lies in Z[1/6].
Complete literal target closure also places H(x) in(1/D)Z.
Their intersection is Z, since D is prime to six. Rotated target
numerator identities make every phase an odd integer with the
prescribed valuation. H has positive coefficients. This uses one
entire ordinary source, not separately admitted blocks.

The source block count of a return is epsilon+2r+4. The four target
cases have block counts2,4,r+3,r+5, respectively. The losses are
2,1,r+1,r, all strictly positive in their cases. Add on the original
primitive source turn. A shorter target primitive root lowers
E=A-K first; otherwise its smaller b lowers the rank. Since the
nontrivial source has A<2K, a unit target is impossible at the
same totals. Return parsing at S4 boundaries is unique and
respects repeated presentations.

The exact language restriction is that every S1 is immediately
preceded cyclically by S4; arbitrary S2 runs are allowed. This
does not cover S2 S1 or S1 S1. The target is nonbinary, so iterating
this restricted dictionary is not an exclusion of every ordinary
cycle in the language. It excludes its occurrence as a globally
least nontrivial ordinary source in the full rank.

Evidence checks r=0..33,584 return concatenations (72 positive),
all rotations and double/triple presentations. Among206 chosen
retained representatives, including38 repeated presentations,
three have a literal strict target under this identity. This is
not denominator-class coverage. Balanced rational controls at
(K,A,G)=(82,130,5),(294,466,5),(506,802,25) have b losses15,59,103.
Their actual delta and both coupled quotient equations are retained.
The displayed coefficient identity fails at multiplier five; native
signed controls and the positive unit remain outside any false
strict conclusion. Word22 has no nonbinary target at its full D=7.
