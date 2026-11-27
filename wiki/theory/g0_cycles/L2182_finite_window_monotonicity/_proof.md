---
name: theory/g0_cycles/L2182_finite_window_monotonicity/_proof
desc: >-
  Repeated exponent-two inverse chains compare every periodic binary mean
  to the uniform mean; a directed-graph potential forces a coboundary.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2182_finite_window_monotonicity/_proof

***

Let W>=1, let w(b) be real for 0<=b<2^W, and set w(0)=0. Define

    F(n)=sum_(j>=0) w(floor(n/2^j) mod 2^W)

for nonnegative ordinary integers. Let U(n)=(3n+1)/2^v_2(3n+1) for odd n.

**Theorem.** If F(U(n))>=F(n) for every odd n>=B, for some finite B,
then there is a function h on {0,...,2^(W-1)-1} such that

    w(b)=h(b mod 2^(W-1))-h(floor(b/2)).

Consequently F(n)=h(n mod 2^(W-1))-h(0). In particular, no such F has
F(U(n))>F(n) for every sufficiently large odd n. No positive uniform
increment is needed in the nonexistence conclusion.

## 1. Uniform binary periods after division by powers of three

Fix a positive rational alpha with odd denominator. For all sufficiently
large k, the fractional binary expansion of alpha/3^k is nonterminating
and periodic. Its W-block frequencies tend to 2^(-W), for every fixed W.
Multiplication by a power of two only rotates this periodic expansion.

Here is an elementary proof that keeps the numerator and the factors of
three in the original denominator. After reduction, write its denominator
as b*3^r, with gcd(b,6)=1, and its numerator as a coprime to b*3^r.
The number b is fixed, r tends to infinity, and a can be held fixed after
the fixed power of three in the original numerator has been removed.

Take an even H with 2^H=1 modulo b; b=1 allows H=2. Put
s=1+v_3(H). The binomial expansion, or repeated cubing starting with
v_3(4^u-1)=1+v_3(u), gives v_3(2^H-1)=s and shows that 2^H has order
3^(r-s) modulo 3^r when r>s. Its powers are exactly the units congruent
to 1 modulo 3^s. To justify the valuation formula directly, first take
u not divisible by 3 in (1+3)^u-1, whose leading term has valuation one;
if v_3(t-1)>=1, then v_3(t^3-1)=v_3(t-1)+1. Induction removes the
power of three in u.

For fixed t in {0,...,H-1}, the residues

    a*2^(t+Hj) mod (b*3^r),  0<=j<3^(r-s),

run exactly through one residue class modulo b*3^s: modulo b they are
constant, and modulo 3^r they fill the specified class modulo 3^s.
The Chinese remainder theorem supplies every lift. On division by b*3^r
these are a uniform grid of mesh 3^(-(r-s)) in [0,1), with a possible
translation smaller than one mesh. Its proportion in any interval differs
from that interval's length by at most 2/3^(r-s).

The complete binary period can be repeated to length H*3^(r-s), which
partitions into these H grids. A W-digit block b occurs when the fractional
remainder belongs to [b/2^W,(b+1)/2^W). This proves the claimed convergence
of all block frequencies, uniformly over the numerator phases. There is no
assumption on the binary digits of powers of three.

## 2. Every periodic block mean is at least the uniform mean

For a finite binary word Q of length P, let a(Q) be the mean of w on the
cyclic W-windows of the infinite repetition of Q. Put

    a_U=2^(-W) sum_(b=0)^(2^W-1) w(b).

We will prove a(Q)>=a_U for every Q.

First take Q containing both digits. If A is its binary value and
alpha=A/(2^P-1), the integer

    z_N^0=A(2^N-1)/(2^P-1),  N a multiple of P,

is exactly the repetition of Q. For Q all ones take z_N^0=2^N-1 and
alpha=1. For Q all zeroes take z_N^0=2^N and alpha=1; its added leading
one has no effect on the limiting block mean.

Fix k. Choose ell with 2^ell>2*3^k. Replace the bottom ell bits of z_N^0
by the unique r in [0,2*3^k) satisfying

    (floor(z_N^0/2^ell)*2^ell)+r = 1 modulo 2*3^k.

This replacement is inside the ell-bit field. Its result z_N is odd and
z_N=1 modulo 3^k, and alters at most ell+W of the counted windows.
Hence F(z_N)/N -> a(Q). Also z_N=alpha*2^N+O_k(1).

Write z_N=1+3^k u_N; u_N is even. The ordinary positive odd integers

    x_(N,j)=1+4^(k-j)3^j u_N,  0<=j<=k,

