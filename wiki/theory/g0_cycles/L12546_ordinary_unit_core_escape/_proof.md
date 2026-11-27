---
name: theory/g0_cycles/L12546_ordinary_unit_core_escape/_proof
desc: "Proof and exact scope of L12546."
tags: []
sources: []
created: 2026-10-29T17:32:49Z
updated: 2026-10-29T17:32:49Z
---

# theory/g0_cycles/L12546_ordinary_unit_core_escape/_proof

Every positive odd \(x>1\) has unique coordinates
\[
 x=1+2^h3^s w,\quad h\ge1,\ s\ge0,\ w>0,\ \gcd(w,6)=1.
\]
Put \(q=3^s w\) and \(3q+1=2^a v\) with \(v\) odd. Direct
calculation yields the complete coordinate rules:

| Height | Exact exponent of the source row | Image |
| --- | --- | --- |
| \(h\ge3\) | 2 | \(1+2^{h-2}3^{s+1}w\) |
| \(h=1\) | 1 | \(1+2^a v\), with coordinates \((a,0,v)\) |
| \(h=2\) | \(a+2\) | \(v\), renormalized if \(v>1\) |

Here \(v\) is prime to three. The first rule reaches height one or two
in finitely many literal rows and preserves \(w\).

Now let \(w=1\) and set \(r=s+1\). At height one, the new core is
\[
 v=(3^r+1)/2^{v_2(3^r+1)}.
\]
If \(r\) is even, \(3^r+1\equiv2\pmod8\), and if \(r\) is odd,
\(3^r+1\equiv4\pmod8\). Thus \(v=1\) only when \(r=1\).
That exceptional source follows \(3\to5\to1\).

At height two the next state is this same \(v\). If \(r=1\), it is
one. If \(r\ge2\) is even, then \(v-1=(3^r-1)/2\), prime to three.
Remaining in \(W\) requires \(3^r-1\) to be a power of two. Factoring
\[
 3^r-1=(3^{r/2}-1)(3^{r/2}+1)
\]
shows the two powers of two differ by two. They must be two and four,
so \(r=2\). The source path is \(13\to5\to1\).

If \(r\ge3\) is odd, then
\[
 v-1=3(3^{r-1}-1)/4,
\]
whose three-adic order is exactly one. The same factorization forces
\(r-1=2\) if the remaining core is one. This gives
\(37\to7\to11\), and the core of 11 is five. Every possibility therefore
exits \(W\) or reaches one in at most two boundary events. A nontrivial
cycle cannot stay in \(W\).

**Integrality and controls.** This is a statement about the actual orbit
of one positive integer with forcing +1. The literal row \(7\to11\)
also refutes local core monotonicity. With forcing −1, the actual cycle
\(5\to7\to5\) stays inside the analogous fibre \(x+1=2^h3^s\);
the evidence preserves it. Multiplier five changes the coordinate laws,
and negative ordinary cycles fail the positive \(x-1\) domain. The
finite coordinate replay checks examples; the case split above is the
uniform proof.