satisfy 3*x_(N,j)+1=4*x_(N,j+1), with x_(N,k)=z_N. All are above B
when N is sufficiently large. They give k actual exponent-two edges,
so assumed monotonicity implies F(z_N)>=F(x_(N,0)).

The first state is

    x_(N,0)=(4^k alpha/3^k)*2^N+O_k(1).

For sufficiently large k the fixed rational beta=4^k alpha/3^k is
nondyadic. The binary expansion of a fixed nondyadic rational has a
period containing both zero and one. Its zero and one run lengths are
bounded. Therefore adding a bounded integer to floor(beta*2^N) changes
only a bounded number of low bits, uniformly in N. More explicitly,
for any bound C choose a low field long enough that every periodic
phase has both its value and its complement greater than C; a
perturbation of absolute value at most C cannot carry out of that field.
Leading and trailing boundary windows contribute O_k,W,w(1).

It follows that F(x_(N,0))/N tends to the mean of w on the binary period
of beta. This is the mean on alpha/3^k, since 4^k is a binary shift.
Letting N tend to infinity first gives a(Q)>=a(alpha/3^k). Now let k tend
to infinity and use Section 1 to obtain a(Q)>=a_U. The order of limits
is essential: no estimate uniform in k is required of the bounded errors.

## 3. The finite directed graph forces a coboundary

Use the binary de Bruijn graph with vertices 0<=v<2^(W-1) and edge b
from floor(b/2) to b mod 2^(W-1). Give edge b cost w(b)-a_U.
Every directed circuit spells a periodic binary word, so its total cost
is nonnegative by Section 2. The graph is strongly connected: appending
the digits of any desired vertex reaches it in W-1 edges. For W=1 it
has one vertex and two loops.

Fix a root. With no negative directed circuit, shortest path costs h(v)
from that root are finite and satisfy

    w(b)-a_U+h(floor(b/2))-h(b mod 2^(W-1)) >= 0.

Sum this inequality over all 2^W edges. The w-a_U sum is zero by
definition. Every vertex has two incoming and two outgoing edges, so
the h sum is also zero. Thus each nonnegative summand is zero. The
zero loop has w(0)=0, which forces a_U=0. The resulting edge equalities
are exactly the theorem's coboundary formula.

Reading n from its padded most significant end to its least significant
end telescopes the windows from vertex 0 to vertex n mod 2^(W-1).
This gives F(n)=h(n mod 2^(W-1))-h(0), including W=1.

Finally take n=1+2^(W+2)t with any positive integer t large enough to
exceed B. Its exact exponent is two and

    U(n)=1+3*2^W t.

Both states are 1 modulo 2^(W-1), so F(U(n))=F(n). This contradicts
eventual strict increase and proves the stated obstruction.

## 4. Length and finitely many boundary values

The same argument rules out the immediate repair

    G(n)=a*bit_length(n)+F(n)+R(n),

where a is real and R has finite image. In particular, R may be any
function of finitely many leading or trailing bits, or of a finite
automaton's terminal state. Counting all internal zero windows can be
put in this form by subtracting the zero-window weight from every
window and adding that weight times bit length.

Assume G(U(n))>=G(n) for all sufficiently large odd n. In Section 2,
both endpoint lengths divided by N tend to one, while R/N tends to
zero. Therefore the same periodic-mean comparison holds for w and
Section 3 again makes F a bounded function of the low W-1 bits.
Write G(n)=a*bit_length(n)+H(n), where H has finite image and is bounded.

For every k and even positive v, the integer chain

    z_j=3^j*2^(k-j)*v-1,  0<=j<=k,

has k exact exponent-one steps. Choosing v large enough puts all
states above the threshold. The endpoint lengths increase by
k*log_2(3/2)+O(1); the absolute constant in this O(1) can be taken
independently of k and v>=2. Monotonicity and bounded H exclude a<0.

Conversely the exponent-two chain from Section 2, with fixed even
u>=B+2, goes from 1+4^k u to 1+3^k u. Its endpoint lengths decrease
by k*log_2(4/3)+O(1). Monotonicity excludes a>0. Hence a=0 and G has
finite image. A chain of more edges than the size of that image cannot
have a strictly positive increment on every edge. Both chain families
can have all their values above any prescribed threshold.

This repair is therefore refuted at all widths, with no numerical
extrapolation. The analogous uniform-margin conclusion holds for an
arbitrary bounded R, but pointwise strictness is asserted here only
when R has finite image.
